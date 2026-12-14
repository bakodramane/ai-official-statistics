---
layout: page
title: "Agricultural Census & Survey Watch"
permalink: /agricultural-census-watch/
description: "A weekly briefing on how countries design, conduct and modernise agricultural censuses and surveys."
lang: en
translation_en: /agricultural-census-watch/
translation_fr: /fr/veille-agricole/
---

<p class="page-lede">{{ page.description }} Each edition covers country implementations, pilot results and new guidance, with lessons on digital collection, web surveys, administrative data and links with population and housing censuses.</p>

{% assign agricultural_posts = site.posts | where: "lang", "en" | where: "rubric", "agricultural-census-watch" %}
<div class="post-list">
  {% for post in agricultural_posts %}
    {% include post-card.html post=post excerpt_limit=210 heading_level="h2" %}
  {% else %}
    <p>Briefings will appear here as they are published.</p>
  {% endfor %}
</div>
