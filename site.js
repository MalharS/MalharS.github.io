{
  // ---- Lightbox: each .thumb carries its project's full image list ----
  const lb = document.getElementById('lb');
  if (lb && lb.showModal) {
    const big = lb.querySelector('img'), cap = lb.querySelector('p');
    const prev = lb.querySelector('.prev'), next = lb.querySelector('.next');
    let list = [], idx = 0;
    const show = () => {
      big.src = list[idx][0]; big.alt = list[idx][1];
      cap.textContent = list[idx][1] + (list.length > 1 ? `  (${idx + 1} / ${list.length})` : '');
      prev.hidden = next.hidden = list.length < 2;
    };
    const step = d => { idx = (idx + d + list.length) % list.length; show(); };
    document.addEventListener('click', ev => {
      const t = ev.target.closest('.thumb');
      if (!t) return;
      try { list = JSON.parse(t.dataset.imgs); } catch { return; }
      idx = 0; show(); lb.showModal();
    });
    prev.addEventListener('click', () => step(-1));
    next.addEventListener('click', () => step(1));
    lb.querySelector('.close').addEventListener('click', () => lb.close());
    lb.addEventListener('click', ev => { if (ev.target === lb) lb.close(); });
    lb.addEventListener('keydown', ev => {
      if (ev.key === 'ArrowLeft') step(-1);
      if (ev.key === 'ArrowRight') step(1);
    });
  }

  // ---- Discipline filter on the Analysis page (also driven by #structural etc.) ----
  const chips = [...document.querySelectorAll('.chip')];
  if (chips.length) {
    const cards = [...document.querySelectorAll('.an')];
    const apply = f => {
      chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.f === f)));
      cards.forEach(c => { c.hidden = f !== 'all' && !c.dataset.cats.split(' ').includes(f); });
    };
    chips.forEach(c => c.addEventListener('click', () => {
      apply(c.dataset.f);
      history.replaceState(null, '', c.dataset.f === 'all' ? location.pathname : '#' + c.dataset.f);
    }));
    const fromHash = () => {
      const h = location.hash.slice(1);
      if (chips.some(c => c.dataset.f === h)) apply(h);
    };
    window.addEventListener('hashchange', fromHash);
    fromHash();
  }
}
