#!/usr/bin/env python3
"""Generate docs/migration/URL_MAP.csv: every historical URL and where it goes.

Deterministic: the same inputs always produce the same file, so CI can detect
drift with `git diff --exit-code`. Inputs:
  * a Jekyll inventory CSV (scripts/jekyll_inventory.rb) for the current tree;
  * docs/migration/baseline/* captured from the live sites on 2026-12-04;
  * non-page files in a built _site (feeds, assets, robots, sitemap).

    bundle exec ruby scripts/jekyll_inventory.rb > /tmp/inventory.csv
    bundle exec jekyll build --config _config.yml,_config.aiforstats.yml
    python3 scripts/generate_url_map.py --inventory /tmp/inventory.csv --site _site
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "docs" / "migration" / "baseline"
LEGACY_BLOG = "https://bakodramane.github.io/ai-official-statistics"
PORTFOLIO = "https://bakodramane.github.io"
TARGET = "https://aiforstats.org"

GH_301 = ("GitHub Pages HTTP 301 from the project github.io URL to the custom domain, "
          "path preserved (platform behaviour; verify after cutover)")
PORTFOLIO_STUB = ("Static forwarding page on bakodramane.github.io: meta refresh 0 + JavaScript "
                  "location.replace (keeps query and fragment) + rel=canonical, noindex. Client-side, not HTTP 301")
FIELDS = ["scope", "type", "lang", "translation_key", "date", "source_path", "title",
          "old_url", "new_url", "redirect_mechanism", "hops_after_cutover", "notes"]


def rows_for(inventory: Path, site: Path | None) -> list[dict]:
    rows: list[dict] = []
    items = list(csv.DictReader(inventory.read_text(encoding="utf-8").splitlines()))
    for item in items:
        if item["url"] == "/404.html":
            continue
        kind = "article" if item["kind"] == "post" else "page"
        rows.append({
            "scope": "blog", "type": kind, "lang": item["lang"], "translation_key": item["translation_key"],
            "date": item["date"], "source_path": item["source_path"], "title": item["title"],
            "old_url": LEGACY_BLOG + item["url"], "new_url": TARGET + item["url"],
            "redirect_mechanism": GH_301, "hops_after_cutover": "1", "notes": "",
        })
        if item["url"].endswith("/") and item["url"] != "/":
            rows.append({
                "scope": "blog", "type": f"{kind}-no-trailing-slash", "lang": item["lang"],
                "translation_key": item["translation_key"], "date": item["date"],
                "source_path": item["source_path"], "title": item["title"],
                "old_url": LEGACY_BLOG + item["url"].rstrip("/"), "new_url": TARGET + item["url"],
                "redirect_mechanism": GH_301 + "; then GitHub Pages 301 adding the trailing slash",
                "hops_after_cutover": "2 (expected; verify)",
                "notes": "Pre-cutover: one 301 to the slash form (observed 2026-12-04)",
            })
    rows.append({
        "scope": "blog", "type": "home-no-trailing-slash", "lang": "en", "translation_key": "", "date": "",
        "source_path": "index.md", "title": "Homepage without trailing slash",
        "old_url": LEGACY_BLOG, "new_url": TARGET + "/", "redirect_mechanism": GH_301,
        "hops_after_cutover": "1-2 (verify)", "notes": "Pre-cutover: 301 to /ai-official-statistics/ (observed)",
    })
    if site:
        for file in sorted(site.rglob("*")):
            rel = "/" + file.relative_to(site).as_posix()
            if not file.is_file() or file.suffix == ".html" or rel == "/CNAME":
                continue
            kind = {"/feed.xml": "feed", "/sitemap.xml": "sitemap", "/robots.txt": "robots"}.get(rel, "asset")
            note = ""
            if kind == "feed":
                note = ("Atom feed and entry IDs kept unchanged (feed_migration in _config.yml); "
                        "readers follow the 301 and do not re-show existing items")
            if kind == "robots":
                note = "Old path was never consulted by crawlers (robots.txt is host-level); new file is authoritative"
            rows.append({
                "scope": "blog", "type": kind, "lang": "", "translation_key": "", "date": "",
                "source_path": rel.lstrip("/"), "title": "",
                "old_url": LEGACY_BLOG + rel, "new_url": TARGET + rel,
                "redirect_mechanism": GH_301, "hops_after_cutover": "1", "notes": note,
            })
    rows.append({
        "scope": "blog", "type": "www-host", "lang": "", "translation_key": "", "date": "", "source_path": "",
        "title": "www variant (any path)", "old_url": "https://www.aiforstats.org/{path}",
        "new_url": TARGET + "/{path}",
        "redirect_mechanism": "GitHub Pages automatic www -> apex redirect when the www CNAME record exists",
        "hops_after_cutover": "1", "notes": "Pattern row; tested by scripts/smoke_test_live.sh",
    })
    rows.append({
        "scope": "blog", "type": "http-scheme", "lang": "", "translation_key": "", "date": "", "source_path": "",
        "title": "Plain HTTP (any path)", "old_url": "http://aiforstats.org/{path}", "new_url": TARGET + "/{path}",
        "redirect_mechanism": "GitHub Pages HTTPS redirect once 'Enforce HTTPS' is ticked",
        "hops_after_cutover": "1", "notes": "Pattern row",
    })
    for item in csv.DictReader((BASELINE / "portfolio_legacy_routes.csv").read_text(encoding="utf-8").splitlines()):
        rows.append({
            "scope": "portfolio", "type": "legacy-article" if "/posts/" in item["source_path"] else "legacy-page",
            "lang": item["lang"], "translation_key": "", "date": "",
            "source_path": "bakodramane.github.io/" + item["source_path"], "title": item["title"],
            "old_url": PORTFOLIO + item["route"], "new_url": TARGET + item["blog_target"],
            "redirect_mechanism": PORTFOLIO_STUB,
            "hops_after_cutover": "2 until the portfolio PR merges, then 1",
            "notes": "Stub currently forwards to the github.io blog URL, which then 301s to aiforstats.org",
        })
    rows.append({
        "scope": "portfolio", "type": "legacy-feed", "lang": "en", "translation_key": "", "date": "",
        "source_path": "bakodramane.github.io/feed.xml", "title": "Pre-split portfolio blog feed",
        "old_url": PORTFOLIO + "/feed.xml", "new_url": TARGET + "/feed.xml",
        "redirect_mechanism": "None possible on GitHub Pages: Atom move notice served at the old URL",
        "hops_after_cutover": "n/a", "notes": "Portfolio PR adds a dated notice entry naming the new feed",
    })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--site", type=Path, help="built _site, to include feeds and assets")
    parser.add_argument("--output", type=Path, default=ROOT / "docs" / "migration" / "URL_MAP.csv")
    args = parser.parse_args()
    rows = rows_for(args.inventory, args.site)
    rows.sort(key=lambda r: (r["scope"], r["old_url"]))
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} mappings to {args.output.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
