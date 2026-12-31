/* Milife Medicity homepage: header state, mobile menu, gentle reveal. No dependencies. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var AR = document.documentElement.lang === 'ar';
  var T = AR ? {
    more: 'اعرض جميع المسارات الـ21', fewer: 'اعرض مسارات أقل', shown: ' مسار تعافٍ معروض',
    hello: 'مرحبًا ماي لايف مدسيتي، أرغب في حجز استشارة.', name: 'الاسم', who: 'لمن', country: 'الدولة', wa: 'واتساب', cond: 'الحالة', what: 'ما حدث',
    open: 'إغلاق القائمة', closed: 'فتح القائمة'
  } : {
    more: 'Show all 21 pathways', fewer: 'Show fewer pathways', shown: ' recovery pathways shown',
    hello: 'Hello Milife Medicity, I would like to book a consultation.', name: 'Name', who: 'For', country: 'Country', wa: 'WhatsApp', cond: 'Condition', what: 'What happened',
    open: 'Close menu', closed: 'Open menu'
  };
  var header = document.getElementById('header');
  var nav = document.getElementById('nav');
  var toggle = document.getElementById('menuToggle');

  function onScroll() { header.classList.toggle('is-scrolled', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  function setMenu(open) {
    if (open) { header.classList.remove('is-hidden'); nav.style.setProperty('--nav-top', header.offsetHeight + 'px'); }
    document.documentElement.classList.toggle('menu-is-open', open);
    nav.classList.toggle('is-open', open);
    header.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? T.open : T.closed);
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () { setMenu(!nav.classList.contains('is-open')); });
  nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1100) setMenu(false); });

  /* Floating WhatsApp steps aside once the footer (which has its own WhatsApp link) is on screen */
  var wa = document.querySelector('.wa-float'), foot = document.querySelector('.footer');
  if (wa && foot && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { wa.classList.toggle('is-hidden', en[0].isIntersecting); }, { threshold: 0.05 }).observe(foot);
  }
  /* ...and only appears once the hero (which has its own WhatsApp button) is scrolled past */
  var hero = document.querySelector('.hero');
  if (wa && hero && 'IntersectionObserver' in window) {
    wa.classList.add('before-hero');
    new IntersectionObserver(function (en) { wa.classList.toggle('before-hero', en[0].isIntersecting); }, { threshold: 0.15 }).observe(hero);
  }

  /* Trust figures count up once, gently, when first seen. Final values are already in the HTML. */
  var counters = Array.prototype.slice.call(document.querySelectorAll('[data-count]'));
  if (counters.length && !reduce && 'IntersectionObserver' in window) {
    var fmt = function (n) { return n.toLocaleString('en-US'); };
    var run = function (el) {
      var to = parseInt(el.getAttribute('data-count'), 10), suf = el.getAttribute('data-suffix') || '', dec = parseInt(el.getAttribute('data-decimals') || '0', 10), t0 = null, dur = 1800;
      var tick = function (t) {
        if (!t0) t0 = t;
        var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = (dec ? (to * e / Math.pow(10, dec)).toFixed(dec) : fmt(Math.round(to * e))) + suf;
        if (p < 1) requestAnimationFrame(tick); else el.classList.add('is-done');
      };
      requestAnimationFrame(tick);
    };
    var co = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { run(x.target); co.unobserve(x.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* Recovery pathways: icon cards, filter chips, show-all toggle */
  (function () {
    var grid = document.getElementById('tgrid'); if (!grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.tcard'));
    var btn = document.getElementById('moreToggle'), status = document.getElementById('path-status');
    var chips = Array.prototype.slice.call(document.querySelectorAll('.path-filter .chip'));
    var filter = 'all', open = grid.hasAttribute('data-all'), seen = reduce || !('IntersectionObserver' in window);
    var render = function () {
      var shown = 0, k = 0;
      cards.forEach(function (c) {
        var match = filter === 'all' || c.getAttribute('data-cat') === filter;
        var hide = !match || (filter === 'all' && !open && c.classList.contains('tcard--more'));
        c.classList.toggle('is-gone', hide);
        c.classList.toggle('is-solo', filter !== 'all');
        if (!hide) { shown++; c.style.setProperty('--i', k++); c.classList.remove('is-in'); if (seen) { void c.offsetWidth; c.classList.add('is-in'); } }
      });
      grid.classList.toggle('is-open', open || filter !== 'all');
      if (btn) { btn.hidden = filter !== 'all'; btn.setAttribute('aria-expanded', String(open)); btn.firstChild.nodeValue = open ? T.fewer : T.more; }
      if (status) status.textContent = shown + T.shown;
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        filter = chip.getAttribute('data-filter');
        chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === chip)); });
        render();
      });
    });
    if (btn) btn.addEventListener('click', function () { open = !open; render(); });
    render();
    if (!seen) {
      var reveal = function () { if (seen) return; seen = true; render(); };
      var gio = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { reveal(); gio.disconnect(); } }, { threshold: 0.12 });
      gio.observe(grid);
      setTimeout(reveal, 4000);
    }
  })();


  /* Pathway cards: cursor spotlight (fine pointers only) */
  (function () {
    var grid = document.getElementById('tgrid');
    if (!grid || reduce || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
    grid.addEventListener('pointermove', function (e) {
      var a = e.target.closest('.tcard a'); if (!a) return;
      var r = a.getBoundingClientRect();
      a.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      a.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  })();


  /* Mobile CTA dock tucks away over the closing CTA and footer (they carry the same actions) */
  (function () {
    var bar = document.querySelector('.mobile-bar'); if (!bar || !('IntersectionObserver' in window)) return;
    var targets = [document.querySelector('.close'), document.querySelector('.footer')].filter(Boolean), vis = new Set();
    /* on a phone held sideways the dock would sit over the 360° tour's own buttons, so it steps aside while the tour is in view */
    var tour = document.getElementById('vtViewer'), short = window.matchMedia('(orientation: landscape) and (max-height: 500px)'), tourIn = false;
    function sync() { bar.classList.toggle('is-tucked', vis.size > 0 || (tourIn && short.matches)); }
    var io2 = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) vis.add(x.target); else vis.delete(x.target); });
      sync();
    }, { threshold: 0.15 });
    targets.forEach(function (t) { io2.observe(t); });
    if (tour) {
      new IntersectionObserver(function (en) { tourIn = en[0].isIntersecting; sync(); }, { threshold: 0.4 }).observe(tour);
      if (short.addEventListener) short.addEventListener('change', sync);
    }
  })();


  /* Trust numbers: one-time staged entrance */
  (function () {
    var t = document.querySelector('.trust'); if (!t) return;
    if (reduce || !('IntersectionObserver' in window)) { t.classList.add('is-live'); return; }
    t.classList.add('is-armed');
    var tio = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { t.classList.add('is-live'); tio.disconnect(); } }, { threshold: 0.35 });
    tio.observe(t);
    setTimeout(function () { t.classList.add('is-live'); }, 6000);
  })();


  /* Book a consultation: validate, then hand off to WhatsApp with a prefilled message */
  (function () {
    var form = document.getElementById('bookForm'); if (!form) return;
    var done = document.getElementById('bookDone'), err = document.getElementById('bf-error'), again = document.getElementById('bookAgain');
    var req = ['name', 'country', 'phone', 'condition'];
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true, first = null;
      req.forEach(function (n) {
        var el = form.elements[n], bad = !el.value || !el.value.trim() || (n === 'phone' && el.value.replace(/\D/g, '').length < 7);
        el.closest('.bf-field').classList.toggle('is-invalid', bad);
        el.setAttribute('aria-invalid', String(bad));
        if (bad) { ok = false; if (!first) first = el; }
      });
      err.hidden = ok;
      if (!ok) { first.focus(); return; }
      var f = form.elements;
      var msg = T.hello + '\n\n' +
        T.name + ': ' + f.name.value.trim() + '\n' +
        T.who + ': ' + f['for'].value + '\n' +
        T.country + ': ' + f.country.value + '\n' +
        T.wa + ': ' + f.phone.value.trim() + '\n' +
        T.cond + ': ' + f.condition.value +
        (f.message.value.trim() ? '\n\n' + T.what + ': ' + f.message.value.trim() : '');
      window.open('https://wa.me/919526360000?text=' + encodeURIComponent(msg), '_blank', 'noopener');
      form.hidden = true; done.hidden = false; done.focus();
    });
    form.addEventListener('input', function (e) { var fld = e.target.closest('.bf-field'); if (fld && e.target.value) { fld.classList.remove('is-invalid'); e.target.removeAttribute('aria-invalid'); } });
    if (again) again.addEventListener('click', function (e) { e.preventDefault(); done.hidden = true; form.hidden = false; form.elements.name.focus(); });
  })();


  /* Language switch: slide the thumb, then change page */
  (function () {
    var sw = document.querySelector('.lang-switch'); if (!sw) return;
    var link = sw.querySelector('a.ls-opt'); if (!link) return;
    link.addEventListener('click', function (e) {
      if (reduce || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      sw.classList.toggle('is-en'); sw.classList.toggle('is-ar'); sw.classList.add('is-going');
      setTimeout(function () { location.href = link.href; }, 320);
    });
  })();



  /* Fast navigation: prefetch internal pages on hover / touch, fade images in as they load */
  (function () {
    var done = {};
    var pre = function (e) {
      var a = e.target.closest && e.target.closest('a[href$=".html"]'); if (!a) return;
      var h = a.getAttribute('href'); if (done[h] || /^https?:/.test(h)) return; done[h] = 1;
      var l = document.createElement('link'); l.rel = 'prefetch'; l.href = h; document.head.appendChild(l);
    };
    document.addEventListener('pointerover', pre, { passive: true });
    document.addEventListener('touchstart', pre, { passive: true });
    Array.prototype.forEach.call(document.querySelectorAll('img[loading="lazy"]'), function (im) {
      if (im.complete || im.closest('.doc')) return;
      im.classList.add('img-fade');
      im.addEventListener('load', function () { im.classList.add('is-loaded'); }, { once: true });
    });
  })();

  /* Blog category filter */
  (function () {
    var chips = Array.prototype.slice.call(document.querySelectorAll('[data-bf]')); if (!chips.length) return;
    var cards = Array.prototype.slice.call(document.querySelectorAll('.bl-grid .bl-card'));
    chips.forEach(function (c) { c.addEventListener('click', function () {
      var f = c.getAttribute('data-bf');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === c)); });
      cards.forEach(function (k) { k.hidden = f !== 'all' && k.getAttribute('data-cat') !== f; k.classList.toggle('is-flat', f !== 'all'); });
    }); });
  })();

  /* Campus gallery: campus switcher + category chips (without JS every photo simply shows) */
  (function () {
    var gx = document.querySelector('.gx'); if (!gx) return;
    var its = Array.prototype.slice.call(gx.querySelectorAll('.gx-it'));
    var cb = Array.prototype.slice.call(gx.querySelectorAll('.gx-camp-b')), kb = Array.prototype.slice.call(gx.querySelectorAll('.gx-cat'));
    var tour = gx.querySelector('.gx-360 a');
    var c = cb[0] && cb[0].dataset.c, k = 'all';
    var h = (location.hash || '').slice(1); if (cb.some(function (b) { return b.dataset.c === h; })) c = h;
    function apply() {
      cb.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.c === c ? 'true' : 'false'); });
      /* only offer categories this campus has photos for */
      kb.forEach(function (b) {
        var has = b.dataset.k === 'all' || its.some(function (x) { return x.dataset.c === c && x.dataset.k === b.dataset.k; });
        b.hidden = !has; if (!has && k === b.dataset.k) k = 'all';
      });
      kb.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.k === k ? 'true' : 'false'); });
      var first = true;
      its.forEach(function (x) {
        var on = x.dataset.c === c && (k === 'all' || x.dataset.k === k);
        var lead = on && first && k === 'all';
        x.hidden = !on; x.classList.toggle('is-lead', lead); if (on) first = false;
        var im = x.querySelector('img'); if (im) im.sizes = lead ? '(max-width: 640px) 92vw, (max-width: 1000px) 92vw, 62vw' : '(max-width: 1000px) 46vw, 31vw';
      });
      fill();
      if (tour) { var cur = cb.filter(function (b) { return b.dataset.c === c; })[0]; tour.textContent = tour.dataset.tour.replace('%s', cur ? cur.textContent : ''); }
    }
    /* stretch the last photo so the final row never ends with an empty gap */
    var grid = gx.querySelector('.gx-grid');
    function fill() {
      var on = its.filter(function (x) { x.style.gridColumn = ''; return !x.hidden; }); if (!on.length) return;
      var cols = getComputedStyle(grid).gridTemplateColumns.split(' ').length, cells = 0;
      on.forEach(function (x) { cells += x.classList.contains('is-lead') ? (cols > 2 ? 4 : 2) : 1; });
      var r = cells % cols; if (r) on[on.length - 1].style.gridColumn = 'span ' + (cols - r + 1);
    }
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(fill, 150); });
    cb.forEach(function (b) { b.addEventListener('click', function () { c = b.dataset.c; k = 'all'; apply(); if (history.replaceState) history.replaceState(null, '', '#' + c); }); });
    kb.forEach(function (b) { b.addEventListener('click', function () { k = b.dataset.k; apply(); }); });
    gx.classList.add('is-js'); apply();
  })();

  /* Gallery lightbox */
  (function () {
    var items = Array.prototype.slice.call(document.querySelectorAll('.lb-item')); if (!items.length) return;
    var AR = document.documentElement.lang === 'ar';
    var lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.hidden = false;
    lb.innerHTML = '<figure><img alt="" /><figcaption></figcaption></figure>' +
      '<button type="button" class="lb-close" aria-label="' + (AR ? 'إغلاق' : 'Close') + '">×</button>' +
      '<button type="button" class="lb-prev" aria-label="' + (AR ? 'السابق' : 'Previous') + '">‹</button>' +
      '<button type="button" class="lb-next" aria-label="' + (AR ? 'التالي' : 'Next') + '">›</button>';
    document.body.appendChild(lb);
    var img = lb.querySelector('img'), cap = lb.querySelector('figcaption'), cur = 0, last = null, set = items;
    var show = function (i) { cur = (i + set.length) % set.length; var a = set[cur]; img.src = a.getAttribute('href'); img.alt = a.dataset.cap; cap.textContent = a.dataset.cap; };
    var open = function (a) {
      /* step through the photos of the same group that are currently shown (campus gallery filters hide the rest) */
      var grid = a.parentNode; set = Array.prototype.slice.call(grid.querySelectorAll('.lb-item')).filter(function (x) { return !x.hidden; });
      last = document.activeElement; show(set.indexOf(a)); lb.classList.add('is-open'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus();
    };
    var close = function () { lb.classList.remove('is-open'); document.body.style.overflow = ''; if (last) last.focus(); };
    items.forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); open(a); }); });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(cur + 1);
      if (e.key === 'ArrowLeft') show(cur - 1);
    });
  })();


  var els = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('is-in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
  els.forEach(function (el) { io.observe(el); });
  /* Never leave content hidden (screenshots, slow observers) */
  setTimeout(function () { els.forEach(function (el) { el.classList.add('is-in'); }); }, 2500);

  /* ===== Premium motion layer ===== */
  (function () {
    var root = document.documentElement;
    var headerH = function () { return header.getBoundingClientRect().height; };

    /* 1. Smooth inertia scroll (desktop pointers only) */
    var lenis = null;
    if (!reduce && window.Lenis && matchMedia('(pointer: fine)').matches) {
      lenis = new window.Lenis({ lerp: 0.1, wheelMultiplier: 1, smoothWheel: true, syncTouch: false });
      window.miLenis = lenis;
      document.documentElement.classList.add('smooth-engine');
      var raf = function (t) { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
      document.querySelectorAll('a[href^="#"]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          var id = a.getAttribute('href'); if (id.length < 2) return;
          var el = document.querySelector(id); if (!el) return;
          e.preventDefault(); lenis.scrollTo(el, { offset: -headerH() + 1, duration: 1.4 });
        });
      });
    }

    /* 4. Progress line, smart header, parallax: one rAF-throttled scroll handler */
    var bar = document.getElementById('scrollProgress');
    var heroMedia = document.querySelector('.hero-media');
    var closeImg = document.querySelector('.close > img'), closeSec = document.querySelector('.close');
    var lastY = window.scrollY, ticking = false;
    var update = function () {
      ticking = false;
      var y = window.scrollY, max = document.documentElement.scrollHeight - innerHeight;
      if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
      var menuOpen = header.classList.contains('menu-open');
      if (!reduce && !menuOpen) header.classList.toggle('is-hidden', y > lastY && y > innerHeight * 0.6);
      if (y < lastY || y < 80) header.classList.remove('is-hidden');
      lastY = y;
      if (reduce) return;
      if (heroMedia && innerWidth > 640 && y < innerHeight * 1.2) heroMedia.style.transform = 'translate3d(0,' + (y * 0.28).toFixed(1) + 'px,0)';
      if (closeImg && closeSec) {
        var r = closeSec.getBoundingClientRect();
        if (r.bottom > 0 && r.top < innerHeight) {
          var p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
          closeImg.style.transform = 'translate3d(0,' + (p * -60).toFixed(1) + 'px,0)';
        }
      }
    };
    var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    if (lenis) lenis.on('scroll', onScroll);
    window.addEventListener('scroll', onScroll, { passive: true });
    update();
  })();

  /* Hero slideshow */
  (function () {
    var slides = Array.prototype.slice.call(document.querySelectorAll('.hero-slide'));
    var dots = Array.prototype.slice.call(document.querySelectorAll('.hero-dots button'));
    if (slides.length < 2) return;
    var cur = 0, timer;
    var show = function (i) {
      cur = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === cur); if (k === cur) { var im = s.querySelector('img'); if (im) im.loading = 'eager'; } });
      dots.forEach(function (d, k) { d.setAttribute('aria-current', String(k === cur)); });
    };
    var start = function () { if (!reduce) timer = setInterval(function () { show(cur + 1); }, 6500); };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { clearInterval(timer); show(k); start(); }); });
    start();
  })();
})();

/* Pathway cards: light up the card being pointed at, tapped or focused (same green as the featured card). */
(function () {
  var grids = document.querySelectorAll('.tgrid'); if (!grids.length) return;
  Array.prototype.forEach.call(grids, function (grid) {
    var lit = null;
    function light(card) {
      if (lit === card) return;
      if (lit) lit.classList.remove('is-lit');
      lit = card;
      if (card) { card.classList.add('is-lit'); grid.classList.add('has-lit'); }
      else grid.classList.remove('has-lit');
    }
    function pick(e) { var c = e.target.closest && e.target.closest('.tcard'); if (c && grid.contains(c)) light(c); }
    grid.addEventListener('mouseover', pick);
    grid.addEventListener('focusin', pick);
    grid.addEventListener('touchstart', pick, { passive: true });
    grid.addEventListener('pointerdown', pick);
    grid.addEventListener('mouseleave', function () { if (!grid.contains(document.activeElement)) light(null); });
    grid.addEventListener('focusout', function (e) { if (!grid.contains(e.relatedTarget)) light(null); });
  });
})();

/* Touch screens (phones, tablets): no hover, so light the card nearest the middle of the screen while scrolling. */
(function () {
  if (!window.matchMedia || !window.matchMedia('(hover: none)').matches) return;
  var grids = document.querySelectorAll('.tgrid'); if (!grids.length) return;
  var ticking = false;
  function update() {
    ticking = false;
    var mid = window.innerHeight / 2;
    Array.prototype.forEach.call(grids, function (grid) {
      var r = grid.getBoundingClientRect();
      var cur = grid.querySelector('.tcard.is-lit');
      if (r.bottom < mid * 0.4 || r.top > mid * 1.6) {           // grid well off screen: back to the default card
        if (cur) cur.classList.remove('is-lit'); grid.classList.remove('has-lit'); return;
      }
      var best = null, bestD = Infinity;
      Array.prototype.forEach.call(grid.querySelectorAll('.tcard'), function (c) {
        if (c.offsetParent === null) return;                       // hidden by a filter
        var b = c.getBoundingClientRect(); if (b.height === 0) return;
        var d = Math.abs((b.top + b.bottom) / 2 - mid);
        if (d < bestD) { bestD = d; best = c; }
      });
      if (best && best !== cur) { if (cur) cur.classList.remove('is-lit'); best.classList.add('is-lit'); grid.classList.add('has-lit'); }
    });
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.chip')) setTimeout(update, 60); });
  update();
})();
