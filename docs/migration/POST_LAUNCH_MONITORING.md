# Post-launch monitoring

No background monitoring has been set up: these are owner checks. Each uses the read-only smoke test, GitHub and Search Console.

## Launch day (first 2 hours, then evening)

- [ ] `python3 scripts/smoke_test_live.py --phase post --all` — all PASS.
- [ ] Repository → **Settings** → **Pages**: *Your site is live at https://aiforstats.org/*, *Enforce HTTPS* ticked.
- [ ] Actions: latest *pages build and deployment* and *AI blog — build and link checks* green.
- [ ] Feed reader: subscription updated, no duplicates.
- [ ] Portfolio homepage strip and two former portfolio URLs forward correctly (after PR C).

## 24–72 hours

- [ ] Smoke test again (detects certificate or DNS regressions).
- [ ] Search Console (aiforstats.org): sitemap status *Success*; *Pages* report starts listing indexed URLs; no spike in *Not found (404)*.
- [ ] Search Console (old property, if any): *Page with redirect* rising — expected.
- [ ] `site:aiforstats.org` search returns pages (may take several days).

## One week

- [ ] First weekly publication after cutover: PR CI green in both configurations; new pair live on aiforstats.org; feed shows new items with `https://aiforstats.org/...` IDs.
- [ ] Search Console *Pages*: investigate any *Not found* or *Duplicate without user-selected canonical* for aiforstats.org URLs.
- [ ] External automations produced aiforstats.org links.

## One month

- [ ] Indexed count on aiforstats.org approaches the sitemap's URL count; old URLs largely replaced.
- [ ] Performance report: compare clicks/impressions with the pre-cutover export; a temporary dip is normal.
- [ ] Certificate expiry date (smoke test output) is in the future; domain auto-renew is on.
- [ ] Decide on HSTS (not preload) and DNSSEC as separate, reviewed changes.

## Ongoing

- Keep the old project URL redirect (automatic while the custom domain is set) and the portfolio stubs **at least 12 months, preferably indefinitely**.
- Keep the GitHub verification TXT record permanently.
- Re-run the smoke test after any DNS, Pages-settings or `_config.yml` change.
