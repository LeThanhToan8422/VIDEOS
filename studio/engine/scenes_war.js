// Scene components for the history series (battles). Contract: (ctx, params) => SVG in a 1080 x 1000 stage.
// ctx = { t, lt, d, u, n, step, at(i), st(i) }   at(i) = seconds since beat i began (-1 if not yet), st(i) = local start time of beat i
import { C, T, P, R, G, wrap, clamp, lerp, eo3, eio, eob, prog, FONT } from './lib.js';
import { drawCharacter } from '../characters/rig.js';
import { CAST } from '../characters/cast.js';
import { STYLE_HAN, H, rnd, cloud, flame, smoke, yuanShip, vietBoat, stake, hut, tree, soldier, flag, waves, drum, WI, wi } from './war.js';

const ink = H.ink;
const pop = (s, d = 0.45) => (s < 0 ? 0 : eob(s / d));
const fade = (s, d = 0.4) => (s < 0 ? 0 : clamp(s / d));
const charAt = (def, st, x, y, w, h) => drawCharacter(def, st).replace('width="100%" height="100%"', `x="${x}" y="${y}" width="${w}" height="${h}"`);
const UI = s => `<!--UI-->${s}<!--/UI-->`;
const TX = (x, y, s, o = {}) => T(x, y, s, { stroke: ink, sw: 12, ...o });

// keyed value over beats: keys = [{at, v, to?, dur?}]; ramps v -> to (default: next key's v) across the beat interval
function keyed(c, keys, dflt = 0) {
  if (!keys || !keys.length) return dflt;
  let i = -1; for (let k = 0; k < keys.length; k++) if (c.lt >= c.st(keys[k].at)) i = k;
  if (i < 0) return keys[0].v;
  const k = keys[i], nx = keys[i + 1], t0 = c.st(k.at), t1 = nx ? c.st(nx.at) : c.d;
  const to = k.to ?? (nx ? nx.v : k.v);
  return lerp(k.v, to, eio(clamp((c.lt - t0) / Math.max(0.05, k.dur ?? (t1 - t0)))));
}
// text overlays: labels [{at, text, slot, y, size, fill, max}] (newest of each slot wins)
export function labels(c, p) {
  const slots = {};
  for (const l of p.labels || []) { const a = c.at(l.at) - (l.dl || 0); if (a >= 0) { const sl = l.slot ?? 0; if (!slots[sl] || c.st(l.at) >= slots[sl].st) slots[sl] = { ...l, a, st: c.st(l.at) + (l.dl || 0) }; } }
  let s = '';
  for (const l of Object.values(slots)) {
    const k = pop(l.a, 0.4), size = l.size || 50, lines = wrap(l.text, l.max || 20), y0 = l.y ?? 90;
    const bw = Math.max(...lines.map(x => x.length)) * size * 0.56 + 60, bh = lines.length * size * 1.18 + 28;
    s += `<g opacity="${clamp(k)}" transform="translate(0 ${(1 - clamp(k)) * -24})">${l.box === false ? '' : R(540 - bw / 2, y0 - size - 6, bw, bh, 22, 'rgba(10,8,20,.62)', { stroke: l.edge || H.gold, sw: 3 })}${lines.map((x, i) => TX(540, y0 + i * size * 1.18, x, { size, fill: l.fill || H.ivory || C.ivory, sw: 9 })).join('')}</g>`;
  }
  return UI(s);
}
const sky = (id, c1, c2, y0 = 0, y1 = 520, x = 0, w = 1080) => `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs><rect x="${x}" y="${y0}" width="${w}" height="${y1 - y0}" fill="url(#${id})"/>`;
const hills = (y, col, amp = 60, seed = 1, w = 1080, dx = 0) => { let d = `M${-20 + dx} ${y + 200}`; for (let x = -20; x <= w + 40; x += 40) d += ` L${x + dx} ${y - amp * (0.5 + 0.5 * Math.sin(x / 130 + seed) * Math.cos(x / 70 + seed * 2))}`; return `<path d="${d} V${y + 300} H${-20 + dx}Z" fill="${col}"/>`; };
export const vign = (a = 0.5) => `<defs><radialGradient id="vg"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${a}"/></radialGradient></defs><rect width="1080" height="1000" fill="url(#vg)"/>`;

// ----- the map used by several scenes -----
const PINS = { TL: { x: 300, y: 640, t: 'THĂNG LONG' }, VK: { x: 560, y: 440, t: 'VẠN KIẾP' }, LS: { x: 600, y: 140, t: 'LẠNG SƠN' }, VD: { x: 925, y: 330, t: 'VÂN ĐỒN' }, BD: { x: 790, y: 565, t: 'BẠCH ĐẰNG' } };
const map = (c, p) => {
  const PT = { ...PINS, ...(p.points || {}) };
  const ZK = p.zoom ? p.zoom.k : 1, z = p.zoom && c.at(p.zoom.at) >= 0 ? eio(c.at(p.zoom.at) / 1.6) : 0, tg = PT[p.zoom ? p.zoom.to : 'BD'];
  const k = lerp(1, ZK, z), cx = lerp(540, tg.x, z), cy = lerp(500, tg.y, z);
  let s = `<g transform="translate(540 500) scale(${k}) translate(${-cx} ${-cy})">`;
  s += R(20, 10, 1040, 980, 18, H.paper, { stroke: ink, sw: 8 });
  s += `<defs><linearGradient id="pm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2e4b8"/><stop offset="1" stop-color="#cfb372"/></linearGradient></defs><rect x="28" y="18" width="1024" height="964" rx="14" fill="url(#pm)"/>`;
  s += `<path d="M880 18 Q912 200 862 300 Q930 380 880 470 Q842 560 902 640 Q862 760 782 840 Q742 920 700 982 H1052 V18Z" fill="#5f98a8" opacity=".85"/>`;
  for (let i = 0; i < 9; i++) s += `<path d="M${930 + (i % 3) * 38} ${120 + i * 90} q14 -16 28 0 t28 0" fill="none" stroke="#e6f3f6" stroke-width="4" opacity=".6" stroke-linecap="round"/>`;
  for (const [x, y, r] of [[930, 300, 26], [968, 348, 20], [896, 362, 18], [950, 400, 14]]) s += `<ellipse cx="${x}" cy="${y}" rx="${r * 1.4}" ry="${r}" fill="${H.grass}" stroke="${ink}" stroke-width="4"/>`;
  // rivers
  s += `<path d="M560 440 Q660 470 790 565 Q850 600 900 604" fill="none" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M560 440 Q660 470 790 565 Q850 600 900 604" fill="none" stroke="#4d93b4" stroke-width="13" stroke-linecap="round"/>`;
  s += `<path d="M300 640 Q380 760 520 820 T740 890" fill="none" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M300 640 Q380 760 520 820 T740 890" fill="none" stroke="#4d93b4" stroke-width="13" stroke-linecap="round"/>`;
  s += `<path d="M300 640 Q420 600 560 440" fill="none" stroke="${H.paper3}" stroke-width="6" stroke-dasharray="14 10" opacity=".8"/>`;
  // mountains (north) and forests
  for (const [x, y, sc] of [[120, 120, 1.2], [230, 80, 1], [360, 150, 1.1], [470, 90, 1], [700, 70, 1.3], [800, 140, 1], [160, 280, 1], [330, 300, .9], [90, 430, 1.1], [200, 520, .8]]) s += `<path d="M${x - 62 * sc} ${y + 50 * sc} L${x - 10 * sc} ${y - 36 * sc} L${x + 18 * sc} ${y + 4 * sc} L${x + 42 * sc} ${y - 20 * sc} L${x + 76 * sc} ${y + 50 * sc}Z" fill="#8a7a4e" stroke="${ink}" stroke-width="4" stroke-linejoin="round"/><path d="M${x - 10 * sc} ${y - 36 * sc} L${x - 22 * sc} ${y - 8 * sc} L${x - 6 * sc} ${y - 12 * sc} L${x + 6 * sc} ${y + 2 * sc}Z" fill="#f4ecd2" opacity=".8"/>`;
  for (const [x, y] of [[640, 640], [700, 700], [560, 700], [450, 560], [420, 330], [520, 250], [750, 300], [380, 440]]) s += `<circle cx="${x}" cy="${y}" r="20" fill="${H.grass}" stroke="${ink}" stroke-width="4"/><circle cx="${x + 18}" cy="${y + 8}" r="15" fill="#3f6a45" stroke="${ink}" stroke-width="3.5"/>`;
  // routes
  for (const r of p.routes || []) {
    const a = c.at(r.at) - (r.dl || 0); if (a < 0) continue;
    const A = PT[r.a], B = PT[r.b], mx = (A.x + B.x) / 2 + (r.bend || 0) * (B.y - A.y) / 6, my = (A.y + B.y) / 2 - (r.bend || 0) * (B.x - A.x) / 6;
    const u = eio(a / (r.dur || 1.4)), col = r.col || H.red, d = `M${A.x} ${A.y} Q${mx} ${my} ${B.x} ${B.y}`;
    s += `<path d="${d}" pathLength="1" fill="none" stroke="${ink}" stroke-width="${(r.w || 12) + 8}" stroke-linecap="round" stroke-dasharray="${u} 2"/><path d="${d}" pathLength="1" fill="none" stroke="${col}" stroke-width="${r.w || 12}" stroke-linecap="round" stroke-dasharray="${u} 2"/>`;
    if (u > 0.98) { const ang = Math.atan2(B.y - my, B.x - mx); s += `<path d="M${B.x} ${B.y} l${-Math.cos(ang - 0.5) * 44} ${-Math.sin(ang - 0.5) * 44} M${B.x} ${B.y} l${-Math.cos(ang + 0.5) * 44} ${-Math.sin(ang + 0.5) * 44}" stroke="${ink}" stroke-width="${(r.w || 12) + 8}" stroke-linecap="round" fill="none"/><path d="M${B.x} ${B.y} l${-Math.cos(ang - 0.5) * 44} ${-Math.sin(ang - 0.5) * 44} M${B.x} ${B.y} l${-Math.cos(ang + 0.5) * 44} ${-Math.sin(ang + 0.5) * 44}" stroke="${col}" stroke-width="${r.w || 12}" stroke-linecap="round" fill="none"/>`; }
    if (r.label && u > 0.5) s += TX(mx + (r.lx || 0), my + (r.ly || 0), r.label, { size: 30, fill: col === H.red ? '#ffd0c8' : C.ivory, sw: 9, op: clamp((u - 0.5) * 3) });
  }
  // pins
  for (const q of p.pins || []) {
    const a = c.at(q.at) - (q.dl || 0); if (a < 0) continue; const P0 = PT[q.id], kk = pop(a, 0.5), col = q.col || H.red, pu = (c.t * 1.3) % 1;
    s += `<g transform="translate(${P0.x} ${P0.y})">`;
    if (q.pulse) s += `<circle r="${30 + pu * 70}" fill="none" stroke="${col}" stroke-width="6" opacity="${1 - pu}"/><circle r="${30 + ((pu + 0.5) % 1) * 70}" fill="none" stroke="${col}" stroke-width="5" opacity="${1 - ((pu + 0.5) % 1)}"/>`;
    s += `<g transform="scale(${kk})"><path d="M0 0 C-34 -40 -30 -70 0 -76 C30 -70 34 -40 0 0Z" fill="${col}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><circle cx="0" cy="-48" r="12" fill="#fff" stroke="${ink}" stroke-width="4"/></g>`;
    s += TX(0, 34, q.label || P0.t, { size: q.size || 34, fill: C.ivory, sw: 10, op: clamp(kk) });
    s += '</g>';
  }
  s += '</g>';
  if (p.lamp) s += `<defs><radialGradient id="lamp" cx=".18" cy=".1" r=".9"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".55"/><stop offset=".5" stop-color="#ff9a3c" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs><rect x="20" y="10" width="1040" height="980" rx="18" fill="url(#lamp)"/>`;
  return s;
};

export const SCENES_WAR = {
  // ---------- Cảnh 1: hạm đội xâm lược xuất hiện ----------
  armada(c, p) {
    const u = eio(c.u), t = c.t, vx = 540, vy = 470;
    let s = sky('ska', '#120d22', '#6a2d3c', 0, 480);
    s += `<circle cx="780" cy="330" r="70" fill="#d9825a" opacity=".5"/>`;
    for (let i = 0; i < 6; i++) s += cloud(((i * 360 + t * (14 + (i % 3) * 7)) % 1700) - 250, 80 + i * 62, 1.3 + (i % 3) * 0.3, i % 2 ? '#24192f' : '#1a1226', 0.92);
    const fl = Math.max(0, Math.sin(t * 2.3 + 1) - 0.94) * 12; if (fl > 0) s += `<rect width="1080" height="480" fill="#fff" opacity="${Math.min(0.35, fl)}"/>`;
    s += hills(470, '#10101c', 30, 2);
    s += `<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17303f"/><stop offset="1" stop-color="#050b12"/></linearGradient></defs><rect y="466" width="1080" height="540" fill="url(#sea)"/>`;
    const rows = [{ n: 8, yb: 500, sc: 0.3, sp: 6 }, { n: 5, yb: 580, sc: 0.46, sp: 10 }, { n: 3, yb: 720, sc: 0.78, sp: 16 }, { n: 2, yb: 930, sc: 1.2, sp: 22 }];
    const kz = lerp(1, 1.5, u);
    rows.forEach((r, ri) => {
      s += waves(r.yb - 22, t, { amp: 5 + ri * 2, col: ['#122a39', '#10303f', '#0c2330', '#08161f'][ri], len: 90 + ri * 40, ph: ri, h: 40 });
      for (let i = 0; i < r.n; i++) {
        const bx = (i + 0.5) * (1080 / r.n) + (ri % 2) * 20 + c.lt * r.sp, x = vx + (((bx + 200) % 1500) - 200 - vx) * kz, y = vy + (r.yb + Math.sin(t * 1.3 + i + ri) * 4 - vy) * kz;
        s += yuanShip({ x, y, s: r.sc * kz, t, seed: i, flag: true, op: 0.97, style: p.fleet === 'han' ? STYLE_HAN : null });
      }
    });
    for (let i = 0; i < 3; i++) s += `<rect x="0" y="${500 + i * 110 + Math.sin(t * 0.4 + i) * 12}" width="1080" height="${46 + i * 14}" fill="#c9d2dc" opacity="${0.10 - i * 0.02}"/>`;
    s += vign(0.6) + labels(c, p);
    return s;
  },

  // ---------- map (Cảnh 2, 4, 5: bản đồ) ----------
  warmap(c, p) { return map(c, p) + (p.vign === false ? '' : vign(0.35)) + labels(c, p); },

  // ---------- big statement with a war icon ----------
  banner(c, p) {
    let s = '';
    const k = pop(c.at(0), 0.55), pulse = 1 + Math.sin(c.t * 3) * 0.03;
    s += R(50, 70, 980, 800, 34, 'rgba(14,10,26,.86)', { stroke: p.edge || H.gold, sw: 6 }) + `<rect x="74" y="94" width="932" height="752" rx="24" fill="none" stroke="${p.edge || H.gold}" stroke-width="2" opacity=".5"/>`;
    if (p.glow) s += `<circle cx="540" cy="290" r="${150 * pulse}" fill="${p.glow}" opacity=".18"/>`;
    s += wi(p.icon || 'sword', 540, 290, 2.3 * k * pulse, p.col);
    let y = 520;
    for (const l of p.lines || []) { const a = c.at(l.at); if (a < 0) continue; const kk = pop(a, 0.45), sz = l.size || 56, ls = wrap(l.text, l.max || 18); s += `<g transform="translate(540 ${y}) scale(${0.6 + 0.4 * clamp(kk)})" opacity="${clamp(kk)}">${ls.map((x, i) => TX(0, i * sz * 1.18, x, { size: sz, fill: l.fill || C.ivory, sw: 11 })).join('')}</g>`; y += ls.length * sz * 1.18 + 26; }
    return s + labels(c, p);
  },

  // ---------- three "transformations" (river -> battlefield ...) ----------
  triple(c, p) {
    let s = '';
    (p.rows || []).forEach((r, i) => {
      const a = c.at(r.at) - (r.dl || 0); if (a < 0) return; const k = pop(a, 0.5), y = 40 + i * 320;
      s += `<g opacity="${clamp(k)}" transform="translate(${(1 - clamp(k)) * -80} 0)">`;
      s += R(30, y, 420, 270, 28, 'rgba(20,14,36,.9)', { stroke: H.gold2, sw: 5 }) + wi(r.a.icon, 240, y + 100, 1.3, r.a.col) + (r.a.text.length <= 16 ? TX(240, y + 220, r.a.text, { size: 38, fill: C.ivory, sw: 9 }) : P(240, y + 205, r.a.text, { size: 36, fill: C.ivory, sw: 9, stroke: ink, max: 15, lh: 1.15 }));
      s += `<path d="M470 ${y + 135} H590" stroke="${ink}" stroke-width="26" stroke-linecap="round"/><path d="M470 ${y + 135} H590 M556 ${y + 100} L592 ${y + 135} L556 ${y + 170}" fill="none" stroke="${H.gold}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>`;
      s += R(630, y, 420, 270, 28, 'rgba(60,20,28,.92)', { stroke: H.red, sw: 6 }) + wi(r.b.icon, 840, y + 100, 1.3, r.b.col) + P(840, y + 205, r.b.text, { size: 36, fill: H.gold, sw: 9, stroke: ink, max: 15, lh: 1.15 });
      s += '</g>';
    });
    return s + labels(c, p);
  },

  // ---------- title card ----------
  titlecard(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8);
    let s = sky('skt', '#1c1233', '#e8864c', 0, 560);
    s += `<circle cx="540" cy="470" r="${130 + Math.sin(t) * 4}" fill="#ffd98a" opacity=".85"/>` + hills(520, '#20161f', 40, 3);
    s += `<rect y="540" width="1080" height="460" fill="#0e2230"/>` + waves(548, t, { col: '#173a4d', amp: 6, h: 60 });
    if (p.stakes !== false) for (let i = 0; i < 14; i++) s += stake(60 + i * 76, 700 + (i % 3) * 14, 150 + (i % 4) * 14, 0.9, { lean: (i % 5 - 2) * 2.5, op: 0.8 });
    s += waves(700, t, { col: 'rgba(20,70,96,.8)', amp: 8, h: 400, ph: 1 });
    if (p.ships !== false) for (let i = 0; i < 3; i++) s += yuanShip({ x: 180 + i * 360, y: 560, s: 0.32, t, flag: false, op: 0.7 });
    s += `<g transform="translate(540 250) scale(${0.7 + 0.3 * clamp(k)})" opacity="${clamp(k)}">${TX(0, -60, p.kicker || '', { size: 36, fill: H.gold, sw: 10, ls: 6 })}${TX(0, 70, p.big || '', { size: p.bigSize || 130, fill: H.gold, sw: 20 })}${TX(0, 222, p.year || '', { size: 150, fill: H.red, sw: 22 })}</g>`;
    if (p.sub && c.at(p.subAt ?? 0) >= 0) { const k2 = pop(c.at(p.subAt ?? 0), 0.6); s += `<g opacity="${clamp(k2)}">${R(60, 760, 960, 170, 26, 'rgba(10,8,20,.78)', { stroke: H.gold, sw: 4 })}${P(540, 830, p.sub, { size: 44, fill: C.ivory, stroke: ink, sw: 9, max: 24, lh: 1.15 })}</g>`; }
    return s + vign(0.55);
  },

  // ---------- Thăng Long: invasion + occupied capital ----------
  march(c, p) {
    const t = c.t, a2 = c.at(p.cityAt ?? 99), cf = a2 < 0 ? 0 : eio(a2 / 0.9);
    let s = sky('skm', '#241733', '#b4573f', 0, 560) + `<circle cx="760" cy="420" r="90" fill="#f0a35a" opacity=".55"/>` + hills(520, '#2a1c28', 50, 1) + hills(580, '#3a2a2a', 36, 4);
    s += `<rect y="640" width="1080" height="360" fill="#5a4330"/><path d="M0 640 H1080" stroke="${ink}" stroke-width="5"/>`;
    for (let i = 0; i < 10; i++) s += `<ellipse cx="${(i * 130 + t * 30) % 1200 - 60}" cy="${660 + (i % 3) * 14}" rx="120" ry="26" fill="#cfa77a" opacity="${0.16 * (1 - cf)}"/>`;
    s += `<g opacity="${1 - cf}">`;
    for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) { const x = ((i * 135 + t * (60 + r * 12) + r * 40) % 1300) - 120, y = 760 + r * 100, sc = 1.05 + r * 0.2; s += soldier({ x, y, s: sc, side: p.side || 'y', t, walk: 1, weapon: i % 3 ? 'spear' : 'sword', seed: i + r * 3 }); if (i % 4 === 0) s += flag(x + 40 * sc, y - 90 * sc, t + i, { w: 90, h: 56, col: p.side === 'h' ? '#8a1f26' : H.yuan, text: p.flagText || (p.side === 'h' ? '宋' : '元'), ts: 26, pole: 150 }); }
    s += '</g>';
    if (cf > 0) {
      const k = cf;
      s += `<g opacity="${k}"><rect x="40" y="420" width="1000" height="230" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>${Array.from({ length: 17 }, (_, i) => `<rect x="${44 + i * 60}" y="396" width="36" height="30" fill="#8a7a5c" stroke="${ink}" stroke-width="4"/>`).join('')}`;
      s += `<rect x="380" y="260" width="320" height="230" fill="#a8483a" stroke="${ink}" stroke-width="6"/><path d="M350 270 L540 190 L730 270Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M370 300 L540 232 L710 300" fill="none" stroke="${H.gold}" stroke-width="6"/><path d="M450 650 V540 Q540 470 630 540 V650Z" fill="#1d130e" stroke="${ink}" stroke-width="6"/>`;
      s += TX(540, 370, 'THĂNG LONG', { size: 58, fill: H.gold, sw: 11 });
      const a3 = c.at(p.flagAt ?? p.cityAt); for (const [fx, d] of [[130, 0], [300, 0.25], [780, 0.5], [950, 0.75]]) { const kk = pop(a3 - d, 0.5); s += `<g transform="translate(${fx} 420) scale(${clamp(kk)})">${flag(0, -40, t + d, { w: 100, h: 62, col: H.yuan, text: '元', ts: 30, pole: 200 })}</g>`; }
      const a4 = c.at(p.hillAt ?? 99) - (p.hillDl || 0); if (a4 >= 0) { const kk = pop(a4, 0.5); s += `<g opacity="${clamp(kk)}">${hills(760, '#1c2a1e', 30, 9)}${flag(160, 700, t, { w: 90, h: 56, col: H.red, pole: 120 })}${flag(870, 720, t + 1, { w: 90, h: 56, col: H.red, pole: 120 })}</g>`; }
      s += '</g>';
    }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- vườn không nhà trống ----------
  village(c, p) {
    const t = c.t, u = c.u;
    let s = sky('skv', '#2a2038', '#d98a52', 0, 520) + hills(480, '#33402f', 46, 5) + `<rect y="560" width="1080" height="440" fill="#4a5a34"/><path d="M0 560 H1080" stroke="${ink}" stroke-width="5"/><path d="M-20 780 Q300 720 560 790 T1100 760 V820 Q800 860 560 840 T-20 840Z" fill="#a98a56" stroke="${ink}" stroke-width="4"/>`;
    for (const [x, y, k] of [[110, 640, 1.2], [340, 600, 1], [610, 650, 1.25], [850, 610, 1.05], [980, 690, 1.15]]) s += tree(x - 70, y + 10, 0.8, k > 1.1 ? 'palm' : 'bamboo') + hut(x, y, k);
    const walkers = 7;
    for (let i = 0; i < walkers; i++) { const sp = clamp((c.lt - i * 0.35) / 4.2); if (sp <= 0) continue; const x = lerp(180 + i * 120, 1180, sp * sp * 0.9 + sp * 0.1), y = 850 + (i % 3) * 22; s += `<g transform="translate(${x} ${y})"><g transform="scale(0.95)"><path d="M-16 -22 Q-18 -52 0 -54 Q18 -52 16 -22Z" fill="${i % 2 ? '#8a5a2b' : '#6b7a3a'}" stroke="${ink}" stroke-width="4"/><circle cy="-60" r="14" fill="#fff" stroke="${ink}" stroke-width="4"/><path d="M-26 -72 Q0 -98 26 -72Z" fill="#d8c08a" stroke="${ink}" stroke-width="3.5"/><path d="M-8 -22 l${Math.sin(t * 8 + i) * 8 - 4} 22 M8 -22 l${-Math.sin(t * 8 + i) * 8 + 4} 22" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><circle cx="-24" cy="-40" r="19" fill="#c9a35c" stroke="${ink}" stroke-width="4"/></g></g>`; }
    const a = c.at(p.stampAt ?? 0) - (p.stampDl || 0);
    if (a >= 0) { const k = eob(a / 0.4); s += G(540, 360, `<rect x="-420" y="-70" width="840" height="140" rx="16" fill="rgba(120,20,24,.9)" stroke="${H.gold}" stroke-width="8"/>` + TX(0, 22, 'VƯỜN KHÔNG NHÀ TRỐNG', { size: 66, fill: H.gold, sw: 11 }), { s: 0.5 + 0.5 * clamp(k), rot: -3, op: clamp(k) }); }
    const f = 1 - clamp(u * 1.05);
    s += R(160, 80, 760, 74, 16, 'rgba(10,8,20,.8)', { stroke: H.gold2, sw: 4 }) + R(176, 98, 728 * f, 38, 10, f > 0.4 ? '#6fbf5a' : f > 0.2 ? '#e0a63a' : H.red) + TX(540, 190, 'LƯƠNG THỰC QUÂN NGUYÊN', { size: 32, fill: C.ivory, sw: 9, ls: 1 });
    return s + vign(0.5) + labels(c, p);
  },

  // ---------- Vân Đồn: ambush of the supply fleet ----------
  naval(c, p) {
    const t = c.t, ph = clamp(c.lt / Math.max(1, c.d - 0.3));
    let s = sky('skn', '#2a2f4a', '#9a6a62', 0, 460) + cloud(220, 130, 1.4, '#3a3350', 0.8) + cloud(760, 90, 1.2, '#33304a', 0.8) + hills(440, '#1c2a3a', 40, 6);
    s += `<rect y="440" width="1080" height="560" fill="#15384a"/>` + waves(448, t, { col: '#1d4a60', amp: 7, h: 60 });
    s += waves(520, t, { col: '#173f55', amp: 9, len: 150, ph: 2, h: 500 });
    const crates = [];
    for (let i = 0; i < 3; i++) {
      const x = 240 + i * 300 + Math.sin(t * 0.8 + i) * 6, ff = clamp((ph - 0.36 - i * 0.08) / 0.3), sink = clamp((ph - 0.6 - i * 0.07) / 0.35), y = 640 + Math.sin(t * 1.4 + i) * 5 + sink * 90, tl = (i ? 1 : -1) * 8 * sink;
      s += yuanShip({ x, y, s: 0.78, t, seed: i, fire: ff, burn: ff * 0.6, tilt: tl, flag: true });
      for (let j = 0; j < 4; j++) s += `<g transform="translate(${x - 70 + j * 48} ${y - 110 - (j % 2) * 4 + sink * 0}) rotate(${tl})"><rect x="-22" y="-30" width="44" height="34" fill="#c7a15a" stroke="${ink}" stroke-width="4"/><path d="M-22 -13 H22 M0 -30 V4" stroke="${ink}" stroke-width="3" opacity=".6"/></g>`;
      if (ff > 0.3) for (let j = 0; j < 6; j++) { const k2 = ((t * 0.9 + j * 0.37 + i * 0.2) % 1), cx = x - 80 + j * 34 + k2 * 20 * (j % 2 ? 1 : -1), cy = y - 120 + k2 * k2 * 230; crates.push(`<g transform="translate(${cx} ${cy}) rotate(${k2 * 260 + j * 40})" opacity="${cy < 650 + 40 ? 1 : 0}"><rect x="-16" y="-14" width="32" height="26" fill="#c7a15a" stroke="${ink}" stroke-width="3.5"/></g>`); if (k2 > 0.85) crates.push(`<ellipse cx="${cx}" cy="660" rx="${20 + (k2 - 0.85) * 160}" ry="${6 + (k2 - 0.85) * 30}" fill="none" stroke="#bfe6f2" stroke-width="4" opacity="${1 - (k2 - 0.85) * 6}"/>`); }
    }
    s += crates.join('');
    for (let i = 0; i < 3; i++) { const sp = clamp((c.lt - 0.2 - i * 0.35) / 2.2), x = lerp(1300, 380 + i * 250, eio(sp)), y = 760 + i * 70; s += vietBoat({ x, y: y + Math.sin(t * 2 + i) * 4, s: 0.58, flip: true, t, row: sp < 1 ? 1 : 0.3, seed: i }); }
    s += waves(800, t, { col: 'rgba(12,40,56,.75)', amp: 10, ph: 4, h: 300 });
    // mini map
    const m = pop(c.at(p.mapAt ?? 0), 0.5);
    s += `<g transform="translate(790 20) scale(${clamp(m)})" opacity="${clamp(m)}">${R(0, 0, 270, 230, 18, H.paper, { stroke: ink, sw: 6 })}<path d="M150 6 Q190 70 160 120 Q200 170 170 224 H264 V6Z" fill="#5f98a8"/>${[[196, 90, 14], [222, 128, 11], [186, 140, 10]].map(([x, y, r]) => `<ellipse cx="${x}" cy="${y}" rx="${r * 1.4}" ry="${r}" fill="${H.grass}" stroke="${ink}" stroke-width="3"/>`).join('')}<circle cx="60" cy="150" r="14" fill="${H.grass}" stroke="${ink}" stroke-width="3"/><path d="M204 80 C190 62 192 48 204 44 C216 48 218 62 204 80Z" fill="${H.red}" stroke="${ink}" stroke-width="4"/>${TX(135, 214, 'VÂN ĐỒN', { size: 26, fill: C.ivory, sw: 8 })}</g>`;
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- tactical top-down map of the ambush ----------
  ambush(c, p) {
    const t = c.t;
    let s = R(20, 10, 1040, 980, 18, H.paper, { stroke: ink, sw: 8 }) + R(28, 18, 1024, 964, 14, '#d6c186');
    s += `<path d="M28 18 H1052 V982 H28Z" fill="${H.grass}" opacity=".55"/>`;
    const L = y => 400 + 40 * Math.sin(y / 160), Rr = y => 700 + 40 * Math.sin(y / 160 + 1);
    let lp = '', rp = ''; for (let y = 18; y <= 982; y += 20) { lp += `${y === 18 ? 'M' : 'L'}${L(y)} ${y}`; rp = `L${Rr(y)} ${y}` + rp; }
    s += `<path d="${lp} ${rp}Z" fill="#4d93b4" stroke="${ink}" stroke-width="8"/>`;
    for (let i = 0; i < 12; i++) { const y = 60 + i * 80; s += `<path d="M${L(y) + 30} ${y} q20 -12 40 0 t40 0 t40 0" fill="none" stroke="#bfe6f2" stroke-width="4" opacity=".6" stroke-linecap="round" transform="translate(${Math.sin(t + i) * 8} 0)"/>`; }
    const sa = c.at(p.stakesAt ?? 0);
    if (sa >= 0) for (let r = 0; r < 4; r++) for (let i = 0; i < 9; i++) { const y = 340 + r * 80, x = L(y) + 30 + i * ((Rr(y) - L(y) - 60) / 8), k = pop(sa - (r * 0.12 + i * 0.05), 0.35); if (k <= 0) continue; s += `<g transform="translate(${x} ${y}) scale(${clamp(k)})"><path d="M0 -20 L12 10 H-12Z" fill="${H.wood}" stroke="${ink}" stroke-width="4" stroke-linejoin="round"/><path d="M0 -20 L5 -6 H-5Z" fill="${H.steel}"/></g>`; }
    if (sa >= 0) s += `<g opacity="${clamp(pop(sa, 0.5))}">${R(L(400) + 40, 252, Rr(400) - L(400) - 80, 46, 14, 'rgba(10,8,20,.82)', { stroke: H.gold, sw: 3 })}${TX(550, 288, 'BÃI CỌC NGẦM', { size: 30, fill: H.gold, sw: 8 })}</g>`;
    const la = c.at(p.landAt ?? 99) - (p.landDl || 0);
    if (la >= 0) for (const [sd, cxf] of [[-1, 190], [1, 880]]) for (let i = 0; i < 6; i++) { const k = pop(la - i * 0.1, 0.4); if (k <= 0) continue; const y = 300 + i * 74; s += `<g opacity="${clamp(k)}">${soldier({ x: cxf + Math.sin(i) * 10, y, s: 1.15, side: 'v', t, weapon: i % 2 ? 'spear' : 'bow', flip: sd > 0 })}</g>`; }
    if (la >= 0) s += `<g opacity="${clamp(pop(la, 0.5))}">${R(60, 640, 290, 62, 16, 'rgba(10,8,20,.85)', { stroke: H.red, sw: 4 })}${TX(205, 683, 'BỘ BINH MAI PHỤC', { size: 27, fill: C.ivory, sw: 8 })}${R(730, 640, 290, 62, 16, 'rgba(10,8,20,.85)', { stroke: H.red, sw: 4 })}${TX(875, 683, 'BỘ BINH MAI PHỤC', { size: 27, fill: C.ivory, sw: 8 })}</g>`;
    const na = c.at(p.navyAt ?? 99) - (p.navyDl || 0);
    if (na >= 0) for (let i = 0; i < 4; i++) { const k = pop(na - i * 0.12, 0.4); s += `<g opacity="${clamp(k)}" transform="translate(${480 + (i % 2) * 110} ${820 + (i >> 1) * 70}) rotate(-90)">${vietBoat({ s: 0.3, t, row: 0.5 })}</g>`; }
    if (na >= 0) s += `<g opacity="${clamp(pop(na, 0.5))}">${R(380, 912, 320, 62, 16, 'rgba(10,8,20,.85)', { stroke: H.gold, sw: 4 })}${TX(540, 955, 'THỦY BINH', { size: 30, fill: H.gold, sw: 8 })}</g>`;
    const ea = c.at(p.enemyAt ?? 99);
    if (ea >= 0) { const k = eio(ea / 2.4); for (let i = 0; i < 3; i++) s += `<g transform="translate(${550 + (i - 1) * 70} ${lerp(-60, 190, clamp(k * 1.2 - i * 0.12))}) rotate(90)">${yuanShip({ s: 0.3, t, flag: false })}</g>`; }
    return s + labels(c, p);
  },

  // ---------- đóng cọc (close up) ----------
  stakes(c, p) {
    const t = c.t, wy = 470;
    let s = sky('sks', '#2a3350', '#8a6a6a', 0, 470) + hills(430, '#1b2a36', 36, 8) + `<rect y="${wy}" width="1080" height="530" fill="#14394d"/>`;
    s += `<rect y="790" width="1080" height="210" fill="${H.mud}"/>` + `<path d="M0 790 Q270 770 540 792 T1080 780" fill="none" stroke="${ink}" stroke-width="5"/>` + Array.from({ length: 14 }, (_, i) => `<ellipse cx="${60 + i * 80}" cy="${860 + (i % 3) * 40}" rx="30" ry="9" fill="${H.mud2}" opacity=".7"/>`).join('');
    const nPlanted = Math.min(4, Math.floor(c.lt / 1.5));
    for (let i = 0; i < 4; i++) s += stake(790 + i * 80 - (i > 3 ? 0 : 0), 800, 280 - (i === 3 ? 0 : 0), 0.9, { lean: (i - 1.5) * 2, op: 1 });
    const cyc = 0.75, hit = c.lt % cyc, nh = Math.floor(c.lt / cyc), dep = Math.min(5, nh + eio(clamp(hit / 0.2)) * 0) , sink = Math.min(1, (nh + (hit > 0.22 ? 1 : 0)) / 5);
    const sx = 560, baseY = lerp(400, 800, sink), shk = hit < 0.2 && nh < 5 ? Math.sin(hit * 90) * 4 : 0;
    s += stake(sx + shk, baseY, 280, 0.9);
    s += waves(wy, t, { col: 'rgba(22,80,104,.78)', amp: 8, h: 330, ph: 0.5 });
    s += `<path d="M0 ${wy} q60 -10 120 0 t120 0" fill="none" stroke="#cfeaf4" stroke-width="4" opacity=".5"/>`;
    // raft + soldiers with mallet
    const sw = hit < 0.2 ? -1 : 1, ang = hit < 0.2 ? lerp(-70, 24, eio(hit / 0.2)) : lerp(24, -70, eio((hit - 0.2) / 0.55));
    s += `<g transform="translate(330 ${wy - 6})"><rect x="-210" y="-6" width="420" height="30" rx="10" fill="${H.wood}" stroke="${ink}" stroke-width="5"/>${[-150, -60, 30, 120].map(x => `<path d="M${x} -6 V24" stroke="${H.wood2}" stroke-width="4"/>`).join('')}`;
    s += soldier({ x: 60, y: -6, s: 2.1, side: 'v', t, weapon: 'none' }) + soldier({ x: -70, y: -6, s: 2.1, side: 'v', t, weapon: 'none', seed: 2, flip: false });
    s += `<g transform="translate(110 -112) rotate(${ang})"><path d="M0 0 L0 -150" stroke="${ink}" stroke-width="14" stroke-linecap="round"/><path d="M0 0 L0 -150" stroke="${H.wood}" stroke-width="7" stroke-linecap="round"/><rect x="-34" y="-190" width="68" height="52" rx="10" fill="${H.wood2}" stroke="${ink}" stroke-width="6"/></g></g>`;
    // splash
    if (hit < 0.5 && nh < 5) { const k = hit / 0.5; s += `<ellipse cx="${sx}" cy="${wy}" rx="${30 + k * 110}" ry="${8 + k * 20}" fill="none" stroke="#e8f6fb" stroke-width="5" opacity="${1 - k}"/>`; }
    // spike close-up lens
    const ta = c.at(p.tipAt ?? 99) - (p.tipDl || 0);
    if (ta >= 0) { const k = pop(ta, 0.55), sh = Math.sin(c.t * 4) * 3; s += `<g transform="translate(300 360) scale(${clamp(k)})"><circle r="230" fill="#0d0a16" stroke="${H.gold}" stroke-width="10"/><clipPath id="lens"><circle r="222"/></clipPath><g clip-path="url(#lens)"><rect x="-230" y="-230" width="460" height="460" fill="#241a3a"/><g transform="translate(0 210) rotate(${sh})">${stake(0, 0, 360, 2.6)}</g><path d="M-160 -150 L160 150" stroke="#fff" stroke-width="3" opacity=".08"/></g>${TX(0, -262, 'VÓT NHỌN · BỊT SẮT', { size: 40, fill: H.gold, sw: 10 })}</g>`; }
    return s + vign(0.4) + labels(c, p);
  },

  // ---------- the Bạch Đằng river cross-section: tide, stakes, ships, assault ----------
  river(c, p) {
    const t = c.t, lv = clamp(keyed(c, p.lv, 1)), ph = keyed(c, p.ph, 0), Wy = lerp(660, 440, lv), dlv = clamp(keyed({ ...c, lt: c.lt + 0.08 }, p.lv, 1)) - lv;
    let s = '';
    const dawn = p.sky === 'dawn';
    s += sky('skr', dawn ? '#3a2a52' : '#1d1a33', dawn ? '#e99a62' : '#7a4a4a', 0, 430) + (dawn ? `<circle cx="820" cy="340" r="80" fill="#ffd98a" opacity=".7"/>` : '');
    for (let i = 0; i < 3; i++) s += cloud(((i * 520 + t * 10) % 1500) - 200, 90 + i * 70, 1.2, dawn ? '#6b4a62' : '#2a2140', 0.75);
    s += hills(400, '#1e2a30', 46, 3) + hills(430, '#18241f', 30, 7);
    // trees + far-bank figures
    for (let i = 0; i < 9; i++) s += tree(50 + i * 125 + (i % 2) * 30, 424, 0.35 + (i % 3) * 0.06, i % 2 ? 'palm' : 'bamboo');
    const ast = clamp((ph - 5.2) / 1.0);
    if (ast > 0) for (let i = 0; i < 26; i++) { const k = clamp(ast * 1.6 - i * 0.03); if (k > 0) s += soldier({ x: 40 + i * 41 + (i % 2) * 12 + Math.sin(t * 4 + i) * 5, y: 432 + (i % 3) * 7, s: 0.74, side: 'v', t, walk: 1.4, weapon: i % 3 ? 'spear' : 'bow', raise: Math.sin(t * 6 + i) * 0.5 + 0.5, op: k }); }
    if (ast > 0) s += drum(980, 392, 0.55, Math.max(0, Math.sin(t * 16.5)));
    // water body + bed
    s += `<rect y="${Wy}" width="1080" height="${1000 - Wy}" fill="#0f3347"/>`;
    s += `<rect y="800" width="1080" height="200" fill="${H.mud}"/><path d="M0 800 Q270 784 540 802 T1080 790" fill="none" stroke="${ink}" stroke-width="5"/>`;
    // ships (stop positions over the stakes)
    const ids = p.ships || [0, 1, 2], stop = [250, 580, 910], fire0 = [0, 1, 2].map(i => clamp((ph - 7.0 - i * 0.55) / 1.1));
    const shipSvg = [], stuckInfo = [], poses = [];
    const rage = clamp((ph - 5.4) / 1.2);
    for (const i of ids) {
      const a0 = 0.15 + i * 0.35, x0 = -280 - i * 120, x = lerp(x0, stop[i], eio(prog(ph, a0, a0 + 2.3 - i * 0.2)));
      const wTop = Wy - 8, rest = 478 + i * 2, y = Math.min(wTop + Math.sin(t * 1.6 + i) * (wTop < rest ? 4 : 0), rest), stuck = clamp((wTop - rest) / 120);
      const tl = [-9, 6, -13][i] * eo3(stuck) + (stuck > 0 ? 0 : Math.sin(t * 1.4 + i) * 1.2) + eio(prog(ph, 7.6, 10)) * [-6, 8, -9][i];
      const jit = (stuck > 0.2 ? Math.sin(t * 23 + i * 2) * 2.2 * clamp((ph - 4.2) / 1.2) : 0) + Math.sin(t * 31 + i * 5) * 4.5 * rage, jy = Math.cos(t * 27 + i) * 3 * rage;
      shipSvg.push(yuanShip({ x: x + jit, y: y + jy, s: 0.8, t, seed: i, fire: fire0[i], burn: fire0[i] * 0.7, tilt: tl + Math.sin(t * 9 + i) * 1.6 * rage, style: p.fleet === 'han' ? STYLE_HAN : null }));
      stuckInfo.push(stuck); poses.push({ x: x + jit, y: y + jy, tl, i });
    }
    // stakes (drawn over the ships' hulls so tips pierce them) -- visible through the water overlay
    const xs = Array.from({ length: 12 }, (_, i) => 80 + i * 88);
    const stakesSvg = xs.map((x, i) => stake(x, 806, 286, 0.9, { lean: ((i * 7) % 5 - 2) * 2 })).join('');
    let deck = '';
    if (ph > 2.4) for (const q of poses) for (let j = 0; j < 4; j++) {
      const dx = -95 + j * 62, pan = clamp((ph - 5.2) / 0.7), fall = clamp((ph - 8.0 - j * 0.3 - q.i * 0.25) / 0.9), a = q.tl * Math.PI / 180;
      const x = q.x + dx * Math.cos(a) + Math.sin(t * 6 + j + q.i) * 16 * pan + fall * (j % 2 ? 80 : -80), y = q.y - 40 + dx * Math.sin(a) - Math.abs(Math.sin(t * 9 + j)) * 14 * pan + fall * fall * 300;
      deck += soldier({ x, y, s: 0.78, side: p.fleet === 'han' ? 'h' : 'y', t, walk: 1.2 * pan, weapon: j % 2 ? 'sword' : 'spear', raise: pan, seed: j + q.i * 4, op: 1 - fall * 0.85, flip: j % 2 === 0 });
    }
    let debris = '';
    if (ph > 5.6) for (let i = 0; i < 18; i++) { const q = poses[i % poses.length] || { x: 540, y: 480 }, k = ((t * 1.1 + i * 0.173) % 1), x = q.x - 140 + ((i * 53) % 280) + (i % 2 ? 1 : -1) * k * 90, y = q.y + 10 - Math.sin(k * Math.PI) * 130 + k * k * 160; debris += `<g transform="translate(${x} ${y}) rotate(${k * 540 + i * 30})" opacity="${rage * (1 - k * 0.5)}"><rect x="-17" y="-4" width="34" height="8" fill="${H.wood}" stroke="${ink}" stroke-width="3"/></g>`; }
    s += shipSvg.join('') + deck + debris + stakesSvg;
    // Viet light boats (lure, then assault)
    const vb = [];
    const lure = prog(ph, 1.0, 3.0); if (ph > 1.0 && ph < 3.4) vb.push({ x: lerp(1300, 760, eio(prog(ph, 1, 2.2))) + (ph > 2.3 ? lerp(0, 600, eio(prog(ph, 2.3, 3.2))) : 0), flip: ph < 2.3 });
    if (ph > 1.0 && ph < 3.4) vb.push({ x: lerp(1500, 980, eio(prog(ph, 1.2, 2.3))) + (ph > 2.4 ? lerp(0, 600, eio(prog(ph, 2.4, 3.3))) : 0), flip: ph < 2.4 });
    for (const v of vb) s += vietBoat({ x: v.x, y: Wy - 4 + Math.sin(t * 2 + v.x) * 3, s: 0.6, flip: v.flip, t, row: 1, seed: 3 });
    // fire arrows from the bank
    if (ast > 0.2) for (let i = 0; i < 7; i++) { const k = ((t * 0.8 + i * 0.29) % 1), x0 = 120 + i * 130, tx = stop[i % 3] + (i % 2) * 30, x = lerp(x0, tx, k), y = lerp(420, 400, k) - Math.sin(k * Math.PI) * 130 + k * k * 90; s += `<g transform="translate(${x} ${y}) rotate(${-30 + k * 80})" opacity="${ast}"><path d="M-26 0 H12" stroke="${H.wood2}" stroke-width="4"/><path d="M12 0 l-6 -5 v10Z" fill="${H.steel}"/><g transform="translate(-26 0) scale(.28)">${flame(0, 8, 1, t, i)}</g></g>`; }
    // water overlay (translucent so submerged stakes show through)
    s += waves(Wy, t, { col: 'rgba(24,96,128,.62)', amp: 7, h: 400, ph: 0.4 });
    s += `<path d="M0 ${Wy} q60 -9 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" fill="none" stroke="#cfeaf4" stroke-width="4" opacity=".55" transform="translate(${Math.sin(t) * 10} 0)"/>`;
    for (let i = 0; i < 4; i++) { const j = ((t * 0.22 + i / 4) % 1); s += `<circle cx="${120 + i * 270}" cy="${Wy + 60 + j * 90}" r="${5 + (i % 2) * 3}" fill="#bfe6f2" opacity="${0.5 * (1 - j)}"/>`; }
    // ---- assault layer (drawn over the water): boats ramming from both sides, troops charging along the near bank
    if (ph > 5.3) {
      const yb = Math.max(Wy, 650);
      for (let i = 0; i < 6; i++) {
        const fromL = i % 2 === 0, sp = prog(ph, 5.4 + i * 0.16, 6.8 + i * 0.16), tx = [190, 410, 640, 850, 300, 760][i] + (sp >= 1 ? Math.sin(t * 3.4 + i) * 14 : 0), x = lerp(fromL ? -260 : 1340, tx, eio(sp)), y = yb + 26 + (i % 3) * 24 + Math.sin(t * 2.6 + i) * 4;
        if (sp < 1) for (let k = 0; k < 4; k++) s += `<ellipse cx="${x + (fromL ? -150 : 150) - (fromL ? 1 : -1) * k * 34}" cy="${y + 28}" rx="${26 + k * 6}" ry="7" fill="none" stroke="#e8f6fb" stroke-width="4" opacity="${0.7 - k * 0.15}"/>`;
        s += vietBoat({ x, y, s: 0.86, flip: !fromL, t, row: sp < 1 ? 1.8 : 0.9, seed: i, fire: ph > 8.6 && i % 3 === 0 ? 0.35 : 0 });
        for (let k = 0; k < 3; k++) s += soldier({ x: x + (k - 1) * 60, y: y - 46 + Math.abs(Math.sin(t * 7 + k + i)) * -5, s: 0.74, side: 'v', t, walk: 0, weapon: k === 1 ? 'sword' : 'spear', raise: 1, seed: k + i, flip: !fromL });
      }
      s += `<defs><linearGradient id="nb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c4a2e"/><stop offset="1" stop-color="#14261a"/></linearGradient></defs><path d="M0 925 Q270 908 540 922 T1080 914 V1010 H0Z" fill="url(#nb)" stroke="${ink}" stroke-width="5"/>`;
      for (let i = 0; i < 16; i++) {
        const side = i % 2, tgt = side ? 1080 - 80 - (i >> 1) * 64 : 80 + (i >> 1) * 64, sp = prog(ph, 5.5 + (i >> 1) * 0.12, 6.9 + (i >> 1) * 0.12), x = lerp(side ? 1180 : -100, tgt, eio(sp)) + (sp >= 1 ? Math.sin(t * 5 + i) * 10 : 0);
        s += soldier({ x, y: 978 - Math.abs(Math.sin(t * 9 + i)) * 12 * (sp < 1 ? 1 : 0.4), s: 1.5, side: 'v', t, walk: sp < 1 ? 2 : 0.5, weapon: i % 3 ? 'spear' : 'sword', raise: 1, seed: i, flip: !!side });
      }
    }
    // blaze glow, embers, speed lines, impact flash
    const blaze = clamp((ph - 6.8) / 2.2);
    if (blaze > 0) {
      s += `<defs><radialGradient id="bz" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".5"/><stop offset="1" stop-color="#ff5a1c" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1000" fill="url(#bz)" opacity="${blaze}"/>`;
      for (let i = 0; i < 26; i++) { const k = ((t * 0.5 + i * 0.137) % 1); s += `<circle cx="${(i * 97 + Math.sin(t * 2 + i) * 30) % 1080}" cy="${700 - k * 620}" r="${2 + (i % 3)}" fill="${i % 2 ? H.fire2 : H.fire}" opacity="${blaze * (1 - k)}"/>`; }
    }
    if (ph > 5.4 && ph < 7.2) { const a = clamp((7.2 - ph) / 1.8) * 0.5; for (let i = 0; i < 24; i++) { const an = i / 24 * Math.PI * 2 + 0.1, r0 = 360 + (i % 3) * 40; s += `<path d="M${540 + Math.cos(an) * r0} ${500 + Math.sin(an) * r0} L${540 + Math.cos(an) * 900} ${500 + Math.sin(an) * 900}" stroke="#fff" stroke-width="${3 + (i % 3) * 2}" opacity="${a * 0.5}"/>`; } }
    const fl0 = clamp(1 - (ph - 5.4) * 5); if (ph >= 5.4 && fl0 > 0) s += `<rect width="1080" height="1000" fill="#fff" opacity="${fl0 * 0.55}"/>`;
    // smoke over ships when burning
    // tide gauge
    if (p.gauge !== false) {
      const gy0 = 440, gy1 = 660, my = Wy;
      s += UI(`<g>${R(18, gy0 - 52, 112, gy1 - gy0 + 104, 18, 'rgba(10,8,20,.72)', { stroke: H.gold2, sw: 3 })}<path d="M74 ${gy0} V${gy1}" stroke="#7fb8cf" stroke-width="8" stroke-linecap="round"/>${[0, 0.5, 1].map(f => `<path d="M58 ${lerp(gy1, gy0, f)} H90" stroke="${C.ivory}" stroke-width="4"/>`).join('')}<path d="M104 ${my} l-22 -14 v28Z" fill="${H.gold}" stroke="${ink}" stroke-width="3"/>${TX(74, gy0 - 20, 'TRIỀU', { size: 21, fill: H.gold, sw: 6 })}${Math.abs(dlv) > 0.0008 ? `<path d="M${40} ${gy1 + 46} l${dlv > 0 ? 16 : 16} ${dlv > 0 ? -22 : 22} l16 ${dlv > 0 ? 22 : -22}" fill="none" stroke="${dlv > 0 ? '#6fd0ff' : H.red}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" transform="translate(0 ${dlv > 0 ? 8 : -8})"/>` : ''}</g>`);
    }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- dawn date card ----------
  date(c, p) {
    const t = c.t, k = pop(c.at(0), 0.7);
    let s = sky('skd', '#2d2250', '#f2a35e', 0, 600) + `<circle cx="540" cy="560" r="${190 + Math.sin(t) * 6}" fill="#ffe3a0" opacity=".9"/>` + hills(580, '#241a2c', 50, 6) + hills(640, '#17141f', 30, 2);
    s += `<rect y="650" width="1080" height="350" fill="#102a3a"/>` + waves(658, t, { col: '#1b4660', amp: 5, h: 60 });
    s += `<rect x="400" y="660" width="280" height="340" fill="#ffe3a0" opacity=".28"/>`;
    if (p.fleet !== 'none') for (let i = 0; i < 4; i++) s += yuanShip({ x: 140 + i * 280 - ((t * 10) % 40), y: 700 + (i % 2) * 20, s: 0.34, t, flag: false, op: 0.55, style: p.fleet === 'han' ? STYLE_HAN : null });
    for (let i = 0; i < 3; i++) s += `<rect y="${620 + i * 80 + Math.sin(t * 0.4 + i) * 10}" width="1080" height="46" fill="#e8dde0" opacity="${0.12 - i * 0.025}"/>`;
    s += `<g transform="translate(540 330) scale(${0.6 + 0.4 * clamp(k)})" opacity="${clamp(k)}">${TX(0, -150, p.kicker || 'SÁNG SỚM', { size: 44, fill: H.gold, sw: 11, ls: 8 })}${TX(0, 0, p.date || '9.4.1288', { size: 190, fill: C.ivory, sw: 26 })}</g>`;
    if (p.lunar) { const k2 = pop(c.at(p.lunarAt ?? 0) - 0.5, 0.5); s += `<g opacity="${clamp(k2)}">${R(250, 420, 580, 66, 33, 'rgba(10,8,20,.7)', { stroke: H.gold, sw: 3 })}${TX(540, 466, p.lunar, { size: 34, fill: H.gold, sw: 8 })}</g>`; }
    return s + vign(0.5);
  },

  // ---------- aftermath: prisoners + ships counter ----------
  result(c, p) {
    const t = c.t; let s = sky('skx', '#1d1a33', '#a45a4c', 0, 500) + hills(470, '#1a232b', 40, 4) + `<rect y="480" width="1080" height="520" fill="#13303f"/>` + waves(488, t, { col: '#1a465c', amp: 6, h: 60 });
    const a1 = c.at(p.capAt ?? 0), a2 = c.at(p.shipsAt ?? 99);
    const out = a2 >= 0 ? clamp(a2 / 0.6) : 0;
    if (a1 >= 0 && out < 1) {
      const kc = pop(a1 - 0.3, 0.5), ox = -out * 500;
      s += `<g transform="translate(${ox} 0)" opacity="${clamp(kc) * (1 - out)}">` + soldier({ x: 700, y: 960, s: 3.3, side: 'v', t, weapon: 'spear' }) + soldier({ x: 850, y: 960, s: 3.3, side: 'v', t, weapon: 'spear', seed: 2 });
      s += charAt(CAST.omanhi, { t, expr: 'sad', pose: 'slump', facing: 0.3 }, 190, 300, 340, 680);
      s += `<path d="M262 650 Q360 690 460 640 M262 716 Q360 750 456 706" fill="none" stroke="${ink}" stroke-width="20" stroke-linecap="round"/><path d="M262 650 Q360 690 460 640 M262 716 Q360 750 456 706" fill="none" stroke="#b08a4a" stroke-width="11" stroke-linecap="round" stroke-dasharray="14 5"/></g>`;
    }
    if (a1 >= 0) { const k = pop(a1, 0.5); s += `<g transform="translate(540 190) scale(${0.7 + 0.3 * clamp(k)})" opacity="${clamp(k) * (a2 >= 0 ? 0 : 1)}">${R(-430, -110, 860, 220, 30, 'rgba(14,10,26,.9)', { stroke: H.red, sw: 7 })}<g transform="translate(-300 0)">${wi('cross', 0, 0, 1.2, H.red)}</g>${TX(80, -8, 'Ô MÃ NHI', { size: 78, fill: H.gold, sw: 14 })}${TX(80, 70, 'BỊ BẮT SỐNG', { size: 56, fill: C.ivory, sw: 11 })}</g>`; }
    if (a2 >= 0) {
      const k = pop(a2, 0.5), cnt = Math.round(lerp(0, 400, eio(a2 / 2.4)));
      s += `<g opacity="${clamp(k)}">${R(70, 360, 940, 600, 34, 'rgba(14,10,26,.9)', { stroke: H.gold, sw: 7 })}`;
      for (let i = 0; i < 40; i++) { const col = i % 8, row = Math.floor(i / 8), v = clamp(cnt / 400 * 40 - i); if (v <= 0) continue; s += `<g transform="translate(${150 + col * 111} ${470 + row * 66}) scale(.62)" opacity="${clamp(v)}">${WI.ship(H.yuanHull)}</g>`; }
      s += TX(540, 840, `HƠN ${cnt >= 400 ? '400' : cnt}`, { size: 110, fill: H.gold, sw: 18 }) + TX(540, 925, 'CHIẾN THUYỀN NGUYÊN MÔNG', { size: 40, fill: C.ivory, sw: 10 }) + '</g>';
    }
    return s + vign(0.4) + labels(c, p);
  },

  // ---------- three Mongol invasions ----------
  invasions(c, p) {
    const rows = [{ y: '1258', a: 'LẦN 1 · QUÂN MÔNG CỔ' }, { y: '1285', a: 'LẦN 2 · QUÂN NGUYÊN MÔNG' }, { y: '1287–1288', a: 'LẦN 3 · QUÂN NGUYÊN MÔNG' }];
    let s = '';
    rows.forEach((r, i) => {
      const a = c.at(0) - 0.15 - i * 0.8; if (a < 0) return; const k = pop(a, 0.5), big = i === 2, y = 70 + i * 290;
      s += `<g opacity="${clamp(k)}" transform="translate(${(1 - clamp(k)) * -100} 0)">${R(40, y, 1000, 250, 30, big ? 'rgba(70,18,26,.94)' : 'rgba(18,14,34,.92)', { stroke: big ? H.red : H.gold2, sw: big ? 8 : 5 })}${TX(330, y + 118, r.y, { size: big ? 92 : 100, fill: big ? H.gold : C.ivory, sw: 16 })}${TX(330, y + 200, r.a, { size: 33, fill: big ? '#ffd0c8' : H.paper2, sw: 8 })}<g transform="translate(810 ${y + 125})">${wi(big ? 'target' : 'sword', 0, 0, 1.4, big ? H.red : H.steel)}</g></g>`;
    });
    const st = c.at(0) - 2.4; if (st >= 0) { const k = eob(st / 0.35); s += G(540, 740, `<rect x="-360" y="-78" width="720" height="156" rx="16" fill="rgba(110,18,24,.9)" stroke="${H.gold}" stroke-width="9"/>` + TX(0, 30, 'THẤT BẠI', { size: 112, fill: H.gold, sw: 16 }), { s: 0.5 + 0.5 * clamp(k), rot: -6, op: clamp(k) }); }
    return s + labels(c, p);
  },

  // ---------- victory: the flag & the calm river ----------
  victory(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8);
    let s = sky('skw', '#3a2a5a', '#f5b56a', 0, 560) + `<circle cx="760" cy="430" r="120" fill="#ffe7a8" opacity=".9"/>` + hills(540, '#2a2230', 50, 2) + `<rect y="560" width="1080" height="440" fill="#1a4a60"/>` + waves(566, t, { col: '#2a6a84', amp: 5, h: 60 });
    s += `<rect x="620" y="570" width="280" height="430" fill="#ffe7a8" opacity=".22"/>`;
    if (p.stakes !== false) for (let i = 0; i < 9; i++) s += stake(60 + i * 120, 700, 100 + (i % 3) * 20, 0.6, { lean: (i % 4 - 1.5) * 3, op: 0.7 });
    s += yuanShip({ x: 230, y: 660, s: 0.4, t, burn: 1, tilt: -14, flag: false, op: 0.7 }) + yuanShip({ x: 520, y: 700, s: 0.3, t, burn: 1, tilt: 10, flag: false, op: 0.6 });
    s += vietBoat({ x: 880, y: 690, s: 0.5, t, row: 0.4, flip: true });
    for (let i = 0; i < 5; i++) { const x = ((t * 40 + i * 230) % 1200) - 60, y = 120 + i * 40 + Math.sin(t * 2 + i) * 14; s += `<path d="M${x} ${y} q12 -14 24 0 q12 -14 24 0" fill="none" stroke="#2a2030" stroke-width="5" stroke-linecap="round"/>`; }
    s += `<g transform="translate(300 150) scale(${0.8 + 0.2 * clamp(k)})" opacity="${clamp(k)}">${flag(0, 0, t, { w: 520, h: 330, col: H.red, text: 'ĐẠI VIỆT', ts: 92, pole: 330 })}</g>`;
    return s + vign(0.4) + labels(c, p);
  },

  // ---------- lessons ----------
  lessons(c, p) {
    let s = ''; const n = (p.items || []).length, h = Math.min(290, 900 / n - 20), y0 = (1000 - (n * h + (n - 1) * 30)) / 2;
    (p.items || []).forEach((it, i) => {
      const a = c.at(it.at) - (it.dl || 0); if (a < 0) return; const k = pop(a, 0.5), y = y0 + i * (h + 30);
      s += `<g opacity="${clamp(k)}" transform="translate(${(1 - clamp(k)) * 120} 0)">${R(50, y, 980, h, 30, 'rgba(18,14,34,.92)', { stroke: it.edge || H.gold, sw: 6 })}${wi(it.icon, 190, y + h / 2, h / 170, it.col)}${TX(640, y + h / 2 + 24, it.text, { size: it.size || 66, fill: it.fill || H.gold, sw: 13 })}${it.cross ? `<path d="M90 ${y + 24} L1000 ${y + h - 24}" stroke="${H.red}" stroke-width="16" stroke-linecap="round" opacity="${clamp(pop(a - 0.5, 0.35))}"/>` : ''}</g>`;
    });
    return s + labels(c, p);
  },

  // ---------- closing card ----------
  endcard(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8);
    let s = sky('ske', '#1d1233', '#c9633f', 0, 620) + `<circle cx="540" cy="500" r="${150 + Math.sin(t * 2) * 5}" fill="#ffcf7a" opacity=".6"/>` + hills(600, '#1b1420', 50, 5) + `<rect y="640" width="1080" height="360" fill="#0e2230"/>` + waves(646, t, { col: '#173a4d', amp: 5, h: 60 });
    s += `<g transform="translate(170 250) scale(${clamp(k)})">${flag(0, 0, t, { w: 300, h: 190, col: H.red, text: 'ĐẠI VIỆT', ts: 54, pole: 250 })}</g>`;
    s += drum(820, 520, 1.4, Math.max(0, Math.sin(t * 5) * 0.8));
    s += `<g opacity="${clamp(k)}">${R(50, 760, 980, 210, 30, 'rgba(10,8,20,.85)', { stroke: H.gold, sw: 6 })}${TX(540, 840, p.l1 || '', { size: 74, fill: H.gold, sw: 14 })}${TX(540, 920, p.l2 || '', { size: 44, fill: C.ivory, sw: 10 })}</g>`;
    return s + vign(0.5);
  },

  // ---------- big portrait of a commander ----------
  hero(c, p) {
    const t = c.t, k = pop(c.at(0), 0.7), smoke_ = p.bg === 'smoke';
    let s = sky('skh', smoke_ ? '#241c2c' : '#1d1233', smoke_ ? '#9a5a44' : '#d2693f', 0, 640) + `<circle cx="540" cy="470" r="${190 + Math.sin(t * 1.4) * 6}" fill="#ffcf7a" opacity="${smoke_ ? 0.35 : 0.6}"/>` + hills(600, '#1b1420', 56, 5) + `<rect y="660" width="1080" height="340" fill="#0e2230"/>` + waves(666, t, { col: '#173a4d', amp: 5, h: 60 });
    if (smoke_) { for (let i = 0; i < 6; i++) s += smoke(120 + i * 170, 700, t + i, 4, 1.6); for (let i = 0; i < 4; i++) s += flame(150 + i * 250, 690, 0.8, t, i); }
    s += `<defs><radialGradient id="spot" cx=".3" cy=".3" r=".8"><stop offset="0" stop-color="#ffd98a" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1000" fill="url(#spot)"/>`;
    s += `<g opacity="${clamp(k)}" transform="translate(0 ${(1 - clamp(k)) * 40})">${charAt(CAST[p.cast], { t, expr: p.expr || 'determined', pose: p.pose || 'hips', facing: 0.25 }, 280, 20, 520, 1040)}</g>`;
    if (p.name) { const k2 = pop(c.at(p.nameAt ?? 0) - 0.3, 0.5); s += `<g opacity="${clamp(k2)}" transform="translate(0 ${(1 - clamp(k2)) * 30})">${R(60, 800, 960, 170, 28, 'rgba(10,8,20,.82)', { stroke: H.gold, sw: 5 })}${TX(540, 892, p.name, { size: 84, fill: H.gold, sw: 14 })}${p.sub ? TX(540, 944, p.sub, { size: 34, fill: C.ivory, sw: 9 }) : ''}</g>`; }
    return s + vign(0.55) + labels(c, p);
  },

  // ---------- event cards: year | text | icon ----------
  events(c, p) {
    const its = p.items || [], n = its.length, h = Math.min(250, 900 / n - 24), y0 = (1000 - (n * h + (n - 1) * 24)) / 2;
    let s = '';
    its.forEach((it, i) => {
      const a = c.at(it.at) - (it.dl || 0); if (a < 0) return; const k = pop(a, 0.5), y = y0 + i * (h + 24);
      s += `<g opacity="${clamp(k)}" transform="translate(${(1 - clamp(k)) * -120} 0)">${R(40, y, 1000, h, 28, 'rgba(18,14,34,.92)', { stroke: it.col || H.gold2, sw: 6 })}${TX(200, y + h / 2 + 24, it.year, { size: it.year.length > 5 ? 38 : 92, fill: it.col || H.gold, sw: 14 })}${P(600, y + h / 2 - 4, it.text, { size: it.size || 38, fill: C.ivory, stroke: ink, sw: 9, max: it.max || 17, lh: 1.15 })}${wi(it.icon, 940, y + h / 2, Math.min(1.1, h / 190), it.iconCol)}${it.cross ? `<path d="M60 ${y + 20} L1020 ${y + h - 20}" stroke="${H.red}" stroke-width="14" stroke-linecap="round" opacity="${clamp(pop(a - 0.6, 0.35))}"/>` : ''}</g>`;
    });
    return s + labels(c, p);
  },

  // ---------- Cổ Loa at dawn (spiral citadel) ----------
  coloa(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8);
    let s = sky('skc', '#2d2250', '#f2a35e', 0, 600) + `<circle cx="540" cy="560" r="${170 + Math.sin(t) * 5}" fill="#ffe3a0" opacity=".9"/>` + hills(580, '#241a2c', 40, 3) + `<rect y="600" width="1080" height="400" fill="#2c4a2e"/><path d="M0 600 H1080" stroke="${ink}" stroke-width="5"/>`;
    for (const [rx, ry, sw] of [[470, 150, 16], [340, 108, 15], [210, 66, 14]]) s += `<ellipse cx="540" cy="780" rx="${rx}" ry="${ry}" fill="none" stroke="${ink}" stroke-width="${sw + 8}"/><ellipse cx="540" cy="780" rx="${rx}" ry="${ry}" fill="none" stroke="#8a6a3a" stroke-width="${sw}"/><ellipse cx="540" cy="${780 - 4}" rx="${rx}" ry="${ry}" fill="none" stroke="#a88a52" stroke-width="4" opacity=".7"/>`;
    s += `<rect x="470" y="690" width="140" height="90" fill="#a8483a" stroke="${ink}" stroke-width="6"/><path d="M450 698 L540 640 L630 698Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>` + flag(630, 700, t, { w: 70, h: 44, col: H.red, pole: 100 }) + flag(430, 706, t + 1, { w: 70, h: 44, col: H.red, pole: 100 });
    s += `<g transform="translate(540 330) scale(${0.6 + 0.4 * clamp(k)})" opacity="${clamp(k)}">${wi('crown', 0, -120, 1.5)}${TX(0, 40, p.year || '939', { size: 170, fill: C.ivory, sw: 24 })}</g>`;
    if (p.sub) { const k2 = pop(c.at(p.subAt ?? 0) - 0.5, 0.5); s += `<g opacity="${clamp(k2)}">${R(60, 880, 960, 100, 26, 'rgba(10,8,20,.8)', { stroke: H.gold, sw: 4 })}${TX(540, 948, p.sub, { size: 46, fill: H.gold, sw: 10 })}</g>`; }
    return s + vign(0.5) + labels(c, p);
  },

  // ---------- closing card with the bronze drum ----------
  endcard2(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8), hit = Math.max(0, Math.sin(t * 3.2)) * 0.06;
    let s = sky('ske2', '#1d1233', '#c9633f', 0, 620) + `<circle cx="540" cy="470" r="${180 + Math.sin(t * 2) * 6}" fill="#ffcf7a" opacity=".55"/>`;
    for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 + t * 0.1; s += `<path d="M540 470 L${540 + Math.cos(a) * 900} ${470 + Math.sin(a) * 900}" stroke="#ffe3a0" stroke-width="10" opacity=".07"/>`; }
    s += hills(620, '#1b1420', 50, 5) + `<rect y="660" width="1080" height="340" fill="#0e2230"/>` + waves(666, t, { col: '#173a4d', amp: 5, h: 60 });
    s += `<g transform="translate(540 480) scale(${(2.8 + hit) * clamp(k)})">${WI.bronzedrum()}</g>`;
    s += `<g opacity="${clamp(k)}">${R(50, 770, 980, 210, 30, 'rgba(10,8,20,.85)', { stroke: H.gold, sw: 6 })}${TX(540, 850, p.l1 || '', { size: 78, fill: H.gold, sw: 14 })}${TX(540, 930, p.l2 || '', { size: 46, fill: C.ivory, sw: 10 })}</g>`;
    return s + vign(0.5);
  },
  // ---------- Ung Châu 1075: cross-section of the siege. ph: 0 Lý army arrives, 1 ladders + fire from the wall, 2 earth-bag ramp grows, 3 breach (soldiers swarm up, city burns) ----------
  uc_siege(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), GY = 800, WX = 610, WT = 400;
    const arrive = eio(clamp(f / 0.9)), lad = clamp((f - 0.9) / 0.5) * (1 - clamp((f - 2.3) / 0.6)), rp = eio(clamp((f - 2) / 1.1)), brk = clamp((f - 3.1) / 0.6);
    let s = sky('skus', '#2b2f4a', '#d6935a', 0, 600) + `<g opacity="${brk * 0.55}"><rect width="1080" height="600" fill="#7a2a14"/></g>` + cloud(240 + Math.sin(t * 0.2) * 20, 150, 1.1, '#3a3050', 0.7) + cloud(820, 230, 0.9, '#3a3050', 0.6) + hills(600, '#2b3a46', 60, 3);
    s += `<rect y="${GY}" width="1080" height="260" fill="#5a4a32"/><path d="M0 ${GY} H1080" stroke="${ink}" stroke-width="5"/>`;
    for (const [x, k] of [[700, 1.1], [830, 1.4], [960, 1.1], [1060, 1.3]]) s += hut(x, WT + 20, k, { fire: brk > 0.3, t });
    s += `<rect x="${WX}" y="${WT}" width="520" height="${GY - WT}" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>`;
    for (let i = 0; i < 9; i++) s += `<rect x="${WX + 6 + i * 60}" y="${WT - 34}" width="38" height="36" fill="#8a7a5c" stroke="${ink}" stroke-width="4.5"/>`;
    for (let r = 0; r < 7; r++) s += `<path d="M${WX} ${WT + 50 + r * 50} H1100" stroke="#6a5c40" stroke-width="3" opacity=".6"/>`;
    s += `<path d="M${WX + 230} ${GY} V${GY - 150} Q${WX + 290} ${GY - 220} ${WX + 350} ${GY - 150} V${GY}Z" fill="#2a1d12" stroke="${ink}" stroke-width="6"/>` + [WX + 80, WX + 440].map(x => `<rect x="${x}" y="${WT + 80}" width="14" height="54" fill="#1a120c" stroke="${ink}" stroke-width="3"/>`).join('');
    const dOp = 1 - clamp((f - 3.2) / 0.5);
    for (let i = 0; i < 5; i++) s += soldier({ x: WX + 70 + i * 92, y: WT - 6, s: 1.0, side: 'h', t, weapon: i % 2 ? 'bow' : 'spear', flip: true, seed: i + 3, op: dOp, raise: Math.max(0, Math.sin(t * 5 + i)) });
    s += flag(WX + 440, WT - 130 + brk * 120, t, { w: 110, h: 70, col: '#8a1f26', text: '宋', pole: 220, ts: 44, op: 1 - brk * 0.6 });
    const march = f < 0.9 ? 1 : 0;
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
      if (f > 2.3 && r === 0 && i > 2) continue;
      s += soldier({ x: 80 + i * 84 + r * 40 - (1 - arrive) * 460, y: GY + 80 + r * 80, s: 1.4, side: 'v', t, walk: march, weapon: i % 3 ? 'spear' : 'sword', seed: i + r * 9 });
    }
    s += flag(60, GY + 10, t + 1, { w: 120, h: 76, col: H.red, pole: 260, op: arrive });
    if (lad > 0) for (let i = 0; i < 3; i++) {
      const bx = WX - 190 + i * 48, by = GY + 6, tx = WX - 6, ty = WT + 4 + i * 6;
      s += `<g opacity="${lad}"><path d="M${bx} ${by} L${tx} ${ty}" stroke="${ink}" stroke-width="16" stroke-linecap="round"/><path d="M${bx} ${by} L${tx} ${ty}" stroke="${H.wood}" stroke-width="8" stroke-linecap="round"/>${[0.2, 0.4, 0.6, 0.8].map(u => `<path d="M${bx + (tx - bx) * u - 10} ${by + (ty - by) * u} h20" stroke="${H.wood2}" stroke-width="5"/>`).join('')}</g>`;
      if (f > 1.4) s += flame(tx - 20 - (i % 2) * 40, ty + 70 + i * 90, 0.7 * lad, t, i);
    }
    if (f > 1.2 && f < 2.6) for (let i = 0; i < 4; i++) { const u = (t * 0.9 + i / 4) % 1; s += flame(lerp(WX + 20, WX - 140, u), lerp(WT - 20, GY, u * u), 0.4, t, i + 5); }
    if (rp > 0) {
      const tx = WX - 6, ty = lerp(GY, WT + 20, rp), bx = lerp(WX - 40, WX - 300, rp);
      s += `<path d="M${bx} ${GY} L${tx} ${ty} V${GY}Z" fill="#8a6a3a" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`;
      for (let i = 0; i < 16; i++) { const u = (i % 8) / 8, v = Math.floor(i / 8), px = lerp(bx + 30, tx - 14, u) + v * 10, py = lerp(GY - 14, ty + 14, u) + v * 26; if (py > ty) s += `<ellipse cx="${px}" cy="${py}" rx="30" ry="15" fill="#a78a52" stroke="${ink}" stroke-width="4"/>`; }
      if (brk < 1) for (let i = 0; i < 3; i++) { const u = (t * 0.5 + i / 3) % 1, x = lerp(bx - 220, bx + 20, u), y = GY + 14 + (i % 2) * 20; s += soldier({ x, y, s: 0.9, side: 'v', t, walk: 1, seed: i + 30 }) + `<ellipse cx="${x + 4}" cy="${y - 100}" rx="24" ry="13" fill="#a78a52" stroke="${ink}" stroke-width="4"/>`; }
    }
    if (brk > 0) {
      const tx = WX - 6, ty = WT + 20, bx = WX - 300;
      for (let i = 0; i < 6; i++) { const u = (t * 0.55 + i / 6) % 1, x = lerp(bx + 30, tx + 120 * u * u, u), y = lerp(GY - 20, ty - 10, Math.min(1, u * 1.1)); s += soldier({ x, y, s: 0.9, side: 'v', t, walk: 1, weapon: 'sword', seed: i + 60, raise: 1 }); }
      for (let i = 0; i < 4; i++) s += flame(WX + 80 + i * 130, WT - 20, 0.9 * brk, t, i + 11) + smoke(WX + 80 + i * 130, WT - 60, t + i, 4, 1.4);
    }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Khâm / Liêm 1075: Lý ships land on the coast, Song fort falls. ph: 0 ships approach, 1 landing, 2 flag changes ----------
  uc_coast(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), SY = 600;
    const appr = eio(clamp(f / 1.4)), land = clamp((f - 1.4) / 0.6), fall = eio(clamp((f - 2.2) / 0.7));
    let s = sky('skuc', '#2b3050', '#e2a16a', 0, 560) + `<circle cx="300" cy="420" r="80" fill="#ffdc9a" opacity=".7"/>` + cloud(700 + Math.sin(t * 0.2) * 20, 130, 1.1, '#3a3050', 0.7) + hills(560, '#2a3a46', 60, 4);
    s += `<rect y="${SY}" width="1080" height="400" fill="#16394d"/>` + waves(SY + 6, t, { col: '#1d4c64', amp: 6, h: 80 }) + waves(SY + 80, t, { col: '#173f55', amp: 8, ph: 1, len: 160, h: 80 });
    s += `<path d="M640 ${SY} Q760 ${SY - 30} 1100 ${SY - 40} V1010 H600Z" fill="#a89060" stroke="${ink}" stroke-width="6"/>`;
    s += `<rect x="800" y="380" width="260" height="200" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>` + Array.from({ length: 5 }, (_, i) => `<rect x="${806 + i * 52}" y="352" width="30" height="30" fill="#8a7a5c" stroke="${ink}" stroke-width="4"/>`).join('') + `<path d="M780 392 L930 320 L1080 392Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`;
    s += flag(960, 330, t, { w: 100, h: 64, col: fall > 0.5 ? H.red : '#8a1f26', text: fall > 0.5 ? '' : '宋', pole: 200, ts: 40 });
    for (let i = 0; i < 3; i++) s += soldier({ x: 850 + i * 70, y: 560 + (i % 2) * 8, s: 0.8, side: 'h', t, flip: true, seed: i, op: 1 - fall });
    if (fall > 0) s += flame(900, 440, 0.8 * fall, t, 2) + smoke(900, 400, t, 4, 1.2);
    for (let i = 0; i < 3; i++) { const x = lerp(-60 - i * 90, 330 + i * 110, appr), y = SY + 70 + i * 60 + Math.sin(t * 1.5 + i) * 5; s += vietBoat({ x, y, s: 0.78 - i * 0.04, t, row: 1 - appr * 0.4, seed: i }); }
    if (land > 0) for (let i = 0; i < 5; i++) { const x = lerp(560, 760 + i * 34, land), y = lerp(SY + 40, SY - 28, land) + (i % 2) * 14; s += soldier({ x, y, s: 0.9, side: 'v', t, walk: land < 1 ? 1 : 0, weapon: i % 2 ? 'sword' : 'spear', seed: i + 20, op: clamp(land * 3) }); }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Như Nguyệt 1077: cross-section of the river line (north bank = Song camp, south bank = Lý rampart) ----------
  nnline(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), nk = keyed(c, p.night, 0);
    const WL = 700;                                   // waterline
    let s = sky('sknn', '#3b4a6c', '#e1a77c', 0, 620) + `<g opacity="${nk}">${sky('sknn2', '#05061a', '#1b1c40', 0, 620)}`;
    for (let i = 0; i < 40; i++) s += `<circle cx="${(i * 197) % 1080}" cy="${(i * 83) % 420}" r="${1 + (i % 3) * 0.7}" fill="#fff" opacity="${0.4 + 0.5 * Math.abs(Math.sin(t * 1.5 + i))}"/>`;
    s += `<circle cx="860" cy="170" r="70" fill="#f3ecc8"/><circle cx="860" cy="170" r="110" fill="#f3ecc8" opacity=".12"/></g>`;
    s += cloud(220 + Math.sin(t * 0.2) * 20, 150, 1.1, '#3a3050', 0.7) + cloud(760 + Math.sin(t * 0.15) * 20, 230, 0.9, '#3a3050', 0.6);
    s += hills(560, '#2b3a46', 70, 2) + hills(590, '#223020', 45, 5);
    // water body + hidden stakes + translucent top layer
    s += `<rect x="320" y="${WL}" width="470" height="310" fill="#173a52"/>`;
    const spk = fade(c.at(p.spikesAt ?? 99) + 0.01, 0.6) || (p.spikes ? 1 : 0);
    for (let i = 0; i < 8; i++) s += stake(410 + i * 34, 905, 195, 0.8, { op: 0.9 });
    s += `<rect x="320" y="${WL}" width="470" height="310" fill="#2a6a8c" opacity="${0.5 - 0.3 * spk}"/>` + waves(WL, t, { col: 'rgba(120,190,220,.45)', amp: 5, len: 90, h: 22, x0: 320, x1: 790 });
    if (spk > 0) s += `<g opacity="${spk}">${TX(545, 936, 'BÃI CHÔNG NGẦM', { size: 30, fill: H.gold, sw: 8 })}</g>`;
    // banks
    s += `<path d="M-20 1010 V600 H290 Q340 612 362 700 Q382 780 400 930 V1010Z" fill="#6b4c32" stroke="${ink}" stroke-width="6"/><path d="M-20 600 H290 Q340 612 360 692 L-20 692Z" fill="#587a40" opacity=".9"/><path d="M-20 600 H290 Q340 612 362 700" fill="none" stroke="${ink}" stroke-width="7"/>`;
    s += `<path d="M1100 1010 V600 H800 Q750 612 728 700 Q708 780 690 930 V1010Z" fill="#6b4c32" stroke="${ink}" stroke-width="6"/><path d="M1100 600 H800 Q750 612 730 692 L1100 692Z" fill="#587a40" opacity=".9"/><path d="M1100 600 H800 Q750 612 728 700" fill="none" stroke="${ink}" stroke-width="7"/>`;
    // south bank (Lý): palisade of bamboo stakes in two rows + soldiers + flag
    const wk = fade(c.at(p.wallAt ?? 0) + 0.01, 0.8);
    for (let i = 0; i < 9; i++) s += stake(815 + i * 29, 606 - (i % 2) * 6, (96 + (i % 3) * 10) * clamp(wk), 0.85, { lean: -3 });
    for (let i = 0; i < 6; i++) { const aim = (f > 2 && f < 3.3) ? 1 : 0; s += soldier({ x: 850 + i * 38, y: 598 + (i % 2) * 6, s: 0.78, side: 'v', t, flip: true, weapon: aim ? 'bow' : 'spear', seed: i, raise: aim }); }
    s += flag(960, 596 - 76 - 24, t, { w: 100, h: 66, col: H.red, text: 'LÝ', pole: 250, ts: 34 });
    // north bank (Song): tents, flag, soldiers
    const fled = clamp((f - 6.2) / 1.0);
    const burn = clamp((f - 6.4) / 0.6);
    for (const [x, sc] of [[60, 1.1], [185, 0.95]]) s += `<g transform="translate(${x} 600) scale(${sc})"><path d="M-62 0 L0 -92 L62 0Z" fill="#b2433a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-14 0 L0 -44 L14 0Z" fill="#3a1a18" stroke="${ink}" stroke-width="3"/></g>` + (burn > 0 ? flame(x, 560, 0.9 * burn, t, x) : '');
    s += flag(262, 600 - 76 - 24, t, { w: 100, h: 66, col: '#8a1f26', text: '宋', pole: 220, ts: 42, op: 1 - fled });
    for (let i = 0; i < 5; i++) { const x = 95 + i * 36 - fled * 330 - (i % 2) * fled * 60; if (x > -40) s += soldier({ x, y: 600 + (i % 2) * 6, s: 0.78, side: 'h', t, walk: fled > 0 ? 1 : 0, seed: i + 7, op: 1 - clamp((f - 7.6) / 0.6) }); }
    // catapult on the north bank (stalemate phase)
    if (f > 3.6 && f < 6.3) { const k = 1 - clamp((f - 5.9) / 0.4), arm = -40 + Math.max(0, Math.sin(t * 3.4)) * 90; s += `<g opacity="${k}" transform="translate(235 600)"><rect x="-34" y="-16" width="68" height="16" fill="${H.wood}" stroke="${ink}" stroke-width="4"/><circle cx="-22" cy="2" r="9" fill="${H.wood2}" stroke="${ink}" stroke-width="3"/><circle cx="22" cy="2" r="9" fill="${H.wood2}" stroke="${ink}" stroke-width="3"/><g transform="translate(0 -16) rotate(${arm})"><path d="M0 0 L58 -6" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M0 0 L58 -6" stroke="${H.wood}" stroke-width="7" stroke-linecap="round"/><circle cx="62" cy="-6" r="8" fill="#8a8f98" stroke="${ink}" stroke-width="3"/></g></g>`; }
    // stones flying north -> south, lost in the rampart
    if (f > 3.8 && f < 6.0) for (let i = 0; i < 3; i++) { const u = ((t * 0.6 + i / 3) % 1), x = 270 + u * 520, y = 560 - Math.sin(u * Math.PI) * 190 + u * 30; s += `<circle cx="${x}" cy="${y}" r="9" fill="#8a8f98" stroke="${ink}" stroke-width="3"/>`; if (u > 0.9) s += `<circle cx="${x}" cy="${y}" r="${(u - 0.9) * 200}" fill="none" stroke="#e8dcc0" stroke-width="3" opacity="${1 - (u - 0.9) * 8}"/>`; }
    // raft: built on the bank, then it crosses, then it sinks on the hidden stakes
    if (f >= 1) {
      let cx, cy, tilt = 0, op = 1, sc = 1;
      if (f < 2) { cx = 335; cy = 692; sc = clamp(f - 1) * 0.9 + 0.1; } else if (f < 2.9) { cx = lerp(380, 565, eio((f - 2) / 0.9)); cy = WL + 4 + Math.sin(t * 5) * 3; } else { const k = f - 2.9; cx = 565 + k * 6; cy = WL + 4 + k * 200; tilt = k * 38; op = 1 - clamp((k - 0.6) / 0.5); }
      if (op > 0) {
        s += `<g transform="translate(${cx} ${cy}) rotate(${tilt}) scale(${sc})" opacity="${op}"><path d="M-84 0 H84" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M-84 0 H84" stroke="${H.wood}" stroke-width="14" stroke-linecap="round"/>`;
        for (let i = 0; i < 4; i++) s += soldier({ x: -54 + i * 36, y: -6, s: 0.62, side: 'h', t, seed: i + 20, walk: 0.4 });
        s += `</g>`;
      }
      if (f > 2.9 && f < 3.8) for (let i = 0; i < 6; i++) { const u = clamp((f - 2.9 + i * 0.05) / 0.8), a = i * 1.05; s += `<circle cx="${cx + Math.cos(a) * 60 * u}" cy="${WL - Math.sin(u * Math.PI) * 70 - Math.abs(Math.sin(a)) * 30}" r="${6 - u * 3}" fill="#dff2fb" stroke="${ink}" stroke-width="2.5" opacity="${1 - u}"/>`; }
      // arrow volleys
      if (f > 2.0 && f < 3.3) for (let i = 0; i < 9; i++) { const u = (t * 1.4 + i / 9) % 1, x0 = 840 + (i % 3) * 40, y0 = 560, tx = cx, ty = WL - 10, x = lerp(x0, tx, u), y = lerp(y0, ty, u) - Math.sin(u * Math.PI) * 120, ang = Math.atan2(lerp(y0, ty, u + 0.02) - Math.sin((u + 0.02) * Math.PI) * 120 - y, lerp(x0, tx, u + 0.02) - x) * 57.3; s += `<g transform="translate(${x} ${y}) rotate(${ang})"><path d="M-18 0 H12" stroke="${ink}" stroke-width="5"/><path d="M12 0 l-5 -4 v8Z" fill="${H.steel}" stroke="${ink}" stroke-width="2"/></g>`; }
    }
    // Lý boats + soldiers crossing for the counter-attack (night)
    if (f > 6 && f < 8.2) {
      const u = eio(clamp((f - 6) / 1.3)), bx = lerp(720, 400, u);
      for (let i = 0; i < 3; i++) s += vietBoat({ x: bx + i * 90, y: WL + 6 + i * 4, s: 0.4, t: t + i, flip: false, fire: 0.1 });
      const ru = clamp((f - 7.1) / 0.8); if (ru > 0) for (let i = 0; i < 4; i++) s += soldier({ x: lerp(360, 150, ru) - i * 40, y: 600 + (i % 2) * 6, s: 0.78, side: 'v', t, walk: 1, flip: false, weapon: 'sword', seed: i + 40, op: clamp(ru * 3) });
    }
    if (burn > 0) s += smoke(150, 540, t, 5, 1.0 * burn) + smoke(300, 540, t + 1.3, 4, 0.8 * burn);
    // night tint over everything except flames drawn above
    s += `<rect width="1080" height="1000" fill="#05061a" opacity="${0.4 * nk}"/>`;
    if (burn > 0) { s += `<defs><radialGradient id="fg"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".55"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs><circle cx="150" cy="570" r="${300 * burn}" fill="url(#fg)" opacity="${burn}"/>`; }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Chi Lăng 1427: marsh valley ambush (side view). ph: 0 quiet, 1-2 Ming column pursues decoys, 2.2+ ambush, 3+ rout ----------
  valley(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), GY = 740;
    let s = sky('skv', '#3a4a5a', '#c9b48a', 0, 620) + cloud(240 + Math.sin(t * 0.2) * 20, 150, 1.1, '#3a3a4a', 0.6) + cloud(800, 230, 0.9, '#3a3a4a', 0.5);
    s += hills(520, '#2a3a3c', 80, 3) + hills(580, '#1f3326', 55, 6);
    // marsh in the middle of the valley
    s += `<path d="M300 ${GY} Q540 ${GY - 26} 800 ${GY} L820 1000 H280Z" fill="#3c5a3a" stroke="${ink}" stroke-width="5"/><ellipse cx="560" cy="${GY + 70}" rx="230" ry="36" fill="#2e6b60" opacity=".85"/><ellipse cx="500" cy="${GY + 150}" rx="190" ry="30" fill="#2e6b60" opacity=".8"/>`;
    for (let i = 0; i < 16; i++) { const x = 330 + i * 30 + (i % 3) * 6, y = GY + 20 + (i % 4) * 46; s += `<path d="M${x} ${y} q-4 -34 2 -56 M${x + 7} ${y} q4 -30 -2 -48" stroke="#6f8f3a" stroke-width="4" fill="none" stroke-linecap="round" transform="rotate(${Math.sin(t * 2 + i) * 4} ${x} ${y})"/>`; }
    // side hills (foreground) with trees: ambush positions
    s += `<path d="M-20 1010 V560 Q120 500 270 600 Q330 650 320 ${GY} V1010Z" fill="#35482c" stroke="${ink}" stroke-width="6"/><path d="M1100 1010 V560 Q960 500 810 600 Q750 650 760 ${GY} V1010Z" fill="#35482c" stroke="${ink}" stroke-width="6"/>`;
    for (const [x, y, k] of [[60, 600, 1.3], [200, 590, 1.1], [120, 700, 1.0], [880, 590, 1.2], [1000, 600, 1.3], [940, 700, 1.0]]) s += tree(x, y, k);
    // decoys (Lam Sơn feints retreat) and Ming column
    const ming = clamp(f / 2.1), stall = clamp((f - 2.3) / 1.4), rout = clamp((f - 3.4) / 1.0), vanish = clamp((f - 4.6) / 0.8);
    const head = lerp(-140, 520, eio(ming)) + stall * 20;
    if (f > 0.2 && f < 2.3) for (let i = 0; i < 3; i++) s += soldier({ x: head + 220 + i * 46, y: GY - 30 + (i % 2) * 10, s: 0.8, side: 'v', t, walk: 1, flip: false, weapon: 'spear', seed: i + 50, op: 1 - clamp((f - 1.8) / 0.5) });
    if (f > 0.2) for (let i = 0; i < 7; i++) { const x = head - i * 64 - rout * 40, y = GY - 30 + (i % 2) * 12 + stall * 16 + rout * Math.sin(i) * 6; if (x > -60) s += `<g transform="rotate(${rout * (i % 2 ? 14 : -12)} ${x} ${y})">${soldier({ x, y, s: 0.84, side: 'h', t, walk: stall < 0.5 ? 1 : 0, seed: i + 7, op: (1 - vanish) })}</g>`; }
    if (f > 0.2) s += flag(head - 80 - rout * 40, GY - 170 + stall * 30 + rout * 40, t, { w: 100, h: 66, col: '#8a1f26', text: '明', pole: 200, ts: 42, op: 1 - vanish });
    // ambush: Lam Sơn rushes down from both hills
    const am = clamp((f - 2.2) / 1.0);
    if (f > 2.2) for (const [sd, x0, x1] of [[0, 150, 330], [1, 930, 760]]) for (let i = 0; i < 5; i++) { const u = eio(clamp(am * 1.3 - i * 0.1)), x = lerp(x0 + (sd ? 1 : -1) * i * 14, x1 + (sd ? 1 : -1) * i * 20, u), y = lerp(600 + (i % 2) * 40, GY - 10 + (i % 3) * 12, u); s += soldier({ x, y, s: 0.9, side: 'v', t, walk: u < 1 ? 1 : 0, flip: sd === 1, weapon: i % 2 ? 'sword' : 'bow', seed: i + 80 + sd * 9 }); }
    if (f > 2.3 && f < 4.2) for (let i = 0; i < 10; i++) { const u = (t * 1.3 + i / 10) % 1, left = i % 2 === 0, x0 = left ? 280 : 800, x = lerp(x0, 560 + (i % 5 - 2) * 40, u), y = lerp(620, GY - 40, u) - Math.sin(u * Math.PI) * 110, ang = Math.atan2(lerp(620, GY - 40, u + 0.02) - lerp(620, GY - 40, u) + 4, (left ? 1 : -1) * 6) * 180 / Math.PI; s += `<g transform="translate(${x} ${y}) rotate(${left ? ang : 180 - ang})"><path d="M-16 0 H14" stroke="${ink}" stroke-width="4"/><path d="M14 0 l-8 -5 v10Z" fill="${H.steel}" stroke="${ink}" stroke-width="2"/></g>`; }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Hàm Tử / Chương Dương 1285: fleets on the Hồng river. ph: 0 Yuan anchored, 1 Trần boats approach + reeds ambush, 2 clash, 3+ Yuan ships burn & sink ----------
  riverbattle(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), WY = 600;
    let s = sky('skrb', '#2a2f4a', '#c27a5a', 0, 600) + cloud(220, 140, 1.3, '#3a3350', 0.7) + cloud(780, 100, 1.1, '#33304a', 0.7) + hills(560, '#1c2a3a', 50, 4);
    s += `<rect y="${WY}" width="1080" height="400" fill="#15384a"/>` + waves(WY + 6, t, { col: '#1d4a60', amp: 7, h: 60 }) + waves(WY + 120, t, { col: '#173f55', amp: 9, len: 150, ph: 2, h: 280 });
    // reed bank (far) with hidden Trần soldiers who pop out at f >= 1.2
    for (let i = 0; i < 18; i++) { const x = 20 + i * 60 + (i % 3) * 8; s += `<path d="M${x} ${WY + 8} q-5 -44 3 -70 M${x + 9} ${WY + 8} q5 -38 -3 -60" stroke="#6f8f3a" stroke-width="5" fill="none" stroke-linecap="round" transform="rotate(${Math.sin(t * 2 + i) * 4} ${x} ${WY})"/>`; }
    const sk = clamp((f - 1.1) / 0.6), burn = clamp((f - 2.4) / 1.2), sink = clamp((f - 3.3) / 1.3);
    if (sk > 0) for (let i = 0; i < 8; i++) s += soldier({ x: 110 + i * 120, y: WY + 6 + (i % 2) * 8, s: 0.62, side: 'v', t, weapon: i % 2 ? 'bow' : 'spear', seed: i + 30, raise: i % 2 ? 1 : 0, op: sk });
    // Yuan ships (anchored, then burning and sinking)
    for (const [x, y, sc, sd] of [[260, 790, 0.62, 0], [560, 850, 0.7, 1], [850, 780, 0.6, 2]]) {
      const lean = burn * (sd % 2 ? 9 : -9) + sink * (sd % 2 ? 22 : -22), yy = y + sink * 90 + Math.sin(t * 1.6 + sd) * 3;
      s += yuanShip({ x: x + Math.sin(t * 0.7 + sd) * 4, y: yy, s: sc, t, tilt: lean, fire: burn, burn, seed: sd, flag: true, op: 1 - clamp((f - 4.4) / 0.8) });
    }
    // Trần boats come in from both sides
    const ap = eio(clamp((f - 0.9) / 1.3));
    if (f > 0.9) for (let i = 0; i < 4; i++) { const x0 = (i % 2 ? 1240 : -160) + (i % 2 ? i * 40 : -i * 40), x1 = [180, 960, 420, 720][i]; s += vietBoat({ x: lerp(x0, x1, ap), y: 700 + (i % 2) * 36, s: 0.42, t: t + i, flip: i % 2 === 0, row: 1, fire: burn > 0 ? 0.2 : 0, op: 1 - clamp((f - 4.8) / 0.6) }); }
    // arrows
    if (f > 1.5 && f < 3.6) for (let i = 0; i < 10; i++) { const u = (t * 1.3 + i / 10) % 1, x0 = 80 + (i % 5) * 220, x = lerp(x0, 260 + (i % 3) * 300, u), y = lerp(WY - 20, 800, u) - Math.sin(u * Math.PI) * 100; s += `<g transform="translate(${x} ${y}) rotate(${60 + Math.sin(i) * 8})"><path d="M-14 0 H12" stroke="${ink}" stroke-width="4"/><path d="M12 0 l-8 -5 v10Z" fill="${H.steel}" stroke="${ink}" stroke-width="2"/></g>`; }
    if (burn > 0) { for (const x of [260, 560, 850]) s += smoke(x, 720, t + x, 4, 1.4 * burn) + flame(x, 780, 1.1 * burn, t, x); s += `<defs><radialGradient id="rbg"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".5"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs><circle cx="560" cy="760" r="${520 * burn}" fill="url(#rbg)"/>`; }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Bô Cô 1408: quân Hậu Trần (bờ trái, trống) đánh thủy quân Minh (cờ 明) rồi quân Minh tan chạy ----------
  bc_river(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), WY = 600;
    let s = sky('skbc', '#2b2a46', '#c98a5e', 0, 600) + cloud(240, 130, 1.3, '#3a3350', 0.7) + cloud(800, 110, 1.1, '#33304a', 0.7) + hills(560, '#1c2a3a', 50, 6);
    s += `<rect y="${WY}" width="1080" height="400" fill="#17384a"/>` + waves(WY + 6, t, { col: '#1d4a60', amp: 6, h: 60 }) + waves(WY + 120, t, { col: '#173f55', amp: 8, len: 150, ph: 1, h: 280 });
    // bờ trái: lũy + trống lớn + quân Hậu Trần cờ đỏ
    s += `<path d="M0 ${WY - 8} H230 L300 ${WY + 40} H0Z" fill="#5a4330" stroke="${ink}" stroke-width="6"/>`;
    const hit = Math.max(0, Math.sin(t * 6.5)) * (f > 0.5 && f < 3.4 ? 1 : 0.15);
    s += drum(120, WY - 120, 0.9, hit) + flag(210, WY - 20, t, { w: 90, h: 56, col: H.red, pole: 130 });
    for (let i = 0; i < 4; i++) s += soldier({ x: 70 + i * 52, y: WY + 22, s: 0.55, side: 'v', t, weapon: i % 2 ? 'bow' : 'spear', seed: i + 40, raise: f > 1 ? 1 : 0 });
    // thuyền Minh: neo bên phải, rồi nghiêng, tan chạy sang phải và mờ dần
    const rout = clamp((f - 3.0) / 1.6);
    for (const [x, y, sc, sd] of [[640, 800, 0.62, 0], [880, 760, 0.6, 1], [800, 870, 0.7, 2]]) {
      const dx = rout * (520 + sd * 60), tl = (sd % 2 ? 1 : -1) * rout * 7, yy = y + Math.sin(t * 1.5 + sd) * 4;
      s += yuanShip({ x: x + dx + Math.sin(t * 0.7 + sd) * 4, y: yy, s: sc, t, tilt: tl, seed: sd, flag: true, op: 1 - clamp((f - 4.3) / 0.9), style: STYLE_MING_BC });
    }
    // thuyền Hậu Trần xông ra giữa sông
    const ap = eio(clamp((f - 0.8) / 1.6));
    if (f > 0.8) for (let i = 0; i < 4; i++) s += vietBoat({ x: lerp(150 + i * 60, 400 + i * 110, ap) + clamp((f - 3.2) / 1.4) * 140, y: 700 + (i % 2) * 40 + i * 6, s: 0.42, t: t + i, flip: false, row: 1 });
    // tên bắn qua lại
    if (f > 1.2 && f < 3.6) for (let i = 0; i < 10; i++) { const u = (t * 1.3 + i / 10) % 1, x = lerp(300 + (i % 4) * 60, 700 + (i % 3) * 90, u), y = lerp(WY - 10, 780, u) - Math.sin(u * Math.PI) * 110; s += `<g transform="translate(${x} ${y}) rotate(${40 + Math.sin(i) * 10})"><path d="M-14 0 H12" stroke="${ink}" stroke-width="4"/><path d="M12 0 l-8 -5 v10Z" fill="${H.steel}" stroke="${ink}" stroke-width="2"/></g>`; }
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- the poem "Nam quốc sơn hà" read at night on the river ----------
  poem(c, p) {
    const t = c.t;
    let s = sky('skpo', '#05061a', '#222148', 0, 1000);
    for (let i = 0; i < 60; i++) s += `<circle cx="${(i * 211) % 1080}" cy="${(i * 97) % 560}" r="${1 + (i % 3) * 0.7}" fill="#fff" opacity="${0.35 + 0.5 * Math.abs(Math.sin(t * 1.2 + i))}"/>`;
    s += `<circle cx="880" cy="150" r="64" fill="#f3ecc8"/><circle cx="880" cy="150" r="120" fill="#f3ecc8" opacity=".1"/>` + hills(640, '#0d1022', 60, 3);
    s += `<rect y="760" width="1080" height="240" fill="#0d1d33"/>` + waves(766, t, { col: '#152b4a', amp: 5, h: 240 });
    for (let i = 0; i < 7; i++) { const x = 90 + i * 150; s += `<path d="M${x} 766 q4 40 0 120" stroke="#ffb35a" stroke-width="10" opacity=".18" stroke-linecap="round"/>`; }
    // silhouettes of the Lý line on the south bank with torches
    s += `<path d="M0 760 Q540 740 1080 760 V800 H0Z" fill="#070914"/>`;
    for (let i = 0; i < 9; i++) { const x = 60 + i * 120; s += `<g transform="translate(${x} 752)"><path d="M-14 0 Q-14 -40 0 -44 Q14 -40 14 0Z" fill="#070914"/><circle cy="-52" r="10" fill="#070914"/><path d="M20 0 L26 -90" stroke="#070914" stroke-width="5"/>${i % 2 ? flame(-30, -30, 0.4, t, i) : ''}</g>`; }
    // scroll
    const k = pop(c.at(0), 0.7), lines = p.lines || [];
    s += `<g transform="translate(540 430) scale(${0.7 + 0.3 * clamp(k)})" opacity="${clamp(k)}"><rect x="-440" y="-250" width="880" height="500" rx="18" fill="#e8d4a0" stroke="${ink}" stroke-width="7"/><rect x="-420" y="-230" width="840" height="460" rx="10" fill="none" stroke="#a8843c" stroke-width="3"/><rect x="-462" y="-264" width="40" height="528" rx="16" fill="#8a3a2a" stroke="${ink}" stroke-width="6"/><rect x="422" y="-264" width="40" height="528" rx="16" fill="#8a3a2a" stroke="${ink}" stroke-width="6"/>${T(0, -168, p.title || 'NAM QUỐC SƠN HÀ', { size: 38, fill: '#8a3a2a', weight: 900, ls: 4 })}`;
    lines.forEach((l, i) => { const a = c.at(l.at) - (l.dl || 0); if (a < 0) return; const kk = clamp(a / 0.6), glow = clamp(1 - a / 2.4); s += `<g opacity="${kk}" transform="translate(0 ${(1 - kk) * 18})">${glow > 0 ? `<rect x="-400" y="${-110 + i * 84}" width="800" height="64" rx="12" fill="#ffd36a" opacity="${0.35 * glow}"/>` : ''}${T(0, -62 + i * 84, l.text, { size: p.size || 40, fill: '#2d1608', weight: 900 })}</g>`; });
    s += `</g>`;
    return s + vign(0.55) + labels(c, p);
  },

  // ---------- Hai Bà Trưng 40: nghĩa quân dựng cờ ở Mê Linh (trống đồng, cờ, quân tràn lên); p.fleeAt = quân Hán bỏ chạy ----------
  hbt_rally(c, p) {
    const t = c.t, k = pop(c.at(0), 0.8);
    let s = sky('skhr', '#2b1e4a', '#f08a4b', 0, 600) + `<circle cx="540" cy="520" r="${150 + Math.sin(t * 1.5) * 6}" fill="#ffd98a" opacity=".85"/>` + hills(580, '#2a1b2a', 46, 2) + hills(630, '#1f2a22', 30, 7);
    s += `<rect y="650" width="1080" height="350" fill="#4a5a34"/><path d="M0 650 H1080" stroke="${ink}" stroke-width="5"/>`;
    for (const [x, y] of [[90, 690], [980, 700]]) s += hut(x, y, 0.9);
    for (let i = 0; i < 12; i++) { const x = ((i * 120 - t * 20) % 1300 + 1300) % 1300 - 110; s += `<ellipse cx="${x}" cy="${700 + (i % 3) * 20}" rx="90" ry="16" fill="#e8c88a" opacity=".12"/>`; }
    const fa = c.at(p.fleeAt ?? 999);
    if (fa >= 0) for (let i = 0; i < 6; i++) { const x = lerp(260 + i * 50, -140, clamp((fa - i * 0.12) / 2.6)), y = 740 + (i % 3) * 36; s += soldier({ x, y, s: 0.9, side: 'h', t, walk: 1, flip: true, weapon: 'spear', seed: i + 8, op: 1 - clamp((fa - 2.2) / 0.6) }); }
    const adv = eio(clamp(c.lt / 3));
    for (let r = 0; r < 3; r++) for (let i = 0; i < 8; i++) { const x = lerp(-300, 120 + i * 118 + (r % 2) * 40, adv), y = 790 + r * 70, sc = 1 + r * 0.14; s += soldier({ x, y, s: sc, side: 'v', t, walk: adv < 0.98 ? 1 : 0.2, weapon: i % 3 === 0 ? 'bow' : i % 3 === 1 ? 'spear' : 'sword', seed: i + r * 5, raise: (Math.sin(t * 3 + i) > 0.6) ? 1 : 0 }); }
    s += drum(540, 590, 1.3, Math.max(0, Math.sin(t * 5)) * 0.8);
    for (const [fx, d] of [[150, 0], [330, 0.2], [750, 0.4], [930, 0.6]]) { const kk = pop(c.at(0) - d, 0.6); s += `<g transform="translate(${fx} 690) scale(${clamp(kk)})">${flag(0, -30, t + d, { w: 120, h: 76, col: H.red, text: 'TRƯNG', ts: 24, pole: 240 })}</g>`; }
    s += `<g transform="translate(540 290) scale(${0.7 + 0.3 * clamp(k)})" opacity="${clamp(k)}">${wi('flag', 0, 0, 2.2)}</g>`;
    return s + vign(0.45) + labels(c, p);
  },

  // ---------- Hai Bà Trưng 42: giao chiến trên đất liền. p.ph = [{at, v}] : 0 hai quân tiến lại · 1 giáp lá cà · 2 -> 3.5 nghĩa quân thất thế, lùi ----------
  hbt_clash(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), a = eio(clamp(f)), r = eio(clamp((f - 2) / 1.5)), clash = clamp(f - 0.7) * (1 - clamp((f - 3.4) / 0.8));
    let s = sky('skhc', '#2a2440', '#c0684a', 0, 560) + `<circle cx="780" cy="400" r="90" fill="#f0a35a" opacity=".55"/>` + cloud(240, 130, 1.2, '#3a3050', 0.7) + hills(520, '#2b1f2b', 50, 3) + hills(580, '#3a2a2a', 34, 6);
    s += `<rect y="640" width="1080" height="360" fill="#5a4330"/><path d="M0 640 H1080" stroke="${ink}" stroke-width="5"/>`;
    const vf = lerp(-120, 470, a) - r * 560, hf = lerp(1200, 560, a) - r * 560;
    for (let rr = 0; rr < 3; rr++) for (let i = 0; i < 6; i++) {
      const y = 760 + rr * 85, sc = 0.98 + rr * 0.15, vx = vf - i * 76 - rr * 26, hx = hf + i * 76 + rr * 26;
      s += soldier({ x: vx, y, s: sc, side: 'v', t, walk: a < 0.98 ? 1 : 0.3, weapon: i % 2 ? 'spear' : 'sword', seed: i + rr * 4, raise: Math.sin(t * 6 + i) > 0.3 ? 1 : 0, op: 1 - r * 0.45 * (i / 5) });
      s += soldier({ x: hx, y, s: sc, side: 'h', t, walk: a < 0.98 ? 1 : 0.3, flip: true, weapon: 'spear', seed: i + rr * 4 + 9, raise: Math.sin(t * 5 + i) > 0.3 ? 1 : 0 });
    }
    s += `<g transform="translate(${vf - 200} 700)">${flag(0, -40, t, { w: 110, h: 70, col: H.red, text: 'TRƯNG', ts: 22, pole: 230 })}</g><g transform="translate(${hf + 230} 700)">${flag(0, -40, t + 1, { w: 110, h: 70, col: '#7a1f24', text: '漢', ts: 40, pole: 230 })}</g>`;
    if (clash > 0) for (let i = 0; i < 7; i++) { const u = (t * 2.2 + i * 0.31) % 1; s += `<path d="M${(vf + hf) / 2 - 20 + i * 8} ${770 - u * 120} l${(i % 2 ? 1 : -1) * 22} -24" stroke="#fff3c0" stroke-width="5" stroke-linecap="round" opacity="${clash * (1 - u)}"/>`; }
    if (clash > 0) s += `<ellipse cx="${(vf + hf) / 2}" cy="840" rx="${150 + 60 * Math.sin(t * 4)}" ry="34" fill="#cfa77a" opacity="${0.28 * clash}"/>`;
    return s + vign(0.5) + labels(c, p);
  },

  // ---------- Hai Bà Trưng 43: bờ sông Hát lúc hoàng hôn (không vẽ cảnh tử trận; sóng lan, cờ đỏ cắm bên bờ) ----------
  hbt_hat(c, p) {
    const t = c.t, k = pop(c.at(0), 1.0);
    let s = sky('skhh', '#1a1233', '#c9633f', 0, 620) + `<circle cx="540" cy="520" r="${140 + Math.sin(t) * 4}" fill="#ffcf7a" opacity="${0.7 * clamp(k)}"/>` + hills(590, '#1b1420', 44, 4);
    s += `<rect y="620" width="1080" height="380" fill="#16384a"/>` + waves(626, t, { col: '#1d4a60', amp: 6, h: 60 }) + waves(740, t, { col: '#153a50', amp: 8, len: 150, ph: 2, h: 300 });
    for (let i = 0; i < 3; i++) { const u = ((t * 0.35 + i / 3) % 1); s += `<ellipse cx="540" cy="860" rx="${60 + u * 360}" ry="${14 + u * 60}" fill="none" stroke="#ffe3a0" stroke-width="${5 * (1 - u)}" opacity="${0.8 * (1 - u)}"/>`; }
    s += `<path d="M-40 900 Q300 860 640 915 V1000 H-40Z" fill="#2a3a24" stroke="${ink}" stroke-width="5"/>` + tree(960, 700, 1.0, 'bamboo') + tree(1030, 690, 0.8, 'bamboo');
    s += `<g transform="translate(90 930)">${flag(0, -30, t, { w: 110, h: 70, col: H.red, text: 'TRƯNG', ts: 22, pole: 260 })}</g>`;
    s += `<g opacity="${clamp(k)}">${charAt(CAST[p.cast || 'trungtrac'], { t, expr: 'sad', pose: 'idle', facing: 0.3 }, 260, 310, 300, 600)}</g>`;
    return s + vign(0.55) + labels(c, p);
  },

  // ---------- channel brand: full-frame 1080 x 1920 (BRAND.bare = no HUD / captions / hosts); uses the channel art in studio/assets/brand ----------
  histintro(c, p) {
    const t = c.lt, k = pop(t - 0.45, 0.8), zoom = 1 + 0.05 * clamp(t / 6);
    let s = brandBg(t, c.d, 0.5) + `<circle cx="540" cy="800" r="${420 + Math.sin(t * 2) * 12}" fill="#ffb15a" opacity="${0.18 * clamp(k)}"/>`;
    s += brandRays(t, 800, 0.09 * clamp(t / 0.6));
    for (const [a0, w] of [[0.45, 14], [0.62, 8]]) { const r = t - a0; if (r > 0 && r < 1.5) s += `<circle cx="540" cy="800" r="${120 + r * 900}" fill="none" stroke="#ffe3a0" stroke-width="${w * (1 - r / 1.5)}" opacity="${1 - r / 1.5}"/>`; }
    s += `<g transform="translate(540 820) scale(${(0.35 + 0.65 * clamp(k)) * zoom})" opacity="${clamp(k * 1.6)}"><circle r="528" fill="url(#lsh)"/><g mask="url(#lm)"><image href="/studio/assets/brand/logo.jpg" x="-480" y="-480" width="960" height="960" style="mix-blend-mode:screen"/></g></g>`;
    const sw = prog(t, 1.7, 2.6); if (sw > 0 && sw < 1) { const sx = -300 + eio(sw) * 1700; s += `<g transform="translate(540 820)" mask="url(#lm)"><path d="M${sx - 540} -480 L${sx - 390} -480 L${sx - 630} 480 L${sx - 780} 480Z" fill="#fff6d0" opacity=".45" style="mix-blend-mode:screen"/></g>`; }
    s += brandEmbers(t);
    const fl = t > 0.45 && t < 0.95 ? (1 - (t - 0.45) / 0.5) * 0.55 : 0; if (fl) s += `<rect width="1080" height="1920" fill="#ffe9b0" opacity="${fl}"/>`;
    s += tagline(t - 2.0, 1480);
    return s + brandVig();
  },
  histoutro(c, p) {
    const t = c.lt, k = pop(t - 0.1, 0.8), clickAt = p.clickAt ?? 3.4, clicked = t >= clickAt;
    let s = brandBg(t, c.d, 0.45) + `<circle cx="540" cy="620" r="${360 + Math.sin(t * 2) * 10}" fill="#ffb15a" opacity="0.16"/>` + brandRays(t, 620, 0.08);
    const r0 = t - 0.1; if (r0 > 0 && r0 < 1.2) s += `<circle cx="540" cy="620" r="${100 + r0 * 700}" fill="none" stroke="#ffe3a0" stroke-width="${10 * (1 - r0 / 1.2)}" opacity="${1 - r0 / 1.2}"/>`;
    s += `<g transform="translate(540 620) scale(${(0.4 + 0.6 * clamp(k)) * 0.8333 * (1 + Math.max(0, Math.sin(t * 3.2)) * 0.012)})" opacity="${clamp(k * 1.6)}"><circle r="520" fill="url(#lsh)"/><g mask="url(#lm)"><image href="/studio/assets/brand/logo.jpg" x="-480" y="-480" width="960" height="960" style="mix-blend-mode:screen"/></g></g>`;
    s += brandEmbers(t);
    // subscribe button + bell
    const bk = pop(t - 0.5, 0.5), press = clicked && t < clickAt + 0.18 ? 0.94 : 1, bw = 600, bx = 540 - bw / 2 - 70, by = 1130;
    const col = clicked ? '#3b3b46' : '#d92b2b';
    s += `<g transform="translate(${bx + bw / 2} ${by + 70}) scale(${clamp(bk) * press})" opacity="${clamp(bk)}"><rect x="${-bw / 2}" y="-70" width="${bw}" height="140" rx="70" fill="${col}" stroke="${ink}" stroke-width="8"/>${clicked ? `<path d="M-240 0 l30 30 l56 -64" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>${TX(40, 24, 'ĐÃ ĐĂNG KÝ', { size: 56, fill: '#fff', sw: 0, stroke: null })}` : TX(0, 24, 'ĐĂNG KÝ', { size: 64, fill: '#fff', sw: 0, stroke: null })}</g>`;
    const bell = clicked ? Math.sin((t - clickAt) * 22) * 18 * Math.exp(-(t - clickAt) * 2.2) : 0;
    s += `<g transform="translate(${bx + bw + 100} ${by + 70}) scale(${clamp(bk)})" opacity="${clamp(bk)}"><circle r="62" fill="#1d1a2b" stroke="${ink}" stroke-width="8"/><g transform="rotate(${bell} 0 -34)"><path d="M0 -40 C-30 -40 -34 -4 -40 18 H40 C34 -4 30 -40 0 -40Z" fill="#f6c453" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><circle cx="0" cy="26" r="9" fill="#f6c453" stroke="${ink}" stroke-width="5"/></g>${clicked ? `<circle cx="34" cy="-36" r="20" fill="#d92b2b" stroke="${ink}" stroke-width="5"/>${TX(34, -28, '1', { size: 26, fill: '#fff', sw: 0, stroke: null })}` : ''}</g>`;
    const ap = eio(prog(t, clickAt - 1.5, clickAt - 0.1)), px = lerp(930, bx + bw - 50, ap), py = lerp(1380, by + 135, ap) + (clicked ? Math.min(0.18, t - clickAt) * 40 : 0);
    if (t > clickAt - 1.6 && t < clickAt + 1.6) s += `<g transform="translate(${px} ${py}) rotate(-20)" opacity="${clamp((t - (clickAt - 1.6)) * 3) * clamp((clickAt + 1.6 - t) * 3)}"><path d="M0 0 L0 -70 Q0 -84 12 -84 Q24 -84 24 -70 V-40 Q24 -52 36 -52 Q48 -52 48 -40 V-34 Q48 -44 60 -44 Q72 -44 72 -32 V30 Q72 70 34 76 H18 Q-6 70 -22 40 L-30 22 Q-34 10 -22 8 Q-10 6 0 22Z" fill="#fff" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/></g>`;
    if (clicked && t < clickAt + 0.7) s += `<circle cx="${bx + bw / 2}" cy="${by + 70}" r="${60 + (t - clickAt) * 500}" fill="none" stroke="#fff" stroke-width="6" opacity="${1 - (t - clickAt) / 0.7}"/>`;
    const k3 = fade(t - (p.byeAt ?? 6.4), 0.6);
    s += `<g opacity="${k3}">${R(90, 1440, 900, 130, 30, 'rgba(10,8,20,.85)', { stroke: H.gold, sw: 5 })}${TX(540, 1522, 'HẸN GẶP LẠI Ở TRANG SỬ KẾ TIẾP', { size: 46, fill: H.gold, sw: 10 })}</g>`;
    s += tagline(t - 1.6, 1700, 0.8);
    return s + brandVig();
  },

  // ---------- Lê Hoàn 981: thung lũng Chi Lăng như `valley` nhưng cờ quân Tống (宋) ----------
  // thẻ thắng trận nhưng cờ ghi quốc hiệu 981 (ĐẠI CỒ VIỆT) thay vì ĐẠI VIỆT
  lh_victory(c, p) { return SCENES_WAR.victory(c, p).replace('ĐẠI VIỆT', 'ĐẠI CỒ VIỆT').replace('font-size="92"', 'font-size="66"'); },
  lh_valley(c, p) { return SCENES_WAR.valley(c, p).replace(/明<\/text>/g, '宋</text>'); },

  // ---------- Lê Hoàn 981: thủy quân Tống vào cửa Bạch Đằng. ph: 0 hạm đội Tống từ biển vào, 1 thuyền ta ló ra từ lau sậy chặn, 2 giao tranh + tên, 3+ thủy quân Tống quay đầu tháo ra biển ----------
  lh_river(c, p) {
    const t = c.t, f = keyed(c, p.ph, 0), WY = 600, SONG = { hull: '#3d3a46', sail: '#c9b48a', flagCol: '#8a1f26', flagText: '宋', trim: '#c9a24a' };
    let s = sky('sklr', '#2a3550', '#b9825a', 0, 600) + cloud(220, 140, 1.3, '#3a3350', 0.7) + cloud(780, 100, 1.1, '#33304a', 0.7) + hills(560, '#1c2a3a', 50, 7);
    s += `<rect y="${WY}" width="1080" height="400" fill="#15384a"/>` + waves(WY + 6, t, { col: '#1d4a60', amp: 7, h: 60 }) + waves(WY + 120, t, { col: '#173f55', amp: 9, len: 150, ph: 2, h: 280 });
    for (let i = 0; i < 18; i++) { const x = 20 + i * 60 + (i % 3) * 8; s += `<path d="M${x} ${WY + 8} q-5 -44 3 -70 M${x + 9} ${WY + 8} q5 -38 -3 -60" stroke="#6f8f3a" stroke-width="5" fill="none" stroke-linecap="round" transform="rotate(${Math.sin(t * 2 + i) * 4} ${x} ${WY})"/>`; }
    const sk = clamp((f - 1.0) / 0.6), clash = clamp((f - 1.8) / 0.8), flee = clamp((f - 3.0) / 2.4);
    if (sk > 0) for (let i = 0; i < 8; i++) s += soldier({ x: 110 + i * 120, y: WY + 6 + (i % 2) * 8, s: 0.62, side: 'v', t, weapon: i % 2 ? 'bow' : 'spear', seed: i + 30, raise: i % 2 ? 1 : 0, op: sk });
    // Song fleet: enters from the sea (right, ships face left), stalls under attack, then flees back out to sea
    const enter = eio(clamp((f + 0.9) / 1.9));
    for (const [xe, y, sc, sd] of [[760, 790, 0.62, 0], [520, 850, 0.7, 1], [880, 770, 0.58, 2]]) {
      const x = lerp(1400, xe, enter) + eio(flee) * (1500 - xe) + Math.sin(t * 0.7 + sd) * 4;
      s += yuanShip({ x, y: y + Math.sin(t * 1.6 + sd) * 3, s: sc, t, flip: true, tilt: (sd % 2 ? 1 : -1) * clash * 4 * (1 - flee), seed: sd, flag: true, fire: clash * (sd === 1 ? 0.5 : 0.2) * (1 - flee), style: SONG });
    }
    // Việt boats come out from the left bank
    const ap = eio(clamp((f - 0.9) / 1.3));
    if (f > 0.9) for (let i = 0; i < 4; i++) { const x1 = [180, 400, 300, 560][i]; s += vietBoat({ x: lerp(-180 - i * 60, x1, ap) + flee * i * 30, y: 700 + (i % 2) * 36, s: 0.42, t: t + i, flip: false, row: 1, fire: 0 }); }
    if (f > 1.6 && f < 3.4) for (let i = 0; i < 10; i++) { const u = (t * 1.3 + i / 10) % 1, x = lerp(160 + (i % 5) * 60, 560 + (i % 3) * 90, u), y = lerp(WY - 20, 790, u) - Math.sin(u * Math.PI) * 100; s += `<g transform="translate(${x} ${y}) rotate(${50 + Math.sin(i) * 8})"><path d="M-14 0 H12" stroke="${ink}" stroke-width="4"/><path d="M12 0 l-8 -5 v10Z" fill="${H.steel}" stroke="${ink}" stroke-width="2"/></g>`; }
    return s + vign(0.45) + labels(c, p);
  },
};

// ---- brand helpers (used by histintro / histoutro)
function brandBg(t, d, op) {
  const lsh = '<defs><radialGradient id="mg"><stop offset=".84" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><mask id="lm" maskUnits="userSpaceOnUse" x="-500" y="-500" width="1000" height="1000"><circle r="470" fill="url(#mg)"/></mask><radialGradient id="lsh"><stop offset=".0" stop-color="#0a0810" stop-opacity=".95"/><stop offset=".82" stop-color="#0a0810" stop-opacity=".9"/><stop offset="1" stop-color="#0a0810" stop-opacity="0"/></radialGradient></defs>';
  const pan = -200 - 1500 * clamp(t / Math.max(d, 1));
  return lsh + `<rect width="1080" height="1920" fill="#07050c"/><defs><clipPath id="bgc"><rect width="1080" height="1130"/></clipPath></defs><g clip-path="url(#bgc)"><image href="/studio/assets/brand/banner.jpg" x="${pan}" y="0" width="3412" height="1920" preserveAspectRatio="none" opacity="${op * clamp(t / 0.5)}"/></g><defs><linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07050c" stop-opacity=".85"/><stop offset=".35" stop-color="#07050c" stop-opacity=".25"/><stop offset=".5" stop-color="#07050c" stop-opacity=".3"/><stop offset=".6" stop-color="#07050c" stop-opacity="1"/><stop offset="1" stop-color="#07050c" stop-opacity="1"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#bgf)"/>`;
}
function brandRays(t, cy, op) {
  let s = ''; for (let i = 0; i < 18; i++) { const a = (i / 18) * Math.PI * 2 + t * 0.1; s += `<path d="M540 ${cy} L${540 + Math.cos(a) * 1600} ${cy + Math.sin(a) * 1600} L${540 + Math.cos(a + 0.06) * 1600} ${cy + Math.sin(a + 0.06) * 1600}Z" fill="#ffe3a0" opacity="${op}"/>`; } return s;
}
function brandEmbers(t) {
  let s = ''; for (let i = 0; i < 34; i++) { const x = (i * 97 + Math.sin(t * 0.8 + i) * 50) % 1080, y = 1950 - ((i * 211 + t * (70 + (i % 5) * 22)) % 2050), r = 2 + (i % 4); s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#ffcf7a" opacity="${0.25 + 0.5 * ((i % 3) / 3)}"/>`; } return s;
}
function tagline(a, y, sc = 1) {
  const k = pop(a, 0.6); if (k <= 0) return '';
  return `<g transform="translate(540 ${y}) scale(${sc * clamp(k)})" opacity="${clamp(k * 2)}"><rect x="-480" y="-52" width="960" height="104" rx="8" fill="#7a1a17" stroke="#c9962b" stroke-width="5"/><rect x="-466" y="-40" width="932" height="80" rx="4" fill="none" stroke="#c9962b" stroke-width="2" opacity=".7"/>${T(0, 12, 'NGÀN NĂM SỬ VIỆT — HÀO HÙNG DÒNG CHẢY — RẠNG DANH DÂN TỘC', { size: 23, fill: '#f6d27a', weight: 700, ls: 1.2 })}</g>`;
}
function brandVig() { return `<defs><radialGradient id="hv"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#hv)"/>`; }

const STYLE_MING_BC = { hull: '#3a3f55', sail: '#c9b88a', flagCol: '#7a1f24', flagText: '明', trim: '#d8b45e' };

// ============ Đông Bộ Đầu 1258 (tiền tố dbd_) ============
const dbdYurt = (x, y, s, burn, t, seed) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-70 0 V-44 Q-70 -96 0 -104 Q70 -96 70 -44 V0Z" fill="#cdbf9a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-70 -44 Q0 -62 70 -44" fill="none" stroke="${ink}" stroke-width="4" opacity=".6"/><path d="M-18 0 V-34 Q0 -44 18 -34 V0Z" fill="#2a1d12" stroke="${ink}" stroke-width="4"/>${burn > 0 ? `<rect x="-72" y="-108" width="144" height="110" fill="#ff7a2a" opacity="${0.45 * burn}"/>${flame(-20, -50, 0.9 * burn, t, seed)}${flame(26, -70, 0.7 * burn, t, seed + 2)}` : ''}</g>`;
// ---------- Đông Bộ Đầu: đêm tập kích doanh trại Mông Cổ bên sông. ph: 0 trại im lặng (giặc đói mệt), 1 thuyền Trần lặng lẽ áp bờ, 2 xung phong + lửa cháy, 3+ giặc bỏ chạy ----------
SCENES_WAR.dbd_camp = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), BY = 600;
  let s = sky('skdc', '#080c1c', '#2a2440', 0, 600) + `<circle cx="840" cy="150" r="58" fill="#f3e6b8" opacity=".85"/><circle cx="858" cy="140" r="52" fill="#0a0e20" opacity=".35"/>`;
  for (let i = 0; i < 26; i++) s += `<circle cx="${(i * 163) % 1080}" cy="${30 + (i * 97) % 330}" r="${1.5 + (i % 3)}" fill="#fff" opacity="${0.4 + 0.3 * Math.sin(t * 2 + i)}"/>`;
  s += hills(480, '#101a22', 40, 3) + `<rect y="${BY - 90}" width="1080" height="130" fill="#26301f"/><path d="M0 ${BY - 90} H1080" stroke="${ink}" stroke-width="5"/>`;
  s += `<rect y="${BY + 40}" width="1080" height="360" fill="#0f2a3a"/>` + waves(BY + 46, t, { col: '#16405a', amp: 5, h: 60 }) + waves(BY + 150, t, { col: '#102f45', amp: 7, len: 150, ph: 2, h: 250 });
  const burn = clamp((f - 2.2) / 1.2), flee = clamp((f - 3.4) / 1.6), assault = clamp((f - 1.9) / 0.9);
  // lều Mông Cổ + lửa trại
  [[150, 1.0], [400, 1.15], [650, 0.95], [900, 1.1]].forEach(([x, k], i) => { s += dbdYurt(x, BY - 20, k, burn * (i % 2 ? 1 : 0.85), t, i); });
  for (const x of [270, 780]) s += flame(x, BY - 14, 0.55 * (1 - burn * 0.3), t, x) + `<circle cx="${x}" cy="${BY - 40}" r="${90 + Math.sin(t * 9 + x) * 6}" fill="#ff9a3c" opacity=".12"/>`;
  // lính Mông Cổ (side 'y'): ngồi/đứng gác, rồi chạy sang phải
  for (let i = 0; i < 9; i++) {
    const bx = 90 + i * 112 + (i % 2) * 20, x = bx + flee * (700 + i * 40), y = BY - 6 + (i % 3) * 14, dead = (i % 4 === 3 ? clamp((f - 2.6) / 0.8) : 0);
    s += soldier({ x, y: y + dead * 12, s: 0.82, side: 'y', t, walk: flee > 0 ? 1 : 0, flip: flee > 0, weapon: i % 2 ? 'spear' : 'sword', seed: i + 60, op: (1 - clamp((f - 5.0) / 0.7)) * (1 - dead * 0.6) });
  }
  s += flag(60, BY - 20, t, { w: 90, h: 56, col: '#1d2a4a', text: '蒙', ts: 30, pole: 190, op: 1 - clamp((f - 4.4) / 0.6) });
  // thuyền Trần lặng lẽ áp bờ từ dưới sông
  const ap = eio(clamp((f - 0.7) / 1.5));
  if (f > 0.7) for (let i = 0; i < 4; i++) s += vietBoat({ x: lerp([-160, 1240, -240, 1320][i], [220, 520, 800, 980][i], ap), y: BY + 110 + (i % 2) * 70, s: 0.46, t: t + i, flip: i % 2 === 0, row: ap < 1 ? 1 : 0.2, flag: true });
  if (assault > 0) for (let i = 0; i < 10; i++) { const x = 140 + i * 90, u = eio(clamp(assault * 1.3 - i * 0.05)), y = lerp(BY + 70, BY + 6 + (i % 3) * 12, u); s += soldier({ x: x + (i % 2 ? 20 : -10) * (1 - u), y, s: 0.9, side: 'v', t, walk: u < 1 ? 1 : 0, weapon: i % 3 ? 'sword' : 'spear', raise: 1, seed: i + 100 }); }
  if (burn > 0) { for (const x of [150, 650]) s += smoke(x, BY - 100, t + x, 4, 1.3 * burn); s += `<defs><radialGradient id="dcb"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".5"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs><circle cx="540" cy="${BY - 40}" r="${560 * burn}" fill="url(#dcb)"/>`; }
  return s + vign(0.6) + labels(c, p);
};
// ---------- Thăng Long vắng người: ph 0 phố vắng + cổng mở, 1 quân Mông Cổ tiến vào, 2 nhà ngục: sứ giả bị giam ----------
SCENES_WAR.dbd_city = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), GY = 720;
  let s = sky('skcy', '#2a2238', '#c9855a', 0, 560) + `<circle cx="760" cy="400" r="86" fill="#f0b36a" opacity=".55"/>` + hills(540, '#2a1c28', 40, 2);
  s += `<rect y="${GY - 80}" width="1080" height="360" fill="#6b5238"/><path d="M0 ${GY - 80} H1080" stroke="${ink}" stroke-width="5"/>`;
  // tường thành + cổng + lầu
  s += `<rect x="20" y="380" width="1040" height="${GY - 460}" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>` + Array.from({ length: 17 }, (_, i) => `<rect x="${26 + i * 61}" y="352" width="38" height="32" fill="#8a7a5c" stroke="${ink}" stroke-width="4"/>`).join('');
  s += `<rect x="380" y="250" width="320" height="140" fill="#a8483a" stroke="${ink}" stroke-width="6"/><path d="M350 260 L540 180 L730 260Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M370 290 L540 222 L710 290" fill="none" stroke="${H.gold}" stroke-width="6"/>`;
  s += `<path d="M420 ${GY - 80} V490 Q540 400 660 490 V${GY - 80}Z" fill="#150d09" stroke="${ink}" stroke-width="7"/>`;
  s += TX(540, 340, 'THĂNG LONG', { size: 56, fill: H.gold, sw: 11 });
  // gió thổi lá/bụi
  for (let i = 0; i < 9; i++) { const x = ((t * 90 + i * 140) % 1300) - 100, y = GY - 20 + (i % 3) * 24 + Math.sin(t * 3 + i) * 10; s += `<path d="M${x} ${y} q10 -10 22 0 q-10 8 -22 0Z" fill="#b9985a" stroke="${ink}" stroke-width="2.5" opacity=".8"/>`; }
  // quân Mông Cổ vào thành
  const enter = clamp((f - 0.9) / 2.0);
  if (f > 0.9) for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) { const x = lerp(-120 - i * 90, 330 + i * 90, eio(enter)) + r * 30, y = GY + 50 + r * 60; s += soldier({ x, y, s: 1.0 + r * 0.15, side: 'y', t, walk: enter < 1 ? 1 : 0, weapon: i % 2 ? 'spear' : 'sword', seed: i + r * 8 + 20, op: 1 - clamp((f - 2.0) / 0.4) }); }
  if (f > 0.9) s += flag(60, GY + 40, t, { w: 90, h: 56, col: '#1d2a4a', text: '蒙', ts: 30, pole: 200, op: 1 - clamp((f - 2.0) / 0.4) });
  // nhà ngục
  const pr = clamp((f - 2.0) / 0.5);
  if (pr > 0) {
    s += `<g opacity="${pr}"><rect x="40" y="60" width="1000" height="880" rx="28" fill="#0e0a10" stroke="${H.gold2}" stroke-width="6"/><rect x="70" y="90" width="940" height="820" rx="18" fill="#1a1318"/>`;
    s += `<rect x="70" y="700" width="940" height="210" fill="#2a2018"/>`;
    // hai sứ giả: một người ngồi, một người nằm bất động
    s += `<g transform="translate(330 700)"><path d="M-40 0 Q-44 -70 0 -78 Q44 -70 40 0Z" fill="#6a5a8a" stroke="${ink}" stroke-width="5"/><circle cy="-100" r="26" fill="#fff" stroke="${ink}" stroke-width="5"/><path d="M-30 -112 Q0 -140 30 -112Z" fill="#2a2a30" stroke="${ink}" stroke-width="4"/><path d="M-24 -96 q8 -4 16 0 M8 -96 q8 -4 16 0" stroke="${ink}" stroke-width="3.5" fill="none"/></g>`;
    s += `<g transform="translate(650 800)"><path d="M-110 0 Q-110 -40 -70 -44 H60 Q112 -40 112 0Z" fill="#6a5a8a" stroke="${ink}" stroke-width="5"/><circle cx="-112" cy="-22" r="26" fill="#fff" stroke="${ink}" stroke-width="5"/><path d="M-130 -32 Q-112 -52 -92 -34Z" fill="#2a2a30" stroke="${ink}" stroke-width="4"/><path d="M-124 -26 l8 8 M-116 -26 l-8 8 M-106 -26 l8 8 M-98 -26 l-8 8" stroke="${ink}" stroke-width="3.5"/></g>`;
    for (let i = 0; i < 9; i++) s += `<path d="M${110 + i * 105} 90 V910" stroke="${ink}" stroke-width="22"/><path d="M${110 + i * 105} 90 V910" stroke="#6a5a4a" stroke-width="12"/>`;
    s += `<path d="M70 300 H1010 M70 620 H1010" stroke="${ink}" stroke-width="20"/><path d="M70 300 H1010 M70 620 H1010" stroke="#6a5a4a" stroke-width="10"/></g>`;
  }
  return s + vign(0.5) + labels(c, p);
};
// ---------- hero với tên dài (NGỘT LƯƠNG HỢP THAI): thu nhỏ chữ tên ----------
SCENES_WAR.dbd_hero = function (c, p) { return SCENES_WAR.hero(c, p).replace(/font-size="84"/g, 'font-size="66"'); };

// ============ Tốt Động – Chúc Động 1426 (tiền tố tdcd_) ============
// ---------- đồng lầy Tốt Động + chân núi Chúc Động. ph: 0 quân Minh kéo ra theo đê, 1 sa vào đồng lầy, 2 tiếng pháo nổ, 3 phục binh xông ra, 4 giặc vỡ chạy về núi, 5 ổ phục kích thứ hai + tướng giặc tháo chạy ----------
SCENES_WAR.tdcd_field = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), DY = 700;
  let s = sky('sktd', '#4a5260', '#b9ad8a', 0, 560) + cloud(250 + Math.sin(t * 0.2) * 20, 140, 1.1, '#3a3f4a', 0.6) + cloud(820, 220, 0.9, '#3a3f4a', 0.5);
  // núi Chúc Sơn bên phải + rừng, đồi xa bên trái
  s += hills(500, '#2a3a40', 70, 5);
  s += `<path d="M640 600 L760 330 L840 400 L930 260 L1100 520 V640 H640Z" fill="#2c4636" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`;
  for (const [x, y, k] of [[700, 610, 0.9], [790, 590, 1.0], [880, 600, 1.1], [980, 590, 1.0], [1050, 610, 0.9]]) s += tree(x, y, k);
  // đồng lúa lầy
  s += `<rect y="560" width="1080" height="470" fill="#6b6a3a"/><path d="M0 560 H1080" stroke="${ink}" stroke-width="5"/>`;
  for (let i = 0; i < 7; i++) s += `<ellipse cx="${100 + i * 150 + (i % 2) * 40}" cy="${640 + (i % 3) * 90}" rx="${90 + (i % 3) * 25}" ry="${22 + (i % 2) * 8}" fill="#4a7a6a" opacity=".75"/>`;
  for (let i = 0; i < 30; i++) { const x = (i * 83) % 1080, y = 590 + (i * 47) % 400; s += `<path d="M${x} ${y} q-3 -26 2 -40 M${x + 6} ${y} q3 -22 -2 -34" stroke="#9dbb4a" stroke-width="3.5" fill="none" stroke-linecap="round" transform="rotate(${Math.sin(t * 2 + i) * 4} ${x} ${y})"/>`; }
  // bờ đê duy nhất
  s += `<path d="M-20 ${DY - 26} H1100 V${DY + 36} H-20Z" fill="#8a6a42" stroke="${ink}" stroke-width="6"/><path d="M-20 ${DY - 26} H1100" stroke="#b08a56" stroke-width="5"/>`;
  const march = clamp(f / 1.0), bog = clamp((f - 1.0) / 1.0), cannon = clamp((f - 2.0) / 0.9), amb = clamp((f - 3.0) / 1.0), rout = clamp((f - 3.8) / 1.2), amb2 = clamp((f - 5.0) / 0.8), flee = clamp((f - 5.3) / 1.5);
  // quân Lam Sơn ẩn trong lúa (hiện khi phục kích) từ trên và dưới đê
  if (f > 2.9) for (const [row, y0, y1] of [[0, 560, 660], [1, 1000, 800]]) for (let i = 0; i < 7; i++) { const u = eio(clamp(amb * 1.3 - i * 0.07)), x = 120 + i * 135 + (i % 2) * 24, y = lerp(y0, y1 + (i % 3) * 12, u); s += soldier({ x, y, s: 0.82 + row * 0.12, side: 'v', t, walk: u < 1 ? 1 : 0, weapon: i % 2 ? 'sword' : 'bow', raise: 1, seed: i + 120 + row * 11, op: clamp(amb * 3) }); }
  // quân Minh trên đê: đi từ trái sang, sa lầy, vỡ chạy về phải (núi) rồi bị ổ phục kích thứ hai, một số chạy trở lại
  const nM = 9;
  for (let i = 0; i < nM; i++) {
    const base = lerp(-200 - i * 70, 110 + i * 100, eio(march));
    const fx = (i % 3 === 0) ? -flee * 900 : 0, rx = rout * (120 + (i % 4) * 60) * (1 - amb2 * 0.4);
    const x = base + rx + fx, y = DY + 4 + (i % 3) * 16 + bog * (i % 2 ? 14 : 8) + rout * Math.sin(i * 2) * 14;
    const dead = (i % 4 === 1) ? clamp((f - 4.4) / 0.6) : (i % 4 === 3 ? clamp((f - 5.6) / 0.6) : 0);
    if (x > -80 && x < 1160) s += `<g transform="rotate(${dead * (i % 2 ? 80 : -75)} ${x} ${y})">${soldier({ x, y, s: 0.86, side: 'h', t, walk: bog < 0.5 || rout > 0 ? 1 : 0.2, weapon: i % 3 ? 'spear' : 'sword', seed: i + 7, op: 1 - dead * 0.5 })}</g>`;
  }
  if (f > 0) s += flag(lerp(-20, 330, eio(march)) + rout * 90 - flee * 700, DY - 170 + bog * 24, t, { w: 100, h: 66, col: '#8a1f26', text: '明', pole: 200, ts: 42, op: 1 - clamp((f - 6.6) / 0.6) });
  // ổ phục kích thứ hai ở chân núi Chúc Sơn
  if (f > 4.9) for (let i = 0; i < 6; i++) { const u = eio(clamp(amb2 * 1.3 - i * 0.08)), x = lerp(760 + (i % 3) * 70, 640 + i * 54, u), y = lerp(600, DY - 20 + (i % 2) * 14, u); s += soldier({ x, y, s: 0.86, side: 'v', t, walk: u < 1 ? 1 : 0, flip: true, weapon: i % 2 ? 'sword' : 'spear', raise: 1, seed: i + 150 }); }
  // tiếng pháo: chớp lửa + khói từ đồi bên trái
  if (f > 2.0 && f < 3.6) { const k = 1 - clamp((f - 2.0) / 1.6); s += `<circle cx="150" cy="500" r="${60 + 120 * (1 - k)}" fill="#ffd34d" opacity="${0.5 * k}"/>` + smoke(150, 520, t, 5, 1.1) + `<g transform="translate(120 540)"><rect x="-44" y="-18" width="92" height="30" rx="12" fill="#2a2420" stroke="${ink}" stroke-width="5" transform="rotate(-14)"/><circle cx="-18" cy="22" r="22" fill="#6a4a2a" stroke="${ink}" stroke-width="5"/></g>`; }
  if (cannon > 0 && cannon < 1) s += `<g opacity="${1 - cannon}">${UI(TX(540, 460, 'ĐÙNG!', { size: 96, fill: H.gold, sw: 14 }))}</g>`;
  return s + vign(0.5) + labels(c, p);
};
// ---------- Rạch Gầm – Xoài Mút 1785: mai phục trên sông Tiền. ph: 0 đoàn thuyền Xiêm tiến vào, 1 thủy binh Tây Sơn xông ra từ hai rạch chặn hai đầu, 2 pháo hai bờ + cù lao bắn dồn, 3 thuyền Xiêm cháy và chìm, 4+ tan ----------
const STYLE_SIAM = { hull: '#33524a', sail: '#e6dcc0', flagCol: '#f1ecdf', flagText: ' ', trim: '#d8b45e' };
const rgxmCannon = (x, y, s, ang, flash, flip = false) => `<g transform="translate(${x} ${y}) scale(${flip ? -s : s} ${s})"><circle cx="0" cy="-8" r="26" fill="${H.wood2}" stroke="${ink}" stroke-width="6"/><circle cx="0" cy="-8" r="6" fill="${H.gold2}"/><g transform="translate(6 -34) rotate(${ang})"><path d="M-40 -16 H70 L82 -22 V22 L70 16 H-40Z" fill="#3a3a44" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M-6 -18 V18" stroke="${H.steel}" stroke-width="5" opacity=".6"/>${flash > 0 ? `<circle cx="104" cy="0" r="${34 * flash}" fill="${H.fire2}" stroke="${H.fire}" stroke-width="8" opacity="${flash}"/>` : ''}</g></g>`;
SCENES_WAR.rgxm_river = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), WY = 560, FY = 930;
  let s = sky('skrg', '#1b2440', '#d58a5a', 0, 560) + `<circle cx="820" cy="250" r="64" fill="#f3d9a0" opacity=".7"/>` + cloud(240, 130, 1.3, '#2e2a48', 0.7) + cloud(760, 90, 1.1, '#2a2844', 0.7) + hills(530, '#1a2a2c', 40, 5);
  s += `<rect y="${WY}" width="1080" height="440" fill="#173a44"/>` + waves(WY + 6, t, { col: '#1f4d58', amp: 6, h: 60 }) + waves(WY + 130, t, { col: '#153640', amp: 8, len: 150, ph: 2, h: 280 });
  // bờ xa: dải cây dừa nước, hai cửa rạch (Rạch Gầm bên trái, Xoài Mút bên phải), cù lao Thới Sơn giữa sông
  s += `<path d="M-20 ${WY + 8} V${WY - 26} Q300 ${WY - 40} 540 ${WY - 24} T1100 ${WY - 30} V${WY + 8}Z" fill="#22392a" stroke="${ink}" stroke-width="5"/>`;
  for (let i = 0; i < 13; i++) if (i !== 1 && i !== 11) s += tree(30 + i * 85, WY - 10, 0.42 + (i % 3) * 0.06, 'palm');
  for (const x of [110, 970]) s += `<path d="M${x - 46} ${WY + 8} Q${x} ${WY - 14} ${x + 46} ${WY + 8}Z" fill="#0c1c22" stroke="${ink}" stroke-width="4"/>`;
  s += `<ellipse cx="540" cy="${WY + 40}" rx="160" ry="26" fill="#2a4a30" stroke="${ink}" stroke-width="5"/>` + tree(470, WY + 36, 0.55, 'palm') + tree(620, WY + 38, 0.5, 'palm');
  // quân và pháo Tây Sơn nấp trên cù lao (lộ ra khi pháo nổ)
  const show = clamp((f - 1.8) / 0.4), fire = f > 2.2 && f < 4.6;
  for (let i = 0; i < 3; i++) s += soldier({ x: 500 + i * 36, y: WY + 44, s: 0.46, side: 'v', t, weapon: i % 2 ? 'bow' : 'spear', seed: i + 60, op: show });
  // thuyền Xiêm (đoàn tiến vào, dừng lại khi bị chặn, rồi cháy và chìm)
  const adv = eio(clamp(f / 1.8)), burn = clamp((f - 2.7) / 1.2), sink = clamp((f - 3.7) / 1.4), gone = clamp((f - 4.9) / 0.7);
  const fin = [130, 400, 670, 940];
  if (!p.empty) fin.forEach((fx, i) => {
    const x = lerp(fx - 760, fx, adv), yy = 780 + (i % 2) * 30 + sink * 100 + Math.sin(t * 1.6 + i) * 3;
    s += yuanShip({ x, y: yy, s: 0.5, t, tilt: burn * (i % 2 ? 7 : -7) + sink * (i % 2 ? 20 : -20), fire: burn, burn, seed: i, flag: true, op: 1 - gone, style: STYLE_SIAM });
    if (burn > 0) s += smoke(x, yy - 130, t + i * 3, 3, 1.1 * burn * (1 - gone));
  });
  if (p.tags) s += UI(TX(150, WY - 70, 'RẠCH GẦM', { size: 34, fill: H.gold, sw: 9 }) + TX(930, WY - 70, 'XOÀI MÚT', { size: 34, fill: H.gold, sw: 9 }) + TX(540, WY + 4, 'CÙ LAO THỚI SƠN', { size: 28, fill: C.ivory, sw: 8 }));
  // thủy binh Tây Sơn từ hai rạch xông ra chặn hai đầu
  const out = eio(clamp((f - 1.0) / 1.2));
  if (f > 1.0) for (let i = 0; i < 4; i++) {
    const L = i % 2 === 0, sx = L ? 110 : 970, ex = L ? [60, 250][i >> 1] : [1030, 830][i >> 1];
    s += vietBoat({ x: lerp(sx, ex, out), y: lerp(WY + 30, 870 + (i >> 1) * 30, out), s: lerp(0.2, 0.44, out), t: t + i, flip: !L, row: 1, op: 1 - gone });
  }
  // pháo bờ gần + đạn bay vào giữa đội hình
  const FL = i => (fire ? Math.max(0, Math.sin(t * 7.5 + i * 2.1) - 0.55) / 0.45 : 0);
  s += `<path d="M-20 ${FY - 6} Q540 ${FY - 30} 1100 ${FY - 6} V1020 H-20Z" fill="#2a3e26" stroke="${ink}" stroke-width="6"/>`;
  [[110, 1], [540, 0], [980, 1]].forEach(([x, fl], i) => { s += rgxmCannon(x, FY + 20, 0.7, -14 + i * 4, FL(i), x > 540); });
  if (fire) for (let i = 0; i < 9; i++) { const u = (t * 1.1 + i / 9) % 1, from = [110, 540, 980][i % 3], fy = [FY - 70, WY + 30, FY - 70][i % 3], x = lerp(from, 300 + (i % 4) * 190, u), y = lerp(fy, 800, u) - Math.sin(u * Math.PI) * 130; s += `<circle cx="${x}" cy="${y}" r="9" fill="#222" stroke="${H.fire2}" stroke-width="3"/>`; }
  if (burn > 0) s += `<defs><radialGradient id="rgf"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".45"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs><circle cx="540" cy="780" r="${520 * burn}" fill="url(#rgf)"/>`;
  return s + vign(0.45) + labels(c, p);
};
// ---------- Rạch Gầm – Xoài Mút: bình minh sau trận, xác thuyền Xiêm trôi trên sông Tiền, thuyền và cờ Tây Sơn (cờ đỏ trơn, không chữ) ----------
SCENES_WAR.rgxm_victory = function (c, p) {
  const t = c.t, k = pop(c.at(0), 0.8);
  let s = sky('skrv', '#3a2a5a', '#f5b56a', 0, 560) + `<circle cx="760" cy="430" r="120" fill="#ffe7a8" opacity=".9"/>` + hills(540, '#2a2230', 50, 2) + `<rect y="560" width="1080" height="440" fill="#1a4a60"/>` + waves(566, t, { col: '#2a6a84', amp: 5, h: 60 });
  s += `<rect x="620" y="570" width="280" height="430" fill="#ffe7a8" opacity=".22"/>`;
  for (let i = 0; i < 5; i++) s += tree(40 + i * 250, 568, 0.5 + (i % 2) * 0.1, 'palm');
  s += yuanShip({ x: 230, y: 700, s: 0.42, t, burn: 1, tilt: -16, flag: false, op: 0.75, style: STYLE_SIAM }) + yuanShip({ x: 540, y: 740, s: 0.32, t, burn: 1, tilt: 12, flag: false, op: 0.65, style: STYLE_SIAM });
  s += smoke(230, 560, t, 4, 1.2) + smoke(540, 600, t + 2, 3, 1);
  s += vietBoat({ x: 880, y: 740, s: 0.52, t, row: 0.4, flip: true });
  for (let i = 0; i < 5; i++) { const x = ((t * 40 + i * 230) % 1200) - 60, y = 120 + i * 40 + Math.sin(t * 2 + i) * 14; s += `<path d="M${x} ${y} q12 -14 24 0 q12 -14 24 0" fill="none" stroke="#2a2030" stroke-width="5" stroke-linecap="round"/>`; }
  s += `<g transform="translate(300 150) scale(${0.8 + 0.2 * clamp(k)})" opacity="${clamp(k)}">${flag(0, 0, t, { w: 520, h: 330, col: H.red, text: '', pole: 330 })}</g>`;
  return s + vign(0.4) + labels(c, p);
};

// ============ Điện Biên Phủ 1954 (tiền tố dbp_) ============
const dbpStar = (cx, cy, R, fill = '#ffde3a', sw = 0) => { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? R * 0.382 : R; d += `${i ? 'L' : 'M'}${(cx + Math.cos(a) * r).toFixed(1)} ${(cy + Math.sin(a) * r).toFixed(1)}`; } return `<path d="${d}Z" fill="${fill}" ${sw ? `stroke="${ink}" stroke-width="${sw}" stroke-linejoin="round"` : ''}/>`; };
// cờ bay: mặc định cờ đỏ sao vàng; bands = [[x0,x1,màu],...] cho cờ ba màu (Pháp)
function dbpFlag(x, y, t, o = {}) {
  const { w = 160, h = 100, pole = 220, bands = null, col = '#d4202b', star = true, op = 1 } = o, n = 14, off = i => Math.sin(t * 5 - i * 0.7) * (4 + i * 1.1);
  const poly = (a, b) => { let top = '', bot = ''; for (let i = a; i <= b; i++) { const px = (w * i / n).toFixed(1), of = off(i); top += `${top ? 'L' : 'M'}${px} ${of.toFixed(1)}`; bot = `L${px} ${(h + of).toFixed(1)}` + bot; } return top + bot + 'Z'; };
  let s = `<g transform="translate(${x} ${y})" opacity="${op}"><path d="M0 ${h - pole} V${h + 24}" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M0 ${h - pole} V${h + 24}" stroke="${H.wood}" stroke-width="6" stroke-linecap="round"/>`;
  if (bands) bands.forEach(b => { s += `<path d="${poly(Math.round(b[0] * n), Math.round(b[1] * n))}" fill="${b[2]}"/>`; }); else s += `<path d="${poly(0, n)}" fill="${col}"/>`;
  s += `<path d="${poly(0, n)}" fill="none" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>`;
  if (star && !bands) s += dbpStar(w / 2, h / 2 + off(n / 2), h * 0.3, '#ffde3a', 3.5);
  return s + '</g>';
}
const DBP_FR = [[0, 1 / 3, '#2a4a9a'], [1 / 3, 2 / 3, '#f4f1e8'], [2 / 3, 1, '#d4202b']];
// bộ đội 1954: mũ cối xanh gắn sao, quân phục kaki; cao ~90 px, chân ở (x, y)
function dbpTroop({ x = 0, y = 0, s = 1, t = 0, walk = 0, flip = false, seed = 0, op = 1, lean = 0, rifle = true, raise = 0 } = {}) {
  const ph = Math.sin(t * 8 + seed) * walk;
  const arm = raise > 0 ? `<path d="M10 -46 L${22 + raise * 6} ${-62 - raise * 26}" stroke="${ink}" stroke-width="7" stroke-linecap="round"/><circle cx="${22 + raise * 6}" cy="${-62 - raise * 26}" r="6" fill="#fff" stroke="${ink}" stroke-width="3"/>` : '';
  const rf = rifle && !raise ? `<path d="M-6 -30 L30 -64" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M-6 -30 L30 -64" stroke="${H.wood}" stroke-width="3" stroke-linecap="round"/>` : '';
  return `<g transform="translate(${x} ${y}) scale(${flip ? -s : s} ${s}) rotate(${lean})" opacity="${op}"><path d="M-8 -22 L${-12 + ph * 6} 0 M8 -22 L${12 - ph * 6} 0" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M-16 -22 Q-18 -52 0 -54 Q18 -52 16 -22Z" fill="#7d8450" stroke="${ink}" stroke-width="4" stroke-linejoin="round"/>${rf}${arm}<circle cx="0" cy="-60" r="14" fill="#fff" stroke="${ink}" stroke-width="4"/><path d="M-16 -62 Q0 -88 16 -62Z" fill="#6a7a3a" stroke="${ink}" stroke-width="3.5"/><path d="M-21 -62 H21" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M-21 -62 H21" stroke="#6a7a3a" stroke-width="3" stroke-linecap="round"/><circle cx="0" cy="-72" r="3.5" fill="#ffde3a"/></g>`;
}
// pháo lựu (nòng quay góc ang độ), chân ở (x, y)
const dbpGun = (x, y, s = 1, ang = -12, hit = 0) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-30 -30 L-120 -6 M-30 -30 L-110 -40" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M-30 -30 L-120 -6 M-30 -30 L-110 -40" stroke="#4a5232" stroke-width="6" stroke-linecap="round"/><g transform="translate(0 -40) rotate(${ang})"><rect x="-26" y="-12" width="${150 - hit * 10}" height="24" rx="6" fill="#5a6340" stroke="${ink}" stroke-width="5"/><rect x="${112 - hit * 10}" y="-16" width="22" height="32" rx="5" fill="#46502f" stroke="${ink}" stroke-width="5"/></g><circle cx="0" cy="-26" r="26" fill="#2a2a24" stroke="${ink}" stroke-width="5"/><circle cx="0" cy="-26" r="12" fill="#6a6a58" stroke="${ink}" stroke-width="4"/><path d="M-10 -62 H22 V-26 H-10Z" fill="#6a7a3a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/></g>`;
const dbpFort = (x, y, t, taken, name, big = 1) => {
  const col = taken > 0.5 ? '#c8312b' : '#4a6a98';
  return `<g transform="translate(${x} ${y}) scale(${big})"><rect x="-26" y="-22" width="52" height="30" fill="${col}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>${[-20, -4, 12].map(px => `<rect x="${px}" y="-32" width="12" height="12" fill="${col}" stroke="${ink}" stroke-width="4"/>`).join('')}${taken > 0.5 ? dbpFlag(0, -76, t, { w: 44, h: 28, pole: 70 }) : dbpFlag(0, -76, t, { w: 44, h: 28, pole: 70, bands: DBP_FR })}${name ? TX(0, 44, name, { size: 28, fill: C.ivory, sw: 9 }) : ''}</g>`;
};
// ---------- lòng chảo Mường Thanh. ph: 0 lòng chảo + đồi núi, 0.5-1.6 cứ điểm + sân bay, 2-3 bộ đội vây quanh, 3 Him Lam, 3.6 Độc Lập, 4.3 các đồi phía đông, 4.8-5.8 hào siết vòng vây, 6 cờ trên Mường Thanh ----------
const DBP_PT = { DL: [520, 290], HL: [750, 380], BK: [335, 360], MT: [540, 530], E1: [800, 590], E2: [745, 680], HC: [520, 790] };
SCENES_WAR.dbp_valley = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), CX = 540, CY = 540;
  let s = `<defs><radialGradient id="dpv"><stop offset=".35" stop-color="#6f9a4a"/><stop offset="1" stop-color="#4a7a3a"/></radialGradient></defs><rect width="1080" height="1000" fill="#1f3322"/>`;
  const hillsList = []; for (let i = 0; i < 46; i++) { const a = (i / 46) * Math.PI * 2 + rnd(i, 3) * 0.1, k = 1.12 + rnd(i, 7) * 0.5; hillsList.push({ x: CX + Math.cos(a) * 340 * k, y: CY + Math.sin(a) * 320 * k, sz: 80 + rnd(i, 9) * 70 }); }
  hillsList.sort((a, b) => a.y - b.y);
  const mount = h => `<path d="M${h.x - h.sz} ${h.y + h.sz * 0.5} L${h.x - h.sz * 0.1} ${h.y - h.sz * 0.7} L${h.x + h.sz} ${h.y + h.sz * 0.5}Z" fill="#33523a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M${h.x - h.sz * 0.1} ${h.y - h.sz * 0.7} L${h.x + h.sz} ${h.y + h.sz * 0.5} L${h.x + h.sz * 0.25} ${h.y + h.sz * 0.5}Z" fill="#26402c" opacity=".8"/>`;
  s += hillsList.filter(h => h.y < CY).map(mount).join('');
  s += `<ellipse cx="${CX}" cy="${CY}" rx="320" ry="290" fill="url(#dpv)" stroke="${ink}" stroke-width="8"/>`;
  for (let i = 0; i < 7; i++) s += `<path d="M${CX - 250 + i * 30} ${CY - 170 + i * 8} q90 -30 180 0 t160 10" fill="none" stroke="#86b05a" stroke-width="4" opacity=".4"/>`;
  s += `<path d="M${CX - 20} ${CY - 300} Q${CX - 60} ${CY} ${CX - 10} ${CY + 300}" fill="none" stroke="#4d93b4" stroke-width="16" opacity=".85"/>`;
  s += `<path d="M${CX - 20} ${CY - 128} L${CX + 34} ${CY - 128} L${CX + 52} ${CY + 130} L${CX - 4} ${CY + 130}Z" fill="#9a968a" stroke="${ink}" stroke-width="5"/><path d="M${CX + 6} ${CY - 118} L${CX + 24} ${CY + 120}" stroke="#f1ecdf" stroke-width="4" stroke-dasharray="16 12"/>`;
  s += hillsList.filter(h => h.y >= CY).map(mount).join('');
  // bộ đội vây quanh (mũi tên đỏ từ đồi vào lòng chảo)
  const ar = clamp(f - 2.0) * (1 - clamp((f - 4.6) / 0.6));
  if (ar > 0) for (let i = 0; i < 9; i++) {
    const a = (i / 9) * Math.PI * 2 + 0.3, x0 = CX + Math.cos(a) * 440, y0 = CY + Math.sin(a) * 400, x1 = lerp(x0, CX + Math.cos(a) * 250, ar), y1 = lerp(y0, CY + Math.sin(a) * 225, ar), an = Math.atan2(y1 - y0, x1 - x0);
    s += `<path d="M${x0} ${y0} L${x1} ${y1}" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M${x0} ${y0} L${x1} ${y1}" stroke="#e0443a" stroke-width="12" stroke-linecap="round"/><path d="M${x1} ${y1} l${-Math.cos(an - 0.5) * 40} ${-Math.sin(an - 0.5) * 40} M${x1} ${y1} l${-Math.cos(an + 0.5) * 40} ${-Math.sin(an + 0.5) * 40}" stroke="${ink}" stroke-width="20" stroke-linecap="round"/><path d="M${x1} ${y1} l${-Math.cos(an - 0.5) * 40} ${-Math.sin(an - 0.5) * 40} M${x1} ${y1} l${-Math.cos(an + 0.5) * 40} ${-Math.sin(an + 0.5) * 40}" stroke="#e0443a" stroke-width="10" stroke-linecap="round"/>`;
  }
  // hào siết vòng vây
  const tr = clamp((f - 4.8) / 1.0);
  if (tr > 0) {
    const rx = lerp(330, 150, tr), ry = lerp(300, 135, tr);
    s += `<ellipse cx="${CX}" cy="${CY}" rx="${rx}" ry="${ry}" fill="none" stroke="${ink}" stroke-width="16" stroke-dasharray="26 12"/><ellipse cx="${CX}" cy="${CY}" rx="${rx}" ry="${ry}" fill="none" stroke="#e0443a" stroke-width="8" stroke-dasharray="26 12"/>`;
    for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2 + 0.15, xa = CX + Math.cos(a) * 330, ya = CY + Math.sin(a) * 300, xb = CX + Math.cos(a) * rx, yb = CY + Math.sin(a) * ry, mx = (xa + xb) / 2 + Math.sin(a * 5) * 14, my = (ya + yb) / 2 + Math.cos(a * 5) * 14; s += `<path d="M${xa} ${ya} L${mx} ${my} L${xb} ${yb}" fill="none" stroke="#e0443a" stroke-width="6" stroke-linejoin="round" opacity=".9"/>`; }
  }
  // cứ điểm
  const T = { DL: 3.6, HL: 3.0, E1: 4.3, E2: 4.3, BK: 6.0, MT: 6.0, HC: 6.0 }, order = ['DL', 'HL', 'BK', 'MT', 'E1', 'E2', 'HC'], NM = { DL: 'ĐỘC LẬP', HL: 'HIM LAM', MT: 'MƯỜNG THANH', HC: 'HỒNG CÚM' };
  order.forEach((id, i) => {
    const appear = pop(f - 0.5 - i * 0.15, 0.5); if (appear <= 0) return; const [x, y] = DP(id), tk = clamp((f - T[id]) / 0.4);
    s += `<g opacity="${clamp(appear)}">${dbpFort(x, y, t + i, tk, null, 0.9 + (id === 'MT' ? 0.3 : 0))}`;
    if (tk > 0 && tk < 1) { const u = tk; s += `<circle cx="${x}" cy="${y}" r="${30 + u * 110}" fill="none" stroke="#ffd34d" stroke-width="8" opacity="${1 - u}"/>`; }
    s += '</g>';
  });
  function DP(id) { return DBP_PT[id]; }
  // nhãn tên
  const lab = (id, dy = 58) => { const [x, y] = DP(id); return UI(TX(x, y + dy, NM[id], { size: 30, fill: C.ivory, sw: 10, op: clamp(f - 0.9) })); };
  s += lab('DL') + lab('HL') + lab('MT', 62) + lab('HC');
  // cờ đỏ trên Mường Thanh
  const fl = pop(f - 6.0, 0.6); if (fl > 0) s += `<g transform="translate(${CX - 10} ${CY - 20}) scale(${clamp(fl) * 1.15})">${dbpFlag(0, -60, t, { w: 190, h: 120, pole: 280 })}</g>`;
  // ánh chớp pháo ở đợt tấn công
  const mz = (f > 2.9 && f < 3.5) || (f > 4.2 && f < 4.6) ? Math.abs(Math.sin(t * 22)) : 0;
  if (mz > 0.1) s += `<rect width="1080" height="1000" fill="#ffd34d" opacity="${0.08 * mz}"/>`;
  return s + vign(0.55) + labels(c, p);
};
// ---------- kéo pháo vượt núi (đêm). ph: 0-2.6 pháo kéo lên dốc bằng sức người, ≥3 cái nhìn từ hầm pháo xuống lòng chảo ----------
SCENES_WAR.dbp_guns = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), AN = 24.4, sl = x => 820 - x * 0.4537, k = clamp(f / 2.6), gx = lerp(110, 700, eio(k)), moving = k < 1 ? 1 : 0;
  let s = sky('skdg', '#070c1a', '#1d2c3c', 0, 640) + `<circle cx="860" cy="150" r="56" fill="#e9e2c2" opacity=".85"/><circle cx="880" cy="140" r="50" fill="#0a1020" opacity=".3"/>`;
  for (let i = 0; i < 30; i++) s += `<circle cx="${(i * 149) % 1080}" cy="${20 + (i * 83) % 360}" r="${1.4 + (i % 3)}" fill="#fff" opacity="${0.35 + 0.3 * Math.sin(t * 2 + i)}"/>`;
  s += hills(520, '#0f1c20', 70, 4) + hills(600, '#16261f', 50, 6);
  s += `<path d="M-20 ${sl(-20) + 30} L1100 ${sl(1100) + 30} V1020 H-20Z" fill="#27381f" stroke="${ink}" stroke-width="7" stroke-linejoin="round"/><path d="M-20 ${sl(-20) + 60} L1100 ${sl(1100) + 60}" stroke="#34502a" stroke-width="10" opacity=".7"/>`;
  for (let i = 0; i < 9; i++) { const x = 40 + i * 125 + (i % 2) * 30; s += tree(x, sl(x) + 70 + (i % 3) * 24, 0.5 + (i % 3) * 0.12, i % 3 === 0 ? 'bamboo' : 'palm'); }
  // hầm pháo trên đỉnh dốc
  s += `<path d="M770 ${sl(770) + 24} Q790 ${sl(790) - 70} 880 ${sl(880) - 40} L900 ${sl(900) + 40}Z" fill="#12100c" stroke="${ink}" stroke-width="6"/>`;
  // đoàn kéo pháo
  const op = 1 - clamp((f - 2.6) / 0.4);
  if (op > 0) {
    const n = 6; let g = `<g transform="translate(${gx} ${sl(gx) + 20}) rotate(${-AN})" opacity="${op}">`;
    for (let i = 0; i < n; i++) { const bx = 150 + i * 62; g += `<path d="M110 -34 Q${bx / 2 + 60} -22 ${bx - 6} -54" fill="none" stroke="${ink}" stroke-width="5"/>`; }
    for (let i = n - 1; i >= 0; i--) g += dbpTroop({ x: 150 + i * 62, y: 0, s: 0.9, t, walk: moving, seed: i, lean: 14, rifle: false });
    g += dbpGun(60, 0, 1.0, -8, 0);
    for (let i = 0; i < 3; i++) g += dbpTroop({ x: -30 - i * 56, y: 0, s: 0.9, t, walk: moving, seed: i + 9, lean: -10, rifle: false });
    s += g + '</g>';
  }
  // góc nhìn từ hầm pháo
  const o2 = clamp((f - 2.7) / 0.5);
  if (o2 > 0) {
    s += `<g opacity="${o2}"><rect width="1080" height="1000" fill="#0a0c0a"/><rect x="70" y="120" width="940" height="560" rx="46" fill="#9dc2d6"/>`;
    s += `<defs><clipPath id="dpg"><rect x="70" y="120" width="940" height="560" rx="46"/></clipPath></defs><g clip-path="url(#dpg)">${sky('skdg2', '#3a2a5a', '#f5b56a', 120, 470, 70, 940)}${hills(420, '#1d3a2a', 40, 8)}<ellipse cx="540" cy="610" rx="420" ry="110" fill="#6f9a4a" stroke="${ink}" stroke-width="5"/><path d="M510 540 L560 540 L580 660 L500 660Z" fill="#9a968a" opacity=".9"/>`;
    for (const [x, y] of [[420, 580], [660, 570], [560, 520]]) s += dbpFort(x, y, t + x, 0, null, 0.55);
    s += `</g><path d="M70 120 H1010 V680 H70Z M0 0 V1000 H1080 V0Z" fill="#0a0c0a" fill-rule="evenodd" opacity="0"/>`;
    s += `<rect x="0" y="0" width="1080" height="130" fill="#17130e"/><rect x="0" y="670" width="1080" height="330" fill="#17130e"/><rect x="0" y="0" width="86" height="1000" fill="#17130e"/><rect x="994" y="0" width="86" height="1000" fill="#17130e"/>`;
    s += `<path d="M60 130 Q40 400 60 700 M1020 130 Q1040 400 1020 700" stroke="#2a2418" stroke-width="40" fill="none"/>`;
    for (const [x, y, r] of [[120, 160, -30], [180, 140, 20], [900, 150, 200], [960, 170, 160], [150, 690, -150], [940, 690, -200]]) s += `<path d="M${x} ${y} q40 -40 90 -10 q-30 40 -90 10Z" fill="#2f5a2a" stroke="${ink}" stroke-width="4" transform="rotate(${r} ${x} ${y})"/>`;
    s += dbpGun(250, 1020, 2.0, -10, 0) + `</g>`;
  }
  return s + vign(0.6) + labels(c, p);
};
// ---------- chiều 7/5: cờ đỏ sao vàng trên lòng chảo, bộ đội giơ tay mừng (không có cảnh chiến sự) ----------
SCENES_WAR.dbp_end = function (c, p) {
  const t = c.t, k = pop(c.at(0), 0.9);
  let s = sky('skde', '#3a2a5a', '#f5b56a', 0, 640) + `<circle cx="760" cy="470" r="130" fill="#ffe7a8" opacity=".85"/>` + hills(520, '#2b3a3a', 60, 3) + hills(600, '#1f3322', 45, 5) + `<rect y="680" width="1080" height="320" fill="#3b5a32"/><path d="M0 680 H1080" stroke="${ink}" stroke-width="6"/>`;
  s += `<g transform="translate(300 640) scale(${0.8 + 0.2 * clamp(k)})" opacity="${clamp(k)}">${dbpFlag(0, -300, t, { w: 470, h: 300, pole: 470 })}</g>`;
  for (let i = 0; i < 9; i++) { const x = 90 + i * 112 + (i % 2) * 22, y = 800 + (i % 3) * 36, a = pop(c.at(0) - 0.5 - i * 0.08, 0.5); s += dbpTroop({ x, y, s: 1.25 + (i % 3) * 0.1, t, seed: i, raise: i % 2 ? 1 : 0.6, rifle: false, flip: i % 2 === 0, op: clamp(a) }); }
  return s + vign(0.4) + labels(c, p);
};
SCENES_WAR.dbp_hero = function (c, p) { return SCENES_WAR.hero(c, p).replace(/font-size="84"/g, 'font-size="66"').replace(/#0e2230/g, '#1c2c1a').replace(/#173a4d/g, '#2a4426'); };

// ============ Cầu Giấy 1873 (tiền tố cg_) ============
// lính nhỏ: kind 'fr' lính thủy Pháp (áo xanh thẫm, quần trắng, kê-pi), 'cd' quân Cờ Đen (áo đen, khăn đen), 'vn' quân triều đình (áo đỏ sẫm, nón chóp)
const cgMan = ({ x = 0, y = 0, s = 1, kind = 'fr', t = 0, walk = 0, flip = false, seed = 0, fall = 0, op = 1, aim = 0 } = {}) => {
  const ph = Math.sin(t * 8 + seed) * walk, K = { fr: ['#1f2d52', '#eae6da'], cd: ['#17171c', '#2a2a32'], vn: ['#8a2b24', '#3a2a22'] }[kind];
  const hat = kind === 'fr' ? `<path d="M-14 -62 Q-14 -80 0 -80 Q14 -80 14 -62Z" fill="#1f2d52" stroke="${ink}" stroke-width="3.5"/><path d="M-16 -62 H18" stroke="${ink}" stroke-width="5" stroke-linecap="round"/><path d="M-14 -66 H14" stroke="#e8c25a" stroke-width="3"/>`
    : kind === 'cd' ? `<path d="M-15 -62 Q-15 -80 0 -80 Q15 -80 15 -62Z" fill="#101014" stroke="${ink}" stroke-width="3.5"/><path d="M12 -72 q10 4 8 18" fill="none" stroke="#101014" stroke-width="5" stroke-linecap="round"/>`
      : `<path d="M-22 -62 L0 -92 L22 -62Z" fill="#c9a45e" stroke="${ink}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-10 -60 v10 M10 -60 v10" stroke="#8a2b24" stroke-width="3"/>`;
  const gun = `<path d="M6 ${-44 - aim * 6} L${52} ${-64 - aim * 10}" stroke="${ink}" stroke-width="7" stroke-linecap="round"/><path d="M8 ${-44 - aim * 6} L${30} ${-52 - aim * 8}" stroke="#7a4a22" stroke-width="4" stroke-linecap="round"/>`;
  return `<g transform="translate(${x} ${y}) rotate(${fall * 82 * (flip ? -1 : 1)}) scale(${flip ? -s : s} ${s})" opacity="${op * (1 - fall * 0.45)}"><path d="M-8 -22 L${-12 + ph * 6} 0 M8 -22 L${12 - ph * 6} 0" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M-8 -22 L${-12 + ph * 6} 0 M8 -22 L${12 - ph * 6} 0" stroke="${K[1]}" stroke-width="3" stroke-linecap="round"/><path d="M-16 -22 Q-18 -52 0 -54 Q18 -52 16 -22Z" fill="${K[0]}" stroke="${ink}" stroke-width="4" stroke-linejoin="round"/>${kind === 'fr' ? `<path d="M-6 -52 L0 -30 L6 -52" fill="#f2efe6" stroke="${ink}" stroke-width="2.5"/>` : ''}${gun}<circle cx="0" cy="-60" r="14" fill="#fff" stroke="${ink}" stroke-width="4"/>${hat}</g>`;
};
// cờ tam tài Pháp: dọc xanh | trắng | đỏ (xanh sát cột cờ)
const cgTri = (x, y, t, { w = 130, h = 84, pole = 210, op = 1 } = {}) => {
  const off = px => Math.sin(t * 5 - (px / w) * 8) * (3 + (px / w) * 8);
  let s = `<g transform="translate(${x} ${y})" opacity="${op}"><path d="M0 ${-pole + h} V${h + 24}" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M0 ${-pole + h} V${h + 24}" stroke="${H.wood}" stroke-width="6" stroke-linecap="round"/>`;
  ['#2a4aa6', '#f4f1e8', '#c8312b'].forEach((col, b) => {
    const x0 = (w * b) / 3, x1 = (w * (b + 1)) / 3; let top = '', bot = '';
    for (let i = 0; i <= 6; i++) { const px = x0 + ((x1 - x0) * i) / 6, o = off(px); top += `${i ? 'L' : 'M'}${px} ${o}`; bot = `L${px} ${h + o}` + bot; }
    s += `<path d="${top} ${bot}Z" fill="${col}"/>`;
  });
  let o1 = '', o2 = ''; for (let i = 0; i <= 12; i++) { const px = (w * i) / 12, o = off(px); o1 += `${i ? 'L' : 'M'}${px} ${o}`; o2 = `L${px} ${h + o}` + o2; }
  return s + `<path d="${o1} ${o2}Z" fill="none" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/></g>`;
};
// ---------- đồng ruộng Cầu Giấy: đê La Thành, cầu nhỏ, bụi tre, mái đền Voi Phục. ph: 0 toán lính Pháp đuổi theo, 1 đang chạy vào đồng, 1.2–2 quân ta + Cờ Đen trồi lên từ lúa/tre, 2.2–3 chỉ huy Pháp ngã, 3.4+ toán thứ hai (Balny) tới gần đền rồi bị chặn ----------
SCENES_WAR.cg_field = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), GY = 600;
  let s = sky('skcg', '#6f7f8f', '#e0cfa0', 0, 600) + `<circle cx="780" cy="190" r="60" fill="#f6ecc8" opacity=".6"/>` + cloud(240, 130, 1.2, '#7a8794', 0.7) + hills(560, '#4a5a4a', 40, 2);
  // đồng lúa đã gặt (cuối năm), rãnh nước
  s += `<rect y="${GY}" width="1080" height="420" fill="#a5924f"/><path d="M0 ${GY} H1080" stroke="${ink}" stroke-width="5"/>`;
  for (let i = 0; i < 6; i++) s += `<path d="M0 ${GY + 70 + i * 62} H1080" stroke="#8a7a3c" stroke-width="3" opacity=".6"/>`;
  for (let i = 0; i < 34; i++) { const x = (i * 97) % 1080, y = GY + 30 + (i * 53) % 380; s += `<path d="M${x} ${y} q-2 -16 2 -26 M${x + 6} ${y} q2 -14 -1 -22" stroke="#6f6a30" stroke-width="3.5" fill="none" stroke-linecap="round"/>`; }
  // suối + cầu Giấy (cầu gỗ nhỏ)
  s += `<path d="M-20 ${GY + 16} Q300 ${GY + 4} 540 ${GY + 20} T1100 ${GY + 10} V${GY + 62} Q800 ${GY + 80} 540 ${GY + 66} T-20 ${GY + 74}Z" fill="#5b8a98" stroke="${ink}" stroke-width="5"/>`;
  s += `<path d="M400 ${GY + 52} Q540 ${GY - 18} 680 ${GY + 52}" fill="none" stroke="${ink}" stroke-width="26" stroke-linecap="round"/><path d="M400 ${GY + 52} Q540 ${GY - 18} 680 ${GY + 52}" fill="none" stroke="${H.wood}" stroke-width="16" stroke-linecap="round"/>`;
  s += `<path d="M430 ${GY + 40} V${GY + 76} M650 ${GY + 40} V${GY + 76}" stroke="${ink}" stroke-width="8"/>`;
  // mái đền (Voi Phục) bên phải + bụi tre hai bên
  s += `<g transform="translate(900 ${GY - 6})"><rect x="-70" y="-70" width="140" height="70" fill="#9b7b4a" stroke="${ink}" stroke-width="5"/><path d="M-100 -66 Q0 -130 100 -66 L84 -52 Q0 -100 -84 -52Z" fill="#7a3a2a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><rect x="-16" y="-44" width="32" height="44" fill="#2a1d12" stroke="${ink}" stroke-width="4"/></g>`;
  for (const [x, k] of [[60, 1.0], [170, 0.85], [990, 1.0], [1060, 0.9], [760, 0.7]]) s += tree(x, GY + 10, k, 'bamboo');
  // đê La Thành phía trước (dải đất đắp cao chạy ngang)
  s += `<path d="M-20 790 Q300 740 560 770 T1100 750 V840 Q800 880 560 850 T-20 870Z" fill="#8a6a42" stroke="${ink}" stroke-width="5"/><path d="M-20 790 Q300 740 560 770 T1100 750" fill="none" stroke="#b08a56" stroke-width="6"/>`;
  const FY = 800; // lính Pháp chạy trên đê
  // ổ phục kích: quân ta (nón chóp), Cờ Đen (khăn đen) trồi lên
  const am = clamp((f - 1.2) / 0.8);
  if (am > 0) {
    const spots = [[150, 690, 'cd'], [260, 730, 'vn'], [380, 700, 'cd'], [640, 690, 'vn'], [760, 740, 'cd'], [850, 690, 'cd'], [960, 730, 'vn'], [520, 880, 'cd'], [220, 900, 'vn'], [800, 900, 'cd']];
    spots.forEach(([x, y, k], i) => { const u = eob(clamp(am * 1.4 - i * 0.07)); if (u <= 0) return; s += cgMan({ x, y: y + (1 - clamp(u)) * 50, s: 1.05, kind: k, t, aim: 1, flip: x > 520, seed: i, op: clamp(u * 1.6) }); });
    s += flag(120, 700, t, { w: 100, h: 62, col: '#17171c', pole: 190, op: clamp(am * 1.5) }) + flag(930, 690, t + 1, { w: 100, h: 62, col: '#17171c', pole: 190, op: clamp(am * 1.5) });
    s += flag(740, 690, t + 2, { w: 100, h: 62, col: '#e8b92a', pole: 190, op: clamp(am * 1.5 - 0.2) });
    if (f > 1.5 && f < 3.6) for (let i = 0; i < 3; i++) { const u = (t * 1.2 + i / 3) % 1, bx = [260, 640, 850][i]; s += `<circle cx="${bx + 40 + u * 30}" cy="${700 - u * 30}" r="${10 + u * 34}" fill="#e8e4dc" opacity="${0.6 * (1 - u)}"/>`; }
  }
  // toán Pháp
  const run = clamp(f / 1.1), fall = clamp((f - 2.2) / 0.7), back = clamp((f - 2.6) / 1.4);
  if (!p.nofr) {
    const gx = lerp(-160, 520, eio(run)) - back * 40;
    for (let i = 0; i < 4; i++) { const x = gx - 90 - i * 70 - back * (200 + i * 40), y = FY + 20 + (i % 2) * 24; if (x > -120) s += cgMan({ x, y, s: 1.2, kind: 'fr', t, walk: run < 1 && back < 0.05 ? 1 : back > 0 ? 0.8 : 0, seed: i + 5, aim: 0.5, fall: (i === 3 ? clamp((f - 2.9) / 0.6) : 0) }); }
    // Garnier: nhân vật lớn hơn, kê-pi + áo xanh thẫm viền vàng
    s += `<g transform="translate(${gx} ${FY - 8}) rotate(${fall * 84} 0 50)" opacity="${1 - fall * 0.35}">${charAt(CAST.garnier, { t, expr: fall > 0.3 ? 'sad' : 'determined', pose: 'idle', walk: run < 1 ? (t * 1.6) % 1 : null, facing: 0.3 }, -70, -230, 150, 290)}</g>`;
  }
  // toán thứ hai (sĩ quan Balny d'Avricourt): đi vòng, tới gần đền thì bị chặn
  const bl = clamp((f - 3.3) / 0.9), blf = clamp((f - 4.1) / 0.6);
  if (bl > 0 && !p.nofr) for (let i = 0; i < 4; i++) { const x = lerp(-120 - i * 60, 820 - i * 56, eio(bl)), y = FY + 90 + (i % 2) * 28; s += cgMan({ x, y, s: 1.15, kind: 'fr', t, walk: bl < 1 ? 1 : 0, seed: i + 15, aim: 0.5, fall: i === 3 ? blf : 0 }); }
  return s + vign(0.5) + labels(c, p);
};
// ---------- tường thành Hà Nội. ph: 0–1.5 cờ vàng hạ xuống, cờ tam tài Pháp kéo lên; 2–3 quân ta + Cờ Đen tiến sát; 3–4 đại bác nổ, họ lui; 4+ lính Pháp rút (cờ tam tài hạ) ----------
SCENES_WAR.cg_wall = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), GY = 780, WT = 340;
  let s = sky('skcw', '#4a5470', '#d9a876', 0, 600) + cloud(240, 140, 1.1, '#5a5470', 0.6) + cloud(800, 220, 0.9, '#5a5470', 0.5) + hills(600, '#3a4a46', 50, 4);
  s += `<rect y="${GY}" width="1080" height="260" fill="#7a6540"/><path d="M0 ${GY} H1080" stroke="${ink}" stroke-width="5"/>`;
  s += `<rect x="20" y="${WT}" width="1040" height="${GY - WT}" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>` + Array.from({ length: 17 }, (_, i) => `<rect x="${26 + i * 61}" y="${WT - 34}" width="38" height="36" fill="#8a7a5c" stroke="${ink}" stroke-width="4.5"/>`).join('');
  for (let r = 0; r < 8; r++) s += `<path d="M20 ${WT + 50 + r * 52} H1060" stroke="#6a5c40" stroke-width="3" opacity=".6"/>`;
  s += `<path d="M390 ${GY} V${GY - 190} Q540 ${GY - 290} 690 ${GY - 190} V${GY}Z" fill="#1d130e" stroke="${ink}" stroke-width="7"/>`;
  s += `<rect x="410" y="${WT - 150}" width="260" height="120" fill="#a8483a" stroke="${ink}" stroke-width="6"/><path d="M380 ${WT - 140} L540 ${WT - 220} L700 ${WT - 140}Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`;
  s += TX(540, WT - 74, 'HÀ NỘI', { size: 50, fill: H.gold, sw: 10 });
  // cờ: vàng (triều đình) hạ xuống, tam tài Pháp kéo lên; rồi hạ khi Pháp rút
  const sw = clamp((f - 0.3) / 1.0), out = clamp((f - 4.4) / 0.8);
  s += flag(180, WT - 20, t, { w: 120, h: 76, col: '#e8b92a', pole: 240, op: 1 - sw });
  s += cgTri(180, WT - 20 + (1 - sw) * 150 + out * 150, t, { w: 120, h: 76, pole: 240, op: clamp(sw * 2) * (1 - out * 0.9) });
  // lính Pháp trên tường + đại bác
  const fire = f > 3 && f < 4.3 ? Math.abs(Math.sin((f - 3) * 4.2)) : 0;
  for (let i = 0; i < 4; i++) { const x = 760 + i * 70 - out * 500; if (x > -60) s += cgMan({ x, y: WT + 6, s: 1.15, kind: 'fr', t, aim: 0.6 + fire * 0.5, flip: true, seed: i + 2, walk: out > 0 ? 1 : 0 }); }
  s += `<g transform="translate(880 ${WT + 4})"><path d="M-70 -10 L50 -26 L54 -6 L-66 12Z" fill="#2a2a30" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><circle cx="-34" cy="14" r="22" fill="${H.wood}" stroke="${ink}" stroke-width="5"/></g>`;
  if (fire > 0.1) s += `<circle cx="800" cy="${WT - 28}" r="${40 + fire * 60}" fill="#ffd34d" opacity="${0.6 * fire}"/>` + smoke(800, WT - 30, t, 4, 1.3);
  // quân ta + Cờ Đen từ ngoài tiến sát rồi lui
  const adv = clamp((f - 1.7) / 0.9), ret = clamp((f - 3.6) / 0.7);
  if (f > 1.8) for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
    const kind = (i + r) % 2 ? 'cd' : 'vn', xt = 120 + i * 100 + r * 40, x = lerp(-140 - i * 60, xt, eio(adv)) - ret * (xt + 220), y = GY + 70 + r * 80 + (i % 2) * 14;
    if (x > -120) s += cgMan({ x, y, s: 1.35, kind, t, walk: adv < 1 || ret > 0 ? 1 : 0, aim: 0.8, seed: i + r * 7, flip: ret > 0 });
  }
  if (f > 1.8) s += flag(90, GY + 40, t + 1, { w: 100, h: 62, col: '#17171c', pole: 250, op: (1 - ret) * clamp(adv * 2) }) + flag(980, GY + 40, t + 2, { w: 100, h: 62, col: '#e8b92a', pole: 250, op: (1 - ret) * clamp(adv * 2) });
  return s + vign(0.45) + labels(c, p);
};
// thẻ tiêu đề / ngày cho trận ở vùng núi: đổi nền nước thành đất rừng
SCENES_WAR.dbp_title = function (c, p) { return SCENES_WAR.titlecard(c, p).replace(/#0e2230/g, '#1c2c1a').replace(/#173a4d/g, '#2a4426').replace(/rgba\(20,70,96,\.8\)/g, 'rgba(34,64,30,.8)'); };
SCENES_WAR.dbp_date = function (c, p) { return SCENES_WAR.date(c, p).replace(/#102a3a/g, '#1c2c1a').replace(/#1b4660/g, '#2a4426'); };
SCENES_WAR.dbp_endcard = function (c, p) { return SCENES_WAR.endcard2(c, p).replace(/#0e2230/g, '#1c2c1a').replace(/#173a4d/g, '#2a4426'); };

// ================= Ngọc Hồi – Đống Đa 1789 (tiền tố nhdd_): quân Tây Sơn (cờ đỏ, voi chiến) đánh đồn quân Thanh (cờ vàng 清) =================
const NHDD_QING = '#c8961e';
// voi chiến nhìn ngang, quay sang phải; gốc = chân voi giữa thân; cao ~ 330; có lính cưỡi + cờ đỏ
function nhddElephant({ x = 0, y = 0, s = 1, flip = false, t = 0, seed = 0, op = 1, run = 1, rider = true } = {}) {
  const sw = i => Math.sin(t * 6 * run + i * 1.7 + seed) * 18 * run, bob = Math.abs(Math.sin(t * 3 * run + seed)) * 6 * run;
  let g = '';
  for (const [lx, i] of [[-84, 0], [-34, 2], [56, 1], [106, 3]]) g += `<path d="M${lx - 24} -100 L${lx - 22 + sw(i)} -6 H${lx + 24 + sw(i)} L${lx + 24} -100Z" fill="#666c75" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M${lx - 20 + sw(i)} -8 H${lx + 22 + sw(i)}" stroke="#d8cdb0" stroke-width="8" stroke-linecap="round"/>`;
  g += `<path d="M-142 -160 Q-172 -126 -162 -74" fill="none" stroke="${ink}" stroke-width="9" stroke-linecap="round"/>`;
  g += `<ellipse cx="0" cy="-150" rx="146" ry="92" fill="#7d838c" stroke="${ink}" stroke-width="7"/>`;
  g += `<path d="M-100 -218 Q4 -252 112 -214 L100 -150 Q4 -178 -90 -150Z" fill="${H.red}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-94 -164 Q4 -190 102 -162" fill="none" stroke="${H.gold}" stroke-width="7"/>`;
  g += `<ellipse cx="148" cy="-178" rx="64" ry="70" fill="#7d838c" stroke="${ink}" stroke-width="7"/><path d="M116 -216 Q58 -214 68 -138 Q112 -116 140 -160Z" fill="#6b7178" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`;
  g += `<path d="M186 -150 Q232 -126 216 -70 Q208 -34 240 -16" fill="none" stroke="${ink}" stroke-width="46" stroke-linecap="round"/><path d="M186 -150 Q232 -126 216 -70 Q208 -34 240 -16" fill="none" stroke="#7d838c" stroke-width="32" stroke-linecap="round"/>`;
  g += `<path d="M178 -136 Q228 -132 248 -176" fill="none" stroke="${ink}" stroke-width="16" stroke-linecap="round"/><path d="M178 -136 Q228 -132 248 -176" fill="none" stroke="#f4efe0" stroke-width="8" stroke-linecap="round"/><circle cx="172" cy="-192" r="6" fill="${ink}"/>`;
  if (rider) g += `<path d="M-46 -226 V-352" stroke="${ink}" stroke-width="8" stroke-linecap="round"/><path d="M-46 -350 L12 -334 L-46 -312Z" fill="${H.red}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>` + soldier({ x: -6, y: -228, s: 0.95, side: 'v', t, weapon: 'sword', seed, raise: 1 });
  return `<g transform="translate(${x} ${y - bob * s}) scale(${flip ? -s : s} ${s})" opacity="${op}">${g}</g>`;
}
const nhddStars = (t, n = 50) => Array.from({ length: n }, (_, i) => `<circle cx="${(i * 211) % 1080}" cy="${(i * 97) % 520}" r="${1 + (i % 3) * 0.7}" fill="#fff" opacity="${0.3 + 0.5 * Math.abs(Math.sin(t * 1.2 + i))}"/>`).join('');

// ---------- hành quân đêm: voi và đuốc, cờ đỏ ----------
SCENES_WAR.nhdd_march = function (c, p) {
  const t = c.t, GY = 790;
  let s = sky('sknm', '#04061a', '#25254f', 0, 640) + nhddStars(t) + `<circle cx="820" cy="170" r="58" fill="#f3ecc8"/><circle cx="820" cy="170" r="118" fill="#f3ecc8" opacity=".1"/>` + hills(620, '#0b0f22', 60, 4) + hills(690, '#101a1e', 40, 8);
  s += `<rect y="${GY - 90}" width="1080" height="320" fill="#141d1a"/><path d="M0 ${GY - 90} H1080" stroke="${ink}" stroke-width="5"/>`;
  if (p.elephants !== false) for (let k = 0; k < 2; k++) s += nhddElephant({ x: ((t * 46 + k * 620) % 1500) - 330, y: GY - 40 + k * 14, s: 0.6, t, seed: k * 3, run: 0.6 });
  for (let r = 0; r < 3; r++) for (let i = 0; i < 8; i++) {
    const x = ((i * 150 + t * (78 + r * 10) + r * 50) % 1360) - 140, y = GY + 20 + r * 70, sc = 0.95 + r * 0.18;
    s += soldier({ x, y, s: sc, side: 'v', t, walk: 1, weapon: i % 3 ? 'spear' : 'sword', seed: i + r * 3 });
    if (i % 2 === 0) s += flame(x + 34 * sc, y - 92 * sc, 0.3 * sc, t, i + r);
    if (i % 4 === 0 && r !== 1) s += flag(x + 44 * sc, y - 100 * sc, t + i, { w: 90, h: 56, col: H.red, pole: 150 });
  }
  return s + vign(0.6) + labels(c, p);
};

// ---------- đồn quân Thanh. mode 'hahoi' (đêm, vây + kêu hàng) | 'ngochoi' (rạng sáng, mộc rơm ướt + voi phá lũy) ; p.mound = gò (Đống Đa). ph: 0 áp sát, 1 tiến lên / đứng vây, 2 voi xông (hoặc quân Thanh hạ vũ khí), 3 lũy vỡ, cờ đỏ ----------
SCENES_WAR.nhdd_fort = function (c, p) {
  const t = c.t, f = keyed(c, p.ph, 0), mode = p.mode || 'ngochoi', night = mode === 'hahoi', GY = 790, FY = GY - 90;
  let s = night ? sky('skfh', '#05061a', '#222148', 0, 620) + nhddStars(t) + `<circle cx="200" cy="160" r="54" fill="#f3ecc8"/>` : sky('skfn', '#3a2a52', '#f08a4b', 0, 620) + `<circle cx="260" cy="470" r="96" fill="#ffd98a" opacity=".55"/>`;
  s += hills(620, night ? '#0d1022' : '#2a1b2a', 56, 3) + hills(680, night ? '#101a1e' : '#2b2a22', 36, 7);
  s += `<rect y="${FY}" width="1080" height="${1000 - FY}" fill="${night ? '#18221c' : '#4a3d2a'}"/><path d="M0 ${FY} H1080" stroke="${ink}" stroke-width="5"/>`;
  if (!night) for (let i = 0; i < 3; i++) s += `<rect y="${FY - 20 + i * 60 + Math.sin(t * 0.5 + i) * 8}" width="1080" height="40" fill="#f3e6d0" opacity="${0.12 - i * 0.03}"/>`;
  const FYf = FY - (p.mound ? 70 : 0);
  if (p.mound) s += `<path d="M470 ${FY + 6} Q640 ${FYf - 10} 800 ${FYf - 6} Q1000 ${FYf} 1100 ${FY + 6}Z" fill="${night ? '#1d2a22' : '#5a4a32'}" stroke="${ink}" stroke-width="6"/>`;
  const brk = night ? 0 : clamp((f - 2.7) / 0.6), surr = night ? clamp((f - 2) / 0.8) : brk, rout = night ? 0 : clamp((f - 3.2) / 1.6);
  // tháp canh + cờ Thanh
  s += `<g opacity="${1 - brk * 0.15}"><rect x="900" y="${FYf - 300}" width="130" height="300" fill="#7a5a3a" stroke="${ink}" stroke-width="6"/><path d="M880 ${FYf - 296} L965 ${FYf - 370} L1050 ${FYf - 296}Z" fill="#5a2a22" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><rect x="936" y="${FYf - 250}" width="58" height="70" fill="#1a1210" stroke="${ink}" stroke-width="5"/></g>`;
  const qd = surr * 150;
  s += flag(930, FYf - 430 + qd, t, { w: 100, h: 62, col: NHDD_QING, text: '清', ts: 40, pole: 120, op: 1 - clamp((surr - 0.8) / 0.2) });
  // hàng rào gỗ
  for (let i = 0; i < 9; i++) {
    const x = 610 + i * 46, h = 130 + (i % 3) * 14, u = clamp((f - 2.7 - i * 0.05) / 0.5), rot = night ? 0 : u * (74 + (i % 3) * 8);
    s += `<g transform="translate(${x} ${FYf}) rotate(${rot})"><path d="M-17 0 V${-h + 40} L0 ${-h} L17 ${-h + 40} V0Z" fill="${H.wood}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-6 0 V${-h + 44}" stroke="${H.wood2}" stroke-width="4"/></g>`;
  }
  s += `<path d="M600 ${FYf - 60} H1000" stroke="${ink}" stroke-width="9" opacity="${1 - brk}"/>`;
  // quân Thanh sau rào
  for (let i = 0; i < 7; i++) {
    const x = 700 + i * 50 + rout * (360 + i * 16) + (night ? -surr * 60 : 0), y = FYf + 26 + (i % 2) * 14;
    s += soldier({ x, y, s: 0.9, side: 'y', t, flip: true, walk: rout > 0 && rout < 1 ? 1 : 0, weapon: night && surr > 0.5 ? '' : 'spear', seed: i + 40, raise: night && surr > 0 ? 0 : Math.sin(t * 4 + i) > 0.5 ? 1 : 0, op: 1 - clamp((rout - 0.75) / 0.25) });
  }
  if (night && surr > 0.3) for (let i = 0; i < 8; i++) s += `<path d="M${560 + i * 22} ${FYf + 70 + (i % 2) * 12} l${(i % 2 ? 1 : -1) * 36} -10" stroke="${H.wood2}" stroke-width="5" stroke-linecap="round" opacity="${clamp(surr * 1.5)}"/>`;
  // khói súng + lửa nòng từ tường (đồn đang bắn)
  if (!night && f > 0.4 && f < 3.2) for (let i = 0; i < 4; i++) { const x = 640 + i * 110; s += smoke(x, FYf - 140, t + i, 3, 0.7) + `<circle cx="${x - 8}" cy="${FYf - 120}" r="${10 + 12 * Math.max(0, Math.sin(t * 9 + i * 2))}" fill="#ffd34d" opacity=".85"/>`; }
  // quân Tây Sơn
  const a = eio(clamp(f / (night ? 1.6 : 2.4))), reach = night ? 330 : 470;
  for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) {
    const x = lerp(-260 - i * 80, reach - i * 64 - r * 30, a), y = FYf + 54 + r * 66, sc = 0.98 + r * 0.16, moving = a < 0.99;
    s += soldier({ x, y, s: sc, side: 'v', t, walk: moving ? 1 : 0.15, weapon: night ? 'spear' : i % 2 ? 'sword' : 'spear', seed: i + r * 5, raise: !moving && Math.sin(t * 5 + i) > 0.4 ? 1 : 0 });
    if (night && i % 2 === 0) s += flame(x + 34 * sc, y - 92 * sc, 0.3 * sc, t, i + r);
    if (!night && r === 0 && f < 3.2) s += `<g transform="translate(${x + 40 * sc} ${y})"><rect x="-10" y="${-96 * sc}" width="52" height="${86 * sc}" rx="6" fill="#b08a48" stroke="${ink}" stroke-width="5"/><path d="M-4 ${-80 * sc} l46 6 M-4 ${-60 * sc} l46 6 M-4 ${-40 * sc} l46 6" stroke="#6a4a22" stroke-width="3.5"/></g>`;
  }
  s += flag(60 + a * 60, FYf + 20, t, { w: 100, h: 62, col: H.red, pole: 200 });
  // voi chiến xông lên phá lũy
  if (!night && f > 1.3) { const u = eio(clamp((f - 1.3) / 1.7)); for (let k = 0; k < 2; k++) s += nhddElephant({ x: lerp(-330, 540 + k * 70, u) + clamp((f - 3) / 1.5) * 330, y: FYf + 80 + k * 52, s: 0.92 - k * 0.06, t, seed: k * 2, run: u < 1 ? 1 : 0.5 }); }
  // cờ đỏ cắm lên đồn
  if (brk > 0.4) { const kk = pop(brk - 0.4, 0.4); s += `<g transform="translate(0 ${(1 - clamp(kk)) * 60})" opacity="${clamp(kk)}">${flag(720, FYf - 150, t, { w: 100, h: 62, col: H.red, pole: 160 })}${flag(940, FYf - 240, t + 1, { w: 100, h: 62, col: H.red, pole: 160 })}</g>`; }
  if (night && surr > 0.6) { const kk = pop(surr - 0.6, 0.4); s += `<g opacity="${clamp(kk)}">${flag(780, FYf - 120, t, { w: 100, h: 62, col: H.red, pole: 160 })}</g>`; }
  return s + vign(0.5) + labels(c, p);
};

// ---------- quân Thanh tháo chạy về phía bắc (cờ vàng 清 đổ, bụi mù), cờ đỏ dựng lên phía sau ----------
SCENES_WAR.nhdd_flee = function (c, p) {
  const t = c.t, GY = 790, k = pop(c.at(0), 0.8);
  let s = sky('skfl', '#3a2a52', '#f08a4b', 0, 620) + `<circle cx="780" cy="470" r="100" fill="#ffd98a" opacity=".55"/>` + hills(620, '#2a1b2a', 56, 5) + hills(680, '#2b2a22', 36, 2);
  s += `<rect y="${GY - 90}" width="1080" height="320" fill="#4a3d2a"/><path d="M0 ${GY - 90} H1080" stroke="${ink}" stroke-width="5"/>`;
  for (let i = 0; i < 8; i++) s += `<ellipse cx="${((i * 160 + t * 120) % 1300) - 80}" cy="${GY + (i % 3) * 40}" rx="130" ry="24" fill="#cfa77a" opacity=".2"/>`;
  s += flag(90, GY - 80, t, { w: 110, h: 68, col: H.red, pole: 220, op: clamp(k) });
  for (let r = 0; r < 3; r++) for (let i = 0; i < 6; i++) {
    const x = ((t * (150 + r * 20) + i * 190 + r * 60) % 1400) - 160, y = GY + 10 + r * 72, sc = 0.95 + r * 0.17;
    s += `<g transform="rotate(${6 + (i % 2) * 4} ${x} ${y})">${soldier({ x, y, s: sc, side: 'y', t, walk: 1.4, weapon: i % 3 === 0 ? 'spear' : '', seed: i + r * 7 })}</g>`;
    if (i % 3 === 0) s += `<g transform="translate(${x - 20 * sc} ${y - 20 * sc}) rotate(${-70 + i * 6})"><path d="M0 0 V-120" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M0 -118 L50 -104 L0 -84Z" fill="${NHDD_QING}" stroke="${ink}" stroke-width="4"/></g>`;
  }
  return s + vign(0.5) + labels(c, p);
};

// ---------- Thăng Long ngày chiến thắng: cổng thành, cờ đỏ trên tường, voi và quân Tây Sơn tiến vào; cờ vàng 清 hạ xuống ----------
SCENES_WAR.nhdd_city = function (c, p) {
  const t = c.t, GY = 800, k = pop(c.at(0), 0.8), up = clamp((c.lt - 0.8) / 1.0);
  let s = sky('skct', '#3a2a5a', '#f5b56a', 0, 580) + `<circle cx="760" cy="440" r="110" fill="#ffe7a8" opacity=".85"/>` + hills(560, '#2a2230', 46, 2);
  s += `<rect y="${GY - 100}" width="1080" height="300" fill="#6b5238"/><path d="M0 ${GY - 100} H1080" stroke="${ink}" stroke-width="5"/>`;
  s += `<rect x="40" y="400" width="1000" height="${GY - 500}" fill="#8a7a5c" stroke="${ink}" stroke-width="6"/>` + Array.from({ length: 17 }, (_, i) => `<rect x="${44 + i * 60}" y="372" width="36" height="32" fill="#8a7a5c" stroke="${ink}" stroke-width="4"/>`).join('');
  s += `<rect x="380" y="240" width="320" height="170" fill="#a8483a" stroke="${ink}" stroke-width="6"/><path d="M350 250 L540 170 L730 250Z" fill="${H.crimson}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M370 282 L540 214 L710 282" fill="none" stroke="${H.gold}" stroke-width="6"/><path d="M420 ${GY - 100} V500 Q540 410 660 500 V${GY - 100}Z" fill="#1d130e" stroke="${ink}" stroke-width="7"/>`;
  s += TX(540, 350, 'THĂNG LONG', { size: 56, fill: H.gold, sw: 11 });
  // cờ Thanh hạ xuống, cờ đỏ kéo lên
  for (const [fx, d] of [[130, 0], [300, 0.2], [780, 0.4], [950, 0.6]]) {
    s += flag(fx, 400 + up * 90, t + d, { w: 100, h: 62, col: NHDD_QING, text: '清', ts: 34, pole: 170, op: 1 - clamp(up * 1.4) });
    s += `<g transform="translate(0 ${(1 - clamp(pop(c.at(0) - 0.9 - d, 0.6))) * 120})" opacity="${clamp(pop(c.at(0) - 0.9 - d, 0.6))}">${flag(fx, 400, t + d + 1, { w: 100, h: 62, col: H.red, pole: 170 })}</g>`;
  }
  const adv = eio(clamp(c.lt / 5));
  for (let kk = 0; kk < 2; kk++) s += nhddElephant({ x: lerp(-320 - kk * 420, 330 + kk * 380, adv), y: GY + 60 + kk * 40, s: 0.7, t, seed: kk * 2, run: adv < 0.98 ? 0.8 : 0.2 });
  for (let i = 0; i < 7; i++) s += soldier({ x: lerp(-200 - i * 70, 120 + i * 130, adv), y: GY + 100 + (i % 2) * 40, s: 1.05, side: 'v', t, walk: adv < 0.98 ? 1 : 0.2, weapon: i % 2 ? 'sword' : 'spear', seed: i + 60, raise: adv > 0.98 && Math.sin(t * 5 + i) > 0.2 ? 1 : 0 });
  return s + vign(0.4) + labels(c, p);
};
