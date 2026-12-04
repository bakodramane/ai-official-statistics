# AI for Official Statistics

**An independent, bilingual knowledge hub on responsible AI for surveys, censuses, administrative data and official statistics, by Dramane Bako.**

The site brings together evidence-led updates, methods, practical use cases and governance resources for statisticians, national statistical offices, researchers and development practitioners. It emphasises source quality, reproducibility, privacy, statistical validity and human oversight.

## Read and follow

- [English homepage](https://bakodramane.github.io/ai-official-statistics/)
- [Accueil en français](https://bakodramane.github.io/ai-official-statistics/fr/accueil/)
- [English articles](https://bakodramane.github.io/ai-official-statistics/en/) · [Articles en français](https://bakodramane.github.io/ai-official-statistics/fr/)
- [Search the archive](https://bakodramane.github.io/ai-official-statistics/archive/) · [Rechercher dans les archives](https://bakodramane.github.io/ai-official-statistics/archive-fr/)
- [RSS feed](https://bakodramane.github.io/ai-official-statistics/feed.xml)
- [Professional portfolio](https://bakodramane.github.io/)

Explore weekly developments, methods, tools, practical applications and resources through the site's navigation. The blog expresses personal views and does not represent FAO or any other institution.

## Source and development

The site uses Jekyll and GitHub Pages. Historical bilingual posts and their translation metadata are maintained in `_posts/`. To develop or validate the site locally:

```bash
bundle install
bundle exec jekyll serve
bundle exec jekyll build
python3 scripts/check_site_links.py _site --baseurl /ai-official-statistics
```

GitHub Actions runs build, project-baseurl link, archive and RSS checks. The configured site base URL is `/ai-official-statistics`.

## Contributions and editorial standards

Suggestions, corrections and source recommendations are welcome via [GitHub Issues](https://github.com/bakodramane/ai-official-statistics/issues). Please link to credible primary sources and explain their relevance to statistical production. See [content guidelines](docs/content-guidelines.md) and [maintainer workflow](docs/maintainer-workflow.md) for publication and translation conventions.

See [LICENSE](LICENSE) for repository licensing; respect the rights and terms of third-party material cited in posts.
