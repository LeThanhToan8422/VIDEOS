// Scene components for the history series (battles). Same contract as scenes.js: (ctx, params) => SVG in a 1080 x 1000 stage.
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
function labels(c, p) {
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
const vign = (a = 0.5) => `<defs><radialGradient id="vg"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${a}"/></radialGradient></defs><rect width="1080" height="1000" fill="url(#vg)"/>`;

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
      s += R(30, y, 420, 270, 28, 'rgba(20,14,36,.9)', { stroke: H.gold2, sw: 5 }) + wi(r.a.icon, 240, y + 100, 1.3, r.a.col) + TX(240, y + 220, r.a.text, { size: 38, fill: C.ivory, sw: 9 });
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
