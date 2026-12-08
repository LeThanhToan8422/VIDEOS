// Shared helpers + icon library for the 2D motion-graphics engine (channel: SAU ĐỒNG TIỀN)
export const W = 1080, H = 1920;
export const C = { bg1: '#09132a', bg2: '#17335f', gold: '#f6c453', gold2: '#c9962b', mint: '#3ee0c0', coral: '#ff6b6b', ivory: '#f6efe0', slate: '#8aa0c4', navy: '#0d1b36', panel: '#13264b', panel2: '#1b3768', line: '#2c4a80', blue: '#4f8cff', violet: '#9b7bff', ink: '#101010', green: '#4ade80' };
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, u) => a + (b - a) * u;
export const eo3 = x => 1 - Math.pow(1 - clamp(x), 3);
export const eio = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const eob = x => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
export const prog = (t, a, b) => clamp((t - a) / (b - a));
export const fmt = n => Math.round(n).toLocaleString('vi-VN');
export const fmtD = n => fmt(n) + ' đ';

export const FONT = "'Segoe UI Black','Segoe UI',Arial,sans-serif";
export function T(x, y, s, o = {}) {
  const { size = 44, fill = C.ivory, weight = 800, anchor = 'middle', stroke = null, sw = 10, op = 1, ls = 0, rot = 0 } = o;
  const st = stroke ? `stroke="${stroke}" stroke-width="${sw}" paint-order="stroke" stroke-linejoin="round"` : '';
  return `<text x="${x}" y="${y}" font-family="${FONT}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" opacity="${op}" letter-spacing="${ls}" ${st} ${rot ? `transform="rotate(${rot} ${x} ${y})"` : ''}>${s}</text>`;
}
export function wrap(s, max) { const w = s.split(' '), out = []; let cur = ''; for (const x of w) { if ((cur + ' ' + x).trim().length > max) { out.push(cur); cur = x; } else cur = (cur + ' ' + x).trim(); } if (cur) out.push(cur); return out; }
export function P(x, y, s, o = {}) { const { max = 22, lh = 1.25, size = 44 } = o; return wrap(s, max).map((l, i) => T(x, y + i * size * lh, l, o)).join(''); }
export const R = (x, y, w, h, r = 18, fill = C.panel, o = {}) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" ${o.stroke ? `stroke="${o.stroke}" stroke-width="${o.sw || 4}"` : ''} opacity="${o.op ?? 1}" ${o.filter ? `filter="${o.filter}"` : ''}/>`;
export const G = (x, y, inner, o = {}) => `<g transform="translate(${x} ${y}) rotate(${o.rot || 0}) scale(${o.sx ?? o.s ?? 1} ${o.sy ?? o.s ?? 1})" opacity="${o.op ?? 1}">${inner}</g>`;
export const arrow = (x1, y1, x2, y2, col = C.gold, w = 10) => { const a = Math.atan2(y2 - y1, x2 - x1), hx = x2 - Math.cos(a) * 6, hy = y2 - Math.sin(a) * 6; return `<path d="M${x1} ${y1} L${hx} ${hy}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/><path d="M${x2} ${y2} l${-Math.cos(a - 0.5) * 34} ${-Math.sin(a - 0.5) * 34} M${x2} ${y2} l${-Math.cos(a + 0.5) * 34} ${-Math.sin(a + 0.5) * 34}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" fill="none"/>`; };

// ---------- icons (drawn around 0,0, roughly 100x100) ----------
const ink = C.ink;
export const ICON = {
  bank: (c = C.gold) => `<g stroke="${ink}" stroke-width="5" stroke-linejoin="round"><path d="M-62 -22 L0 -62 L62 -22 Z" fill="${c}"/><rect x="-56" y="-18" width="112" height="12" fill="${c}"/>${[-44, -16, 12, 40].map(x => `<rect x="${x}" y="-4" width="16" height="48" fill="${C.ivory}"/>`).join('')}<rect x="-62" y="44" width="124" height="14" rx="3" fill="${c}"/></g><circle cx="0" cy="-34" r="9" fill="${C.ivory}" stroke="${ink}" stroke-width="4"/>`,
  house: (c = C.coral) => `<g stroke="${ink}" stroke-width="5" stroke-linejoin="round"><path d="M-58 -4 L0 -56 L58 -4 Z" fill="${c}"/><rect x="-44" y="-4" width="88" height="56" fill="${C.ivory}"/><rect x="-12" y="14" width="26" height="38" fill="${C.gold2}"/><rect x="-36" y="6" width="18" height="18" fill="#8fd3ff"/><rect x="22" y="6" width="18" height="18" fill="#8fd3ff"/></g>`,
  coin: (c = C.gold, label = '$') => `<circle r="44" fill="${c}" stroke="${ink}" stroke-width="6"/><circle r="32" fill="none" stroke="${C.gold2}" stroke-width="4"/><text y="16" text-anchor="middle" font-family="${FONT}" font-weight="900" font-size="46" fill="${ink}" opacity=".85">${label}</text>`,
  bag: (c = C.gold) => `<path d="M-34 -26 Q0 -70 34 -26 Z" fill="${c}" stroke="${ink}" stroke-width="5"/><path d="M-36 -26 Q-62 22 -44 52 Q0 66 44 52 Q62 22 36 -26 Z" fill="${c}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><text y="26" text-anchor="middle" font-family="${FONT}" font-weight="900" font-size="46" fill="${ink}" opacity=".8">$</text>`,
  shield: (c = C.blue) => `<path d="M0 -60 L50 -40 Q50 28 0 62 Q-50 28 -50 -40 Z" fill="${c}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 -44 L34 -30 Q34 20 0 44Z" fill="rgba(255,255,255,.25)"/>`,
  lock: (c = C.gold) => `<path d="M-22 -8 V-28 Q-22 -52 0 -52 Q22 -52 22 -28 V-8" fill="none" stroke="${ink}" stroke-width="14" stroke-linecap="round"/><path d="M-22 -8 V-28 Q-22 -52 0 -52 Q22 -52 22 -28 V-8" fill="none" stroke="${C.slate}" stroke-width="7" stroke-linecap="round"/><rect x="-38" y="-8" width="76" height="60" rx="10" fill="${c}" stroke="${ink}" stroke-width="5"/><circle cy="16" r="8" fill="${ink}"/>`,
  card: (c = C.blue) => `<rect x="-56" y="-36" width="112" height="72" rx="10" fill="${c}" stroke="${ink}" stroke-width="5"/><rect x="-56" y="-18" width="112" height="16" fill="${ink}" opacity=".7"/><rect x="-44" y="12" width="40" height="10" rx="3" fill="${C.ivory}"/>`,
  phone: (c = C.ivory) => `<rect x="-34" y="-62" width="68" height="124" rx="14" fill="${C.navy}" stroke="${ink}" stroke-width="5"/><rect x="-27" y="-50" width="54" height="94" rx="6" fill="${c}"/>`,
  doc: (c = C.ivory) => `<path d="M-38 -54 H18 L42 -30 V54 H-38 Z" fill="${c}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/><path d="M18 -54 V-30 H42" fill="${C.slate}" stroke="${ink}" stroke-width="4"/>${[-14, 4, 22, 38].map(y => `<path d="M-26 ${y} H30" stroke="${C.slate}" stroke-width="5" stroke-linecap="round"/>`).join('')}`,
  factory: (c = C.slate) => `<g stroke="${ink}" stroke-width="5" stroke-linejoin="round"><rect x="-56" y="-10" width="112" height="62" fill="${c}"/><path d="M-56 -10 L-28 -34 V-10 L0 -34 V-10 L28 -34 V-10Z" fill="${c}"/><rect x="34" y="-62" width="18" height="52" fill="${C.coral}"/>${[-40, -12, 16].map(x => `<rect x="${x}" y="10" width="18" height="18" fill="${C.gold}"/>`).join('')}</g>`,
  balloon: (c = C.coral) => `<path d="M0 -58 C40 -58 52 -22 40 6 C32 24 12 34 0 34 C-12 34 -32 24 -40 6 C-52 -22 -40 -58 0 -58Z" fill="${c}" stroke="${ink}" stroke-width="5"/><path d="M-8 34 L8 34 L0 46Z" fill="${c}" stroke="${ink}" stroke-width="4"/><path d="M0 46 Q-10 64 0 78" fill="none" stroke="${ink}" stroke-width="4"/><path d="M-20 -34 Q-28 -16 -22 -2" stroke="rgba(255,255,255,.55)" stroke-width="7" fill="none" stroke-linecap="round"/>`,
  person: (c = C.slate, s = 1) => `<g transform="scale(${s})"><circle cy="-38" r="20" fill="${c}" stroke="${ink}" stroke-width="5"/><path d="M-30 52 Q-30 -6 0 -6 Q30 -6 30 52 Z" fill="${c}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/></g>`,
  check: (c = C.green) => `<circle r="44" fill="${c}" stroke="${ink}" stroke-width="6"/><path d="M-22 2 L-6 20 L24 -16" fill="none" stroke="${ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`,
  cross: (c = C.coral) => `<circle r="44" fill="${c}" stroke="${ink}" stroke-width="6"/><path d="M-20 -20 L20 20 M20 -20 L-20 20" stroke="${ink}" stroke-width="12" stroke-linecap="round"/>`,
  q: (c = C.gold) => `<circle r="44" fill="${c}" stroke="${ink}" stroke-width="6"/><text y="20" text-anchor="middle" font-family="${FONT}" font-weight="900" font-size="64" fill="${ink}">?</text>`,
  gov: (c = C.ivory) => `<g stroke="${ink}" stroke-width="5" stroke-linejoin="round"><path d="M-58 -16 L0 -52 L58 -16 Z" fill="${c}"/>${[-40, -14, 12, 38].map(x => `<rect x="${x}" y="-8" width="14" height="48" fill="${c}"/>`).join('')}<rect x="-62" y="40" width="124" height="14" fill="${c}"/></g>`,
  globe: (c = C.blue) => `<circle r="46" fill="${c}" stroke="${ink}" stroke-width="6"/><ellipse rx="20" ry="46" fill="none" stroke="${ink}" stroke-width="4" opacity=".6"/><path d="M-46 0 H46 M-40 -22 H40 M-40 22 H40" stroke="${ink}" stroke-width="4" opacity=".6"/>`,
  scale: (c = C.gold) => `<path d="M0 -50 V46 M-30 50 H30" stroke="${ink}" stroke-width="10" stroke-linecap="round"/><path d="M-58 -30 H58" stroke="${ink}" stroke-width="10" stroke-linecap="round"/><path d="M-58 -30 L-76 6 H-40Z M58 -30 L40 6 H76Z" fill="${c}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>`,
  seed: (c = C.mint) => `<path d="M0 50 V-10" stroke="${ink}" stroke-width="8"/><path d="M0 -4 Q-46 -10 -44 -48 Q4 -50 0 -4Z M0 -14 Q46 -20 44 -58 Q-4 -60 0 -14Z" fill="${c}" stroke="${ink}" stroke-width="5" stroke-linejoin="round"/>`,
};
export const ic = (name, x, y, s = 1, a1, a2, op = 1, rot = 0) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})" opacity="${op}">${ICON[name](a1, a2)}</g>`;

// cartoon drop shadow filter + gradients live in ep.html <defs>
export const glow = (col, r = 24) => `<circle r="${r}" fill="${col}" opacity=".25"/>`;
