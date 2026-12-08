h = open('scene.html', encoding='utf-8').read()
if '"three/addons/"' not in h:
    h = h.replace('"three":"/node_modules/three/build/three.module.js"', '"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"')
    open('scene.html', 'w', encoding='utf-8').write(h)

s = open('main.js', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


rep("import { charSVG } from './char.js';", """import { charSVG } from './char.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';""")

rep("const sets = {};", r"""// ---------- procedural textures ----------
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
const speck = (x, w, h, n, a) => { for (let i = 0; i < n; i++) { const g = rng() < 0.5 ? 0 : 255; x.fillStyle = `rgba(${g},${g},${g},${rng() * a})`; x.fillRect(rng() * w, rng() * h, 1 + rng() * 2, 1 + rng() * 2); } };
const BASE = {
  metal: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#c9d1db'; x.fillRect(0, 0, w, h); for (let i = 0; i < 700; i++) { x.fillStyle = `rgba(${rng() < .5 ? 255 : 60},${rng() < .5 ? 255 : 70},${rng() < .5 ? 255 : 80},${rng() * 0.08})`; x.fillRect(0, rng() * h, w, 1 + rng() * 1.5); } speck(x, w, h, 5000, .25); x.strokeStyle = 'rgba(40,50,60,.55)'; x.lineWidth = 3; x.strokeRect(2, 2, w - 4, h - 4); x.strokeStyle = 'rgba(255,255,255,.35)'; x.strokeRect(6, 6, w - 12, h - 12); }),
  concrete: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#b9b2a3'; x.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { const g = rng() < .5 ? 0 : 255; x.fillStyle = `rgba(${g},${g},${g},${rng() * 0.06})`; x.beginPath(); x.arc(rng() * w, rng() * h, 20 + rng() * 80, 0, 7); x.fill(); } speck(x, w, h, 9000, .35); x.strokeStyle = 'rgba(40,35,30,.25)'; x.lineWidth = 2; x.strokeRect(0, 0, w, h); }),
  corrugated: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#8c7a65'; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { const g = x.createLinearGradient(i * 32, 0, i * 32 + 32, 0); g.addColorStop(0, 'rgba(0,0,0,.28)'); g.addColorStop(.5, 'rgba(255,255,255,.14)'); g.addColorStop(1, 'rgba(0,0,0,.28)'); x.fillStyle = g; x.fillRect(i * 32, 0, 32, h); } speck(x, w, h, 7000, .3); for (let i = 0; i < 40; i++) { x.fillStyle = `rgba(110,55,20,${rng() * .15})`; x.fillRect(rng() * w, rng() * h, 4 + rng() * 20, 30 + rng() * 120); } }),
  wood: canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#9a6a3c'; x.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(${rng() < .5 ? 40 : 230},${rng() < .5 ? 20 : 170},${rng() < .5 ? 10 : 110},${rng() * .13})`; x.fillRect(0, rng() * h, w, 1 + rng() * 3); } for (let i = 1; i < 6; i++) { x.fillStyle = 'rgba(30,15,5,.5)'; x.fillRect(0, i * h / 6, w, 2); } }),
  fabric: canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#eadfca'; x.fillRect(0, 0, w, h); speck(x, w, h, 6000, .22); }),
};
function TX(name, rx, ry) { const t = BASE[name].clone(); t.needsUpdate = true; t.repeat.set(rx, ry); return t; }
const texM = (name, rx, ry, color = 0xffffff, o = {}) => { const t = TX(name, rx, ry); return M(color, { map: t, bumpMap: t, bumpScale: 1.6, ...o }); };
const sets = {};""")

rep("return mesh(geo, M(0xc4ccd6, { metalness: 0.75, roughness: 0.38 }));", "return mesh(geo, texM('metal', 0.22, 0.22, 0xffffff, { metalness: 0.7, roughness: 0.42 }));")
rep("const floor = box(80, 0.4, 70, M(0xb9b19f, { roughness: 0.9 }));", "const floor = box(80, 0.4, 70, texM('concrete', 10, 9, 0xffffff, { roughness: 0.85 }));")
rep("const wall = box(70, 22, 1, M(0x7d6d5a, { roughness: 1 }));", "const wall = box(70, 22, 1, texM('corrugated', 7, 1.6, 0xffffff, { roughness: 0.9 }));")
rep("const c = box(s, s, s, M(0x9a6b3a, { roughness: 1 }));", "const c = box(s, s, s, texM('wood', 1, 1, 0xffffff, { roughness: 0.95 }));")
rep("const table = box(7, 0.3, 3, M(0x8a5e34));", "const table = box(7, 0.3, 3, texM('wood', 2, 1, 0xffffff));")
rep("const floor = box(80, 0.4, 60, M(0x4c5a68, { roughness: 0.9 }));", "const floor = box(80, 0.4, 60, texM('concrete', 10, 8, 0x8794a3, { roughness: 0.8 }));")
rep("wall.material = M(0xe9dfcc, { roughness: 0.9, metalness: 0 });", "wall.material = texM('fabric', 0.3, 0.3, 0xffffff, { roughness: 0.9, metalness: 0, bumpScale: 0.5 });")

rep("const clouds = [];", """const glowTex = canvasTex(256, 256, (x, w, h) => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.25, 'rgba(255,240,200,.55)'); g.addColorStop(1, 'rgba(255,220,160,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const sunSprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xfff1c8, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false }));
sunSprite.position.set(700, 520, 520); sunSprite.scale.set(700, 700, 1); sky.add(sunSprite);
const clouds = [];""")

rep("const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.7, 12, 8), B(0xfff4c8)); lamp.position.set(0, 17, -6); hangar.add(lamp);", """const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.7, 12, 8), B(0xfff4c8)); lamp.position.set(0, 17, -6); hangar.add(lamp);
  const rayTex = canvasTex(64, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(255,240,190,.9)'); g.addColorStop(1, 'rgba(255,240,190,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); const gx = x.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,1)'); gx.addColorStop(.5, 'rgba(0,0,0,0)'); gx.addColorStop(1, 'rgba(0,0,0,1)'); x.globalCompositeOperation = 'destination-out'; x.fillStyle = gx; x.fillRect(0, 0, w, h); });
  rayTex.wrapS = rayTex.wrapT = THREE.ClampToEdgeWrapping;
  hangar.userData.rays = [];
  for (let i = 0; i < 6; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(2.2 + rng() * 2, 26), new THREE.MeshBasicMaterial({ map: rayTex, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false })); r.position.set(-9 + i * 2.1, 8, -18 + i * 1.2); r.rotation.set(-0.55, 0, 0.18); r.userData.p = rng() * 6; hangar.add(r); hangar.userData.rays.push(r); }""")

rep("const hemi = new THREE.HemisphereLight", r"""const composer = new EffectComposer(renderer);
composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, cam));
const gtao = new GTAOPass(scene, cam, W, H); gtao.output = GTAOPass.OUTPUT.Default;
gtao.updateGtaoMaterial({ radius: 0.9, distanceExponent: 1.5, thickness: 1.5, scale: 1.1, samples: 12 });
gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 12 });
composer.addPass(gtao);
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.38, 0.7, 0.88); composer.addPass(bloom);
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
const hemi = new THREE.HemisphereLight""")

rep("const lookAt = (px, py, pz, lx, ly, lz, fov = 50, roll = 0) => { cam.position.set(px, py, pz);", "let focusD = 10;\nconst lookAt = (px, py, pz, lx, ly, lz, fov = 50, roll = 0) => { focusD = Math.hypot(px - lx, py - ly, pz - lz); cam.position.set(px, py, pz);")

rep("  renderer.render(scene, cam);\n", """  const sk = sets.sky.visible; dust.visible = !sk;
  bokeh.uniforms.focus.value = focusD; bokeh.uniforms.aperture.value = sk ? 0.00008 : (sets.hangar.visible ? 0.0007 : 0.00045);
  if (sets.hangar.visible) sets.hangar.userData.rays.forEach(r => { r.material.opacity = 0.16 + 0.07 * Math.sin(t * 0.9 + r.userData.p); });
  updateDust(t); grade.uniforms.time.value = (t * 37.3) % 100;
  bloom.strength = sk ? 0.3 : 0.4;
  composer.render();
""")
open('main.js', 'w', encoding='utf-8').write(s)
print('patched')
