# Maintainer workflow

## Editorial publishing

The existing weekly bilingual AI update automation prepares English/French post pairs on Mondays at 09:00 Europe/Rome in a review branch, without merging or publishing the posts directly. Preserve `translation_key`, `lang`, French permalinks and the source-quality controls in [content-guidelines.md](content-guidelines.md). Review both languages and source links before merging.

## Logo, icons and social preview cards

`assets/img/logo-mark.svg` is the detailed logo mark, for large sizes; `assets/img/favicon.svg` is the simplified symbol, for the header and icons. Each page gets a 1200×630 preview card chosen from its `rubric` and `lang` (`assets/img/social-preview[-<rubric>][-fr].png`); articles without a `rubric` use the Weekly Monitor card. Nothing is needed for a new article. A new rubric needs an English and a French card: add them to `scripts/build_brand_assets.js` and run it as its header explains. CI fails if a card is missing. To give one page its own image, set `image` in its front matter.

LinkedIn caches previews and card images. After changing a card, raise `social_card_version` in `_config.yml`, then use the [Post Inspector](https://www.linkedin.com/post-inspector/) to refresh pages shared before the change.

## Email newsletter

The sign-up form (`_includes/email-signup.html`) feeds one Brevo list per language. Brevo builds the emails from `/feed-en.xml` and `/feed-fr.xml`, and the sending frequency is set in Brevo (weekly). The form, confirmation and privacy pages promise a weekly email: update them if that changes.

## Hosting

GitHub Pages publishes `main` with *Deploy from a branch*. The site is served at the custom domain https://aiforstats.org, as described in [migration/README.md](migration/README.md): DNS lives in Cloudflare (DNS only), the domain is stored in the root `CNAME` file, and `url`/`baseurl` in `_config.yml` must always match it. Never disable Pages or delete `CNAME` without following [migration/ROLLBACK.md](migration/ROLLBACK.md).

Before merging any pull request, both CI configurations (production and aiforstats.org) must pass. For a new fork or if the deployment configuration must be restored, select Settings → Pages → Build and deployment → Deploy from a branch, with `main` and `/(root)` as appropriate for the fork; adjust `_config.yml` to the intended host and base URL, then validate links, RSS and translated pages.

Feed entry IDs for articles published before the move are frozen by `feed_migration` in `_config.yml`; never edit those values.

## Historical migration

The independent blog was separated from the professional portfolio in [portfolio PR #34](https://github.com/bakodramane/bakodramane.github.io/pull/34), merged 17 November 2026. Historical article permalinks and bilingual translation metadata were preserved. Do not remove the old-site redirects without verifying the destination article URLs.
