#!/usr/bin/env python3
"""Live smoke test for the aiforstats.org cutover. Read-only; standard library only.

    python3 scripts/smoke_test_live.py --phase pre     # before cutover: legacy site healthy
    python3 scripts/smoke_test_live.py --phase dns     # after DNS records, before activation merge
    python3 scripts/smoke_test_live.py --phase post    # after cutover: new site, TLS, redirects
    python3 scripts/smoke_test_live.py --phase post --all   # every mapped URL in URL_MAP.csv

DNS is resolved with DNS-over-HTTPS (cloudflare-dns.com) so results do not depend
on a local resolver cache. Each check prints PASS, FAIL or NOT VERIFIED; the exit
code is 1 if anything failed. Requests are rate-limited (~5 per second).
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import socket
import ssl
import string
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
APEX = "aiforstats.org"
TARGET = f"https://{APEX}"
LEGACY = "https://bakodramane.github.io/ai-official-statistics"
PAGES_A = {"185.199.108.153", "185.199.109.153", "185.199.110.153", "185.199.111.153"}
PAGES_AAAA = {"2606:50c0:8000::153", "2606:50c0:8001::153", "2606:50c0:8002::153", "2606:50c0:8003::153"}
SAMPLE = ["/", "/fr/accueil/", "/archive/", "/archive-fr/", "/en/", "/fr/", "/about/",
          "/2026/11/30/ai-statistics-crop-maps-imputation/",
          "/fr/2026/11/30/ia-statistique-cartes-cultures-imputation/",
          "/2025/09/08/weekly-update-on-ai-tools-for-surveys-and-administrative-data-datawrangler-anoth/",
          "/2026/06/03/weekly-update-on-ai-tools-for-surveys-and-administrative-data-fr/",
          "/feed.xml", "/sitemap.xml", "/assets/main.css", "/assets/img/social-preview.png"]
UA = {"User-Agent": "aiforstats-migration-smoke-test"}
results: list[tuple[str, str, str]] = []


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def record(status: str, name: str, detail: str = "") -> None:
    results.append((status, name, detail))
    print(f"{status:<13} {name}{' — ' + detail if detail else ''}", flush=True)


def check(name: str, ok: bool, detail: str = "") -> None:
    record("PASS" if ok else "FAIL", name, detail)


def fetch(url: str) -> tuple[int, dict, bytes]:
    time.sleep(0.2)
    try:
        response = OPENER.open(urllib.request.Request(url, headers=UA), timeout=30)
        return response.status, dict(response.headers), response.read()
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers), err.read()


def doh(name: str, rtype: str) -> list[str]:
    url = f"https://cloudflare-dns.com/dns-query?name={name}&type={rtype}"
    request = urllib.request.Request(url, headers={**UA, "accept": "application/dns-json"})
    data = json.load(urllib.request.urlopen(request, timeout=20))
    wanted = {"A": 1, "NS": 2, "CNAME": 5, "TXT": 16, "AAAA": 28, "CAA": 257}[rtype]
    return [a["data"].rstrip(".").strip('"') for a in data.get("Answer", []) if a["type"] == wanted]


def header(headers: dict, key: str) -> str:
    return next((v for k, v in headers.items() if k.lower() == key), "")


def canonical_of(body: bytes) -> str:
    match = re.search(rb'<link rel="canonical" href="([^"]+)"', body)
    return match.group(1).decode() if match else ""


def phase_pre() -> None:
    for path in SAMPLE:
        status, _, body = fetch(LEGACY + path)
        check(f"legacy {path} serves 200", status == 200, str(status))
        if path.endswith("/"):
            check(f"legacy {path} canonical on legacy origin", canonical_of(body) == LEGACY + path,
                  canonical_of(body))
    status, _, _ = fetch(LEGACY + "/this-page-does-not-exist/")
    check("legacy unknown path returns 404", status == 404, str(status))
    status, headers, _ = fetch(LEGACY)
    check("legacy root without slash 301s", status == 301, header(headers, "location"))


def phase_dns() -> None:
    ns = doh(APEX, "NS")
    check("nameservers are Cloudflare", bool(ns) and all(n.endswith(".ns.cloudflare.com") for n in ns), ", ".join(ns))
    a = set(doh(APEX, "A"))
    check("apex A records are exactly GitHub Pages", a == PAGES_A, ", ".join(sorted(a)) or "none")
    aaaa = set(doh(APEX, "AAAA"))
    if aaaa:
        check("apex AAAA records are exactly GitHub Pages", aaaa == PAGES_AAAA, ", ".join(sorted(aaaa)))
    else:
        record("NOT VERIFIED", "apex AAAA records", "none published (optional)")
    www = doh(f"www.{APEX}", "CNAME")
    check("www CNAME points to bakodramane.github.io", www == ["bakodramane.github.io"], ", ".join(www) or "none")
    txt = doh(f"_github-pages-challenge-bakodramane.{APEX}", "TXT")
    check("GitHub Pages verification TXT retained", bool(txt), "present" if txt else "missing")
    caa = doh(APEX, "CAA")
    if caa:
        check("CAA permits Let's Encrypt", any("letsencrypt.org" in c for c in caa), "; ".join(caa))
    else:
        record("PASS", "no CAA records (any CA may issue)")
    probe = "".join(random.choices(string.ascii_lowercase, k=12)) + "." + APEX
    check("no wildcard record", not doh(probe, "A") and not doh(probe, "CNAME"), probe)


def certificate_names(host: str) -> tuple[list[str], str]:
    context = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=20) as sock:
        with context.wrap_socket(sock, server_hostname=host) as tls:
            cert = tls.getpeercert()
    names = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
    return names, cert.get("notAfter", "")


def phase_post(all_urls: bool) -> None:
    phase_dns()
    for host in (APEX, f"www.{APEX}"):
        try:
            names, expiry = certificate_names(host)
            check(f"valid TLS certificate for {host}", host in names, f"SAN {names}, expires {expiry}")
        except (ssl.SSLError, OSError) as err:
            check(f"valid TLS certificate for {host}", False, str(err))
    status, headers, _ = fetch(f"http://{APEX}/archive/")
    check("http:// redirects to https:// (Enforce HTTPS)",
          status in (301, 308) and header(headers, "location") == f"{TARGET}/archive/",
          f"{status} {header(headers, 'location')}")
    status, headers, _ = fetch(f"https://www.{APEX}/archive/?q=x")
    location = header(headers, "location")
    check("www redirects to apex", status in (301, 308) and location.startswith(f"{TARGET}/archive/"),
          f"{status} {location}")

    for path in SAMPLE:
        status, headers, body = fetch(TARGET + path)
        check(f"new {path} serves 200", status == 200, str(status))
        if path.endswith("/"):
            check(f"new {path} self-canonical", canonical_of(body) == TARGET + path, canonical_of(body))
        status, headers, _ = fetch(LEGACY + path)
        location = header(headers, "location")
        check(f"legacy {path} 301s to the same path", status == 301 and location == TARGET + path,
              f"{status} {location}")
    status, headers, _ = fetch(LEGACY + "/archive/?utm_source=test")
    location = header(headers, "location")
    if status == 301 and location == f"{TARGET}/archive/?utm_source=test":
        record("PASS", "legacy redirect keeps the query string", location)
    else:
        record("NOT VERIFIED", "legacy redirect keeps the query string", f"{status} {location}")
    status, _, _ = fetch(TARGET + "/this-page-does-not-exist/")
    check("unknown path returns HTTP 404 (no soft 404)", status == 404, str(status))
    status, headers, body = fetch(TARGET + "/feed.xml")
    check("feed reachable as XML", status == 200 and "xml" in header(headers, "content-type"),
          header(headers, "content-type"))
    check("feed self link on new origin", f'href="{TARGET}/feed.xml" rel="self"'.encode() in body)
    check("feed keeps its legacy <id>", f"<id>{LEGACY}/feed.xml</id>".encode() in body)
    status, _, body = fetch(TARGET + "/robots.txt")
    check("robots.txt allows crawling and names the sitemap",
          status == 200 and b"Disallow: /\n" not in body and f"Sitemap: {TARGET}/sitemap.xml".encode() in body)
    status, headers, _ = fetch(LEGACY + "/feed.xml")
    check("legacy feed URL 301s to the new feed", status == 301 and header(headers, "location") == f"{TARGET}/feed.xml",
          header(headers, "location"))

    rows = list(csv.DictReader((ROOT / "docs" / "migration" / "URL_MAP.csv").read_text(encoding="utf-8").splitlines()))
    stubs = [r for r in rows if r["scope"] == "portfolio" and r["type"].startswith("legacy-")]
    for row in stubs if all_urls else stubs[:5]:
        status, _, body = fetch(row["old_url"])
        target = re.search(rb'content="0;url=([^"]+)"', body)
        target = target.group(1).decode() if target else ""
        legacy_target = row["new_url"].replace(TARGET, LEGACY)
        check(f"portfolio stub {urlsplit(row['old_url']).path} forwards",
              status == 200 and target in (row["new_url"], legacy_target), f"{status} -> {target}")
    if all_urls:
        blog = [r for r in rows if r["scope"] == "blog" and "{path}" not in r["new_url"]
                and r["type"] in ("article", "page", "feed", "sitemap", "asset")]
        bad = 0
        for row in blog:
            status, headers, _ = fetch(row["old_url"])
            if not (status == 301 and header(headers, "location") == row["new_url"]):
                bad += 1
                record("FAIL", f"mapped redirect {row['old_url']}", f"{status} {header(headers, 'location')}")
            status, _, _ = fetch(row["new_url"])
            if status != 200:
                bad += 1
                record("FAIL", f"mapped target {row['new_url']}", str(status))
        check(f"all {len(blog)} mapped blog URLs redirect in one hop and resolve", bad == 0, f"{bad} problems")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--phase", choices=("pre", "dns", "post"), required=True)
    parser.add_argument("--all", action="store_true", help="post phase: test every mapped URL")
    args = parser.parse_args()
    {"pre": phase_pre, "dns": phase_dns, "post": lambda: phase_post(args.all)}[args.phase]()
    failed = sum(1 for status, _, _ in results if status == "FAIL")
    unverified = sum(1 for status, _, _ in results if status == "NOT VERIFIED")
    print(f"\n{len(results) - failed - unverified} passed, {failed} failed, {unverified} not verified")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
