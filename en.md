---
layout: page
title: English Updates
permalink: /en/
description: "English posts on AI tools for surveys, censuses, administrative data and official statistics."
lang: en
translation_en: /en/
translation_fr: /fr/
---

{% assign english_posts = site.posts | where: "lang", "en" %}
<p class="page-lede">All {{ english_posts.size }} English articles in reverse chronological order.</p>

<div class="post-list">
  {% for post in english_posts %}
    {% include post-card.html post=post excerpt_limit=200 heading_level="h2" %}
  {% endfor %}
</div>
