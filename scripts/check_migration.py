#!/usr/bin/env python3
"""Release checks for a built site: SEO, feeds, translations and URL continuity.

Standard library only. Run after `jekyll build`, once per configuration:

    python3 scripts/check_migration.py _site \
        --site-url https://aiforstats.org --baseurl ""

    python3 scripts/check_migration.py _site \
        --site-url https://bakodramane.github.io --baseurl /ai-official-statistics

Checks (each reported PASS or FAIL):
  canonical      one absolute self-canonical per indexable page; og:url agrees
  html-lang      <html lang> is en or fr on every page
  hreflang       absolute, existing, reciprocal en/fr alternates with self-reference
  sitemap        valid XML; exactly the indexable pages, all on the site origin
  feed           valid Atom; links on origin; xml:lang; IDs unique and unchanged
                 from the pre-migration baseline for every article still listed
  robots         robots.txt allows crawling and names the canonical sitemap
  mixed-content  no http:// subresources and no http:// links to the site itself
  legacy-origin  no obsolete project-site URLs once the site moves origin
                 (feed <id> values are exempt: they are permanent identifiers)
  translations   every translation_key has exactly one en and one fr post;
                 new French posts use /fr/ permalinks
  retention      every baseline article and page is still built at the same path
  url-map        URL_MAP.csv covers every baseline URL and every built page,
                 and each new URL exists in the build
  orphans        every indexable page is reachable by links from the homepage

External links are deliberately not fetched: third-party availability is
monitored separately so transient outages never mask internal failures.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "docs" / "migration" / "baseline"
LEGACY_ORIGIN = "https://bakodramane.github.io/ai-official-statistics"
TARGET_ORIGIN = "https://aiforstats.org"
# Pages meant to stay out of search engines: the 404 page and the newsletter
# steps that Brevo redirects subscribers to.
NOINDEX_PATHS = {
    "/404.html",
    "/subscribe/check-inbox/", "/subscribe/confirmed/",
    "/fr/abonnement/verification/", "/fr/abonnement/confirme/",
}
ATOM = "{http://www.w3.org/2005/Atom}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
LANGS = {"en", "fr"}
SUBRESOURCE_ATTRS = {
    "img": ("src", "srcset"), "script": ("src",), "iframe": ("src",),
    "source": ("src", "srcset"), "video": ("src", "poster"), "audio": ("src",),
    "embed": ("src",), "object": ("data",),
}


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.canonicals: list[str] = []
        self.og_url = None
        self.hreflang: dict[str, str] = {}
        self.hreflang_dupes: list[str] = []
        self.robots = ""
        self.refresh = None
        self.links: list[str] = []
        self.subresources: list[str] = []
        self.jsonld: list[str] = []
        self._in_jsonld = False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        rel = a.get("rel", "").lower().split()
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "link":
            if "canonical" in rel:
                self.canonicals.append(a.get("href", ""))
            elif "alternate" in rel and a.get("hreflang"):
                code = a["hreflang"]
                if code in self.hreflang and self.hreflang[code] != a.get("href"):
                    self.hreflang_dupes.append(code)
                self.hreflang[code] = a.get("href", "")
            elif "stylesheet" in rel or "icon" in rel or "preload" in rel or "manifest" in rel:
                self.subresources.append(a.get("href", ""))
        elif tag == "meta":
            if a.get("property") == "og:url":
                self.og_url = a.get("content")
            if a.get("name", "").lower() == "robots":
                self.robots = a.get("content", "").lower()
            if a.get("http-equiv", "").lower() == "refresh":
                self.refresh = a.get("content")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_jsonld = True
        if tag in SUBRESOURCE_ATTRS:
            for attr in SUBRESOURCE_ATTRS[tag]:
                value = a.get(attr)
                if value:
                    self.subresources.extend(part.strip().split(" ")[0] for part in value.split(","))

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_jsonld = False

    def handle_data(self, data):
        if self._in_jsonld:
            self.jsonld.append(data)


class Checker:
    def __init__(self, site: Path, site_url: str, baseurl: str, url_map: Path | None,
                 require_complete_map: bool = False):
        self.require_complete_map = require_complete_map
        self.site = site.resolve()
        self.baseurl = "/" + baseurl.strip("/") if baseurl.strip("/") else ""
        self.origin = site_url.rstrip("/") + self.baseurl
        self.host = urlsplit(site_url).netloc
        self.own_hosts = {self.host, "bakodramane.github.io", "aiforstats.org", "www.aiforstats.org"}
        self.url_map = url_map
        self.results: list[tuple[str, list[str], str]] = []
        self.pages: dict[str, Page] = {}
        for file in sorted(self.site.rglob("*.html")):
            page = Page()
            page.feed(file.read_text(encoding="utf-8"))
            self.pages[self.path_of(file)] = page

    # -- helpers -----------------------------------------------------------
    def path_of(self, file: Path) -> str:
        rel = file.relative_to(self.site).as_posix()
        if rel == "index.html":
            return "/"
        if rel.endswith("/index.html"):
            return "/" + rel[: -len("index.html")]
        return "/" + rel

    def url(self, path: str) -> str:
        return self.origin + path

    def local_path(self, url: str) -> str | None:
        """Site path (without baseurl) for an absolute or root-relative URL on this site."""
        parts = urlsplit(url)
        if parts.scheme and parts.scheme not in ("http", "https"):
            return None
        if parts.netloc and parts.netloc != self.host:
            return None
        path = unquote(parts.path)
        if not parts.netloc and not path.startswith("/"):
            return None
        if self.baseurl:
            if path == self.baseurl:
                return "/"
            if not path.startswith(self.baseurl + "/"):
                return None
            path = path[len(self.baseurl):]
        return path or "/"

    def exists(self, path: str) -> bool:
        target = self.site / path.lstrip("/")
        if path.endswith("/"):
            target = target / "index.html"
        return target.is_file()

    def indexable(self) -> list[str]:
        return [p for p, pg in self.pages.items()
                if p != "/404.html" and "noindex" not in pg.robots and not pg.refresh]

    def record(self, name: str, failures: list[str], detail: str = "") -> None:
        self.results.append((name, failures, detail))

    # -- checks ------------------------------------------------------------
    def check_canonical(self):
        failures = []
        for path in self.indexable():
            page = self.pages[path]
            expected = self.url(path)
            if len(page.canonicals) != 1:
                failures.append(f"{path}: {len(page.canonicals)} canonical links")
            elif page.canonicals[0] != expected:
                failures.append(f"{path}: canonical {page.canonicals[0]} != {expected}")
            if page.og_url and page.og_url != expected:
                failures.append(f"{path}: og:url {page.og_url} != {expected}")
            for block in page.jsonld:
                try:
                    data = json.loads(block)
                except json.JSONDecodeError as exc:
                    failures.append(f"{path}: invalid JSON-LD ({exc})")
                    continue
                if data.get("url") and data["url"] != expected:
                    failures.append(f"{path}: JSON-LD url {data['url']} != {expected}")
        self.record("canonical", failures, f"{len(self.indexable())} indexable pages")

    def check_html_lang(self):
        failures = [f"{p}: lang={pg.lang!r}" for p, pg in self.pages.items() if pg.lang not in LANGS]
        self.record("html-lang", failures, f"{len(self.pages)} pages")

    def check_hreflang(self):
        failures = []
        pairs = 0
        for path in self.indexable():
            page = self.pages[path]
            if not page.hreflang:
                continue
            for code in page.hreflang_dupes:
                failures.append(f"{path}: conflicting hreflang={code}")
            langs = {c for c in page.hreflang if c != "x-default"}
            if not langs <= LANGS:
                failures.append(f"{path}: unexpected hreflang codes {sorted(langs - LANGS)}")
            self_url = self.url(path)
            if page.hreflang.get(page.lang) != self_url:
                failures.append(f"{path}: no self-referencing hreflang={page.lang}")
            language_urls = {page.hreflang[c] for c in langs}
            if "x-default" in page.hreflang and page.hreflang["x-default"] not in language_urls:
                failures.append(f"{path}: x-default does not point to a listed alternate")
            for code, href in page.hreflang.items():
                if not href.startswith(self.origin + "/"):
                    failures.append(f"{path}: hreflang={code} not on site origin: {href}")
                    continue
                target = self.local_path(href)
                if code == "x-default":
                    continue
                other = self.pages.get(target or "")
                if other is None:
                    failures.append(f"{path}: hreflang={code} target missing: {href}")
                    continue
                if other.lang != code:
                    failures.append(f"{path}: hreflang={code} points to a page with lang={other.lang}: {href}")
                if other.hreflang != page.hreflang:
                    failures.append(f"{path}: hreflang set not reciprocated by {target}")
            if len(langs) == 2:
                pairs += 1
        self.record("hreflang", failures, f"{pairs} pages in reciprocal en/fr pairs")

    def check_sitemap(self):
        failures = []
        file = self.site / "sitemap.xml"
        try:
            root = ET.parse(file).getroot()
        except (ET.ParseError, FileNotFoundError) as exc:
            self.record("sitemap", [f"sitemap.xml unreadable: {exc}"])
            return
        locs = [el.text.strip() for el in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        listed = set()
        for loc in locs:
            if not loc.startswith(self.origin + "/"):
                failures.append(f"sitemap URL off origin: {loc}")
                continue
            path = self.local_path(loc)
            listed.add(path)
            if not self.exists(path):
                failures.append(f"sitemap URL not built: {loc}")
        if len(listed) != len(locs):
            failures.append("sitemap has duplicate URLs")
        expected = set(self.indexable())
        for path in sorted(expected - listed):
            failures.append(f"indexable page missing from sitemap: {path}")
        for path in sorted(listed - expected):
            if path in self.pages:
                failures.append(f"non-indexable page listed in sitemap: {path}")
        self.record("sitemap", failures, f"{len(locs)} URLs")

    def check_feed(self):
        failures = []
        try:
            root = ET.parse(self.site / "feed.xml").getroot()
        except (ET.ParseError, FileNotFoundError) as exc:
            self.record("feed", [f"feed.xml unreadable: {exc}"])
            return
        if root.tag != ATOM + "feed":
            failures.append("feed.xml is not an Atom feed")
        self_link = root.find(f"{ATOM}link[@rel='self']")
        if self_link is None or self_link.get("href") != self.url("/feed.xml"):
            failures.append(f"feed self link is not {self.url('/feed.xml')}")
        baseline = {}
        baseline_feed_id = None
        baseline_file = BASELINE / "live_blog_feed_entries.csv"
        if baseline_file.exists():
            for row in csv.DictReader(baseline_file.read_text(encoding="utf-8").splitlines()):
                baseline[urlsplit(row["link"]).path.removeprefix("/ai-official-statistics")] = row["entry_id"]
                baseline_feed_id = row["feed_id"]
        if baseline_feed_id and root.findtext(f"{ATOM}id") != baseline_feed_id:
            failures.append(f"feed <id> changed from {baseline_feed_id}")
        ids = []
        entries = root.findall(f"{ATOM}entry")
        for entry in entries:
            link = entry.find(f"{ATOM}link").get("href")
            entry_id = entry.findtext(f"{ATOM}id")
            ids.append(entry_id)
            path = self.local_path(link)
            if not link.startswith(self.origin + "/") or path is None or not self.exists(path):
                failures.append(f"feed entry link not on site or not built: {link}")
                continue
            if entry.get(XML_LANG) not in LANGS:
                failures.append(f"feed entry without xml:lang: {link}")
            content = entry.find(f"{ATOM}content")
            if content is not None and content.get("{http://www.w3.org/XML/1998/namespace}base") != link:
                failures.append(f"feed entry xml:base differs from link: {link}")
            if path in baseline and baseline[path] != entry_id:
                failures.append(f"feed entry ID changed for {path}: {baseline[path]} -> {entry_id}")
            if not entry.findtext(f"{ATOM}published"):
                failures.append(f"feed entry without <published>: {link}")
        if len(ids) != len(set(ids)):
            failures.append("duplicate feed entry IDs")
        kept = sum(1 for e in entries if self.local_path(e.find(f"{ATOM}link").get("href")) in baseline)
        self.record("feed", failures, f"{len(entries)} entries, {kept} baseline IDs compared")

    def check_robots(self):
        failures = []
        file = self.site / "robots.txt"
        if not file.exists():
            self.record("robots", ["robots.txt missing"])
            return
        text = file.read_text(encoding="utf-8")
        if re.search(r"^Disallow:\s*/\s*$", text, re.M):
            failures.append("robots.txt disallows the whole site (preview build?)")
        if f"Sitemap: {self.url('/sitemap.xml')}" not in text:
            failures.append(f"robots.txt does not name {self.url('/sitemap.xml')}")
        noindexed = [p for p, pg in self.pages.items() if "noindex" in pg.robots and p not in NOINDEX_PATHS]
        if noindexed:
            failures.append(f"{len(noindexed)} pages carry robots noindex, e.g. {noindexed[0]}")
        self.record("robots", failures)

    def check_mixed_content(self):
        failures = []
        for path, page in self.pages.items():
            for src in page.subresources:
                if src.startswith("http://"):
                    failures.append(f"{path}: insecure subresource {src}")
            for href in page.links:
                parts = urlsplit(href)
                if parts.scheme == "http" and parts.netloc in self.own_hosts:
                    failures.append(f"{path}: insecure link to own site {href}")
        for name in ("feed.xml", "sitemap.xml", "robots.txt"):
            text = (self.site / name).read_text(encoding="utf-8")
            for host in self.own_hosts:
                if f"http://{host}" in text:
                    failures.append(f"{name}: http:// URL for {host}")
        self.record("mixed-content", failures)

    def check_legacy_origin(self):
        if self.origin == LEGACY_ORIGIN:
            self.record("legacy-origin", [], "skipped: building for the legacy origin itself")
            return
        failures = []
        needles = (LEGACY_ORIGIN, "bakodramane.github.io/ai-official-statistics", "/ai-official-statistics/")
        for file in sorted(self.site.rglob("*")):
            if not file.is_file() or file.suffix not in {".html", ".xml", ".txt", ".css", ".js", ".json"}:
                continue
            text = file.read_text(encoding="utf-8", errors="replace")
            if file.name in ("feed.xml", "feed-en.xml", "feed-fr.xml"):
                text = re.sub(r"<id>[^<]*</id>", "<id/>", text)
            for needle in needles:
                if needle in text:
                    line = text[: text.index(needle)].count("\n") + 1
                    failures.append(f"{file.relative_to(self.site)}:{line}: contains {needle}")
                    break
        self.record("legacy-origin", failures)

    def check_translations(self):
        failures = []
        inventory = load_inventory()
        groups: dict[str, list[dict]] = defaultdict(list)
        grandfathered = baseline_fr_without_prefix()
        for row in inventory:
            if row["kind"] != "post":
                continue
            if row["lang"] not in LANGS:
                failures.append(f"{row['source_path']}: lang={row['lang']!r}")
            if not row["translation_key"]:
                failures.append(f"{row['source_path']}: no translation_key")
                continue
            groups[row["translation_key"]].append(row)
            if row["lang"] == "fr" and not row["url"].startswith("/fr/") and row["url"] not in grandfathered:
                failures.append(f"{row['source_path']}: French post URL {row['url']} is not under /fr/")
        singles = 0
        for key, rows in groups.items():
            langs = sorted(r["lang"] for r in rows)
            if len(langs) != len(set(langs)):
                failures.append(f"translation_key {key}: duplicate languages {langs}")
            elif langs != ["en", "fr"]:
                singles += 1
                failures.append(f"translation_key {key}: only {langs}")
        self.record("translations", failures, f"{len(groups)} translation keys")

    def check_retention(self):
        failures = []
        baseline_file = BASELINE / "jekyll_inventory_main_6465d54.csv"
        rows = list(csv.DictReader(baseline_file.read_text(encoding="utf-8").splitlines()))
        for row in rows:
            if row["kind"] == "post" and not (ROOT / row["source_path"]).exists():
                failures.append(f"baseline source removed: {row['source_path']}")
            if not self.exists(row["url"]):
                failures.append(f"baseline URL no longer built: {row['url']} ({row['source_path']})")
        posts = sum(1 for r in rows if r["kind"] == "post")
        built_posts = sum(1 for r in load_inventory() if r["kind"] == "post")
        self.record("retention", failures, f"{posts} baseline articles, {built_posts} now published")

    def check_url_map(self):
        if not self.url_map:
            self.record("url-map", [], "skipped: no --url-map given")
            return
        failures = []
        rows = list(csv.DictReader(self.url_map.read_text(encoding="utf-8").splitlines()))
        old_urls = {r["old_url"] for r in rows}
        new_paths = set()
        for row in rows:
            if row["scope"] != "blog" or "{path}" in row["new_url"]:
                continue
            new = row["new_url"]
            if not new.startswith(TARGET_ORIGIN + "/"):
                failures.append(f"new_url not on {TARGET_ORIGIN}: {new}")
                continue
            path = unquote(urlsplit(new).path)
            new_paths.add(path)
            if self.origin == TARGET_ORIGIN and not self.exists(path):
                failures.append(f"new_url not built: {new}")
        for line in (BASELINE / "live_blog_sitemap_urls.txt").read_text().split():
            if line not in old_urls:
                failures.append(f"baseline URL not in URL map: {line}")
        unmapped = [p for p in self.indexable() if p not in new_paths] if self.origin == TARGET_ORIGIN else []
        detail = f"{len(rows)} mappings"
        if unmapped and self.require_complete_map:
            failures.extend(f"built page missing from URL map: {p}" for p in unmapped)
        elif unmapped:
            detail += f"; {len(unmapped)} pages published since the map was generated (regenerate before cutover)"
        self.record("url-map", failures, detail)

    def check_orphans(self):
        seen = {"/"}
        queue = deque(["/"])
        while queue:
            current = queue.popleft()
            page = self.pages.get(current)
            if not page:
                continue
            for href in page.links:
                parts = urlsplit(href)
                if not parts.scheme and not parts.netloc and not parts.path.startswith("/"):
                    # relative link: resolve against the current page
                    path = str(Path(current if current.endswith("/") else current.rsplit("/", 1)[0] + "/") / parts.path)
                    if parts.path.endswith("/") and not path.endswith("/"):
                        path += "/"
                else:
                    path = self.local_path(href)
                if path and path in self.pages and path not in seen:
                    seen.add(path)
                    queue.append(path)
        orphans = sorted(set(self.indexable()) - seen)
        self.record("orphans", [f"not linked from the site: {p}" for p in orphans],
                    f"{len(seen)} pages reachable from /")

    def run(self) -> int:
        for check in (self.check_canonical, self.check_html_lang, self.check_hreflang, self.check_sitemap,
                      self.check_feed, self.check_robots, self.check_mixed_content, self.check_legacy_origin,
                      self.check_translations, self.check_retention, self.check_url_map, self.check_orphans):
            check()
        print(f"Migration checks for {self.origin}/ ({len(self.pages)} HTML pages)")
        failed = 0
        for name, failures, detail in self.results:
            status = "FAIL" if failures else "PASS"
            failed += bool(failures)
            print(f"  {status}  {name:<14} {detail}")
            for item in failures[:25]:
                print(f"        - {item}")
            if len(failures) > 25:
                print(f"        … {len(failures) - 25} more")
        print(f"{len(self.results) - failed} passed, {failed} failed")
        return 1 if failed else 0


_INVENTORY: list[dict] | None = None


def load_inventory() -> list[dict]:
    """Current posts/pages as resolved by Jekyll (written by the CI step)."""
    global _INVENTORY
    if _INVENTORY is None:
        path = Path(INVENTORY_PATH)
        _INVENTORY = list(csv.DictReader(path.read_text(encoding="utf-8").splitlines()))
    return _INVENTORY


def baseline_fr_without_prefix() -> set[str]:
    rows = csv.DictReader((BASELINE / "jekyll_inventory_main_6465d54.csv").read_text(encoding="utf-8").splitlines())
    return {r["url"] for r in rows if r["kind"] == "post" and r["lang"] == "fr" and not r["url"].startswith("/fr/")}


INVENTORY_PATH = ""


def main(argv: list[str] | None = None) -> int:
    global INVENTORY_PATH
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("site_dir", type=Path, nargs="?", default=Path("_site"))
    parser.add_argument("--site-url", required=True, help="scheme and host, e.g. https://aiforstats.org")
    parser.add_argument("--baseurl", default="", help="path prefix, e.g. /ai-official-statistics")
    parser.add_argument("--inventory", required=True, type=Path,
                        help="CSV from `bundle exec ruby scripts/jekyll_inventory.rb` for the same config")
    parser.add_argument("--url-map", type=Path, default=ROOT / "docs" / "migration" / "URL_MAP.csv")
    parser.add_argument("--require-complete-map", action="store_true",
                        help="fail if any built page is absent from the URL map (use at cutover)")
    args = parser.parse_args(argv)
    if not re.fullmatch(r"https://[a-z0-9.-]+", args.site_url.rstrip("/")):
        parser.error(f"--site-url must be an https origin without a path, got {args.site_url!r}")
    INVENTORY_PATH = str(args.inventory)
    global _INVENTORY
    _INVENTORY = None
    url_map = args.url_map if args.url_map and args.url_map.exists() else None
    return Checker(args.site_dir, args.site_url, args.baseurl, url_map, args.require_complete_map).run()


if __name__ == "__main__":
    raise SystemExit(main())
