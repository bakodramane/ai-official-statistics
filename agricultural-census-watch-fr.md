---
layout: page
title: "Veille sur les recensements et enquêtes agricoles"
permalink: /fr/veille-agricole/
description: "Un bulletin hebdomadaire sur la conception, la mise en œuvre et la modernisation des recensements et enquêtes agricoles dans le monde."
lang: fr
translation_en: /agricultural-census-watch/
translation_fr: /fr/veille-agricole/
---

<p class="page-lede">{{ page.description }} Chaque numéro présente des expériences nationales, des résultats de pilotes et de nouvelles recommandations. Il en tire des enseignements sur la collecte numérique, les enquêtes en ligne, les données administratives et les liens avec les recensements de la population et de l’habitation.</p>

{% assign agricultural_posts = site.posts | where: "lang", "fr" | where: "rubric", "agricultural-census-watch" %}
<div class="post-list">
  {% for post in agricultural_posts %}
    {% include post-card.html post=post excerpt_limit=210 date_format="%d/%m/%Y" heading_level="h2" %}
  {% else %}
    <p>Les bulletins seront disponibles ici au fur et à mesure de leur publication.</p>
  {% endfor %}
</div>
