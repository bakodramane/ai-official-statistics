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
  <h1>AI for Official Statistics</h1>
  <p class="hero__lede">Independent, bilingual analysis of AI tools, methods and governance for surveys, censuses and administrative data.</p>
  <p class="hero__positioning">{% include email-link.html here=true %} <a href="{{ '/feed.xml' | relative_url }}">RSS feed</a></p>
</section>

{% if english_posts.first %}
<section class="section home-latest">
  <h2 class="eyebrow">Latest article</h2>
  {% include post-card.html post=english_posts.first featured=true excerpt_limit=300 %}
</section>
{% endif %}

{% include ai-tools-preview.html %}

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Recent articles</h2>
    <a class="section-link" href="{{ '/en/' | relative_url }}">All English articles →</a>
  </div>
  <div class="post-list">
    {% for post in english_posts offset: 1 limit: 4 %}
      {% include post-card.html post=post excerpt_limit=180 %}
    {% endfor %}
  </div>
</section>

{% include email-signup.html %}

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Knowledge Hub</h2>
    <a class="section-link" href="{{ '/knowledge-hub/' | relative_url }}">All resources →</a>
  </div>
  <div class="resource-grid">
    <article class="resource-card">
      <h3><a href="{{ '/methods/' | relative_url }}">Methods</a></h3>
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
      <h3><a href="{{ '/topics/' | relative_url }}">Topics</a></h3>
      <p>Browse articles on survey design, data quality, governance and other themes.</p>
    </article>
  </div>
</section>
