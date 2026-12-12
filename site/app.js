(() => {
  document.body.classList.remove('no-js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { io.unobserve(e.target); e.target.classList.add('in'); }
  }), { threshold: .12, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));
  if (location.hash === '#static') document.querySelectorAll('.rv').forEach(el => el.classList.add('in'));

  // theme pages: search and level filter
  const grid = document.getElementById('grid');
  if (!grid) return;
  const q = document.getElementById('q'), filters = document.getElementById('filters');
  const cards = [...grid.querySelectorAll('.gt')];
  let level = 'All';
  function apply() {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    let n = 0;
    cards.forEach(c => {
      const ok = (level === 'All' || c.dataset.level === level) && words.every(w => c.dataset.hay.includes(w));
      c.hidden = !ok; if (ok) n++;
    });
    document.getElementById('count').textContent = n === cards.length ? `${n} projects` : `${n} of ${cards.length} projects`;
    document.getElementById('empty').hidden = n > 0;
  }
  q.addEventListener('input', apply);
  q.addEventListener('keydown', e => { if (e.key === 'Escape') { q.value = ''; apply(); q.blur(); } });
  filters.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    level = b.dataset.l;
    filters.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    apply();
  });
  document.getElementById('clear').addEventListener('click', () => { q.value = ''; apply(); q.focus(); });
  addEventListener('keydown', e => {
    if (e.key === '/' && !e.metaKey && !e.ctrlKey && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
  });
  cards.forEach(c => {
    const v = c.querySelector('video');
    if (v && !reduce) { c.addEventListener('mouseenter', () => v.play().catch(() => {})); c.addEventListener('mouseleave', () => v.pause()); }
  });
})();
