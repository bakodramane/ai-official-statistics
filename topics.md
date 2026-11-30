---
layout: page
title: Topics
permalink: /topics/
description: "Topic taxonomy for AI tools, methods and governance in official statistics."
lang: en
translation_en: /topics/
translation_fr: /topics-fr/
---

<p class="page-lede">A maintained topic taxonomy for the AI for Official Statistics knowledge hub. Eight editorial topic areas organize key articles across surveys, administrative data, agricultural statistics and governance.</p>

<nav class="taxonomy-overview" aria-label="Topic overview">
  {% for topic in site.data.topics %}
    <a href="#{{ topic.slug }}">{{ topic.title }}</a>
  {% endfor %}
</nav>

<div class="topic-sections">
  {% for topic in site.data.topics %}
    <section class="topic-section" id="{{ topic.slug }}">
      <div class="section__heading section__heading--inline">
        <div>
          <p class="eyebrow">Topic group</p>
          <h2>{{ topic.title }}</h2>
        </div>
        <a class="section-link" href="{{ '/archive/' | relative_url }}">Browse archive →</a>
      </div>
      <p>{{ topic.description }}</p>
      <p class="topic-meta"><strong>Related tags:</strong> {{ topic.tags | join: ", " }}</p>

      <h3>Selected articles</h3>
      {% include topic-posts.html topic=topic limit=4 lang="en" %}
    </section>
  {% endfor %}
</div>
