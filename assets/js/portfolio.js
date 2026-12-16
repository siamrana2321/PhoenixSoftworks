/* Draws the product cards and the footer's product links from assets/js/products.js (load that file first).
   Nothing here needs editing when a product is added. */
(function () {
var products = window.PHOENIX_PRODUCTS || [];
const root = new URL('../../', document.currentScript.src);          // the top folder of the site, wherever it is served from
const here = p => new URL(p, root).href;
const AUTOPLAY = false;                                  // set to true to let the home slider advance by itself every 7 seconds
const LABEL = { 'live': 'Live', 'beta': 'Beta', 'coming-soon': 'Coming soon' };

function el(tag, cls, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
}


/* A sample product ("demo": true in products.js) is shown sealed: plain blurred shapes under a frosted "Coming soon" pane.
   It draws none of the product's own words or pictures, so nothing behind the pane can be read or guessed. */
const sealed = p => p.demo === true;
function bars(widths, cls) {
  const box = el('div', 'ghost ' + (cls || ''));
  box.setAttribute('aria-hidden', 'true');
  for (const w of widths) { const b = el('span'); b.style.width = w; box.append(b); }
  return box;
}
function seal() {
  const s = el('div', 'seal');
  s.innerHTML = '<span class="seal-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2.5"/><path d="M8 11V8a4 4 0 018 0v3"/></svg></span>';
  s.append(el('strong', 'seal-title', 'Coming soon'), el('span', 'seal-text', 'Something new from Phoenix Softworks is on its way.'));
  return s;
}
function sealedCard() {
  const art = el('article', 'pcard sealed reveal reveal-scale');
  art.dataset.status = 'sealed';
  art.setAttribute('role', 'group');
  art.setAttribute('aria-label', 'A new product, coming soon');
  const thumb = el('div', 'pcard-thumb ghost-art');
  thumb.setAttribute('aria-hidden', 'true');
  thumb.append(el('i'), el('i'), el('i'));
  const body = el('div', 'pcard-body');
  body.append(bars(['28%'], 'g-pill'), bars(['62%'], 'g-name'), bars(['88%'], 'g-line'), bars(['100%', '74%'], 'g-line'), bars(['22%', '18%', '26%'], 'g-tags'));
  art.append(thumb, body, seal());
  return art;
}
function sealedSlide(i, n) {
  const s = el('article', 'pslide sealed');
  s.dataset.status = 'sealed';
  s.setAttribute('role', 'group');
  s.setAttribute('aria-roledescription', 'slide');
  s.setAttribute('aria-label', (i + 1) + ' of ' + n + ': coming soon');
  const copy = el('div', 'pslide-copy');
  copy.setAttribute('aria-hidden', 'true');
  copy.append(bars(['120px'], 'g-pill'), bars(['72%'], 'g-big'), bars(['92%'], 'g-line'), bars(['100%', '96%', '60%'], 'g-line'), bars(['70px', '58px', '82px'], 'g-tags'), bars(['180px'], 'g-btn'));
  const art = el('div', 'pslide-art ghost-art');
  art.setAttribute('aria-hidden', 'true');
  art.append(el('i'), el('i'), el('i'));
  s.append(copy, art, seal());
  return s;
}

function card(p) {
  if (sealed(p)) return sealedCard();
  const status = LABEL[p.status] ? p.status : 'coming-soon';
  const open = status !== 'coming-soon' && p.url;
  const art = el('article', 'pcard reveal reveal-scale');
  art.dataset.status = status;
  art.dataset.id = p.id;

  const thumb = el('div', 'pcard-thumb');
  const img = document.createElement('img');
  img.src = here(p.thumbnail);
  img.alt = open ? p.name + ': a picture of the product' : 'Phoenix Softworks emblem, standing in for a product that is coming soon';
  img.width = 1200; img.height = 750; img.decoding = 'async';
  img.loading = 'lazy';
  thumb.append(img);

  const body = el('div', 'pcard-body');
  const state = el('p', 'pcard-status');
  state.append(el('span', 'pcard-dot'), document.createTextNode(LABEL[status]));
  const h = el('h3', 'pcard-name');
  if (open) {
    const a = el('a', 'pcard-link', p.name);
    a.href = here(p.url);
    h.append(a);
  } else h.textContent = p.name;
  body.append(state, h, el('p', 'pcard-tagline', p.tagline), el('p', 'pcard-desc', p.description));
  if (p.tags && p.tags.length) {
    const ul = el('ul', 'pcard-tags');
    for (const t of p.tags) ul.append(el('li', null, t));
    body.append(ul);
  }
  if (open) body.append(el('p', 'pcard-more', status === 'beta' ? 'Try the beta' : 'See the product'));
  art.append(thumb, body);
  return art;
}

for (const grid of document.querySelectorAll('[data-products]')) {
  const skip = grid.dataset.exclude;                       // a product page leaves itself out of "more products"
  const list = products.filter(p => p.id !== skip);
  grid.replaceChildren(...list.map(card));
  grid.removeAttribute('aria-busy');
  grid.classList.add('ready');
}

/* ---- the home page's product slider: one product at a time, swipe, arrows, tabs, a gentle auto-advance ---- */
function slide(p, i, n) {
  if (sealed(p)) return sealedSlide(i, n);
  const status = LABEL[p.status] ? p.status : 'coming-soon';
  const open = status !== 'coming-soon' && p.url;
  const s = el('article', 'pslide');
  s.dataset.status = status;
  s.setAttribute('role', 'group');
  s.setAttribute('aria-roledescription', 'slide');
  s.setAttribute('aria-label', (i + 1) + ' of ' + n + ': ' + p.name);

  const copy = el('div', 'pslide-copy');
  const state = el('p', 'pcard-status');
  state.append(el('span', 'pcard-dot'), document.createTextNode(LABEL[status]));
  const h = el('h3', 'pslide-name', p.name);
  h.setAttribute('translate', 'no');
  copy.append(state, h, el('p', 'pslide-tag', p.tagline), el('p', 'pslide-desc', p.description));
  if (p.tags && p.tags.length) {
    const ul = el('ul', 'pcard-tags');
    for (const t of p.tags) ul.append(el('li', null, t));
    copy.append(ul);
  }
  const art = el('div', 'pslide-art');
  const img = document.createElement('img');
  img.src = here(p.thumbnail);
  img.alt = open ? p.name + ': a picture of the product' : 'Phoenix Softworks emblem, standing in for a product that is coming soon';
  img.width = 1200; img.height = 750; img.decoding = 'async';
  if (i > 0) img.loading = 'lazy'; else img.fetchPriority = 'high';
  art.append(img);
  if (open) {
    const go = el('div', 'actions');
    const a = el('a', 'btn btn-main', status === 'beta' ? 'Try the beta' : 'View product');
    a.href = here(p.url);
    a.setAttribute('aria-label', (status === 'beta' ? 'Try the beta of ' : 'View ') + p.name);
    go.append(a);
    copy.append(go);
    const cover = el('a', 'pslide-cover');                  // the picture is a link too, but not another stop for the keyboard
    cover.href = a.href; cover.tabIndex = -1; cover.setAttribute('aria-hidden', 'true');
    art.append(cover);
  }
  s.append(copy, art);
  return s;
}

for (const box of document.querySelectorAll('[data-slider]')) {
  const n = products.length;
  const track = el('div', 'pslider-track');
  track.setAttribute('role', 'region'); track.setAttribute('aria-roledescription', 'carousel'); track.setAttribute('aria-label', 'Our products');
  const stage = el('div', 'pslider-stage');
  if (n < 2) {                                            // one product: no controls, nothing to loop
    track.append(slide(products[0], 0, 1));
    stage.append(track);
    box.replaceChildren(stage);
    box.classList.add('ready', 'single');
    continue;
  }
  const arrow = (cls, label, d) => {
    const b = el('button', 'pslider-btn ' + cls); b.type = 'button'; b.setAttribute('aria-label', label);
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>';
    return b;
  };
  const prev = arrow('prev', 'Previous product', 'M15 5l-7 7 7 7');
  const next = arrow('next', 'Next product', 'M9 5l7 7-7 7');
  const dots = el('div', 'pslider-dots');
  dots.setAttribute('role', 'group'); dots.setAttribute('aria-label', 'Choose a product');

  // the products three times over, side by side: the middle set is the real one. When the visitor settles on a
  // copy in the first or last set, the track quietly jumps by one set, so it never reaches an end (a circle).
  const items = [0, 1, 2].flatMap(() => products.map((p, i) => slide(p, i, n)));
  const total = items.length;
  items.forEach(s => s.setAttribute('aria-hidden', 'true'));
  track.append(...items);
  const dotBtns = products.map((p, i) => {
    const b = el('button', 'pslider-dot'); b.type = 'button'; b.setAttribute('aria-label', 'Show ' + (sealed(p) ? 'a product that is coming soon' : p.name));
    b.addEventListener('click', () => { stop(); let d = (i - pos % n + n) % n; if (d > n / 2) d -= n; goto(pos + d); });
    dots.append(b);
    return b;
  });
  stage.append(track, prev, next);
  box.replaceChildren(stage, dots);
  box.classList.add('ready');

  let pos = n, timer = 0, playing = false, visible = true, settle = 0;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const left = i => items[i].offsetLeft - (track.clientWidth - items[i].offsetWidth) / 2;   // scroll position that centres item i
  const nearest = () => {
    const mid = track.scrollLeft + track.clientWidth / 2;
    let k = 0, best = Infinity;
    items.forEach((s, i) => { const d = Math.abs(s.offsetLeft + s.offsetWidth / 2 - mid); if (d < best) { best = d; k = i; } });
    return k;
  };
  function show(p) {
    pos = p;
    items.forEach((s, k) => {
      const on = k === p;
      s.classList.toggle('on', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      s.querySelectorAll('a,button').forEach(x => { x.tabIndex = on ? 0 : -1; });
    });
    dotBtns.forEach((b, k) => { b.classList.toggle('on', k === p % n); if (k === p % n) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); });
  }
  function goto(p) {
    p = Math.max(0, Math.min(total - 1, p));
    track.scrollTo({ left: left(p), behavior: reduce.matches ? 'auto' : 'smooth' });
    show(p);
    clearTimeout(settle); settle = setTimeout(recentre, reduce.matches ? 0 : 700);
  }
  function recentre() {                                    // after a move: if on the first or last set, jump by one set (nobody can see it)
    if (drag) return;
    const p = nearest();
    if (p >= n && p < 2 * n) return;
    const q = p < n ? p + n : p - n;
    track.classList.add('jump');
    track.scrollLeft = left(q);
    show(q);
    requestAnimationFrame(() => requestAnimationFrame(() => track.classList.remove('jump')));
  }
  function play() {
    if (!AUTOPLAY || reduce.matches) return;
    playing = true;
    clearInterval(timer);
    timer = setInterval(() => { if (!document.hidden && visible) goto(pos + 1); }, 7000);
  }
  function stop() { playing = false; clearInterval(timer); }      // once someone uses the slider it stays where they put it
  new IntersectionObserver(e => { visible = e[0].isIntersecting; }, { threshold: .35 }).observe(box);

  track.addEventListener('scroll', () => {                // follows a swipe, a drag or a key press
    const p = nearest();
    if (p !== pos) show(p);
    clearTimeout(settle); settle = setTimeout(recentre, 160);
  }, { passive: true });
  prev.addEventListener('click', () => { stop(); goto(pos - 1); });
  next.addEventListener('click', () => { stop(); goto(pos + 1); });
  box.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { stop(); goto(pos + 1); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { stop(); goto(pos - 1); e.preventDefault(); }
  });
  for (const ev of ['pointerenter', 'focusin']) box.addEventListener(ev, () => { if (playing) clearInterval(timer); });
  for (const ev of ['pointerleave', 'focusout']) box.addEventListener(ev, () => { if (playing) play(); });

  // drag with a mouse, like a swipe on a phone (touch already swipes by itself)
  let drag = null, moved = false;
  track.addEventListener('pointerdown', e => {
    stop();
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    drag = { x: e.clientX, left: track.scrollLeft, from: pos }; moved = false;
  });
  addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    if (!moved && Math.abs(dx) > 6) { moved = true; track.classList.add('dragging'); }
    if (moved) track.scrollLeft = drag.left - dx;
  });
  addEventListener('pointerup', () => {
    if (!drag) return;
    const dx = track.scrollLeft - drag.left, from = drag.from;
    drag = null;
    if (!moved) return;
    track.classList.remove('dragging');
    goto(Math.abs(dx) > track.clientWidth * 0.1 ? from + (dx > 0 ? 1 : -1) : from);
  });
  items.forEach((s, k) => s.addEventListener('click', e => { if (k !== pos) { e.preventDefault(); stop(); goto(k); } }, true));
  track.addEventListener('click', e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  track.addEventListener('dragstart', e => e.preventDefault());
  addEventListener('resize', () => { clearTimeout(settle); settle = setTimeout(() => { track.classList.add('jump'); track.scrollLeft = left(pos); requestAnimationFrame(() => track.classList.remove('jump')); }, 120); });

  track.classList.add('jump');
  show(pos);
  track.scrollLeft = left(pos);
  addEventListener('load', () => { track.scrollLeft = left(pos); });
  requestAnimationFrame(() => requestAnimationFrame(() => track.classList.remove('jump')));
  if (!reduce.matches) play();
}
})();
