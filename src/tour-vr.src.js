/* Milife 360° tour: immersive VR mode (WebXR) for Meta Quest, Pico, Apple Vision Pro.
   Source file: bundled with esbuild into /tour-vr.js (see build_vr.sh). Loaded on demand by tour.js. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, PlaneGeometry, SphereGeometry, RingGeometry,
  MeshBasicMaterial, TextureLoader, CanvasTexture, SRGBColorSpace, BackSide, Raycaster, Matrix4,
  Vector3, BufferGeometry, Float32BufferAttribute, Line, LineBasicMaterial
} from 'three';

const R = 40;                         // radius of the photo cube (metres)
const GOLD = '#E3CE9F', GOLD2 = '#B89758', INK = '#F4EFE6', SOFT = 'rgba(244,239,230,.68)';
const BG = 'rgba(5,38,39,.9)', HOVER = 'rgba(184,151,88,.26)', LINE = 'rgba(244,239,230,.16)';
const DWELL = 1.6;                    // seconds of gaze to select (only when there is no controller)

/* ---------- canvas panels (text drawn with the site's own fonts) ---------- */
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }

function makePanel(cw, ch, mw, draw) {
  const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch;
  const tex = new CanvasTexture(cv); tex.colorSpace = SRGBColorSpace; tex.anisotropy = 8;
  const mesh = new Mesh(new PlaneGeometry(mw, mw * ch / cw),
    new MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false }));
  mesh.renderOrder = 3;
  const p = { mesh, cv, ctx: cv.getContext('2d'), tex, regions: [], hover: null, draw };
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
  c.textAlign = o.align === 'start' ? (o.rtl ? 'right' : 'left') : 'center';
  const tx = o.align === 'start' ? (o.rtl ? x + w - 34 : x + 34) : x + w / 2;
  c.fillText(label, tx, y + h / 2 + 2, w - 60);
  p.regions.push({ id, x, y, w, h });
}

/* ---------- main entry ---------- */
export async function enterVR(o) {
  const rtl = o.lang === 'ar', L = o.labels;
  const fam = rtl ? 'Cairo' : 'Outfit', serif = rtl ? 'Cairo' : '"Cormorant Garamond"';
  try { await Promise.all([`600 40px ${fam}`, `400 40px ${fam}`, `600 60px ${serif}`].map(f => document.fonts.load(f))); } catch (e) {}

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

  const scene = new Scene();
  const camera = new PerspectiveCamera(80, 1, 0.05, 200);
  scene.add(camera);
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

  const keys = o.keys, names = o.names;
  let cur = o.start, loading = 0, closed = false;

  /* ---------- dock: below the eye line, follows when you look down ---------- */
  const dock = makePanel(1400, 420, 1.0, (p) => {
    const c = p.ctx, W = 1400;
    rr(c, 4, 4, W - 8, 412, 44); c.fillStyle = BG; c.fill(); c.lineWidth = 3; c.strokeStyle = 'rgba(227,206,159,.35)'; c.stroke();
    const i = keys.indexOf(cur);
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillStyle = GOLD2; c.font = `600 30px ${fam}`;
    c.fillText(loading ? L.loading : `${i + 1} / ${keys.length}`, W / 2, 70);
    c.fillStyle = INK; c.font = `600 60px ${serif}`;
    c.fillText(names[cur], W / 2, 142, 900);
    const side = (a, b) => (rtl ? b : a);
    button(p, side('prev', 'next'), 40, 60, 150, 150, rtl ? '›' : '‹', { font: `400 86px ${fam}` });
    button(p, side('next', 'prev'), W - 190, 60, 150, 150, rtl ? '‹' : '›', { font: `400 86px ${fam}` });
    const row = rtl ? [['exit', 260, 320], ['all', 620, 520]] : [['all', 260, 520], ['exit', 820, 320]];
    row.forEach(([id, x, w]) => button(p, id, x, 250, w, 120, L[id], { font: `600 40px ${fam}` }));
  });
  scene.add(dock.mesh);

  /* ---------- places panel: every scene, grouped ---------- */
  const PW = 2400, ROW = 84, TOP = 250;
  const maxRows = Math.max(...o.groups.map(g => g.keys.length));
  const PH = TOP + maxRows * (ROW + 14) + 60;
  const places = makePanel(PW, PH, 2.3, (p) => {
    const c = p.ctx;
    rr(c, 4, 4, PW - 8, PH - 8, 56); c.fillStyle = 'rgba(5,38,39,.94)'; c.fill(); c.lineWidth = 3; c.strokeStyle = 'rgba(227,206,159,.35)'; c.stroke();
    c.textBaseline = 'middle'; c.textAlign = 'center';
    c.fillStyle = INK; c.font = `600 70px ${serif}`; c.fillText(L.all, PW / 2, 100);
    button(p, 'close', rtl ? 60 : PW - 260, 54, 200, 96, L.close, { font: `600 36px ${fam}` });
    const colW = (PW - 160) / 3;
    o.groups.forEach((g, gi) => {
      const col = rtl ? 2 - gi : gi, x = 80 + col * colW;
      c.textAlign = rtl ? 'right' : 'left'; c.fillStyle = GOLD2; c.font = `600 38px ${fam}`;
      c.fillText(g.label.toUpperCase(), rtl ? x + colW - 40 : x + 10, TOP - 50);
      g.keys.forEach((k, ri) => {
        button(p, 'go:' + k, x, TOP + ri * (ROW + 14), colW - 30, ROW, names[k],
          { font: `${k === cur ? 600 : 400} 41px ${fam}`, align: 'start', rtl, radius: 18, active: k === cur });
      });
    });
  });
  places.mesh.visible = false; scene.add(places.mesh);
  const panels = [dock, places];

  /* place a panel in front of the head at a given yaw / pitch */
  const head = new Vector3(), dir = new Vector3();
  function yawNow() { const xc = renderer.xr.getCamera(); xc.getWorldDirection(dir); return Math.atan2(-dir.x, -dir.z); }
  function pitchNow() { const xc = renderer.xr.getCamera(); xc.getWorldDirection(dir); return Math.asin(Math.max(-1, Math.min(1, dir.y))); }
  function place(mesh, yaw, pitch, dist) {
    const xc = renderer.xr.getCamera(); xc.getWorldPosition(head);
    mesh.position.set(head.x - Math.sin(yaw) * Math.cos(pitch) * dist, head.y + Math.sin(pitch) * dist, head.z - Math.cos(yaw) * Math.cos(pitch) * dist);
    mesh.lookAt(head);
  }
  const DOCK_PITCH = -0.62, DOCK_DIST = 1.25;
  let dockYaw = 0, wasUp = true, needPlace = true;

  /* ---------- loading a place ---------- */
  const loader = new TextureLoader();
  function loadTex(url) {
    return new Promise((res, rej) => loader.load(url, t => { t.colorSpace = SRGBColorSpace; t.anisotropy = maxAniso; res(t); }, undefined, rej));
  }
  async function show(k) {
    const ticket = ++loading; cur = k; veilTarget = 1; dock.redraw(); if (places.mesh.visible) places.redraw();
    o.onScene && o.onScene(k);
    const base = `${o.base}${k}/`;
    const sets = o.hi && o.hi[k] ? [`${base}vr/`, base] : [base];   // sharper 2560px set where the source has it
    let tex = null;
    for (const dir of sets) {
      try { tex = await Promise.all('frbldu'.split('').map(f => loadTex(`${dir}${f}.jpg`))); break; } catch (e) {}
    }
    if (!tex) { if (ticket === loading) { loading = 0; dock.redraw(); } return; }
    if (closed || ticket !== loading) { tex.forEach(t => t.dispose()); return; }
    'frbldu'.split('').forEach((f, i) => {
      const m = faces[f].material; if (m.map) m.map.dispose();
      m.map = tex[i]; m.color.set(0xffffff); m.needsUpdate = true;
    });
    loading = 0; veilTarget = 0; dock.redraw();
  }
  function step(d) { show(keys[(keys.indexOf(cur) + d + keys.length) % keys.length]); }

  function act(id) {
    if (!id) return;
    if (id === 'prev') step(-1);
    else if (id === 'next') step(1);
    else if (id === 'all') { places.mesh.visible = true; places.redraw(); place(places.mesh, yawNow(), 0.02, 2.2); }
    else if (id === 'close') places.mesh.visible = false;
    else if (id === 'exit') session.end();
    else if (id.startsWith('go:')) { places.mesh.visible = false; show(id.slice(3)); }
  }

  /* ---------- pointers: controllers / hands / Vision Pro pinch, plus gaze dwell ---------- */
  const ray = new Raycaster(), m4 = new Matrix4();
  const pointers = [];
  for (let i = 0; i < 2; i++) {
    const ctl = renderer.xr.getController(i);
    const lg = new BufferGeometry(); lg.setAttribute('position', new Float32BufferAttribute([0, 0, 0, 0, 0, -1], 3));
    const line = new Line(lg, new LineBasicMaterial({ color: 0xE3CE9F, transparent: true, opacity: 0.8, depthTest: false }));
    line.renderOrder = 4; line.scale.z = 3; line.visible = false; ctl.add(line);
    const ptr = { ctl, line, src: null, hit: null, axisLatch: false };
    ctl.addEventListener('connected', e => { ptr.src = e.data; line.visible = e.data.targetRayMode === 'tracked-pointer'; });
    ctl.addEventListener('disconnected', () => { ptr.src = null; line.visible = false; ptr.hit = null; });
    ctl.addEventListener('select', () => {
      const h = cast(ptr.ctl.matrixWorld);
      if (h) { act(h.region.id); buzz(ptr); }
    });
    scene.add(ctl); pointers.push(ptr);
  }
  function buzz(ptr) {
    try { const a = ptr.src && ptr.src.gamepad && ptr.src.gamepad.hapticActuators; if (a && a[0]) a[0].pulse(0.35, 25); } catch (e) {}
  }
  function cast(matrixWorld) {
    m4.identity().extractRotation(matrixWorld);
    ray.ray.origin.setFromMatrixPosition(matrixWorld);
    ray.ray.direction.set(0, 0, -1).applyMatrix4(m4);
    const vis = panels.filter(p => p.mesh.visible).map(p => p.mesh);
    const hits = ray.intersectObjects(vis, false);
    for (const h of hits) {
      const p = panels.find(q => q.mesh === h.object), region = p.at(h.uv);
      if (region) return { panel: p, region, distance: h.distance };
      return { panel: p, region: null, distance: h.distance }; // panel blocks what is behind it
    }
    return null;
  }

  /* gaze reticle with dwell ring (used when no pointing controller is present) */
  const reticle = new Group();
  const dot = new Mesh(new RingGeometry(0.006, 0.011, 24), new MeshBasicMaterial({ color: 0xF4EFE6, depthTest: false, transparent: true }));
  const prog = new Mesh(new RingGeometry(0.014, 0.019, 32, 1, 0, 0.001), new MeshBasicMaterial({ color: 0xE3CE9F, depthTest: false, transparent: true }));
  dot.renderOrder = prog.renderOrder = 5; reticle.add(dot, prog); reticle.visible = false; scene.add(reticle);
  let dwellId = null, dwellT = 0;

  /* ---------- frame loop ---------- */
  let last = performance.now();
  renderer.setAnimationLoop((t) => {
    const now = performance.now(), dt = Math.min(0.1, (now - last) / 1000); last = now;
    const xc = renderer.xr.getCamera(); xc.getWorldPosition(head);
    pano.position.copy(head); veil.position.copy(head);

    const vm = veil.material; vm.opacity += (veilTarget - vm.opacity) * Math.min(1, dt * 6);
    veil.visible = vm.opacity > 0.01;

    // dock: re-anchor under the current heading each time the visitor starts looking down
    const pitch = pitchNow();
    if (needPlace) { dockYaw = yawNow(); needPlace = false; }
    if (pitch < -0.35 && wasUp) { dockYaw = yawNow(); }
    wasUp = pitch > -0.3;
    place(dock.mesh, dockYaw, DOCK_PITCH, DOCK_DIST);

    // pointers
    let hoverDock = null, hoverPlaces = null, anyPointer = false;
    for (const p of pointers) {
      if (!p.src || p.src.targetRayMode !== 'tracked-pointer') continue;
      anyPointer = true;
      const h = cast(p.ctl.matrixWorld);
      p.line.scale.z = h ? h.distance : 3;
      if (h && h.region) { if (h.panel === dock) hoverDock = h.region.id; else hoverPlaces = h.region.id; }
      // thumbstick left / right = previous / next place
      const gp = p.src.gamepad;
      if (gp && gp.axes && gp.axes.length >= 4) {
        const ax = gp.axes[2];
        if (Math.abs(ax) > 0.75 && !p.axisLatch) { p.axisLatch = true; step(ax > 0 ? (rtl ? -1 : 1) : (rtl ? 1 : -1)); buzz(p); }
        if (Math.abs(ax) < 0.3) p.axisLatch = false;
      }
    }

    // gaze: only when nothing can point (Cardboard-style viewers, gaze-only browsers)
    reticle.visible = !anyPointer;
    if (!anyPointer) {
      const h = cast(xc.matrixWorld);
      xc.getWorldDirection(dir);
      reticle.position.copy(head).addScaledVector(dir, h ? Math.max(0.3, h.distance - 0.02) : 1.2);
      reticle.lookAt(head);
      const s = h ? h.distance : 1.2; reticle.scale.setScalar(s);
      const id = h && h.region ? h.region.id : null;
      if (id) { if (h.panel === dock) hoverDock = id; else hoverPlaces = id; }
      if (id && id === dwellId) {
        dwellT += dt;
        if (dwellT >= DWELL) { act(id); dwellT = -0.8; }
      } else { dwellId = id; dwellT = 0; }
      const f = Math.max(0, dwellT) / DWELL;
      prog.geometry.dispose(); prog.geometry = new RingGeometry(0.014, 0.019, 32, 1, Math.PI / 2, Math.max(0.001, f * Math.PI * 2));
    }

    if (hoverDock !== dock.hover) { dock.hover = hoverDock; dock.redraw(); }
    if (places.mesh.visible && hoverPlaces !== places.hover) { places.hover = hoverPlaces; places.redraw(); }

    renderer.render(scene, camera);
  });

  session.addEventListener('end', () => {
    closed = true;
    renderer.setAnimationLoop(null);
    scene.traverse(ob => {
      if (ob.geometry) ob.geometry.dispose();
      if (ob.material) { if (ob.material.map) ob.material.map.dispose(); ob.material.dispose(); }
    });
    renderer.dispose(); renderer.domElement.remove();
    o.onEnd && o.onEnd(cur);
  });

  dock.redraw();
  show(cur);
  return session;
}
