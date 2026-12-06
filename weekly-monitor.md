---
layout: page
title: Weekly Monitor
permalink: /weekly-monitor/
description: "Weekly monitor updates on AI tools, methods and governance for official statistics."
lang: en
translation_en: /weekly-monitor/
translation_fr: /fr/veille/
---

<p class="page-lede">The Weekly Monitor tracks new AI tools, methods, reports and governance developments relevant to surveys, censuses, administrative data and official statistics.</p>

<section class="callout callout--compact">
  <div>
    <p class="eyebrow">Follow</p>
    <h2>Subscribe to new updates</h2>
    <p>Use the RSS feed to follow each weekly monitor entry as it is published.</p>
  </div>
  <a class="button button--primary" href="{{ '/feed.xml' | relative_url }}">Subscribe via RSS</a>
</section>

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Latest English updates</h2>
    <a class="section-link" href="{{ '/en/' | relative_url }}">All English posts →</a>
  </div>
  <div class="post-list">
    {% assign english_posts = site.posts | where: "lang", "en" | where_exp: "post", "post.rubric != 'perspectives'" %}
    {% for post in english_posts limit: 12 %}
      {% include post-card.html post=post excerpt_limit=210 %}
    {% endfor %}
  </div>
</section>

<section class="section" lang="fr">
  <div class="section__heading section__heading--inline">
    <h2>Dernières mises à jour en français</h2>
    <a class="section-link" href="{{ '/fr/' | relative_url }}">Tous les articles en français →</a>
  </div>
  <div class="post-list">
    {% assign french_posts = site.posts | where: "lang", "fr" | where_exp: "post", "post.rubric != 'perspectives'" %}
    {% for post in french_posts limit: 6 %}
      {% include post-card.html post=post excerpt_limit=210 %}
    {% endfor %}
  </div>
</section>
