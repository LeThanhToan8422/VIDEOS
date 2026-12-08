import * as THREE from 'three';
import { drawCharacter } from './characters/rig.js';
import { CAST } from './characters/cast.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const W = 1080, H = 1920;
const TL = await (await fetch('/build/timeline.json')).json();

// ---------- utils ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, u) => a + (b - a) * u;
const sm = u => { u = clamp(u); return u * u * (3 - 2 * u); };
const rng = (s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; })(7);

const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false);
renderer.setPixelRatio(1);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(50, W / H, 0.1, 3000);

const composer = new EffectComposer(renderer);
composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, cam));
const gtao = new GTAOPass(scene, cam, W, H); gtao.output = GTAOPass.OUTPUT.Default;
gtao.updateGtaoMaterial({ radius: 0.9, distanceExponent: 1.5, thickness: 1.5, scale: 1.1, samples: 12 });
gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 12 });
composer.addPass(gtao);
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.25, 0.55, 0.97); composer.addPass(bloom);
const bokeh = new BokehPass(scene, cam, { focus: 8, aperture: 0.0004, maxblur: 0.012 }); composer.addPass(bokeh);
composer.addPass(new OutputPass());
const grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, time: { value: 0 }, sat: { value: 1.18 }, con: { value: 1.08 }, vig: { value: 0.42 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float time,sat,con,vig; varying vec2 vUv;
  float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  void main(){ vec3 c=texture2D(tDiffuse,vUv).rgb; float l=dot(c,vec3(.299,.587,.114));
    c=mix(vec3(l),c,sat); c=(c-.5)*con+.5;
    c+=vec3(-.012,.004,.02)*(1.-l)+vec3(.03,.012,-.02)*l*.6;
    float d=distance(vUv,vec2(.5)); c*=1.-vig*smoothstep(.35,.95,d);
    c+=(h(vUv*vec2(1080.,1920.)+time)-.5)*.022;
    gl_FragColor=vec4(c,1.); }` });
composer.addPass(grade);
const dustTex = canvasTex(64, 64, (x, w, h) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const DUST_N = 220, dustBase = [];
const dustGeo = new THREE.BufferGeometry(); dustGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(DUST_N * 3), 3));
for (let i = 0; i < DUST_N; i++) dustBase.push([(rng() - .5) * 16, (rng() - .5) * 20, -2 - rng() * 22, rng() * 6.28]);
const dust = new THREE.Points(dustGeo, new THREE.PointsMaterial({ map: dustTex, size: 0.14, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending, color: 0xfff0d0 }));
dust.frustumCulled = false; scene.add(dust);
function updateDust(t) {
  const p = dustGeo.attributes.position, fw = new THREE.Vector3(); cam.getWorldDirection(fw);
  const rt = new THREE.Vector3().crossVectors(fw, cam.up).normalize(), up = new THREE.Vector3().crossVectors(rt, fw);
  for (let i = 0; i < DUST_N; i++) {
    const b = dustBase[i], d = -b[2];
    const x = b[0] + Math.sin(t * 0.4 + b[3]) * 0.6, y = b[1] + Math.sin(t * 0.3 + b[3] * 2) * 0.5 - t * 0.12;
    const yy = ((y + 10) % 20 + 20) % 20 - 10;
    p.setXYZ(i, cam.position.x + rt.x * x + up.x * yy + fw.x * d, cam.position.y + rt.y * x + up.y * yy + fw.y * d, cam.position.z + rt.z * x + up.z * yy + fw.z * d);
  }
  p.needsUpdate = true;
}
const hemi = new THREE.HemisphereLight(0xcfe8ff, 0x8a6a4a, 1.0);
scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff0d0, 2.6);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 90 });
sun.shadow.bias = -0.0006;
scene.add(sun, sun.target);

const M = (color, o = {}) => new THREE.MeshStandardMaterial({ color, flatShading: true, roughness: 0.65, metalness: 0.1, ...o });
const B = (color, o = {}) => new THREE.MeshBasicMaterial({ color, ...o });
const mesh = (geo, mat, cast = true) => { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = true; return m; };
const box = (w, h, d, mat) => mesh(new THREE.BoxGeometry(w, h, d), mat);
// ---------- procedural textures ----------
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
const speck = (x, w, h, n, a) => { for (let i = 0; i < n; i++) { const g = rng() < 0.5 ? 0 : 255; x.fillStyle = `rgba(${g},${g},${g},${rng() * a})`; x.fillRect(rng() * w, rng() * h, 1, 1); } };
const BASE = {
  metal: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#c9d1db'; x.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { const g = rng() < .5 ? 255 : 60; x.fillStyle = `rgba(${g},${g},${g},${rng() * 0.035})`; x.fillRect(0, rng() * h, w, 1); } speck(x, w, h, 2500, .1); x.strokeStyle = 'rgba(40,50,60,.55)'; x.lineWidth = 3; x.strokeRect(2, 2, w - 4, h - 4); x.strokeStyle = 'rgba(255,255,255,.35)'; x.strokeRect(6, 6, w - 12, h - 12); }),
  concrete: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#b9b2a3'; x.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { const g = rng() < .5 ? 0 : 255; x.fillStyle = `rgba(${g},${g},${g},${rng() * 0.06})`; x.beginPath(); x.arc(rng() * w, rng() * h, 20 + rng() * 80, 0, 7); x.fill(); } speck(x, w, h, 4000, .12); x.strokeStyle = 'rgba(40,35,30,.25)'; x.lineWidth = 2; x.strokeRect(0, 0, w, h); }),
  corrugated: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#8c7a65'; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { const g = x.createLinearGradient(i * 32, 0, i * 32 + 32, 0); g.addColorStop(0, 'rgba(0,0,0,.28)'); g.addColorStop(.5, 'rgba(255,255,255,.14)'); g.addColorStop(1, 'rgba(0,0,0,.28)'); x.fillStyle = g; x.fillRect(i * 32, 0, 32, h); } speck(x, w, h, 3000, .12); for (let i = 0; i < 40; i++) { x.fillStyle = `rgba(110,55,20,${rng() * .15})`; x.fillRect(rng() * w, rng() * h, 4 + rng() * 20, 30 + rng() * 120); } }),
  wood: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#9a6a3c'; x.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(${rng() < .5 ? 40 : 230},${rng() < .5 ? 20 : 170},${rng() < .5 ? 10 : 110},${rng() * .13})`; x.fillRect(0, rng() * h, w, 1 + rng() * 3); } for (let i = 1; i < 6; i++) { x.fillStyle = 'rgba(30,15,5,.5)'; x.fillRect(0, i * h / 6, w, 2); } }),
  fabric: canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#eadfca'; x.fillRect(0, 0, w, h); speck(x, w, h, 1500, .08); }),
};
function TX(name, rx, ry) { const t = BASE[name].clone(); t.needsUpdate = true; t.repeat.set(rx, ry); return t; }
const texM = (name, rx, ry, color = 0xffffff, o = {}) => { const t = TX(name, rx, ry); return M(color, { map: t, bumpMap: t, bumpScale: 1.6, ...o }); };
const sets = {};
const mkSet = (name, x) => { const g = new THREE.Group(); g.position.set(x, 0, 0); scene.add(g); sets[name] = g; return g; };

// ---------- SKY SET ----------
const sky = mkSet('sky', 0);
{
  const geo = new THREE.SphereGeometry(1400, 24, 16);
  const col = [], p = geo.attributes.position, c1 = new THREE.Color(0x2f7fe0), c2 = new THREE.Color(0xbfe4ff);
  for (let i = 0; i < p.count; i++) { const k = clamp((p.getY(i) / 1400 + 0.15) * 1.6); const c = c2.clone().lerp(c1, k); col.push(c.r, c.g, c.b); }
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  const dome = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false }));
  sky.add(dome); sky.userData.dome = dome;
}
const glowTex = canvasTex(256, 256, (x, w, h) => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.25, 'rgba(255,240,200,.55)'); g.addColorStop(1, 'rgba(255,220,160,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const sunSprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xfff1c8, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false }));
sunSprite.position.set(700, 520, 520); sunSprite.scale.set(700, 700, 1); sky.add(sunSprite);
const clouds = [];
for (let i = 0; i < 46; i++) {
  const g = new THREE.Group();
  const n = 3 + Math.floor(rng() * 3);
  for (let k = 0; k < n; k++) {
    const s = mesh(new THREE.IcosahedronGeometry(3 + rng() * 4, 1), M(0xffffff, { emissive: 0x9bb8d8, emissiveIntensity: 0.35, roughness: 1 }), false);
    s.position.set((k - n / 2) * 5 + rng() * 2, rng() * 2, rng() * 4); s.scale.y = 0.6; g.add(s);
  }
  g.userData = { x0: rng() * 300 - 150, y: -30 + rng() * 90, z: -90 + rng() * 150, sp: 14 + rng() * 10 };
  if (Math.abs(g.userData.z) < 14 && Math.abs(g.userData.y) < 12) g.userData.y += 26;
  clouds.push(g); sky.add(g);
}
function buildPlane(kind) {
  const g = new THREE.Group();
  const body = M(0xe6ebf2, { metalness: 0.55, roughness: 0.32 });
  const fus = mesh(new THREE.CylinderGeometry(1.3, 1.3, 12, 14), body); fus.rotation.z = Math.PI / 2; g.add(fus);
  const nose = mesh(new THREE.SphereGeometry(1.3, 14, 10), body); nose.scale.set(1.9, 1, 1); nose.position.x = 6; g.add(nose);
  const tail = mesh(new THREE.ConeGeometry(1.3, 5, 14), body); tail.rotation.z = Math.PI / 2; tail.position.x = -8.5; g.add(tail);
  const stripe = mesh(new THREE.CylinderGeometry(1.32, 1.32, 11, 14, 1, true), M(0xd8323a)); stripe.rotation.z = Math.PI / 2; stripe.scale.set(0.12, 1, 1); stripe.position.y = -0.0; g.add(stripe);
  const wingM = M(0xc9d1dc, { metalness: 0.6 });
  for (const s of [-1, 1]) {
    const w = box(3.4, 0.16, 8.5, wingM); w.position.set(0.2, -0.7, s * 5); w.rotation.y = -s * 0.5; g.add(w);
    for (const zz of [2.7, 5.4]) { const e = mesh(new THREE.CylinderGeometry(0.42, 0.42, 2.3, 10), M(0x8a929e, { metalness: 0.7 })); e.rotation.z = Math.PI / 2; e.position.set(0.9 - zz * 0.25, -1.0, s * (zz + 0.2)); g.add(e); }
    const st = box(1.8, 0.12, 3.2, wingM); st.position.set(-8.5, 0.3, s * 1.9); st.rotation.y = -s * 0.4; g.add(st);
  }
  const fin = box(2.8, 3.4, 0.16, M(0xd8323a)); fin.position.set(-8.6, 2.1, 0); fin.rotation.z = 0.35; g.add(fin);
  const glassM = M(0x1d2b44, { emissive: 0x33507f, emissiveIntensity: 0.6 });
  for (let i = 0; i < 11; i++) for (const s of [-1, 1]) {
    let w;
    if (kind === 'sq') w = box(0.38, 0.38, 0.1, glassM);
    else { w = mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.1, 14), glassM); w.rotation.x = Math.PI / 2; }
    w.position.set(-4.6 + i * 0.95, 0.4, s * 1.24); w.castShadow = false; g.add(w);
  }
  const cock = box(0.9, 0.35, 1.5, M(0x1d2b44)); cock.position.set(6.4, 0.5, 0); g.add(cock);
  return g;
}
const planeSq = buildPlane('sq'), planeRd = buildPlane('rd');
sky.add(planeSq, planeRd);
// smoke trail on the falling plane
const smoke = [];
for (let i = 0; i < 26; i++) {
  const s = mesh(new THREE.IcosahedronGeometry(1, 1), M(0x2a2a2e, { roughness: 1, transparent: true, opacity: 0.8 }), false);
  planeSq.add(s); smoke.push(s);
}
// crack on fuselage (side)
const fusCrack = new THREE.Group();
{
  const pts = [[0, 0], [0.3, 0.2], [0.55, 0.05], [0.9, 0.35], [1.15, 0.2], [1.6, 0.6], [1.9, 0.5]];
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[i], b = pts[i + 1], len = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const s = box(len, 0.07, 0.05, B(0x050505)); s.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0); s.rotation.z = Math.atan2(b[1] - a[1], b[0] - a[0]); s.castShadow = false;
    fusCrack.add(s);
  }
  fusCrack.position.set(-1.0, 0.7, 1.31); planeSq.add(fusCrack);
}
const debris = [];
for (let i = 0; i < 16; i++) { const d = box(0.3 + rng() * 0.5, 0.05, 0.3 + rng() * 0.4, M(0xcdd3dc)); d.userData = { v: [(-1 - rng() * 5), (rng() - 0.3) * 4, (rng() - 0.5) * 6], r: [rng() * 8, rng() * 8] }; planeSq.add(d); debris.push(d); }

// ---------- PANEL SETS (window close-ups) ----------
function wallWithHole(kind, w, h) {
  const sh = new THREE.Shape(); sh.moveTo(-w / 2, -h / 2); sh.lineTo(w / 2, -h / 2); sh.lineTo(w / 2, h / 2); sh.lineTo(-w / 2, h / 2); sh.closePath();
  const hole = new THREE.Path();
  if (kind === 'sq') { const a = 1.5, b = 1.7; hole.moveTo(-a, -b); hole.lineTo(-a, b); hole.lineTo(a, b); hole.lineTo(a, -b); hole.closePath(); }
  else hole.absellipse(0, 0, 1.55, 1.55, 0, Math.PI * 2, false);
  sh.holes.push(hole);
  const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.5, bevelEnabled: false, curveSegments: 24 });
  geo.translate(0, 0, -0.5);
  return mesh(geo, (() => { const t = TX('metal', 0.5, 0.5); return M(0xffffff, { map: t, metalness: 0.7, roughness: 0.42 }); })());
}
function skyBehind(parent, z = -3) {
  const g = new THREE.Group();
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ color: 0x1f6fd0 })); bg.position.z = z; g.add(bg);
  for (let i = 0; i < 6; i++) { const c = new THREE.Mesh(new THREE.CircleGeometry(0.6 + rng() * 0.6, 16), new THREE.MeshBasicMaterial({ color: 0xcfe0f2 })); c.position.set(-6 + i * 2.4, -2 + rng() * 4, z + 0.05); c.scale.x = 2.2; g.add(c); g.userData.cl = (g.userData.cl || []).concat(c); }
  parent.add(g); return g;
}
function buildPanel(name, x, kind) {
  const s = mkSet(name, x);
  const wall = wallWithHole(kind, 16, 20); s.add(wall);
  // rivets
  const rv = M(0x9aa3ae, { metalness: 0.8 });
  for (let i = -7; i <= 7; i++) for (const j of [-9, -6.4, 6.4, 9]) { const r = mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.06, 8), rv, false); r.rotation.x = Math.PI / 2; r.position.set(i * 1.05, j, 0.03); s.add(r); }
  for (let j = -8; j <= 8; j += 0.9) for (const i of [-7.4, 7.4, -4.6, 4.6]) { if (Math.abs(i) < 5 && Math.abs(j) < 2.4) continue; const r = mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.06, 8), rv, false); r.rotation.x = Math.PI / 2; r.position.set(i, j, 0.03); s.add(r); }
  const frameM = M(0x3a4048, { metalness: 0.5 });
  if (kind === 'sq') {
    const t = [[0, 1.78, 3.4, 0.22], [0, -1.78, 3.4, 0.22], [-1.58, 0, 0.22, 3.8], [1.58, 0, 0.22, 3.8]];
    for (const [px, py, bw, bh] of t) { const f = box(bw, bh, 0.15, frameM); f.position.set(px, py, 0.06); s.add(f); }
  } else {
    const f = mesh(new THREE.TorusGeometry(1.64, 0.12, 8, 40), frameM); f.position.z = 0.04; s.add(f);
  }
  s.userData.skyb = skyBehind(s);
  // stress lines
  const sg = new THREE.Group(); s.add(sg);
  const lineMat = c => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false });
  const lines = [];
  if (kind === 'sq') {
    const corners = [[1.5, 1.7, 1, 1], [-1.5, 1.7, -1, 1], [1.5, -1.7, 1, -1], [-1.5, -1.7, -1, -1]];
    for (const [cx, cy, sx, sy] of corners) for (let k = 0; k < 7; k++) {
      const ang = Math.atan2(sy, sx) + (k - 3) * 0.2, len = 2.6 - Math.abs(k - 3) * 0.35;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(len, 0.07 + (3 - Math.abs(k - 3)) * 0.035), lineMat(0xff3b1a));
      m.geometry.translate(len / 2, 0, 0); m.position.set(cx, cy, 0.2); m.rotation.z = ang; m.userData = { k, len }; sg.add(m); lines.push(m);
    }
    for (const [cx, cy] of corners) { const gl = new THREE.Mesh(new THREE.CircleGeometry(0.5, 24), lineMat(0xff2a10)); gl.position.set(cx, cy, 0.19); gl.userData = { glow: 1 }; sg.add(gl); lines.push(gl); }
  } else {
    for (let k = 0; k < 28; k++) {
      const a = k / 28 * Math.PI * 2;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.08), lineMat(0x3dff8a)); m.geometry.translate(0.55, 0, 0);
      m.position.set(Math.cos(a) * 1.72, Math.sin(a) * 1.72, 0.2); m.rotation.z = a; m.userData = { k }; sg.add(m); lines.push(m);
    }
    for (const r of [1.9, 2.3, 2.8]) { const rg = new THREE.Mesh(new THREE.RingGeometry(r, r + 0.06, 64), lineMat(0x3dff8a)); rg.position.z = 0.2; rg.userData = { ring: r }; sg.add(rg); lines.push(rg); }
  }
  s.userData.lines = lines; s.userData.sg = sg;
  // crack
  if (kind === 'sq') {
    const cr = new THREE.Group(); const segs = [];
    const pts = [[1.5, 1.7], [1.95, 2.05], [2.2, 1.95], [2.75, 2.5], [3.0, 2.4], [3.7, 3.0], [4.0, 3.0], [4.7, 3.7]];
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1], len = Math.hypot(b[0] - a[0], b[1] - a[1]), ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
      const glow = new THREE.Mesh(new THREE.PlaneGeometry(len + 0.1, 0.34), B(0xff3a1a, { transparent: true, opacity: 0.8, blending: THREE.AdditiveBlending, depthWrite: false })); glow.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.12); glow.rotation.z = ang;
      const core = new THREE.Mesh(new THREE.PlaneGeometry(len + 0.05, 0.1), B(0x050505)); core.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.14); core.rotation.z = ang;
      const sgm = new THREE.Group(); sgm.add(glow, core); sgm.visible = false; cr.add(sgm); segs.push(sgm);
    }
    s.add(cr); s.userData.crack = segs;
  }
  return s;
}
const panelSq = buildPanel('panelSq', 100, 'sq');
const panelRd = buildPanel('panelRd', 140, 'rd');
function setStress(set, amt, t, kind) {
  for (const m of set.userData.lines) {
    const u = m.userData;
    if (u.glow) { m.material.opacity = amt * (0.3 + 0.2 * Math.sin(t * 6)); m.scale.setScalar(0.6 + amt * 0.5); }
    else if (u.ring) { m.material.opacity = amt * 0.5 * (0.6 + 0.4 * Math.sin(t * 2.5 - u.ring * 3)); }
    else if (kind === 'sq') { m.scale.x = clamp(amt * 1.3 - Math.abs(u.k - 3) * 0.05); m.material.opacity = amt * (0.65 + 0.35 * Math.sin(t * 7 + u.k)); }
    else { m.scale.x = 0.55 + amt * 0.45; m.material.opacity = amt * 0.55 * (0.7 + 0.3 * Math.sin(t * 3 + u.k * 0.4)); }
  }
}
function setCrack(set, p) { const s = set.userData.crack; if (!s) return; const n = p * s.length; s.forEach((g, i) => { g.visible = i < Math.floor(n); }); }

// ---------- HANGAR SET ----------
const hangar = mkSet('hangar', 200);
{
  const floor = box(80, 0.4, 70, texM('concrete', 10, 9, 0xffffff, { roughness: 0.85 })); floor.position.set(0, -0.2, -10); hangar.add(floor);
  for (let i = -3; i <= 3; i++) { const l = box(0.15, 0.02, 60, M(0xd6c14a)); l.position.set(i * 6, 0.01, -10); l.castShadow = false; hangar.add(l); }
  const wall = box(70, 22, 1, texM('corrugated', 7, 1.6, 0xffffff, { roughness: 0.9 })); wall.position.set(0, 11, -24); hangar.add(wall);
  const door = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), B(0xfff1c4)); door.position.set(-4, 7, -23.4); hangar.add(door);
  for (const x of [-12, 4]) { const p = box(1.2, 22, 1.2, M(0x5f5143)); p.position.set(x, 11, -23); hangar.add(p); }
  for (let i = -3; i <= 3; i++) { const b = box(70, 0.8, 0.8, M(0x4b4034)); b.position.set(0, 20.5, -6 + i * 6); hangar.add(b); }
  const fus = mesh(new THREE.CylinderGeometry(2.8, 2.8, 9, 16), M(0xdde3ea, { metalness: 0.6, roughness: 0.35 })); fus.rotation.z = Math.PI / 2; fus.position.set(5, 3.2, -10); hangar.add(fus);
  for (let i = 0; i < 6; i++) { const w = box(0.7, 0.7, 0.12, M(0x1d2b44, { emissive: 0x2b4a7a, emissiveIntensity: 0.7 })); w.position.set(1.8 + i * 1.5, 3.9, -7.2); hangar.add(w); }
  for (const [x, z, s] of [[-9, -8, 2], [-7, -6, 1.4], [14, -6, 1.8], [-10, -4.5, 1.3]]) { const c = box(s, s, s, texM('wood', 1, 1, 0xffffff, { roughness: 0.95 })); c.position.set(x, s / 2, z); c.rotation.y = x; hangar.add(c); }
  // blackboard with sketch
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 340; const x = cv.getContext('2d');
  x.fillStyle = '#23402f'; x.fillRect(0, 0, 512, 340); x.strokeStyle = '#f2f2e6'; x.lineWidth = 7; x.lineCap = 'round';
  x.strokeRect(150, 110, 90, 100); x.strokeRect(290, 130, 70, 70);
  x.strokeStyle = '#ff6a50'; x.beginPath(); x.moveTo(240, 110); x.lineTo(270, 70); x.lineTo(258, 60); x.lineTo(300, 30); x.stroke();
  x.fillStyle = '#f2f2e6'; x.font = 'bold 54px sans-serif'; x.fillText('?', 400, 190); x.fillText('1954', 30, 70);
  const bt = new THREE.CanvasTexture(cv); bt.colorSpace = THREE.SRGBColorSpace;
  const bb = new THREE.Mesh(new THREE.PlaneGeometry(9, 6), new THREE.MeshBasicMaterial({ map: bt })); bb.position.set(-12, 5.5, -9.5); bb.rotation.y = 0.35; hangar.add(bb);
  const bf = box(9.6, 6.6, 0.3, M(0x6b4b2a)); bf.position.set(-12.05, 5.5, -9.65); bf.rotation.y = 0.35; hangar.add(bf);
  const table = box(7, 0.3, 3, texM('wood', 2, 1, 0xffffff)); table.position.set(-2, 1.6, -11); hangar.add(table);
  for (const [dx, dz] of [[-3, -1], [3, -1], [-3, 1], [3, 1]]) { const l = box(0.3, 1.6, 0.3, M(0x5a3d22)); l.position.set(-2 + dx, 0.8, -11 + dz); hangar.add(l); }
  const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.7, 12, 8), B(0xfff4c8)); lamp.position.set(0, 17, -6); hangar.add(lamp);
  const rayTex = canvasTex(64, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(255,240,190,.9)'); g.addColorStop(1, 'rgba(255,240,190,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); const gx = x.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,1)'); gx.addColorStop(.5, 'rgba(0,0,0,0)'); gx.addColorStop(1, 'rgba(0,0,0,1)'); x.globalCompositeOperation = 'destination-out'; x.fillStyle = gx; x.fillRect(0, 0, w, h); });
  rayTex.wrapS = rayTex.wrapT = THREE.ClampToEdgeWrapping;
  hangar.userData.rays = [];
  for (let i = 0; i < 6; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(2.2 + rng() * 2, 26), new THREE.MeshBasicMaterial({ map: rayTex, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false })); r.position.set(-9 + i * 2.1, 8, -18 + i * 1.2); r.rotation.set(-0.55, 0, 0.18); r.userData.p = rng() * 6; hangar.add(r); hangar.userData.rays.push(r); }
}

// ---------- TANK SET ----------
const tank = mkSet('tank', 300);
const tankFus = new THREE.Group();
const bubbles = [];
{
  const floor = box(80, 0.4, 60, texM('concrete', 10, 8, 0x8794a3, { roughness: 0.8 })); floor.position.set(0, -0.2, 0); tank.add(floor);
  const wall = box(80, 24, 1, M(0x34495e, { roughness: 1 })); wall.position.set(0, 12, -14); tank.add(wall);
  for (let i = -3; i <= 3; i++) { const l = box(0.9, 24, 0.5, M(0x2b3a4a)); l.position.set(i * 9, 12, -13.4); tank.add(l); }
  const glass = M(0x66c4ff, { transparent: true, opacity: 0.26, roughness: 0.05, metalness: 0, depthWrite: false, flatShading: false });
  const water = box(16, 7, 8, glass); water.position.set(0, 3.7, 0); water.castShadow = false; tank.add(water);
  const frame = M(0x2a323b, { metalness: 0.6 });
  for (const [x, z] of [[-8, -4], [8, -4], [-8, 4], [8, 4]]) { const p = box(0.4, 7.6, 0.4, frame); p.position.set(x, 3.8, z); tank.add(p); }
  for (const y of [0.1, 7.5]) { const b1 = box(16.8, 0.4, 0.4, frame); b1.position.set(0, y, 4); tank.add(b1); const b2 = box(16.8, 0.4, 0.4, frame); b2.position.set(0, y, -4); tank.add(b2); }
  const fus = mesh(new THREE.CylinderGeometry(2.1, 2.1, 9, 16), M(0xe0e6ee, { metalness: 0.6, roughness: 0.3 })); fus.rotation.z = Math.PI / 2; tankFus.add(fus);
  for (let i = 0; i < 5; i++) { const w = box(0.55, 0.55, 0.1, M(0x1d2b44, { emissive: 0x33507f, emissiveIntensity: 0.6 })); w.position.set(-3.2 + i * 1.6, 0.4, 2.02); tankFus.add(w); }
  tankFus.position.set(0, 3.5, 0); tank.add(tankFus);
  const pump = box(3, 4, 3, M(0x3d6b8c)); pump.position.set(12, 2, 0); tank.add(pump);
  const pipe = mesh(new THREE.CylinderGeometry(0.3, 0.3, 5, 8), frame); pipe.rotation.z = Math.PI / 2; pipe.position.set(9.6, 3.5, 0); tank.add(pipe);
  for (let i = 0; i < 40; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.1 + rng() * 0.12, 8, 6), B(0xe6f6ff, { transparent: true, opacity: 0.8 })); b.userData = { x: (rng() - 0.5) * 14, z: (rng() - 0.5) * 6, s: 0.8 + rng() * 1.4, p: rng() }; tank.add(b); bubbles.push(b); }
}

// ---------- CABIN SET ----------
const cabin = mkSet('cabin', 400);
const cabinSky = [];
{
  const wall = wallWithHole('rd', 16, 20); wall.material = (() => { const t = TX('fabric', 0.8, 0.8); return M(0xffffff, { map: t, roughness: 0.9, metalness: 0 }); })(); cabin.add(wall);
  const ring = mesh(new THREE.TorusGeometry(1.72, 0.18, 8, 40), M(0xbfb5a2)); ring.position.z = 0.05; cabin.add(ring);
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ color: 0x2a80dc })); bg.position.z = -3; cabin.add(bg);
  for (let i = 0; i < 8; i++) { const c = new THREE.Mesh(new THREE.CircleGeometry(0.7 + rng() * 0.7, 16), new THREE.MeshBasicMaterial({ color: 0xcfe0f2 })); c.position.set(-12 + i * 3.6, -3 + rng() * 5, -2.9); c.scale.x = 2.4; cabin.add(c); cabinSky.push(c); }
  const glow = new THREE.Mesh(new THREE.CircleGeometry(2.6, 32), B(0xffd98a, { transparent: true, opacity: 0.35, blending: THREE.AdditiveBlending, depthWrite: false })); glow.position.set(1.6, 2.2, -2.8); cabin.add(glow);
  const seat = M(0x2c4a7a, { roughness: 0.9 });
  const sb = box(4.2, 7, 1.4, seat); sb.position.set(-3.6, -3.2, 5); cabin.add(sb);
  const hr = box(3.2, 1.6, 1.0, M(0xf2efe6)); hr.position.set(-3.6, 0.8, 5.35); cabin.add(hr);
  const ledge = box(16, 0.5, 2.2, M(0xd9cfbb)); ledge.position.set(0, -7.2, 1); cabin.add(ledge);
  const shade = box(3.8, 0.5, 0.3, M(0xf6f2e6)); shade.position.set(0, 1.95, 0.2); shade.visible = false; cabin.add(shade);
}

// ---------- shots ----------
let focusD = 10;
const lookAt = (px, py, pz, lx, ly, lz, fov = 50, roll = 0) => { focusD = Math.hypot(px - lx, py - ly, pz - lz); cam.position.set(px, py, pz); cam.lookAt(lx, ly, lz); cam.rotateZ(roll); cam.fov = fov; cam.updateProjectionMatrix(); };
const shake = (t, a) => [Math.sin(t * 53) * a, Math.sin(t * 61 + 2) * a, Math.sin(t * 47 + 5) * a];
let flashV = 0, redV = 0, titleV = null, subV = null, counterV = null, gaugeV = null;

function show(...names) { for (const k in sets) sets[k].visible = names.includes(k); }
function light(origin, offset, ambient = 1, sunI = 2.6, shadowSize = 22) {
  sun.position.set(origin[0] + offset[0], origin[1] + offset[1], origin[2] + offset[2]); sun.target.position.set(...origin); sun.target.updateMatrixWorld();
  hemi.intensity = ambient; sun.intensity = sunI; sun.shadow.camera.left = -shadowSize; sun.shadow.camera.right = shadowSize; sun.shadow.camera.top = shadowSize; sun.shadow.camera.bottom = -shadowSize; sun.shadow.camera.updateProjectionMatrix();
}
function animClouds(t, sp = 1) { for (const c of clouds) { const u = c.userData; c.position.set(((u.x0 - u.sp * sp * t) % 300 + 450) % 300 - 150, u.y, u.z); } }
function skyFog(color) { scene.fog = new THREE.Fog(color, 80, 700); scene.background = new THREE.Color(color); }
function noFog(c) { scene.fog = null; scene.background = new THREE.Color(c); }

const SHOTS = [
  // 1 — the plane drops from the sky
  (lt, d, u, t) => {
    show('sky'); skyFog(0xbfe0f8); light([0, 0, 0], [30, 50, 25], 1.1, 2.8, 30); animClouds(t, 1.4);
    planeSq.visible = true; planeRd.visible = false; fusCrack.visible = false; debris.forEach(x => x.visible = false);
    const fall = sm(u);
    planeSq.position.set(0, -fall * 14, 0); planeSq.rotation.set(0.1 * Math.sin(t * 2) + fall * 0.5, 0, -fall * 0.7 + Math.sin(t * 3) * 0.04);
    smoke.forEach((s, i) => { s.visible = u > 0.3; const k = i / smoke.length; s.position.set(-9 - i * 1.4, 0.4 + k * 1.6 + Math.sin(t * 4 + i) * 0.3, 0); s.scale.setScalar((0.5 + k * 1.8) * clamp((u - 0.3) * 3)); s.material.opacity = (1 - k) * 0.85; });
    const a = lerp(-2.2, 0.4, sm(u)), r = lerp(26, 17, sm(u));
    lookAt(Math.cos(a + 1.3) * r, lerp(2, -3, u), Math.sin(a + 1.3) * r, 0, -fall * 14, 0, 50);
    titleV = { text: '1954', o: sm(u * 5) * (1 - sm((u - 0.78) * 6)), s: 1 + 0.06 * u, color: '#ffd23f' };
  },
  // 2 — the fuselage splits
  (lt, d, u, t) => {
    show('sky'); skyFog(0xa9cde8); light([0, 0, 0], [20, 40, 40], 1.0, 2.6, 30); animClouds(t, 2.2);
    planeSq.visible = true; planeRd.visible = false; fusCrack.visible = true; debris.forEach(x => x.visible = true);
    const tr = u * d;
    planeSq.position.set(0, 0, 0); planeSq.rotation.set(0.04, 0.1, Math.sin(t * 2) * 0.03);
    smoke.forEach(s => s.visible = false);
    const crackP = clamp((tr - 1.7) / 1.6); fusCrack.children.forEach((c, i) => c.visible = i < crackP * fusCrack.children.length);
    const boom = clamp((tr - 3.6) / 1.2);
    debris.forEach(db => { const v = db.userData.v; db.position.set(-0.4 + v[0] * boom * 2, 0.8 + v[1] * boom * 2 - boom * boom * 2, 1.3 + v[2] * boom * 2); db.rotation.set(db.userData.r[0] * boom, db.userData.r[1] * boom, 0); db.visible = boom > 0; });
    const sh = shake(t, 0.05 * (1 + boom * 3) * (tr > 3.5 ? 1 : 0.3));
    lookAt(lerp(-2, 1, sm(u)) + sh[0], 1.2 + sh[1], lerp(11, 7.5, sm(u)) + sh[2], lerp(-1, -0.5, u), 0.6, 1.2, 50);
    flashV = tr > 3.6 ? clamp(1 - (tr - 3.6) * 2.5) * 0.9 : 0; redV = clamp((tr - 1.7) / 2) * 0.28;
  },
  // 3 — hangar, the engineer investigates
  (lt, d, u, t) => {
    show('hangar'); noFog(0x8d7e6a); scene.fog = new THREE.Fog(0x8d7e6a, 30, 90); light([200, 0, -8], [-12, 26, 18], 0.9, 2.2, 26);
    lookAt(200 + lerp(-6, 3, sm(u)), 3.6, lerp(10, 5, sm(u)), 205, 3.2, -10, 52);
  },
  // 4 — the square window culprit
  (lt, d, u, t) => {
    show('panelSq'); noFog(0x7cc2ff); light([100, 0, 0], [8, 10, 14], 1.0, 2.6, 14);
    setStress(panelSq, sm(u * 1.4) * 0.6, t, 'sq'); setCrack(panelSq, 0);
    lookAt(100 + lerp(0, 0.4, u), lerp(1, 0.4, u), lerp(11, 5.2, sm(u)), 100, 0, 0, 50);
  },
  // 5 — stress concentrates, crack grows
  (lt, d, u, t) => {
    show('panelSq'); noFog(0x7cc2ff); light([100, 0, 0], [8, 10, 14], 0.9, 2.4, 14);
    setStress(panelSq, 0.5 + sm(u) * 0.5, t, 'sq'); setCrack(panelSq, clamp((u - 0.25) / 0.7));
    lookAt(100 + lerp(0.5, 2.0, sm(u)), lerp(0.6, 1.8, sm(u)), lerp(6.0, 4.0, sm(u)), 100 + lerp(1, 2.4, u), lerp(1, 2.0, u), 0, 50);
    redV = sm(u) * 0.2;
  },
  // 6 — the water tank test
  (lt, d, u, t) => {
    show('tank'); noFog(0x3b4c5e); scene.fog = new THREE.Fog(0x3b4c5e, 30, 80); light([300, 3, 0], [-10, 20, 16], 0.9, 2.3, 22);
    const cyc = u * u * 9; const ph = Math.sin(cyc * Math.PI * 2);
    tankFus.scale.set(1, 1 + ph * 0.035, 1 + ph * 0.035);
    bubbles.forEach(b => { const y = ((b.userData.p + t * 0.18 * b.userData.s) % 1) * 6.6 + 0.3; b.position.set(300 + b.userData.x * 0.5, y, b.userData.z * 0.6); });
    const a = lerp(-0.45, 0.5, sm(u)); lookAt(300 + Math.sin(a) * 17, 5.5, Math.cos(a) * 17, 300, 3.6, 0, 48);
    gaugeV = { v: 0.5 + ph * 0.42, o: 1 };
  },
  // 7 — cycle 3000, the crack appears
  (lt, d, u, t) => {
    show('panelSq'); noFog(0x7cc2ff); light([100, 0, 0], [8, 10, 14], 0.9, 2.4, 14);
    setStress(panelSq, 0.8 + 0.2 * Math.sin(t * 9), t, 'sq');
    const cp = clamp((u - 0.62) / 0.22); setCrack(panelSq, cp);
    const sh = shake(t, u > 0.62 ? 0.06 : 0.01);
    lookAt(100 + 2.3 + sh[0], 2.0 + sh[1], 3.6 + sh[2], 102.3, 2.0, 0, 46);
    counterV = { text: Math.min(3000, Math.floor(sm(u / 0.6) * 3000)).toLocaleString('vi-VN') + ' lần', o: 1 };
    flashV = u > 0.62 ? clamp(1 - (u - 0.62) * 8) * 0.8 : 0; redV = u > 0.62 ? 0.35 : 0.12;
  },
  // 8 — round window, stress spreads evenly -> wide shot of new plane
  (lt, d, u, t) => {
    if (u < 0.55) {
      show('panelRd'); noFog(0x7cc2ff); light([140, 0, 0], [8, 10, 14], 1.0, 2.6, 14);
      setStress(panelRd, sm(u * 2) * 0.9, t, 'rd');
      lookAt(140 + lerp(2, 0, sm(u / 0.55)), lerp(1.4, 0, sm(u / 0.55)), lerp(4.5, 6.2, sm(u / 0.55)), 140, 0, 0, 50);
    } else {
      const v = (u - 0.55) / 0.45;
      show('sky'); skyFog(0xffd9a8); scene.background = new THREE.Color(0xffd9a8); light([0, 0, 0], [30, 30, 25], 1.0, 2.6, 30); animClouds(t, 1.0);
      planeSq.visible = false; planeRd.visible = true; planeRd.position.set(0, 0, 0); planeRd.rotation.set(0, 0, Math.sin(t * 1.4) * 0.025);
      const a = lerp(1.1, 0.35, sm(v)); lookAt(Math.sin(a) * 16, 2.5, Math.cos(a) * 16, 0, 0, 0, 50);
      flashV = clamp(1 - v * 8) * 0.5;
    }
  },
  // 9 — passenger's view
  (lt, d, u, t) => {
    show('cabin'); noFog(0x6e665a); light([400, 0, 0], [6, 8, 14], 1.0, 2.2, 14);
    cabinSky.forEach((c, i) => { c.position.x = ((-12 + i * 3.6 - t * 0.7 + 600) % 29) - 14.5 + 0; });
    lookAt(400 + lerp(-0.2, 0.3, sm(u)), lerp(0.3, 0.2, u), lerp(9.5, 5.2, sm(u)), 400, 0, 0, 50);
  },
];

// per-line casting: array of { cast, x, scale, expr, pose, facing, prop, flip, delay }
const CHARS = [
  null,
  null,
  [{ cast: 'engineer', x: 110, scale: 1.3, expr: 'suspicious', pose: 'clip', prop: 'clipboard', facing: 0.5 }],
  [{ cast: 'engineer', x: 0, scale: 1.05, expr: 'shock', pose: 'point', facing: 0.35 }],
  null,
  [{ cast: 'engineer', x: -150, scale: 1.1, expr: 'determined', pose: 'clip', prop: 'clipboard', facing: 0.5 },
   { cast: 'captain', x: 210, scale: 1.1, expr: 'worried', pose: 'crossed', facing: -0.5, delay: 0.25 }],
  [{ cast: 'engineer', x: -190, scale: 1.0, expr: 'shock', pose: 'shock', facing: 0.3 },
   { cast: 'captain', x: 200, scale: 1.0, expr: 'scared', pose: 'shock', facing: -0.4, delay: 0.1 }],
  [{ cast: 'engineer', x: -300, scale: 1.2, expr: 'happy', pose: 'handshake', facing: 0.6 },
   { cast: 'captain', x: 300, scale: 1.2, expr: 'proud', pose: 'handshake', facing: 0.6, flip: true, delay: 0.15 }],
  [{ cast: 'passenger', x: -150, scale: 1.3, expr: 'happy', pose: 'sit', facing: 0.5 }],
];
const charEl = document.getElementById('char'), charPool = [], cap = document.getElementById('cap');
const titleEl = document.getElementById('title'), subEl = document.getElementById('sub'), counterEl = document.getElementById('counter');
const gaugeEl = document.getElementById('gauge'), flashEl = document.getElementById('flash'), redEl = document.getElementById('red');

function gaugeSVG(v) {
  const a = (-130 + v * 260) * Math.PI / 180;
  let ticks = ''; for (let i = 0; i <= 10; i++) { const b = (-130 + i * 26) * Math.PI / 180; ticks += `<path d="M${100 + Math.sin(b) * 74} ${100 - Math.cos(b) * 74} L${100 + Math.sin(b) * 86} ${100 - Math.cos(b) * 86}" stroke="#fff" stroke-width="3"/>`; }
  return `<circle cx="100" cy="100" r="96" fill="#1c232b" stroke="#101010" stroke-width="6"/><circle cx="100" cy="100" r="90" fill="#eef1f4" stroke="#8a929c" stroke-width="3"/>
  <path d="M${100 + Math.sin(0.35) * 74} ${100 - Math.cos(0.35) * 74} A74 74 0 0 1 ${100 + Math.sin(2.27) * 74} ${100 - Math.cos(2.27) * 74}" fill="none" stroke="#d8323a" stroke-width="10" opacity=".85"/>
  <g stroke="#222">${ticks.replace(/#fff/g, '#222')}</g><text x="100" y="150" font-size="20" text-anchor="middle" fill="#222" font-family="Arial" font-weight="bold">PSI</text>
  <path d="M100 100 L${100 + Math.sin(a) * 70} ${100 - Math.cos(a) * 70}" stroke="#d8323a" stroke-width="6" stroke-linecap="round"/><circle cx="100" cy="100" r="9" fill="#222"/>`;
}

function lineIdx(t) { let i = 0; for (let k = 0; k < TL.lines.length; k++) if (t >= TL.lines[k].start) i = k; return i; }

window.renderAt = (t) => {
  const i = lineIdx(t), L = TL.lines[i], d = L.end - L.start, lt = t - L.start, u = clamp(lt / d);
  flashV = 0; redV = 0; titleV = null; subV = null; counterV = null; gaugeV = null;
  for (const k in sets) sets[k].visible = false;
  SHOTS[i](lt, d, u, t);
  const sk = sets.sky.visible; dust.visible = !sk;
  bokeh.uniforms.focus.value = focusD; bokeh.uniforms.aperture.value = sk ? 0.00008 : (sets.hangar.visible ? 0.0007 : 0.00045);
  if (sets.hangar.visible) sets.hangar.userData.rays.forEach(r => { r.material.opacity = 0.16 + 0.07 * Math.sin(t * 0.9 + r.userData.p); });
  updateDust(t); grade.uniforms.time.value = (t * 37.3) % 100;
  bloom.strength = sk ? 0.25 : 0.28;
  composer.render();

  // character overlay (any number of characters per shot)
  const C = CHARS[i] || [];
  while (charPool.length < C.length) { const d2 = document.createElement('div'); d2.style.cssText = 'position:absolute;bottom:-40px;width:820px;height:1000px;pointer-events:none;filter:drop-shadow(0 18px 18px rgba(0,0,0,.35))'; charEl.appendChild(d2); charPool.push(d2); }
  charPool.forEach((el, k) => {
    const c = C[k]; if (!c) { el.style.display = 'none'; return; }
    const lt2 = lt - (c.delay || 0), enter = sm(lt2 / 0.45), leave = sm((d - lt) / 0.3), e = Math.min(enter, leave);
    el.style.display = 'block'; el.style.left = (540 - 410 + c.x) + 'px';
    el.style.transform = `translateY(${(1 - e) * 900 + 120}px) scale(${c.scale})`; el.style.transformOrigin = '50% 100%';
    el.innerHTML = drawCharacter(CAST[c.cast], { t: t + k * 0.7, expr: c.expr, pose: c.pose, prop: c.prop, facing: c.facing || 0, flip: !!c.flip, look: 0 });
  });

  // overlays
  if (titleV) { titleEl.textContent = titleV.text; titleEl.style.opacity = titleV.o; titleEl.style.transform = `scale(${titleV.s})`; titleEl.style.color = titleV.color; } else titleEl.style.opacity = 0;
  subEl.style.opacity = 0;
  if (counterV) { counterEl.textContent = counterV.text; counterEl.style.opacity = counterV.o; counterEl.style.transform = `scale(${1 + (flashV > 0 ? 0.08 : 0)})`; } else counterEl.style.opacity = 0;
  if (gaugeV) { gaugeEl.innerHTML = gaugeSVG(gaugeV.v); gaugeEl.style.opacity = gaugeV.o; } else gaugeEl.style.opacity = 0;
  // cut flash on every line start
  const cut = lt < 0.12 && i > 0 ? (1 - lt / 0.12) * 0.55 : 0;
  flashEl.style.opacity = Math.max(flashV, cut); redEl.style.opacity = redV;
  const fadeOut = clamp((TL.total - t) / 0.6), fadeIn = clamp(t / 0.25);
  document.getElementById('stage').style.opacity = Math.min(fadeOut, fadeIn);

  // captions: 2-word chunks, pop on appearance
  let text = '', age = 1;
  const ch = TL.chunks; for (let k = 0; k < ch.length; k++) { if (t >= ch[k].s && t < ch[k].e) { text = ch[k].text; age = (t - ch[k].s); } }
  cap.textContent = text;
  const pop = 1 + 0.18 * Math.exp(-age * 18) * Math.cos(age * 28);
  cap.style.transform = `scale(${pop})`;
};
window.TL = TL;
window.ready = true;
