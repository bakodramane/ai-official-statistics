# Rollback procedure

Restores `https://bakodramane.github.io/ai-official-statistics/` as the live origin. Every step is a reviewed commit or a dashboard setting; **no force-push, no history rewrite, never disable GitHub Pages**.

## What was tested

| Step | How | Result |
|---|---|---|
| Revert of the activation commit restores the preparation tree exactly | `git revert` of PR B's commit on a scratch branch, then `git diff` against PR A | **PASS** — see [TEST_REPORT.md](TEST_REPORT.md) |
| Reverted tree builds and passes every check for the legacy origin | `jekyll build` + `check_site_links.py` + `check_migration.py --site-url https://bakodramane.github.io --baseurl /ai-official-statistics` | **PASS** |
| Feed IDs unchanged after rollback | Same checks (feed ID comparison against baseline) | **PASS** |
| GitHub Pages custom-domain removal, DNS removal, live redirects | Requires production access | **NOT VERIFIED** — owner runs the verification commands below |

## Decide

Roll back on any trigger in the [cutover checklist](CUTOVER_CHECKLIST.md#rollback-triggers-any-one). If the fault is small and understood (for example one broken link), prefer a forward fix through a normal PR.

## Steps

1. **Revert PR C** (portfolio), if it was merged: `bakodramane.github.io` → the merged PR → **Revert** → merge the generated PR. Legacy stubs then forward to the github.io blog URLs again. *Do this first*: once the blog leaves aiforstats.org, stubs pointing there would break.
2. **Revert PR B** (blog activation): `ai-official-statistics` → the merged PR B → **Revert** → review → merge (**Create a merge commit**). This removes `CNAME` and restores `url: https://bakodramane.github.io` and `baseurl: /ai-official-statistics` in one build.
3. **Pages settings**: repository → **Settings** → **Pages**. If *Custom domain* still shows `aiforstats.org`, click **Remove**. If GitHub creates a commit deleting `CNAME`, that is expected.
4. Wait for *pages build and deployment* to succeed for the revert SHA.
5. **DNS** (Cloudflare):
   - Short pause before a retry (hours or days): **keep** the records. The domain is verified to this account, so it cannot be taken over; `aiforstats.org` shows GitHub's "There isn't a GitHub Pages site here" page.
   - Abandoning the move: delete the four A, four AAAA and `www` CNAME records. **Keep** the `_github-pages-challenge-bakodramane` TXT record.
   - Never leave records pointing at GitHub while the domain is *unverified*.
6. Re-announce nothing unless the outage was visible for long; if announcements were already posted, post a short correction.

## Verify the rollback

```bash
python3 scripts/smoke_test_live.py --phase pre
```

Expected: all PASS, canonicals on `https://bakodramane.github.io/ai-official-statistics/...`.

```bash
curl -sSI https://bakodramane.github.io/ai-official-statistics/archive/
```

Expected `HTTP/2 200` (no longer a 301).

## Known limitations

- **Cached permanent redirects**: browsers and some crawlers cache 301s from the github.io URLs to aiforstats.org, sometimes for a long time. Visitors with a cached redirect reach aiforstats.org; with DNS kept, they see GitHub's 404 page. Keep the rollback short or restore the domain as soon as the fault is fixed. Clearing site data fixes an individual browser.
- **DNS caches** hold records for their TTL (Cloudflare *Auto* = 300 s for DNS-only records), longer in some resolvers.
- **Feed readers** that already followed the 301 may have stored `https://aiforstats.org/feed.xml`; they recover when the domain returns. Entry IDs never change, so no duplicates either way.
- **Search engines** may briefly index aiforstats.org URLs; self-canonicals on the restored site correct this over subsequent crawls.

## Re-attempting the cutover

Fix the cause in a PR, then reopen activation as a new PR (revert the revert), and follow the cutover checklist from section C.
