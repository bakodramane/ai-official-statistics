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
{% assign latest_post = french_posts | first %}
<section class="hero" aria-labelledby="home-title">
  <div class="hero__content">
    <h1 id="home-title">L'IA pour la statistique officielle</h1>
    <p class="hero__lede">Analyses documentées sur les outils, les méthodes et la gouvernance de l'IA pour les enquêtes, les recensements et les données administratives.</p>
    <p class="hero__positioning">Un blog indépendant et bilingue de <a href="{{ '/about-fr/' | relative_url }}">Dramane Bako</a>.</p>
    <div class="hero__actions">
      <a class="button button--primary" href="{{ '/fr/' | relative_url }}">Lire la veille <span aria-hidden="true">→</span></a>
      <a href="{{ '/topics-fr/' | relative_url }}">Explorer les thèmes</a>
    </div>
  </div>
  {% if latest_post %}
    {% include featured-post.html post=latest_post label="Dernier article" date_format="%d/%m/%Y" %}
  {% endif %}
</section>
<section class="section" aria-labelledby="recent-title">
  <div class="section__heading section__heading--inline">
    <h2 id="recent-title">Articles récents</h2>
    <a class="section-link" href="{{ '/fr/' | relative_url }}">Tous les articles en français <span aria-hidden="true">→</span></a>
  </div>
  <div class="post-grid post-grid--recent">
    {% for post in french_posts limit: 4 offset: 1 %}
      {% include post-card.html post=post excerpt_limit=160 date_format="%d/%m/%Y" compact=true %}
    {% endfor %}
  </div>
</section>
<section class="section">
  <div class="section__heading section__heading--inline"><h2>Ressources</h2><a class="section-link" href="{{ '/knowledge-hub-fr/' | relative_url }}">Toutes les ressources <span aria-hidden="true">→</span></a></div>
  <div class="resource-grid">
    <article class="resource-card"><h3>Méthodes et applications</h3><p>Apprentissage automatique tenant compte des plans de sondage, contrôle qualité et outils d'IA.</p><a class="read-more" href="{{ '/methods-fr/' | relative_url }}">Méthodes →</a></article>
    <article class="resource-card"><h3>IA responsable</h3><p>Confidentialité, biais, validation, transparence, qualité des méthodes et supervision humaine.</p><a class="read-more" href="{{ '/resources-fr/' | relative_url }}">Ressources →</a></article>
    <article class="resource-card"><h3>Outils et plateformes</h3><p>Outils et méthodes pratiques pour les producteurs de statistiques.</p><a class="read-more" href="{{ '/tools-fr/' | relative_url }}">Outils →</a></article>
    <article class="resource-card"><h3>Thèmes et archives</h3><p>Parcourir les articles par sujet, langue ou date.</p><a class="read-more" href="{{ '/archive/' | relative_url }}">Archives →</a></article>
  </div>
</section>
