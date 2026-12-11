// Cảnh 3D low-poly cho trận Vân Đồn 1288 (Three.js) + nhân vật 2D SVG đứng trong cảnh.
// Dùng từ engine: const W3 = await (await import('/studio/engine3d/vandon.js')).init();  W3.render({ t, s, pos, look, fov }) -> dataURL (JPEG)
// t = giờ video (nước, cờ...), s = "giờ câu chuyện" (đoàn thuyền lương vào, phục kích, chìm...).
import * as THREE from 'three';
import { drawCharacter } from '/studio/characters/rig.js';
import { CAST } from '/studio/characters/cast.js';

export async function init({ W = 1080, H = 1000 } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.1;
  const scene = new THREE.Scene();
  const FOG = new THREE.Color('#f3dcc0'); scene.fog = new THREE.Fog(FOG, 90, 380);
  const cam = new THREE.PerspectiveCamera(58, W / H, 0.5, 900);

  let seed = 777; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const sm = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  const lerp = (a, b, t) => a + (b - a) * t;
  const col = c => new THREE.Color(c);
  const std = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, flatShading: true, roughness: .9, metalness: 0, ...o });
  const WATER_Y = 0;

  // ---------- biển
  const sg = new THREE.PlaneGeometry(900, 520, 150, 90); sg.rotateX(-Math.PI / 2);
  const sea = new THREE.Mesh(sg.toNonIndexed(), new THREE.MeshStandardMaterial({ color: '#2b93a6', flatShading: true, roughness: .3, metalness: .06, transparent: true, opacity: .93 }));
  sea.receiveShadow = true; scene.add(sea);
  const sp = sea.geometry.attributes.position, ssrc = sp.array.slice();
  function animateSea(t) { for (let i = 0; i < sp.count; i++) { const x = ssrc[i * 3], z = ssrc[i * 3 + 2]; sp.setY(i, .22 * Math.sin(x * .16 + t * 1.5) + .16 * Math.cos(z * .24 + t * 1.15 + x * .04)); } sp.needsUpdate = true; sea.geometry.computeVertexNormals(); }
  // đáy sâu để nước không trong suốt lộ nền
  const deep = new THREE.Mesh(new THREE.PlaneGeometry(1400, 900).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#17586a' })); deep.position.y = -2.2; scene.add(deep);

  // ---------- trời: dải màu bình minh + mặt trời + mây
  {
    const g = new THREE.SphereGeometry(760, 32, 16), pc = [], pp = g.attributes.position;
    const top = col('#6fa8d8'), mid = col('#f5d9b4'), hor = col('#ffc88a');
    for (let i = 0; i < pp.count; i++) { const y = pp.getY(i) / 760; const c = y < .1 ? hor.clone().lerp(mid, sm(-.05, .1, y)) : mid.clone().lerp(top, sm(.1, .7, y)); pc.push(c.r, c.g, c.b); }
    g.setAttribute('color', new THREE.Float32BufferAttribute(pc, 3));
    scene.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false })));
    const sun = new THREE.Mesh(new THREE.CircleGeometry(46, 32), new THREE.MeshBasicMaterial({ color: '#fff3d0', fog: false, transparent: true, opacity: .96 }));
    sun.position.set(-260, 70, -560); sun.lookAt(0, 0, 0); scene.add(sun);
    const halo = new THREE.Mesh(new THREE.CircleGeometry(120, 32), new THREE.MeshBasicMaterial({ color: '#ffd9a0', fog: false, transparent: true, opacity: .28 }));
    halo.position.set(-260, 70, -562); halo.lookAt(0, 0, 0); scene.add(halo);
    for (let i = 0; i < 12; i++) {
      const gr = new THREE.Group(); const n = 3 + (rnd() * 3 | 0);
      for (let k = 0; k < n; k++) { const s = new THREE.Mesh(new THREE.IcosahedronGeometry(14 + rnd() * 10, 0), new THREE.MeshBasicMaterial({ color: '#fff0dc', fog: false, transparent: true, opacity: .9 })); s.position.set(k * 17 - n * 8, rnd() * 5, rnd() * 8); s.scale.y = .5; gr.add(s); }
      gr.position.set(-380 + rnd() * 760, 90 + rnd() * 60, -430 - rnd() * 140); scene.add(gr);
    }
  }
  // ---------- ánh sáng (nắng sớm ấm, thấp, từ trái-sau)
  scene.add(new THREE.HemisphereLight('#ffe9cf', '#3d7e8c', 1.15));
  const sunL = new THREE.DirectionalLight('#ffd9a0', 2.8); sunL.position.set(-90, 55, -40); sunL.target.position.set(25, 0, 0);
  sunL.castShadow = true; sunL.shadow.mapSize.set(2048, 2048); const sc = sunL.shadow.camera; sc.left = -110; sc.right = 110; sc.top = 60; sc.bottom = -60; sc.near = 10; sc.far = 300; sunL.shadow.bias = -.0006; sunL.shadow.normalBias = .4;
  scene.add(sunL, sunL.target);

  // ---------- đảo đá vôi (kiểu Hạ Long)
  function karst(x, z, h, r) {
    const g = new THREE.CylinderGeometry(r * .5, r, h, 7, 5).toNonIndexed(); const p = g.attributes.position, cs = [];
    const wet = col('#5e5446'), rock1 = col('#767e80'), rock2 = col('#a3aaa6'), top = col('#4f9a44');
    for (let i = 0; i < p.count; i++) {
      const y = p.getY(i), hk = Math.sin(Math.round(p.getX(i) * 7) * 12.9898 + Math.round(y * 5) * 78.233 + Math.round(p.getZ(i) * 7) * 37.719) * 43758.5453, hj = hk - Math.floor(hk) - .5; p.setX(i, p.getX(i) * (1 + hj * .22)); p.setZ(i, p.getZ(i) * (1 + hj * .22));
      const u = y / h + .5; const c = u < .12 ? wet : u > .9 ? top : (rock1.clone().lerp(rock2, sm(.12, .85, u) * (.6 + rnd() * .4))); cs.push(c.r, c.g, c.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(cs, 3)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, std('#fff', { vertexColors: true })); m.castShadow = true; m.receiveShadow = true;
    const grp = new THREE.Group(); grp.add(m); m.position.y = h / 2 - 2;
    const cap = new THREE.Mesh(new THREE.IcosahedronGeometry(r * .62, 0), std('#4f9a44')); cap.scale.y = .55; cap.position.y = h - 2.2; cap.castShadow = true; grp.add(cap);
    for (let k = 0; k < 5; k++) { const tr = new THREE.Mesh(new THREE.ConeGeometry(.7, 2.4, 5), std(rnd() < .5 ? '#2f7a3a' : '#3d8a3c')); tr.position.set((rnd() - .5) * r * .8, h - 2 + .6, (rnd() - .5) * r * .8); tr.castShadow = true; grp.add(tr); }
    grp.position.set(x, 0, z); grp.rotation.y = rnd() * 6; scene.add(grp); return grp;
  }
  const ISL = [[-30, -36, 20, 10], [8, -42, 26, 12], [46, -32, 17, 9], [82, -40, 24, 11], [118, -34, 19, 9], [-62, -48, 30, 13], [150, -46, 27, 12],
    [-14, 64, 16, 9], [28, 62, 22, 10], [66, 66, 18, 9], [104, 62, 25, 11], [-50, 68, 21, 10], [140, 64, 18, 9],
    [-20, -90, 36, 16], [40, -96, 40, 17], [100, -92, 32, 15], [-90, -80, 34, 15], [170, -88, 36, 16], [10, 90, 34, 15], [80, 96, 38, 16], [-60, 92, 32, 14], [150, 94, 33, 14]];
  const islands = ISL.map(([x, z, h, r]) => karst(x, z, h, r));
  // bọt sóng quanh chân đảo
  for (const [x, z, h, r] of ISL) { if (Math.abs(z) > 60) continue; const ring = new THREE.Mesh(new THREE.RingGeometry(r * 1.02, r * 1.5, 24), new THREE.MeshBasicMaterial({ color: '#fff', transparent: true, opacity: .4, side: THREE.DoubleSide, depthWrite: false })); ring.rotation.x = -Math.PI / 2; ring.position.set(x, .12, z); scene.add(ring); }

  // ---------- thuyền
  function hullGeo(L, Wd, Hh, bow, rise, keel = .5, palette) {
    const sh = new THREE.Shape(); sh.moveTo(-L / 2, -Wd / 2); sh.lineTo(L / 2 - L * bow, -Wd / 2); sh.quadraticCurveTo(L / 2 - L * bow * .35, -Wd / 2, L / 2, 0); sh.quadraticCurveTo(L / 2 - L * bow * .35, Wd / 2, L / 2 - L * bow, Wd / 2); sh.lineTo(-L / 2, Wd / 2); sh.closePath();
    const g = new THREE.ExtrudeGeometry(sh, { depth: Hh, bevelEnabled: false, steps: 5, curveSegments: 8 }); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, cs = [];
    const [dark, mid, band, lite] = (palette || ['#4e3320', '#a06a3a', '#dba844', '#bf8a52']).map(col);
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), y = p.getY(i), z = p.getZ(i), t = y / Hh;
      p.setZ(i, z * (keel + (1 - keel) * Math.pow(t, .7))); p.setY(i, y + Math.pow(Math.abs(x) / (L / 2), 2.2) * rise * t);
      const c = t < .22 ? dark : t < .78 ? (Math.floor(t * 9) % 2 ? mid : lite) : band; cs.push(c.r, c.g, c.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(cs, 3)); g.computeVertexNormals(); return g;
  }
  const hullMesh = (L, Wd, Hh, bow, rise, keel, pal) => { const m = new THREE.Mesh(hullGeo(L, Wd, Hh, bow, rise, keel, pal), std('#fff', { vertexColors: true })); m.castShadow = true; m.receiveShadow = true; return m; };
  const box = (w, h, d, c, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), std(c)); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; return m; };
  function flag(c, x, y, z, w = 2.6, h = 1.6) { const gg = new THREE.PlaneGeometry(w, h, 6, 1); gg.translate(w / 2, 0, 0); const f = new THREE.Mesh(gg, new THREE.MeshStandardMaterial({ color: c, side: THREE.DoubleSide, flatShading: true })); f.position.set(x, y, z); f.userData.flag = true; f.userData.w = w; return f; }
  function sail(w, h, c, ribs = 6) {
    const g = new THREE.Group(), pg = new THREE.PlaneGeometry(w, h, 8, ribs); const pp = pg.attributes.position;
    for (let i = 0; i < pp.count; i++) { const u = pp.getX(i) / w + .5, v = pp.getY(i) / h + .5; pp.setZ(i, Math.sin(u * Math.PI) * w * .16 * (.55 + .45 * Math.sin(v * Math.PI))); pp.setX(i, pp.getX(i) * (.7 + .3 * v)); }
    pg.computeVertexNormals(); const m = new THREE.Mesh(pg, new THREE.MeshStandardMaterial({ color: c, side: THREE.DoubleSide, flatShading: true, roughness: 1 })); m.castShadow = true; g.add(m);
    for (let k = 0; k <= ribs; k++) { const v = k / ribs - .5; const bw = w * (.7 + .3 * (v + .5)); const r = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, bw, 5), std('#5b3d26')); r.rotation.z = Math.PI / 2; r.position.set(0, v * h, .02); g.add(r); }
    return g;
  }
  const fireMat = new THREE.MeshBasicMaterial({ color: '#ff8a2b', transparent: true, opacity: .95 }), fireMat2 = new THREE.MeshBasicMaterial({ color: '#ffd34d', transparent: true, opacity: .95 });
  const smokeMat = () => new THREE.MeshBasicMaterial({ color: '#2a2328', transparent: true, opacity: .0, depthWrite: false });
  function grainShip(S = 1) {
    const g = new THREE.Group(), L = 25 * S, Wd = 7.6 * S, Hh = 3.0 * S, rise = 2.2 * S;
    g.add(hullMesh(L, Wd, Hh, .3, rise, .52, ['#3b2c25', '#7a5a3a', '#c8a050', '#8a6a44']));
    const deckY = Hh * .94;
    g.add(box(L * .8, .22, Wd * .8, '#b8844e', -L * .02, deckY, 0));
    // đống bao lương trên boong
    const sackCols = ['#d9c493', '#c9b17a', '#e3d3a6', '#bfa66c'];
    for (let r = 0; r < 3; r++) for (let k = 0; k < 7; k++) for (let h = 0; h < 2 + (k % 2); h++) {
      const s = new THREE.Mesh(new THREE.BoxGeometry(2.2 * S, 1.1 * S, 1.5 * S), std(sackCols[(r + k + h) % 4])); s.position.set(-L * .3 + k * 2.4 * S, deckY + .65 * S + h * 1.1 * S, (r - 1) * 1.85 * S); s.rotation.y = (rnd() - .5) * .25; s.castShadow = true; g.add(s);
    }
    const net = new THREE.Mesh(new THREE.BoxGeometry(L * .62, .1, Wd * .66), std('#7a5a36')); net.position.set(-L * .02, deckY + 4.0 * S, 0); net.visible = false; g.add(net);
    // tấm khiên hai mạn
    const shieldCols = ['#2f4f8f', '#e0b13c', '#f1ead6', '#c8312b'];
    for (const sd of [-1, 1]) for (let k = 0; k < 9; k++) {
      const x = -L * .36 + k * (L * .62 / 8), t = Math.pow(Math.abs(x) / (L / 2), 2.2);
      const sh = new THREE.Mesh(new THREE.CylinderGeometry(.6 * S, .6 * S, .14, 12), std(shieldCols[k % 4])); sh.rotation.x = Math.PI / 2; sh.position.set(x, Hh * .8 + t * rise * .8 + .35 * S, sd * (Wd / 2 - .02) * .98); sh.castShadow = true; g.add(sh);
    }
    // đài chỉ huy ở đuôi
    g.add(box(5.4 * S, 2.2 * S, 4.2 * S, '#7d2a2e', -L * .32, deckY + 1.1 * S, 0));
    g.add(box(5.8 * S, .26 * S, 4.5 * S, '#e0b13c', -L * .32, deckY + 2.3 * S, 0));
    const roof = new THREE.Mesh(new THREE.ConeGeometry(3.6 * S, 1.8 * S, 4), std('#d9a93f')); roof.rotation.y = Math.PI / 4; roof.position.set(-L * .32, deckY + 3.3 * S, 0); roof.castShadow = true; g.add(roof);
    // buồm
    for (const [mx, mh, sw, scl] of [[L * .14, 14.5, 6.4, '#ecd9a6'], [-L * .02, 11.5, 5.2, '#e3cf98']]) {
      const mast = new THREE.Mesh(new THREE.CylinderGeometry(.17 * S, .24 * S, mh * S, 6), std('#5b3d26')); mast.position.set(mx, deckY + mh * S / 2, 0); mast.castShadow = true; g.add(mast);
      const sl = sail(sw * S, (mh - 3) * .86 * S, scl); sl.position.set(mx + .55 * S, deckY + mh * S * .55, 0); sl.rotation.y = Math.PI / 2 + .1; g.add(sl);
    }
    const fl = flag('#27406e', L * .14, deckY + 15.2 * S, 0, 3.2 * S, 1.4 * S); fl.rotation.y = Math.PI; g.add(fl);
    // mắt thuyền
    for (const sd of [-1, 1]) { const eye = new THREE.Mesh(new THREE.CircleGeometry(.5 * S, 14), new THREE.MeshBasicMaterial({ color: '#fff' })); eye.position.set(L * .4, Hh * .72 + rise * .22, sd * (Wd * .28 + .02)); eye.rotation.y = sd > 0 ? 0 : Math.PI; g.add(eye);
      const pu = new THREE.Mesh(new THREE.CircleGeometry(.24 * S, 10), new THREE.MeshBasicMaterial({ color: '#111' })); pu.position.copy(eye.position); pu.position.z += sd * .02; pu.rotation.y = eye.rotation.y; g.add(pu); }
    // lửa + khói
    const fire = new THREE.Group(); const flames = [];
    for (let k = 0; k < 6; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(1.1 * S, 3.2 * S, 5), k % 2 ? fireMat : fireMat2); c.position.set(-L * .28 + k * 3.2 * S, deckY + 2.4 * S, ((k % 3) - 1) * 2 * S); fire.add(c); flames.push(c); }
    const puffs = []; for (let k = 0; k < 6; k++) { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(2.2 * S, 0), smokeMat()); fire.add(m); puffs.push(m); }
    fire.visible = false; g.add(fire);
    g.userData = { S, L, deckY, fire, flames, puffs, wake: null };
    return g;
  }
  function vietBoat(S = 1.4) {
    const g = new THREE.Group(), L = 13 * S, Wd = 2.9 * S, Hh = 1.1 * S;
    g.add(hullMesh(L, Wd, Hh, .34, 1.6 * S, .45));
    g.add(box(L * .84, .12, Wd * .72, '#c8a066', 0, Hh * .85, 0));
    const arch = new THREE.Mesh(new THREE.CylinderGeometry(1.3 * S, 1.3 * S, L * .38, 10, 1, true, 0, Math.PI), new THREE.MeshStandardMaterial({ color: '#c7a15a', flatShading: true, side: THREE.DoubleSide, roughness: 1 }));
    arch.rotation.set(0, 0, Math.PI / 2); arch.rotation.order = 'ZYX'; arch.rotateX(Math.PI / 2); arch.position.set(-L * .12, Hh * .9, 0); arch.castShadow = true; g.add(arch);
    const fl = flag('#c8312b', L * .34, Hh + 3.6 * S, 0, 2.1 * S, 1.3 * S); g.add(fl);
    const mast = new THREE.Mesh(new THREE.CylinderGeometry(.08, .1, 4.2 * S, 5), std('#5b3d26')); mast.position.set(L * .34, Hh + 1.9 * S, 0); g.add(mast);
    // tàu lá ngụy trang
    for (let k = 0; k < 4; k++) { const l = new THREE.Mesh(new THREE.ConeGeometry(.9, 2.6, 5), std(rnd() < .5 ? '#3f8a3b' : '#52a043')); l.position.set((rnd() - .5) * L * .8, Hh + 1.1, (rnd() < .5 ? -1 : 1) * Wd * .55); l.scale.y = 1 + rnd(); l.castShadow = true; g.add(l); }
    g.userData = { S, L, Hh };
    return g;
  }
  function fleeBoat() { const g = vietBoat(.9); g.traverse(o => { if (o.isMesh && o.material && o.material.color && !o.material.vertexColors && o.userData.flag) o.material.color.set('#27406e'); }); g.visible = false; return g; }

  // ---------- đội hình theo "giờ câu chuyện" s
  const GRAIN = [0, 1, 2, 3].map(i => { const g = grainShip(i === 0 ? 1.05 : .95); scene.add(g); return { g, i, ph: i * 1.7, lane: [0, -3.2, 2.8, -1.6][i], sinkAt: [20.5, 23.5, 26.5, 29.5][i] }; });
  const VIET = [[-34, -22, 1], [4, -26, 1], [46, -18, 1], [-12, 22, -1], [32, 26, -1], [72, 20, -1], [100, -22, 1]].map(([hx, hz, side], j) => {
    const g = vietBoat(1.0); scene.add(g); return { g, j, hx, hz, side, ph: j * 1.3 };
  });
  const FLEE = fleeBoat(); scene.add(FLEE);

  // ---------- nhân vật 2D (billboard + đổ bóng 2 tông)
  const VSOLD = { name: 'Quân Đại Việt', hat: { type: 'vhelm', color: '#8a6a2a' }, hair: null, glasses: null, mustache: null, outfit: { type: 'armor', coat: '#a9262c', accent: '#f2c14e' }, body: { width: 1, belly: 0 }, leg: '#2a1a14' };
  const YSOLD = { name: 'Quân Nguyên', hat: { type: 'mongol', color: '#5a4630' }, hair: null, glasses: null, mustache: '#222', outfit: { type: 'armor', coat: '#34456b', accent: '#c9a24a' }, body: { width: 1.05, belly: 0 }, leg: '#1a2030' };
  async function tex(def, S) {
    const svg = drawCharacter(def, { t: 0.3, ...S }).replace('width="100%" height="100%"', 'width="512" height="1024"');
    const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await img.decode();
    const c = document.createElement('canvas'); c.width = 512; c.height = 1024; c.getContext('2d').drawImage(img, 0, 0, 512, 1024);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
  }
  const SUN2D = new THREE.Vector2(-0.62, 0.78);
  function spriteMat(map) {
    const mat = new THREE.ShaderMaterial({
      uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { map: { value: map }, texel: { value: new THREE.Vector2(1 / 512, 1 / 1024) }, sun: { value: SUN2D },
        sunCol: { value: new THREE.Color('#fff0cf') }, shadeCol: { value: new THREE.Color('#8d86c0') }, rimCol: { value: new THREE.Color('#ffcf85') }, bounce: { value: new THREE.Color('#8fc7c0') }, tint: { value: new THREE.Color('#ffffff') } }]),
      vertexShader: `varying vec2 vUv;\n#include <fog_pars_vertex>\nvoid main(){ vUv = uv; vec4 mvPosition = modelViewMatrix * vec4(position,1.0); gl_Position = projectionMatrix * mvPosition;\n#include <fog_vertex>\n}`,
      fragmentShader: `uniform sampler2D map; uniform vec2 texel; uniform vec2 sun; uniform vec3 sunCol; uniform vec3 shadeCol; uniform vec3 rimCol; uniform vec3 bounce; uniform vec3 tint; varying vec2 vUv;\n#include <fog_pars_fragment>\nvoid main(){\n  vec4 c = texture2D(map, vUv); if (c.a < 0.04) discard;\n  float aL = texture2D(map, vUv - vec2(texel.x*9.0,0.0)).a, aR = texture2D(map, vUv + vec2(texel.x*9.0,0.0)).a;\n  float aD = texture2D(map, vUv - vec2(0.0,texel.y*9.0)).a, aU = texture2D(map, vUv + vec2(0.0,texel.y*9.0)).a;\n  vec2 n2 = normalize(vec2(aL - aR, aD - aU) + vec2(1e-4));\n  float edge = clamp(length(vec2(aR - aL, aU - aD)) * 1.1, 0.0, 1.0);\n  float facing = dot(n2, sun);\n  float x = (vUv.x - 0.5) * 2.0;\n  float lit = smoothstep(-0.25, 0.45, -x * sun.x * 1.1 + facing * edge * 0.6 + 0.12);\n  vec3 col = c.rgb * mix(shadeCol, sunCol, lit) * tint;\n  col = mix(col, col * bounce * 1.05, smoothstep(0.16, 0.0, vUv.y) * 0.55);\n  float rim = clamp(facing * edge * 1.6, 0.0, 1.0);\n  col += rimCol * rim * 0.62 * c.a;\n  gl_FragColor = vec4(col, c.a);\n  #include <tonemapping_fragment>\n  #include <colorspace_fragment>\n  #include <fog_fragment>\n}`,
      transparent: true, side: THREE.DoubleSide, fog: true });
    mat.map = map; mat.alphaTest = .5; return mat;
  }
  const blobTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, 'rgba(10,10,20,.55)'); g.addColorStop(1, 'rgba(10,10,20,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const bills = [];
  function bill(t, h, o = {}) {
    const geo = new THREE.PlaneGeometry(h * .5, h); geo.translate(0, h / 2 - h * .035, 0);
    const mt = spriteMat(t); const m = new THREE.Mesh(geo, mt); m.castShadow = true; m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: .5 });
    scene.add(m); const b = { m, h, ph: o.ph || 0, follow: o.follow || null, off: o.off || [0, 0, 0], mat: mt, alt: o.alt || null, base: t, flip: !!o.flip, vis: o.vis || (() => true), hop: o.hop || 0 }; bills.push(b); return b;
  }
  const T = {
    kd: await tex(CAST.khanhdu, { expr: 'determined', pose: 'point', facing: 0 }),
    kd2: await tex(CAST.khanhdu, { expr: 'proud', pose: 'cheer', facing: 0 }),
    vh: await tex(CAST.vanho, { expr: 'smug', pose: 'hips', facing: 0 }),
    vh2: await tex(CAST.vanho, { expr: 'shock', pose: 'shock', facing: 0 }),
    v1: await tex(VSOLD, { expr: 'determined', pose: 'idle', facing: 0 }),
    v2: await tex(VSOLD, { expr: 'angry', pose: 'cheer', facing: 0 }),
    y1: await tex(YSOLD, { expr: 'happy', pose: 'idle', facing: 0 }),
    y2: await tex(YSOLD, { expr: 'shock', pose: 'shock', facing: 0 }),
    y3: await tex(YSOLD, { expr: 'scared', pose: 'facepalm', facing: 0 }),
  };
  // Trần Khánh Dư đứng trên boong thuyền Việt số 1; Trương Văn Hổ đứng đài chỉ huy thuyền lương dẫn đầu
  const BKD = bill(T.kd, 8.2, { follow: ['v', 1], off: [-1.5, 1.2, 0], alt: T.kd2 });
  const BVH = bill(T.vh, 7.4, { follow: ['g', 0], off: [-8.0, 6.3, 0], alt: T.vh2 });
  for (const [j, ox] of [[0, -1], [0, 2], [1, 3.4], [2, -1], [2, 3], [3, 0], [4, 1], [5, -1], [6, 1]]) bill(j % 2 ? T.v1 : T.v2, 5.0, { follow: ['v', j], off: [ox * .8, 1.0, ((ox + 3) % 2) ? .6 : -.6], ph: j + ox, hop: .25, alt: T.v2 });
  for (const [i, ox, oz] of [[0, 2, 1.4], [0, -3, -1.6], [1, 4, 1.8], [1, -2, -1.2], [1, -5, 1.2], [2, 3, -1.8], [2, -4, 1.4], [3, 2, 1.2], [3, -3, -1.6]]) bill([T.y1, T.y2, T.y3][(i + Math.abs(ox)) % 3], 5.2, { follow: ['g', i], off: [ox, 3.9 + (i % 2) * .5, oz * .6], ph: i + ox, alt: T.y2 });

  // ---------- mũi tên + bao gạo nổi
  const arrowGeo = new THREE.CylinderGeometry(.05, .05, 2.4, 4).rotateX(Math.PI / 2);
  const arrows = Array.from({ length: 36 }, (_, k) => { const m = new THREE.Mesh(arrowGeo, std('#2a1a10')); m.visible = false; scene.add(m); return { m, k, from: k % VIET.length, to: k % 4, ph: rnd() }; });
  const sacks = Array.from({ length: 40 }, (_, k) => { const m = new THREE.Mesh(new THREE.BoxGeometry(1.6, .8, 1.1), std(['#d9c493', '#c9b17a', '#e3d3a6'][k % 3])); m.visible = false; m.castShadow = true; scene.add(m); return { m, k, ship: k % 4, ox: (rnd() - .5) * 16, oz: (rnd() - .5) * 8, ph: rnd() * 6 }; });
  const splashes = Array.from({ length: 12 }, (_, k) => { const m = new THREE.Mesh(new THREE.RingGeometry(.6, 1.2, 14), new THREE.MeshBasicMaterial({ color: '#fff', transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false })); m.rotation.x = -Math.PI / 2; scene.add(m); return { m, k, ship: k % 4, ph: rnd() * 5 }; });

  // ---------- cập nhật
  const tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3();
  const convoyX = (s, i) => 78 - 3.7 * Math.min(s, 16) - .45 * Math.max(0, s - 16) + i * 25;
  function placeGrain(s, t) {
    GRAIN.forEach(o => {
      const { g, i } = o, x = convoyX(s, i), z = o.lane + Math.sin(s * .2 + i) * .3;
      const sink = sm(o.sinkAt - 3, o.sinkAt + 5, s), fireK = sm(o.sinkAt - 7, o.sinkAt - 3, s) * (1 - sm(o.sinkAt + 3, o.sinkAt + 5, s));
      g.position.set(x, WATER_Y - .8 * g.userData.S + .12 * Math.sin(t * 1.7 + o.ph) - sink * 6.2, z);
      g.rotation.set(.03 * Math.sin(t * 1.3 + o.ph) + sink * .12, .06, .025 * Math.sin(t * 1.1 + o.ph * 2) + sink * (i % 2 ? .62 : -.62));
      const u = g.userData; u.fire.visible = fireK > .02 && sink < .98;
      if (u.fire.visible) {
        u.flames.forEach((f, k) => { const q = .75 + .35 * Math.sin(t * 12 + k * 1.9 + i); f.scale.set(q, .7 + .6 * q * fireK, q); f.visible = (k + i) % 6 < 2 + Math.round(fireK * 4); });
        u.puffs.forEach((p, k) => { const kk = ((t * .5 + k / 6 + i * .17) % 1); p.position.set(-u.L * .2 + (k - 3) * 1.6 + kk * 5, u.deckY + 3 + kk * 14, (k % 3 - 1) * 1.4); p.scale.setScalar(.6 + kk * 2.4); p.material.opacity = .62 * fireK * (1 - kk); });
      }
    });
  }
  function placeViet(s, t) {
    VIET.forEach(o => {
      const emerge = sm(10.5 + o.j * .5, 15.5 + o.j * .4, s), cx = convoyX(Math.min(s, 20), 0) + 6 + o.j * 7 - 12 - Math.max(0, s - 22) * 3.2 * (o.j % 3 === 0 ? 1 : .6);
      const ax = lerp(o.hx, cx, emerge), az = lerp(o.hz, o.side * (9 + (o.j % 3) * 2.4), emerge);
      o.g.position.set(ax, WATER_Y - .35 + .1 * Math.sin(t * 1.5 + o.ph), az);
      o.g.rotation.set(0, Math.PI, .02 * Math.sin(t * 1.2 + o.ph));
    });
  }
  function placeFlee(s, t) {
    const k = sm(24.5, 34, s); FLEE.visible = s >= 24.5;
    if (FLEE.visible) { const g0 = GRAIN[0].g.position; FLEE.position.set(g0.x - 6 - k * 70, WATER_Y - .1 + .08 * Math.sin(t * 2), g0.z - k * 28); FLEE.rotation.y = Math.PI * .5 + .6 * k; }
  }
  function placeArrows(s) {
    arrows.forEach(a => {
      const on = s > 15.5 && s < 29, k = ((s * 1.15 + a.ph) % 1); a.m.visible = on;
      if (!on) return;
      const f = VIET[a.from].g.position, to = GRAIN[a.to].g.position;
      tmp.set(f.x, f.y + 3, f.z); tmp2.set(to.x + (a.k % 5 - 2) * 2, to.y + 4, to.z);
      a.m.position.lerpVectors(tmp, tmp2, k); a.m.position.y += Math.sin(k * Math.PI) * 9;
      const k2 = Math.min(1, k + .03); const nx = tmp.clone().lerp(tmp2, k2); nx.y += Math.sin(k2 * Math.PI) * 9; a.m.lookAt(nx);
      if (GRAIN[a.to].g.position.y < -4) a.m.visible = false;
    });
  }
  function placeSacks(s, t) {
    sacks.forEach(o => { const sa = GRAIN[o.ship]; const sinkT = sa.sinkAt + 2.5; o.m.visible = s > sinkT; if (!o.m.visible) return; const k = sm(sinkT, sinkT + 1.2, s), dr = (s - sinkT) * .18; o.m.position.set(convoyX(s, o.ship) + o.ox + dr * 3, WATER_Y + .1 + (1 - k) * 2.5 + .12 * Math.sin(t * 1.6 + o.ph), sa.lane + o.oz + dr); o.m.rotation.set(.2 * Math.sin(t + o.ph), o.ph, .2 * Math.cos(t * 1.3 + o.ph)); });
    splashes.forEach(o => { const sa = GRAIN[o.ship], dt = s - (sa.sinkAt - 1 + (o.k % 3) * .7); const on = dt > 0 && dt < 2.2; o.m.material.opacity = on ? .7 * (1 - dt / 2.2) : 0; if (on) { o.m.position.set(convoyX(s, o.ship) + (o.k % 4 - 1.5) * 4, WATER_Y + .2, sa.lane + (o.k % 3 - 1) * 3); o.m.scale.setScalar(1 + dt * 3); } });
  }
  function placeBills(s, t) {
    const panic = sm(14, 20, s);
    for (const b of bills) {
      const [kind, idx] = b.follow;
      const host = kind === 'g' ? GRAIN[idx].g : VIET[idx].g;
      tmp.set(b.off[0], b.off[1], b.off[2]).applyEuler(host.rotation).add(host.position);
      b.m.position.copy(tmp);
      const sunk = kind === 'g' && GRAIN[idx].g.position.y < -3.5; b.m.visible = !sunk;
      if (b === BVH && s >= 24.5) { b.m.position.copy(FLEE.position); b.m.position.y += .9; b.m.visible = true; }
      if (b.hop) b.m.position.y += b.hop * Math.abs(Math.sin(t * 5 + b.ph));
      if (kind === 'g' && panic > .3) b.m.position.x += Math.sin(t * 9 + b.ph) * .12 * panic;
      b.m.rotation.y = Math.atan2(cam.position.x - b.m.position.x, cam.position.z - b.m.position.z);
      const alt = b.alt && ((kind === 'v' && s > 12.5) || (kind === 'g' && panic > .5)); const want = alt ? b.alt : b.base; if (b.mat.uniforms.map.value !== want) { b.mat.uniforms.map.value = want; b.mat.map = want; b.m.customDepthMaterial.map = want; }
      b.m.scale.set(1, 1 + .012 * Math.sin(t * 3 + b.ph), 1);
    }
  }

  function render({ t = 0, s = 0, pos = [-10, 9, 46], look = [30, 4, 0], fov = 58 } = {}) {
    animateSea(t);
    cam.fov = fov; cam.updateProjectionMatrix(); cam.position.set(...pos); cam.lookAt(...look);
    placeGrain(s, t); placeViet(s, t); placeFlee(s, t); placeArrows(s); placeSacks(s, t); placeBills(s, t);
    scene.traverse(o => { if (o.userData.flag) { const pa = o.geometry.attributes.position, w = o.userData.w; if (!o.userData.base) o.userData.base = pa.array.slice(); for (let i = 0; i < pa.count; i++) { const x = o.userData.base[i * 3]; pa.setZ(i, Math.sin(t * 5 + x * 1.6 + o.position.x) * .18 * (x / w)); } pa.needsUpdate = true; } });
    renderer.render(scene, cam);
    return renderer.domElement.toDataURL('image/jpeg', .9);
  }
  return { render, canvas: renderer.domElement };
}
