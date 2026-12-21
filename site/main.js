(() => {
  'use strict';
  const cfg = window.CB_CONFIG || {};
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* ---------- nav, menu, mobile bar ---------- */
  const nav = $('#nav'), mbar = $('#mbar'), hero = $('#home');
  const onScroll = () => {
    const y = scrollY;
    nav.classList.toggle('solid', y > 30);
    const t = document.getElementById('ticketsSlot');
    const r = t && t.querySelector('iframe') ? t.getBoundingClientRect() : null;
    const overTickets = r && r.top < innerHeight - 80 && r.bottom > 80;
    mbar.classList.toggle('show', y > hero.offsetHeight * 0.7 && !overTickets);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const menu = $('#menu'), menuBtn = $('#menuBtn');
  const setMenu = (open) => {
    menu.hidden = !open;
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  menuBtn.addEventListener('click', () => setMenu(menu.hidden));
  $$('a', menu).forEach((a) => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) setMenu(false); });

  /* ---------- reveal on scroll ---------- */
  $$('.hero .reveal').forEach((el, i) => el.style.setProperty('--rd', (0.35 + i * 0.16) + 's'));
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  const watch = (root = document) => $$('.reveal:not(.in)', root).forEach((el) => io.observe(el));
  watch();

  /* ---------- countdown ---------- */
  const target = new Date(cfg.eventStart || '2027-02-18T18:00:00-05:00').getTime();
  const cd = $('#countdown');
  const units = { d: $('[data-u=d]', cd), h: $('[data-u=h]', cd), m: $('[data-u=m]', cd), s: $('[data-u=s]', cd) };
  const pad = (n) => String(n).padStart(2, '0');
  const tick = () => {
    let t = Math.max(0, target - Date.now());
    const d = Math.floor(t / 864e5); t -= d * 864e5;
    const h = Math.floor(t / 36e5); t -= h * 36e5;
    const m = Math.floor(t / 6e4); t -= m * 6e4;
    const s = Math.floor(t / 1e3);
    units.d.textContent = d; units.h.textContent = pad(h); units.m.textContent = pad(m); units.s.textContent = pad(s);
    if (target - Date.now() <= 0) { cd.innerHTML = '<p class="when" style="grid-column:1/-1">It’s Challah Bake night!</p>'; return; }
    setTimeout(tick, 1000 - (Date.now() % 1000));
  };
  tick();

  /* ---------- sponsorship tiers ---------- */
  const ICONS = {
    apron: 'M18 6h12M18 6v8l-8 4v24h28V18l-8-4V6M18 14c2 3 10 3 12 0M10 22H6M38 22h4M18 30h12v8H18z',
    bag: 'M10 16h28l-2 26H12zM18 16v-4a6 6 0 0 1 12 0v4',
    cover: 'M8 8h32v26H8zM8 34v6M14 34v6M20 34v6M26 34v6M32 34v6M40 34v6M24 13l6 10H18zM24 29l-6-10h12z',
    sack: 'M16 8h16l-3 5c6 4 11 12 11 20 0 7-5 9-16 9S8 40 8 33c0-8 5-16 11-20zM19 13h10M24 21v14M24 25l-4-3M24 25l4-3M24 30l-4-3M24 30l4-3',
    water: 'M20 4h8v6l4 6v28H16V16l4-6zM16 24h16M16 34h16',
    mat: 'M4 12h40v24H4zM12 18v12M10 18v4c0 2 4 2 4 0v-4M36 18v12M36 18c-3 2-3 6 0 7M20 24a4 4 0 1 0 8 0 4 4 0 1 0-8 0',
    candles: 'M17 20h6v22h-6zM31 20h6v22h-6zM14 44h12M28 44h12M20 18c-2-3 0-6 0-8 2 2 3 5 0 8zM34 18c-2-3 0-6 0-8 2 2 3 5 0 8z',
    magnet: 'M10 8h28v34H10zM10 16h28M16 22h4M24 22h4M32 22h0M16 28h4M24 28h4M16 34h4M24 34h4M33 38v-8M33 30c-2-2-1-4 0-6 1 2 2 4 0 6M16 4v6M32 4v6',
    plaque: 'M11 6h26v29H11zM15 10h18v21H15zM19 16h10M18 21h12M20 26h8M14 35l-5 7h30l-5-7M24 2v4',
    heart: 'M24 22c-4-6-12-2-8 4l8 7 8-7c4-6-4-10-8-4zM6 30l8 6h10M42 30l-8 6H24M6 30v8M42 30v8',
  };
  const TIERS = [
    { name: 'Aprons', price: 3600, icon: 'apron', sold: true },
    { name: 'Bags', price: 3600, icon: 'bag', sold: true },
    { name: 'Challah Covers', price: 1800, icon: 'cover', sold: true },
    { name: 'Shabbat Candle Times Magnet', price: 1800, icon: 'magnet', sold: true },
    { name: 'Ingredient Bags', price: 1500, icon: 'sack', sold: true },
    { name: 'Acrylic Beracha', price: 1200, icon: 'plaque', sold: true },
    { name: 'Water', price: 1000, icon: 'water' },
    { name: 'Placemats', price: 1000, icon: 'mat' },
    { name: 'Candles', price: 750, icon: 'candles' },
    { name: 'Mitzvah', price: 500, icon: 'heart', flag: 'Unlimited' },
  ];
  const money = (n) => '$' + n.toLocaleString('en-US');
  $('#tiers').innerHTML = TIERS.map((t, i) => `
    <article class="tier reveal${t.sold ? ' sold' : ''}${t.wide ? ' wide' : ''}" style="--rd:${(i % 4) * 0.08}s">
      ${t.flag ? `<span class="flag">${esc(t.flag)}</span>` : ''}
      <svg viewBox="0 0 48 48" aria-hidden="true"><path d="${ICONS[t.icon]}"/></svg>
      <h3>${esc(t.name)}</h3>
      <p class="price">${money(t.price)}</p>
      ${t.sold ? '<span class="stamp">Sold</span><span class="btn btn-ghost" aria-disabled="true">Sold out</span>'
               : `<a class="btn btn-ghost" href="${(cfg.givingFuelEmbed || '').trim() || !cfg.givingFuelLink ? '#give' : esc(cfg.givingFuelLink)}"${!(cfg.givingFuelEmbed || '').trim() && cfg.givingFuelLink ? ' target="_blank" rel="noopener"' : ''} aria-label="Sponsor ${esc(t.name)}, ${money(t.price)}">Sponsor</a>`}
    </article>`).join('');
  watch($('#tiers'));

  /* ---------- embeds (TicketSpice, GivingFuel) ---------- */
  const mountEmbed = (slot, code) => {
    code = (code || '').trim();
    if (!code) return;
    slot.innerHTML = '';
    if (!code.startsWith('<')) {
      const f = document.createElement('iframe');
      f.src = code; f.loading = 'lazy'; f.title = slot.id === 'ticketsSlot' ? 'Challah Bake tickets' : 'Challah Bake sponsorship';
      f.setAttribute('allow', 'payment');
      slot.appendChild(f);
      return;
    }
    // Embed snippet supplied by the site owner in config.js: insert it and re-run its scripts.
    const tpl = document.createElement('template');
    tpl.innerHTML = code;
    tpl.content.querySelectorAll('script').forEach((old) => {
      const s = document.createElement('script');
      [...old.attributes].forEach((a) => s.setAttribute(a.name, a.value));
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.appendChild(tpl.content);
  };
  const tixPopover = !!(cfg.ticketsPopover && cfg.ticketsLink);
  $$('[data-embed]').forEach((slot) => {
    if (tixPopover && slot.id === 'ticketsSlot') return;
    mountEmbed(slot, cfg[slot.dataset.embed]);
  });

  /* TicketSpice: fallback link under the ticket form */
  const tSlot = $('#ticketsSlot');
  if (tixPopover) {
    /* Pop-over: TicketSpice opens in a large window over the page */
    if (tSlot) tSlot.innerHTML = `<div class="soon donate">
      <span class="soon-ico" aria-hidden="true"></span>
      <h3>Tickets are on sale</h3>
      <p>Pick your seats and check out without leaving this page. Secure checkout by TicketSpice.</p>
      <a class="btn btn-gold" href="#ticketsSlot" data-tix>Get tickets</a>
    </div>`;
    const modal = document.createElement('div');
    modal.className = 'tix-modal';
    modal.hidden = true;
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.setAttribute('aria-label', 'Get tickets');
    modal.innerHTML = `<div class="tix-panel">
      <div class="tix-bar">
        <p class="tix-t">Get tickets <span>· Challah Bake 2027</span></p>
        <a class="tix-new" href="${esc(cfg.ticketsLink)}" target="_blank" rel="noopener">Open in new tab</a>
        <button type="button" class="tix-x" aria-label="Close">×</button>
      </div>
      <div class="tix-body"><p class="tix-load">Loading tickets…</p></div>
    </div>`;
    document.body.appendChild(modal);
    const body = modal.querySelector('.tix-body');
    let lastFocus = null, viaHistory = false;
    const open = () => {
      if (!modal.hidden) return;
      if (!body.querySelector('iframe')) {
        const f = document.createElement('iframe');
        f.src = cfg.ticketsLink; f.title = 'Challah Bake tickets'; f.setAttribute('allow', 'payment');
        body.appendChild(f);
      }
      lastFocus = document.activeElement;
      modal.hidden = false;
      document.documentElement.classList.add('tix-open');
      modal.querySelector('.tix-x').focus();
      history.pushState({ tix: 1 }, '', '#tickets'); viaHistory = true;
    };
    const close = (fromPop) => {
      if (modal.hidden) return;
      modal.hidden = true;
      document.documentElement.classList.remove('tix-open');
      if (lastFocus) lastFocus.focus({ preventScroll: true });
      if (viaHistory && !fromPop) { viaHistory = false; history.back(); }
      viaHistory = false;
    };
    document.addEventListener('click', (e) => {
      const a = e.target.closest('[data-tix], .btn[href="#register"], .btn[href="#ticketsSlot"]');
      if (!a) return;
      e.preventDefault();
      if (typeof setMenu === 'function') setMenu(false);
      open();
    });
    modal.querySelector('.tix-x').addEventListener('click', () => close());
    modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
    addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
    addEventListener('popstate', () => close(true));
    if (location.hash === '#tickets') { history.replaceState(null, '', location.pathname); open(); }
  } else if (tSlot && cfg.ticketsLink && (cfg.ticketsEmbed || '').trim()) {
    const fb = document.createElement('p');
    fb.className = 'embed-fallback';
    fb.innerHTML = `Form not loading? <a href="${esc(cfg.ticketsLink)}" target="_blank" rel="noopener">Open the secure ticket page</a>`;
    tSlot.after(fb);
  }

  /* GivingFuel donation link: turn the "coming soon" card into a donate card */
  const gSlot = $('#givingSlot');
  if (gSlot && cfg.givingFuelLink && (cfg.givingFuelEmbed || '').trim()) {
    const fb = document.createElement('p');
    fb.className = 'embed-fallback';
    fb.innerHTML = `Form not loading? <a href="${esc(cfg.givingFuelLink)}" target="_blank" rel="noopener">Open the secure donation form</a>`;
    gSlot.after(fb);
  }
  if (gSlot && cfg.givingFuelLink && !(cfg.givingFuelEmbed || '').trim()) {
    gSlot.innerHTML = `<div class="soon donate">
      <span class="soon-ico" aria-hidden="true"></span>
      <h3>Sponsor or donate online</h3>
      <p>Choose your sponsorship or make a gift in a few taps. Secure checkout by GivingFuel.</p>
      <a class="btn btn-gold" href="${esc(cfg.givingFuelLink)}" target="_blank" rel="noopener">Donate now</a>
    </div>`;
  }

  /* ---------- gallery ---------- */
  const grid = $('#galleryGrid');
  let photos = [];
  const placeholders = () => {
    grid.innerHTML = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => `<div class="ph reveal${i === 1 || i === 6 ? ' tall' : ''}" style="--rd:${(i % 4) * 0.06}s"></div>`).join('') +
      '<p class="ph-note reveal">Photos from past Challah Bakes are on their way.</p>';
    watch(grid);
  };
  fetch('/gallery.json', { cache: 'no-cache' })
    .then((r) => (r.ok ? r.json() : []))
    .then((list) => {
      photos = Array.isArray(list) ? list.filter((p) => p && p.src) : [];
      if (!photos.length) return placeholders();
      grid.innerHTML = photos.map((p, i) => `<button class="reveal${p.tall ? ' tall' : ''}" data-i="${i}" style="--rd:${(i % 4) * 0.06}s" aria-label="Open photo: ${esc(p.alt || 'Challah Bake')}"><img src="${esc(p.src)}" alt="${esc(p.alt || '')}" loading="lazy" decoding="async"></button>`).join('');
      watch(grid);
    })
    .catch(placeholders);

  const lb = $('#lightbox'), lbImg = $('img', lb), lbCap = $('figcaption', lb);
  let cur = 0, lastFocus = null;
  const show = (i) => {
    cur = (i + photos.length) % photos.length;
    const p = photos[cur];
    lbImg.src = p.src; lbImg.alt = p.alt || '';
    lbCap.textContent = [p.alt, p.year].filter(Boolean).join(' · ');
  };
  const openLb = (i) => { lastFocus = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; $('.lb-close', lb).focus(); };
  const closeLb = () => { lb.hidden = true; document.body.style.overflow = ''; lastFocus && lastFocus.focus(); };
  grid.addEventListener('click', (e) => { const b = e.target.closest('button[data-i]'); if (b) openLb(+b.dataset.i); });
  $('.lb-close', lb).addEventListener('click', closeLb);
  $('.lb-prev', lb).addEventListener('click', () => show(cur - 1));
  $('.lb-next', lb).addEventListener('click', () => show(cur + 1));
  lb.addEventListener('click', (e) => { if (e.target === lb) closeLb(); });
  lb.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });
  let sx = null;
  lb.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', (e) => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1));
    sx = null;
  });

  /* ---------- gold dust ---------- */
  const cv = $('#dust');
  if (cv && !reduce) {
    const ctx = cv.getContext('2d');
    let W = 0, H = 0, dpr = 1, parts = [], running = true, raf = 0;
    const size = () => {
      dpr = Math.min(devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * dpr; cv.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = W < 600 ? 34 : 70;
      parts = Array.from({ length: n }, () => spawn(true));
    };
    const spawn = (any) => ({
      x: Math.random() * W,
      y: any ? Math.random() * H : H + 10,
      r: 0.6 + Math.random() * 1.8,
      vy: 0.15 + Math.random() * 0.45,
      vx: (Math.random() - 0.5) * 0.2,
      ph: Math.random() * 6.28,
      a: 0.35 + Math.random() * 0.6,
    });
    const frame = (t) => {
      ctx.clearRect(0, 0, W, H);
      for (const p of parts) {
        p.y -= p.vy; p.x += p.vx + Math.sin(t / 1400 + p.ph) * 0.15;
        if (p.y < -10) Object.assign(p, spawn(false));
        const tw = 0.6 + 0.4 * Math.sin(t / 500 + p.ph * 3);
        ctx.globalAlpha = p.a * tw;
        ctx.fillStyle = p.r > 1.8 ? '#FFF1C6' : '#E8C46E';
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
      }
      ctx.globalAlpha = 1;
      if (running) raf = requestAnimationFrame(frame);
    };
    size();
    addEventListener('resize', () => { cancelAnimationFrame(raf); size(); if (running) raf = requestAnimationFrame(frame); });
    new IntersectionObserver(([en]) => {
      running = en.isIntersecting;
      cancelAnimationFrame(raf);
      if (running) raf = requestAnimationFrame(frame);
    }).observe(cv);
  }
})();
