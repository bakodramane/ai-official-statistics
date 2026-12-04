# Test report — aiforstats.org migration preparation

Run on **4 December 2026** in a clean clone of `claude/gifted-davinci-fg2at7` (PR A), Ruby 3.3.6, Python 3.13, Chromium via Playwright. Baseline: `main` at `6465d54`. GitHub Actions results for the pull requests are linked from each PR; the results below are from the local runs.

Status legend: **PASS** measured and met · **FAIL** measured and not met · **NOT VERIFIED** cannot be measured before production cutover or without owner access.

## 1. Commands and exit codes (clean clone, PR A)

| # | Command | Exit | Result |
|---|---|---|---|
| 1 | `bundle install` (from `Gemfile.lock`, `vendor/bundle`) | 0 | github-pages 232, Jekyll 3.10.0 |
| 2 | `JEKYLL_ENV=production bundle exec jekyll build --config _config.yml` | 0 | 146 HTML pages |
| 3 | `check_site_links.py _site --site-url https://bakodramane.github.io --baseurl /ai-official-statistics` | 0 | 5,310 internal links and anchors resolve |
| 4 | `check_migration.py` (current origin) | 0 | 12 passed, 0 failed |
| 5 | `xmllint --noout _site/feed.xml _site/sitemap.xml` | 0 | well-formed |
| 6 | `JEKYLL_ENV=production bundle exec jekyll build --config _config.yml,_config.aiforstats.yml` | 0 | 146 HTML pages |
| 7 | `check_site_links.py _site --site-url https://aiforstats.org` | 0 | 5,310 links resolve |
| 8 | `check_migration.py` (aiforstats.org) | 0 | 12 passed, 0 failed |
| 9 | `xmllint` (aiforstats.org build) | 0 | well-formed |
| 10 | `python3 -W error -m unittest discover -s tests -v` | 0 | 10 tests OK (each check proven to catch its defect) |
| 11 | `python3 scripts/test_weekly_publication.py` | 0 | fixture EN/FR pair: canonicals, switches, hreflang, feed IDs, sitemap; 12/12 checks; 5,377 links |
| 12 | PR B tree: build + `check_migration.py --require-complete-map` | 0 | 12 passed incl. URL map covering all 145 pages |
| 13 | PR B tree checked against the **legacy** origin (negative control) | 1 | 6 failed, as expected — the checks discriminate between origins |
| 14 | PR B vs overlay build (`diff -r`, timestamps ignored) | 0 | identical |
| 15 | Rollback: `git revert` of PR B on a scratch branch | 0 | tree identical to PR A; build + all checks pass for the legacy origin; feed identical to live |
| 16 | Portfolio PR C: build, `check_site_links.py`, `check_migration.py` | 0 | links resolve; 136 stubs forward to aiforstats.org |
| 17 | Portfolio PR C revert on a scratch branch | 0 | tree identical to baseline `2ea0e3c` |
| 18 | Playwright, desktop 1280×900 and iPhone 13 (aiforstats.org build served at `/`) | 0 | 34/34 PASS |
| 19 | `smoke_test_live.py --phase pre` (live legacy site) | 0 | 28 passed |
| 20 | `smoke_test_live.py --phase dns` (live DNS) | 1 | 4 passed, 2 failed (no apex A, no `www` CNAME yet — owner action), 1 not verified (AAAA optional) |

A CI bug was found and fixed during simulation: the origin-resolution step needed `-rdate` to parse `_config.yml`.

## 2. Comparison with the baseline

- **Articles**: 124 published before, 124 after (62 EN/FR pairs); 4 unpublished drafts untouched; every baseline source file and URL still built (`retention` check).
- **Production build under PR A vs `main`**: ignoring blank lines, only three files differ — `weekly-monitor/index.html` (non-reciprocal hreflang removed), `robots.txt` (explicit `Allow: /` added) and `feed.xml` (formatting only).
- **Feed**: PR A output equals the live feed entry by entry (feed ID, self link, title, entry IDs, links, dates, titles, content, `xml:base`, summaries, categories). aiforstats.org build: identical IDs; only links, `xml:base` and `self` change.
- **Sitemap**: live (145 URLs) = baseline build = inventory; aiforstats.org build lists the same 145 paths on the new origin.
- **Portfolio**: built output differs from baseline only in blog URLs, the latest-articles regular expression, `robots.txt` and `feed.xml`; same file set (157 files).

## 3. Browser checks (Playwright, aiforstats.org build)

PASS on desktop and mobile: home EN/FR, article EN/FR, archive, Weekly Monitor and 404 load; FR switch opens the paired French article and EN returns; `<html lang="fr">` on French article; first Tab focuses the skip link and Enter moves to `#main-content`; archive search ("imputation": 10 of 124 shown) and language filter (62 of 124); body text contrast 21:1; no console errors; no insecure requests. Screenshots reviewed for the French article (desktop) and English home (mobile): styles and fonts load at the domain root.

Not run: automated Lighthouse performance audit, screen-reader testing (NOT VERIFIED).

## 4. Acceptance gates

### Pre-cutover (repository)

| Gate | Status | Evidence |
|---|---|---|
| 100 % of baseline articles retained | **PASS** | 124/124, `retention` |
| No unexplained missing assets or translations | **PASS** | 62/62 pairs; 5 static assets present; `translations` |
| Zero broken internal links in the release build | **PASS** | 5,310/5,310 (both origins) |
| No mixed content | **PASS** | `mixed-content`; browser: no insecure requests |
| Valid sitemap and feeds | **PASS** | `xmllint`; `sitemap`, `feed` |
| No unintended legacy canonical references | **PASS** | `canonical`, `legacy-origin` (feed IDs intentionally exempt) |
| Reciprocal hreflang for all paired articles | **PASS** | 144 pages in reciprocal pairs |
| Self-canonical on every indexable page | **PASS** | 145/145 |
| Complete URL map | **PASS** | 437 rows; all 145 baseline URLs and all built pages covered |
| No unrelated changes to the personal site | **PASS** | built-output diff (section 2) |
| Representative weekly EN/FR publication | **PASS** | fixture rehearsal |
| Successful PR checks (GitHub Actions) | **See PR** | Runs are triggered by opening the PRs; check status on each PR before merging |
| Tested rollback plan | **PASS** (repository mechanics) / **NOT VERIFIED** (Pages settings and DNS) | rows 15, 17 |

### Post-cutover (live) — all NOT VERIFIED until the owner cuts over

| Gate | Status | How to verify |
|---|---|---|
| DNS records correct | NOT VERIFIED (currently FAIL: records absent) | `smoke_test_live.py --phase dns` |
| Valid TLS for apex and www | NOT VERIFIED | `--phase post` |
| HTTP→HTTPS, www→apex, github.io→aiforstats.org 301s, one hop | NOT VERIFIED | `--phase post --all` |
| Query strings preserved by GitHub's redirect | NOT VERIFIED | `--phase post` |
| HTTP 404 for missing pages | NOT VERIFIED | `--phase post` |
| Live canonicals on aiforstats.org | NOT VERIFIED | `--phase post` |
| Feeds reachable, no duplicate items in a reader | NOT VERIFIED | `--phase post`, manual reader check |
| Sample weekly publication via the real automation | NOT VERIFIED | first Monday after cutover |

**Conclusion**: repository-side work is **READY FOR REVIEW**. Production cutover is **not** recommended until the post-cutover gates can be exercised under the checklist, with the rollback procedure at hand.
