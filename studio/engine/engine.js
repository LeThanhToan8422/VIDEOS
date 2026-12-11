// Episode engine: layout (header / stage / captions / hosts / progress), background, segment scheduling.
import { SCENES_WAR, labels, vign } from './scenes_war.js';
import { wi } from './war.js';
const SCENES = { ...SCENES_WAR };
import { C, T, R, ic, clamp, lerp, eo3, eio, FONT } from './lib.js';
import { drawCharacter } from '../characters/rig.js';
import { CAST } from '../characters/cast.js';

const q = new URLSearchParams(location.search);
const EP = q.get('ep');
const TL = await (await fetch(`/build/${EP}/timeline.json`)).json();
const PLAN = (await import(`/episodes/${EP}/plan.js`)).PLAN;
const BR = (await import(`/episodes/${EP}/plan.js`)).BRAND;

// ---- cảnh 3D (tùy chọn theo tập: BRAND.three = true): nhân vật 2D đứng trong thế giới 3D low-poly
if (BR.three) {
  const W3 = await (await import('/studio/engine3d/vandon.js')).init({ W: 1080, H: 1000 });
  const mix = (a, b, e) => a.map((v, i) => v + (b[i] - v) * e);
  SCENES.three = (c, p) => {
    const e = eio(c.u), cm = p.cam, pos = mix(cm.p0, cm.p1 || cm.p0, e), look = mix(cm.l0, cm.l1 || cm.l0, e), sk = p.shake || 0;
    if (sk) { pos[0] += Math.sin(c.t * 41) * sk; pos[1] += Math.cos(c.t * 37) * sk; }
    const s = p.s[0] + (p.s[1] - p.s[0]) * c.u;
    const url = W3.render({ t: c.t, s, pos, look, fov: cm.fov || 58 });
    return `<image href="${url}" x="0" y="0" width="1080" height="1000" preserveAspectRatio="none"/>` + vign(0.4) + labels(c, p);
  };
}
const bg = document.getElementById('bg'), scene = document.getElementById('scene'), hud = document.getElementById('hud');
const cap = document.getElementById('cap'), chars = document.getElementById('chars');

// ---- timeline lookups
const beatById = {}; TL.beats.forEach(b => beatById[b.id] = b);
const segs = PLAN.map(s => ({ ...s, t0: beatById[s.from].start, t1: beatById[s.to].end, ids: Array.from({ length: s.to - s.from + 1 }, (_, i) => s.from + i) }));
function segAt(t) { let r = segs[0]; for (const s of segs) if (t >= s.t0) r = s; return r; }
const partAt = t => { let p = TL.parts[0]; for (const x of TL.parts) if (t >= x.start) p = x; return p; };

// ---- hosts (lower third characters)
const HC = BR.hosts || { L: { cast: 'hungdao', label: 'ĐẠI VIỆT', col: '#f2c14e' }, R: { cast: 'omanhi', label: 'QUÂN XÂM LƯỢC', col: '#e59a8a' } };
const HOSTS = { L: { cast: HC.L.cast, x: 90, facing: 0.45, flip: false }, R: { cast: HC.R.cast, x: 560, facing: -0.45, flip: false } };
const hostDiv = {}; for (const k of ['L', 'R']) { const d = document.createElement('div'); d.style.cssText = 'position:absolute;width:440px;height:560px;bottom:-130px;filter:drop-shadow(0 12px 14px rgba(0,0,0,.45))'; chars.appendChild(d); hostDiv[k] = d; }
const MOODS = { neutral: ['neutral', 'smug'], think: ['confused', 'suspicious'], shock: ['shock', 'shock'], happy: ['happy', 'proud'], worried: ['worried', 'scared'], serious: ['determined', 'determined'], tired: ['tired', 'worried'], hungry: ['smug', 'tired'],
  // series lịch sử: [chủ tướng Đại Việt, tướng địch]
  plot: ['determined', 'smug'], scheme: ['smug', 'neutral'], doom: ['determined', 'scared'], crash: ['proud', 'shock'], lose: ['happy', 'sad'], grim: ['determined', 'suspicious'] };
const POSE = { neutral: ['idle', 'idle'], think: ['think', 'crossed'], shock: ['shock', 'shock'], happy: ['cheer', 'thumb'], worried: ['facepalm', 'hips'], serious: ['hips', 'crossed'], tired: ['slump', 'slump'], hungry: ['hips', 'slump'],
  plot: ['hips', 'crossed'], scheme: ['point', 'idle'], doom: ['hips', 'shock'], crash: ['cheer', 'facepalm'], lose: ['cheer', 'slump'], grim: ['point', 'hips'] };

function drawBgHist(t) {
  let s = `<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0a18"/><stop offset=".55" stop-color="#1c1228"/><stop offset="1" stop-color="#3a1722"/></linearGradient><radialGradient id="v"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#g)"/>`;
  s += `<circle cx="900" cy="1380" r="260" fill="#8f1f24" opacity=".22"/>`;
  for (let i = 0; i < 18; i++) { const x = (i * 83 + Math.sin(t * 0.3 + i) * 40) % 1080, y = 1900 - (((i * 173 + t * (24 + (i % 5) * 9)) % 2000)), r = 2 + (i % 4); s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#ffb25c" opacity="${0.18 + (i % 3) * 0.07}"/>`; }
  s += `<path d="M0 1500 Q540 1450 1080 1500 V1920 H0Z" fill="#150c16" opacity=".92"/><path d="M0 1500 Q540 1450 1080 1500" fill="none" stroke="${C.gold}" stroke-width="4" opacity=".55"/><rect width="1080" height="1920" fill="url(#v)"/>`;
  bg.innerHTML = s;
}
function drawBg(t) {
  if (BR.theme === 'history') return drawBgHist(t);
  let s = `<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.bg1}"/><stop offset="1" stop-color="${C.bg2}"/></linearGradient><radialGradient id="v"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#g)"/>`;
  for (let i = 0; i < 14; i++) { const x = (i * 97 + Math.sin(t * 0.2 + i) * 30) % 1080, y = ((i * 211 - t * (10 + (i % 4) * 4)) % 2100 + 2100) % 2100 - 100, sz = 40 + (i % 5) * 20; s += `<text x="${x}" y="${y}" font-family="${FONT}" font-size="${sz}" fill="${C.gold}" opacity=".06" font-weight="900">${['₫', '$', '%', '＋', '＝'][i % 5]}</text>`; }
  s += `<path d="M0 1500 Q540 1440 1080 1500 V1920 H0Z" fill="#0b1a38" opacity=".9"/><path d="M0 1500 Q540 1440 1080 1500" fill="none" stroke="${C.gold}" stroke-width="4" opacity=".5"/><rect width="1080" height="1920" fill="url(#v)"/>`;
  bg.innerHTML = s;
}

window.renderAt = (t) => {
  if (BR.bare) bg.innerHTML = ''; else drawBg(t);
  const sg = segAt(t), lt = t - sg.t0, d = sg.t1 - sg.t0;
  const ctx = { t, lt, d, u: clamp(lt / d), n: sg.ids.length, step: 0 };
  if (BR.bare) { ctx.lt = t; ctx.d = TL.total; ctx.u = clamp(t / TL.total); }
  const rel = sg.ids.map(id => beatById[id].start - sg.t0);
  for (let i = 0; i < rel.length; i++) if (lt >= rel[i]) ctx.step = i;
  ctx.st = i => (i < 0 || i >= rel.length) ? d : rel[i];
  ctx.at = i => (i < 0 || i >= rel.length || lt < rel[i]) ? -1 : lt - rel[i];
  const enter = eo3(lt / 0.4), leave = clamp((d - lt) / 0.2);
  let body = '';
  try { body = SCENES[sg.scene](ctx, sg.params || {}); let ui = ''; if (sg.cam) { body = body.replace(/<!--UI-->([\s\S]*?)<!--\/UI-->/g, (m, g) => { ui += g; return ''; }); }
    if (sg.cam) { const cm = sg.cam, e = eio(ctx.u), z0 = cm.z ? cm.z[0] + (cm.z[1] - cm.z[0]) * e : 1, pl = cm.pulse && ctx.lt >= (cm.pulse.from || 0) ? cm.pulse.amp * Math.exp(-(((ctx.lt - (cm.pulse.from || 0)) % cm.pulse.every)) * 9) : 0, z = z0 * (1 + pl), px = cm.x ? cm.x[0] + (cm.x[1] - cm.x[0]) * e : 0, py = cm.y ? cm.y[0] + (cm.y[1] - cm.y[0]) * e : 0, sk = cm.shake ? cm.shake * (cm.from == null || ctx.lt >= cm.from ? 1 : 0) : 0; body = `<g transform="translate(540 500) scale(${z}) translate(${-540 + px + Math.sin(t * 53) * sk} ${-500 + py + Math.cos(t * 47) * sk})">${body}</g>${ui}`; } } catch (e) { body = `<text x="40" y="80" fill="red" font-size="30">${sg.scene}: ${e.message}</text>`; console.log('scene error', sg.scene, e.message); }
  if (BR.bare) { document.getElementById('stage').style.background = '#000'; scene.innerHTML = `<g>${body}</g>`; hud.innerHTML = ''; cap.textContent = ''; for (const k of ['L', 'R']) hostDiv[k].style.display = 'none'; document.getElementById('stage').style.opacity = clamp((TL.total - t) / 0.4); return; }
  scene.innerHTML = `<defs><clipPath id="stg"><rect width="1080" height="1000"/></clipPath></defs><g transform="translate(0 ${230 + (1 - enter) * 50})" opacity="${enter * (0.3 + 0.7 * leave)}"><g clip-path="url(#stg)">${body}</g></g>`;

  // ---- HUD: header, segment tag, progress
  const part = partAt(t);
  const AC = BR.accent || C.gold;
  let h = `<g transform="translate(60 92)">${wi('flag', 14, -4, 0.52)}${T(50, 14, BR.name, { size: 34, fill: C.gold, anchor: 'start', stroke: C.ink, sw: 10 })}</g>`;
  h += T(1020, 84, BR.epLabel || `TẬP ${BR.epNo}`, { size: 30, fill: C.ivory, anchor: 'end', weight: 900, ls: 3 });
  h += T(1020, 124, BR.series, { size: 18, fill: C.slate, anchor: 'end', weight: 700, ls: 1 });
  h += `<rect x="60" y="150" width="${960}" height="6" rx="3" fill="rgba(255,255,255,.1)"/><rect x="60" y="150" width="${960 * clamp(t / TL.total)}" height="6" rx="3" fill="${AC}"/>`;
  if (part) h += `<g><rect x="60" y="176" width="${Math.min(960, 48 + (`PHẦN ${part.part} · ${part.title}`).length * 14.5)}" height="42" rx="21" fill="rgba(246,196,83,.16)" stroke="${C.gold}" stroke-width="2"/>${T(80, 205, `PHẦN ${part.part} · ${part.title}`, { size: 22, fill: C.gold, anchor: 'start', weight: 800 })}</g>`;
  if (sg.tag) h += `<g transform="translate(1020 176)" opacity="${enter}"><rect x="${-(36 + sg.tag.length * 16)}" y="0" width="${36 + sg.tag.length * 16}" height="42" rx="21" fill="${C.coral}" stroke="${C.ink}" stroke-width="4"/>${T(-(18 + sg.tag.length * 8), 30, sg.tag, { size: 22, fill: C.navy, weight: 900, ls: 1 })}</g>`;
  hud.innerHTML = h;

  // ---- hosts
  const mood = MOODS[sg.mood || 'neutral'] || MOODS.neutral, pose = POSE[sg.mood || 'neutral'] || POSE.neutral;
  for (const [k, i] of [['L', 0], ['R', 1]]) {
    if (sg.hosts === false || sg.hide) { hostDiv[k].style.display = 'none'; continue; }
    const H = HOSTS[k]; hostDiv[k].style.display = 'block'; hostDiv[k].style.left = H.x + 'px';
    hostDiv[k].innerHTML = `<div style="position:absolute;left:50%;top:-6px;transform:translateX(-50%);background:${HC[k].col};color:#0d1b36;font:900 26px 'Segoe UI Black',sans-serif;padding:4px 18px;border-radius:20px;border:4px solid #101010;white-space:nowrap">${HC[k].label}</div>` + drawCharacter(CAST[H.cast], { t: t + i * 0.9, expr: mood[i], pose: pose[i], facing: H.facing, flip: H.flip });
  }

  // ---- captions: 2-3 word chunks with pop
  let text = '', age = 1; for (const c of TL.chunks) if (t >= c.s && t < c.e) { text = c.text; age = t - c.s; }
  cap.textContent = text; cap.style.transform = `scale(${1 + 0.14 * Math.exp(-age * 16) * Math.cos(age * 26)})`;
  document.getElementById('stage').style.opacity = clamp(t / 0.3) * clamp((TL.total - t) / 0.7);
};
window.TL = TL;
window.KEEP = await Promise.all((BR.assets || []).map(async u => { const i = new Image(); i.src = u; try { await i.decode(); } catch (e) {} return i; }));
window.ready = true;
