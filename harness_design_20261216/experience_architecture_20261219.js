(() => {
  const root = document.querySelector('.experience-architecture');
  if (!root) return;
  const buttons = [...root.querySelectorAll('[data-exp-select]')];
  const panels = [...root.querySelectorAll('[data-exp-panel]')];
  const cards = [...root.querySelectorAll('[data-exp-layer]')];
  const select = (layer) => {
    buttons.forEach((button) => {
      button.setAttribute('aria-pressed', String(button.dataset.expSelect === layer));
    });
    panels.forEach((panel) => { panel.hidden = panel.dataset.expPanel !== layer; });
    cards.forEach((card) => { card.classList.toggle('is-focused', card.dataset.expLayer === layer); });
  };
  buttons.forEach((button) => {
    button.addEventListener('click', () => select(button.dataset.expSelect));
  });
  root.dataset.enhanced = 'true';
  select('context');
})();
