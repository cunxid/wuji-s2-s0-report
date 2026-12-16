(() => {
  const search = document.getElementById('task-search');
  const cards = [...document.querySelectorAll('.task-card')];
  const buttons = [...document.querySelectorAll('[data-filter]')];
  let filter = 'all';
  function update() {
    const query = search.value.trim().toLowerCase();
    let shown = 0;
    for (const card of cards) {
      const matchesFilter = filter === 'all' || (filter === 'success' && card.dataset.category === 'success') || (filter === 'motion' && card.dataset.motion === 'true') || (filter === 'no-motion' && card.dataset.motion === 'false');
      card.hidden = !matchesFilter || !card.dataset.search.toLowerCase().includes(query);
      if (!card.hidden) shown++;
    }
    document.getElementById('visible-count').textContent = `显示 ${shown} / ${cards.length} 项`;
    document.getElementById('empty-state').hidden = shown !== 0;
  }
  buttons.forEach(button => button.addEventListener('click', () => {
    filter = button.dataset.filter;
    buttons.forEach(b => { b.classList.toggle('selected', b === button); b.setAttribute('aria-pressed', String(b === button)); });
    update();
  }));
  search.addEventListener('input', update);
})();
