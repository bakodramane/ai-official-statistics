---
layout: page
title: Archive
permalink: /archive/
description: "Chronological archive of AI for Official Statistics posts by Dramane Bako."
lang: en
translation_en: /archive/
translation_fr: /fr/
---

<p class="page-lede">A chronological index of all {{ site.posts.size }} posts in the AI for Official Statistics knowledge hub, covering both English and French updates.</p>

<div class="archive-toolbar" aria-label="Archive browsing options">
  <div class="archive-toolbar__links">
    <a href="{{ '/en/' | relative_url }}" hreflang="en">English posts</a>
    <a href="{{ '/fr/' | relative_url }}" hreflang="fr">Articles en français</a>
    <a href="{{ '/topics/' | relative_url }}">Topics</a>
    <a href="{{ '/feed.xml' | relative_url }}">RSS feed</a>
  </div>
</div>

<div class="archive-search" role="search" aria-label="Search archive">
  <div class="archive-search__field">
    <label for="archive-search-input">Search</label>
    <input id="archive-search-input" type="search" placeholder="Filter by title, summary, tag or category" autocomplete="off">
  </div>
  <div class="archive-search__filter">
    <label for="archive-language-filter">Language</label>
    <select id="archive-language-filter">
      <option value="all">All languages</option>
      <option value="en">English</option>
      <option value="fr">Français</option>
    </select>
  </div>
  <div class="archive-search__meta">
    <p id="archive-search-status" class="archive-search__status" aria-live="polite"></p>
    <button type="button" id="archive-search-reset" class="button button--small" hidden>Reset filters</button>
  </div>
</div>

<div class="post-list archive-list" id="archive-results">
  {% for post in site.posts %}
    {% include post-card.html post=post excerpt_limit=170 heading_level="h2" show_lang=true compact=true %}
  {% endfor %}
</div>

<p id="archive-empty-state" class="empty-state" hidden>No articles match your current search or language filter.</p>

<script>
  (function () {
    var input = document.getElementById('archive-search-input');
    var language = document.getElementById('archive-language-filter');
    var status = document.getElementById('archive-search-status');
    var resetBtn = document.getElementById('archive-search-reset');
    var emptyState = document.getElementById('archive-empty-state');
    var cards = Array.prototype.slice.call(document.querySelectorAll('#archive-results .post-card'));

    function updateArchive() {
      var query = input.value.trim().toLowerCase();
      var selectedLanguage = language.value;
      var visible = 0;

      cards.forEach(function (card) {
        var matchesQuery = !query || (card.getAttribute('data-search') || '').indexOf(query) !== -1;
        var matchesLanguage = selectedLanguage === 'all' || card.getAttribute('data-lang') === selectedLanguage;
        var show = matchesQuery && matchesLanguage;
        card.hidden = !show;
        if (show) visible += 1;
      });

      status.textContent = visible + ' of ' + cards.length + ' article' + (cards.length === 1 ? '' : 's') + ' shown';
      resetBtn.hidden = !(query || selectedLanguage !== 'all');
      emptyState.hidden = visible > 0;
    }

    resetBtn.addEventListener('click', function () {
      input.value = '';
      language.value = 'all';
      updateArchive();
      input.focus();
    });

    input.addEventListener('input', updateArchive);
    language.addEventListener('change', updateArchive);
    updateArchive();
  }());
</script>
