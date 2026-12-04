# External publication automations — required updates

These automations run outside GitHub (ChatGPT scheduled tasks). They were **not** accessible from this session and **have not been modified**. Apply the changes below yourself after cutover; do not change schedules.

## 1. Weekly bilingual AI blog update — Monday 09:00 Europe/Rome

**Keep unchanged**

- Repository: `bakodramane/ai-official-statistics`.
- Schedule: Mondays 09:00 Europe/Rome.
- Branch naming: `weekly-ai-update-YYYY-MM-DD`, opened as a pull request for review; never merge or push to `main` directly.
- Front matter: shared `translation_key: weekly-ai-update-YYYY-MM-DD`, `lang: en` / `lang: fr`, French `permalink: /fr/YYYY/MM/DD/<slug>/`, `description`, categories and tags as in [content-guidelines.md](../content-guidelines.md).
- Source-quality criteria and the PR review process.

**Change after cutover**

| Prompt item | Old | New |
|---|---|---|
| Public site URL | `https://bakodramane.github.io/ai-official-statistics/` | `https://aiforstats.org/` |
| French homepage | `…/ai-official-statistics/fr/accueil/` | `https://aiforstats.org/fr/accueil/` |
| Feed | `…/ai-official-statistics/feed.xml` | `https://aiforstats.org/feed.xml` |
| Links to earlier articles inside posts | Absolute github.io URLs or `/ai-official-statistics/...` | Liquid: `{{ '/YYYY/MM/DD/slug/' \| relative_url }}` (preferred, works on any origin). If an absolute URL is unavoidable, use `https://aiforstats.org/...` copied from the live article. |
| "Path prefix" guidance | "Posts are published under `/ai-official-statistics/`" | Remove: the site is served from the domain root. |

**Add to the prompt**

> Link to earlier articles only with URLs verified to exist on https://aiforstats.org (or with `relative_url`). Do not invent slugs. CI (`scripts/check_site_links.py` and `scripts/check_migration.py`) must pass on the pull request.

**Paste-ready replacement paragraph**

> Publish to the GitHub repository bakodramane/ai-official-statistics, which serves https://aiforstats.org (English home https://aiforstats.org/, French home https://aiforstats.org/fr/accueil/, feed https://aiforstats.org/feed.xml). Create the branch weekly-ai-update-YYYY-MM-DD with an English post and a French post sharing translation_key weekly-ai-update-YYYY-MM-DD, lang en/fr, and a French permalink /fr/YYYY/MM/DD/<slug>/. Write internal links with {{ '/path/' | relative_url }}. Open a pull request for review; do not merge.

**Before cutover** nothing needs to change: the current prompt keeps working, and the weekly post becomes part of the cutover (see the checklist).

## 2. Monthly LinkedIn digest

**Change**: every article link to `https://aiforstats.org/...` (copy each URL from the live article, or from `https://aiforstats.org/feed.xml`); the "read more" or profile link to `https://aiforstats.org/` (EN) and `https://aiforstats.org/fr/accueil/` (FR).

**Add**: "Use only URLs that resolve on https://aiforstats.org; do not shorten them or add tracking parameters."

**Keep**: schedule, tone, owner review before posting.

The first digest after cutover can mention the new address once (see [ANNOUNCEMENTS.md](ANNOUNCEMENTS.md)).

## 3. In-repository automation and documentation

Updated in this repository: README, `docs/content-guidelines.md`, `docs/maintainer-workflow.md`, `docs/DEPLOYMENT.md` (PR A explains the move; PR B switches the public URLs). CI rehearses a weekly EN/FR publication on the target origin on every pull request (`scripts/test_weekly_publication.py`).

## 4. Verification after updating the prompts

The first Monday after cutover: confirm the PR's build passes both CI configurations, the new pair appears at `https://aiforstats.org/` and in the feed with `https://aiforstats.org/...` entry IDs, and the FR/EN switches open each other.
