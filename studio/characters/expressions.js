// Expression library. Each expression = eye style + brow tilt + mouth style + extras.
// brow: [innerLift, outerLift, arch]  (positive = raised)
export const OUT = '#1b1b1b';

export const EXPRESSIONS = {
  neutral:    { eye: 'dot',    brow: [0, 0, 3],    mouth: 'flat' },
  happy:      { eye: 'happy',  brow: [2, 2, 5],    mouth: 'grin',   extra: ['blush'] },
  laugh:      { eye: 'happy',  brow: [6, 4, 6],    mouth: 'open',   extra: ['blush'] },
  sad:        { eye: 'dot',    brow: [8, -6, 2],   mouth: 'frown',  extra: ['tear'] },
  angry:      { eye: 'angry',  brow: [-12, 4, 0],  mouth: 'teeth',  extra: ['steam'] },
  shock:      { eye: 'wide',   brow: [12, 12, 6],  mouth: 'o' },
  suspicious: { eye: 'lid',    brow: [-8, 2, 0],   mouth: 'flat' },
  smug:       { eye: 'lid',    brow: [-2, 4, 3],   mouth: 'smirk' },
  tired:      { eye: 'tired',  brow: [4, -4, 2],   mouth: 'flat',   extra: ['bags'] },
  worried:    { eye: 'dot',    brow: [10, -4, 3],  mouth: 'wavy',   extra: ['sweat'] },
  confused:   { eye: 'dot',    brow: [8, -2, 4],   mouth: 'tilt',   extra: ['question'] },
  determined: { eye: 'lid',    brow: [-10, 2, 0],  mouth: 'smirk' },
  scared:     { eye: 'scared', brow: [12, 6, 6],   mouth: 'wavy',   extra: ['sweat'] },
  proud:      { eye: 'closed', brow: [2, 4, 5],    mouth: 'smile',  extra: ['blush'] },
};

const sw = (w = 5) => `stroke="${OUT}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"`;

function eyes(style, ex, ey, blink, facing = 0) {
  const out = [];
  for (const [i, x] of ex.entries()) {
    const far = facing > 0 ? 1 : facing < 0 ? 0 : -1, sq = i === far ? 1 - 0.38 * Math.abs(facing) : 1 + 0.08 * Math.abs(facing);
    const start = out.length;
    const side = i === 0 ? -1 : 1; // -1 = left eye
    const dot = (r = 8.5) => `<ellipse cx="${x}" cy="${ey}" rx="${r * 0.82}" ry="${r}" fill="${OUT}"/>`;
    if (blink && style !== 'happy' && style !== 'closed') { out.push(`<path d="M${x - 12} ${ey} H${x + 12}" fill="none" ${sw(5.5)}/>`); continue; }
    switch (style) {
      case 'dot': out.push(dot()); break;
      case 'wide': out.push(`<circle cx="${x}" cy="${ey - 2}" r="21" fill="#fff" ${sw(5)}/><circle cx="${x}" cy="${ey - 2}" r="6" fill="${OUT}"/>`); break;
      case 'scared': out.push(`<circle cx="${x}" cy="${ey - 2}" r="22" fill="#fff" ${sw(5)}/><circle cx="${x + side * -2}" cy="${ey}" r="3.5" fill="${OUT}"/>`); break;
      case 'happy': out.push(`<path d="M${x - 14} ${ey + 5} Q${x} ${ey - 15} ${x + 14} ${ey + 5}" fill="none" ${sw(6)}/>`); break;
      case 'closed': out.push(`<path d="M${x - 14} ${ey - 2} Q${x} ${ey + 10} ${x + 14} ${ey - 2}" fill="none" ${sw(6)}/>`); break;
      case 'lid': out.push(`${dot(8)}<path d="M${x - 16} ${ey - 4} H${x + 16}" fill="none" ${sw(6.5)}/><path d="M${x - 16} ${ey - 4} H${x + 16} V${ey - 14} H${x - 16}Z" fill="#fff" opacity="0"/>`); break;
      case 'tired': out.push(`${dot(7)}<path d="M${x - 17} ${ey - 5 + side * 2} Q${x} ${ey - 9} ${x + 17} ${ey - 5 - side * 2}" fill="none" ${sw(7)}/>`); break;
      case 'angry': out.push(`${dot(8)}<path d="M${x - 17} ${ey - 9 - side * 7} L${x + 17} ${ey - 9 + side * 7}" fill="none" ${sw(7)}/>`); break;
    }
    if (sq !== 1 && out.length > start) { const inner = out.splice(start).join(''); out.push(`<g transform="translate(${x} 0) scale(${sq} 1) translate(${-x} 0)">${inner}</g>`); }
  }
  return out.join('');
}

function brows(b, ex, by) {
  const [inner, outer, arch] = b; let o = '';
  for (const [i, x] of ex.entries()) {
    const s = i === 0 ? -1 : 1; // outer is away from the nose
    const xo = x + s * 20, xi = x - s * 20;
    o += `<path d="M${xo} ${by - outer} Q${x} ${by - arch - (inner + outer) / 2} ${xi} ${by - inner}" fill="none" ${sw(5)}/>`;
  }
  return o;
}

function mouth(style, mx, my, talk) {
  if (talk > 0.06) {
    const h = 6 + talk * 26, w = 18 + talk * 8;
    return `<ellipse cx="${mx}" cy="${my + h / 2}" rx="${w}" ry="${h}" fill="#5a1e1e" ${sw(5)}/><ellipse cx="${mx}" cy="${my + h + 2}" rx="${w * 0.55}" ry="${h * 0.38}" fill="#d9625f"/>`;
  }
  switch (style) {
    case 'flat': return `<path d="M${mx - 16} ${my} Q${mx} ${my + 5} ${mx + 16} ${my}" fill="none" ${sw()}/>`;
    case 'smile': return `<path d="M${mx - 20} ${my - 2} Q${mx} ${my + 20} ${mx + 20} ${my - 2}" fill="none" ${sw()}/>`;
    case 'grin': return `<path d="M${mx - 28} ${my - 6} Q${mx} ${my + 36} ${mx + 28} ${my - 6} Z" fill="#7a2b2b" ${sw()}/><path d="M${mx - 20} ${my - 2} Q${mx} ${my + 6} ${mx + 20} ${my - 2}" fill="none" stroke="#fff" stroke-width="5"/>`;
    case 'open': return `<path d="M${mx - 30} ${my - 8} Q${mx} ${my + 52} ${mx + 30} ${my - 8} Z" fill="#7a2b2b" ${sw()}/><path d="M${mx - 14} ${my + 22} Q${mx} ${my + 14} ${mx + 14} ${my + 22} Q${mx} ${my + 34} ${mx - 14} ${my + 22}Z" fill="#d9625f"/>`;
    case 'frown': return `<path d="M${mx - 18} ${my + 8} Q${mx} ${my - 8} ${mx + 18} ${my + 8}" fill="none" ${sw()}/>`;
    case 'o': return `<ellipse cx="${mx}" cy="${my + 8}" rx="14" ry="20" fill="#5a1e1e" ${sw()}/>`;
    case 'smirk': return `<path d="M${mx - 16} ${my + 6} Q${mx + 4} ${my + 8} ${mx + 22} ${my - 8}" fill="none" ${sw()}/>`;
    case 'wavy': return `<path d="M${mx - 20} ${my + 4} q8 -8 13 0 t13 0 t14 0" fill="none" ${sw()}/>`;
    case 'tilt': return `<path d="M${mx - 18} ${my + 8} Q${mx} ${my - 2} ${mx + 18} ${my - 4}" fill="none" ${sw()}/>`;
    case 'teeth': return `<path d="M${mx - 26} ${my - 4} H${mx + 26} V${my + 22} H${mx - 26}Z" fill="#fff" ${sw()}/><path d="M${mx - 26} ${my + 9} H${mx + 26} M${mx - 13} ${my - 4} V${my + 22} M${mx} ${my - 4} V${my + 22} M${mx + 13} ${my - 4} V${my + 22}" fill="none" stroke="${OUT}" stroke-width="3"/>`;
  }
  return '';
}

function extras(list = [], cx, t, headR) {
  let o = '';
  for (const e of list) {
    if (e === 'blush') o += `<ellipse cx="${cx - 54}" cy="226" rx="16" ry="9" fill="#ff8fa0" opacity=".55"/><ellipse cx="${cx + 54}" cy="226" rx="16" ry="9" fill="#ff8fa0" opacity=".55"/>`;
    if (e === 'sweat') { const k = (t * 1.3) % 1; o += `<path d="M${cx + 86} ${150 + k * 30} q10 18 0 26 q-10 -8 0 -26Z" fill="#9fd8ff" ${sw(3.5)} opacity="${1 - k * 0.5}"/>`; }
    if (e === 'tear') o += `<path d="M${cx - 34} 214 q9 20 0 28 q-9 -8 0 -28Z" fill="#9fd8ff" ${sw(3.5)}/>`;
    if (e === 'bags') o += `<path d="M${cx - 50} 220 q16 8 32 0 M${cx + 18} 220 q16 8 32 0" fill="none" stroke="#7a6a8a" stroke-width="4" stroke-linecap="round" opacity=".7"/>`;
    if (e === 'question') o += `<text x="${cx + 70}" y="120" font-size="64" font-weight="900" fill="#fff" stroke="${OUT}" stroke-width="5" paint-order="stroke" font-family="Arial Black,sans-serif" transform="rotate(${Math.sin(t * 3) * 6} ${cx + 80} 100)">?</text>`;
    if (e === 'steam') { for (const s of [-1, 1]) { const k = ((t * 1.4) + (s > 0 ? 0.5 : 0)) % 1; o += `<g opacity="${1 - k}" transform="translate(${cx + s * 96} ${96 - k * 46})"><circle r="${12 + k * 8}" fill="#fff" ${sw(4)}/><circle cx="${s * 14}" cy="-8" r="${9 + k * 6}" fill="#fff" ${sw(4)}/></g>`; } }
  }
  return o;
}

function nose(cx, f) { if (Math.abs(f) < 0.35) return ''; const s = Math.sign(f), k = Math.abs(f); return `<path d="M${cx + s * 6} 214 q${s * (10 + 6 * k)} 10 ${s * 2} 18" fill="none" stroke="${OUT}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`; }
// facing: -1 (3/4 left) .. 0 (front) .. 1 (3/4 right)
export function faceSVG(expr, { t = 0, talk = 0, facing = 0 } = {}) {
  const E = EXPRESSIONS[expr] || EXPRESSIONS.neutral;
  const cx = 200 + facing * 48, dx = 33 * (1 - 0.18 * Math.abs(facing));
  const ex = [cx - dx, cx + dx], ey = 198, by = 168;
  const blink = (t % 3.4) > 3.27;
  return brows(E.brow, ex, by) + eyes(E.eye, ex, ey, blink, facing) + nose(cx, facing) + mouth(E.mouth, cx + facing * 8, 252, talk) + extras(E.extra, cx, t);
}
