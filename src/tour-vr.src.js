/* Milife 360° tour: VR modes.
   - enterVR():        immersive WebXR for headsets (Meta Quest, Pico, Apple Vision Pro)
   - enterCardboard(): split-screen stereo for phones in a Cardboard-style viewer (iPhone, Android)
   Source file: bundled with esbuild into /tour-vr.js (see build_vr.sh). Loaded on demand by tour.js. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, PlaneGeometry, SphereGeometry, RingGeometry,
  MeshBasicMaterial, TextureLoader, CanvasTexture, SRGBColorSpace, BackSide, Raycaster, Matrix4,
  Vector3, Quaternion, Euler, BufferGeometry, Float32BufferAttribute, Line, LineBasicMaterial
} from 'three';

const R = 40;                         // radius of the photo cube (metres)
const GOLD = '#E3CE9F', GOLD2 = '#B89758', INK = '#F4EFE6';
const BG = 'rgba(5,38,39,.9)', HOVER = 'rgba(184,151,88,.26)', LINE = 'rgba(244,239,230,.16)';
const DWELL = 1.6;                    // seconds of gaze to select (when nothing can point)

/* ---------- canvas panels (text drawn with the site's own fonts) ---------- */
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }

function makePanel(cw, ch, mw, draw) {
  const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch;
  const tex = new CanvasTexture(cv); tex.colorSpace = SRGBColorSpace; tex.anisotropy = 8;
  const mesh = new Mesh(new PlaneGeometry(mw, mw * ch / cw),
    new MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
  mesh.renderOrder = 3;
  const p = { mesh, cv, ctx: cv.getContext('2d'), tex, regions: [], hover: null };
  p.redraw = () => { p.regions = []; p.ctx.clearRect(0, 0, cw, ch); draw(p); tex.needsUpdate = true; };
  p.at = (uv) => {
    const x = uv.x * cw, y = (1 - uv.y) * ch;
    return p.regions.find(r => x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h) || null;
  };
  return p;
}

function button(p, id, x, y, w, h, label, o = {}) {
  const c = p.ctx, on = p.hover === id;
  rr(c, x, y, w, h, o.radius ?? h / 2);
  c.fillStyle = o.active ? 'rgba(184,151,88,.38)' : on ? HOVER : 'rgba(244,239,230,.07)'; c.fill();
  c.lineWidth = 3; c.strokeStyle = on || o.active ? GOLD : LINE; c.stroke();
  c.fillStyle = o.active || on ? GOLD : INK;
  c.font = o.font; c.textBaseline = 'middle';
  if (o.fit) { /* shrink long labels to fit instead of squeezing them */
    let px = parseInt(o.font.match(/(\d+)px/)[1], 10);
    while (px > 28 && c.measureText(label).width > w - 60) { px -= 2; c.font = o.font.replace(/\d+px/, px + 'px'); }
  }
  c.textAlign = o.align === 'start' ? (o.rtl ? 'right' : 'left') : 'center';
  const tx = o.align === 'start' ? (o.rtl ? x + w - 34 : x + 34) : x + w / 2;
  c.fillText(label, tx, y + h / 2 + 2, w - 60);
  p.regions.push({ id, x, y, w, h });
}

async function loadFonts(rtl) {
  const fam = rtl ? 'Cairo' : 'Outfit', serif = rtl ? 'Cairo' : '"Cormorant Garamond"';
  try { await Promise.all([`600 40px ${fam}`, `400 40px ${fam}`, `600 60px ${serif}`].map(f => document.fonts.load(f))); } catch (e) {}
  return { fam, serif };
}

/* ---------- the shared VR world: photo cube, panels, place loading, gaze ----------
   head(): Object3D whose world transform is the viewer's head. exit(): leave VR. */
function createWorld(o, renderer, head, exit, fonts, cfg) {
  const rtl = o.lang === 'ar', L = o.labels, { fam, serif } = fonts;
  const scene = new Scene();
  const maxAniso = renderer.capabilities.getMaxAnisotropy();

  /* photo cube: Pannellum face order f r b l u d, yaw 0 = front (-Z) */
  const pano = new Group(); scene.add(pano);
  const FACE = {
    f: [[0, 0, -R], [0, 0, 0]], r: [[R, 0, 0], [0, -Math.PI / 2, 0]], b: [[0, 0, R], [0, Math.PI, 0]],
    l: [[-R, 0, 0], [0, Math.PI / 2, 0]], u: [[0, R, 0], [Math.PI / 2, 0, 0]], d: [[0, -R, 0], [-Math.PI / 2, 0, 0]]
  };
  const faces = {};
  const geo = new PlaneGeometry(2 * R + 0.02, 2 * R + 0.02);
  for (const f in FACE) {
    const m = new Mesh(geo, new MeshBasicMaterial({ color: 0x000000, depthWrite: false }));
    m.position.set(...FACE[f][0]); m.rotation.set(...FACE[f][1]); m.renderOrder = 0;
    pano.add(m); faces[f] = m;
  }

  /* fade veil around the head while a new place loads */
  const veil = new Mesh(new SphereGeometry(1, 24, 16),
    new MeshBasicMaterial({ color: 0x041c1d, side: BackSide, transparent: true, opacity: 1, depthTest: false, depthWrite: false }));
  veil.renderOrder = 1; scene.add(veil);
  let veilTarget = 1;

  /* walk-through arrows: one small panel per neighbouring place, fixed in the photo (child of the cube) */
  const HS_D = 6, HS_W = 1.1;
  let hs = [];
  function arrowPanel(to) {
    const id = 'go:' + to;
    return makePanel(560, 330, HS_W, (q) => {
      const c = q.ctx, on = q.hover === id;
      c.beginPath(); c.arc(280, 92, on ? 66 : 56, 0, Math.PI * 2);
      c.fillStyle = on ? GOLD2 : 'rgba(5,38,39,.5)'; c.fill(); c.lineWidth = 5; c.strokeStyle = GOLD; c.stroke();
      c.beginPath(); c.moveTo(250, 106); c.lineTo(280, 76); c.lineTo(310, 106);
      c.lineWidth = 10; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = on ? '#052627' : INK; c.stroke();
      q.regions.push({ id, x: 190, y: 0, w: 180, h: 190 });
      if (!on) return;   // the name only while it is pointed or looked at
      c.font = `600 40px ${fam}`; c.textBaseline = 'middle'; c.textAlign = 'center';
      const label = names[to], tw = Math.min(540, c.measureText(label).width + 60);
      rr(c, 280 - tw / 2, 200, tw, 84, 42); c.fillStyle = 'rgba(5,38,39,.85)'; c.fill();
      c.lineWidth = 3; c.strokeStyle = GOLD; c.stroke();
      c.fillStyle = GOLD; c.fillText(label, 280, 244, tw - 40);
    });
  }
  function setArrows(k) {
    hs.forEach(p => { pano.remove(p.mesh); p.mesh.geometry.dispose(); p.tex.dispose(); p.mesh.material.dispose(); });
    hs = ((o.links && o.links[k]) || []).filter(l => keys.includes(l[0])).map(([to, y, pt]) => {
      const p = arrowPanel(to), Y = y * Math.PI / 180, P = Math.max(-70, Math.min(70, pt)) * Math.PI / 180;
      p.mesh.position.set(Math.sin(Y) * Math.cos(P) * HS_D, Math.sin(P) * HS_D, -Math.cos(Y) * Math.cos(P) * HS_D);
      p.mesh.renderOrder = 2; p.hs = true; p.redraw(); pano.add(p.mesh);
      return p;
    });
  }

  const keys = o.keys, names = o.names;
  /* campuses: steps and the places list stay within the campus you are in */
  const locOf = (k) => (o.loc && o.loc[k]) || '';
  const locs = o.locs && o.locs.length > 1 ? o.locs : null;
  const locKeys = (k) => keys.filter(x => locOf(x) === locOf(k));
  const locLabel = (l) => (locs && (locs.find(x => x.id === l) || {}).label) || '';
  const w = { cur: o.start, closed: false, scene, pl: locOf(o.start) };
  let loading = 0;

  /* dock: below the eye line, follows when you look down */
  const dock = makePanel(1400, 420, 1.0, (p) => {
    const c = p.ctx, W = 1400;
    rr(c, 4, 4, W - 8, 412, 44); c.fillStyle = BG; c.fill(); c.lineWidth = 3; c.strokeStyle = 'rgba(227,206,159,.35)'; c.stroke();
    const lk = locKeys(w.cur), i = lk.indexOf(w.cur);
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillStyle = GOLD2; c.font = `600 30px ${fam}`;
    c.fillText(loading && !w.revealed ? L.loading : `${locs ? locLabel(locOf(w.cur)) + '  ·  ' : ''}${i + 1} / ${lk.length}`, W / 2, 70);
    c.fillStyle = INK; c.font = `600 60px ${serif}`;
    c.fillText(names[w.cur], W / 2, 142, 900);
    button(p, rtl ? 'next' : 'prev', 40, 60, 150, 150, rtl ? '›' : '‹', { font: `400 86px ${fam}` });
    button(p, rtl ? 'prev' : 'next', W - 190, 60, 150, 150, rtl ? '‹' : '›', { font: `400 86px ${fam}` });
    const row = rtl ? [['exit', 260, 320], ['all', 620, 520]] : [['all', 260, 520], ['exit', 820, 320]];
    row.forEach(([id, x, bw]) => button(p, id, x, 250, bw, 120, L[id], { font: `600 40px ${fam}` }));
  });
  scene.add(dock.mesh);

  /* places panel: every scene, grouped */
  const PW = 2400, ROW = 84, TOP = locs ? 360 : 250;
  /* long groups wrap into extra columns so the panel stays short enough to take in at a glance */
  const CAP = 12;
  const split = g => { const n = Math.ceil(g.keys.length / CAP), per = Math.ceil(g.keys.length / n);
    return Array.from({ length: n }, (_, i) => g.keys.slice(i * per, (i + 1) * per)); };
  const maxRows = Math.max(...o.groups.map(g => split(g)[0].length));
  const PH = TOP + maxRows * (ROW + 14) + 60;
  const places = makePanel(PW, PH, 2.3, (p) => {
    const c = p.ctx;
    rr(c, 4, 4, PW - 8, PH - 8, 56); c.fillStyle = 'rgba(5,38,39,.94)'; c.fill(); c.lineWidth = 3; c.strokeStyle = 'rgba(227,206,159,.35)'; c.stroke();
    c.textBaseline = 'middle'; c.textAlign = 'center';
    c.fillStyle = INK; c.font = `600 70px ${serif}`; c.fillText(L.all, PW / 2, 100);
    button(p, 'close', rtl ? 60 : PW - 260, 54, 200, 96, L.close, { font: `600 36px ${fam}` });
    if (locs) {
      const TW = 380, gap = 30, tw = locs.length * TW + (locs.length - 1) * gap;
      locs.forEach((l, li) => {
        const pos = rtl ? locs.length - 1 - li : li;
        button(p, 'loc:' + l.id, (PW - tw) / 2 + pos * (TW + gap), 160, TW, 96, l.label, { font: `600 40px ${fam}`, active: l.id === w.pl });
      });
    }
    const cols = [];
    o.groups.filter(g => !locs || g.loc === w.pl).forEach(g => split(g).forEach((keys, si) => cols.push({ keys, label: si ? '' : g.label })));
    const n = Math.max(3, cols.length), colW = (PW - 160) / n;
    cols.forEach((cl, gi) => {
      const col = rtl ? n - 1 - gi : gi, x = 80 + col * colW;
      if (cl.label) {
        c.textAlign = rtl ? 'right' : 'left'; c.fillStyle = GOLD2; c.font = `600 38px ${fam}`;
        c.fillText(cl.label.toUpperCase(), rtl ? x + colW - 40 : x + 10, TOP - 50);
      }
      cl.keys.forEach((k, ri) => {
        button(p, 'go:' + k, x, TOP + ri * (ROW + 14), colW - 30, ROW, names[k],
          { font: `${k === w.cur ? 600 : 400} 41px ${fam}`, align: 'start', rtl, radius: 18, active: k === w.cur, fit: true });
      });
    });
  });
  places.mesh.visible = false; scene.add(places.mesh);
  const panels = [dock, places];

  /* head pose helpers */
  const hp = new Vector3(), dir = new Vector3();
  function yawNow() { head().getWorldDirection(dir); return Math.atan2(-dir.x, -dir.z); }
  function pitchNow() { head().getWorldDirection(dir); return Math.asin(Math.max(-1, Math.min(1, dir.y))); }
  function place(mesh, yaw, pitch, dist) {
    head().getWorldPosition(hp);
    mesh.position.set(hp.x - Math.sin(yaw) * Math.cos(pitch) * dist, hp.y + Math.sin(pitch) * dist, hp.z - Math.cos(yaw) * Math.cos(pitch) * dist);
    mesh.lookAt(hp);
  }
  const DOCK_PITCH = -0.62, DOCK_DIST = 1.25;
  let dockYaw = 0, wasUp = true, needPlace = true;

  /* loading a place */
  const loader = new TextureLoader();
  function loadTex(url) {
    return new Promise((res, rej) => loader.load(url, t => { t.colorSpace = SRGBColorSpace; t.anisotropy = maxAniso; res(t); }, undefined, rej));
  }
  /* one face from its four 512 px tiles (tour tile level 2), drawn into a 1024 px texture */
  function loadTiled(dir, f, v) {
    const urls = [0, 1].flatMap(y => [0, 1].map(x => `${dir}mr/2/${f}${y}_${x}.webp${v}`));
    return Promise.all(urls.map(u => new Promise((res, rej) => { const im = new Image(); im.crossOrigin = 'anonymous'; im.onload = () => res(im); im.onerror = rej; im.src = u; })))
      .then(ims => {
        const cv = document.createElement('canvas'); cv.width = cv.height = 1024; const c = cv.getContext('2d');
        ims.forEach((im, i) => c.drawImage(im, (i % 2) * 512, (i >> 1) * 512));
        const t = new CanvasTexture(cv); t.colorSpace = SRGBColorSpace; t.anisotropy = maxAniso; return t;
      });
  }
  function apply(tex) {
    'frbldu'.split('').forEach((f, i) => {
      const m = faces[f].material; if (m.map) m.map.dispose();
      m.map = tex[i]; m.color.set(0xffffff); m.needsUpdate = true;
    });
  }
  async function show(k) {
    const ticket = ++loading; w.cur = k; veilTarget = 1; dock.redraw(); if (places.mesh.visible) places.redraw();
    hs.forEach(p => { p.mesh.visible = false; });
    o.onScene && o.onScene(k);
    const base = `${o.base}${k}/`, v = o.ver && o.ver[k] ? `?v=${o.ver[k]}` : '';
    const stale = () => w.closed || ticket !== loading;
    let shown = false; w.revealed = false;
    const reveal = () => {   // first picture of this place is up: face it the right way, show arrows, lift the veil
      if (o.yaw) pano.rotation.y = yawNow() + (o.yaw[k] || 0) * Math.PI / 180;   // open facing the place's start view
      setArrows(k); veilTarget = 0; shown = true; w.revealed = true; dock.redraw();
    };
    /* 1. the light 512 px tiles (usually already fetched by the flat tour) so the place appears at once */
    if (o.tiles) {
      try {
        const quick = await Promise.all('frbldu'.split('').map(f => loadTex(`${base}mr/1/${f}0_0.webp${v}`)));
        if (stale()) { quick.forEach(t => t.dispose()); return; }
        apply(quick); reveal();
      } catch (e) {}
    }
    /* 2. the sharp set: phones 1024 px per face (finer than half a phone screen can show), headsets the full photos */
    let tex = null;
    if (o.tiles && cfg.faceRes === 1024) {
      try { tex = await Promise.all('frbldu'.split('').map(f => loadTiled(base, f, v))); } catch (e) {}
    }
    if (!tex) {
      const sets = cfg.hires && o.hi && o.hi[k] ? [`${base}vr/`, base] : [base];
      for (const d of sets) {
        try { tex = await Promise.all('frbldu'.split('').map(f => loadTex(`${d}${f}.jpg${v}`))); break; } catch (e) {}
      }
    }
    if (!tex) { if (ticket === loading) { loading = 0; if (!shown) veilTarget = 0; dock.redraw(); } return; }
    if (stale()) { tex.forEach(t => t.dispose()); return; }
    apply(tex);
    if (!shown) reveal();
    loading = 0; dock.redraw();
  }
  function step(d) { const lk = locKeys(w.cur); show(lk[(lk.indexOf(w.cur) + d + lk.length) % lk.length]); }
  w.step = (d) => step(rtl ? -d : d);   // thumbstick: right = the arrow on the right

  function act(id) {
    if (!id) return;
    if (id === 'prev') step(-1);
    else if (id === 'next') step(1);
    else if (id === 'all') { w.pl = locOf(w.cur); places.mesh.visible = true; places.redraw(); place(places.mesh, yawNow(), 0.02, cfg.placesDist); }
    else if (id === 'close') places.mesh.visible = false;
    else if (id === 'exit') exit();
    else if (id.startsWith('loc:')) { w.pl = id.slice(4); places.redraw(); }
    else if (id.startsWith('go:')) { places.mesh.visible = false; show(id.slice(3)); }
  }
  w.act = act;

  const ray = new Raycaster(), m4 = new Matrix4();
  function cast(matrixWorld) {
    m4.identity().extractRotation(matrixWorld);
    ray.ray.origin.setFromMatrixPosition(matrixWorld);
    ray.ray.direction.set(0, 0, -1).applyMatrix4(m4);
    const all = panels.concat(places.mesh.visible ? [] : hs);   // arrows are inactive while the places list is open
    const hits = ray.intersectObjects(all.filter(p => p.mesh.visible).map(p => p.mesh), false);
    for (const h of hits) {
      const p = all.find(q => q.mesh === h.object);
      return { panel: p, region: p.at(h.uv), distance: h.distance };   // nearest panel blocks what is behind it
    }
    return null;
  }
  w.cast = cast;

  /* gaze reticle with dwell ring */
  const reticle = new Group();
  const dot = new Mesh(new RingGeometry(0.006, 0.011, 24), new MeshBasicMaterial({ color: 0xF4EFE6, depthTest: false, transparent: true }));
  const prog = new Mesh(new RingGeometry(0.014, 0.019, 32, 1, 0, 0.001), new MeshBasicMaterial({ color: 0xE3CE9F, depthTest: false, transparent: true }));
  dot.renderOrder = prog.renderOrder = 5; reticle.add(dot, prog); reticle.visible = false; scene.add(reticle);
  let dwellId = null, dwellT = 0, gazeId = null;
  w.tapGaze = () => { if (gazeId) { act(gazeId); dwellT = -0.8; return true; } return false; };

  /* per frame. hovers: ids under pointing controllers, by panel; useGaze: show reticle + dwell */
  w.update = (dt, hovers, useGaze) => {
    const hd = head(); hd.getWorldPosition(hp);
    pano.position.copy(hp); veil.position.copy(hp);
    hs.forEach(p => p.mesh.lookAt(hp));
    const vm = veil.material; vm.opacity += (veilTarget - vm.opacity) * Math.min(1, dt * 6);
    veil.visible = vm.opacity > 0.01;

    const pitch = pitchNow();
    if (needPlace) { dockYaw = yawNow(); needPlace = false; }
    if (pitch < -0.35 && wasUp) dockYaw = yawNow();
    wasUp = pitch > -0.3;
    place(dock.mesh, dockYaw, DOCK_PITCH, DOCK_DIST);

    let hoverDock = hovers.dock || null, hoverPlaces = hovers.places || null, hoverHs = hovers.hs || null;
    reticle.visible = useGaze; gazeId = null;
    if (useGaze) {
      const h = cast(hd.matrixWorld);
      hd.getWorldDirection(dir);
      const s = h ? Math.max(0.3, h.distance - 0.02) : 1.2;
      reticle.position.copy(hp).addScaledVector(dir, s); reticle.lookAt(hp); reticle.scale.setScalar(s);
      const id = h && h.region ? h.region.id : null; gazeId = id;
      if (id) { if (h.panel === dock) hoverDock = id; else if (h.panel.hs) hoverHs = id; else hoverPlaces = id; }
      if (id && id === dwellId) { dwellT += dt; if (dwellT >= DWELL) { act(id); dwellT = -0.8; } }
      else { dwellId = id; dwellT = 0; }
      const f = Math.max(0, dwellT) / DWELL;
      prog.geometry.dispose(); prog.geometry = new RingGeometry(0.014, 0.019, 32, 1, Math.PI / 2, Math.max(0.001, f * Math.PI * 2));
    }
    if (hoverDock !== dock.hover) { dock.hover = hoverDock; dock.redraw(); }
    if (places.mesh.visible && hoverPlaces !== places.hover) { places.hover = hoverPlaces; places.redraw(); }
    hs.forEach(p => { const v = hoverHs && hoverHs === 'go:' + p.regions[0].id.slice(3) ? hoverHs : null; if (v !== p.hover) { p.hover = v; p.redraw(); } });
  };
  w.isDock = (p) => p === dock;
  w.kind = (p) => p === dock ? 'dock' : p.hs ? 'hs' : 'places';

  w.dispose = () => {
    w.closed = true;
    scene.traverse(ob => {
      if (ob.geometry) ob.geometry.dispose();
      if (ob.material) { if (ob.material.map) ob.material.map.dispose(); ob.material.dispose(); }
    });
  };
  w.start = () => { dock.redraw(); show(w.cur); };
  return w;
}

/* =================== 1. Headsets: immersive WebXR =================== */
export async function enterVR(o) {
  const fonts = await loadFonts(o.lang === 'ar');
  const session = await navigator.xr.requestSession('immersive-vr', { optionalFeatures: ['local-floor', 'hand-tracking'] });

  const renderer = new WebGLRenderer({ antialias: true, alpha: false });
  renderer.setPixelRatio(1);
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.xr.enabled = true;
  renderer.xr.setReferenceSpaceType('local');
  renderer.xr.setFoveation(0.5);
  renderer.domElement.style.display = 'none';
  document.body.appendChild(renderer.domElement);
  await renderer.xr.setSession(session);

  const camera = new PerspectiveCamera(80, 1, 0.05, 200);
  const head = () => renderer.xr.getCamera();
  const w = createWorld(o, renderer, head, () => session.end(), fonts, { hires: true, placesDist: 2.2 });
  w.scene.add(camera);

  /* pointers: controllers, hands, Vision Pro pinch */
  const pointers = [];
  for (let i = 0; i < 2; i++) {
    const ctl = renderer.xr.getController(i);
    const lg = new BufferGeometry(); lg.setAttribute('position', new Float32BufferAttribute([0, 0, 0, 0, 0, -1], 3));
    const line = new Line(lg, new LineBasicMaterial({ color: 0xE3CE9F, transparent: true, opacity: 0.8, depthTest: false }));
    line.renderOrder = 4; line.scale.z = 3; line.visible = false; ctl.add(line);
    const ptr = { ctl, line, src: null, axisLatch: false };
    ctl.addEventListener('connected', e => { ptr.src = e.data; line.visible = e.data.targetRayMode === 'tracked-pointer'; });
    ctl.addEventListener('disconnected', () => { ptr.src = null; line.visible = false; });
    ctl.addEventListener('select', () => {
      const h = w.cast(ptr.ctl.matrixWorld);
      if (h && h.region) { w.act(h.region.id); buzz(ptr); }
    });
    w.scene.add(ctl); pointers.push(ptr);
  }
  function buzz(ptr) {
    try { const a = ptr.src && ptr.src.gamepad && ptr.src.gamepad.hapticActuators; if (a && a[0]) a[0].pulse(0.35, 25); } catch (e) {}
  }

  let last = performance.now();
  renderer.setAnimationLoop(() => {
    const now = performance.now(), dt = Math.min(0.1, (now - last) / 1000); last = now;
    const hovers = {}; let anyPointer = false;
    for (const p of pointers) {
      if (!p.src || p.src.targetRayMode !== 'tracked-pointer') continue;
      anyPointer = true;
      const h = w.cast(p.ctl.matrixWorld);
      p.line.scale.z = h ? h.distance : 3;
      if (h && h.region) hovers[w.kind(h.panel)] = h.region.id;
      const gp = p.src.gamepad;   // thumbstick left / right = previous / next place
      if (gp && gp.axes && gp.axes.length >= 4) {
        const ax = gp.axes[2];
        if (Math.abs(ax) > 0.75 && !p.axisLatch) { p.axisLatch = true; w.step(ax > 0 ? 1 : -1); buzz(p); }
        if (Math.abs(ax) < 0.3) p.axisLatch = false;
      }
    }
    w.update(dt, hovers, !anyPointer);
    renderer.render(w.scene, camera);
  });

  session.addEventListener('end', () => {
    renderer.setAnimationLoop(null);
    w.dispose(); renderer.dispose(); renderer.domElement.remove();
    o.onEnd && o.onEnd(w.cur);
  });
  w.start();
  return session;
}

/* =================== 2. Phones: Cardboard-style split screen =================== */
export async function enterCardboard(o) {
  const rtl = o.lang === 'ar', L = o.labels;
  const fonts = await loadFonts(rtl);

  /* full-viewport layer above the page */
  const box = document.createElement('div');
  box.className = 'vt-cb'; box.setAttribute('dir', rtl ? 'rtl' : 'ltr');
  box.innerHTML = `<div class="vt-cb-mid" aria-hidden="true"></div>
    <button type="button" class="vt-cb-x" aria-label="${L.exit}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <p class="vt-cb-tip" role="status"><span class="vt-cb-rot">${L.rotate}</span><span class="vt-cb-put">${L.put}</span></p>`;
  document.body.appendChild(box);
  document.documentElement.classList.add('vt-lock');

  const renderer = new WebGLRenderer({ antialias: true, alpha: false });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = SRGBColorSpace;
  box.prepend(renderer.domElement);

  const head = new PerspectiveCamera(75, 1, 0.05, 200);
  const eyeL = new PerspectiveCamera(90, 1, 0.05, 200), eyeR = eyeL.clone();
  eyeL.position.x = -0.032; eyeR.position.x = 0.032; head.add(eyeL, eyeR);

  let done = false;
  const w = createWorld(o, renderer, () => head, () => leave(), fonts, { hires: false, faceRes: 1024, placesDist: 1.7 });
  w.scene.add(head);

  /* head orientation from the phone's motion sensors (or drag where there are none) */
  const zee = new Vector3(0, 0, 1), eu = new Euler(), q0 = new Quaternion(), q1 = new Quaternion(-Math.SQRT1_2, 0, 0, Math.SQRT1_2);
  const qDev = new Quaternion(), qYaw = new Quaternion();
  let sensor = null, yaw0 = null, dragYaw = 0, dragPitch = 0;
  const screenAngle = () => (screen.orientation && typeof screen.orientation.angle === 'number' ? screen.orientation.angle : (window.orientation || 0)) * Math.PI / 180;
  function onOrient(e) {
    if (e.alpha == null && e.beta == null) return;
    sensor = e;
  }
  window.addEventListener('deviceorientation', onOrient);
  function poseFromSensor() {
    const d = Math.PI / 180;
    eu.set((sensor.beta || 0) * d, (sensor.alpha || 0) * d, -(sensor.gamma || 0) * d, 'YXZ');
    qDev.setFromEuler(eu).multiply(q1).multiply(q0.setFromAxisAngle(zee, -screenAngle()));
    if (yaw0 === null) {   // start facing the same way as the flat tour's opening view
      const f = new Vector3(0, 0, -1).applyQuaternion(qDev); yaw0 = Math.atan2(-f.x, -f.z);
    }
    qYaw.setFromAxisAngle(new Vector3(0, 1, 0), -yaw0);
    head.quaternion.copy(qYaw).multiply(qDev);
  }

  /* touch: a tap (or the viewer's button) selects what the reticle is on; a drag looks around without sensors */
  let tStart = null;
  const cv = renderer.domElement;
  cv.addEventListener('pointerdown', e => { tStart = { x: e.clientX, y: e.clientY, yaw: dragYaw, pitch: dragPitch, moved: false }; });
  cv.addEventListener('pointermove', e => {
    if (!tStart) return;
    const dx = e.clientX - tStart.x, dy = e.clientY - tStart.y;
    if (Math.hypot(dx, dy) > 10) tStart.moved = true;
    if (!sensor && tStart.moved) {
      dragYaw = tStart.yaw + dx * 0.005; dragPitch = Math.max(-1.45, Math.min(1.45, tStart.pitch + dy * 0.005));
    }
  });
  cv.addEventListener('pointerup', () => { if (tStart && !tStart.moved) w.tapGaze(); tStart = null; });
  box.querySelector('.vt-cb-x').addEventListener('click', () => leave());

  /* keep the screen awake, try landscape lock (Android, in full screen) */
  let wake = null;
  try { if (navigator.wakeLock) wake = await navigator.wakeLock.request('screen'); } catch (e) {}
  try { if (document.fullscreenElement && screen.orientation && screen.orientation.lock) await screen.orientation.lock('landscape'); } catch (e) {}

  /* phone back button leaves VR */
  history.pushState({ vtcb: 1 }, '');
  const onPop = () => leave(true);
  window.addEventListener('popstate', onPop);

  function size() {
    const W = window.innerWidth, H = window.innerHeight;
    renderer.setSize(W, H, false);
    box.classList.toggle('is-portrait', H > W);
  }
  size();
  window.addEventListener('resize', size);
  setTimeout(() => box.classList.add('tip-done'), 5000);

  let last = performance.now();
  renderer.setAnimationLoop(() => {
    const now = performance.now(), dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (sensor) poseFromSensor();
    else head.quaternion.setFromEuler(eu.set(dragPitch, dragYaw, 0, 'YXZ'));
    head.updateMatrixWorld(true);
    w.update(dt, {}, true);
    const W = cv.width, H = cv.height, stereo = W > H;
    if (stereo) {
      renderer.setScissorTest(true);
      [[eyeL, 0], [eyeR, W / 2]].forEach(([eye, x]) => {
        eye.aspect = (W / 2) / H; eye.updateProjectionMatrix();
        const pr = renderer.getPixelRatio();
        renderer.setViewport(x / pr, 0, W / 2 / pr, H / pr); renderer.setScissor(x / pr, 0, W / 2 / pr, H / pr);
        renderer.render(w.scene, eye);
      });
      renderer.setScissorTest(false);
    } else {   // portrait: one view, with a hint to turn the phone
      const pr = renderer.getPixelRatio();
      renderer.setViewport(0, 0, W / pr, H / pr);
      head.aspect = W / H; head.updateProjectionMatrix();
      renderer.render(w.scene, head);
    }
  });

  function leave(fromPop) {
    if (done) return; done = true;
    renderer.setAnimationLoop(null);
    window.removeEventListener('deviceorientation', onOrient);
    window.removeEventListener('resize', size);
    window.removeEventListener('popstate', onPop);
    if (!fromPop && history.state && history.state.vtcb) history.back();
    try { if (wake) wake.release(); } catch (e) {}
    try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); } catch (e) {}
    try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) {}
    w.dispose(); renderer.dispose(); box.remove();
    document.documentElement.classList.remove('vt-lock');
    o.onEnd && o.onEnd(w.cur);
  }
  w.start();
  return { leave };
}
