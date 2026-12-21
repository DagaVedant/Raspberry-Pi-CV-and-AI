import * as THREE from "three";

// Scene units: 1 unit = 1 cm. The Pi 5 (8.5 x 5.6 cm) and Camera Module 3
// (2.5 x 2.4 cm) are real product photos mapped onto thin card meshes.
const PI_W = 8.5;
const PI_H = 5.6;
const PI_T = 0.16;
const CAM_W = 2.5;
const CAM_H = 2.42;
const CAM_T = 0.12;
// 22-pin Pi 5 camera FFC is about 1.2 cm wide and 0.2 mm thick.
const RIBBON_W = 1.22;
const RIBBON_T = 0.02;

// CAM/DISP 0 connector on the Pi 5 top photo, in board-local cm:
// x = east, y = up, z = south. The ribbon enters from the east mouth.
const PI_CONN_Z = 1.85;

function hasWebGL() {
  try {
    const c = document.createElement("canvas");
    return !!(c.getContext("webgl2") || c.getContext("webgl"));
  } catch (_) {
    return false;
  }
}

function clamp(v, a, b) {
  return Math.max(a, Math.min(b, v));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function smoothstep(e0, e1, x) {
  const t = clamp((x - e0) / (e1 - e0), 0, 1);
  return t * t * (3 - 2 * t);
}

function phaseLocal(p, a, b) {
  return clamp((p - a) / (b - a), 0, 1);
}

const _sbA = new THREE.Box3();
function expandWorldBox(box, obj, localBox) {
  if (!localBox) return;
  _sbA.copy(localBox).applyMatrix4(obj.matrixWorld);
  box.union(_sbA);
}

function photoMaterial(tex) {
  return new THREE.MeshBasicMaterial({
    map: tex,
    transparent: true,
    alphaTest: 0.16,
    toneMapped: false,
    side: THREE.FrontSide,
    depthWrite: true,
  });
}

// Thin PCB edge around a photo card. Hollow so mounting holes stay open.
function addCardRim(inner, w, h, t, color) {
  const mat = new THREE.MeshStandardMaterial({
    color,
    roughness: 0.44,
    metalness: 0.18,
    envMapIntensity: 0.75,
  });
  const bw = 0.075;
  const parts = [
    [w, bw, 0, h / 2 - bw / 2 - 0.02],
    [w, bw, 0, -h / 2 + bw / 2 + 0.02],
    [bw, h - 2 * bw - 0.04, w / 2 - bw / 2 - 0.02, 0],
    [bw, h - 2 * bw - 0.04, -w / 2 + bw / 2 + 0.02, 0],
  ];
  for (let i = 0; i < parts.length; i++) {
    const p = parts[i];
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(p[0], p[1], t), mat);
    mesh.position.set(p[2], p[3], 0);
    inner.add(mesh);
  }
}

function buildPiCard(texTop, texUnder) {
  const pi = new THREE.Group();
  const inner = new THREE.Group();
  // Lay the card flat: photo up (+Y), photo-top faces north (-Z).
  inner.rotation.x = -Math.PI / 2;
  pi.add(inner);
  addCardRim(inner, PI_W, PI_H, PI_T, 0x0d4426);
  const geo = new THREE.PlaneGeometry(PI_W, PI_H);
  const front = new THREE.Mesh(geo, photoMaterial(texTop));
  front.position.z = PI_T / 2 + 0.004;
  front.renderOrder = 1;
  inner.add(front);
  const back = new THREE.Mesh(geo, photoMaterial(texUnder));
  back.rotation.y = Math.PI;
  back.position.z = -PI_T / 2 - 0.004;
  inner.add(back);
  pi.userData.localBox = new THREE.Box3(
    new THREE.Vector3(-PI_W / 2, -0.1, -PI_H / 2),
    new THREE.Vector3(PI_W / 2, 0.1, PI_H / 2)
  );
  return pi;
}

function buildCameraCard(texTop) {
  const cam = new THREE.Group();
  const inner = new THREE.Group();
  inner.rotation.x = -Math.PI / 2;
  cam.add(inner);
  addCardRim(inner, CAM_W, CAM_H, CAM_T, 0x0f4a2c);
  const geo = new THREE.PlaneGeometry(CAM_W, CAM_H);
  const front = new THREE.Mesh(geo, photoMaterial(texTop));
  front.position.z = CAM_T / 2 + 0.004;
  inner.add(front);
  const back = new THREE.Mesh(
    geo,
    new THREE.MeshStandardMaterial({ color: 0x114a2c, roughness: 0.5, metalness: 0.12 })
  );
  back.rotation.y = Math.PI;
  back.position.z = -CAM_T / 2 - 0.004;
  inner.add(back);
  cam.userData.localBox = new THREE.Box3(
    new THREE.Vector3(-CAM_W / 2, -0.08, -CAM_H / 2),
    new THREE.Vector3(CAM_W / 2, 0.08, CAM_H / 2)
  );
  return cam;
}

const _rp = new THREE.Vector3();
const _rt = new THREE.Vector3();
const _rs = new THREE.Vector3();
const _ru = new THREE.Vector3();
const _rc = new THREE.Vector3();
const _rWorldUp = new THREE.Vector3(0, 1, 0);

// Flat strip whose width stays horizontal (perpendicular to travel), like a
// ribbon lying on the table. No twist cage, so loops stay clean.
function writeRibbonGeometry(geo, curve, width, thickness, segments, wave) {
  const half = width / 2;
  const halfT = thickness / 2;
  const pos = geo.getAttribute("position");
  const norm = geo.getAttribute("normal");

  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    curve.getPointAt(u, _rp);
    curve.getTangentAt(u, _rt).normalize();

    _rs.crossVectors(_rWorldUp, _rt);
    if (_rs.lengthSq() < 1e-6) _rs.set(1, 0, 0).addScaledVector(_rt, -_rt.x);
    if (_rs.lengthSq() < 1e-6) _rs.set(0, 0, 1);
    _rs.normalize();
    _ru.crossVectors(_rt, _rs).normalize();

    // Small ripple while the cable flows in. It damps to zero and the ends stay put.
    if (wave && wave.amp > 0.0005) {
      _rp.addScaledVector(_ru, wave.amp * Math.sin(u * Math.PI * 3 - wave.phase) * Math.sin(u * Math.PI));
    }

    const idx = i * 4;
    _rc.copy(_rp).addScaledVector(_rs, -half).addScaledVector(_ru, -halfT);
    pos.setXYZ(idx, _rc.x, _rc.y, _rc.z);
    _rc.copy(_rp).addScaledVector(_rs, half).addScaledVector(_ru, -halfT);
    pos.setXYZ(idx + 1, _rc.x, _rc.y, _rc.z);
    _rc.copy(_rp).addScaledVector(_rs, half).addScaledVector(_ru, halfT);
    pos.setXYZ(idx + 2, _rc.x, _rc.y, _rc.z);
    _rc.copy(_rp).addScaledVector(_rs, -half).addScaledVector(_ru, halfT);
    pos.setXYZ(idx + 3, _rc.x, _rc.y, _rc.z);
    for (let k = 0; k < 4; k++) norm.setXYZ(idx + k, _ru.x, _ru.y, _ru.z);
  }

  pos.needsUpdate = true;
  geo.computeVertexNormals();
  geo.computeBoundingBox();
  geo.computeBoundingSphere();
}

function makeRibbonGeometry(curve, width, thickness, segments, wave) {
  const positions = new Float32Array((segments + 1) * 4 * 3);
  const normals = new Float32Array((segments + 1) * 4 * 3);
  const uvs = new Float32Array((segments + 1) * 4 * 2);
  const indices = [];

  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    const base = i * 4;
    for (let k = 0; k < 4; k++) {
      uvs[(base + k) * 2] = k < 2 ? k : 3 - k;
      uvs[(base + k) * 2 + 1] = u;
    }
    if (i < segments) {
      const next = base + 4;
      indices.push(base + 3, base + 2, next + 2, base + 3, next + 2, next + 3);
      indices.push(base, next + 1, base + 1, base, next, next + 1);
      indices.push(base + 1, next + 2, base + 2, base + 1, next + 1, next + 2);
      indices.push(base, base + 3, next + 3, base, next + 3, next);
    }
  }

  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  geo.setAttribute("normal", new THREE.BufferAttribute(normals, 3));
  geo.setAttribute("uv", new THREE.BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  writeRibbonGeometry(geo, curve, width, thickness, segments, wave);
  return geo;
}

function makeRibbonMaterial() {
  // Real Pi 5 camera FFC: white flex, fine traces, steel contacts and a blue stiffener at each end.
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 1024;
  const g = c.getContext("2d");
  const w = c.width;
  const h = c.height;
  const body = g.createLinearGradient(0, 0, w, 0);
  body.addColorStop(0, "#d8d4c6");
  body.addColorStop(0.12, "#f3f0e6");
  body.addColorStop(0.5, "#fbfaf4");
  body.addColorStop(0.88, "#f0ede2");
  body.addColorStop(1, "#d2cec0");
  g.fillStyle = body;
  g.fillRect(0, 0, w, h);
  const traces = 22;
  const margin = w * 0.09;
  const span = w - margin * 2;
  for (let i = 0; i < traces; i++) {
    const x = margin + (i / (traces - 1)) * span;
    g.fillStyle = i % 2 ? "rgba(168,156,130,0.45)" : "rgba(255,255,255,0.4)";
    g.fillRect(x - 1, 0, 2, h);
  }
  const tab = 54;
  const tip = 18;
  for (const top of [true, false]) {
    const stiffTop = top ? tip : h - tab - tip;
    const contactTop = top ? 0 : h - tip;
    // blue stiffener band with a satin edge
    const bgrad = g.createLinearGradient(0, 0, w, 0);
    bgrad.addColorStop(0, "#173f7c");
    bgrad.addColorStop(0.2, "#2359a8");
    bgrad.addColorStop(0.55, "#2e68ba");
    bgrad.addColorStop(0.85, "#2359a8");
    bgrad.addColorStop(1, "#173f7c");
    g.fillStyle = bgrad;
    g.fillRect(0, stiffTop, w, tab);
    g.fillStyle = "rgba(255,255,255,0.22)";
    g.fillRect(0, stiffTop, w, 2);
    g.fillRect(0, stiffTop + tab - 2, w, 2);
    // exposed metal contact fingers at the tip
    g.fillStyle = "#cfd2d6";
    g.fillRect(0, contactTop, w, tip);
    g.fillStyle = "#8b9198";
    for (let i = 0; i < 22; i++) {
      const fx = margin + (i / 21) * span;
      g.fillRect(fx - 2, contactTop + 2, 3, tip - 4);
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = THREE.ClampToEdgeWrapping;
  tex.wrapT = THREE.ClampToEdgeWrapping;
  tex.anisotropy = 8;
  return new THREE.MeshStandardMaterial({
    map: tex,
    color: 0xe9e5d9,
    roughness: 0.58,
    metalness: 0.02,
    envMapIntensity: 0.55,
    side: THREE.DoubleSide,
  });
}

function makeEnvMap(renderer) {
  try {
    const pmrem = new THREE.PMREMGenerator(renderer);
    const envScene = new THREE.Scene();
    const c = document.createElement("canvas");
    c.width = 64;
    c.height = 256;
    const g = c.getContext("2d");
    const grad = g.createLinearGradient(0, 0, 0, 256);
    grad.addColorStop(0, "#ffffff");
    grad.addColorStop(0.45, "#f2f5f0");
    grad.addColorStop(0.62, "#c9d6cb");
    grad.addColorStop(1, "#7f9888");
    g.fillStyle = grad;
    g.fillRect(0, 0, 64, 256);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    envScene.add(
      new THREE.Mesh(
        new THREE.SphereGeometry(10, 32, 24),
        new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide })
      )
    );
    const softbox = (bw, bh, rgb, x, y, z) => {
      const m = new THREE.Mesh(
        new THREE.PlaneGeometry(bw, bh),
        new THREE.MeshBasicMaterial({
          color: new THREE.Color().setRGB(rgb[0], rgb[1], rgb[2]),
          side: THREE.DoubleSide,
        })
      );
      m.position.set(x, y, z);
      m.lookAt(0, 0, 0);
      envScene.add(m);
    };
    softbox(12, 7, [2.4, 2.3, 2.1], 3, 8, 4);
    softbox(5, 8, [2.4, 1.15, 0.35], -9, 2, 3);
    softbox(4, 6, [0.4, 1.5, 1.0], 8, 1, -7);
    softbox(10, 4, [1.0, 1.05, 1.0], 0, -7, 1);
    const rt = pmrem.fromScene(envScene, 0.035, 0.1, 100);
    pmrem.dispose();
    return rt.texture;
  } catch (_) {
    return null;
  }
}

function spiralPos(t, radius, height, turns, side) {
  const a = t * Math.PI * 2 * turns;
  return new THREE.Vector3(
    Math.cos(a) * radius * side,
    height * (1 - t) + lerp(-0.2, 0.4, t),
    Math.sin(a) * radius * side * 0.7
  );
}

function goStatic(hero) {
  hero.classList.add("is-static");
  hero.classList.remove("is-live");
  hero.classList.remove("is-loading");
}

function start() {
  const hero = document.getElementById("hero");
  if (!hero) return;

  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce || !hasWebGL()) {
    goStatic(hero);
    return;
  }

  const canvas = document.getElementById("hero-canvas");
  const track = hero.querySelector(".hero-track");
  const stage = hero.querySelector(".hero-stage");
  const headEl = hero.querySelector(".hero-overlay h1");
  if (!canvas || !track || !stage) {
    goStatic(hero);
    return;
  }

  let loadBar = stage.querySelector(".hero-load");
  if (!loadBar) {
    loadBar = document.createElement("div");
    loadBar.className = "hero-load";
    loadBar.setAttribute("aria-hidden", "true");
    stage.appendChild(loadBar);
  }

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      powerPreference: "high-performance",
    });
  } catch (_) {
    goStatic(hero);
    return;
  }

  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.18;
  const scene = new THREE.Scene();
  const envTex = makeEnvMap(renderer);
  if (envTex) scene.environment = envTex;

  const camera = new THREE.PerspectiveCamera(35, 1, 0.5, 400);
  camera.position.set(12, 16, 32);

  scene.add(new THREE.AmbientLight(0xffffff, 0.5));
  const key = new THREE.DirectionalLight(0xfff4e6, 1.9);
  key.position.set(30, 46, 40);
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xe9f1ff, 0.8);
  fill.position.set(-28, 22, 34);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0x7cc7a4, 0.75);
  rim.position.set(-35, 15, -30);
  scene.add(rim);
  const warm = new THREE.DirectionalLight(0xf39a2e, 0.4);
  warm.position.set(18, -12, -24);
  scene.add(warm);

  const root = new THREE.Group();
  scene.add(root);

  let pi = null;
  let camMod = null;
  let ribbon = null;
  let ribbonGeo = null;
  let ribbonCurve = null;
  let ribbonIndexCount = 0;
  let ribbonSettled = false;
  let built = false;

  const piRest = new THREE.Vector3(0, 0, 0);
  // The camera sits north-east of the Pi so its real ribbon edge (bottom of
  // the photo) faces the Pi, and the flex loops round the board's east side.
  const camRest = new THREE.Vector3(1.8, 0, -7.2);
  const camHover = new THREE.Vector3(5.2, 1.0, -8.8);

  const ribbonSegs = 64;

  function ribbonEndpoints() {
    // All points are computed in root space, following the Pi and camera cards
    // as they move during the draw phase.
    const R = (x, y, z) =>
      root.worldToLocal(pi.localToWorld(new THREE.Vector3(x, y, z)));
    const C = (x, y, z) =>
      root.worldToLocal(camMod.localToWorld(new THREE.Vector3(x, y, z)));

    // Pi end: the blue tab sits inside CAM/DISP 0, the flex exits east,
    // loops round the board's east edge, and runs north to the camera.
    const c0 = R(0.88, 0.112, PI_CONN_Z);
    const c1 = R(1.34, 0.12, PI_CONN_Z);
    const c2 = R(1.85, 0.17, 1.86);
    const c3 = R(2.75, 0.45, 1.9);
    const c4 = R(3.75, 0.72, 1.65);
    const c5 = R(5.2, 0.85, 0.8);
    const c6 = R(5.6, 0.66, -1.6);
    const c7 = R(5.0, 0.45, -2.8);
    const c8 = R(4.0, 0.34, -3.8);
    const c9 = R(2.9, 0.25, -4.3);

    // Camera end: the real ribbon edge is on the underside at the bottom
    // (south) edge of the module, facing the Pi. A wide, gentle turn lines
    // the flex up with the edge before it slides under the module.
    const e0 = C(0.35, 0.15, 2.6);
    const e1 = C(0.12, 0.06, 2.05);
    const e2 = C(0.03, 0.0, 1.55);
    const e3 = C(0.01, -0.03, 1.21);
    const e4 = C(0, -0.05, 0.95);

    return new THREE.CatmullRomCurve3(
      [c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, e0, e1, e2, e3, e4],
      false,
      "centripetal"
    );
  }

  const ribbonWave = { amp: 0, phase: 0 };
  function updateRibbonGeometry() {
    if (!ribbonGeo || !ribbon) return;
    // Move the existing points in place. No new geometry, no garbage every frame.
    writeRibbonGeometry(ribbonGeo, ribbonEndpoints(), RIBBON_W, RIBBON_T, ribbonSegs, ribbonWave);
    ribbon.userData.localBox = ribbonGeo.boundingBox;
  }

  function attachModels(piTop, piUnder, camTop) {
    pi = buildPiCard(piTop, piUnder);
    pi.name = "pi";
    camMod = buildCameraCard(camTop);
    camMod.name = "camera";
    root.add(pi, camMod);
    root.updateMatrixWorld(true);

    ribbonCurve = ribbonEndpoints();
    ribbonGeo = makeRibbonGeometry(ribbonCurve, RIBBON_W, RIBBON_T, ribbonSegs, ribbonWave);
    ribbonCurve = null;
    ribbon = new THREE.Mesh(ribbonGeo, makeRibbonMaterial());
    ribbon.frustumCulled = false;
    ribbon.userData.localBox = ribbonGeo.boundingBox;
    root.add(ribbon);
    ribbonIndexCount = ribbonGeo.index.count;
    ribbonGeo.setDrawRange(0, 0);

    built = true;
    if (typeof window !== "undefined") {
      window.__heroDebug = {
        root,
        pi,
        camMod,
        ribbon,
        camera,
        getProgress: () => progress,
      };
    }
  }

  let progress = 0;
  let target = 0;
  let scrolling = false;
  let scrollTimer = 0;
  let visible = true;
  let lastHead = -1;
  let idleT = 0;
  let idleSpin = 0;

  let qualityScale = 1;
  function setSize() {
    const w = stage.clientWidth || window.innerWidth;
    const h = stage.clientHeight || window.innerHeight;
    const baseDpr = Math.min(window.devicePixelRatio || 1, w < 700 ? 1.25 : 1.5);
    renderer.setPixelRatio(Math.max(0.75, baseDpr * qualityScale));
    renderer.setSize(w, h, false);
    camera.aspect = w / Math.max(1, h);
    camera.fov = 35;
    camera.updateProjectionMatrix();
  }

  function readProgress() {
    const rect = track.getBoundingClientRect();
    const total = track.offsetHeight - window.innerHeight;
    if (total <= 0) return 0;
    return clamp(-rect.top / total, 0, 1);
  }

  const _box = new THREE.Box3();
  const _sphere = new THREE.Sphere();
  const _center = new THREE.Vector3();
  const _proj = new THREE.Vector3();
  const _look = new THREE.Vector3();
  let _viewOx = 0;
  let _viewOy = 0;

  function fitDistance(radius, aspect) {
    const vFov = THREE.MathUtils.degToRad(camera.fov);
    let dist = radius / Math.sin(vFov * 0.5);
    const hFov = 2 * Math.atan(Math.tan(vFov * 0.5) * aspect);
    dist = Math.max(dist, radius / Math.sin(hFov * 0.5));
    return dist;
  }

  function projectBoxScreen(box, w, h) {
    const { min, max } = box;
    let minSX = Infinity;
    let maxSX = -Infinity;
    let minSY = Infinity;
    let maxSY = -Infinity;
    for (let i = 0; i < 8; i++) {
      _proj
        .set(i & 1 ? max.x : min.x, i & 2 ? max.y : min.y, i & 4 ? max.z : min.z)
        .project(camera);
      const sx = (_proj.x * 0.5 + 0.5) * w;
      const sy = (-_proj.y * 0.5 + 0.5) * h;
      minSX = Math.min(minSX, sx);
      maxSX = Math.max(maxSX, sx);
      minSY = Math.min(minSY, sy);
      maxSY = Math.max(maxSY, sy);
    }
    return { minSX, maxSX, minSY, maxSY };
  }

  function placeCamera(dist, elev, orbit, floatY) {
    camera.position.set(
      _center.x + Math.sin(orbit) * dist * 0.14 + dist * 0.12,
      _center.y + dist * elev + floatY * 0.35,
      _center.z + Math.cos(orbit) * dist * 0.42 + dist * 0.84
    );
    camera.lookAt(_look);
  }

  let headFade = 0;
  const swirlOff = new THREE.Vector3();
  function zoomAt(p) {
    const bump = Math.sin(Math.PI * phaseLocal(p, 0.46, 0.52));
    return (
      1 +
      0.25 * smoothstep(0.08, 0.28, p) +
      0.3 * smoothstep(0.3, 0.46, p) +
      0.12 * bump -
      0.55 * smoothstep(0.52, 0.7, p)
    );
  }

  function frameSubjects(subjects, p, ea, ed, floatY) {
    _box.makeEmpty();
    for (let i = 0; i < subjects.length; i++) {
      const o = subjects[i];
      if (!o || !o.visible) continue;
      expandWorldBox(_box, o, o.userData.localBox);
    }
    if (_box.isEmpty()) return;
    _box.getBoundingSphere(_sphere);
    _box.getCenter(_center);

    const aspect = Math.max(0.05, camera.aspect);
    const radius = Math.max(0.4, _sphere.radius);

    const w = stage.clientWidth || 1;
    const h = stage.clientHeight || 1;
    const isPhone = w < 700;
    const isCompact = !isPhone && (w < 1100 || aspect < 1.45);
    // Framing rects: phone = top half; 800x600 = centred above headline;
    // 1440x900 = right half, large.
    let ax0;
    let ax1;
    let ay0;
    let ay1;
    if (isPhone) {
      ax0 = 0.05;
      ax1 = 0.95;
      ay0 = 0.05;
      ay1 = 0.48;
    } else if (isCompact) {
      ax0 = 0.06;
      ax1 = 0.94;
      ay0 = 0.1;
      ay1 = 0.52;
    } else {
      ax0 = 0.4;
      ax1 = 0.97;
      ay0 = 0.12;
      ay1 = 0.8;
    }
    // On desktop the kit glides to the upper-right area before the headline
    // fades in (p 0.56-0.8), so it never crosses the headline text.
    let rectF = headFade;
    let ay1Target = ay1;
    if (!isPhone && !isCompact) {
      rectF = smoothstep(0.64, 0.82, p);
      if (rectF > 0.001 && headEl) {
        const sr = stage.getBoundingClientRect();
        const hr = headEl.getBoundingClientRect();
        const sh = stage.clientHeight || 1;
        ay1Target = Math.min(ay1Target, clamp((hr.top - sr.top) / sh - 0.06, 0.46, 0.8));
      }
    }
    ax0 = lerp(0.06, ax0, rectF);
    ax1 = lerp(0.94, ax1, rectF);
    ay0 = lerp(0.1, ay0, rectF);
    ay1 = lerp(0.9, ay1Target, rectF);
    // Zoom: a larger allowed rect means the subject is framed bigger (crop = zoom in).
    const zc = (ax0 + ax1) * 0.5;
    const zr = (ay0 + ay1) * 0.5;
    // Keep the zoom light so the whole kit (Pi, ribbon, camera) stays on screen.
    const zk = 1 + (zoomAt(p) - 1) * 0.25;
    ax0 = zc - (zc - ax0) * zk;
    ax1 = zc + (ax1 - zc) * zk;
    ay0 = zr - (zr - ay0) * zk;
    ay1 = zr + (ay1 - zr) * zk;
    const tx = (ax0 + ax1) * 0.5;
    const ty = (ay0 + ay1) * 0.5;

    _look.copy(_center);
    if (isPhone) {
      _look.y -= radius * 0.04;
    } else if (isCompact) {
      _look.y -= radius * 0.08;
    } else {
      _look.x -= radius * (p >= 0.75 ? 0.08 : 0.16);
      _look.y -= radius * (p >= 0.75 ? 0.12 : 0.18);
    }

    const orbit = ed * Math.PI;
    const elev = p >= 0.55 ? lerp(0.38, 0.3, ed) : lerp(0.45, 0.4, ea);
    let dist = fitDistance(radius, aspect) * (aspect < 1 ? 1.02 : isCompact ? 0.92 : 0.96);

    const enforce = p >= 0.08;
    let targetOx = 0;
    let targetOy = isPhone ? h * 0.04 : isCompact ? h * 0.02 : h * 0.06;

    camera.clearViewOffset();
    placeCamera(dist, elev, orbit, floatY);
    camera.updateProjectionMatrix();

    if (enforce) {
      for (let iter = 0; iter < 4; iter++) {
        camera.clearViewOffset();
        placeCamera(dist, elev, orbit, floatY);
        camera.setViewOffset(w, h, targetOx, targetOy, w, h);
        camera.updateProjectionMatrix();
        camera.updateMatrixWorld();

        const scr = projectBoxScreen(_box, w, h);
        const sw = Math.max(1, scr.maxSX - scr.minSX);
        const sh = Math.max(1, scr.maxSY - scr.minSY);
        const aw = (ax1 - ax0) * w;
        const ah = (ay1 - ay0) * h;
        const fit = Math.min(aw / sw, ah / sh);
        if (fit < 0.995) {
          dist /= Math.max(0.5, fit);
        } else if (fit > 1.03) {
          dist /= Math.min(fit, 1.5);
        }

        const cx = ((scr.minSX + scr.maxSX) * 0.5) / w;
        const cy = ((scr.minSY + scr.maxSY) * 0.5) / h;
        targetOx += (cx - tx) * w;
        targetOy += (cy - ty) * h;

        camera.clearViewOffset();
        placeCamera(dist, elev, orbit, floatY);
        camera.setViewOffset(w, h, targetOx, targetOy, w, h);
        camera.updateProjectionMatrix();
        camera.updateMatrixWorld();
        const scr2 = projectBoxScreen(_box, w, h);
        const padL = ax0 * w - scr2.minSX;
        const padR = scr2.maxSX - ax1 * w;
        const padT = ay0 * h - scr2.minSY;
        const padB = scr2.maxSY - ay1 * h;
        if (padL > 0) targetOx -= padL;
        if (padR > 0) targetOx += padR;
        if (padT > 0) targetOy -= padT;
        if (padB > 0) targetOy += padB;
        if (padL > 0 || padR > 0 || padT > 0 || padB > 0) {
          const overflow = Math.max(padL, padR, padT, padB);
          if (overflow > 2) dist *= 1 + overflow / Math.max(w, h);
        }
      }
    } else {
      targetOx = isPhone ? 0 : isCompact ? 0 : -w * 0.1;
      targetOy = isPhone ? h * 0.04 : isCompact ? h * 0.02 : h * 0.1;
    }

    const blend = enforce ? 0.55 : 0.25;
    if (Math.abs(targetOx - _viewOx) > w * 0.1 || Math.abs(targetOy - _viewOy) > h * 0.1) {
      _viewOx = targetOx;
      _viewOy = targetOy;
    } else {
      _viewOx = lerp(_viewOx, targetOx, blend);
      _viewOy = lerp(_viewOy, targetOy, blend);
    }
    placeCamera(dist, elev, orbit, floatY);
    camera.setViewOffset(w, h, _viewOx, _viewOy, w, h);
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld();
  }

  function applyScroll(p, dt) {
    if (!built) return;
    idleT += dt;
    const floatY = scrolling ? 0 : Math.sin(idleT * 1.2) * 0.06;

    // p0-0.28 arrival: the real Pi tumbles in (underside photo shows), the camera glides in.
    const a = phaseLocal(p, 0, 0.28);
    const ea = a * a * a * (a * (a * 6 - 15) + 10);

    const piStart = spiralPos(0, 3.2, 2.2, 1.35, -1);
    const camStart = spiralPos(0, 3.6, 2.6, 1.55, 1);
    pi.position.lerpVectors(piStart, piRest, ea);
    const bell = 4 * ea * (1 - ea);
    const th = a * Math.PI * 2.5;
    swirlOff.set(Math.cos(th), 0.45 * Math.sin(th * 0.7), Math.sin(th)).multiplyScalar(2.6 * bell);
    pi.position.add(swirlOff);
    if (p < 0.28) {
      camMod.position.lerpVectors(camStart, camHover, ea);
      camMod.position.addScaledVector(swirlOff, -1.2);
    }
    pi.position.y += floatY;

    pi.rotation.set(
      lerp(-Math.PI * 2, 0, ea),
      lerp(-Math.PI * 1.6, 0.15, ea),
      lerp(0.5, 0, ea)
    );
    camMod.rotation.set(
      lerp(-0.5, 0, ea),
      lerp(Math.PI * 1.05, 0.12, ea),
      lerp(0.35, 0, ea)
    );
    const scaleA = lerp(0.6, 1, ea);
    pi.scale.setScalar(scaleA);
    camMod.scale.setScalar(scaleA);

    // p0.28-0.52 cable draw + seat
    const b = phaseLocal(p, 0.28, 0.52);
    const eb = smoothstep(0, 1, b);
    if (p >= 0.28) {
      pi.rotation.set(0, 0.15, 0);
      camMod.position.lerpVectors(camHover, camRest, eb);
      camMod.position.y += floatY * 0.8;
      camMod.rotation.set(0, 0.14, 0);
    } else {
      camMod.position.y += floatY * 0.8;
    }

    // p0.52-1: showcase the assembled Pi and camera on a slow turntable.
    const settle = smoothstep(0, 1, phaseLocal(p, 0.52, 0.72));
    if (p >= 0.52) {
      pi.rotation.set(0, lerp(0.15, 0.05, settle), 0);
      camMod.rotation.set(0, lerp(0.14, -0.06, settle), 0);
    }

    const orbit = smoothstep(0, 1, phaseLocal(p, 0.52, 1));
    if (p > 0.62 && dt > 0 && !scrolling) idleSpin += dt * 0.14;
    root.rotation.x = lerp(0.78, 0.56, smoothstep(0.5, 0.78, p));
    if (scene.environmentRotation) scene.environmentRotation.y = p * 1.2;
    key.position.x = 30 - p * 36;
    root.rotation.y = lerp(0, Math.PI * 0.32, orbit) + idleSpin * smoothstep(0.62, 0.82, p);
    root.position.y = floatY * (1 - orbit * 0.5);

    // Refresh world matrices FIRST, so the ribbon uses this frame's positions.
    root.updateMatrixWorld(true);

    // Cable: same mesh, points moved in place. Ripple ends before the cable seats.
    ribbonWave.amp = 0.09 * (1 - smoothstep(0.4, 1, eb));
    ribbonWave.phase = p * 24;
    // The curve only changes while the camera settles (p < 0.73). After that
    // the ribbon is fixed on the root and turns with it, so skip the rebuild.
    if (p >= 0.28) {
      if (p < 0.73 || !ribbonSettled) {
        updateRibbonGeometry();
        ribbonSettled = p >= 0.73;
      }
    } else {
      ribbonSettled = false;
    }
    const drawCount = Math.floor(ribbonIndexCount * (p < 0.28 ? 0 : eb));
    ribbon.geometry.setDrawRange(0, drawCount);

    // Headline fades in once the kit is assembled.
    headFade = smoothstep(0.8, 0.96, p);
    if (Math.abs(headFade - lastHead) > 0.01) {
      lastHead = headFade;
      hero.style.setProperty("--hh", headFade.toFixed(3));
      hero.classList.toggle("is-head", headFade > 0.6);
    }

    camMod.visible = true;
    pi.visible = true;
    const subjects = [pi, camMod];
    if (p >= 0.28 && p < 0.58 && ribbon) subjects.push(ribbon);
    frameSubjects(subjects, p, ea, orbit, floatY);
    camera.updateMatrixWorld(true);
    camera.matrixWorldInverse.copy(camera.matrixWorld).invert();
  }

  function onScroll() {
    target = readProgress();
    scrolling = true;
    window.clearTimeout(scrollTimer);
    scrollTimer = window.setTimeout(() => {
      scrolling = false;
    }, 140);
  }

  let raf = 0;
  let last = performance.now();
  let slowCount = 0;
  function tick(now) {
    raf = requestAnimationFrame(tick);
    if (!visible || !built) {
      last = now;
      return;
    }
    const frameMs = Math.max(0, now - last);
    last = now;
    const dt = Math.min(0.05, frameMs / 1000);
    // If frames stay slow, lower the render resolution so motion stays smooth.
    if (frameMs > 24 && frameMs < 200) slowCount++;
    else slowCount = Math.max(0, slowCount - 1);
    if (slowCount > 40 && qualityScale > 0.56) {
      slowCount = 0;
      qualityScale = qualityScale === 1 ? 0.75 : 0.55;
      setSize();
    }
    progress = lerp(progress, target, 1 - Math.pow(0.001, dt));
    applyScroll(progress, dt);
    renderer.render(scene, camera);
  }

  function mountLive() {
    setSize();
    hero.classList.add("is-live");
    hero.classList.remove("is-static");
    hero.classList.remove("is-loading");
    target = readProgress();
    progress = target;
    applyScroll(progress, 0);
    renderer.render(scene, camera);
    requestAnimationFrame(() => {
      canvas.style.opacity = "1";
    });
    last = performance.now();
    raf = requestAnimationFrame(tick);
  }

  function setLoadProgress(p) {
    hero.style.setProperty("--load", String(clamp(p, 0, 1)));
  }

  function beginLoad() {
    hero.classList.add("is-loading");
    setLoadProgress(0.03);
    const loader = new THREE.TextureLoader();
    const maxAniso = Math.min(8, renderer.capabilities.getMaxAnisotropy());
    const done = [0, 0, 0];
    const bump = () => setLoadProgress(0.05 + 0.9 * ((done[0] + done[1] + done[2]) / 3));
    const prep = (tex) => {
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.anisotropy = maxAniso;
      tex.wrapS = THREE.ClampToEdgeWrapping;
      tex.wrapT = THREE.ClampToEdgeWrapping;
      return tex;
    };
    const urls = [
      "media/hero-pi-top.webp",
      "media/hero-pi-under.webp",
      "media/hero-camera-top.webp",
    ];
    done.fill(0);
    const loadOne = (url, i) =>
      new Promise((resolve, reject) => {
        loader.load(
          url,
          (tex) => {
            done[i] = 1;
            bump();
            resolve(prep(tex));
          },
          (e) => {
            if (e && e.total) {
              done[i] = Math.min(0.95, e.loaded / e.total);
              bump();
            }
          },
          reject
        );
      });
    const loadAll = () => Promise.all(urls.map((u, i) => loadOne(u, i)));
    const timeout = new Promise((_, reject) => {
      window.setTimeout(() => reject(new Error("timeout")), 30000);
    });

    Promise.race([loadAll().catch(() => loadAll()), timeout])
      .then(([piTop, piUnder, camTop]) => {
        setLoadProgress(1);
        try {
          attachModels(piTop, piUnder, camTop);
          mountLive();
        } catch (_) {
          goStatic(hero);
        }
      })
      .catch((_) => {
        goStatic(hero);
      });
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", () => {
    setSize();
    onScroll();
  });

  const io = new IntersectionObserver(
    (entries) => {
      visible = entries.some((e) => e.isIntersecting);
    },
    { threshold: 0.01 }
  );
  io.observe(hero);

  const kick = () => beginLoad();
  if ("requestIdleCallback" in window) {
    requestIdleCallback(kick, { timeout: 400 });
  } else {
    requestAnimationFrame(() => setTimeout(kick, 0));
  }
}

if (typeof document !== "undefined") {
  const boot = () => {
    try {
      start();
    } catch (_) {
      const hero = document.getElementById("hero");
      if (hero) goStatic(hero);
    }
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
}
