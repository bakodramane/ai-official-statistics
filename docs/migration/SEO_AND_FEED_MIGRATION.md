# SEO and feed migration

## What the site emits after activation

Verified on the `_config.yml,_config.aiforstats.yml` build by `scripts/check_migration.py` (all checks PASS; see [TEST_REPORT.md](TEST_REPORT.md)).

| Signal | After activation |
|---|---|
| Canonical | One absolute self-canonical per indexable page, `https://aiforstats.org/<path>` (145 pages) |
| `og:url`, JSON-LD `url` | Equal to the canonical |
| `og:image`, JSON-LD `logo` | `https://aiforstats.org/assets/img/social-preview.png` (relative in config, so they follow the origin) |
| `<html lang>` | `en` or `fr` on every page |
| hreflang | 62 article pairs via `translation_key`; 10 page pairs via `translation_en`/`translation_fr`; `x-default` = English version. Emitted only when reciprocal (checked). `/weekly-monitor/` no longer declares a non-reciprocal French alternate; its visible FR switch still opens `/fr/`. |
| Sitemap | `https://aiforstats.org/sitemap.xml`: exactly the 145 indexable pages; `404.html`, feed and robots excluded |
| robots.txt | `https://aiforstats.org/robots.txt` — `Allow: /` and `Sitemap: https://aiforstats.org/sitemap.xml`. Becomes the first robots.txt crawlers actually read for the blog (the old one sat under a sub-path). |
| Preview builds | Add `_config.preview.yml`: `noindex, nofollow` meta and `Disallow: /`. CI builds are never published, so production is never affected. |
| Structured data | jekyll-seo-tag `BlogPosting` (articles) and `WebPage`/`WebSite`, author Dramane Bako. No organisation credentials or FAO affiliation are claimed; the existing "Views are personal" disclaimers remain. |

## Feed continuity

**Endpoint**: `/feed.xml` keeps its path. Old subscribers at `https://bakodramane.github.io/ai-official-statistics/feed.xml` follow GitHub's 301; well-behaved readers update the stored URL on a permanent redirect.

**Identifiers**: `feed.xml` in the repository replaces jekyll-feed's generated template (the plugin skips generation when the file exists). It reproduces jekyll-feed 0.17 output with one rule:

- the feed `<id>` stays `https://bakodramane.github.io/ai-official-statistics/feed.xml`;
- each entry dated on or before `feed_migration.legacy_ids_until` (currently `2026-11-30`) keeps `https://bakodramane.github.io/ai-official-statistics<post.id>` as its `<id>`;
- later entries use `https://aiforstats.org<post.id>`;
- `<link>`, `xml:base` and `rel="self"` always use the live origin, so every link is absolute and current.

Atom IDs are permanent identifiers, not links (RFC 4287 §4.2.6), so retaining them is correct. Readers therefore do **not** re-show the 10 existing items after the move.

**Evidence**: under the current configuration the feed is semantically identical to the live feed (feed ID, self link, titles, IDs, links, dates, content, summaries and categories compared entry by entry). Under the target configuration only `link`, `xml:base` and `self` change. CI compares IDs against [`baseline/live_blog_feed_entries.csv`](baseline/live_blog_feed_entries.csv) on every build.

**Cutover rule**: if a weekly post is published before cutover, set `legacy_ids_until` to the date of the **last post published under the old origin** in PR B. Never lower it later.

**Language**: entries keep `xml:lang="en"`/`"fr"`; the portfolio's latest-articles strip relies on this.

**Old portfolio feed** (`https://bakodramane.github.io/feed.xml`): cannot redirect. PR C keeps its original entry ID and adds a dated bilingual notice naming `https://aiforstats.org/feed.xml`.

## Redirect semantics (stated precisely)

| Old URL | Mechanism | HTTP status |
|---|---|---|
| `https://bakodramane.github.io/ai-official-statistics/<path>` | GitHub Pages platform redirect to the custom domain | 301 expected — **verify after cutover** |
| `https://bakodramane.github.io/<old portfolio blog path>` | Static stub: meta refresh 0 + `location.replace` + canonical, `noindex` | **200** (client-side forwarding, not a 301) |
| `https://www.aiforstats.org/<path>` | GitHub Pages `www` → apex | 301 expected |
| `http://aiforstats.org/<path>` | GitHub Pages *Enforce HTTPS* | 301 expected |
| Unknown paths | `404.html`, HTTP 404 | 404 (no blanket redirects to the homepage) |

Cloudflare cannot intercept requests to `bakodramane.github.io`, which is not in the owner's DNS zone.

## Search engines

**Google Search Console**

1. Add a **Domain property** `aiforstats.org` (Search Console → *Add property* → *Domain*). Verify with the TXT record Google provides, added in Cloudflare as **DNS only**. Keep it permanently.
2. After cutover: *Sitemaps* → submit `https://aiforstats.org/sitemap.xml`.
3. Keep the existing `https://bakodramane.github.io/ai-official-statistics/` URL-prefix property (if present) to watch old URLs drop out. Optionally submit the old sitemap list too (Google notes redirect warnings for it are expected).
4. **Change of Address: not eligible.** Google: "The Change of Address tool can be used only on properties at the domain level … You cannot move properties at the path level, such as `http://example.com/petstore/`." The old blog is a path under `bakodramane.github.io`, and moving `bakodramane.github.io` itself would wrongly move the portfolio. Rely on 301s, canonicals and sitemaps.
5. *URL Inspection* for the homepage, French homepage and the latest article pair; *Request indexing*.

**Bing Webmaster Tools** (optional, useful because Bing also feeds other engines): *Add site* → import from Google Search Console, or verify via DNS; submit the sitemap. Its *Site Move* tool also expects domain-level moves; do not use it.

## Off-site links to update (owner)

LinkedIn profile *Website* field and featured links, GitHub profile/README and repository *About* → website, ResearchGate, email signatures, slide templates, and any institutional pages that cite the blog. Redirects cover old links, but direct links avoid a hop.
