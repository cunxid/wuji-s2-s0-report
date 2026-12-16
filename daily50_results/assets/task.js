(() => {
  document.querySelectorAll('[data-viewer]').forEach(viewer => {
    const frame = viewer.querySelector('iframe');
    const buttons = [...viewer.querySelectorAll('[data-view]')];
    buttons.forEach(button => button.addEventListener('click', () => {
      frame.src = button.dataset.view;
      frame.title = button.dataset.title;
      viewer.querySelector('.viewer-note').textContent = button.dataset.note || '';
      viewer.querySelector('.viewer-open').href = button.dataset.view;
      buttons.forEach(b => { b.classList.toggle('selected', b === button); b.setAttribute('aria-pressed', String(b === button)); });
    }));
  });
})();
