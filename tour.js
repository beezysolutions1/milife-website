/* Milife 360° virtual tour — Pannellum cube maps, custom controls. */
(function () {
  /* the VR module carries the same version stamp as this file, so updates reach visitors at once */
  var VER = (function (s) { return s && s.src.indexOf('?') > 0 ? s.src.slice(s.src.indexOf('?')) : ''; })(document.currentScript);
  var root = document.getElementById('vtViewer');
  if (!root || !window.pannellum) return;
  var stage = document.getElementById('vtStage');
  var data = JSON.parse(document.getElementById('vtData').textContent);
  var keys = data.map(function (d) { return d[0]; });
  var names = {}, pitch = {}, hi = {}, yaw = {}, loc = {}, links = {};
  var lo = {};
  var ver = {};   /* cache version of each place's cube faces (2 = sharpened low-res, 3 = AI-upscaled) */
  data.forEach(function (d) { names[d[0]] = d[1]; pitch[d[0]] = d[2] || 0; hi[d[0]] = !!d[3]; yaw[d[0]] = d[4] || 0; loc[d[0]] = d[5] || ''; links[d[0]] = d[6] || []; lo[d[0]] = !!d[7]; ver[d[0]] = d[8] || 0; });
  var goLabel = stage.getAttribute('data-go') || 'Go to';
  var locNames = JSON.parse((document.getElementById('vtLocs') || {}).textContent || '{}');
  var locBtns = Array.prototype.slice.call(document.querySelectorAll('.vt-loc'));
  var groupEls = Array.prototype.slice.call(document.querySelectorAll('.vt-group'));
  var locEl = document.getElementById('vtLoc');
  var poster = root.querySelector('.vt-poster');
  var nameEl = document.getElementById('vtName');
  var thumbs = Array.prototype.slice.call(document.querySelectorAll('.vt-th'));
  var gyroBtn = document.getElementById('vtGyro');
  var fullBtn = document.getElementById('vtFull');
  var viewer = null, cur = keys[0];
  var safe = false, fails = 0;   /* safe: fall back to the lighter faces after a graphics failure */

  function cube(k) {
    /* Large or high-density screens get the 2560 px faces (the VR set) where a place has them; phones keep 2048 px. */
    /* 2048 px already covers ~2400 device px at the 100° view; only true Retina screens wider than that gain from 2560. */
    var dpr = window.devicePixelRatio || 1;
    var big = !safe && hi[k] && !lo[k] && dpr >= 1.5 && ((document.getElementById('vtViewer') || {}).clientWidth || window.innerWidth) * dpr >= 2440 && window.matchMedia('(pointer: fine)').matches;
    return ['f', 'r', 'b', 'l', 'u', 'd'].map(function (x) { return 'images/360/' + k + '/' + (big ? 'vr/' : '') + x + '.jpg' + (ver[k] ? '?v=' + ver[k] : ''); });
  }
  /* Tiled pyramid of each place (512 px WebP tiles, 3 levels): a light 512 px view appears at once, then only the
     tiles in sight are fetched sharper. The whole-face JPEGs above stay for VR and the after-error fallback. */
  function tiles(k) {
    return { basePath: 'images/360/' + k + '/mr', path: '/%l/%s%y_%x', extension: 'webp' + (ver[k] ? '?v=' + ver[k] : ''),
      tileResolution: 512, maxLevel: 3, cubeResolution: 2048 };
  }
  function tileUrls(k, lv) {
    var t = tiles(k), n = 1 << (lv - 1), out = [];
    'frblud'.split('').forEach(function (s) { for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) out.push(t.basePath + '/' + lv + '/' + s + y + '_' + x + '.' + t.extension); });
    return out;
  }
  /* bring the viewer into view with an eased glide (smooth-scroll engine on desktop, native smooth elsewhere) */
  function glideTo(el) {
    var head = document.getElementById('header'), off = head ? head.getBoundingClientRect().height + 12 : 0;
    var L = window.miLenis;
    if (L) { L.scrollTo(el, { offset: -off, duration: 1.1, easing: function (x) { return 1 - Math.pow(1 - x, 4); } }); return; }
    window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - off, behavior: 'smooth' });
  }
  /* listed places of a campus (a few "walk" places have no thumbnail: they reuse a listed photo and are reached by arrows only) */
  var listed = {}; thumbs.forEach(function (t) { listed[t.getAttribute('data-scene')] = 1; });
  function locKeys(l) { return keys.filter(function (x) { return loc[x] === l && listed[x]; }); }
  /* places: one category of the current campus at a time, as a single strip */
  var catBtns = Array.prototype.slice.call(document.querySelectorAll('.vt-cat'));
  var groupOf = {};
  groupEls.forEach(function (g) {
    Array.prototype.forEach.call(g.querySelectorAll('.vt-th'), function (t) { groupOf[t.getAttribute('data-scene')] = g.getAttribute('data-g'); });
  });
  var rtl = document.documentElement.dir === 'rtl';
  function stripOf() { var g = groupEls.filter(function (x) { return !x.hidden; })[0]; return g && g.querySelector('.vt-list'); }
  function scrollBtns() {
    var s = stripOf(), btns = document.querySelectorAll('.vt-sc-b');
    if (!s) return;
    var max = s.scrollWidth - s.clientWidth, x = Math.abs(s.scrollLeft);
    btns[0].disabled = x < 4; btns[1].disabled = x > max - 4;
    document.querySelector('.vt-sc').hidden = max < 4;
  }
  function showGroup(gid, k) {
    catBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-g') === gid ? 'true' : 'false'); });
    groupEls.forEach(function (g) { g.hidden = g.getAttribute('data-g') !== gid; });
    var s = stripOf(), t = k && s && s.querySelector('.vt-th[data-scene="' + k + '"]');
    if (s && t) {   /* bring the current place into the strip without moving the page */
      var li = t.parentNode, sr = s.getBoundingClientRect(), r = li.getBoundingClientRect();
      if (r.left < sr.left || r.right > sr.right) s.scrollBy({ left: r.left - sr.left - (sr.width - r.width) / 2, behavior: 'smooth' });
    }
    setTimeout(scrollBtns, 400); scrollBtns();
  }
  function showLoc(l, k) {
    locBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-loc') === l ? 'true' : 'false'); });
    catBtns.forEach(function (b) { b.hidden = b.getAttribute('data-loc') !== l; });
    var first = catBtns.filter(function (b) { return b.getAttribute('data-loc') === l; })[0];
    showGroup(k && groupOf[k] ? groupOf[k] : first && first.getAttribute('data-g'), k);
    if (locEl && locNames[l]) locEl.textContent = locNames[l];
  }
  catBtns.forEach(function (b) { b.addEventListener('click', function () { showGroup(b.getAttribute('data-g')); var s = stripOf(); if (s) s.scrollLeft = 0; scrollBtns(); }); });
  Array.prototype.forEach.call(document.querySelectorAll('.vt-sc-b'), function (b) {
    b.addEventListener('click', function () {
      var s = stripOf(); if (!s) return;
      s.scrollBy({ left: (rtl ? -1 : 1) * +b.getAttribute('data-d') * s.clientWidth * 0.8, behavior: 'smooth' });
    });
  });
  groupEls.forEach(function (g) { var s = g.querySelector('.vt-list'); if (s) s.addEventListener('scroll', scrollBtns, { passive: true }); });
  window.addEventListener('resize', scrollBtns);
  var idxEl = document.getElementById('vtIdx');
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function mark(k) {
    cur = k;
    nameEl.textContent = names[k];
    showLoc(loc[k], k);
    if (idxEl) { var lk = locKeys(loc[k]), ix = lk.indexOf(k); idxEl.hidden = ix < 0; if (idxEl.previousElementSibling) idxEl.previousElementSibling.hidden = ix < 0; if (ix >= 0) idxEl.textContent = pad(ix + 1) + ' / ' + pad(lk.length); }
    if (!viewer && poster) {
      var pb = 'images/360/' + k + '/', pv = '.webp?v=' + (ver[k] === 4 ? 5 : ver[k] === 3 ? 4 : 3), ps = poster.previousElementSibling;
      if (ps && ps.tagName === 'SOURCE') ps.srcset = pb + 'poster-m' + pv;
      if (lo[k]) poster.removeAttribute('srcset'); else { poster.srcset = pb + 'poster' + pv + ' 1600w, ' + pb + 'poster-2x' + pv + ' 2880w'; poster.sizes = '100vw'; }
      poster.src = pb + 'poster' + pv; poster.alt = names[k];
    }
    thumbs.forEach(function (t) { t.setAttribute('aria-pressed', t.getAttribute('data-scene') === k ? 'true' : 'false'); });
  }
  /* walk-through arrows (from the client's 3DVista tour): a gold ring with the next place's name */
  var CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 14l6-6 6 6"/></svg>';
  function arrow(div, to) {
    div.innerHTML = '<span class="vt-hs-dot">' + CHEV + '</span><span class="vt-hs-l" dir="auto">' + names[to] + '</span>';
    div.setAttribute('role', 'button');
    div.setAttribute('tabindex', '0');
    div.setAttribute('aria-label', goLabel + ' ' + names[to]);
    div.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); start(to); }
    });
  }
  function hotSpots(k) {
    return links[k].filter(function (l) { return names[l[0]]; }).map(function (l) {
      return { type: 'scene', sceneId: l[0], yaw: l[1], pitch: l[2], cssClass: 'vt-hs', createTooltipFunc: arrow, createTooltipArgs: l[0] };
    });
  }
  /* fetch the neighbouring places in the background, so walking on is instant */
  var warmed = {};
  function warm(k) {
    links[k].forEach(function (l) {
      if (warmed[l[0]]) return; warmed[l[0]] = true;
      tileUrls(l[0], 1).forEach(fetchImg);
    });
    /* once the visitor has had a moment in this place, also fetch the next places' mid-level tiles */
    clearTimeout(warmT);
    warmT = setTimeout(function () {
      links[k].forEach(function (l) { if (warmed[l[0]] === 2) return; warmed[l[0]] = 2; tileUrls(l[0], 2).forEach(fetchImg); });
    }, 4000);
  }
  var warmT = 0;
  function fetchImg(u) { var im = new Image(); im.crossOrigin = 'anonymous'; im.src = u; }
  /* names shown on arrival must never overlap: keep the ones nearest the centre, mute the rest */
  function unclash() {
    var v = root.getBoundingClientRect(), cx = v.left + v.width / 2, cy = v.top + v.height / 2, kept = [];
    var els = Array.prototype.slice.call(root.querySelectorAll('.vt-hs'));
    els.forEach(function (h) { h.classList.remove('hs-mute'); });
    els.map(function (h) { var r = h.getBoundingClientRect(); return { h: h, d: Math.hypot(r.left - cx, r.top - cy), r: r }; })
      .filter(function (o) { return o.r.width && o.r.right > v.left && o.r.left < v.right && o.r.bottom > v.top && o.r.top < v.bottom; })
      .sort(function (a, b) { return a.d - b.d; })
      .forEach(function (o) {
        var l = o.h.querySelector('.vt-hs-l').getBoundingClientRect(), pad = 6;
        var box = { l: Math.min(l.left, o.r.left) - pad, r: Math.max(l.right, o.r.right) + pad, t: o.r.top - pad, b: l.bottom + pad };
        var hit = box.l < v.left || box.r > v.right || kept.some(function (k) { return box.l < k.r && box.r > k.l && box.t < k.b && box.b > k.t; });
        if (hit) o.h.classList.add('hs-mute'); else kept.push(box);
      });
  }
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hintEl = stage.querySelector('.vt-hint'), hintT = 0;
  function hint(on) {
    if (!hintEl) return;
    clearTimeout(hintT); stage.classList.toggle('show-hint', on);
    if (on) hintT = setTimeout(function () { hint(false); }, 5000);
  }
  function start(k) {
    if (viewer) { if (k !== viewer.getScene()) viewer.loadScene(k); mark(k); return; }
    var scenes = {};
    keys.forEach(function (key) { scenes[key] = safe ? { type: 'cubemap', cubeMap: cube(key) } : { type: 'multires', multiRes: tiles(key) };
      scenes[key].hfov = 100; scenes[key].pitch = pitch[key]; scenes[key].yaw = yaw[key]; scenes[key].hotSpots = hotSpots(key);
      /* places only available as small originals: open wider and don't allow zooming into blur */
      if (lo[key]) { scenes[key].hfov = 112; scenes[key].minHfov = 92; scenes[key].maxHfov = 120; } });
    viewer = window.pannellum.viewer('vtPano', {
      default: { firstScene: k, autoLoad: true, showControls: false, mouseZoom: 'fullscreenonly', sceneFadeDuration: 800, minHfov: 40, maxHfov: 110, crossOrigin: 'anonymous',
        /* a slow cinematic drift until the visitor takes over (and again after a quiet spell) */
        autoRotate: calm ? 0 : -1.4, autoRotateInactivityDelay: 9000 },
      scenes: scenes
    });
    viewer.on('scenechange', mark);
    /* If the graphics context fails (GPU memory pressure, driver reset), rebuild the viewer with the lighter
       images instead of showing the viewer's raw "Unknown error" box; after repeated failures offer a retry. */
    viewer.on('error', function () {
      var at = cur;
      try { at = viewer.getScene() || cur; viewer.destroy(); } catch (e) {}
      viewer = null; safe = true; fails++;
      var pano = document.getElementById('vtPano'); pano.innerHTML = '';
      if (fails <= 2) { setTimeout(function () { start(at); }, 250); return; }
      var ar = document.documentElement.lang === 'ar';
      var b = document.createElement('button'); b.type = 'button'; b.className = 'vt-retry';
      b.textContent = ar ? 'تعذّر تحميل هذا المنظر. اضغط لإعادة المحاولة' : 'This view didn\u2019t load. Tap to try again';
      b.addEventListener('click', function () { fails = 0; pano.innerHTML = ''; start(at); });
      pano.appendChild(b);
    });
    var introT = 0;
    viewer.on('load', function () {
      fails = 0;
      warm(viewer.getScene());
      /* show where the arrows lead for a moment, then keep the view clean */
      clearTimeout(introT);
      introT = setTimeout(function () {   /* after the viewer has placed the arrows */
        unclash(); root.classList.add('hs-intro');
        introT = setTimeout(function () { root.classList.remove('hs-intro'); }, 2600);
      }, 150);
    });
    function quiet() { clearTimeout(introT); root.classList.remove('hs-intro'); }
    viewer.on('mousedown', quiet);
    viewer.on('touchstart', quiet);
    viewer.on('scenechange', quiet);
    root.classList.add('is-live');
    stage.classList.add('is-live');
    stage.dispatchEvent(new Event('vt-live'));
    hint(true);
    viewer.on('mousedown', function () { hint(false); });
    viewer.on('touchstart', function () { hint(false); });
    mark(k);
  }
  function step(d) {
    /* walk in list order; from an unlisted place, continue from where it sits in the tour */
    var all = keys.filter(function (x) { return loc[x] === loc[cur]; }), i = all.indexOf(cur);
    do { i = (i + d + all.length) % all.length; } while (!listed[all[i]]);
    start(all[i]);
  }
  locBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      var l = b.getAttribute('data-loc');
      if (l === loc[cur]) return;
      var k = locKeys(l)[0];
      if (viewer) start(k); else mark(k);
    });
  });

  /* the first place's light tiles are fetched while the page is idle, so pressing play shows it at once */
  function prime() { if (!viewer && !warmed[cur]) { warmed[cur] = true; tileUrls(cur, 1).forEach(fetchImg); } }
  if (document.readyState === 'complete') setTimeout(prime, 1200); else window.addEventListener('load', function () { setTimeout(prime, 1200); });
  root.addEventListener('pointerenter', prime);
  root.addEventListener('touchstart', prime, { passive: true });
  document.getElementById('vtStart').addEventListener('click', function () { start(cur); });
  root.addEventListener('click', function (e) { if (!viewer && e.target.closest('.vt-poster')) start(cur); });
  document.getElementById('vtPrev').addEventListener('click', function () { step(-1); });
  document.getElementById('vtNext').addEventListener('click', function () { step(1); });
  document.getElementById('vtIn').addEventListener('click', function () { if (viewer) viewer.setHfov(viewer.getHfov() - 15); });
  document.getElementById('vtOut').addEventListener('click', function () { if (viewer) viewer.setHfov(viewer.getHfov() + 15); });
  thumbs.forEach(function (t) {
    t.addEventListener('click', function () {
      start(t.getAttribute('data-scene'));
      var r = stage.getBoundingClientRect();
      if (r.top < 0 || r.bottom > window.innerHeight) glideTo(stage);
    });
  });

  root.addEventListener('wheel', function (e) {
    if (!viewer || !stage.classList.contains('is-full')) return;
    e.preventDefault();
    viewer.setHfov(viewer.getHfov() + (e.deltaY > 0 ? 6 : -6), false);
  }, { passive: false });

  /* Gyroscope: phones and tablets only */
  if ('DeviceOrientationEvent' in window && window.matchMedia('(hover: none)').matches) {
    gyroBtn.hidden = false;
    gyroBtn.addEventListener('click', function () {
      function on() {
        if (!viewer) start(cur);
        var go = function () { viewer.startOrientation(); gyroBtn.setAttribute('aria-pressed', 'true'); };
        viewer.isLoaded() ? go() : viewer.on('load', function once() { viewer.off('load', once); go(); });
      }
      if (viewer && viewer.isOrientationActive()) { viewer.stopOrientation(); gyroBtn.setAttribute('aria-pressed', 'false'); return; }
      var DOE = window.DeviceOrientationEvent;
      if (typeof DOE.requestPermission === 'function') {
        DOE.requestPermission().then(function (s) { if (s === 'granted') on(); }).catch(function () {});
      } else on();
    });
  }

  /* VR. Headsets (WebXR: Meta Quest, Pico, Apple Vision Pro) get immersive VR; phones get a
     split-screen view for a Cardboard-style viewer. The VR module (three.js) is only fetched when used
     (headsets fetch it ahead, as soon as VR support is confirmed). */
  var vrBtn = document.getElementById('vtVR'), vrMod = null, vrOn = false, vrMode = null;
  function canCardboard() {
    return window.matchMedia('(hover: none) and (pointer: coarse)').matches && 'DeviceOrientationEvent' in window && !!window.WebGLRenderingContext;
  }
  if (vrBtn) {
    var xrCheck = navigator.xr && navigator.xr.isSessionSupported
      ? navigator.xr.isSessionSupported('immersive-vr').catch(function () { return false; }) : Promise.resolve(false);
    xrCheck.then(function (ok) {
      if (ok) {
        vrMode = 'xr'; vrBtn.hidden = false;
        vrMod = import('./tour-vr.js' + VER);
        vrMod.catch(function () { vrBtn.hidden = true; });
      } else if (canCardboard()) {
        vrMode = 'cb'; vrBtn.hidden = false;
        var early = function () { if (!vrMod) { vrMod = import('./tour-vr.js' + VER); vrMod.catch(function () { vrMod = null; }); } };
        vrBtn.addEventListener('pointerdown', early);
        var v2 = document.getElementById('vtVR2'); if (v2) v2.addEventListener('pointerdown', early);
        stage.addEventListener('vt-live', function () { setTimeout(early, 5000); }, { once: true });
      }
    });
    /* on the opening screen, VR is offered next to "Begin the tour" */
    var vr2 = document.getElementById('vtVR2');
    if (vr2) {
      new MutationObserver(function () { vr2.hidden = vrBtn.hidden; }).observe(vrBtn, { attributes: true, attributeFilter: ['hidden'] });
      vr2.addEventListener('click', function () { vrBtn.click(); });
    }
    vrBtn.addEventListener('click', function () {
      if (!vrMode || vrOn) return;
      var waits = [];
      if (vrMode === 'cb') {
        /* both need the tap itself: full screen (Android) and motion-sensor permission (iPhone) */
        var de = document.documentElement;
        if (de.requestFullscreen && !document.fullscreenElement) waits.push(de.requestFullscreen({ navigationUI: 'hide' }).catch(function () {}));
        var DOE = window.DeviceOrientationEvent;
        if (DOE && typeof DOE.requestPermission === 'function') waits.push(DOE.requestPermission().catch(function () { return 'denied'; }));
        if (!vrMod) vrMod = import('./tour-vr.js' + VER);
      }
      var groups = groupEls.map(function (g) {
        return {
          label: g.querySelector('.vt-gh').textContent, loc: g.getAttribute('data-loc') || '',
          keys: Array.prototype.map.call(g.querySelectorAll('.vt-th'), function (t) { return t.getAttribute('data-scene'); })
        };
      });
      vrOn = true;
      vrBtn.setAttribute('aria-pressed', 'true');
      /* a phone can't comfortably hold two 3D views: the flat tour steps aside while VR runs and comes back after */
      var wasLive = !!viewer;
      if (vrMode === 'cb' && viewer) { try { viewer.destroy(); } catch (e) {} viewer = null; document.getElementById('vtPano').innerHTML = ''; }
      var d = vrBtn.dataset;
      Promise.all([vrMod].concat(waits)).then(function (r) {
        var opts = {
          keys: keys, names: names, hi: hi, tiles: true, ver: Object.keys(ver).reduce(function (m, x) { if (ver[x]) m[x] = ver[x]; return m; }, {}), groups: groups, start: cur, base: 'images/360/',
          loc: loc, yaw: yaw, links: links, locs: locBtns.map(function (b) { var l = b.getAttribute('data-loc'); return { id: l, label: locNames[l] || l }; }),
          lang: (document.documentElement.lang || 'en').slice(0, 2),
          labels: { all: d.all, exit: d.exit, close: d.close, loading: d.loading, rotate: d.rotate, put: d.put },
          onScene: function (k) { mark(k); },
          onEnd: function (k) {
            vrOn = false; vrBtn.setAttribute('aria-pressed', 'false');
            if (viewer || wasLive) start(k); else mark(k);
          }
        };
        return vrMode === 'xr' ? r[0].enterVR(opts) : r[0].enterCardboard(opts);
      }).catch(function (err) {
        vrOn = false; vrBtn.setAttribute('aria-pressed', 'false');
        if (wasLive && !viewer) start(cur);
        if (window.console) console.warn('VR could not start', err);
      });
    });
  }

  /* Full screen: native where supported, CSS fallback (iPhone Safari) */
  function setFull(onoff) {
    stage.classList.toggle('is-full', onoff);
    document.documentElement.classList.toggle('vt-lock', onoff);
    fullBtn.setAttribute('aria-pressed', onoff ? 'true' : 'false');
    if (viewer) setTimeout(function () { viewer.resize(); }, 50);
  }
  fullBtn.addEventListener('click', function () {
    if (!viewer) start(cur);
    var isOn = stage.classList.contains('is-full');
    if (stage.requestFullscreen) {
      if (document.fullscreenElement) document.exitFullscreen(); else stage.requestFullscreen().catch(function () { setFull(!isOn); });
    } else setFull(!isOn);
  });
  document.addEventListener('fullscreenchange', function () { setFull(document.fullscreenElement === stage); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && stage.classList.contains('is-full') && !document.fullscreenElement) setFull(false);
  });
})();
