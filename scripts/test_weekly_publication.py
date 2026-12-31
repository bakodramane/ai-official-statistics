#!/usr/bin/env python3
"""Rehearse a weekly bilingual publication against the target domain.

Copies the site source to a temporary directory, adds the EN/FR fixture pair
from tests/fixtures/weekly/ (dated 2099, never copied into _posts), builds it
for https://aiforstats.org, then asserts what the weekly automation relies on:
paired URLs, language switches, reciprocal hreflang, feed entries with new
IDs alongside unchanged legacy IDs, sitemap entries, and all release checks.

    python3 scripts/test_weekly_publication.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "weekly"
ORIGIN = "https://aiforstats.org"
EN_PATH = "/2099/01/05/test-fixture-weekly-update/"
FR_PATH = "/fr/2099/01/05/test-fixture-veille-hebdomadaire/"
ATOM = "{http://www.w3.org/2005/Atom}"
SKIP = {".git", "_site", ".jekyll-cache", ".sass-cache", "vendor", ".bundle", "node_modules", "tests", "docs"}


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess:
    print("$", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=ROOT, check=True, text=True, **kwargs)


def main() -> int:
    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="weekly-fixture-") as tmp:
        src = Path(tmp) / "src"
        dest = Path(tmp) / "site"
        shutil.copytree(ROOT, src, ignore=lambda d, names: [n for n in names if Path(d) == ROOT and n in SKIP])
        for fixture in FIXTURES.glob("*.md"):
            shutil.copy(fixture, src / "_posts" / fixture.name)
        # Exercise legacy Atom IDs even after older posts leave the production feed window.
        feed_config = Path(tmp) / "feed-config.yml"
        post_file_count = sum(path.is_file() for path in (src / "_posts").rglob("*"))
        feed_config.write_text(f"feed:\n  posts_limit: {post_file_count}\n", encoding="utf-8")
        configs = f"{src / '_config.yml'},{src / '_config.aiforstats.yml'},{feed_config}"
        run(["bundle", "exec", "jekyll", "build", "--quiet", "--future", "--source", str(src),
             "--destination", str(dest), "--config", configs])
        inventory = Path(tmp) / "inventory.csv"
        with inventory.open("w") as handle:
            run(["bundle", "exec", "ruby", "scripts/jekyll_inventory.rb", configs, str(src), "--future"],
                stdout=handle, stderr=subprocess.DEVNULL)

        en_html = (dest / EN_PATH.strip("/") / "index.html").read_text(encoding="utf-8")
        fr_html = (dest / FR_PATH.strip("/") / "index.html").read_text(encoding="utf-8")
        if f'<link rel="canonical" href="{ORIGIN}{EN_PATH}"' not in en_html:
            failures.append("English fixture lacks its aiforstats.org canonical URL")
        if f'<link rel="canonical" href="{ORIGIN}{FR_PATH}"' not in fr_html:
            failures.append("French fixture lacks its aiforstats.org canonical URL")
        if not re.search(rf'class="language-switch__link" href="{re.escape(FR_PATH)}"', en_html):
            failures.append("English fixture's FR switch does not open the French article")
        if not re.search(rf'class="language-switch__link" href="{re.escape(EN_PATH)}"', fr_html):
            failures.append("French fixture's EN switch does not open the English article")
        if f'class="post-translation" href="{FR_PATH}"' not in en_html:
            failures.append("English fixture lacks the 'Lire en français' link")
        for html, lang in ((en_html, "en"), (fr_html, "fr")):
            if f'<html lang="{lang}">' not in html:
                failures.append(f"{lang} fixture has the wrong <html lang>")
            for code, path in (("en", EN_PATH), ("fr", FR_PATH)):
                if f'hreflang="{code}" href="{ORIGIN}{path}"' not in html:
                    failures.append(f"{lang} fixture lacks hreflang={code}")

        feed = ET.parse(dest / "feed.xml").getroot()
        entries = {e.find(f"{ATOM}link").get("href"): e for e in feed.findall(f"{ATOM}entry")}
        for path, lang in ((EN_PATH, "en"), (FR_PATH, "fr")):
            entry = entries.get(ORIGIN + path)
            if entry is None:
                failures.append(f"feed lacks the {lang} fixture")
                continue
            if not entry.findtext(f"{ATOM}id").startswith(ORIGIN + "/"):
                failures.append(f"new {lang} entry should use an aiforstats.org ID")
            if entry.get("{http://www.w3.org/XML/1998/namespace}lang") != lang:
                failures.append(f"{lang} fixture entry lacks xml:lang")
        legacy = [e for e in entries.values() if e.findtext(f"{ATOM}id").startswith("https://bakodramane.github.io/")]
        if not legacy:
            failures.append("older feed entries should keep their legacy IDs")

        # The per-language feeds drive the Brevo newsletters, which need RSS 2.0:
        # one language each, every item with the fields the email template uses.
        for path, lang in ((EN_PATH, "en"), (FR_PATH, "fr")):
            rss = ET.parse(dest / f"feed-{lang}.xml").getroot()
            items = rss.findall("channel/item")
            if rss.tag != "rss" or rss.get("version") != "2.0" or rss.findtext("channel/language") != lang:
                failures.append(f"feed-{lang}.xml is not an RSS 2.0 feed in {lang}")
            expected = {link for link, entry in entries.items()
                        if entry.get("{http://www.w3.org/XML/1998/namespace}lang") == lang}
            if ORIGIN + path not in expected or {item.findtext("link") for item in items} != expected:
                failures.append(f"feed-{lang}.xml does not list exactly the {lang} posts of feed.xml")
            for item in items:
                if not all(item.findtext(tag) for tag in ("title", "link", "description", "pubDate", "guid")):
                    failures.append(f"feed-{lang}.xml item lacks a field: {item.findtext('link')}")

        sitemap = (dest / "sitemap.xml").read_text(encoding="utf-8")
        for path in (EN_PATH, FR_PATH):
            if f"<loc>{ORIGIN}{path}</loc>" not in sitemap:
                failures.append(f"sitemap lacks {path}")

        checks = subprocess.run([sys.executable, "scripts/check_migration.py", str(dest), "--site-url", ORIGIN,
                                 "--inventory", str(inventory)], cwd=ROOT, text=True)
        if checks.returncode:
            failures.append("release checks failed on the fixture build")
        links = subprocess.run([sys.executable, "scripts/check_site_links.py", str(dest), "--site-url", ORIGIN],
                               cwd=ROOT, text=True)
        if links.returncode:
            failures.append("internal link check failed on the fixture build")

    if failures:
        print("Weekly publication rehearsal FAILED:", *failures, sep="\n  - ", file=sys.stderr)
        return 1
    print("Weekly publication rehearsal passed: EN/FR pair, switches, hreflang, feed, sitemap and checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
