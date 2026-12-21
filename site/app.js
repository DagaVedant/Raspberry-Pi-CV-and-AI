(() => {
  document.body.classList.remove('no-js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // reveal on scroll
  if (reduce) {
    document.querySelectorAll('.rv').forEach(el => el.classList.add('in'));
  } else {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { io.unobserve(e.target); e.target.classList.add('in'); }
    }), { threshold: .12, rootMargin: '0px 0px -6% 0px' });
    document.querySelectorAll('.rv').forEach(el => io.observe(el));
  }
  if (location.hash === '#static') document.querySelectorAll('.rv').forEach(el => el.classList.add('in'));

  // project cards: hover lifts the card to the centre of the screen
  const grid = document.getElementById('grid');
  if (grid && !reduce && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    let active = null;
    const place = () => {
      if (!active) return;
      active.card.style.setProperty('--dx', `${innerWidth / 2 - (active.cx - scrollX)}px`);
      active.card.style.setProperty('--dy', `${innerHeight / 2 - (active.cy - scrollY)}px`);
    };
    const close = () => {
      if (!active) return;
      active.card.classList.remove('is-peek');
      active.card.style.removeProperty('--dx');
      active.card.style.removeProperty('--dy');
      active.cell.classList.remove('is-peek');
      grid.classList.remove('has-peek');
      active = null;
    };
    const open = (cell) => {
      if (active && active.cell === cell) return;
      close();
      const card = cell.querySelector('.gt');
      if (!card) return;
      const r = card.getBoundingClientRect();
      active = { cell, card, cx: r.left + r.width / 2 + scrollX, cy: r.top + r.height / 2 + scrollY };
      cell.classList.add('is-peek');
      grid.classList.add('has-peek');
      place();
      card.classList.add('is-peek');
    };
    grid.querySelectorAll('.cell').forEach(cell => {
      const card = cell.querySelector('.gt');
      if (!card) return;
      // Only the card under the cursor opens. Leaving it resets at once.
      cell.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') open(cell); });
      cell.addEventListener('pointerleave', close);
      card.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && active && active.cell === cell) open(cell); });
      card.addEventListener('pointerleave', close);
      card.addEventListener('focus', () => open(cell));
      card.addEventListener('blur', close);
      cell.addEventListener('click', e => {
        if (e.target.closest('.gt')) return;
        close();
        location.href = card.href;
      });
    });
    addEventListener('wheel', close, { passive: true });
    addEventListener('scroll', close, { passive: true });
    addEventListener('resize', place);
    addEventListener('blur', close);
    addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  }
})();
