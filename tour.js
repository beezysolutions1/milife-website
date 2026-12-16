/* Milife 360° virtual tour — Pannellum cube maps, custom controls. */
(function () {
  var root = document.getElementById('vtViewer');
  if (!root || !window.pannellum) return;
  var stage = document.getElementById('vtStage');
  var data = JSON.parse(document.getElementById('vtData').textContent);
  var keys = data.map(function (d) { return d[0]; });
  var names = {}, pitch = {}, hi = {}; data.forEach(function (d) { names[d[0]] = d[1]; pitch[d[0]] = d[2] || 0; hi[d[0]] = !!d[3]; });
  var nameEl = document.getElementById('vtName');
  var thumbs = Array.prototype.slice.call(document.querySelectorAll('.vt-th'));
  var gyroBtn = document.getElementById('vtGyro');
  var fullBtn = document.getElementById('vtFull');
  var viewer = null, cur = keys[0];

  function cube(k) {
    return ['f', 'r', 'b', 'l', 'u', 'd'].map(function (x) { return 'images/360/' + k + '/' + x + '.jpg'; });
  }
  function mark(k) {
    cur = k;
    nameEl.textContent = names[k];
    thumbs.forEach(function (t) { t.setAttribute('aria-pressed', t.getAttribute('data-scene') === k ? 'true' : 'false'); });
  }
  function start(k) {
    if (viewer) { if (k !== viewer.getScene()) viewer.loadScene(k); mark(k); return; }
    var scenes = {};
    keys.forEach(function (key) { scenes[key] = { type: 'cubemap', cubeMap: cube(key), hfov: 100, pitch: pitch[key], yaw: 0 }; });
    viewer = window.pannellum.viewer('vtPano', {
      default: { firstScene: k, autoLoad: true, showControls: false, mouseZoom: false, sceneFadeDuration: 300, minHfov: 40, maxHfov: 110 },
      scenes: scenes
    });
    viewer.on('scenechange', mark);
    root.classList.add('is-live');
    stage.classList.add('is-live');
    mark(k);
  }
  function step(d) {
    var i = (keys.indexOf(cur) + d + keys.length) % keys.length;
    start(keys[i]);
  }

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
      if (r.top < 0 || r.bottom > window.innerHeight) stage.scrollIntoView({ block: 'start' });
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
        vrMod = import('./tour-vr.js');
        vrMod.catch(function () { vrBtn.hidden = true; });
      } else if (canCardboard()) { vrMode = 'cb'; vrBtn.hidden = false; }
    });
    vrBtn.addEventListener('click', function () {
      if (!vrMode || vrOn) return;
      var waits = [];
      if (vrMode === 'cb') {
        /* both need the tap itself: full screen (Android) and motion-sensor permission (iPhone) */
        var de = document.documentElement;
        if (de.requestFullscreen && !document.fullscreenElement) waits.push(de.requestFullscreen({ navigationUI: 'hide' }).catch(function () {}));
        var DOE = window.DeviceOrientationEvent;
        if (DOE && typeof DOE.requestPermission === 'function') waits.push(DOE.requestPermission().catch(function () { return 'denied'; }));
        if (!vrMod) vrMod = import('./tour-vr.js');
      }
      var groups = Array.prototype.map.call(document.querySelectorAll('.vt-group'), function (g) {
        return {
          label: g.querySelector('.vt-gh').textContent,
          keys: Array.prototype.map.call(g.querySelectorAll('.vt-th'), function (t) { return t.getAttribute('data-scene'); })
        };
      });
      vrOn = true;
      vrBtn.setAttribute('aria-pressed', 'true');
      var d = vrBtn.dataset;
      Promise.all([vrMod].concat(waits)).then(function (r) {
        var opts = {
          keys: keys, names: names, hi: hi, groups: groups, start: cur, base: 'images/360/',
          lang: (document.documentElement.lang || 'en').slice(0, 2),
          labels: { all: d.all, exit: d.exit, close: d.close, loading: d.loading, rotate: d.rotate, put: d.put },
          onScene: function (k) { mark(k); },
          onEnd: function (k) {
            vrOn = false; vrBtn.setAttribute('aria-pressed', 'false');
            if (viewer) start(k); else mark(k);
          }
        };
        return vrMode === 'xr' ? r[0].enterVR(opts) : r[0].enterCardboard(opts);
      }).catch(function (err) {
        vrOn = false; vrBtn.setAttribute('aria-pressed', 'false');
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
