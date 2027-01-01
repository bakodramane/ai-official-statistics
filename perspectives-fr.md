---
layout: page
title: "IA et statistique : Perspectives"
permalink: /fr/perspectives/
description: "Réflexions sur les évolutions de l’intelligence artificielle, leurs implications sociétales et l’avenir de la statistique officielle."
lang: fr
rubric: perspectives
translation_en: /perspectives/
translation_fr: /fr/perspectives/
---

<p class="page-lede">Réflexions sur les évolutions de l’intelligence artificielle, leurs implications sociétales et l’avenir de la statistique officielle. En complément de la veille hebdomadaire, cette rubrique propose aux professionnels de la statistique des analyses concises, étayées par des sources, sur des enjeux de plus long terme.</p>

{% assign perspective_posts = site.posts | where: "lang", "fr" | where: "rubric", "perspectives" %}
<div class="post-list">
  {% for post in perspective_posts %}
    {% include post-card.html post=post excerpt_limit=210 date_format="%d/%m/%Y" heading_level="h2" %}
  {% else %}
    <p>Les articles seront disponibles ici au fur et à mesure de leur publication.</p>
  {% endfor %}
</div>
