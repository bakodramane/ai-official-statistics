# AI for Official Statistics

**An independent, bilingual knowledge hub on responsible AI for surveys, censuses, administrative data and official statistics, by Dramane Bako.**

The site brings together evidence-led updates, methods, practical use cases and governance resources for statisticians, national statistical offices, researchers and development practitioners. It emphasises source quality, reproducibility, privacy, statistical validity and human oversight.

## Read and follow

- [English homepage](https://aiforstats.org/)
- [Accueil en français](https://aiforstats.org/fr/accueil/)
- [English articles](https://aiforstats.org/en/) · [Articles en français](https://aiforstats.org/fr/)
- [Search the archive](https://aiforstats.org/archive/) · [Rechercher dans les archives](https://aiforstats.org/archive-fr/)
- [RSS feed](https://aiforstats.org/feed.xml)
- [Professional portfolio](https://bakodramane.github.io/)

Explore weekly developments, methods, tools, practical applications and resources through the site's navigation. The blog expresses personal views and does not represent FAO or any other institution.

## Source and development

The site uses Jekyll and GitHub Pages. Historical bilingual posts and their translation metadata are maintained in `_posts/`. To develop or validate the site locally:

```bash
bundle install
bundle exec jekyll serve
JEKYLL_ENV=production bundle exec jekyll build
bundle exec ruby scripts/jekyll_inventory.rb > /tmp/inventory.csv
python3 scripts/check_site_links.py _site --site-url https://aiforstats.org
python3 scripts/check_migration.py _site --site-url https://aiforstats.org --inventory /tmp/inventory.csv
python3 -m unittest discover -s tests
python3 scripts/test_weekly_publication.py
```

GitHub Actions builds and checks both configurations on every pull request: internal links and anchors, canonical URLs, reciprocal hreflang, translation pairs, sitemap, feed IDs, robots.txt, mixed content, legacy-origin references, URL-map coverage and orphan pages. It never deploys; GitHub Pages publishes `main`.

## Domain migration

The blog is served from **https://aiforstats.org** (custom domain in the root `CNAME` file; DNS at Cloudflare). Former addresses under `https://bakodramane.github.io/ai-official-statistics/` redirect to the same path. Plans, runbooks, the URL map, test evidence and the rollback procedure are in [docs/migration/](docs/migration/README.md).

## Contributions and editorial standards

Suggestions, corrections and source recommendations are welcome via [GitHub Issues](https://github.com/bakodramane/ai-official-statistics/issues). Please link to credible primary sources and explain their relevance to statistical production. See [content guidelines](docs/content-guidelines.md) and [maintainer workflow](docs/maintainer-workflow.md) for publication and translation conventions.

See [LICENSE](LICENSE) for repository licensing; respect the rights and terms of third-party material cited in posts.
