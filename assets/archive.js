(() => {
  const toolbar = document.getElementById('archive-search');
  const input = document.getElementById('archive-search-input');
  const language = document.getElementById('archive-language-filter');
  const status = document.getElementById('archive-search-status');
  const reset = document.getElementById('archive-search-reset');
  const emptyState = document.getElementById('archive-empty-state');

  function normalise(text) {
    return text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  }

  const entries = Array.from(document.querySelectorAll('#archive-results .post-card'), card => {
    const title = card.querySelector('.post-card__title').textContent;
    const summary = card.querySelector('.post-card__summary')?.textContent ?? '';
    return { card, searchText: normalise(`${title} ${summary} ${card.dataset.search}`) };
  });

  function updateArchive() {
    const query = normalise(input.value.trim());
    const terms = query ? query.split(/\s+/) : [];
    const selectedLanguage = language.value;
    let visible = 0;

    for (const { card, searchText } of entries) {
      const matchesLanguage = selectedLanguage === 'all' || card.lang === selectedLanguage;
      card.hidden = !(matchesLanguage && terms.every(term => searchText.includes(term)));
      if (!card.hidden) visible += 1;
    }

    status.textContent = status.dataset.template
      .replace('{visible}', visible)
      .replace('{total}', entries.length);
    reset.hidden = !query && selectedLanguage === 'all';
    emptyState.hidden = visible > 0;
  }

  reset.addEventListener('click', () => {
    input.value = '';
    language.value = 'all';
    input.focus();
    updateArchive();
  });
  input.addEventListener('input', updateArchive);
  language.addEventListener('change', updateArchive);
  updateArchive();
  toolbar.hidden = false;
})();
