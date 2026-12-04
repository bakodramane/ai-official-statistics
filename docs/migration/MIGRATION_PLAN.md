# Migration plan — https://aiforstats.org

## Objective

Serve the bilingual AI for Official Statistics blog at **https://aiforstats.org** (apex, HTTPS, no `www`), on the existing GitHub Pages hosting with Cloudflare as registrar and DNS, while keeping every article, translation pair, publication date, asset, feed subscription and historical link working.

## Decisions

| Decision | Choice | Rationale |
|---|---|---|
| Hosting | **Stay on GitHub Pages, branch-based publishing** | Free, already working, keeps the weekly PR workflow unchanged. GitHub Pages also redirects the old project URL to the custom domain, which no other host could do for a `github.io` URL. A Cloudflare Pages/Workers move is not justified and was not implemented. |
| Canonical host | `aiforstats.org` (apex); `www` redirects to it | As requested. GitHub Pages redirects `www` → apex automatically once both DNS records exist. |
| Domain mechanism | `CNAME` file committed in the **activation PR** | Branch-based Pages stores the custom domain in a root `CNAME` file. Committing it together with the new `url`/`baseurl` means one Pages build switches domain and links atomically; typing the domain in Settings first would publish a build with the old `/ai-official-statistics` link prefix on the new domain. |
| URL paths | **Unchanged** — the new URL is the old path minus `/ai-official-statistics` | No content edits, no slug changes, French `/fr/` routes and the 5 grandfathered French URLs kept. |
| Old blog URLs | GitHub Pages' own permanent redirect (project `github.io` URL → custom domain) | The only HTTP-level redirect available on GitHub Pages; one hop, path preserved. Must be verified live after cutover. |
| Pre-split portfolio URLs | Existing static forwarding stubs, retargeted to aiforstats.org by the portfolio PR | GitHub Pages cannot send 301s for the portfolio host. Stubs are client-side (meta refresh + JS + canonical + noindex) and are **not** HTTP 301s. |
| Feeds | Same path `/feed.xml`; feed and entry `<id>` values frozen for pre-migration articles | Readers follow the 301 and do not re-show the last 10 articles. |
| Search Console | No Change of Address | Google's tool accepts only domain-level properties; the old site is the path-level property `bakodramane.github.io/ai-official-statistics/`. Rely on 301s, self-canonicals and the new sitemap. |

## Pull requests and dependencies

```
PR A  preparation (this branch)            safe to merge any time; no URL changes
  └─ PR B  activation (stacked on PR A)    merge = production cutover, owner only
        └─ PR C  portfolio links           merge after PR B is live and verified
```

- **PR A** — `claude/gifted-davinci-fg2at7` → `main`: stable feed IDs, hreflang fix, relative social image, robots.txt, preview overlays, release checks, CI for both origins, URL map, runbooks. Under the current configuration the built site is identical to production except for the hreflang fix, the explicit robots.txt and the feed whitespace.
- **PR B** — `claude/aiforstats-activation` → `main` (draft): `url`/`baseurl`, `CNAME`, README/doc links. Merge only at step 4 of the [cutover checklist](CUTOVER_CHECKLIST.md).
- **PR C** — `bakodramane.github.io`, `claude/aiforstats-portfolio-links` → `main` (draft): `blog_base`/`blog_url`, hard-coded blog links, latest-articles strip, robots.txt, feed notice. Merge after the post-cutover smoke test passes.

## Phases

1. **Review and merge PR A** (owner). CI must be green for both configurations.
2. **Pre-flight** (owner): confirm domain *Verified* in GitHub profile settings; export Search Console coverage; capture Cloudflare DNS export; pick a window away from Monday 09:00 Europe/Rome publication.
3. **DNS** (owner, Cloudflare, DNS-only): apex A (+ optional AAAA) and `www` CNAME. Run `smoke_test_live.py --phase dns`.
4. **Activation** (owner): rebase/update PR B on `main`, regenerate URL map if posts were added, merge. Confirm the domain in Settings → Pages; wait for the certificate; tick *Enforce HTTPS*.
5. **Verification**: `smoke_test_live.py --phase post --all`; manual browser checks.
6. **Portfolio**: set `blog_domain_moved_at`, merge PR C, rerun the smoke test.
7. **Search and subscribers**: verify `aiforstats.org` in Search Console, submit the sitemap, review the [announcements](ANNOUNCEMENTS.md), update external automations ([AUTOMATION_UPDATES.md](AUTOMATION_UPDATES.md)).
8. **Monitoring** per [POST_LAUNCH_MONITORING.md](POST_LAUNCH_MONITORING.md). Keep the old URLs and portfolio stubs for at least 12 months, preferably indefinitely.

## Risk register

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Certificate not issued promptly; brief HTTPS warning on aiforstats.org | Medium | Medium | DNS created before activation so GitHub can issue at once; cut over in a quiet window; enforce HTTPS only when offered; rollback if > 24 h. |
| R2 | GitHub's project-URL redirect does not cover deep paths or query strings as expected | Low | High | Verified for every mapped URL by `smoke_test_live.py --phase post --all`; rollback trigger. |
| R3 | Domain takeover (unclaimed domain or wildcard) | Low | High | Verification TXT kept permanently; no wildcard records; never disable Pages while DNS points at GitHub. |
| R4 | Feed readers duplicate items | Low | Low | Frozen IDs (tested); new items after cutover use aiforstats.org IDs. |
| R5 | Weekly post merged between preparation and cutover | High | Low | Feed cutoff and URL map regenerated at cutover; CI requires a complete map (`--require-complete-map`) on PR B. |
| R6 | Portfolio PR merged before the domain works | Low | High | PR C is a draft with an explicit gate; stubs keep working via GitHub's redirect until then. |
| R7 | Search ranking dip during re-indexing | Medium | Medium | One-hop redirects, self-canonicals, new sitemap, updated internal and profile links. Change of Address unavailable (path-level property). |
| R8 | Cloudflare proxy (orange cloud) enabled accidentally | Low | High | Runbook mandates DNS-only; proxying would break GitHub certificate issuance and needs a separate review. |
| R9 | External ChatGPT automations keep using old URLs | Medium | Low | Old URLs redirect; owner updates prompts per AUTOMATION_UPDATES.md. |
| R10 | No branch protection on `main` | Present | Medium | Recommend a ruleset requiring the CI checks before merge (owner decision). |
