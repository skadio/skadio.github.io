(() => {
  const nav = document.querySelector('#site-nav');
  const button = nav.querySelector('button');
  const visible = nav.querySelector('.visible-links');
  const overflow = nav.querySelector('.hidden-links');

  function setMenu(open) {
    overflow.classList.toggle('hidden', !open);
    button.classList.toggle('close', open);
    button.setAttribute('aria-expanded', String(open));
  }

  function fitNavigation() {
    // Measure the full row before moving trailing links into the dropdown.
    visible.append(...overflow.children);
    const width = nav.clientWidth;
    const icon = button.querySelector('.navicon');
    const reserved = button.classList.contains('hidden') ? 0 : icon.offsetWidth + 30;
    if (visible.offsetWidth > width - reserved) {
      button.classList.remove('hidden');
      const available = width - icon.offsetWidth - 30;
      while (visible.childElementCount > 1 && visible.offsetWidth > available) {
        overflow.prepend(visible.lastElementChild);
      }
    } else {
      setMenu(false);
      button.classList.add('hidden');
    }
  }

  button.addEventListener('click', () => setMenu(overflow.classList.contains('hidden')));
  new ResizeObserver(fitNavigation).observe(nav);
  document.fonts.ready.then(fitNavigation);

  const follow = document.querySelector('.author__urls-wrapper button');
  if (follow) {
    const links = follow.nextElementSibling;
    follow.addEventListener('click', () => {
      const open = follow.getAttribute('aria-expanded') !== 'true';
      follow.setAttribute('aria-expanded', String(open));
      const duration = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 200;
      if (open) follow.classList.add('open');
      const fade = links.animate({ opacity: open ? [0, 1] : [1, 0] }, duration);
      fade.onfinish = () => {
        if (follow.getAttribute('aria-expanded') === 'false') follow.classList.remove('open');
      };
    });
  }
})();
