---
layout: page
title: Weekly Monitor
permalink: /weekly-monitor/
description: "Weekly monitor updates on AI tools, methods and governance for official statistics."
lang: en
rubric: weekly-monitor
translation_en: /weekly-monitor/
translation_fr: /fr/veille/
---

<p class="page-lede">The Weekly Monitor tracks new AI tools, methods, reports and governance developments relevant to surveys, censuses, administrative data and official statistics.</p>

{% include email-signup.html %}

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Latest English updates</h2>
    <a class="section-link" href="{{ '/en/' | relative_url }}">All English posts →</a>
  </div>
  <div class="post-list">
    {% assign english_posts = site.posts | where: "lang", "en" | where_exp: "post", "post.rubric == nil" %}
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
    {% assign french_posts = site.posts | where: "lang", "fr" | where_exp: "post", "post.rubric == nil" %}
    {% for post in french_posts limit: 6 %}
      {% include post-card.html post=post excerpt_limit=210 %}
    {% endfor %}
  </div>
</section>
