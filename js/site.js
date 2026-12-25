// Phoenix Softworks: the phone menu, the header, entrances on scroll, light motion, the picture viewer,
// the answers that open smoothly, the launch price date and (when the site is bilingual) the language switch.
// No tracking, no cookies, nothing leaves the page. With "reduce motion" switched on in the visitor's
// device, nothing moves: everything is simply shown.
(() => {
  const html = document.documentElement;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;   // a mouse, not a finger
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

  // ------------------------------------------------------------ language switch (only if the site is built with Bangla)
  const switches = $$('.lang');
  if (switches.length) {
    const store = {
      get() { try { return localStorage.getItem('lang'); } catch (_) { return null; } },
      set(v) { try { localStorage.setItem('lang', v); } catch (_) {} },
    };
    const setLanguage = lang => {
      html.classList.toggle('lang-bn', lang === 'bn');
      html.lang = lang;
      for (const b of switches) b.textContent = lang === 'bn' ? 'English' : 'বাংলা';
    };
    const asked = new URLSearchParams(location.search).get('lang');  // ?lang=bn from a Bangla post
    setLanguage(asked === 'bn' || asked === 'en' ? asked : store.get() || 'en');
    for (const b of switches) b.addEventListener('click', () => {
      const next = html.classList.contains('lang-bn') ? 'en' : 'bn';
      store.set(next);
      setLanguage(next);
    });
  }

  // ------------------------------------------------------------ header and phone menu
  const header = $('header.top');
  const menu = $('.menu'), nav = $('nav.main');
  const closeMenu = () => { nav.classList.remove('open'); header.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); };
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    header.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', open);
  });
  nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });

  // ------------------------------------------------------------ scroll: header glass, the vertical step line on phones
  const lines = $$('.steps');
  const phone = matchMedia('(max-width: 620px)');
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    header.classList.toggle('solid', scrollY > 40);
    if (phone.matches) for (const el of lines) {           // the line grows as you read down the steps
      const r = el.getBoundingClientRect();
      el.style.setProperty('--p', still ? 1 : clamp((innerHeight * 0.7 - r.top) / Math.max(r.height - 60, 1), 0, 1).toFixed(3));
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();

  // ------------------------------------------------------------ the launch price ends with 31 January 2027, Bangladesh time
  if (Date.now() >= Date.parse('2027-02-01T00:00:00+06:00')) html.classList.add('launch-over');

  // ------------------------------------------------------------ entrances: fade up, a little stagger
  const items = $$('.reveal');
  const byParent = new Map();
  for (const el of items) {                                  // 80 ms between neighbours, never more than 5 steps
    const n = byParent.get(el.parentElement) || 0;
    byParent.set(el.parentElement, n + 1);
    el.style.setProperty('--d', Math.min(n, 5) * 80 + 'ms');
  }
  if ('IntersectionObserver' in window && !still) {
    const watcher = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) { entry.target.classList.add('seen'); watcher.unobserve(entry.target); }
      }
    }, { threshold: 0.15, rootMargin: '0px 0px -4% 0px' });
    items.forEach(el => watcher.observe(el));
    const drawer = new IntersectionObserver(entries => {      // the horizontal line draws once
      for (const entry of entries) if (entry.isIntersecting) { entry.target.classList.add('drawn'); drawer.unobserve(entry.target); }
    }, { threshold: 0.25 });
    lines.forEach(el => drawer.observe(el));
  } else {
    items.forEach(el => el.classList.add('seen'));
    lines.forEach(el => el.classList.add('drawn'));
  }

  // ------------------------------------------------------------ loops pause when off screen or the tab is hidden
  let tabHidden = document.hidden;
  const onScreen = new Set();
  const sections = $$('main > section');
  if ('IntersectionObserver' in window) {
    const eyes = new IntersectionObserver(entries => {
      for (const entry of entries) {
        entry.target.classList.toggle('off', !entry.isIntersecting);
        if (entry.isIntersecting) onScreen.add(entry.target); else onScreen.delete(entry.target);
      }
    }, { rootMargin: '120px 0px' });
    sections.forEach(s => eyes.observe(s));
  }
  document.addEventListener('visibilitychange', () => {
    tabHidden = document.hidden;
    html.classList.toggle('tab-hidden', tabHidden);
    if (!tabHidden) kick();
  });

  // ------------------------------------------------------------ pointer motion: parallax, tilt, spotlight (mouse only)
  const parallax = $$('[data-parallax]').map(el => ({ el, amp: parseFloat(el.dataset.parallax) || 10, x: 0, y: 0, tx: 0, ty: 0 }));
  const tilts = $$('[data-tilt]').map(el => ({ el, host: el.closest('.product') || el, x: 0, y: 0, tx: 0, ty: 0, inside: false }));
  const spots = new Map();                                  // card -> { x, y, tx, ty }
  let pointer = null, running = false;

  function frame() {
    running = false;
    let busy = false;
    for (const p of parallax) {
      p.tx = pointer ? pointer.nx * p.amp : 0; p.ty = pointer ? pointer.ny * p.amp : 0;
      p.x += (p.tx - p.x) * 0.07; p.y += (p.ty - p.y) * 0.07;
      p.el.style.setProperty('--mx', p.x.toFixed(2) + 'px'); p.el.style.setProperty('--my', p.y.toFixed(2) + 'px');
      if (Math.abs(p.tx - p.x) > 0.05 || Math.abs(p.ty - p.y) > 0.05) busy = true;
    }
    for (const t of tilts) {
      t.x += (t.tx - t.x) * 0.1; t.y += (t.ty - t.y) * 0.1;
      t.el.style.transform = `rotateX(${(-t.y).toFixed(2)}deg) rotateY(${t.x.toFixed(2)}deg)`;
      if (Math.abs(t.tx - t.x) > 0.02 || Math.abs(t.ty - t.y) > 0.02) busy = true;
    }
    for (const [card, s] of spots) {
      s.x += (s.tx - s.x) * 0.25; s.y += (s.ty - s.y) * 0.25;
      card.style.setProperty('--sx', s.x.toFixed(1) + 'px'); card.style.setProperty('--sy', s.y.toFixed(1) + 'px');
      if (Math.abs(s.tx - s.x) > 0.5 || Math.abs(s.ty - s.y) > 0.5) busy = true;
    }
    if (busy && !tabHidden) kick();
  }
  function kick() { if (!running && !tabHidden) { running = true; requestAnimationFrame(frame); } }

  if (fine && !still) {
    addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse') return;
      pointer = { nx: (e.clientX / innerWidth - 0.5) * 2, ny: (e.clientY / innerHeight - 0.5) * 2 };
      for (const t of tilts) {
        const r = t.host.getBoundingClientRect();
        const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
        t.tx = inside ? ((e.clientX - r.left) / r.width - 0.5) * 9 : 0;      // a few degrees at most
        t.ty = inside ? ((e.clientY - r.top) / r.height - 0.5) * 7 : 0;
      }
      const card = e.target.closest && e.target.closest('.spot');
      if (card) {
        const r = card.getBoundingClientRect();
        const s = spots.get(card) || { x: e.clientX - r.left, y: e.clientY - r.top, tx: 0, ty: 0 };
        s.tx = e.clientX - r.left; s.ty = e.clientY - r.top;
        spots.set(card, s);
      }
      kick();
    }, { passive: true });
    document.addEventListener('pointerleave', () => { pointer = null; for (const t of tilts) { t.tx = 0; t.ty = 0; } kick(); });
  }

  // ------------------------------------------------------------ the phone and PC picture: stop the travelling dots for reduced motion
  if (still) for (const svg of $$('.la-wire')) if (svg.pauseAnimations) svg.pauseAnimations();

  // ------------------------------------------------------------ embers around the phoenix (a small canvas)
  const canvas = $('.embers');
  if (canvas && !still && canvas.getContext) {
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const sprite = (rgb) => {                                // one soft dot, drawn once, stamped many times
      const c = document.createElement('canvas'); c.width = c.height = 32;
      const g = c.getContext('2d'), grad = g.createRadialGradient(16, 16, 0, 16, 16, 16);
      grad.addColorStop(0, `rgba(${rgb},1)`); grad.addColorStop(0.35, `rgba(${rgb},.45)`); grad.addColorStop(1, `rgba(${rgb},0)`);
      g.fillStyle = grad; g.fillRect(0, 0, 32, 32); return c;
    };
    const dots = [sprite('255,196,120'), sprite('214,150,255'), sprite('255,120,210')];
    const COUNT = innerWidth < 700 ? 24 : 32;
    let W = 0, H = 0;
    const fit = () => {
      const r = canvas.getBoundingClientRect(); W = r.width; H = r.height;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    };
    const born = (p, fresh) => {
      p.x = Math.random() * W; p.y = fresh ? Math.random() * H : H * (0.8 + Math.random() * 0.25);
      p.size = 5 + Math.random() * 9; p.vy = 7 + Math.random() * 14;           // px per second, slow
      p.sway = 6 + Math.random() * 14; p.phase = Math.random() * 6.28; p.speed = 0.3 + Math.random() * 0.5;
      p.life = 0; p.span = 9 + Math.random() * 8; p.dot = dots[Math.random() * 3 | 0];
      if (fresh) p.life = Math.random() * p.span;
      return p;
    };
    let motes = [];
    let last = 0, raf = 0, alive = false;
    const loop = now => {
      raf = 0;
      if (tabHidden || !alive) return;
      const dt = Math.min((now - last) / 1000, 0.05); last = now;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      for (const p of motes) {
        p.life += dt; p.y -= p.vy * dt;
        if (p.life > p.span || p.y < -20) born(p, false);
        const k = p.life / p.span;
        const a = Math.sin(Math.PI * k) * 0.5;                   // fades in and out, never bright
        ctx.globalAlpha = a;
        const x = p.x + Math.sin(p.phase + p.life * p.speed) * p.sway;
        ctx.drawImage(p.dot, x - p.size, p.y - p.size, p.size * 2, p.size * 2);
      }
      raf = requestAnimationFrame(loop);
    };
    const run = () => { if (!raf && alive && !tabHidden) { last = performance.now(); raf = requestAnimationFrame(loop); } };
    fit();
    motes = Array.from({ length: COUNT }, () => born({}, true));
    const watch = new IntersectionObserver(es => { alive = es[0].isIntersecting; if (alive) run(); }, { rootMargin: '80px' });
    watch.observe(canvas);
    document.addEventListener('visibilitychange', () => { if (!document.hidden) run(); });
    let resizing = 0;
    addEventListener('resize', () => { clearTimeout(resizing); resizing = setTimeout(() => { fit(); motes.forEach(p => born(p, true)); }, 150); });
  }

  // ------------------------------------------------------------ Facebook reels: one picture of our own until play is pressed
  const reels = $('[data-reels]');
  if (reels) {
    const frame = $('[data-frame]', reels), picks = $$('.reel-pick', reels), openLink = $('.reel-open', reels);
    const reduce = matchMedia('(prefers-reduced-motion: reduce)');
    let current = picks[0];
    const cover = () => {
      const href = 'https://www.facebook.com/reel/' + current.dataset.reel + '/';
      frame.innerHTML = '<a class="reel-cover" target="_blank" rel="noopener"><img width="540" height="960"><span class="reel-play" aria-hidden="true"><i class="ring"></i><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span></a>';
      const a = $('.reel-cover', frame), img = $('img', a);
      a.href = href; a.setAttribute('aria-label', 'Play the video: ' + current.dataset.title);
      img.src = current.dataset.poster; img.alt = current.dataset.alt;
      openLink.href = href;
      a.addEventListener('click', e => { e.preventDefault(); play(); });
      frame.classList.remove('playing');
    };
    const play = () => {
      const href = 'https://www.facebook.com/reel/' + current.dataset.reel + '/';
      const f = document.createElement('iframe');
      f.src = 'https://www.facebook.com/plugins/video.php?href=' + encodeURIComponent(href) + '&show_text=false&width=360&autoplay=true';
      f.title = current.dataset.title + ' (Facebook video)';
      f.allow = 'autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share; fullscreen';
      f.allowFullscreen = true; f.setAttribute('scrolling', 'no'); f.setAttribute('frameborder', '0');
      frame.replaceChildren(f);
      frame.classList.add('playing');
    };
    $('.reel-cover', frame).addEventListener('click', e => { e.preventDefault(); play(); });
    picks.forEach(p => p.addEventListener('click', e => {
      e.preventDefault();
      if (p === current && frame.classList.contains('playing')) return;
      current = p;
      picks.forEach(x => x.classList.toggle('on', x === p));
      cover();
      play();
    }));
  }

  // ------------------------------------------------------------ pictures open in a viewer
  const pictures = $$('.gallery a, .windows a');
  if (pictures.length) {
    const box = document.createElement('div');
    box.className = 'lightbox'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Picture');
    box.innerHTML = '<button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';
    document.body.appendChild(box);
    const close = $('.x', box);
    let big = null;                                           // the picture is made when first needed
    let opener = null;
    const hide = () => { box.classList.remove('open'); if (opener) opener.focus({ preventScroll: true }); opener = null; };
    const show = a => {
      opener = a;
      if (!big) { big = document.createElement('img'); box.appendChild(big); }
      big.src = a.href; big.alt = ($('img', a) || {}).alt || '';
      box.classList.add('open');
      close.focus({ preventScroll: true });
    };
    pictures.forEach(a => a.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;   // let "open in new tab" work
      e.preventDefault(); show(a);
    }));
    box.addEventListener('click', e => { if (e.target !== big) hide(); });
    document.addEventListener('keydown', e => {
      if (!box.classList.contains('open')) return;
      if (e.key === 'Escape') hide();
      if (e.key === 'Tab') { e.preventDefault(); close.focus(); }     // the one button is the only stop
    });
  }

  // ------------------------------------------------------------ answers open and close smoothly
  for (const d of $$('.faq details')) {
    const sum = $('summary', d), body = $('p', d);
    if (!sum || !body) continue;
    if (d.open) d.classList.add('is-open');
    let anim = null;
    sum.addEventListener('click', e => {
      e.preventDefault();
      const opening = !d.classList.contains('is-open');
      if (still || !body.animate) { d.open = opening; d.classList.toggle('is-open', opening); return; }
      if (anim) anim.cancel();
      d.classList.toggle('is-open', opening);
      if (opening) d.open = true;
      const full = body.offsetHeight + 'px', pad = getComputedStyle(body).paddingBottom;
      const from = { height: '0px', paddingBottom: '0px', opacity: 0 }, to = { height: full, paddingBottom: pad, opacity: 1 };
      anim = body.animate(opening ? [from, to] : [to, from], { duration: 420, easing: 'cubic-bezier(.22, 1, .36, 1)' });
      anim.onfinish = () => { anim = null; if (!opening) d.open = false; };
      anim.oncancel = () => { anim = null; };
    });
  }
  // ------------------------------------------------------------ links the seller can change (installer, Quick Start, WhatsApp)
  // A button marked data-need is hidden until the seller's order page says that link is set; data-without shows
  // while it is not. They are hidden here as well as in the style file, so a stale cached style file cannot show them all.
  const needing = $$('[data-need], [data-without]'), api = $('meta[name="orders-api"]');
  const reveal = n => { n.style.display = ''; };
  if (needing.length && api && window.fetch) {
    for (const n of needing) n.style.display = 'none';
    fetch(api.content + '/api/config').then(r => r.json()).then(c => {
      const links = (c && c.links) || {};
      for (const n of needing) {
        if (n.dataset.need && links[n.dataset.need]) { n.classList.add('have'); reveal(n); }
        if (n.dataset.without && !links[n.dataset.without]) { n.classList.add('lack'); reveal(n); }
      }
    }).catch(() => { for (const n of needing) if (n.dataset.without) { n.classList.add('lack'); reveal(n); } });
  }

  // ------------------------------------------------------------ back to the top (appears after the first screens)
  const toTop = $('.to-top');
  if (toTop) {
    const update = () => toTop.classList.toggle('show', scrollY > 700);
    addEventListener('scroll', update, { passive: true });
    update();
    toTop.addEventListener('click', () => {
      scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' });
      const brand = $('.brand'); if (brand) brand.focus({ preventScroll: true });   // so a keyboard user starts again from the top
    });
  }
  // ------------------------------------------------------------ the Quick Start: English or Bangla (?lang=bn can be shared), and the contents bar follows the reader
  const seg = $('.seg');
  if (seg) {
    const set = (lang, remember) => {
      html.dataset.qs = lang;
      for (const b of $$('button', seg)) b.setAttribute('aria-pressed', b.dataset.qs === lang ? 'true' : 'false');
      if (remember) { const u = new URL(location.href); u.searchParams.set('lang', lang); history.replaceState(null, '', u); }
    };
    const asked = new URLSearchParams(location.search).get('lang') || navigator.language || '';   // a phone set to Bangla starts in Bangla
    set(asked.startsWith('bn') ? 'bn' : 'en', false);
    for (const b of $$('button', seg)) b.addEventListener('click', () => set(b.dataset.qs, true));
    const links = $$('.qs-toc a'), targets = links.map(a => $(a.getAttribute('href'))).filter(Boolean);
    if ('IntersectionObserver' in window && targets.length) {
      const spy = new IntersectionObserver(es => {
        for (const e of es) if (e.isIntersecting) for (const a of links) a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id);
      }, { rootMargin: '-30% 0px -60% 0px' });
      targets.forEach(el => spy.observe(el));
    }
  }

  // ------------------------------------------------------------ opened inside Messenger, Facebook or Instagram: their own browsers drop downloads
  // without a word, so the app's page offers to open itself in the phone's real browser (an address that Android understands)
  if (/Android/.test(navigator.userAgent) && /FBAN|FBAV|FB_IAB|Messenger|Instagram/.test(navigator.userAgent)) {
    html.classList.add('inside-app');
    for (const a of $$('a[data-outside]')) a.href = 'intent://' + location.host + location.pathname + location.search + '#Intent;scheme=https;end';
  }

  // home page: the menu scrolls to the parts of the page and marks the one you are reading
  const spyLinks = $$('nav.main a[data-spy]');
  if (spyLinks.length) {
    const parts = spyLinks.map(a => ({ a, el: a.dataset.spy === 'top' ? null : $('#' + a.dataset.spy) }));
    const contact = $('#contact');
    const mark = () => {
      const line = innerHeight * 0.4;
      let on = parts[0].a;
      for (const p of parts) if (p.el && p.el.getBoundingClientRect().top <= line) on = p.a;
      const c = contact && contact.getBoundingClientRect().top <= line;
      for (const { a } of parts) { if (a === on && !c) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }
      const btn = $('nav.main a.btn'); if (btn) { if (c) btn.setAttribute('aria-current', 'page'); else btn.removeAttribute('aria-current'); }
    };
    addEventListener('scroll', mark, { passive: true }); addEventListener('resize', mark); mark();
  }
})();
