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
  <p class="eyebrow">Veille bilingue indépendante</p>
  <h1>L'IA pour la statistique officielle</h1>
  <p class="hero__lede">Une veille pratique et fondée sur des sources fiables sur les outils, les méthodes et la gouvernance de l'intelligence artificielle pour les systèmes statistiques.</p>
  <p class="hero__positioning">Analyses et sélection des ressources par <a href="https://bakodramane.github.io/about-fr/">Dramane Bako</a>, statisticien et data scientist.</p>
  <div class="hero__actions">
    <a class="button button--primary" href="{{ '/fr/' | relative_url }}">Lire la veille</a>
    <a class="button" href="{{ '/topics-fr/' | relative_url }}">Explorer les thèmes</a>
    <a class="button" href="{{ '/feed.xml' | relative_url }}">Flux RSS</a>
    <a class="button button--quiet" href="{{ '/' | relative_url }}" hreflang="en">Read in English →</a>
  </div>
</section>

<section class="section">
  <div class="section__heading section__heading--inline">
    <div>
      <p class="eyebrow">Dernières publications</p>
      <h2>Articles récents en français</h2>
    </div>
    <a class="section-link" href="{{ '/fr/' | relative_url }}">Tous les articles →</a>
  </div>
  <div class="post-list">
    {% for post in french_posts limit: 8 %}
      {% include post-card.html post=post excerpt_limit=180 date_format="%d/%m/%Y" %}
    {% endfor %}
  </div>
</section>

<section class="section">
  <div class="section__heading section__heading--inline">
    <div>
      <p class="eyebrow">Repères et références</p>
      <h2>Hub de connaissances</h2>
    </div>
    <a class="section-link" href="{{ '/knowledge-hub-fr/' | relative_url }}">Toutes les ressources →</a>
  </div>
  <div class="resource-grid">
    <article class="resource-card">
      <h3><a href="{{ '/methods-fr/' | relative_url }}">Méthodes et applications</a></h3>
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
      <h3><a href="{{ '/archive/' | relative_url }}">Thèmes et archives</a></h3>
      <p>Parcourir les {{ site.posts.size }} articles bilingues par mot-clé, langue ou date.</p>
    </article>
  </div>
</section>

<section class="section callout">
  <div>
    <p class="eyebrow">L'auteur</p>
    <h2>Rigueur statistique et innovation</h2>
    <p>Découvrez les travaux professionnels, les recherches et les publications à l'origine de ce blog.</p>
  </div>
  <a class="button button--primary" href="https://bakodramane.github.io/fr/accueil/">Site professionnel ↗</a>
</section>
