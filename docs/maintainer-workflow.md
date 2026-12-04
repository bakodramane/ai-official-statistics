# Maintainer workflow

## Editorial publishing

The existing weekly bilingual AI update automation prepares English/French post pairs on Mondays at 09:00 Europe/Rome in a review branch, without merging or publishing the posts directly. Preserve `translation_key`, `lang`, French permalinks and the source-quality controls in [content-guidelines.md](content-guidelines.md). Review both languages and source links before merging.

## Hosting

GitHub Pages publishes `main` with *Deploy from a branch*. The site is served at the custom domain https://aiforstats.org, as described in [migration/README.md](migration/README.md): DNS lives in Cloudflare (DNS only), the domain is stored in the root `CNAME` file, and `url`/`baseurl` in `_config.yml` must always match it. Never disable Pages or delete `CNAME` without following [migration/ROLLBACK.md](migration/ROLLBACK.md).

Before merging any pull request, both CI configurations (production and aiforstats.org) must pass. For a new fork or if the deployment configuration must be restored, select Settings → Pages → Build and deployment → Deploy from a branch, with `main` and `/(root)` as appropriate for the fork; adjust `_config.yml` to the intended host and base URL, then validate links, RSS and translated pages.

Feed entry IDs for articles published before the move are frozen by `feed_migration` in `_config.yml`; never edit those values.

## Historical migration

The independent blog was separated from the professional portfolio in [portfolio PR #34](https://github.com/bakodramane/bakodramane.github.io/pull/34), merged 17 November 2026. Historical article permalinks and bilingual translation metadata were preserved. Do not remove the old-site redirects without verifying the destination article URLs.
