---
layout: page
title: Articles en français
permalink: /fr/
description: "Articles en français sur les outils d'IA pour les enquêtes, les recensements, les données administratives et les statistiques officielles."
lang: fr
translation_en: /en/
translation_fr: /fr/
---

{% assign french_posts = site.posts | where: "lang", "fr" %}
<p class="page-lede">Tous les {{ french_posts.size }} articles en français, du plus récent au plus ancien.</p>

<div class="post-list">
  {% for post in french_posts %}
    {% include post-card.html post=post excerpt_limit=200 date_format="%d/%m/%Y" heading_level="h2" %}
  {% endfor %}
</div>
