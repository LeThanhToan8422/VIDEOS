// Data-driven character rig: drawCharacter(CAST.x, { expr, pose, facing, talk, prop, walk, t })
import { OUT, faceSVG } from './expressions.js';

const deg = Math.PI / 180;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

function shade(hex, k) { // k<0 darken, k>0 lighten
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  const f = c => Math.round(clamp(k < 0 ? c * (1 + k) : c + (255 - c) * k, 0, 255));
  return '#' + [f(r), f(g), f(b)].map(v => v.toString(16).padStart(2, '0')).join('');
}

// ---- poses: arm angles [upper, fore] measured from "hanging straight down"; fore can be negative (folds back toward body)
export const POSES = {
  idle:     { L: [8, 6],     R: [8, 6] },
  point:    { L: [8, 6],     R: [98, 96] },
  shrug:    { L: [55, 20],   R: [55, 20] },
  up:       { L: [150, 165], R: [150, 165] },
  shock:    { L: [125, 150], R: [125, 150] },
  clip:     { L: [14, 8],    R: [35, 125] },
  thumb:    { L: [10, 6],    R: [70, 175] },
  window:   { L: [10, 6],    R: [95, 60] },
  hips:     { L: [38, -52],  R: [38, -52] },
  crossed:  { L: [24, -118], R: [24, -118] },
  wave:     { L: [10, 6],    R: [150, 120], waveR: true },
  facepalm: { L: [10, 6],    R: [40, 165] },
  think:    { L: [12, -112], R: [34, 158] },
  cheer:    { L: [160, 170], R: [160, 170] },
  handshake:{ L: [8, 6],     R: [72, 84] },
  sit:      { L: [20, -70],  R: [20, -70] },
  run:      { L: [40, -70],  R: [40, -70] },
  slump:    { L: [4, 2],     R: [4, 2], lean: 6 },
};

function arm(side, upper, fore, t, phase, wave) {
  const sx = side === 'L' ? 158 : 242, sy = 352, s = side === 'L' ? -1 : 1;
  const wob = Math.sin(t * 2.6 + phase) * 3 + (wave ? Math.sin(t * 9) * 16 : 0);
  const a1 = (upper + wob * 0.5) * deg, a2 = (fore + wob * 1.5) * deg;
  const ex = sx + s * 82 * Math.sin(a1), ey = sy + 82 * Math.cos(a1);
  return { sx, sy, ex, ey, hx: ex + s * 74 * Math.sin(a2), hy: ey + 74 * Math.cos(a2) };
}

// ---- hats (hx = horizontal shift for 3/4 view)
const HATS = {
  hardhat: c => `
    <path d="M106 160 Q104 52 200 48 Q296 52 294 160 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 52 Q290 62 294 160 L252 160 Q252 96 214 52Z" fill="${shade(c, -0.25)}" opacity=".7"/>
    <path d="M128 140 Q130 84 176 66 Q150 96 150 140Z" fill="${shade(c, 0.4)}" opacity=".75"/>
    <path d="M188 52 V158 M212 52 V158" stroke="${shade(c, -0.25)}" stroke-width="6" opacity=".8"/>
    <path d="M92 160 H308 Q318 160 308 176 H92 Q82 160 92 160Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <circle cx="200" cy="112" r="14" fill="#fff6d0" stroke="${OUT}" stroke-width="4"/>`,
  flatcap: c => `
    <path d="M104 152 Q108 66 206 62 Q300 66 298 152 Q252 118 200 118 Q150 118 104 152Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M230 66 Q298 76 298 152 L262 134 Q262 90 230 66Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M96 156 Q150 128 214 150 L214 168 Q150 150 96 172Z" fill="${c}" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M150 74 V120 M178 66 V116 M206 62 V116 M234 66 V118 M262 76 V124" stroke="${shade(c, 0.3)}" stroke-width="4" opacity=".5"/>`,
  bowler: c => `
    <path d="M118 150 Q116 40 200 38 Q284 40 282 150 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M222 42 Q282 52 282 150 L246 150 Q250 90 222 42Z" fill="#000" opacity=".4"/>
    <path d="M136 120 Q138 70 176 56 Q158 90 158 122Z" fill="#fff" opacity=".22"/>
    <path d="M88 152 Q200 126 312 152 Q324 164 310 172 Q200 156 90 172 Q76 164 88 152Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M118 140 Q200 124 282 140 L282 150 Q200 134 118 150Z" fill="#111" opacity=".55"/>`,
  captain: c => `
    <path d="M100 150 Q96 70 200 62 Q304 70 300 150 Q250 128 200 128 Q150 128 100 150Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M96 150 Q200 120 304 150 L300 176 Q200 150 100 176Z" fill="#14172b" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M100 160 Q200 136 300 160" fill="none" stroke="#d9b44a" stroke-width="5"/>
    <path d="M176 142 q24 -26 48 0 q-24 14 -48 0Z" fill="#d9b44a" stroke="${OUT}" stroke-width="3.5"/><circle cx="200" cy="138" r="7" fill="#fff6d0" stroke="${OUT}" stroke-width="3"/>`,
  tophat: c => `
    <path d="M128 150 L136 14 Q200 4 264 14 L272 150 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M132 124 H268 V146 H132Z" fill="#8a2b2b"/>
    <path d="M96 152 Q200 138 304 152 Q316 164 302 172 Q200 160 98 172 Q84 164 96 152Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>`,
  // --- series "Các trận đánh lịch sử": mũ trụ tướng Đại Việt (lông đỏ), mũ lông Mông Cổ ---
  vhelm: c => `
    <path d="M104 152 Q98 74 200 58 Q302 74 296 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 60 Q292 76 296 152 L256 152 Q256 100 214 60Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M126 134 Q130 88 172 72 Q150 104 150 134Z" fill="${shade(c, 0.4)}" opacity=".7"/>
    <path d="M200 58 V150" stroke="${shade(c, -0.4)}" stroke-width="5"/>
    <path d="M200 60 L190 4 Q202 22 206 -6 Q214 22 226 8 Q212 38 210 62Z" fill="#c8312b" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M98 140 H302 V164 H98Z" fill="${shade(c, 0.08)}" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="200" cy="152" r="11" fill="#c8312b" stroke="${OUT}" stroke-width="4"/>
    <path d="M100 164 Q88 204 108 222 L122 192Z M300 164 Q312 204 292 222 L278 192Z" fill="${shade(c, -0.18)}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  mongol: c => `
    <path d="M118 152 Q126 74 200 22 Q274 74 282 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 28 Q276 78 282 152 L246 152 Q250 92 214 28Z" fill="${shade(c, -0.3)}" opacity=".65"/>
    <circle cx="200" cy="20" r="10" fill="#c8312b" stroke="${OUT}" stroke-width="4"/>
    <path d="M206 16 Q236 -8 258 4 Q238 10 216 24Z" fill="#e9e4d4" stroke="${OUT}" stroke-width="3.5"/>
    <path d="M100 138 Q200 114 300 138 Q314 166 300 180 Q200 158 100 180 Q86 166 100 138Z" fill="#f1ecdf" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M112 156 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0" fill="none" stroke="#b9ae92" stroke-width="4" stroke-linecap="round"/>`,
  hanhelm: c => `
    <path d="M110 152 Q112 70 200 52 Q288 70 290 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M212 54 Q284 72 290 152 L254 152 Q254 100 212 54Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M200 52 V150 M150 70 Q146 110 150 150 M250 70 Q254 110 250 150" stroke="${shade(c, -0.35)}" stroke-width="4.5" fill="none"/>
    <path d="M200 54 L192 8 L208 8Z" fill="#d8b45e" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M200 20 q-30 18 -26 50 M200 20 q30 18 26 50" fill="none" stroke="#c8312b" stroke-width="7" stroke-linecap="round"/>
    <path d="M100 140 H300 V162 H100Z" fill="#d8b45e" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M102 162 Q90 206 112 226 L124 192Z M298 162 Q310 206 288 226 L276 192Z" fill="${shade(c, -0.1)}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  // --- Ung Châu 1075: mũ quan văn nhà Tống (mũ phốc đầu, hai cánh ngang) ---
  quanmu: c => `
    <path d="M122 156 Q120 80 200 66 Q280 80 278 156 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 68 Q274 82 278 156 L246 156 Q248 104 214 68Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M122 142 H278 V160 H122Z" fill="${shade(c, 0.12)}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M122 146 H20 Q10 146 10 154 Q10 162 20 162 H122Z M278 146 H380 Q390 146 390 154 Q390 162 380 162 H278Z" fill="${c}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="200" cy="108" r="9" fill="#d8b45e" stroke="${OUT}" stroke-width="3.5"/>`,
  // --- Hai Bà Trưng 40: khăn trán vàng cài hai lông chim (mô-típ Đông Sơn), tóc búi cao ---
  lacband: c => `
    <path d="M150 112 Q150 56 200 46 Q250 56 250 112 Q226 90 200 90 Q174 90 150 112Z" fill="#14100e" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="200" cy="38" r="26" fill="#14100e" stroke="${OUT}" stroke-width="6"/>
    <path d="M104 148 Q106 112 200 104 Q294 112 296 148 L296 166 Q200 138 104 166Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M122 140 Q200 122 278 140" fill="none" stroke="${shade(c, -0.35)}" stroke-width="4"/>
    <circle cx="200" cy="140" r="11" fill="#c8312b" stroke="${OUT}" stroke-width="4"/>
    <path d="M200 104 Q168 40 128 -4 Q150 36 176 64 Q158 36 150 6 Q176 34 192 90Z M200 104 Q232 40 272 -4 Q250 36 224 64 Q242 36 250 6 Q224 34 208 90Z" fill="#2f8f7a" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M100 148 Q94 198 108 232 Q104 190 128 168Z M300 148 Q306 198 292 232 Q296 190 272 168Z" fill="#14100e" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>`,
  // --- Điện Biên Phủ 1954: mũ cối bộ đội (xanh, sao vàng-đỏ) và mũ kê-pi sĩ quan Pháp (be, dây vàng) ---
  muccoi: c => `
    <path d="M112 150 Q108 68 200 54 Q292 68 288 150 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 56 Q286 72 288 150 L252 150 Q254 100 214 56Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M200 54 V148" stroke="${shade(c, -0.35)}" stroke-width="4.5"/>
    <path d="M86 150 Q200 128 314 150 Q326 166 310 176 Q200 156 90 176 Q74 166 86 150Z" fill="${shade(c, 0.1)}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M200 84 l7 15 l17 2 l-13 11 l4 17 l-15 -9 l-15 9 l4 -17 l-13 -11 l17 -2Z" fill="#f2c14e" stroke="${OUT}" stroke-width="4" stroke-linejoin="round" transform="translate(0 -8) scale(1 1)"/>
    <path d="M200 96 l4 9 l10 1 l-7 6 l2 10 l-9 -5 l-9 5 l2 -10 l-7 -6 l10 -1Z" fill="#c8312b" transform="translate(0 -4)"/>`,
  kepi: c => `
    <path d="M118 152 Q116 92 140 82 L270 76 Q286 96 282 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M132 84 Q200 66 272 78 L276 92 Q200 80 128 98Z" fill="${shade(c, 0.18)}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M116 136 H284 V158 H116Z" fill="#8a1f26" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M118 144 H282 M118 152 H282" stroke="#f2c14e" stroke-width="4"/>
    <path d="M200 100 l5 10 l11 1 l-8 7 l2 11 l-10 -6 l-10 6 l2 -11 l-8 -7 l11 -1Z" fill="#f2c14e" stroke="${OUT}" stroke-width="3.5" stroke-linejoin="round"/>
    <path d="M112 158 Q200 148 288 158 Q300 176 280 182 Q200 168 120 182 Q100 176 112 158Z" fill="#2a2018" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  // --- Rạch Gầm – Xoài Mút 1785: khăn đỏ quấn đầu của tướng Tây Sơn (nút buộc và đuôi khăn), mũ nhọn nhiều tầng của tướng Xiêm ---
  khando: c => `
    <path d="M108 152 Q104 84 200 66 Q296 84 292 152 Q200 128 108 152Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M122 130 Q200 100 278 130 M118 112 Q200 82 282 112" fill="none" stroke="${shade(c, -0.35)}" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M214 68 Q288 86 292 152 L254 146 Q256 100 214 68Z" fill="${shade(c, -0.3)}" opacity=".6"/>
    <path d="M104 144 Q200 120 296 144 L296 164 Q200 140 104 164Z" fill="#e8c25a" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="250" cy="110" r="17" fill="${c}" stroke="${OUT}" stroke-width="5"/>
    <path d="M258 122 Q300 140 318 204 Q290 168 262 148Z M248 124 Q268 172 250 224 Q240 170 240 130Z" fill="${c}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  siamhat: c => `
    <path d="M126 152 Q130 100 200 90 Q270 100 274 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M142 112 Q200 92 258 112 L252 124 Q200 106 148 124Z" fill="${shade(c, 0.2)}" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M156 92 Q200 74 244 92 L236 106 Q200 90 164 106Z" fill="${c}" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M174 76 Q200 62 226 76 L216 90 Q200 78 184 90Z" fill="${shade(c, 0.2)}" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M186 66 L200 -8 L214 66Z" fill="${c}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M200 -8 V66" stroke="${shade(c, -0.35)}" stroke-width="3"/>
    <path d="M214 90 Q270 100 274 152 L246 152 Q244 116 214 90Z" fill="${shade(c, -0.3)}" opacity=".6"/>
    <path d="M118 144 H282 V164 H118Z" fill="#7a2a3a" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="200" cy="154" r="9" fill="#f2c14e" stroke="${OUT}" stroke-width="4"/>
    <path d="M118 164 Q108 202 122 222 L134 190Z M282 164 Q292 202 278 222 L266 190Z" fill="#7a2a3a" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  // --- Cầu Giấy 1873: kê-pi sĩ quan hải quân Pháp thế kỷ 19 (xanh thẫm, dải vàng, vành trước) ---
  kepi73: c => `
    <path d="M112 150 Q108 84 200 70 Q292 84 288 150 Q244 132 200 132 Q156 132 112 150Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 72 Q286 88 288 150 L256 140 Q256 100 214 72Z" fill="${shade(c, -0.3)}" opacity=".7"/>
    <path d="M110 140 Q200 120 290 140 L290 158 Q200 140 110 158Z" fill="${shade(c, -0.15)}" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M112 146 Q200 128 288 146" fill="none" stroke="#e8c25a" stroke-width="5"/>
    <path d="M104 156 Q150 134 214 154 L214 170 Q150 152 104 172Z" fill="#14172b" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M178 112 q22 -22 44 0 q-22 12 -44 0Z" fill="#e8c25a" stroke="${OUT}" stroke-width="3.5"/><circle cx="200" cy="108" r="6" fill="#fff6d0" stroke="${OUT}" stroke-width="3"/>`,
  // --- triều Nguyễn: khăn đóng (khăn xếp) của quan, nhiều nếp, có dải thắt ---
  khanxep: c => `
    <path d="M124 156 Q112 96 150 60 Q200 36 250 60 Q288 96 276 156 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 46 Q276 70 276 156 L246 156 Q250 96 214 46Z" fill="${shade(c, -0.3)}" opacity=".65"/>
    <path d="M136 120 Q168 90 200 98 Q232 90 264 120 M146 94 Q200 66 254 94" fill="none" stroke="${shade(c, -0.4)}" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M122 140 H278 V162 H122Z" fill="${shade(c, 0.1)}" stroke="${OUT}" stroke-width="5.5" stroke-linejoin="round"/>
    <path d="M180 140 V162 M220 140 V162" stroke="${OUT}" stroke-width="3" opacity=".5"/>`,
  // --- Ngọc Hồi – Đống Đa 1789: mũ hoàng đế Quang Trung (mũ trụ viền vàng, cánh chuồn hai bên, ngọc giữa trán); mũ quan võ nhà Thanh (chỏm tròn, vành hất, tua đỏ) ---
  tayson: c => `
    <path d="M110 152 Q106 74 200 56 Q294 74 290 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M214 58 Q286 76 290 152 L254 152 Q254 100 214 58Z" fill="${shade(c, -0.3)}" opacity=".65"/>
    <path d="M126 130 Q130 86 172 70 Q150 102 150 130Z" fill="${shade(c, 0.35)}" opacity=".6"/>
    <path d="M200 56 V148 M154 70 Q150 108 154 148 M246 70 Q250 108 246 148" stroke="#e8c25a" stroke-width="5" fill="none"/>
    <circle cx="200" cy="48" r="11" fill="#e8c25a" stroke="${OUT}" stroke-width="4"/>
    <path d="M98 140 H302 V164 H98Z" fill="#e8c25a" stroke="${OUT}" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="200" cy="152" r="12" fill="#fff6d0" stroke="${OUT}" stroke-width="4"/>
    <path d="M98 146 Q40 140 18 112 Q54 120 106 130Z M302 146 Q360 140 382 112 Q346 120 294 130Z" fill="#e8c25a" stroke="${OUT}" stroke-width="5" stroke-linejoin="round"/>`,
  qinghat: c => `
    <path d="M128 152 Q130 84 200 74 Q270 84 272 152 Z" fill="${c}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M212 76 Q268 88 272 152 L244 152 Q246 108 212 76Z" fill="${shade(c, -0.3)}" opacity=".65"/>
    <path d="M86 156 Q100 120 200 114 Q300 120 314 156 Q300 168 200 160 Q100 168 86 156Z" fill="#17171f" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M200 74 Q196 58 200 46" stroke="${OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <circle cx="200" cy="42" r="10" fill="#d8b45e" stroke="${OUT}" stroke-width="4"/>
    <path d="M200 74 L168 124 M200 74 L232 124 M200 74 L200 128 M200 74 L184 128 M200 74 L216 128" stroke="#c8312b" stroke-width="5" stroke-linecap="round"/>`,
  none: () => '',
};

// ---- outfits: drawn on the egg body
function outfit(type, o, w) {
  const coat = o.coat, ac = o.accent, dk = shade(coat, -0.3), lt = shade(coat, 0.22);
  const B = { workcoat: `
    <path d="M172 316 L200 396 L228 316 Z" fill="#f2efe6" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M194 380 L206 380 L212 480 L200 494 L188 480Z" fill="${ac}" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M200 396 V560" stroke="${OUT}" stroke-width="3.5" opacity=".55"/>
    ${[430, 478, 526].map(y => `<circle cx="186" cy="${y}" r="5.5" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/>`).join('')}
    <rect x="228" y="438" width="38" height="34" rx="5" fill="${lt}" stroke="${OUT}" stroke-width="4"/><path d="M236 438 V424 M246 438 V420" stroke="#d8323a" stroke-width="5" stroke-linecap="round"/>
    <circle cx="150" cy="420" r="13" fill="#f2efe6" stroke="${OUT}" stroke-width="4"/><path d="M144 420 L150 413 L156 420 L150 427Z" fill="#d8323a"/>`,
    suspenders: `
    <path d="M178 322 Q200 344 222 322 L216 350 Q200 360 184 350Z" fill="${ac}" stroke="${OUT}" stroke-width="4"/>
    <path d="M168 322 C158 420 164 500 170 566 M232 322 C242 420 236 500 230 566" fill="none" stroke="${OUT}" stroke-width="12" stroke-linecap="round" opacity=".92"/>
    ${[470].map(y => `<circle cx="170" cy="${y}" r="6" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/><circle cx="230" cy="${y}" r="6" fill="#d9c27a" stroke="${OUT}" stroke-width="2.5"/>`).join('')}
    <rect x="124" y="470" width="42" height="40" rx="6" fill="${lt}" stroke="${OUT}" stroke-width="4"/>`,
    vest: `
    <path d="M168 318 L200 410 L232 318 Q200 338 168 318Z" fill="#f2efe6" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M196 340 L204 340 L208 392 L200 402 L192 392Z" fill="${ac}" stroke="${OUT}" stroke-width="3.5"/>
    <path d="M168 318 L200 540 L232 318" fill="none" stroke="${dk}" stroke-width="5"/>
    ${[430, 470, 510].map(y => `<circle cx="214" cy="${y}" r="6" fill="#fff6d0" stroke="${OUT}" stroke-width="3"/>`).join('')}
    <path d="M236 420 Q250 470 214 480" fill="none" stroke="#e8d27a" stroke-width="4.5"/><circle cx="238" cy="418" r="5" fill="#e8d27a" stroke="${OUT}" stroke-width="2.5"/>`,
    uniform: `
    <path d="M176 318 L200 380 L224 318Z" fill="#f2efe6" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M200 380 V562" stroke="${OUT}" stroke-width="3.5" opacity=".55"/>
    ${[420, 460, 500, 540].map(y => `<circle cx="186" cy="${y}" r="5.5" fill="${ac}" stroke="${OUT}" stroke-width="2.5"/><circle cx="214" cy="${y}" r="5.5" fill="${ac}" stroke="${OUT}" stroke-width="2.5"/>`).join('')}
    <path d="M150 336 q22 -16 42 -10 v16 q-22 -6 -42 10Z M250 336 q-22 -16 -42 -10 v16 q22 -6 42 10Z" fill="${ac}" stroke="${OUT}" stroke-width="3"/>
    <path d="M232 430 h32 v10 h-32Z M236 444 h24 v8 h-24Z" fill="${ac}" opacity=".9"/>`,
    armor: `
    <path d="M166 324 Q200 350 234 324 L228 364 Q200 378 172 364Z" fill="${ac}" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M146 342 Q200 330 254 342 L262 388 Q200 404 138 388Z" fill="${dk}" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    <path d="M162 380 Q200 398 238 380 L234 474 Q200 492 166 474Z" fill="${lt}" stroke="${OUT}" stroke-width="4.5" stroke-linejoin="round"/>
    ${[404, 428, 452].map((y, i) => [0, 1, 2].map(k => `<path d="M${176 + k * 22 - (i % 2) * 10} ${y} q11 14 22 0" fill="none" stroke="${dk}" stroke-width="3.5" stroke-linecap="round"/>`).join('')).join('')}
    <circle cx="200" cy="392" r="12" fill="${ac}" stroke="${OUT}" stroke-width="4"/><path d="M200 384 V400 M192 392 H208" stroke="${OUT}" stroke-width="3"/>
    <rect x="140" y="486" width="120" height="22" rx="6" fill="${ac}" stroke="${OUT}" stroke-width="4.5"/><circle cx="200" cy="497" r="10" fill="#fff6d0" stroke="${OUT}" stroke-width="3.5"/>
    <path d="M152 510 L146 560 L176 566 L180 510Z M184 510 L184 568 L216 568 L216 510Z M220 510 L224 566 L254 560 L248 510Z" fill="${dk}" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>` };
  return B[type] || B.workcoat;
}

function eggPath(w, belly) {
  const R = x => 200 + (x - 200) * w;
  return `M165 318 Q200 300 235 318 C${R(292)} 346 ${R(304) + belly} 470 ${R(272) + belly * 0.4} 548 Q200 592 ${400 - R(272) - belly * 0.4} 548 C${400 - R(304) - belly} 470 ${400 - R(292)} 346 165 318Z`;
}

const FEATURES = {
  glasses: { round: (cx, dx) => `<g fill="rgba(190,225,255,.28)" stroke="${OUT}" stroke-width="5"><circle cx="${cx - dx}" cy="202" r="29"/><circle cx="${cx + dx}" cy="202" r="29"/><path d="M${cx - dx + 29} 200 H${cx + dx - 29}" fill="none"/></g>` },
};

let uidN = 0;
export function drawCharacter(def, S = {}) {
  const { view = 'full', t = 0, expr = 'neutral', pose = 'idle', facing = 0, talk = 0, prop = null, walk = null, look = 0, flip = false, sit = pose === 'sit', run = pose === 'run' } = S;
  const P = POSES[pose] || POSES.idle;
  const uid = 'c' + (uidN++ % 1000);
  const W = def.body?.width ?? 1, belly = def.body?.belly ?? 0;
  const bob = Math.sin(t * 4.4) * 3, sway = Math.sin(t * 2.2) * 4, squash = 1 + Math.sin(t * 4.4) * 0.012;
  const Lm = arm('L', P.L[0], P.L[1], t, 0, false), Rm = arm('R', P.R[0], P.R[1], t, 1.7, P.waveR);
  if (walk != null) { const ph = walk * Math.PI * 2; Lm.ex += Math.sin(ph) * 14; Lm.hx += Math.sin(ph) * 26; Rm.ex -= Math.sin(ph) * 14; Rm.hx -= Math.sin(ph) * 26; }
  const limb = (a, col, w) => `<path d="M${a.sx} ${a.sy} L${a.ex} ${a.ey} L${a.hx} ${a.hy}" fill="none" stroke="${OUT}" stroke-width="${w + 9}" stroke-linecap="round" stroke-linejoin="round"/><path d="M${a.sx} ${a.sy} L${a.ex} ${a.ey} L${a.hx} ${a.hy}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const hand = a => `<circle cx="${a.hx}" cy="${a.hy}" r="16" fill="#fff" stroke="${OUT}" stroke-width="5.5"/>`;
  const PROPS = {
    clipboard: `<g transform="translate(${Rm.hx - 30} ${Rm.hy - 66}) rotate(-8)"><rect width="64" height="84" rx="7" fill="#8a5a2b" stroke="${OUT}" stroke-width="5"/><rect x="8" y="16" width="48" height="62" fill="#f6f1e1"/><path d="M16 32h32M16 44h32M16 56h22" stroke="#555" stroke-width="3"/><rect x="20" y="4" width="24" height="12" rx="3" fill="#aaa" stroke="${OUT}" stroke-width="3"/></g>`,
    cane: `<path d="M${Rm.hx} ${Rm.hy - 6} L${Rm.hx + 8} 770" stroke="${OUT}" stroke-width="12" stroke-linecap="round"/><path d="M${Rm.hx} ${Rm.hy - 6} L${Rm.hx + 8} 770" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/>`,
    newspaper: `<g transform="translate(${Rm.hx - 56} ${Rm.hy - 70}) rotate(-4)"><rect width="112" height="130" fill="#f1e9d2" stroke="${OUT}" stroke-width="5"/><rect x="12" y="14" width="88" height="14" fill="#555"/><path d="M12 44h40M12 56h40M12 68h40M60 44h40M60 56h40M60 68h40M12 86h88M12 98h88" stroke="#888" stroke-width="3"/></g>`,
  };
  const hf = facing;
  // legs
  const ph = walk != null ? walk * Math.PI * 2 : 0, amp = run ? 1.7 : 1;
  const legX = (side) => 176 + (side === 'L' ? 0 : 48) + (walk != null ? Math.sin(ph + (side === 'L' ? 0 : Math.PI)) * 34 * amp : (side === 'L' ? -6 : 6)) + sway * -0.3;
  const lift = (side) => walk != null ? Math.max(0, Math.cos(ph + (side === 'L' ? 0 : Math.PI))) * 22 * amp : 0;
  const leg = (side) => { if (sit) { const hxp = side === 'L' ? 176 : 224, kx = hxp + 86, fx = kx + 4 + (side === 'L' ? 0 : 6);
    return `<path d="M${hxp} 612 L${kx} 620 L${fx} 760" fill="none" stroke="${def.leg || OUT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="M${fx - 14} ${762} Q${fx + 14} ${742} ${fx + 40} ${762} Q${fx + 44} ${776} ${fx - 14} ${776}Z" fill="#1b1b1b" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>`; }
    const hxp = side === 'L' ? 176 : 224, fx = legX(side), fy = 764 - lift(side), kx = (hxp + fx) / 2 + (side === 'L' ? -6 : 6), ky = 660 - lift(side) * 0.6;
    return `<path d="M${hxp} 556 Q${kx} ${ky} ${fx} ${fy}" fill="none" stroke="${def.leg || OUT}" stroke-width="12" stroke-linecap="round"/><path d="M${fx - 24 + hf * 10} ${fy + 2} Q${fx - 2 + hf * 14} ${fy - 20} ${fx + 24 + hf * 22} ${fy + 2} Q${fx + 28 + hf * 22} ${fy + 16} ${fx - 24 + hf * 10} ${fy + 16}Z" fill="#1b1b1b" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>`; };
  // head
  const farEar = Math.abs(hf) > 0.4 ? Math.sign(hf) : 0;
  const hat = HATS[def.hat?.type || 'none'](def.hat?.color || '#444');
  const hairTuft = !def.hat || def.hat.type === 'flatcap' ? (def.hair ? `<path d="M112 176 Q108 232 124 250 Q112 214 136 186Z" fill="${def.hair}" stroke="${OUT}" stroke-width="4"/>` : '') : (def.hair && def.hat.type !== 'hardhat' ? `<path d="M110 168 Q104 214 118 232 Q112 196 134 176Z M290 168 Q296 214 282 232 Q288 196 266 176Z" fill="${def.hair}" stroke="${OUT}" stroke-width="4"/>` : '');
  const cx = 200 + hf * 34, dx = 33 * (1 - 0.28 * Math.abs(hf));
  const glasses = def.glasses ? FEATURES.glasses[def.glasses](cx, dx) : '';
  const must = def.mustache ? `<path d="M${cx - 34 + hf * 4} 236 Q${cx - 18} 224 ${cx + hf * 4} 238 Q${cx + 18} 224 ${cx + 34 + hf * 4} 236 Q${cx + 20} 250 ${cx + hf * 4} 242 Q${cx - 20} 250 ${cx - 34 + hf * 4} 236Z" fill="${def.mustache}" stroke="${OUT}" stroke-width="4" stroke-linejoin="round"/>` : '';
  const seed = Math.floor(t * 8) % 5, fx = look * 6;
  const tf = hf === 0 ? '' : `translate(${hf * 8} 0) scale(${1 - 0.1 * Math.abs(hf)} 1)`;
  const bodyT = hf === 0 ? '' : `translate(200 0) scale(${1 - 0.14 * Math.abs(hf)} 1) translate(-200 0) translate(${hf * 10} 0)`;
  const outfitS = outfit(def.outfit.type, def.outfit, W);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${view === 'head' ? '70 24 260 290' : '0 0 400 800'}" width="100%" height="100%" style="overflow:visible">
  <defs><clipPath id="hc${uid}"><ellipse cx="200" cy="196" rx="100" ry="94"/></clipPath>
  <filter id="ink${uid}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed="${seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5.5"/></filter></defs>
  <g transform="${flip ? 'translate(400 0) scale(-1 1)' : ''}">
  <ellipse cx="200" cy="780" rx="${115 * W}" ry="15" fill="rgba(0,0,0,.3)"/>
  <g filter="url(#ink${uid})"><g transform="translate(${sway} 0)">
    ${leg('L')}${leg('R')}
    <g transform="translate(0 ${bob + (sit ? 56 : 0)}) rotate(${(P.lean || 0) + (run ? 9 : 0)} 200 560) translate(200 560) scale(1 ${squash}) translate(-200 -560)">
      ${limb(Lm, def.outfit.coat, 22)}
      <g transform="${bodyT}">
        <path d="${eggPath(W, belly)}" fill="${def.outfit.coat}" stroke="${OUT}" stroke-width="6.5" stroke-linejoin="round"/>
        <path d="M240 320 C${200 + 96 * W} 350 ${200 + 104 * W + belly} 470 ${200 + 72 * W} 548 Q250 566 226 572 C262 480 262 380 240 320Z" fill="${shade(def.outfit.coat, -0.3)}" opacity=".7"/>
        <path d="M150 340 C124 400 120 480 140 540 C124 480 128 400 150 340Z" fill="${shade(def.outfit.coat, 0.22)}" opacity=".5"/>
        <g transform="translate(${hf * 22} 0)">${outfitS}</g>
      </g>
      ${limb(Rm, def.outfit.coat, 22)}
      ${hand(Lm)}${prop && PROPS[prop] ? PROPS[prop] : ''}${hand(Rm)}
      <g transform="translate(${fx} 0) rotate(${Math.sin(t * 1.7) * 2 + hf * 4} 200 290)">
        ${farEar >= 0 ? `<circle cx="106" cy="206" r="15" fill="#fff" stroke="${OUT}" stroke-width="5"/>` : ''}${farEar <= 0 ? `<circle cx="294" cy="206" r="15" fill="#fff" stroke="${OUT}" stroke-width="5"/>` : ''}
        <ellipse cx="200" cy="196" rx="100" ry="94" fill="#fff" stroke="${OUT}" stroke-width="7"/>
        <g clip-path="url(#hc${uid})"><path fill="rgba(70,60,110,.14)" fill-rule="evenodd" d="M0 0H400V400H0Z M192 196 a88 94 0 1 0 0.1 0Z"/><ellipse cx="200" cy="150" rx="104" ry="36" fill="rgba(60,40,60,.17)"/></g>
        <ellipse cx="200" cy="196" rx="100" ry="94" fill="none" stroke="${OUT}" stroke-width="7"/>
        ${hairTuft}
        <g transform="translate(${hf * 28} ${Math.abs(hf) * 4}) rotate(${hf * 5} 200 150)">${hat}</g>
        ${glasses}${must}
        ${faceSVG(expr, { t, talk, facing: hf })}
      </g>
    </g>
  </g></g></g></svg>`;
}
