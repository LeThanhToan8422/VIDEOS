// Code-drawn SVG stick-figure character (reference style: round white head, thin limbs, coloured jacket)
const OUT = '#1b1b1b';
const deg = Math.PI / 180;

const POSES = {
  idle:   { L: [8, 6],     R: [8, 6] },
  point:  { L: [8, 6],     R: [98, 96] },
  shrug:  { L: [55, 20],   R: [55, 20] },
  up:     { L: [150, 165], R: [150, 165] },
  shock:  { L: [125, 150], R: [125, 150] },
  clip:   { L: [14, 8],    R: [35, 125], prop: 'clip' },
  thumb:  { L: [10, 6],    R: [70, 175], },
  window: { L: [10, 6],    R: [95, 60] },
};

function arm(side, upper, fore, t, phase) {
  const sx = side === 'L' ? 150 : 250, sy = 352, s = side === 'L' ? -1 : 1;
  const wob = Math.sin(t * 2.6 + phase) * 3;
  const a1 = (upper + wob) * deg, a2 = (fore + wob * 1.5) * deg;
  const ex = sx + s * 82 * Math.sin(a1), ey = sy + 82 * Math.cos(a1);
  const hx = ex + s * 74 * Math.sin(a2), hy = ey + 74 * Math.cos(a2);
  return { sx, sy, ex, ey, hx, hy };
}

function face(mood, t) {
  const blink = (t % 3.2) > 3.08;
  let eyes = '', brows = '', mouth = '';
  const ex = [168, 232], ey = 196;
  const dot = (x, y, r = 8) => `<ellipse cx="${x}" cy="${y}" rx="${r * 0.8}" ry="${r}" fill="${OUT}"/>`;
  if (blink && mood !== 'happy') {
    eyes = ex.map(x => `<path d="M${x - 11} ${ey} H${x + 11}" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`).join('');
  } else if (mood === 'shock') {
    eyes = ex.map(x => `<circle cx="${x}" cy="${ey - 2}" r="20" fill="#fff" stroke="${OUT}" stroke-width="5"/><circle cx="${x}" cy="${ey - 2}" r="5.5" fill="${OUT}"/>`).join('');
  } else if (mood === 'happy') {
    eyes = ex.map(x => `<path d="M${x - 13} ${ey + 4} Q${x} ${ey - 14} ${x + 13} ${ey + 4}" fill="none" stroke="${OUT}" stroke-width="6" stroke-linecap="round"/>`).join('');
  } else if (mood === 'suspicious' || mood === 'determined') {
    eyes = ex.map(x => `${dot(x, ey + 3, 8)}<path d="M${x - 15} ${ey - 3} H${x + 15}" stroke="${OUT}" stroke-width="6" stroke-linecap="round"/>`).join('');
  } else {
    eyes = ex.map(x => dot(x, ey)).join('');
  }
  switch (mood) {
    case 'shock':
      brows = `<path d="M146 160 Q168 148 190 160 M210 160 Q232 148 254 160" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`;
      mouth = `<ellipse cx="200" cy="252" rx="15" ry="21" fill="#5a1e1e" stroke="${OUT}" stroke-width="5"/>`; break;
    case 'happy':
      brows = `<path d="M148 164 Q168 156 188 164 M212 164 Q232 156 252 164" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`;
      mouth = `<path d="M166 234 Q200 280 234 234 Z" fill="#7a2b2b" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`; break;
    case 'suspicious':
      brows = `<path d="M146 168 L190 180 M254 168 L210 180" fill="none" stroke="${OUT}" stroke-width="6" stroke-linecap="round"/>`;
      mouth = `<path d="M180 248 Q200 244 222 252" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`; break;
    case 'determined':
      brows = `<path d="M148 172 L190 178 M252 172 L210 178" fill="none" stroke="${OUT}" stroke-width="6" stroke-linecap="round"/>`;
      mouth = `<path d="M178 246 Q204 256 226 238" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`; break;
    default:
      brows = `<path d="M148 168 Q168 162 188 168 M212 168 Q232 162 252 168" fill="none" stroke="${OUT}" stroke-width="4.5" stroke-linecap="round"/>`;
      mouth = `<path d="M184 248 Q200 254 216 248" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>`;
  }
  return brows + eyes + mouth;
}

export function charSVG({ mood = 'neutral', pose = 'idle', t = 0, outfit = 'eng', look = 0 }) {
  const P = POSES[pose] || POSES.idle;
  const eng = outfit === 'eng';
  const A = eng
    ? { coat: '#27456e', shade: '#1a3050', light: '#3a6296', hat: '#f4a81c', hatShade: '#c27a08', hatLight: '#ffd36a' }
    : { coat: '#2f8a78', shade: '#1f5f52', light: '#46ab97', cap: '#6b4a2f', capShade: '#4a3220' };
  const bob = Math.sin(t * 4.4) * 3, sway = Math.sin(t * 2.2) * 4;
  const squash = 1 + Math.sin(t * 4.4) * 0.012;
  const l = arm('L', P.L[0], P.L[1], t, 0), r = arm('R', P.R[0], P.R[1], t, 1.7);
  l.sx = 158; r.sx = 242; // shoulders sit closer on the egg body
  const L2 = arm('L', P.L[0], P.L[1], t, 0), R2 = arm('R', P.R[0], P.R[1], t, 1.7);
  const shift = (a, sx) => { const d = sx - a.sx; a.sx = sx; a.ex += d; a.hx += d; };
  shift(L2, 158); shift(R2, 242);
  const limb = (a, col, w) => `<path d="M${a.sx} ${a.sy} L${a.ex} ${a.ey} L${a.hx} ${a.hy}" fill="none" stroke="${OUT}" stroke-width="${w + 9}" stroke-linecap="round" stroke-linejoin="round"/><path d="M${a.sx} ${a.sy} L${a.ex} ${a.ey} L${a.hx} ${a.hy}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const hand = a => `<circle cx="${a.hx}" cy="${a.hy}" r="16" fill="#fff" stroke="${OUT}" stroke-width="5.5"/>`;
  const clip = P.prop ? `<g transform="translate(${R2.hx - 30} ${R2.hy - 66}) rotate(-8)"><rect width="64" height="84" rx="7" fill="#8a5a2b" stroke="${OUT}" stroke-width="5"/><rect x="8" y="16" width="48" height="62" fill="#f6f1e1"/><path d="M16 32h32M16 44h32M16 56h22" stroke="#555" stroke-width="3"/><rect x="20" y="4" width="24" height="12" rx="3" fill="#aaa" stroke="${OUT}" stroke-width="3"/></g>` : '';
  const seed = Math.floor(t * 8) % 5;
  // egg body + costume
  const body = `
    <path d="M165 318 Q200 300 235 318 C292 346 304 470 272 548 Q200 590 128 548 C96 470 108 346 165 318Z" fill="${A.coat}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M240 320 C296 350 304 470 272 548 Q250 566 226 572 C262 480 262 380 240 320Z" fill="${A.shade}" opacity=".75"/>
    <path d="M150 340 C124 400 120 480 140 540 C124 480 128 400 150 340Z" fill="${A.light}" opacity=".5"/>
    ${eng ? `
    <path d="M172 316 L200 396 L228 316 Z" fill="#f2efe6" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M194 380 L206 380 L212 480 L200 494 L188 480Z" fill="#c0392b" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M200 396 V560" stroke="${OUT}" stroke-width="3.5" opacity=".55"/>
    <circle cx="186" cy="430" r="5.5" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/><circle cx="186" cy="478" r="5.5" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/><circle cx="186" cy="526" r="5.5" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/>
    <rect x="228" y="438" width="38" height="34" rx="5" fill="${A.light}" stroke="${OUT}" stroke-width="4"/><path d="M236 438 V424 M246 438 V420" stroke="#d8323a" stroke-width="5" stroke-linecap="round"/>
    <circle cx="150" cy="420" r="13" fill="#f2efe6" stroke="${OUT}" stroke-width="4"/><path d="M144 420 L150 413 L156 420 L150 427Z" fill="#d8323a"/>` : `
    <path d="M178 322 Q200 344 222 322 L216 350 Q200 360 184 350Z" fill="#c0392b" stroke="${OUT}" stroke-width="4"/>
    <path d="M168 322 C158 420 164 500 170 566 M232 322 C242 420 236 500 230 566" fill="none" stroke="#1b1b1b" stroke-width="12" stroke-linecap="round" opacity=".9"/>
    <circle cx="170" cy="470" r="6" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/><circle cx="230" cy="470" r="6" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/>
    <rect x="124" y="470" width="42" height="40" rx="6" fill="${A.light}" stroke="${OUT}" stroke-width="4"/>`}`;
  const hat = eng ? `
    <path d="M106 160 Q104 52 200 48 Q296 52 294 160 Z" fill="${A.hat}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 52 Q290 62 294 160 L252 160 Q252 96 214 52Z" fill="${A.hatShade}" opacity=".7"/>
    <path d="M128 140 Q130 84 176 66 Q150 96 150 140Z" fill="${A.hatLight}" opacity=".75"/>
    <path d="M188 52 V158 M212 52 V158" stroke="${A.hatShade}" stroke-width="6" opacity=".8"/>
    <path d="M92 160 H308 Q318 160 308 176 H92 Q82 160 92 160Z" fill="${A.hat}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <circle cx="200" cy="112" r="14" fill="#fff6d0" stroke="${OUT}" stroke-width="4"/>` : `
    <path d="M104 152 Q108 66 206 62 Q300 66 298 152 Q252 118 200 118 Q150 118 104 152Z" fill="${A.cap}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M230 66 Q298 76 298 152 L262 134 Q262 90 230 66Z" fill="${A.capShade}" opacity=".7"/>
    <path d="M96 156 Q150 128 214 150 L214 168 Q150 150 96 172Z" fill="${A.cap}" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>`;
  const glasses = eng ? `<g fill="rgba(190,225,255,.28)" stroke="${OUT}" stroke-width="5"><circle cx="164" cy="204" r="29"/><circle cx="236" cy="204" r="29"/><path d="M193 202 H207" fill="none"/></g>` : '';
  const lx = look * 6;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 800" width="100%" height="100%" style="overflow:visible">
  <defs>
    <clipPath id="hc"><ellipse cx="200" cy="196" rx="100" ry="94"/></clipPath>
    <filter id="ink" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed="${seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5.5"/></filter>
  </defs>
  <ellipse cx="200" cy="780" rx="115" ry="15" fill="rgba(0,0,0,.3)"/>
  <g filter="url(#ink)"><g transform="translate(${sway} 0)">
    <path d="M176 556 Q168 650 ${164 + sway * -0.3} 764 M224 556 Q232 650 ${236 + sway * -0.3} 764" fill="none" stroke="${OUT}" stroke-width="12" stroke-linecap="round"/>
    <path d="M150 766 Q170 744 196 764 Q202 780 146 780Z M204 764 Q228 744 252 766 Q258 780 204 780Z" fill="#1b1b1b" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <g transform="translate(0 ${bob}) translate(200 560) scale(1 ${squash}) translate(-200 -560)">
      ${limb(L2, A.coat, 22)}
      ${body}
      ${limb(R2, A.coat, 22)}
      ${hand(L2)}${clip}${hand(R2)}
      <g transform="translate(${lx} 0) rotate(${Math.sin(t * 1.7) * 2} 200 290)">
        <circle cx="106" cy="206" r="15" fill="#fff" stroke="${OUT}" stroke-width="5"/><circle cx="294" cy="206" r="15" fill="#fff" stroke="${OUT}" stroke-width="5"/>
        <ellipse cx="200" cy="196" rx="100" ry="94" fill="#fff" stroke="${OUT}" stroke-width="7"/>
        <g clip-path="url(#hc)"><path fill="rgba(70,60,110,.14)" fill-rule="evenodd" d="M0 0H400V400H0Z M192 196 a88 94 0 1 0 0.1 0Z"/><ellipse cx="200" cy="150" rx="104" ry="36" fill="rgba(60,40,60,.17)"/></g>
        <ellipse cx="200" cy="196" rx="100" ry="94" fill="none" stroke="${OUT}" stroke-width="7"/>
        ${eng ? '' : '<path d="M112 176 Q108 232 124 250 Q112 214 136 186Z" fill="#5b3a29" stroke="#1b1b1b" stroke-width="4"/>'}
        ${hat}
        ${glasses}
        ${face(mood, t)}
      </g>
    </g>
  </g></g></svg>`;
}
