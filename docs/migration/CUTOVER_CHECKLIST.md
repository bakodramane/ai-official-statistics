# Production cutover checklist — aiforstats.org

Owner-operated. Tick each box in order; stop and use [ROLLBACK.md](ROLLBACK.md) if a rollback trigger occurs. Commands run from a clone of this repository with Python 3.9+ (and `dig` if available).

**Window**: a weekday morning or afternoon in Europe/Rome, **not Monday** (weekly publication at 09:00) and not while a `weekly-ai-update-*` PR is open. Allow 2 hours; certificate issuance can take longer.

## A. Go/no-go review (day before)

- [ ] PR A merged into `main`; both CI configurations green on `main`.
- [ ] No open weekly PR; any weekly posts since 4 December are merged.
- [ ] Domain shows **Verified**: GitHub → profile → **Settings** → **Pages** → *Verified domains*.
- [ ] Cloudflare zone exported (DNS → Records → Import and Export → Export), stored privately.
- [ ] Record the current deployment: repository → **Settings** → **Environments** → *github-pages* (or the latest *pages build and deployment* run) → note the commit SHA: `________`.
- [ ] Search Console: export coverage / performance for the old property (if one exists).
- [ ] Pre-cutover live check passes:

```bash
python3 scripts/smoke_test_live.py --phase pre
```

- [ ] Decision recorded: **GO** / NO-GO, by ______ on ______.

## B. DNS (Cloudflare) — can be done the day before

- [ ] Create the records in [DNS_AND_HTTPS_RUNBOOK.md §2](DNS_AND_HTTPS_RUNBOOK.md#2-create-dns-records-in-cloudflare) — all **DNS only**.
- [ ] Verify (expect all PASS; AAAA may be NOT VERIFIED if skipped):

```bash
python3 scripts/smoke_test_live.py --phase dns
```

- [ ] The blog at `https://bakodramane.github.io/ai-official-statistics/` still works (nothing has changed for readers yet).

If your network blocks DNS-over-HTTPS (error mentioning `cloudflare-dns.com` or a TLS handshake failure), the script falls back to your computer's resolver and marks NS/TXT/CAA as NOT VERIFIED. Check those, and IPv6, by querying Cloudflare's public resolver directly (works in PowerShell and macOS/Linux terminals):

```bash
nslookup -type=AAAA aiforstats.org 1.1.1.1
```

```bash
nslookup -type=TXT _github-pages-challenge-bakodramane.aiforstats.org 1.1.1.1
```

Use `--phase dns` until PR B is merged; `--phase post` stops with exit code 2 if run too early.

## C. Prepare the activation PR (PR B)

- [ ] Update PR B with the latest `main` (GitHub → PR B → **Update branch**, or merge `main` into it). Resolve nothing by force-push.
- [ ] If any article was published after 30 November 2026: in `_config.yml` set `feed_migration.legacy_ids_until` to the date of the **newest article already live**, and regenerate the URL map (commit both to PR B):

```bash
bundle exec ruby scripts/jekyll_inventory.rb > /tmp/inventory.csv
```

```bash
bundle exec jekyll build --config _config.yml,_config.aiforstats.yml
```

```bash
python3 scripts/generate_url_map.py --inventory /tmp/inventory.csv --site _site
```

- [ ] PR B CI green, including the *complete URL map* step.

## D. Activate

- [ ] Merge PR B (**Create a merge commit**). Note the merge SHA: `________`.
- [ ] Actions → *pages build and deployment* for that SHA → **success** (usually 1–3 minutes).
- [ ] Repository → **Settings** → **Pages** → *Custom domain* reads `aiforstats.org` and shows **DNS check successful**. If empty, type `aiforstats.org` → **Save**.
- [ ] Within minutes `https://aiforstats.org/` loads the blog (a certificate warning is possible until issuance completes).
- [ ] When available, tick **Enforce HTTPS** (up to 24 h; usually minutes).

## E. Verify (expected results)

- [ ] Full smoke test — all PASS (query-string preservation may show NOT VERIFIED; record it):

```bash
python3 scripts/smoke_test_live.py --phase post --all
```

- [ ] Spot checks:

```bash
curl -sSI https://bakodramane.github.io/ai-official-statistics/fr/2026/11/30/ia-statistique-cartes-cultures-imputation/
```

Expected `HTTP/2 301` and `location: https://aiforstats.org/fr/2026/11/30/ia-statistique-cartes-cultures-imputation/`.

```bash
curl -sSI https://aiforstats.org/this-page-does-not-exist/
```

Expected `HTTP/2 404`.

- [ ] Browser (desktop and phone): home EN/FR, language switch on an article pair, archive search and language filter, Weekly Monitor, Knowledge Hub, 404 page, RSS link, keyboard Tab through header, no certificate warning, no mixed-content warning in the console.
- [ ] Feed reader: the existing subscription shows **no duplicate** items.

## F. Portfolio (PR C) — after E passes

- [ ] In PR C set `blog_domain_moved_at` in `_config.yml` to the actual cutover time (UTC); CI green.
- [ ] Merge PR C; wait for its Pages build.
- [ ] Check a former portfolio article URL forwards straight to aiforstats.org:

```bash
curl -s https://bakodramane.github.io/fr/2026/09/21/validation-tracabilite-gouvernance-ia/ | grep -o 'url=[^"]*'
```

Expected `url=https://aiforstats.org/fr/2026/09/21/validation-tracabilite-gouvernance-ia/`.

- [ ] Portfolio homepage *latest articles* strip shows three current articles.

## G. Search and communications

- [ ] Search Console: Domain property `aiforstats.org` verified (TXT, DNS only); sitemap `https://aiforstats.org/sitemap.xml` submitted; homepage and latest pair inspected.
- [ ] Repository → **About** (gear) → *Website*: `https://aiforstats.org`.
- [ ] External automations updated ([AUTOMATION_UPDATES.md](AUTOMATION_UPDATES.md)).
- [ ] Announcements reviewed and published manually ([ANNOUNCEMENTS.md](ANNOUNCEMENTS.md)).
- [ ] Start [POST_LAUNCH_MONITORING.md](POST_LAUNCH_MONITORING.md).

## Rollback triggers (any one)

Site unavailable for > 30 minutes after D; certificate not issued within 24 hours or invalid; any baseline article missing; systemic broken links; feed unreachable or duplicating items; redirects that loop, chain beyond 2 hops or land on wrong pages.
