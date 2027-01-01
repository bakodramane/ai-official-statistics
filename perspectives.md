---
layout: page
title: "AI & Statistics: Perspectives"
permalink: /perspectives/
description: "Critical reflections on emerging AI developments, their societal implications and the future of official statistics."
lang: en
rubric: perspectives
translation_en: /perspectives/
translation_fr: /fr/perspectives/
---

<p class="page-lede">Critical reflections on emerging AI developments, their societal implications and the future of official statistics. Unlike the Weekly Monitor, this section explores longer-term questions through concise, evidence-led analysis for statistical professionals.</p>

{% assign perspective_posts = site.posts | where: "lang", "en" | where: "rubric", "perspectives" %}
<div class="post-list">
  {% for post in perspective_posts %}
    {% include post-card.html post=post excerpt_limit=210 heading_level="h2" %}
  {% else %}
    <p>Articles will appear here as they are published.</p>
  {% endfor %}
</div>
