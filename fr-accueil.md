---
layout: default
title: "IA pour la statistique officielle — Veille et analyses"
description: "Veille bilingue et analyses pratiques sur les outils, méthodes et enjeux de gouvernance de l'IA pour les statistiques officielles."
lang: fr
permalink: /fr/accueil/
translation_en: /
translation_fr: /fr/accueil/
---
{% assign french_posts = site.posts | where: "lang", "fr" %}

<section class="hero">
  <h1>L'IA pour la statistique officielle</h1>
  <p class="hero__lede">Veille indépendante et bilingue sur les outils, les méthodes et la gouvernance de l’IA pour les enquêtes, les recensements et les données administratives.</p>
  <p class="hero__positioning">{% include email-link.html here=true %} <a href="{{ '/feed.xml' | relative_url }}">Flux RSS</a></p>
</section>

{% if french_posts.first %}
<section class="section home-latest">
  <h2 class="eyebrow">Dernier article</h2>
  {% include post-card.html post=french_posts.first featured=true excerpt_limit=300 %}
</section>
{% endif %}

{% include ai-tools-preview.html %}

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Articles récents</h2>
    <a class="section-link" href="{{ '/fr/' | relative_url }}">Tous les articles →</a>
  </div>
  <div class="post-list">
    {% for post in french_posts offset: 1 limit: 4 %}
      {% include post-card.html post=post excerpt_limit=180 %}
    {% endfor %}
  </div>
</section>

{% include email-signup.html %}

<section class="section">
  <div class="section__heading section__heading--inline">
    <h2>Ressources</h2>
    <a class="section-link" href="{{ '/knowledge-hub-fr/' | relative_url }}">Toutes les ressources →</a>
  </div>
  <div class="resource-grid">
    <article class="resource-card">
      <h3><a href="{{ '/methods-fr/' | relative_url }}">Méthodes</a></h3>
      <p>Apprentissage automatique tenant compte des plans de sondage, contrôle qualité et outils d'IA.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/resources-fr/' | relative_url }}">IA responsable</a></h3>
      <p>Confidentialité, biais, validation, transparence, qualité des méthodes et supervision humaine.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/tools-fr/' | relative_url }}">Outils et plateformes</a></h3>
      <p>Outils ouverts, bibliothèques et méthodes reproductibles pour les producteurs de statistiques.</p>
    </article>
    <article class="resource-card">
      <h3><a href="{{ '/topics-fr/' | relative_url }}">Thèmes</a></h3>
      <p>Parcourez les articles sur les plans de sondage, la qualité des données, la gouvernance et d’autres thèmes.</p>
    </article>
  </div>
</section>
