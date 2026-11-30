---
layout: default
title: "AI for Official Statistics — Independent Research & Monitoring"
description: "Practical, bilingual monitoring and analysis of AI tools, methods, and governance for surveys, censuses and administrative data."
lang: en
translation_en: /
translation_fr: /fr/accueil/
---
{% assign english_posts = site.posts | where: "lang", "en" %}

<section class="hero">
  <p class="eyebrow">Independent bilingual research monitor</p>
  <h1>AI for Official Statistics</h1>
  <p class="hero__lede">Practical, source-grounded perspectives on AI tools, methods and governance for statistical offices, survey practitioners and data scientists.</p>
  <p class="hero__positioning">Written and curated by <a href="https://bakodramane.github.io/about/">Dramane Bako</a>, statistician and data scientist.</p>
  <div class="hero__actions">
    <a class="button button--primary" href="{{ '/weekly-monitor/' | relative_url }}">Weekly Monitor</a>
    <a class="button" href="{{ '/topics/' | relative_url }}">Explore topics</a>
    <a class="button" href="{{ '/feed.xml' | relative_url }}">RSS feed</a>
    <a class="button button--quiet" href="{{ '/fr/accueil/' | relative_url }}" hreflang="fr">Lire en français →</a>
  </div>
</section>

<section class="section">
  <div class="section__heading section__heading--inline">
    <div>
      <p class="eyebrow">Latest writing</p>
      <h2>Recent English articles</h2>
    </div>
    <a class="section-link" href="{{ '/en/' | relative_url }}">All English articles →</a>
  </div>
  <div class="post-list">
    {% for post in english_posts limit: 8 %}
      {% include post-card.html post=post excerpt_limit=180 %}
    {% endfor %}
  </div>
</section>

<section class="section">
  <div class="section__heading section__heading--inline">
    <div>
      <p class="eyebrow">Reference sections</p>
      <h2>Knowledge Hub</h2>
    </div>
    <a class="section-link" href="{{ '/knowledge-hub/' | relative_url }}">All resources →</a>
  </div>
  <div class="resource-grid">
    <article class="resource-card">
      <h3><a href="{{ '/methods/' | relative_url }}">Methods and use cases</a></h3>
      <p>Survey-aware machine learning, data validation and AI tools across the statistical production cycle.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/resources/' | relative_url }}">Responsible AI</a></h3>
      <p>Privacy, bias, validation, transparency, methodological quality and human oversight.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/tools/' | relative_url }}">Tools and platforms</a></h3>
      <p>Open-source tooling, libraries and reproducible workflows for statistical teams.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/archive/' | relative_url }}">Topics and archives</a></h3>
      <p>Browse all {{ site.posts.size }} source-grounded articles by keyword, language or date.</p>
    </article>
  </div>
</section>

<section class="section callout">
  <div>
    <p class="eyebrow">The author</p>
    <h2>Statistical rigour meets practical AI</h2>
    <p>Explore the research, publications and open-source applications behind this blog.</p>
  </div>
  <a class="button button--primary" href="https://bakodramane.github.io/">Professional portfolio ↗</a>
</section>
