# DNS and HTTPS runbook — aiforstats.org on GitHub Pages

Sources, read on 4 December 2026: GitHub Docs *Managing a custom domain for your GitHub Pages site*, *Verifying your custom domain for GitHub Pages*, *About custom domains and GitHub Pages* and *Troubleshooting custom domains and GitHub Pages*. Re-read them on cutover day; dashboard labels change.

All steps are **owner actions**. Nothing here has been executed.

## 0. Current state (observed 2026-12-04)

- Authoritative nameservers: `galilea.ns.cloudflare.com`, `khalid.ns.cloudflare.com`.
- Records: only `_github-pages-challenge-bakodramane` TXT. No apex, `www`, MX, CAA or DS records.

Capture the zone before changing it: Cloudflare dashboard → *aiforstats.org* → **DNS** → **Records** → **Import and Export** → **Export**. Store the file privately (outside this public repository).

## 1. Confirm GitHub domain verification (prevents takeover)

1. GitHub → profile picture → **Settings** → **Pages** (under *Code, planning, and automation*) → *Verified domains*.
2. `aiforstats.org` must show **Verified**. If it shows *Continue verifying*, click it; the TXT record already exists.
3. **Keep the TXT record permanently** — GitHub: "To make sure your custom domain remains verified, keep the TXT record in your domain's DNS configuration."

Do not continue until the domain is verified.

## 2. Create DNS records in Cloudflare

Cloudflare → *aiforstats.org* → **DNS** → **Records** → **Add record**. For every record set **Proxy status: DNS only** (grey cloud) and **TTL: Auto**.

| Type | Name | Content | Required |
|---|---|---|---|
| A | `@` | `185.199.108.153` | yes |
| A | `@` | `185.199.109.153` | yes |
| A | `@` | `185.199.110.153` | yes |
| A | `@` | `185.199.111.153` | yes |
| AAAA | `@` | `2606:50c0:8000::153` | recommended |
| AAAA | `@` | `2606:50c0:8001::153` | recommended |
| AAAA | `@` | `2606:50c0:8002::153` | recommended |
| AAAA | `@` | `2606:50c0:8003::153` | recommended |
| CNAME | `www` | `bakodramane.github.io` | yes |

Do **not** add: wildcard records (`*`), a CNAME including `/ai-official-statistics`, Cloudflare proxying, Page Rules/Redirect Rules for this hostname, or CAA records during cutover. If CAA records are ever added, one must allow `letsencrypt.org`.

Leave unchanged: the `_github-pages-challenge-bakodramane` TXT record and any record unrelated to the website.

### Why DNS before the activation merge is safe

The domain is verified to the `bakodramane` account, so no other GitHub user can attach it. Until PR B merges, GitHub answers `aiforstats.org` with its own 404 page; nothing else is exposed. Creating DNS first lets GitHub check DNS and request the certificate as soon as the domain is assigned.

### Verify

```bash
python3 scripts/smoke_test_live.py --phase dns
```

```bash
dig aiforstats.org A +short
```

```bash
dig aiforstats.org AAAA +short
```

```bash
dig www.aiforstats.org CNAME +short
```

Expected: the four `185.199.*` addresses, the four `2606:50c0:*::153` addresses (if added), and `bakodramane.github.io.`. Propagation can take up to 24 hours; Cloudflare-hosted zones usually update within minutes.

## 3. Assign the domain (activation)

Ordering for branch-based publishing:

1. Merge **PR B** (adds `CNAME` containing `aiforstats.org` and sets `url`/`baseurl`). GitHub docs: custom domains are stored in a root `CNAME` file "that you can add or update … through your repository settings or manually".
2. Repository → **Settings** → **Pages** → *Custom domain*: confirm it reads `aiforstats.org`. If it is empty, type `aiforstats.org` and **Save** (GitHub commits a `CNAME` file with identical content; pull it before further work).
3. Wait for the DNS check to show **DNS check successful**.
4. Do not change the Pages source (*Deploy from a branch*, `main`, `/ (root)`).

## 4. HTTPS

1. GitHub requests a Let's Encrypt certificate covering `aiforstats.org` and `www.aiforstats.org`. It usually takes minutes; GitHub allows up to 24 hours before *Enforce HTTPS* becomes available.
2. When the checkbox becomes available, tick **Enforce HTTPS**.
3. Verify:

```bash
curl -sSI http://aiforstats.org/archive/
```

```bash
curl -sSI https://www.aiforstats.org/archive/
```

```bash
curl -sSI https://bakodramane.github.io/ai-official-statistics/archive/
```

Expected: `301` to `https://aiforstats.org/archive/` in each case (the last line confirms GitHub's project redirect).

```bash
python3 scripts/smoke_test_live.py --phase post --all
```

## 5. Not during cutover

- **HSTS** (Cloudflare *Edge Certificates*) and HSTS **preload**: no. Revisit after 3 months of stable HTTPS; preload is hard to undo.
- **DNSSEC**: enabling is reasonable later (Cloudflare → **DNS** → **Settings** → *Enable DNSSEC*, then confirm DS at the registrar, which Cloudflare Registrar automates). Not on cutover day.
- **Cloudflare proxy / cache rules**: no. If proxying is ever proposed, it needs a separate review with SSL/TLS mode **Full (strict)**, never *Flexible*, and an origin certificate plan; GitHub's certificate renewal relies on DNS-only records.

## 6. Optional email-spoofing protection (independent of the website)

The domain has no mail. To stop others sending mail as `@aiforstats.org`, the owner may later add, after review:

| Type | Name | Content |
|---|---|---|
| TXT | `@` | `v=spf1 -all` |
| TXT | `_dmarc` | `v=DMARC1; p=reject;` |

Cloudflare's *Email* → *DMARC Management* can help. Not required for cutover.

## 7. Renewal, takeover prevention and monitoring

- Registrar: Cloudflare Registrar renews at cost. Enable auto-renew and confirm the payment method (Cloudflare → **Domain Registration** → **Manage Domains** → *aiforstats.org* → *Auto-renew*).
- Keep the verification TXT record and never disable GitHub Pages for this repository while DNS points at GitHub; if Pages must be disabled, delete the A/AAAA/CNAME records first.
- Renewal date and certificate expiry are owner calendar items; `smoke_test_live.py --phase post` prints the certificate expiry date.
