"""Unit tests for scripts/check_migration.py: each check must catch its defect.

    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_migration", ROOT / "scripts" / "check_migration.py")
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)

ORIGIN = "https://aiforstats.org"


def page(path: str, lang: str = "en", canonical: str | None = None, alternates: dict | None = None,
         body: str = "", head: str = "") -> str:
    canonical = canonical if canonical is not None else ORIGIN + path
    links = "".join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in (alternates or {}).items())
    return textwrap.dedent(f"""\
        <!DOCTYPE html><html lang="{lang}"><head>
        <link rel="canonical" href="{canonical}">{links}{head}</head>
        <body>{body}</body></html>""")


class SiteCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.site = Path(self.tmp.name)
        self.write("index.html", page("/", body='<a href="/a/">A</a> <a href="/fr/a/">FR</a>'))
        pair = {"en": ORIGIN + "/a/", "fr": ORIGIN + "/fr/a/", "x-default": ORIGIN + "/a/"}
        self.write("a/index.html", page("/a/", alternates=pair))
        self.write("fr/a/index.html", page("/fr/a/", lang="fr", alternates=pair))
        self.write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n")
        self.write_sitemap(["/", "/a/", "/fr/a/"])
        self.write_feed("https://bakodramane.github.io/ai-official-statistics/a")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        target = self.site / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def write_sitemap(self, paths):
        locs = "".join(f"<url><loc>{ORIGIN}{p}</loc></url>" for p in paths)
        self.write("sitemap.xml", '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                   f"{locs}</urlset>")

    def write_feed(self, entry_id: str):
        self.write("feed.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><id>https://bakodramane.github.io/ai-official-statistics/feed.xml</id>
<link href="{ORIGIN}/feed.xml" rel="self"/>
<entry xml:lang="en"><link href="{ORIGIN}/a/"/><id>{entry_id}</id><published>2026-01-01T00:00:00+00:00</published>
<content type="html" xml:base="{ORIGIN}/a/">x</content></entry></feed>""")

    def checker(self) -> "cm.Checker":
        return cm.Checker(self.site, ORIGIN, "", None)

    def failures(self, method: str) -> list[str]:
        checker = self.checker()
        getattr(checker, method)()
        return checker.results[-1][1]


class CheckTests(SiteCase):
    def test_clean_fixture_passes(self):
        for method in ("check_canonical", "check_html_lang", "check_hreflang", "check_sitemap",
                       "check_robots", "check_mixed_content", "check_legacy_origin", "check_orphans"):
            with self.subTest(method=method):
                self.assertEqual(self.failures(method), [])

    def test_canonical_on_legacy_origin_is_caught(self):
        self.write("a/index.html", page("/a/", canonical="https://bakodramane.github.io/ai-official-statistics/a/"))
        self.assertTrue(any("canonical" in f for f in self.failures("check_canonical")))

    def test_non_reciprocal_hreflang_is_caught(self):
        self.write("fr/a/index.html", page("/fr/a/", lang="fr", alternates={
            "en": ORIGIN + "/", "fr": ORIGIN + "/fr/a/"}))
        self.assertTrue(any("not reciprocated" in f for f in self.failures("check_hreflang")))

    def test_hreflang_to_missing_page_is_caught(self):
        self.write("a/index.html", page("/a/", alternates={"en": ORIGIN + "/a/", "fr": ORIGIN + "/fr/gone/"}))
        self.assertTrue(any("target missing" in f for f in self.failures("check_hreflang")))

    def test_sitemap_gaps_and_strays_are_caught(self):
        self.write_sitemap(["/", "/a/", "/missing/"])
        failures = self.failures("check_sitemap")
        self.assertTrue(any("not built" in f for f in failures))
        self.assertTrue(any("missing from sitemap: /fr/a/" in f for f in failures))

    def test_preview_robots_is_caught(self):
        self.write("robots.txt", "User-agent: *\nDisallow: /\n")
        self.assertTrue(self.failures("check_robots"))

    def test_mixed_content_is_caught(self):
        self.write("index.html", page("/", body='<img src="http://example.org/x.png"> <a href="/a/">A</a>'
                                            ' <a href="/fr/a/">F</a>'))
        self.assertTrue(any("insecure subresource" in f for f in self.failures("check_mixed_content")))

    def test_legacy_origin_leak_is_caught_but_feed_ids_are_exempt(self):
        self.assertEqual(self.failures("check_legacy_origin"), [])
        self.write("a/index.html", page("/a/", body='<a href="https://bakodramane.github.io/ai-official-statistics/x/">x</a>'))
        self.assertTrue(self.failures("check_legacy_origin"))

    def test_feed_id_change_is_caught(self):
        self.write_feed(ORIGIN + "/a")  # baseline has no /a/ entry, so this alone passes
        self.assertEqual([f for f in self.failures("check_feed") if "ID changed" in f], [])
        baseline = (cm.BASELINE / "live_blog_feed_entries.csv").read_text().splitlines()[1].split(",")
        path = baseline[2].replace("https://bakodramane.github.io/ai-official-statistics", "")
        self.write(path.strip("/") + "/index.html", page(path))
        self.write("feed.xml", f"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<id>{baseline[0]}</id><link href="{ORIGIN}/feed.xml" rel="self"/>
<entry xml:lang="en"><link href="{ORIGIN}{path}"/><id>{ORIGIN}{path}</id>
<published>2026-01-01T00:00:00+00:00</published></entry></feed>""")
        self.assertTrue(any("ID changed" in f for f in self.failures("check_feed")))

    def test_orphan_page_is_caught(self):
        self.write("lost/index.html", page("/lost/"))
        self.assertTrue(any("/lost/" in f for f in self.failures("check_orphans")))


if __name__ == "__main__":
    unittest.main()
