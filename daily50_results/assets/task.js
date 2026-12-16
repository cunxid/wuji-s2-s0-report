(() => {
  const frame = document.getElementById('motion-view');
  const buttons = [...document.querySelectorAll('[data-view]')];
  buttons.forEach(button => button.addEventListener('click', () => {
    if (!frame) return;
    frame.src = button.dataset.view;
    frame.title = button.dataset.title;
    document.getElementById('view-title').textContent = button.dataset.title;
    buttons.forEach(b => { b.classList.toggle('selected', b === button); b.setAttribute('aria-pressed', String(b === button)); });
  }));
})();
