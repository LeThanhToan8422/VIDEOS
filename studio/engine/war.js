// Drawing primitives for the history series (ships, stakes, soldiers, fire, huts...). Everything is plain SVG strings.
import { C, FONT, clamp, lerp, eo3, eio } from './lib.js';

export const STYLE_HAN = { hull: '#4a2a22', sail: '#b8402e', flagCol: '#7a1f24', flagText: '漢', trim: '#d8b45e' };
export const H = {
  ink: '#101010', night: '#0d0f1c', dusk1: '#1a1230', dusk2: '#5b2a3a', dawn1: '#3a2a52', dawn2: '#f08a4b',
  red: '#c8312b', crimson: '#8f1f24', gold: '#f2c14e', gold2: '#c9962b', paper: '#ead9ad', paper2: '#cdb67f', paper3: '#a88f58',
  water1: '#23566b', water2: '#0d2a3a', mud: '#5a4230', mud2: '#352619', wood: '#8a5a2b', wood2: '#5e3b1c', teal: '#3aa6a0',
  steel: '#a9b4c0', fire: '#ff8a2b', fire2: '#ffd34d', yuan: '#2f4f8f', yuanHull: '#2c3550', sail: '#d8b45e', grass: '#35553a', grass2: '#22392a',
};
const ink = H.ink;
const rnd = (a, b) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
export { rnd };

export function cloud(x, y, s = 1, col = '#2a2140', op = 0.9) {
  return `<g transform="translate(${x} ${y}) scale(${s})" opacity="${op}" fill="${col}"><ellipse cx="0" cy="0" rx="150" ry="46"/><ellipse cx="-80" cy="-24" rx="90" ry="42"/><ellipse cx="50" cy="-34" rx="100" ry="50"/><ellipse cx="120" cy="-6" rx="80" ry="34"/></g>`;
}

// battened Chinese-junk sail
function sail(x, top, w, h, col, burn = 0) {
  let s = `<path d="M${x} ${top} L${x + w} ${top + 10} L${x + w - 8} ${top + h} L${x} ${top + h - 6}Z" fill="${col}" stroke="${ink}" stroke-width="4.5" stroke-linejoin="round"/>`;
  for (let i = 1; i < 5; i++) { const yy = top + (h * i) / 5; s += `<path d="M${x} ${yy - 2} L${x + w - 4} ${yy + 4}" stroke="${ink}" stroke-width="3" opacity=".55"/>`; }
  if (burn > 0) s += `<path d="M${x} ${top + h * (1 - burn)} L${x + w} ${top + h * (1 - burn) + 14} L${x + w - 8} ${top + h} L${x} ${top + h - 6}Z" fill="#1a1210" opacity=".85"/>`;
  return s;
}

export function flame(x, y, s = 1, t = 0, seed = 0) {
  const k = (n) => 0.82 + 0.18 * Math.sin(t * 11 + seed * 3 + n * 2.1);
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 C-34 -10 -40 -52 -16 -86 C-14 -66 -4 -60 0 -96 C10 -70 34 -56 28 -20 C26 -8 12 0 0 0Z" transform="scale(${k(0)} ${k(1)})" fill="${H.fire}" stroke="${ink}" stroke-width="3.5" stroke-linejoin="round"/><path d="M0 -2 C-18 -8 -20 -34 -6 -52 C0 -40 6 -38 8 -58 C20 -36 20 -10 0 -2Z" transform="scale(${k(2)} ${k(3)})" fill="${H.fire2}"/></g>`;
}
export function smoke(x, y, t, n = 5, s = 1) {
  let o = '';
  for (let i = 0; i < n; i++) { const k = ((t * 0.35 + i / n) % 1); o += `<circle cx="${x + Math.sin(i * 2 + t) * 14 * s + k * 50 * s}" cy="${y - k * 170 * s}" r="${(22 + k * 44) * s}" fill="#1a1620" opacity="${0.55 * (1 - k)}"/>`; }
  return o;
}

// Yuan (Mongol) warship, side view, facing right. origin = waterline centre. size ≈ 330 x 260
export function yuanShip({ x = 0, y = 0, s = 1, flip = false, tilt = 0, fire = 0, t = 0, burn = 0, seed = 0, flag = true, op = 1, style = null } = {}) {
  const st = style || {};
  const hull = `<path d="M-160 -34 Q-150 38 -96 46 H104 Q160 38 186 -52 L170 -34Z"  fill="${st.hull || H.yuanHull}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M-160 -34 H170 L186 -52 H-170Z" fill="${st.trim || H.gold2}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-130 -12 H150 M-110 10 H130" stroke="${ink}" stroke-width="3" opacity=".5"/>${[-100, -50, 0, 50, 100].map(px => `<circle cx="${px}" cy="-22" r="7" fill="${H.sail}" stroke="${ink}" stroke-width="3"/>`).join('')}`;
  const cab = `<path d="M-80 -52 V-92 H20 V-52Z" fill="${H.crimson}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-92 -92 H32 L-30 -122Z" fill="${H.gold2}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>`;
  const masts = `<path d="M-50 -52 V-250 M70 -52 V-216" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M-50 -52 V-250 M70 -52 V-216" stroke="${H.wood}" stroke-width="6" stroke-linecap="round"/>`;
  const sails = sail(-46, -240, 96, 150, st.sail || H.sail, burn) + sail(74, -206, 80, 126, st.sail || H.sail, burn);
  const fl = flag ? `<path d="M-50 -250 V-282 L-6 -270 L-50 -258Z" fill="${st.flagCol || H.yuan}" stroke="${ink}" stroke-width="3.5"/><text x="-34" y="-264" font-size="14" font-weight="900" fill="#fff" font-family="${FONT}">${st.flagText || '元'}</text>` : '';
  let fx = '';
  if (fire > 0) { for (let i = 0; i < 4; i++) fx += flame(-60 + i * 55, -60 - (i % 2) * 70 - 40 * fire, 0.5 + 0.6 * fire, t, seed + i); fx += smoke(-10, -230, t + seed, 4, 0.8 + fire * 0.6); }
  return `<g transform="translate(${x} ${y}) rotate(${tilt}) scale(${flip ? -s : s} ${s})" opacity="${op}">${masts}${sails}${fl}${cab}${hull}${fx}</g>`;
}

// Đại Việt light boat (fast, narrow, red banner, rowers)
export function vietBoat({ x = 0, y = 0, s = 1, flip = false, t = 0, row = 1, seed = 0, flag = true, fire = 0, op = 1, tilt = 0 } = {}) {
  let r = '';
  for (let i = 0; i < 5; i++) { const px = -80 + i * 40, sw = Math.sin(t * 7 + i) * 14 * row; r += `<path d="M${px} -34 L${px + sw - 16} 22" stroke="${H.wood2}" stroke-width="6" stroke-linecap="round"/><circle cx="${px}" cy="-52" r="15" fill="#fff" stroke="${ink}" stroke-width="4.5"/><path d="M${px - 16} -56 Q${px} -78 ${px + 16} -56Z" fill="${H.gold}" stroke="${ink}" stroke-width="3.5"/><path d="M${px} -78 v-10" stroke="${H.red}" stroke-width="5"/><path d="M${px - 14} -36 Q${px} -48 ${px + 14} -36 V-22 H${px - 14}Z" fill="${H.red}" stroke="${ink}" stroke-width="3.5"/>`; }
  const hull = `<path d="M-130 -24 Q-122 26 -70 32 H70 Q120 26 150 -40 L132 -24Z" fill="${H.wood}" stroke="${ink}" stroke-width="5.5" stroke-linejoin="round"/><path d="M-130 -24 H132 L150 -40 H-138Z" fill="${H.red}" stroke="${ink}" stroke-width="4.5" stroke-linejoin="round"/>`;
  const fl = flag ? `<path d="M-110 -28 V-150" stroke="${ink}" stroke-width="8" stroke-linecap="round"/><path d="M-110 -150 L-48 -138 L-110 -118Z" fill="${H.red}" stroke="${ink}" stroke-width="4"/><circle cx="-94" cy="-138" r="6" fill="${H.gold}"/>` : '';
  const fx = fire > 0 ? flame(10, -40, 0.5 + fire, t, seed) : '';
  return `<g transform="translate(${x} ${y}) rotate(${tilt}) scale(${flip ? -s : s} ${s})" opacity="${op}">${fl}${r}${hull}${fx}</g>`;
}

// wooden stake with iron tip, base at (x, y), pointing up
export function stake(x, y, h = 300, s = 1, o = {}) {
  const w = 26 * s, tip = 56 * s, lean = o.lean || 0;
  return `<g transform="translate(${x} ${y}) rotate(${lean})" opacity="${o.op ?? 1}"><path d="M${-w / 2} 0 V${-h + tip} L0 ${-h} L${w / 2} ${-h + tip} V0Z" fill="${H.wood}" stroke="${ink}" stroke-width="${5 * s}" stroke-linejoin="round"/><path d="M${w / 2 - 8 * s} 0 V${-h + tip} L${w / 2} ${-h + tip} V0Z" fill="${H.wood2}" opacity=".8"/><path d="M${-w / 2 + 6 * s} -20 V${-h + tip + 30}" stroke="${H.wood2}" stroke-width="${3 * s}" opacity=".6"/><path d="M${-w / 2 - 1} ${-h + tip + 2} L0 ${-h} L${w / 2 + 1} ${-h + tip + 2}Z" fill="${H.steel}" stroke="${ink}" stroke-width="${4 * s}" stroke-linejoin="round"/><path d="M${-w / 4} ${-h + tip - 6} L0 ${-h + 12 * s}" stroke="#fff" stroke-width="${3 * s}" opacity=".7" stroke-linecap="round"/></g>`;
}

export function hut(x, y, s = 1, o = {}) {
  return `<g transform="translate(${x} ${y}) scale(${s})" opacity="${o.op ?? 1}"><rect x="-46" y="-52" width="92" height="52" fill="#9b7b4a" stroke="${ink}" stroke-width="5"/><path d="M-66 -50 L0 -112 L66 -50Z" fill="#c6a45a" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M-50 -58 L-8 -96 M-26 -58 L10 -92 M0 -58 L30 -88" stroke="#8a6c34" stroke-width="3.5" opacity=".6"/><rect x="-14" y="-38" width="28" height="38" fill="#2a1d12" stroke="${ink}" stroke-width="4"/>${o.fire ? flame(0, -90, 0.8, o.t || 0, 1) : ''}</g>`;
}
export function tree(x, y, s = 1, kind = 'palm') {
  if (kind === 'bamboo') return `<g transform="translate(${x} ${y}) scale(${s})">${[-20, 0, 20].map((d, i) => `<path d="M${d} 0 Q${d + i * 6 - 6} -120 ${d + i * 12 - 12} -250" stroke="${ink}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M${d} 0 Q${d + i * 6 - 6} -120 ${d + i * 12 - 12} -250" stroke="#6f9a4a" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('')}<path d="M-26 -240 q30 -30 60 -4 M-10 -210 q-40 -20 -50 14" stroke="#6f9a4a" stroke-width="7" fill="none" stroke-linecap="round"/></g>`;
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 Q14 -80 4 -150" stroke="${ink}" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M0 0 Q14 -80 4 -150" stroke="#7a5a35" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M4 -150 q-60 -10 -88 36 M4 -150 q60 -10 88 36 M4 -150 q-40 -40 -80 -34 M4 -150 q40 -40 80 -34 M4 -150 q0 -50 0 -64" stroke="${ink}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M4 -150 q-60 -10 -88 36 M4 -150 q60 -10 88 36 M4 -150 q-40 -40 -80 -34 M4 -150 q40 -40 80 -34 M4 -150 q0 -50 0 -64" stroke="#4f8a45" stroke-width="7" fill="none" stroke-linecap="round"/></g>`;
}

// small soldier figure, ~70px tall, feet at (x, y). side: 'v' Đại Việt, 'y' Yuan
export function soldier({ x = 0, y = 0, s = 1, side = 'v', t = 0, walk = 0, flip = false, weapon = 'spear', op = 1, seed = 0, raise = 0 } = {}) {
  const col = side === 'v' ? H.red : side === 'h' ? '#9a3a2a' : H.yuan, ph = Math.sin(t * 8 + seed) * walk;
  const hat = side === 'h' ? `<path d="M-14 -62 Q0 -86 14 -62Z" fill="${H.steel}" stroke="${ink}" stroke-width="3.5"/><path d="M0 -84 v-10" stroke="${H.gold2}" stroke-width="5" stroke-linecap="round"/><path d="M-4 -80 q-12 8 -8 20" fill="none" stroke="${H.red}" stroke-width="4" stroke-linecap="round"/>` : side === 'v' ? `<path d="M-15 -62 Q0 -84 15 -62Z" fill="${H.gold}" stroke="${ink}" stroke-width="3.5"/><path d="M0 -82 v-12" stroke="${H.red}" stroke-width="5" stroke-linecap="round"/>` : `<path d="M-14 -62 L0 -92 L14 -62Z" fill="${H.yuan}" stroke="${ink}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-17 -62 H17" stroke="#f1ecdf" stroke-width="7" stroke-linecap="round"/>`;
  const wp = weapon === 'spear' ? `<path d="M22 ${-10 - raise * 20} L30 -112" stroke="${H.wood2}" stroke-width="4.5" stroke-linecap="round"/><path d="M30 -112 l-5 -2 l7 -16 l5 16Z" fill="${H.steel}" stroke="${ink}" stroke-width="2.5"/>` : weapon === 'bow' ? `<path d="M22 -70 Q40 -40 22 -8" fill="none" stroke="${ink}" stroke-width="5" stroke-linecap="round"/><path d="M22 -70 L22 -8" stroke="#fff" stroke-width="1.5"/>` : weapon === 'sword' ? `<path d="M20 -46 L44 -${70 + raise * 20}" stroke="${H.steel}" stroke-width="6" stroke-linecap="round"/>` : '';
  return `<g transform="translate(${x} ${y}) scale(${flip ? -s : s} ${s})" opacity="${op}"><path d="M-8 -22 L${-12 + ph * 6} 0 M8 -22 L${12 - ph * 6} 0" stroke="${ink}" stroke-width="6" stroke-linecap="round"/><path d="M-16 -22 Q-18 -52 0 -54 Q18 -52 16 -22Z" fill="${col}" stroke="${ink}" stroke-width="4" stroke-linejoin="round"/>${wp}<circle cx="0" cy="-60" r="14" fill="#fff" stroke="${ink}" stroke-width="4"/>${hat}</g>`;
}

export function flag(x, y, t, o = {}) {
  const { w = 160, h = 100, col = H.red, text = '', pole = 220, ts = 30, op = 1 } = o;
  let top = '', bot = ''; const n = 12;
  for (let i = 0; i <= n; i++) { const px = (w * i) / n, off = Math.sin(t * 5 - i * 0.7) * (5 + i * 1.4); top += `${i ? 'L' : 'M'}${px} ${off}`; bot = `L${px} ${h + off}` + bot; }
  return `<g transform="translate(${x} ${y})" opacity="${op}"><path d="M0 ${-pole + h} V${h + 24}" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M0 ${-pole + h} V${h + 24}" stroke="${H.wood}" stroke-width="6" stroke-linecap="round"/><path d="${top} ${bot}Z" fill="${col}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>${text ? `<text x="${w / 2}" y="${h / 2 + ts / 3}" font-family="${FONT}" font-weight="900" font-size="${ts}" fill="${H.gold}" text-anchor="middle" stroke="${ink}" stroke-width="5" paint-order="stroke">${text}</text>` : ''}</g>`;
}

export function waves(y, t, o = {}) {
  const { amp = 10, len = 120, col = H.water1, stroke = null, h = 1100, ph = 0, x0 = -60, x1 = 1140 } = o;
  let d = `M${x0} ${y}`; for (let x = x0; x <= x1; x += 20) d += ` L${x} ${y + Math.sin((x / len) * 6.28 + t * 1.6 + ph) * amp}`;
  d += ` V${y + h} H${x0}Z`;
  return `<path d="${d}" fill="${col}" ${stroke ? `stroke="${stroke}" stroke-width="4"` : ''}/>`;
}
export function drum(x, y, s = 1, hit = 0) {
  return `<g transform="translate(${x} ${y}) scale(${s * (1 + 0.06 * hit)})"><ellipse cx="0" cy="0" rx="70" ry="22" fill="${H.crimson}" stroke="${ink}" stroke-width="6"/><path d="M-70 0 V80 Q0 112 70 80 V0" fill="${H.red}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><ellipse cx="0" cy="0" rx="58" ry="16" fill="#e7c88c" stroke="${ink}" stroke-width="4"/>${[-44, -22, 0, 22, 44].map(px => `<circle cx="${px}" cy="14" r="4.5" fill="${H.gold}" stroke="${ink}" stroke-width="2"/>`).join('')}</g>`;
}

// ---- war icons (drawn around 0,0) ----
export const WI = {
  sword: (c = H.steel) => `<path d="M-40 40 L40 -40" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M-40 40 L40 -40" stroke="${c}" stroke-width="12" stroke-linecap="round"/><path d="M40 40 L-40 -40" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M40 40 L-40 -40" stroke="${c}" stroke-width="12" stroke-linecap="round"/><path d="M-30 6 L6 42 M30 6 L-6 42" stroke="${ink}" stroke-width="18" stroke-linecap="round"/><path d="M-30 6 L6 42 M30 6 L-6 42" stroke="${H.gold}" stroke-width="9" stroke-linecap="round"/>`,
  wave: (c = H.teal) => `<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M-56 -18 q14 -26 28 0 t28 0 t28 0 t28 0" stroke="${ink}" stroke-width="18"/><path d="M-56 -18 q14 -26 28 0 t28 0 t28 0 t28 0" stroke="${c}" stroke-width="9"/><path d="M-56 18 q14 -26 28 0 t28 0 t28 0 t28 0" stroke="${ink}" stroke-width="18"/><path d="M-56 18 q14 -26 28 0 t28 0 t28 0 t28 0" stroke="${c}" stroke-width="9"/></g>`,
  stake: () => `<g transform="translate(0 56)">${stake(-24, 0, 110, 0.7)}${stake(24, 0, 90, 0.7)}</g>`,
  flag: (c = H.red) => `<path d="M-30 56 V-56" stroke="${ink}" stroke-width="12" stroke-linecap="round"/><path d="M-30 -52 Q0 -68 30 -48 T62 -50 V6 Q30 -12 0 6 T-30 4Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><circle cx="16" cy="-24" r="10" fill="${H.gold}" stroke="${ink}" stroke-width="3"/>`,
  drum: () => drum(0, -18, 0.62),
  scroll: (c = H.paper) => `<rect x="-44" y="-50" width="88" height="100" rx="10" fill="${c}" stroke="${ink}" stroke-width="6"/><rect x="-54" y="-58" width="108" height="16" rx="8" fill="${H.wood}" stroke="${ink}" stroke-width="5"/><rect x="-54" y="42" width="108" height="16" rx="8" fill="${H.wood}" stroke="${ink}" stroke-width="5"/>${[-18, 2, 22].map(y => `<path d="M-28 ${y} H28" stroke="${H.paper3}" stroke-width="5" stroke-linecap="round"/>`).join('')}`,
  ship: (c = H.yuanHull) => `<path d="M-60 6 Q-54 40 -30 44 H34 Q62 38 70 -14 H-60Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 0 V-62" stroke="${ink}" stroke-width="7" stroke-linecap="round"/><path d="M0 -60 L40 -50 L34 -8 L0 -8Z" fill="${H.sail}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>`,
  brain: (c = H.gold) => `<path d="M0 -50 C-46 -56 -62 -14 -40 8 C-56 34 -26 58 0 48 C26 58 56 34 40 8 C62 -14 46 -56 0 -50Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 -48 V46 M-30 -20 Q-14 -10 0 -22 M30 -20 Q14 -10 0 -22 M-34 20 Q-14 24 0 12 M34 20 Q14 24 0 12" fill="none" stroke="${ink}" stroke-width="4.5" stroke-linecap="round"/>`,
  hourglass: (c = H.gold) => `<path d="M-34 -54 H34 M-34 54 H34" stroke="${ink}" stroke-width="14" stroke-linecap="round"/><path d="M-26 -50 Q-26 -6 0 0 Q-26 6 -26 50 H26 Q26 6 0 0 Q26 -6 26 -50Z" fill="${H.paper}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M-18 40 Q0 20 18 40Z M-10 -44 H10 L0 -10Z" fill="${c}"/>`,
  target: (c = H.red) => `<circle r="50" fill="${H.paper}" stroke="${ink}" stroke-width="6"/><circle r="34" fill="${c}" stroke="${ink}" stroke-width="5"/><circle r="18" fill="${H.paper}" stroke="${ink}" stroke-width="5"/><circle r="7" fill="${c}"/>`,
  cross: (c = H.red) => `<circle r="46" fill="${c}" stroke="${ink}" stroke-width="6"/><path d="M-20 -20 L20 20 M20 -20 L-20 20" stroke="${ink}" stroke-width="12" stroke-linecap="round"/>`,
  dagger: (c = H.steel) => `<path d="M-30 40 L30 -40" stroke="${ink}" stroke-width="22" stroke-linecap="round"/><path d="M-30 40 L30 -40" stroke="${c}" stroke-width="11" stroke-linecap="round"/><path d="M-8 -6 L16 16" stroke="${ink}" stroke-width="18" stroke-linecap="round"/><path d="M-8 -6 L16 16" stroke="${H.gold}" stroke-width="8" stroke-linecap="round"/><circle cx="34" cy="-44" r="14" fill="${H.red}" stroke="${ink}" stroke-width="4"/>`,
  map: () => `<rect x="-52" y="-44" width="104" height="88" rx="8" fill="${H.paper}" stroke="${ink}" stroke-width="6"/><path d="M-30 20 Q-6 -24 12 -4 T36 -26" fill="none" stroke="#4d93b4" stroke-width="9" stroke-linecap="round"/><circle cx="-24" cy="-20" r="8" fill="${H.red}" stroke="${ink}" stroke-width="3"/>`,
  bronzedrum: (c = H.gold2) => { let r = ''; for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; r += `<path d="M0 -4 L${Math.cos(a) * 40} ${-4 + Math.sin(a) * 13}" stroke="${ink}" stroke-width="3"/>`; } return `<path d="M-62 -6 Q-70 34 -50 60 H50 Q70 34 62 -6Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M-66 14 H66 M-60 38 H60" stroke="${ink}" stroke-width="4" opacity=".6"/><ellipse cx="0" cy="-6" rx="74" ry="24" fill="${H.gold}" stroke="${ink}" stroke-width="6"/><ellipse cx="0" cy="-6" rx="52" ry="16" fill="none" stroke="${ink}" stroke-width="3.5"/>${r}`; },
  crown: (c = H.gold) => `<path d="M-52 30 L-60 -30 L-26 0 L0 -44 L26 0 L60 -30 L52 30Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><rect x="-52" y="30" width="104" height="14" fill="${H.gold2}" stroke="${ink}" stroke-width="5"/>`,
};
export const wi = (name, x, y, s = 1, c, op = 1) => `<g transform="translate(${x} ${y}) scale(${s})" opacity="${op}">${WI[name](c)}</g>`;
