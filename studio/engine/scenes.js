// Scene components for the 2D motion-graphics engine.
// Each component: (ctx, params) => SVG string in stage coordinates (1080 x 1000).
// ctx: { t, lt, d, u, step, n, at(i) -> seconds since beat i of this segment started (-1 if not yet) }
import { C, T, P, R, G, ic, ICON, arrow, clamp, lerp, eo3, eio, eob, prog, fmt, fmtD, FONT, wrap } from './lib.js';

const pop = (s, d = 0.45) => (s < 0 ? 0 : eob(s / d));           // pop-in scale 0..1(+overshoot)
const fade = (s, d = 0.35) => (s < 0 ? 0 : clamp(s / d));
const fmtN = n => (Math.round(n * 10) / 10).toLocaleString('vi-VN');
const cardBox = (x, y, w, h, col = C.panel, o = {}) => R(x + 6, y + 10, w, h, o.r ?? 26, 'rgba(0,0,0,.35)') + R(x, y, w, h, o.r ?? 26, col, { stroke: o.stroke || C.line, sw: o.sw || 4 });

export const SCENES = {
  // ---------------- bank hall with a counter monitor ----------------
  hall(c, p) {
    let s = R(0, 0, 1080, 1000, 0, '#102447');
    s += `<path d="M300 0 L520 0 L260 760 L40 760Z" fill="rgba(255,236,170,.07)"/><path d="M640 0 L860 0 L1040 760 L780 760Z" fill="rgba(255,236,170,.06)"/>`;
    for (const x of [60, 250, 760, 950]) s += R(x, 150, 70, 600, 10, '#e7dcc3', { stroke: C.ink, sw: 4 }) + R(x - 12, 130, 94, 30, 8, '#cdbf9f', { stroke: C.ink, sw: 4 }) + R(x + 44, 160, 22, 590, 6, 'rgba(0,0,0,.12)');
    s += R(300, 50, 480, 130, 24, C.gold, { stroke: C.ink, sw: 6 }) + ic('bank', 372, 118, 0.62, C.navy) + T(600, 136, p.sign || 'NGÂN HÀNG', { size: 54, fill: C.navy, weight: 900 });
    s += R(0, 740, 1080, 260, 0, '#1a3463'); for (let i = 0; i < 9; i++) s += `<path d="M${i * 150 - 40} 740 L${i * 180 - 160} 1000" stroke="rgba(255,255,255,.06)" stroke-width="4"/>`;
    s += R(120, 560, 840, 200, 26, '#2b4f8f', { stroke: C.ink, sw: 5 }) + R(100, 530, 880, 44, 14, C.gold, { stroke: C.ink, sw: 5 });
    // monitor
    s += R(360, 330, 360, 210, 18, '#0b1226', { stroke: C.ink, sw: 6 }) + R(520, 540, 40, 30, 4, '#0b1226');
    let cur = null; for (const it of p.items || []) if (c.at(it.at) >= 0 && (it.type === 'screen' || it.type === 'balance')) cur = it;
    if (cur) {
      const a = c.at(cur.at);
      s += R(372, 342, 336, 186, 10, '#14355e');
      if (cur.type === 'screen') s += T(540, 400, cur.text, { size: 34, fill: C.mint, weight: 900 }) + (cur.sub ? T(540, 452, cur.sub, { size: 26, fill: C.slate, weight: 700 }) : '') + (cur.check ? G(540, 495, ic('check', 0, 0, 0.5), { s: pop(a - 0.8) }) : '');
      if (cur.type === 'balance') { const v = lerp(0, cur.to, eio(prog(a, 0.1, 1.5))); s += T(540, 392, cur.label || 'GHI CÓ', { size: 28, fill: C.slate, weight: 800 }) + T(540, 455, '+' + fmt(v) + ' đ', { size: 36, fill: C.green, weight: 900 }) + T(540, 505, cur.sub || 'Tài khoản khách hàng', { size: 24, fill: C.slate, weight: 700 }); }
    }
    for (const it of p.items || []) if (it.type === 'uses' && c.at(it.at) >= 0) {
      const a = c.at(it.at);
      it.icons.forEach((nm, i) => { const k = pop(a - i * 0.25, 0.5); s += G(210 + i * 330, 215, ic(nm, 0, 0, 1.05), { s: k }) + (it.labels ? T(210 + i * 330, 305, it.labels[i], { size: 28, fill: C.ivory, stroke: C.ink, sw: 8, op: k }) : ''); });
    }
    if (p.stamp && c.at(p.stamp.at) >= 0) { const k = eob(c.at(p.stamp.at) / 0.35); s += G(540, 230, `<rect x="-230" y="-52" width="460" height="104" rx="14" fill="none" stroke="${C.green}" stroke-width="10"/>` + T(0, 20, p.stamp.text, { size: 64, fill: C.green, weight: 900 }), { s: 0.4 + 0.6 * k, rot: -8, op: clamp(k) }); }
    return s;
  },

  // ---------------- big question / statement with icon ----------------
  qbig(c, p) {
    let s = '';
    const a0 = c.at(0); const k = pop(a0, 0.6);
    s += `<circle cx="540" cy="360" r="${230 * k}" fill="${p.glow || C.gold}" opacity=".13"/>`;
    if (p.icon) s += G(540, 360 + Math.sin(c.lt * 2) * 8, ic(p.icon, 0, 0, 3.0, p.col), { s: k });
    if (p.qmarks) for (let i = 0; i < 5; i++) { const a = c.lt * 0.9 + i * 1.26, r = 250 + 20 * Math.sin(c.lt * 2 + i); s += T(540 + Math.cos(a) * r, 380 + Math.sin(a) * r * 0.72, '?', { size: 90 + i * 8, fill: C.gold, weight: 900, op: 0.9 * k }); }
    let y = 700; (p.lines || []).forEach((ln, i) => { const a = c.at(ln.at); if (a < 0) return; const ls = P(540, y, ln.text, { size: ln.size || 56, fill: ln.fill || C.ivory, max: ln.max || 24, stroke: C.ink, sw: 14 }); const n = wrap(ln.text, ln.max || 24).length; s += `<g opacity="${fade(a)}" transform="translate(0 ${(1 - eo3(a / 0.4)) * 30})">${ls}</g>`; y += n * (ln.size || 56) * 1.25 + 18; });
    return s;
  },

  // ---------------- statement card: kicker, title, bullets ----------------
  card(c, p) {
    let s = '';
    const a0 = Math.max(0, c.at(0)); const k = eo3(a0 / 0.5);
    const top = p.top ?? 120;
    s += `<g transform="translate(0 ${(1 - k) * 60})" opacity="${k}">`;
    if (p.kicker) s += R(540 - 270, top - 70, 540, 60, 30, p.accent || C.gold) + T(540, top - 26, p.kicker, { size: 30, fill: C.navy, weight: 900, ls: 3 });
    s += P(540, top + 70, p.title, { size: p.size || 76, max: p.max || 16, fill: p.fill || C.ivory, stroke: C.ink, sw: 16 });
    s += `</g>`;
    const nt = wrap(p.title, p.max || 16).length; let y = top + 70 + nt * (p.size || 76) * 1.25 + 40;
    (p.bullets || []).forEach(b => { const a = c.at(b.at); if (a < 0) return; const kk = pop(a, 0.45); const h = 120;
      s += `<g transform="translate(540 ${y + h / 2}) scale(${0.85 + 0.15 * kk})" opacity="${clamp(kk)}">${cardBox(-440, -h / 2, 880, h, C.panel2, { stroke: b.col || C.gold })}${b.icon ? ic(b.icon, -370, 0, 0.55) : ''}${P(b.icon ? -300 : -400, 12, b.text, { size: 38, anchor: 'start', max: b.icon ? 30 : 34, lh: 1.15 })}</g>`; y += h + 26; });
    return s;
  },

  // ---------------- two-sided compare with centre symbol ----------------
  compare(c, p) {
    let s = '';
    const side = (o, x, col) => { if (!o) return ''; const a = c.at(o.at ?? 0); if (a < 0) return ''; const k = pop(a, 0.5);
      return `<g transform="translate(${x} 470) scale(${0.8 + 0.2 * k})" opacity="${clamp(k)}">${cardBox(-230, -290, 460, 580, C.panel2, { stroke: col })}${ic(o.icon, 0, -150, 1.45, o.col)}${P(0, 20, o.title, { size: 44, max: 14, fill: col, stroke: C.ink, sw: 10 })}${o.sub ? P(0, 120, o.sub, { size: 28, max: 22, fill: C.ivory, weight: 700 }) : ''}</g>`; };
    s += side(p.left, 270, p.left?.accent || C.mint) + side(p.right, 810, p.right?.accent || C.coral);
    if (p.mid && c.at(p.midAt ?? 1) >= 0) { const k = pop(c.at(p.midAt ?? 1), 0.4); s += G(540, 470, `<circle r="62" fill="${C.gold}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 26, p.mid, { size: 78, fill: C.navy, weight: 900 }), { s: k }); }
    if (p.foot && c.at(p.footAt ?? 2) >= 0) s += `<g opacity="${fade(c.at(p.footAt ?? 2))}">${P(540, 880, p.foot, { size: 40, max: 34, fill: C.gold, stroke: C.ink, sw: 12 })}</g>`;
    return s;
  },

  // ---------------- T-account ledger ----------------
  tacct(c, p) {
    let s = cardBox(60, 20, 960, 880, C.panel);
    s += T(540, 90, p.title || 'BẢNG CÂN ĐỐI NGÂN HÀNG', { size: 40, fill: C.gold, weight: 900, ls: 2 });
    s += `<path d="M540 120 V860" stroke="${C.gold}" stroke-width="6"/><path d="M80 130 H1000" stroke="${C.gold}" stroke-width="6"/>`;
    s += T(300, 190, p.left || 'TÀI SẢN', { size: 40, fill: C.mint, weight: 900 }) + T(780, 190, p.right || 'NGHĨA VỤ', { size: 40, fill: C.coral, weight: 900 });
    const ys = { L: 250, R: 250 };
    (p.rows || []).forEach(r => { const a = c.at(r.at); if (a < 0) return; const k = eob(a / 0.5); const x = r.side === 'L' ? 300 : 780; const y = ys[r.side]; ys[r.side] += 190;
      const v = r.amt != null ? (r.count === false ? r.amt : lerp(0, r.amt, eio(prog(a, 0.2, 1.3)))) : null;
      s += `<g transform="translate(${x} ${y + 70}) scale(${0.7 + 0.3 * k})" opacity="${clamp(k)}">${R(-210, -70, 420, 150, 20, C.panel2, { stroke: r.col || C.gold, sw: 5 })}${P(0, -14, r.text, { size: 32, max: 24, lh: 1.1, fill: C.ivory })}${v != null ? T(0, 58, (r.sign || '') + fmt(v) + ' đ', { size: 42, fill: r.col || C.gold, weight: 900 }) : ''}</g>`; });
    if (p.total && c.at(p.total.at) >= 0) { const k = fade(c.at(p.total.at)); s += `<g opacity="${k}">${R(100, 790, 400, 80, 16, 'rgba(62,224,192,.15)', { stroke: C.mint })}${T(300, 846, p.total.l, { size: 34, fill: C.mint })}${R(580, 790, 400, 80, 16, 'rgba(255,107,107,.15)', { stroke: C.coral })}${T(780, 846, p.total.r, { size: 34, fill: C.coral })}</g>`; }
    if (p.eq && c.at(p.eq.at) >= 0) s += G(540, 820, ic('check', 0, 0, 0.6), { s: pop(c.at(p.eq.at)) }) ;
    return s;
  },

  // ---------------- nodes + edges with travelling coins ----------------
  flow(c, p) {
    let s = ''; const N = {};
    (p.nodes || []).forEach(n => N[n.id] = n);
    if (p.title) s += T(540, 70, p.title, { size: 40, fill: C.gold, weight: 900, ls: 2 });
    (p.edges || []).forEach(e => { const a = c.at(e.at); if (a < 0) return; const A = N[e.from], B = N[e.to]; const k = eo3(a / 0.6);
      const x1 = A.x, y1 = A.y, x2 = lerp(A.x, B.x, k), y2 = lerp(A.y, B.y, k); const col = e.col || C.gold;
      s += `<path d="M${x1} ${y1} L${B.x} ${B.y}" stroke="${col}" stroke-width="${e.dash ? 5 : 8}" opacity=".35" ${e.dash ? 'stroke-dasharray="14 12"' : ''} stroke-linecap="round" clip-path="none"/>`;
      s += `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${col}" stroke-width="${e.dash ? 6 : 10}" stroke-linecap="round" ${e.dash ? 'stroke-dasharray="14 12"' : ''}/>`;
      if (e.coins !== false) for (let i = 0; i < 3; i++) { const q = ((a * 0.55 + i / 3) % 1); const cx = lerp(A.x, B.x, q), cy = lerp(A.y, B.y, q); if (k > 0.99) s += ic('coin', cx, cy, 0.34, col === C.coral ? C.coral : C.gold, e.sym || '$'); }
      if (e.label) s += T((A.x + B.x) / 2, (A.y + B.y) / 2 - 24, e.label, { size: 28, fill: col, stroke: C.ink, sw: 8 }); });
    (p.nodes || []).forEach(n => { const a = c.at(n.at ?? 0); if (a < 0) return; const k = pop(a, 0.5); s += G(n.x, n.y, `<circle r="${(n.r || 92)}" fill="${C.panel}" stroke="${n.col || C.line}" stroke-width="6"/>` + ic(n.icon, 0, -6, n.s || 1.05, n.icol) + T(0, (n.r || 92) + 44, n.label, { size: 30, fill: C.ivory, stroke: C.ink, sw: 8 }), { s: k }); });
    if (p.badge && c.at(p.badge.at) >= 0) { const k = pop(c.at(p.badge.at)); s += G(p.badge.x ?? 540, p.badge.y ?? 900, `<rect x="-300" y="-46" width="600" height="92" rx="46" fill="${p.badge.col || C.gold}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 14, p.badge.text, { size: 38, fill: C.navy, weight: 900 }), { s: k }); }
    return s;
  },

  // ---------------- account cards with animated balances ----------------
  acct(c, p) {
    let s = '';
    if (p.title) s += T(540, 70, p.title, { size: 40, fill: C.gold, weight: 900, ls: 2 });
    (p.cards || []).forEach(cd => { const a = c.at(cd.at ?? 0); if (a < 0) return; const k = pop(a, 0.5);
      let bal = cd.b0 ?? 0; if (cd.b1 != null) { const ca = c.at(cd.changeAt ?? cd.at ?? 0); bal = lerp(cd.b0 ?? 0, cd.b1, eio(prog(ca, 0.1, 1.4))); }
      const neg = bal < 0;
      s += `<g transform="translate(${cd.x} ${cd.y}) scale(${0.8 + 0.2 * k})" opacity="${clamp(k)}">${cardBox(-230, -150, 460, 300, C.panel2, { stroke: cd.col || C.mint })}${ic(cd.icon || 'card', -150, -70, 0.8, cd.col || C.mint)}${T(-80, -78, cd.title, { size: 32, fill: C.ivory, anchor: 'start' })}${T(0, 40, (bal > 0 ? '+' : '') + (cd.unit === 'usd' ? fmtN(bal) + ' tỷ USD' : cd.unit === 'ty' ? fmtN(bal / 1e9) + ' tỷ đ' : fmt(bal) + ' đ'), { size: 46, fill: neg ? C.coral : (cd.numCol || C.green), weight: 900 })}${cd.sub ? T(0, 100, cd.sub, { size: 26, fill: C.slate, weight: 700 }) : ''}</g>`; });
    (p.links || []).forEach(l => { const a = c.at(l.at); if (a < 0) return; s += `<g opacity="${fade(a)}">${arrow(l.x1, l.y1, l.x2, l.y2, l.col || C.gold)}${l.label ? T((l.x1 + l.x2) / 2, (l.y1 + l.y2) / 2 - 20, l.label, { size: 28, fill: l.col || C.gold, stroke: C.ink, sw: 8 }) : ''}</g>`; });
    if (p.badge && c.at(p.badge.at) >= 0) { const k = pop(c.at(p.badge.at)); s += G(540, p.badge.y ?? 880, `<rect x="-380" y="-50" width="760" height="100" rx="50" fill="${p.badge.col || C.gold}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 16, p.badge.text, { size: 40, fill: C.navy, weight: 900 }), { s: k }); }
    return s;
  },

  // ---------------- bar chart (money amounts) ----------------
  bars(c, p) {
    let s = cardBox(60, 40, 960, 880, C.panel); const mx = p.max || 1e9; const base = 800, hmax = 560;
    if (p.title) s += T(540, 110, p.title, { size: 38, fill: C.gold, weight: 900 });
    const n = (p.bars || []).length, w = 220, gap = (960 - n * w) / (n + 1);
    (p.bars || []).forEach((b, i) => { const a = c.at(b.at ?? 0); if (a < 0) return; const x = 60 + gap + i * (w + gap);
      let v = b.v0 ?? b.v; if (b.v1 != null) v = lerp(b.v0, b.v1, eio(prog(c.at(b.changeAt ?? b.at ?? 0), 0.1, 1.6)));
      const grow = eo3(a / 0.7), h = (v / mx) * hmax * grow;
      s += R(x, base - h, w, h, 14, b.col || C.mint, { stroke: C.ink, sw: 5 }) + T(x + w / 2, base - h - 20, fmt(v / 1e6) + ' tr', { size: 34, fill: b.col || C.mint, stroke: C.ink, sw: 8 }) + P(x + w / 2, base + 52, b.label, { size: 28, max: 14, lh: 1.1 }); });
    s += `<path d="M90 ${base} H990" stroke="${C.slate}" stroke-width="5"/>`;
    if (p.badge && c.at(p.badge.at) >= 0) { const k = pop(c.at(p.badge.at)); s += G(540, 160, `<rect x="-330" y="-44" width="660" height="88" rx="44" fill="${p.badge.col || C.coral}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 14, p.badge.text, { size: 36, fill: C.navy, weight: 900 }), { s: k }); }
    return s;
  },

  // ---------------- gauge ----------------
  gauge(c, p) {
    let s = ''; const cx = 540, cy = 520, r = 300;
    const a0 = Math.max(0, c.at(p.at ?? 0)); const k = pop(a0, 0.5);
    let v = p.v0 ?? 0.5; if (p.v1 != null) v = lerp(p.v0, p.v1, eio(prog(c.at(p.moveAt ?? 0), 0.2, p.dur || 2.2)));
    v += Math.sin(c.lt * 6) * 0.012;
    const ang = (-200 + v * 220) * Math.PI / 180; const pt = (rr, aa) => `${cx + Math.cos(aa) * rr} ${cy + Math.sin(aa) * rr}`;
    const arc = (a, b, col) => `<path d="M${pt(r, a * Math.PI / 180)} A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${pt(r, b * Math.PI / 180)}" fill="none" stroke="${col}" stroke-width="46" stroke-linecap="butt"/>`;
    s += `<g opacity="${clamp(k)}">` + `<circle cx="${cx}" cy="${cy}" r="${r + 50}" fill="${C.panel}" stroke="${C.line}" stroke-width="6"/>` + arc(-200, -127, C.coral) + arc(-127, -54, C.gold) + arc(-54, 20, C.mint);
    for (let i = 0; i <= 10; i++) { const aa = (-200 + i * 22) * Math.PI / 180; s += `<path d="M${pt(r - 40, aa)} L${pt(r - 62, aa)}" stroke="${C.ivory}" stroke-width="5"/>`; }
    s += `<path d="M${cx} ${cy} L${pt(r - 30, ang)}" stroke="${C.ivory}" stroke-width="14" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="24" fill="${C.gold}" stroke="${C.ink}" stroke-width="6"/>`;
    s += T(cx, cy + 150, p.label || '', { size: 44, fill: C.ivory, stroke: C.ink, sw: 12 }) + (p.sub ? T(cx, cy + 205, p.sub, { size: 30, fill: C.slate }) : '') + `</g>`;
    if (p.badge && c.at(p.badge.at) >= 0) { const kk = pop(c.at(p.badge.at)); s += G(540, 860, `<rect x="-380" y="-46" width="760" height="92" rx="46" fill="${p.badge.col || C.gold}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 14, p.badge.text, { size: 36, fill: C.navy, weight: 900 }), { s: kk }); }
    return s;
  },

  // ---------------- capital buffer / loss absorbing ----------------
  shield(c, p) {
    let s = ''; const a0 = Math.max(0, c.at(0));
    s += `<g transform="translate(540 430)">`;
    const layers = [{ r: 300, col: 'rgba(255,107,107,.18)', l: 'RỦI RO' }, { r: 210, col: C.blue, l: 'VỐN TỰ CÓ' }, { r: 120, col: C.mint, l: 'TIỀN GỬI KH' }];
    s += `<circle r="${310 * pop(a0, 0.6)}" fill="${layers[0].col}" stroke="${C.coral}" stroke-width="5" stroke-dasharray="16 12"/>`;
    const hit = c.at(p.hitAt ?? 2); const dmg = hit < 0 ? 0 : clamp(hit / 1.8);
    s += `<circle r="${215 * pop(c.at(p.capAt ?? 1), 0.5)}" fill="${C.blue}" opacity="${0.35 + 0.35 * (1 - dmg)}" stroke="${C.ink}" stroke-width="6"/>`;
    s += `<circle r="${120 * pop(a0 + 0.2, 0.5)}" fill="${C.mint}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 14, 'TIỀN GỬI', { size: 32, fill: C.navy, weight: 900 });
    if (c.at(p.capAt ?? 1) >= 0) s += T(0, -240 + 160 * 0, 'VỐN TỰ CÓ — lớp đệm hấp thụ tổn thất', { size: 0, fill: 'none' });
    for (let i = 0; i < 6 && hit >= 0; i++) { const aa = i * 1.05 + 0.3, q = clamp(hit / 1.2 - i * 0.05); const rr = lerp(380, 215 - 10 * dmg, eo3(q)); s += ic('cross', Math.cos(aa) * rr, Math.sin(aa) * rr, 0.5 * (1 - 0.3 * dmg), C.coral); }
    s += `</g>`;
    s += G(540, 90, T(0, 0, 'Vốn tự có ≠ Tiền gửi của khách', { size: 40, fill: C.gold, stroke: C.ink, sw: 12 }), { op: fade(c.at(p.capAt ?? 1)) });
    if (p.badge && c.at(p.badge.at) >= 0) { const k = pop(c.at(p.badge.at)); s += G(540, 900, `<rect x="-400" y="-46" width="800" height="92" rx="46" fill="${C.gold}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 14, p.badge.text, { size: 36, fill: C.navy, weight: 900 }), { s: k }); }
    return s;
  },

  // ---------------- balloon (asset bubble) ----------------
  balloon(c, p) {
    let s = ''; const a = Math.max(0, c.at(0)); const k = eio(a / Math.max(0.8, c.d * 0.8));
    const pop_ = p.popAt != null ? c.at(p.popAt) : -1; const size = 1.2 + 2.2 * k;
    if (pop_ < 0) s += G(540, 600 - k * 80, ic('balloon', 0, 0, size, C.coral), { rot: Math.sin(c.lt * 2) * 4 }) + G(540 + 0, 600 - k * 80 - 10 * size, T(0, 10 * size * 0.35, p.text || '$$$', { size: 34 * size, fill: C.ivory, stroke: C.ink, sw: 8 }), {});
    else { for (let i = 0; i < 10; i++) { const aa = i * 0.63, rr = pop_ * 380; s += ic('coin', 540 + Math.cos(aa) * rr, 520 + Math.sin(aa) * rr + pop_ * pop_ * 200, 0.6, C.gold, '$') ; } s += G(540, 540, T(0, 0, 'PHỒNG LÊN → VỠ', { size: 56, fill: C.coral, stroke: C.ink, sw: 14 }), { s: pop(pop_) }); }
    s += `<path d="M120 880 H960" stroke="${C.slate}" stroke-width="6"/>` + ic('house', 250, 800, 0.9, C.coral) + ic('bag', 540, 800, 0.8) + ic('factory', 830, 800, 0.9);
    s += T(540, 960, p.foot || 'Đầu cơ tài sản · giá lên mà sản xuất không tăng', { size: 30, fill: C.slate });
    return s;
  },

  // ---------------- crowd at the bank ----------------
  crowd(c, p) {
    let s = ic('bank', 540, 270, 2.2, C.gold); const a = Math.max(0, c.at(0));
    const n = Math.floor(8 + 40 * eio(a / Math.max(1, c.d)));
    for (let i = 0; i < n; i++) { const row = Math.floor(i / 8), col = i % 8; const x = 120 + col * 120 + (row % 2) * 40 + Math.sin(c.lt * 3 + i) * 3, y = 600 + row * 80; const cc = ['#8aa0c4', '#f6c453', '#ff6b6b', '#3ee0c0', '#9b7bff'][i % 5]; s += `<g transform="translate(${x} ${y}) scale(.62)">${ICON.person(cc)}</g>`; }
    s += `<g opacity="${fade(a, 0.8)}">${T(540, 520, p.text || 'RÚT TIỀN!', { size: 64, fill: C.coral, stroke: C.ink, sw: 14, weight: 900 })}</g>`;
    return s;
  },

  // ---------------- list of five limits (index) ----------------
  list5(c, p) {
    let s = ''; const items = p.items; let act = p.active != null ? p.active : -1;
    items.forEach((it, i) => { const a = c.at(it.at); if (a < 0) return; const k = pop(a, 0.5); const on = act === i || (act < 0 && true); const y = 70 + i * 176;
      s += `<g transform="translate(540 ${y + 80}) scale(${0.85 + 0.15 * k})" opacity="${clamp(k)}">${cardBox(-440, -72, 880, 144, C.panel2, { stroke: it.col })}${R(-420, -52, 104, 104, 24, it.col)}${T(-368, 24, String(i + 1), { size: 66, fill: C.navy, weight: 900 })}${ic(it.icon, 330, 0, 0.9)}${P(-290, 12, it.text, { size: 38, anchor: 'start', max: 22, lh: 1.1 })}</g>`; });
    return s;
  },

  // ---------------- big title / brand / outro ----------------
  title(c, p) {
    let s = ''; const a = Math.max(0, c.at(0)); const k = eob(a / 0.7);
    s += `<g transform="translate(540 330) scale(${k})">${ic('coin', 0, 0, 2.6, C.gold, '₫')}<circle r="150" fill="none" stroke="${C.gold}" stroke-width="3" opacity=".4"/></g>`;
    s += `<g opacity="${fade(a - 0.3, 0.6)}">${T(540, 620, p.name || 'SAU ĐỒNG TIỀN', { size: 92, fill: C.gold, stroke: C.ink, sw: 20, weight: 900 })}${T(540, 700, p.tag || 'Hiểu về tiền. Hiểu về cuộc sống.', { size: 36, fill: C.ivory })}</g>`;
    if (p.ep && c.at(p.epAt ?? 0) >= 0) { const e = pop(c.at(p.epAt ?? 0) - 0.5, 0.5); s += G(540, 820, R(-360, -56, 720, 112, 56, C.gold, { stroke: C.ink, sw: 6 }) + T(0, 14, p.ep, { size: 44, fill: C.navy, weight: 900 }), { s: e }); }
    if (p.series) s += T(540, 920, p.series, { size: 28, fill: C.slate, ls: 3 });
    return s;
  },

  // ---------------- CTA (like / subscribe / next episode) ----------------
  cta(c, p) {
    let s = ''; const a = Math.max(0, c.at(0));
    s += G(540, 200, R(-420, -70, 840, 140, 28, C.panel2, { stroke: C.gold }) + T(0, -4, 'TẬP TIẾP THEO', { size: 28, fill: C.gold, ls: 4 }) + P(0, 42, p.next || '', { size: 36, max: 38, lh: 1.1 }), { s: pop(c.at(p.nextAt ?? 0)) });
    const btn = (x, y, icn, txt, col, at) => { const k = pop(c.at(at)); return G(x, y, `<rect x="-150" y="-70" width="300" height="140" rx="30" fill="${col}" stroke="${C.ink}" stroke-width="6"/>${icn}${T(0, 52, txt, { size: 30, fill: C.navy, weight: 900 })}`, { s: k }); };
    const like = `<path d="M-30 -10 h14 v36 h-14z M-12 -10 l22 -34 q10 -2 12 10 l-4 20 h26 q10 4 6 18 l-6 22 q-4 8 -14 8 h-42z" fill="${C.navy}"/>`;
    s += btn(250, 560, `<g transform="translate(0 -10) scale(.9)">${like}</g>`, 'LIKE', C.mint, p.likeAt ?? 1) + btn(540, 560, `<g transform="translate(0 -8)">${ic('bank', 0, 0, 0.5, C.navy)}</g>`, 'ĐĂNG KÝ', C.gold, p.subAt ?? 2) + btn(830, 560, `<g transform="translate(0 -8) scale(.9)"><path d="M0 -40 q-34 0 -34 30 v22 l-12 14 h92 l-12 -14 v-22 q0 -30 -34 -30z M-12 36 a14 14 0 0 0 24 0z" fill="${C.navy}"/></g>`, 'CHUÔNG', C.coral, p.bellAt ?? 3);
    return s;
  },
  // ---------------- phone screen with notifications / messages ----------------
  phone(c, p) {
    let s = ''; const k = pop(Math.max(0, c.at(0)), 0.5);
    s += `<g transform="translate(540 480) scale(${0.85 + 0.15 * k})" opacity="${clamp(k)}">`;
    s += R(-250 + 8, -460 + 12, 500, 930, 64, 'rgba(0,0,0,.4)') + R(-250, -460, 500, 930, 64, '#0b1226', { stroke: C.slate, sw: 7 }) + R(-226, -430, 452, 870, 44, '#14355e') + R(-60, -450, 120, 14, 7, '#050a18');
    s += T(0, -366, p.title || 'NGÂN HÀNG', { size: 34, fill: C.gold, weight: 900 }) + `<path d="M-200 -340 H200" stroke="${C.line}" stroke-width="4"/>`;
    let y = -300;
    (p.msgs || []).forEach(m => { const a = c.at(m.at); if (a < 0) return; const q = pop(a, 0.45); const h = m.h || 128;
      s += `<g transform="translate(0 ${y + h / 2}) scale(${0.85 + 0.15 * q})" opacity="${clamp(q)}">${R(-200, -h / 2, 400, h, 20, C.panel2, { stroke: m.col || C.gold, sw: 4 })}${R(-200, -h / 2, 12, h, 6, m.col || C.gold)}${m.who ? T(-176, -h / 2 + 30, m.who, { size: 22, fill: m.col || C.gold, anchor: 'start', weight: 900 }) : ''}${P(-176, m.who ? -h / 2 + 66 : -8, m.text, { size: 27, anchor: 'start', max: 25, lh: 1.12, weight: 800 })}</g>`; y += h + 14; });
    if (p.counter && c.at(p.counter.at) >= 0) { const a = c.at(p.counter.at); const v = lerp(0, p.counter.to, eio(prog(a, 0.1, 2.2))); s += `<g>${R(-200, 340, 400, 84, 22, C.coral, { stroke: C.ink, sw: 5 })}${T(0, 398, fmt(v) + ' ' + (p.counter.unit || 'giao dịch'), { size: 38, fill: C.navy, weight: 900 })}</g>`; }
    s += `</g>`;
    if (p.badge && c.at(p.badge.at) >= 0) { const q = pop(c.at(p.badge.at)); s += G(540, 960, `<rect x="-380" y="-40" width="760" height="80" rx="40" fill="${p.badge.col || C.coral}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 13, p.badge.text, { size: 34, fill: C.navy, weight: 900 }), { s: q }); }
    return s;
  },

  // ---------------- one bank's money split + withdrawal sweep ----------------
  runbar(c, p) {
    let s = ''; const X = 100, W = 880, Y = 195, H = 130;
    s += T(540, 80, p.title || '100 TỶ ĐỒNG TIỀN GỬI', { size: 40, fill: C.gold, weight: 900 });
    const segs = p.segs || [{ pct: 0.1, label: 'Dùng ngay được', col: C.gold }, { pct: 0.6, label: 'Cho vay dài hạn', col: C.mint }, { pct: 0.3, label: 'Chứng khoán, đầu tư', col: C.blue }];
    const k = eo3(Math.max(0, c.at(p.at ?? 0)) / 0.8); let x = X;
    segs.forEach(sg => { s += R(x, Y, W * sg.pct * k, H, 0, sg.col, { stroke: C.ink, sw: 5 }); if (k > 0.9) s += P(x + W * sg.pct / 2, Y + H + 40, sg.label, { size: 24, max: 13, lh: 1.05, fill: C.ivory }); x += W * sg.pct; });
    // withdrawal sweep (latest active run)
    let pct = 0, col = C.mint, lab = '';
    (p.runs || []).forEach(r => { const a = c.at(r.at); if (a < 0) return; pct = lerp(pct, r.pct, eio(prog(a, 0, 0.9))); col = r.col; lab = r.pct * 100 + '%'; });
    if (pct > 0) s += `<rect x="${X}" y="${Y - 16}" width="${W * pct}" height="${H + 32}" fill="${col}" opacity=".28" stroke="${col}" stroke-width="6" stroke-dasharray="14 10"/>` + T(X + W * pct, Y - 28, 'RÚT ' + Math.round(pct * 100) + '%', { size: 30, fill: col, stroke: C.ink, sw: 8, anchor: pct > 0.8 ? 'end' : 'start' });
    let y = 470;
    (p.runs || []).forEach(r => { const a = c.at(r.at); if (a < 0) return; const q = pop(a, 0.5);
      s += `<g transform="translate(540 ${y + 70}) scale(${0.85 + 0.15 * q})" opacity="${clamp(q)}">${cardBox(-440, -70, 880, 140, C.panel2, { stroke: r.col })}${T(-330, 22, Math.round(r.pct * 100) + '%', { size: 66, fill: r.col, anchor: 'middle', stroke: C.ink, sw: 10 })}${P(-210, -6, r.text, { size: 34, anchor: 'start', max: 26, lh: 1.1 })}${ic(r.icon || 'check', 370, 0, 0.8)}</g>`; y += 170; });
    return s;
  },

  // ---------------- vertical dated timeline ----------------
  timeline(c, p) {
    let s = ''; if (p.title) s += T(540, 70, p.title, { size: 40, fill: C.gold, weight: 900, ls: 2 });
    const items = p.items || [], gap = p.gap || 215, y0 = 170;
    let last = -1; items.forEach((it, i) => { if (c.at(it.at) >= 0) last = i; });
    if (last >= 0) s += `<path d="M150 ${y0} V${y0 + last * gap}" stroke="${C.gold}" stroke-width="8" stroke-linecap="round"/>`;
    items.forEach((it, i) => { const a = c.at(it.at); if (a < 0) return; const q = pop(a, 0.5); const y = y0 + i * gap;
      s += `<g transform="translate(0 ${y})" opacity="${clamp(q)}"><circle cx="150" cy="0" r="${22 * q}" fill="${it.col || C.gold}" stroke="${C.ink}" stroke-width="6"/>${R(220, -70, 780, 150, 24, C.panel2, { stroke: it.col || C.gold, sw: 4 })}${T(244, -22, it.date, { size: 40, fill: it.col || C.gold, anchor: 'start', weight: 900 })}${P(244, 34, it.text, { size: 30, anchor: 'start', max: 36, lh: 1.1, weight: 800 })}</g>`; });
    if (p.badge && c.at(p.badge.at) >= 0) { const q = pop(c.at(p.badge.at)); s += G(540, 940, `<rect x="-400" y="-44" width="800" height="88" rx="44" fill="${p.badge.col || C.coral}" stroke="${C.ink}" stroke-width="6"/>` + T(0, 13, p.badge.text, { size: 36, fill: C.navy, weight: 900 }), { s: q }); }
    return s;
  },
};
