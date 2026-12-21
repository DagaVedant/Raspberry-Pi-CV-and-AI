import * as THREE from "three";
import { GLTFLoader } from "./vendor/addons/GLTFLoader.js";

const PHOTOS = [
  "media/face-stickers.jpg",
  "media/smile-shutter.jpg",
  "media/gesture-shutter.jpg",
  "media/blink-and-smile-counter.jpg",
];

const CAPTIONS = [
  "Assemble the kit",
  "Camera cable seated",
  "See what it sees",
  "Vision on the Pi",
];

// Scene units match the CAD: 1 unit = 1 cm = 10 mm (Pi 5 board ~8.5 x 5.6).
const RIBBON_W = 1.1;
const RIBBON_T = 0.025;
const MM = 0.1;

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

function parseNodeColor(name) {
  if (!name || name.length < 8 || name[0] !== "c" || name[1] !== "_") return null;
  const hx = name.slice(2);
  if (hx.length !== 6) return null;
  const n = parseInt(hx, 16);
  if (Number.isNaN(n)) return null;
  return new THREE.Color(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255);
}

function materialForColor(col) {
  const r = col.r;
  const g = col.g;
  const b = col.b;
  const neutral =
    Math.abs(r - g) < 0.05 && Math.abs(g - b) < 0.05 && Math.abs(r - b) < 0.05;
  const silver = neutral && r > 0.55;
  const gold = r > 0.8 && g > 0.65 && b < 0.35;
  if (gold) {
    return new THREE.MeshStandardMaterial({
      color: col,
      roughness: 0.26,
      metalness: 1,
      vertexColors: false,
    });
  }
  if (silver) {
    return new THREE.MeshStandardMaterial({
      color: col,
      roughness: 0.28,
      metalness: 0.9,
      vertexColors: false,
    });
  }
  const dark = colorLuma(col) < 0.2;
  return new THREE.MeshPhysicalMaterial({
    color: col,
    roughness: dark ? 0.45 : 0.38,
    metalness: 0.05,
    clearcoat: dark ? 0 : 0.3,
    clearcoatRoughness: 0.4,
    vertexColors: false,
  });
}

function convertGltfMaterials(root) {
  root.traverse((obj) => {
    if (!obj.isMesh) return;
    const named = parseNodeColor(obj.name) || parseNodeColor(obj.parent && obj.parent.name);
    let col = named ? named.clone() : null;
    if (!col && obj.geometry && obj.geometry.getAttribute("color")) {
      const c = obj.geometry.getAttribute("color");
      col = new THREE.Color(c.getX(0), c.getY(0), c.getZ(0));
    }
    if (!col && obj.material && obj.material.color) col = obj.material.color.clone();
    if (!col) col = new THREE.Color(0.5, 0.5, 0.5);
    const next = materialForColor(col);
    if (obj.material && obj.material.map) next.map = obj.material.map;
    if (Array.isArray(obj.material)) {
      obj.material.forEach((m) => m && m.dispose && m.dispose());
    } else if (obj.material && obj.material.dispose) {
      obj.material.dispose();
    }
    obj.material = next;
    obj.castShadow = false;
    obj.receiveShadow = false;
  });
}

function hideTinyMeshes(root, minTris) {
  root.traverse((obj) => {
    if (!obj.isMesh || !obj.geometry) return;
    const g = obj.geometry;
    const tris = g.index ? g.index.count / 3 : g.getAttribute("position").count / 3;
    if (tris < minTris) obj.visible = false;
  });
}

function geometryIslands(geometry) {
  const pos = geometry.getAttribute("position");
  const idxAttr = geometry.index;
  if (!pos || !idxAttr) return [];
  const n = pos.count;
  const parent = new Int32Array(n);
  for (let i = 0; i < n; i++) parent[i] = i;
  const find = (a) => {
    let x = a;
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];
      x = parent[x];
    }
    return x;
  };
  const unite = (a, b) => {
    const ra = find(a);
    const rb = find(b);
    if (ra !== rb) parent[rb] = ra;
  };
  const idx = idxAttr.array;
  for (let i = 0; i < idx.length; i += 3) {
    unite(idx[i], idx[i + 1]);
    unite(idx[i + 1], idx[i + 2]);
  }
  const groups = new Map();
  const v = new THREE.Vector3();
  for (let i = 0; i < n; i++) {
    const r = find(i);
    let g = groups.get(r);
    if (!g) {
      g = { min: new THREE.Vector3(Infinity, Infinity, Infinity), max: new THREE.Vector3(-Infinity, -Infinity, -Infinity), count: 0 };
      groups.set(r, g);
    }
    v.fromBufferAttribute(pos, i);
    g.min.min(v);
    g.max.max(v);
    g.count++;
  }
  const out = [];
  groups.forEach((g) => {
    const size = new THREE.Vector3().subVectors(g.max, g.min);
    const center = new THREE.Vector3().addVectors(g.min, g.max).multiplyScalar(0.5);
    out.push({ size, center, min: g.min, max: g.max, count: g.count });
  });
  return out;
}

function isFpcSized(size) {
  const dims = [size.x, size.y, size.z].sort((a, b) => a - b);
  const wide = Math.max(size.x, size.y, size.z);
  return wide >= 1.4 && wide <= 2.4 && dims[0] <= 0.55 && dims[1] >= 0.2 && dims[1] <= 0.7;
}

function colorLuma(c) {
  return 0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b;
}

function isDarkish(c) {
  return c.r < 0.35 && c.g < 0.35 && c.b < 0.35;
}

function isCreamFpc(c) {
  return c.r > 0.7 && c.g > 0.7 && c.b > 0.55 && c.b < 0.85;
}

/*
  Pi 5 CAM/DISP FPC: CAD colours nylon housings cream (node c_e8e8ba) with brown
  latch bodies (c_23160f). Search FPC-sized islands (1.5-2.2 x 0.3-0.5 cm) on
  cream/dark meshes; pick nearest the micro-HDMI / USB-C short edge.
  Chosen housing: c_e8e8ba island near model cm (5.52, 0.85, 0.34) before recenter.
*/
function findPiCamConnector(piRoot) {
  const boardBox = new THREE.Box3().setFromObject(piRoot);
  const boardCenter = boardBox.getCenter(new THREE.Vector3());
  const hdmiEdge = boardBox.max.x;

  const candidates = [];
  piRoot.updateMatrixWorld(true);
  piRoot.traverse((obj) => {
    if (!obj.isMesh || !obj.geometry || !obj.visible) return;
    const col = parseNodeColor(obj.name) || parseNodeColor(obj.parent && obj.parent.name);
    if (!col) return;
    const cream = isCreamFpc(col);
    const dark = isDarkish(col);
    if (!cream && !dark) return;
    const pos = obj.geometry.getAttribute("position");
    if (!pos) return;
    if (!cream && pos.count > 4000) return;
    if (pos.count > 16000) return;
    const islands = geometryIslands(obj.geometry);
    for (let i = 0; i < islands.length; i++) {
      const isl = islands[i];
      if (isl.count < 24 || !isFpcSized(isl.size)) continue;
      const worldCenter = isl.center.clone().applyMatrix4(obj.matrixWorld);
      candidates.push({
        mesh: obj,
        center: worldCenter,
        score: Math.abs(worldCenter.x - hdmiEdge) + (cream ? 0 : 0.8),
      });
    }
  });

  if (!candidates.length) {
    const c = boardCenter.clone();
    c.x = hdmiEdge - 0.5;
    c.y = boardBox.max.y - 0.15;
    c.z = boardBox.min.z + 0.4;
    return { port: c, opening: new THREE.Vector3(0, 0, -1), latchAt: c.clone() };
  }

  candidates.sort((a, b) => a.score - b.score);
  const best = candidates[0];
  const port = best.center.clone();
  const edgeDists = [
    { d: Math.abs(best.center.x - boardBox.min.x), dir: new THREE.Vector3(-1, 0, 0) },
    { d: Math.abs(best.center.x - boardBox.max.x), dir: new THREE.Vector3(1, 0, 0) },
    { d: Math.abs(best.center.z - boardBox.min.z), dir: new THREE.Vector3(0, 0, -1) },
    { d: Math.abs(best.center.z - boardBox.max.z), dir: new THREE.Vector3(0, 0, 1) },
  ];
  edgeDists.sort((a, b) => a.d - b.d);
  const outward = edgeDists[0].dir.clone();
  port.addScaledVector(outward, -0.12);
  port.y = Math.max(port.y, best.center.y);
  return { port, opening: outward, latchAt: best.center.clone(), candidate: best };
}

function findCameraConnector(camRoot) {
  const boardBox = new THREE.Box3().setFromObject(camRoot);
  let best = null;
  camRoot.updateMatrixWorld(true);
  camRoot.traverse((obj) => {
    if (!obj.isMesh || !obj.geometry || !obj.visible) return;
    const col = parseNodeColor(obj.name) || parseNodeColor(obj.parent && obj.parent.name);
    if (!col || !isDarkish(col)) return;
    const pos = obj.geometry.getAttribute("position");
    if (!pos || pos.count > 20000) return;
    // prefer whole-mesh AABB for compact FFC housings (node c_232323)
    if (!obj.geometry.boundingBox) obj.geometry.computeBoundingBox();
    const localBox = obj.geometry.boundingBox;
    if (!localBox) return;
    const size = localBox.getSize(new THREE.Vector3());
    const dims = [size.x, size.y, size.z].sort((a, b) => a - b);
    if (dims[0] > 0.25 || dims[2] < 0.45 || dims[2] > 1.3) return;
    const worldCenter = localBox.getCenter(new THREE.Vector3()).applyMatrix4(obj.matrixWorld);
    const score = Math.abs(worldCenter.x - boardBox.min.x) + dims[0];
    if (!best || score < best.score) {
      best = { center: worldCenter, size, mesh: obj, score };
    }
  });

  if (!best) {
    // c_232323 fallback toward -X edge of module
    const c = boardBox.getCenter(new THREE.Vector3());
    c.x = boardBox.min.x + 0.15;
    return { port: c, opening: new THREE.Vector3(-1, 0, 0) };
  }

  const port = best.center.clone();
  const opening = new THREE.Vector3(-1, 0, 0);
  // cable exits the low-X edge of Camera Module 3 in this glTF
  if (Math.abs(best.center.x - boardBox.min.x) < Math.abs(best.center.x - boardBox.max.x)) {
    opening.set(-1, 0, 0);
  } else {
    opening.set(1, 0, 0);
  }
  port.addScaledVector(opening, -0.08);
  return { port, opening, candidate: best };
}

function prepareModel(scene, phone) {
  const wrap = new THREE.Group();
  const model = scene;
  model.rotation.x = -Math.PI / 2;
  wrap.add(model);
  wrap.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(wrap);
  const center = box.getCenter(new THREE.Vector3());
  model.position.sub(center);
  convertGltfMaterials(wrap);
  if (phone) hideTinyMeshes(wrap, 40);
  wrap.updateMatrixWorld(true);
  return wrap;
}

function makeScreenTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 320;
  const g = c.getContext("2d");
  g.fillStyle = "#111";
  g.fillRect(0, 0, c.width, c.height);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return { canvas: c, ctx: g, texture: tex, images: [], ready: 0 };
}

function loadPhotos(screen) {
  PHOTOS.forEach((src) => {
    const img = new Image();
    img.decoding = "async";
    img.onload = () => {
      screen.images.push(img);
      screen.ready++;
    };
    img.onerror = () => {
      screen.ready++;
    };
    img.src = src;
  });
}

function drawScreenFrame(screen, progress) {
  const { canvas: c, ctx: g, images, texture } = screen;
  const w = c.width;
  const h = c.height;
  g.fillStyle = "#0d0d0d";
  g.fillRect(0, 0, w, h);
  if (!images.length) {
    texture.needsUpdate = true;
    return;
  }
  const idx = Math.min(images.length - 1, Math.floor(progress * images.length * 0.999));
  const img = images[idx];
  const local = (progress * images.length) % 1;
  const block = Math.max(1, Math.floor(lerp(24, 1, smoothstep(0.15, 1, local))));
  const reveal = smoothstep(0, 0.85, local);

  const iw = img.naturalWidth || img.width;
  const ih = img.naturalHeight || img.height;
  const scale = Math.max(w / iw, h / ih);
  const dw = iw * scale;
  const dh = ih * scale;
  const ox = (w - dw) / 2;
  const oy = (h - dh) / 2;

  const tmp = document.createElement("canvas");
  tmp.width = w;
  tmp.height = h;
  const tg = tmp.getContext("2d");
  tg.drawImage(img, ox, oy, dw, dh);

  const visibleH = Math.floor(h * reveal);
  for (let y = 0; y < visibleH; y += block) {
    const sliceH = Math.min(block, visibleH - y);
    const jitter = block > 2 ? ((y * 17) % block) - block / 2 : 0;
    const srcY = clamp(Math.floor(y + jitter * (1 - local)), 0, h - 1);
    g.drawImage(tmp, 0, srcY, w, sliceH, 0, y, w, sliceH);
  }
  if (reveal < 1) {
    g.fillStyle = "rgba(243,154,46,0.65)";
    g.fillRect(0, visibleH - 2, w, 2);
  }
  g.fillStyle = "rgba(0,0,0,0.18)";
  for (let y = 0; y < visibleH; y += 3) g.fillRect(0, y, w, 1);
  texture.needsUpdate = true;
}

const _rp = new THREE.Vector3();
const _rt = new THREE.Vector3();
const _rs = new THREE.Vector3();
const _ru = new THREE.Vector3();
const _rc = new THREE.Vector3();
const _rWorldUp = new THREE.Vector3(0, 1, 0);

// Flat strip, world-up side vector, no twist. Ends stay flat for connector seating.
function writeRibbonGeometry(geo, curve, width, thickness, segments, wave) {
  const half = width / 2;
  const halfT = thickness / 2;
  const pos = geo.getAttribute("position");
  const norm = geo.getAttribute("normal");

  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    curve.getPointAt(u, _rp);
    curve.getTangentAt(u, _rt).normalize();
    _rs.crossVectors(_rt, _rWorldUp);
    if (_rs.lengthSq() < 1e-8) _rs.set(1, 0, 0);
    else _rs.normalize();
    _ru.crossVectors(_rs, _rt).normalize();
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
  const c = document.createElement("canvas");
  c.width = 64;
  c.height = 256;
  const g = c.getContext("2d");
  const grad = g.createLinearGradient(0, 0, 64, 0);
  grad.addColorStop(0, "#f0d2a8");
  grad.addColorStop(0.5, "#d9a05b");
  grad.addColorStop(1, "#c47830");
  g.fillStyle = grad;
  g.fillRect(0, 0, 64, 256);
  g.fillStyle = "#a86828";
  for (let i = 0; i < 16; i++) {
    g.fillRect(4 + (i % 2) * 28, 8 + i * 14, 20, 4);
  }
  g.fillStyle = "#2a2a2a";
  g.fillRect(0, 0, 64, 10);
  g.fillRect(0, 246, 64, 10);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = THREE.ClampToEdgeWrapping;
  tex.wrapT = THREE.ClampToEdgeWrapping;
  return new THREE.MeshStandardMaterial({
    map: tex,
    color: 0xffffff,
    roughness: 0.5,
    metalness: 0.04,
    side: THREE.DoubleSide,
  });
}

function buildDisplay(screen) {
  const g = new THREE.Group();
  g.name = "display";
  const bezel = new THREE.MeshStandardMaterial({ color: 0x0a0a0a, roughness: 0.6, metalness: 0.15 });
  const stand = new THREE.MeshStandardMaterial({ color: 0x1a1a1a, roughness: 0.5, metalness: 0.2 });

  const frame = new THREE.Mesh(new THREE.BoxGeometry(70 * MM, 48 * MM, 3 * MM), bezel);
  g.add(frame);

  const panel = new THREE.Mesh(
    new THREE.PlaneGeometry(62 * MM, 40 * MM),
    new THREE.MeshStandardMaterial({
      map: screen.texture,
      roughness: 0.3,
      metalness: 0.02,
      emissive: new THREE.Color(0xffffff),
      emissiveMap: screen.texture,
      emissiveIntensity: 0.55,
    })
  );
  panel.position.z = 1.6 * MM;
  g.add(panel);

  const neck = new THREE.Mesh(new THREE.BoxGeometry(8 * MM, 18 * MM, 4 * MM), stand);
  neck.position.y = -33 * MM;
  g.add(neck);
  const base = new THREE.Mesh(new THREE.BoxGeometry(36 * MM, 3 * MM, 18 * MM), stand);
  base.position.y = -43 * MM;
  g.add(base);

  g.userData.panelMat = panel.material;
  // Local bounds of the screen (frame, neck and base), in metres before scale.
  g.userData.localBox = new THREE.Box3(
    new THREE.Vector3(-0.35, -0.445, -0.09),
    new THREE.Vector3(0.35, 0.24, 0.09)
  );
  return g;
}

function makeEnvMap(renderer) {
  try {
    const pmrem = new THREE.PMREMGenerator(renderer);
    const envScene = new THREE.Scene();
    const top = new THREE.Mesh(
      new THREE.SphereGeometry(4, 24, 16),
      new THREE.MeshBasicMaterial({ color: 0xe8eef4, side: THREE.BackSide })
    );
    envScene.add(top);
    envScene.add(new THREE.AmbientLight(0xffffff, 0.8));
    const warm = new THREE.Mesh(
      new THREE.SphereGeometry(0.6, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0xf39a2e })
    );
    warm.position.set(2.2, 1.4, -1.5);
    envScene.add(warm);
    const cool = new THREE.Mesh(
      new THREE.SphereGeometry(0.9, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0xd8efe2 })
    );
    cool.position.set(-2.0, -0.8, 1.8);
    envScene.add(cool);
    const rt = pmrem.fromScene(envScene, 0.04, 0.1, 8);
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
  const captionEl = document.getElementById("hero-caption");
  const labelEl = document.getElementById("hero-label");
  const railFill = document.getElementById("hero-rail-fill");
  const track = hero.querySelector(".hero-track");
  const stage = hero.querySelector(".hero-stage");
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

  const phone = matchMedia("(max-width: 700px)").matches;
  const detail = !phone;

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
  renderer.toneMappingExposure = 1.1;
  const maxDpr = phone ? 1.25 : 1.5;

  const scene = new THREE.Scene();
  const envTex = makeEnvMap(renderer);
  if (envTex) scene.environment = envTex;

  const camera = new THREE.PerspectiveCamera(35, 1, 0.5, 400);
  camera.position.set(12, 16, 32);

  scene.add(new THREE.AmbientLight(0xffffff, 0.28));
  const key = new THREE.DirectionalLight(0xfff2e4, 1.55);
  key.position.set(40, 60, 50);
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xe8f0ff, 0.55);
  fill.position.set(-30, 25, 40);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0x7cc7a4, 0.9);
  rim.position.set(-45, 18, -35);
  scene.add(rim);

  const root = new THREE.Group();
  scene.add(root);

  const screen = makeScreenTexture();
  loadPhotos(screen);
  const display = buildDisplay(screen);
  display.scale.setScalar(0.001);
  display.visible = false;
  root.add(display);

  let pi = null;
  let camMod = null;
  let ribbon = null;
  let ribbonGeo = null;
  let ribbonCurve = null;
  let ribbonIndexCount = 0;
  let latch = null;
  let lensRing = null;
  const pulses = [];
  let built = false;
  let loadFailed = false;

  const piRest = new THREE.Vector3(0, 0, 0);
  const camRest = new THREE.Vector3(0.15, 0.55, 8.6);
  const camHover = new THREE.Vector3(1.0, 2.2, 14.5);
  const dispRest = new THREE.Vector3(-9.2, 1.0, 1.2);
  const dispStart = new THREE.Vector3(-11.7, 2.2, 2.7);
  display.position.copy(dispRest);

  const ribbonSegs = detail ? 64 : 32;

  function localPort(obj, worldPoint) {
    return obj.worldToLocal(worldPoint.clone());
  }

  function ribbonEndpoints() {
    const a = camMod.localToWorld(camMod.userData.port.clone());
    const b = pi.localToWorld(pi.userData.camPort.clone());
    root.worldToLocal(a);
    root.worldToLocal(b);
    // Gentle S-curve, with both ends kept at connector height.
    const delta = b.clone().sub(a);
    const len = Math.max(1, delta.length());
    const side = new THREE.Vector3().crossVectors(delta, new THREE.Vector3(0, 1, 0));
    if (side.lengthSq() < 1e-6) side.set(1, 0, 0);
    side.normalize().multiplyScalar(len * 0.08);
    const lift = Math.min(0.28, len * 0.04);
    const baseY = Math.max(a.y, b.y);
    const mid1 = a
      .clone()
      .lerp(b, 0.28)
      .add(new THREE.Vector3(0, lift, 0))
      .add(side);
    const mid2 = a
      .clone()
      .lerp(b, 0.72)
      .add(new THREE.Vector3(0, lift * 0.7, 0))
      .sub(side.clone().multiplyScalar(0.6));
    mid1.y = Math.max(mid1.y, baseY + 0.04);
    mid2.y = Math.max(mid2.y, baseY + 0.03);
    // Push both ends a little into the connector housings so they seat cleanly.
    const aSeat = a.clone().add(a.clone().sub(mid1).normalize().multiplyScalar(0.14));
    const bSeat = b.clone().add(b.clone().sub(mid2).normalize().multiplyScalar(0.14));
    return new THREE.CatmullRomCurve3([aSeat, mid1, mid2, bSeat], false, "catmullrom", 0.25);
  }

  const ribbonWave = { amp: 0, phase: 0 };
  function updateRibbonGeometry() {
    if (!ribbonGeo || !ribbon) return;
    ribbonCurve = ribbonEndpoints();
    // Move the existing points in place. No new geometry, no garbage every frame.
    writeRibbonGeometry(ribbonGeo, ribbonCurve, RIBBON_W, RIBBON_T, ribbonSegs, ribbonWave);
    ribbon.userData.localBox = ribbonGeo.boundingBox;
    ribbonIndexCount = ribbonGeo.index.count;
  }

  function attachModels(piGltf, camGltf) {
    pi = prepareModel(piGltf.scene, phone);
    pi.name = "pi";
    camMod = prepareModel(camGltf.scene, phone);
    camMod.name = "camera";
    root.add(pi, camMod);
    root.updateMatrixWorld(true);
    // Cache local bounds once; the per-frame framing pass reuses them.
    pi.userData.localBox = new THREE.Box3().setFromObject(pi);
    camMod.userData.localBox = new THREE.Box3().setFromObject(camMod);

    const piConn = findPiCamConnector(pi);
    const camConn = findCameraConnector(camMod);
    pi.userData.camPort = localPort(pi, piConn.port);
    camMod.userData.port = localPort(camMod, camConn.port);
    pi.userData.opening = piConn.opening.clone();
    camMod.userData.opening = camConn.opening.clone();

    // thin latch bar (added after phone decimation so it stays visible)
    latch = new THREE.Mesh(
      new THREE.BoxGeometry(1.7, 0.07, 0.32),
      new THREE.MeshStandardMaterial({ color: 0x1a1a1a, roughness: 0.5, metalness: 0.1 })
    );
    const latchWorld = (piConn.latchAt || piConn.port).clone();
    latchWorld.y += 0.14;
    latchWorld.addScaledVector(piConn.opening, 0.02);
    latch.position.copy(localPort(pi, latchWorld));
    pi.add(latch);
    pi.userData.lock = latch;
    latch.userData.openPos = latch.position.clone();

    // lens ring pulse: small dark metal barrel near module center (skip huge meshes)
    let ring = null;
    let ringScore = Infinity;
    const camBox = new THREE.Box3().setFromObject(camMod);
    const camCenter = camBox.getCenter(new THREE.Vector3());
    camMod.traverse((obj) => {
      if (!obj.isMesh || !obj.geometry) return;
      const col = parseNodeColor(obj.name);
      if (!col || colorLuma(col) > 0.55) return;
      const pos = obj.geometry.getAttribute("position");
      if (!pos || pos.count > 8000) return;
      const box = new THREE.Box3().setFromObject(obj);
      const size = box.getSize(new THREE.Vector3());
      const center = box.getCenter(new THREE.Vector3());
      if (Math.max(size.x, size.y, size.z) > 1.6) return;
      const score = center.distanceTo(camCenter) + (isDarkish(col) ? 0 : 0.5);
      if (score < ringScore) {
        ringScore = score;
        ring = obj;
      }
    });
    if (ring) {
      lensRing = ring;
      lensRing.material.emissive = new THREE.Color(0x000000);
      lensRing.userData.baseEmissive = 0;
    }

    // Rest camera faces board connector (+Z); ~9 cm cable run in scene units.
    camRest.set(0.15, 0.55, 8.6);
    camHover.set(1.0, 2.2, 14.5);

    ribbonCurve = ribbonEndpoints();
    ribbonGeo = makeRibbonGeometry(ribbonCurve, RIBBON_W, RIBBON_T, ribbonSegs, ribbonWave);
    ribbon = new THREE.Mesh(ribbonGeo, makeRibbonMaterial());
    ribbon.frustumCulled = false;
    ribbon.userData.localBox = ribbonGeo.boundingBox;
    root.add(ribbon);
    ribbonIndexCount = ribbonGeo.index.count;
    ribbonGeo.setDrawRange(0, 0);

    const pulseMat = new THREE.MeshStandardMaterial({
      color: 0x7cc7a4,
      emissive: 0x7cc7a4,
      emissiveIntensity: 1.2,
      roughness: 0.4,
      metalness: 0.1,
    });
    for (let i = 0; i < 5; i++) {
      const m = new THREE.Mesh(new THREE.SphereGeometry(1.2 * MM, 8, 8), pulseMat);
      m.visible = false;
      root.add(m);
      pulses.push(m);
    }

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
  let lastCaption = -1;
  let lastScreenP = -1;
  let lastHead = -1;
  let idleT = 0;

  let qualityScale = 1;
  function setSize() {
    const w = stage.clientWidth || window.innerWidth;
    const h = stage.clientHeight || window.innerHeight;
    const baseDpr = Math.min(window.devicePixelRatio || 1, maxDpr);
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
  const _tmpBox = new THREE.Box3();
  const _tmpCenter = new THREE.Vector3();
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
    let radius = Math.max(0.4, _sphere.radius);

    if (p >= 0.52 && display.visible && display.scale.x > 0.15) {
      _tmpBox.makeEmpty();
      expandWorldBox(_tmpBox, pi, pi.userData.localBox);
      expandWorldBox(_tmpBox, display, display.userData.localBox);
      expandWorldBox(_tmpBox, camMod, camMod.userData.localBox);
      _tmpBox.getBoundingSphere(_sphere);
      _tmpBox.getCenter(_center);
      radius = Math.max(0.4, _sphere.radius);
      _box.copy(_tmpBox);
      if (p >= 0.75) {
        display.userData.localBox.getCenter(_tmpCenter).applyMatrix4(display.matrixWorld);
        _center.lerp(_tmpCenter, 0.45);
        radius *= 0.9;
      }
    }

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
    // Full-bleed while the headline is hidden; shrink to the free area as it fades in.
    ax0 = lerp(0.06, ax0, headFade);
    ax1 = lerp(0.94, ax1, headFade);
    ay0 = lerp(0.1, ay0, headFade);
    ay1 = lerp(0.9, ay1, headFade);
    // Zoom: a larger allowed rect means the subject is framed bigger (crop = zoom in).
    const zc = (ax0 + ax1) * 0.5;
    const zr = (ay0 + ay1) * 0.5;
    const zk = zoomAt(p);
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

  function setCaption(i) {
    if (i === lastCaption || !captionEl) return;
    lastCaption = i;
    captionEl.classList.remove("is-on");
    window.setTimeout(() => {
      captionEl.textContent = CAPTIONS[i] || "";
      captionEl.classList.add("is-on");
    }, 120);
  }

  function applyScroll(p, dt) {
    if (!built) return;
    idleT += dt;
    const floatY = scrolling ? 0 : Math.sin(idleT * 1.2) * 0.06;

    // p0-0.28 swirl-in
    const a = phaseLocal(p, 0, 0.28);
    const ea = a * a * a * (a * (a * 6 - 15) + 10);

    const piStart = spiralPos(0, 3.2, 2.2, 1.35, -1);
    const camStart = spiralPos(0, 3.6, 2.6, 1.55, 1);
    pi.position.lerpVectors(piStart, piRest, ea);
    // Soft helical flow: the two parts circle each other once before settling.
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
      lerp(Math.PI * 0.7, 0, ea),
      lerp(-Math.PI * 0.9, 0.15, ea),
      lerp(0.5, 0, ea)
    );
    camMod.rotation.set(
      lerp(-1.4, 0, ea),
      lerp(Math.PI * 1.2, -Math.PI / 2, ea),
      lerp(0.7, 0, ea)
    );
    const scaleA = lerp(0.6, 1, ea);
    pi.scale.setScalar(scaleA);
    camMod.scale.setScalar(scaleA);

    // p0.28-0.52 cable draw + seat
    const b = phaseLocal(p, 0.28, 0.52);
    const eb = smoothstep(0, 1, b);
    if (p >= 0.28) {
      camMod.position.lerpVectors(camHover, camRest, eb);
      camMod.position.y += floatY * 0.8;
      camMod.rotation.x = 0;
      camMod.rotation.y = -Math.PI / 2;
      camMod.rotation.z = 0;
    } else {
      camMod.position.y += floatY * 0.8;
    }

    if (latch) {
      const flip = smoothstep(0.55, 1, eb);
      latch.rotation.x = lerp(0.9, 0, flip);
      latch.position.y = latch.userData.openPos.y - flip * 0.06;
      latch.position.z = latch.userData.openPos.z + flip * 0.08;
    }

    // p0.52-0.76 pulse, data, face board, display
    const c = phaseLocal(p, 0.52, 0.76);
    const ec = smoothstep(0, 1, c);
    if (lensRing && lensRing.material) {
      const pulse = Math.sin(smoothstep(0.05, 0.45, c) * Math.PI);
      lensRing.material.emissive.setRGB(pulse * 0.49, pulse * 0.78, pulse * 0.64);
      lensRing.material.emissiveIntensity = lerp(0, 1.4, pulse);
      const s = 1 + pulse * 0.08;
      lensRing.scale.set(s, s, s);
    }

    if (c > 0) {
      pi.rotation.y = lerp(0.15, 0.05, ec);
      pi.rotation.z = 0;
      camMod.rotation.x = 0;
      camMod.rotation.y = lerp(-Math.PI / 2, -Math.PI / 2 + 0.25, ec);
    }

    if (c > 0.02) {
      display.visible = true;
      const ds = lerp(0.001, 1, smoothstep(0.04, 0.5, c));
      display.scale.setScalar(ds);
      display.position.lerpVectors(dispStart, dispRest, smoothstep(0.05, 0.85, c));
      display.position.y += floatY * 0.5;
      display.rotation.y = lerp(-0.4, 0.18, ec);
    } else {
      display.visible = false;
      display.scale.setScalar(0.001);
    }

    // p0.76-1 decode + 180deg orbit
    const d = phaseLocal(p, 0.76, 1);
    const ed = smoothstep(0, 1, d);
    if (d > 0 && Math.abs(d - lastScreenP) > 0.008) {
      lastScreenP = d;
      drawScreenFrame(screen, d);
    }

    root.rotation.x = lerp(0.9, 0.55, smoothstep(0.5, 0.76, p));
    if (scene.environmentRotation) scene.environmentRotation.y = p * 1.6;
    key.position.x = 40 - p * 70;
    root.rotation.y = lerp(0, Math.PI, ed);
    root.position.y = floatY * (1 - ed * 0.5);

    // Refresh world matrices FIRST, so the ribbon uses this frame's positions.
    root.updateMatrixWorld(true);

    // Cable: same mesh, points moved in place. Ripple ends before the cable seats.
    ribbonWave.amp = 0.12 * (1 - smoothstep(0.4, 1, eb));
    ribbonWave.phase = p * 24;
    if (p >= 0.28 && p <= 0.78) updateRibbonGeometry();
    const drawCount = Math.floor(ribbonIndexCount * (p < 0.28 ? 0 : eb));
    ribbon.geometry.setDrawRange(0, drawCount);

    // Headline fades in once the display is up.
    headFade = smoothstep(0.8, 0.96, p);
    if (Math.abs(headFade - lastHead) > 0.01) {
      lastHead = headFade;
      hero.style.setProperty("--hh", headFade.toFixed(3));
      hero.classList.toggle("is-head", headFade > 0.6);
    }

    camMod.visible = true;
    pi.visible = true;
    const subjects = [pi, camMod];
    if (eb > 0.15 && p < 0.58 && ribbon) subjects.push(ribbon);
    if (display.visible && display.scale.x > 0.15) subjects.push(display);
    frameSubjects(subjects, p, ea, ed, floatY);
    camera.updateMatrixWorld(true);
    camera.matrixWorldInverse.copy(camera.matrixWorld).invert();

    const showPulses = c > 0.12 && c < 0.95 && ribbonCurve;
    for (let i = 0; i < pulses.length; i++) {
      const m = pulses[i];
      if (!showPulses) {
        m.visible = false;
        continue;
      }
      const u = (c * 1.6 + i / pulses.length) % 1;
      m.position.copy(ribbonCurve.getPointAt(u));
      m.visible = true;
      m.scale.setScalar(0.8 + 0.4 * Math.sin((u + idleT) * 8));
    }

    if (labelEl) {
      if (b > 0.2 && b < 1.02 && p < 0.56 && ribbonCurve) {
        labelEl.classList.add("is-on");
        const mid = ribbonCurve.getPointAt(0.5).clone();
        root.localToWorld(mid);
        mid.project(camera);
        const sx = (mid.x * 0.5 + 0.5) * stage.clientWidth;
        const sy = (-mid.y * 0.5 + 0.5) * stage.clientHeight;
        labelEl.style.left = `${clamp(sx, 12, stage.clientWidth - 100)}px`;
        labelEl.style.top = `${clamp(sy, 12, stage.clientHeight - 24)}px`;
      } else {
        labelEl.classList.remove("is-on");
      }
      const txt = b > 0.86 ? "Click" : "Camera cable";
      if (labelEl.textContent !== txt) labelEl.textContent = txt;
    }

    if (railFill) railFill.style.height = `${(p * 100).toFixed(1)}%`;
    const capIdx = p < 0.28 ? 0 : p < 0.52 ? 1 : p < 0.76 ? 2 : 3;
    setCaption(capIdx);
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
    setLoadProgress(0.02);
    const loader = new GLTFLoader();
    let piDone = 0;
    let camDone = 0;
    const bump = () => setLoadProgress(0.05 + 0.9 * ((piDone + camDone) * 0.5));

    const loadOne = (url, onFrac) =>
      new Promise((resolve, reject) => {
        loader.load(
          url,
          resolve,
          (e) => {
            if (e && e.total) onFrac(e.loaded / e.total);
            else onFrac(0.5);
            bump();
          },
          reject
        );
      });

    const timeout = new Promise((_, reject) => {
      window.setTimeout(() => reject(new Error("timeout")), 60000);
    });

    const loadBoth = () =>
      Promise.all([
        loadOne("models/pi5.glb", (f) => {
          piDone = f;
          bump();
        }),
        loadOne("models/camera.glb", (f) => {
          camDone = f;
          bump();
        }),
      ]);

    Promise.race([loadBoth().catch(() => loadBoth()), timeout])
      .then(([piGltf, camGltf]) => {
        setLoadProgress(1);
        try {
          attachModels(piGltf, camGltf);
          mountLive();
        } catch (_) {
          loadFailed = true;
          goStatic(hero);
        }
      })
      .catch((_) => {
        loadFailed = true;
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
