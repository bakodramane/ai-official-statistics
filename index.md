---
layout: default
title: "AI for Official Statistics — Independent Research & Monitoring"
description: "Practical, bilingual monitoring and analysis of AI tools, methods, and governance for surveys, censuses and administrative data."
lang: en
translation_en: /
translation_fr: /fr/accueil/
---
{% assign english_posts = site.posts | where: "lang", "en" %}
{% assign latest_post = english_posts | first %}
<section class="hero" aria-labelledby="home-title">
  <div class="hero__content">
    <h1 id="home-title">AI for Official Statistics</h1>
    <p class="hero__lede">Evidence-based analysis of AI tools, methods and governance for surveys, censuses and administrative data.</p>
    <p class="hero__positioning">An independent, bilingual blog by <a href="{{ '/about/' | relative_url }}">Dramane Bako</a>.</p>
    <div class="hero__actions">
      <a class="button button--primary" href="{{ '/weekly-monitor/' | relative_url }}">Weekly Monitor <span aria-hidden="true">→</span></a>
      <a href="{{ '/topics/' | relative_url }}">Explore topics</a>
    </div>
  </div>
  {% if latest_post %}
    {% include featured-post.html post=latest_post label="Latest article" date_format="%B %-d, %Y" %}
  {% endif %}
</section>
<section class="section" aria-labelledby="recent-title">
  <div class="section__heading section__heading--inline">
    <h2 id="recent-title">Recent articles</h2>
    <a class="section-link" href="{{ '/en/' | relative_url }}">All English articles <span aria-hidden="true">→</span></a>
  </div>
  <div class="post-grid post-grid--recent">
    {% for post in english_posts limit: 4 offset: 1 %}
      {% include post-card.html post=post excerpt_limit=160 compact=true %}
    {% endfor %}
  </div>
</section>
<section class="section">
  <div class="section__heading section__heading--inline"><h2>Knowledge Hub</h2><a class="section-link" href="{{ '/knowledge-hub/' | relative_url }}">All resources <span aria-hidden="true">→</span></a></div>
  <div class="resource-grid">
    <article class="resource-card"><h3>Methods and practical use cases</h3><p>Survey-aware machine learning, data validation and AI tools across the statistical production cycle.</p><a class="read-more" href="{{ '/methods/' | relative_url }}">Methods →</a></article>
    <article class="resource-card"><h3>Responsible AI</h3><p>Privacy, bias, validation, transparency, methodological quality and human oversight.</p><a class="read-more" href="{{ '/resources/' | relative_url }}">Resources →</a></article>
    <article class="resource-card"><h3>Tools and platforms</h3><p>Open-source tooling and techniques for statistical teams.</p><a class="read-more" href="{{ '/tools/' | relative_url }}">Explore tools →</a></article>
    <article class="resource-card"><h3>Topics and archives</h3><p>Browse source-grounded articles by subject, language or publication date.</p><a class="read-more" href="{{ '/archive/' | relative_url }}">Search archives →</a></article>
  </div>
</section>
