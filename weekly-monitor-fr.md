---
layout: page
title: Veille hebdomadaire
permalink: /fr/veille/
description: "Veille hebdomadaire sur les outils, méthodes et enjeux de gouvernance de l’IA pour la statistique officielle."
lang: fr
translation_en: /weekly-monitor/
translation_fr: /fr/veille/
---

<p class="page-lede">La veille hebdomadaire suit les nouveautés relatives aux outils, méthodes, rapports et enjeux de gouvernance de l’IA pour les enquêtes, les recensements, les données administratives et les statistiques officielles.</p>

<p><a href="{{ '/feed.xml' | relative_url }}">S’abonner au flux RSS</a> · <a href="{{ '/fr/' | relative_url }}">Tous les articles en français</a></p>

{% assign french_posts = site.posts | where: "lang", "fr" | where_exp: "post", "post.rubric != 'perspectives'" %}
<div class="post-list">
  {% for post in french_posts %}
    {% include post-card.html post=post excerpt_limit=210 date_format="%d/%m/%Y" heading_level="h2" %}
  {% endfor %}
</div>
