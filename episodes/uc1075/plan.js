// Scene plan: UNG CHÂU 1075. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '08', epLabel: 'TRẬN 08', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'lythuongkiet', label: 'LÝ THƯỜNG KIỆT', col: '#f2c14e' }, R: { cast: 'togiam', label: 'TÔ GIÁM · NHÀ TỐNG', col: '#e59a8a' } },
};
import { H } from '/studio/engine/war.js';

const relKey = k => k === 'at' || /At$/.test(k);
function rel(o, from) {
  if (Array.isArray(o)) return o.map(x => rel(x, from));
  if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = (relKey(k) && typeof o[k] === 'number') ? o[k] - from : rel(o[k], from); return r; }
  return o;
}
const S = (from, to, scene, params = {}, o = {}) => ({ from, to, scene, params: rel(params, from), ...o });
const G_ = H.gold, R_ = '#ff8f86';
// bản đồ: Thăng Long (nam), biên giới (CV), Ung Châu (bắc), Khâm · Liêm ven biển (đông bắc), Vĩnh An (cảng xuất phát), ải Côn Lôn
const POINTS = { TL: { x: 380, y: 700, t: 'THĂNG LONG' }, CV: { x: 560, y: 360, t: 'BIÊN GIỚI' }, UNG: { x: 600, y: 90, t: 'UNG CHÂU' }, KH: { x: 790, y: 250, t: 'KHÂM' }, LI: { x: 850, y: 170, t: 'LIÊM' }, VA: { x: 820, y: 400, t: 'VĨNH AN' }, CL: { x: 720, y: 130, t: 'ẢI CÔN LÔN' }, VB: { x: 900, y: 50, t: 'VIỆN BINH' } };
const CAM = { z: [1.04, 1.12], shake: 4, pulse: { every: 0.4, amp: 0.035, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1075', kicker: 'CUỐI NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'warmap', { points: POINTS, pins: [{ at: 2, id: 'UNG', col: H.red, pulse: true, label: 'ĐẤT TỐNG', size: 34 }], routes: [{ at: 2, a: 'TL', b: 'UNG', col: H.gold, bend: 0.25, w: 14, dur: 2.4, label: 'QUÂN LÝ', lx: -80, ly: 0 }], labels: [{ at: 2, text: 'QUÂN NHÀ LÝ VƯỢT BIÊN GIỚI · TIẾN VÀO ĐẤT TỐNG', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'plot' }),
  S(3, 3, 'banner', { icon: 'target', glow: H.red, lines: [{ at: 3, text: 'KHÔNG CHỜ GIẶC ĐẾN', size: 56, max: 18 }, { at: 3, dl: 2.0, text: 'ĐÁNH VÀO NƠI GIẶC CHUẨN BỊ', size: 40, max: 28, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'lythuongkiet', expr: 'determined', pose: 'hips', name: 'LÝ THƯỜNG KIỆT', nameAt: 4, sub: 'THÁI ÚY NHÀ LÝ · NGƯỜI CẦM QUÂN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'UNG CHÂU', bigSize: 112, stakes: false, year: '1075', sub: 'ĐÁNH TRƯỚC ĐỂ CHẶN GIẶC', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'banner', { icon: 'crown', glow: H.gold, lines: [{ at: 6, text: 'VUA LÝ NHÂN TÔNG CÒN NHỎ', size: 46, max: 26 }, { at: 6, dl: 2.2, text: 'THÁI ÚY LÝ THƯỜNG KIỆT GÁNH VIỆC NƯỚC', size: 38, max: 30, fill: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'march', { side: 'h', labels: [{ at: 7, text: 'NHÀ TỐNG TẬP TRUNG QUÂN Ở BIÊN GIỚI', y: 92, size: 38, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(8, 8, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 8, text: 'TIÊN PHÁT CHẾ NHÂN', size: 58, max: 18 }, { at: 8, dl: 2.0, text: 'RA TAY TRƯỚC ĐỂ CHẶN THẾ GIẶC', size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'TL', col: H.gold, pulse: true, label: 'THĂNG LONG', size: 36 }], labels: [{ at: 9, text: 'CHIA QUÂN LÀM HAI ĐẠO', y: 940, size: 44, max: 24, fill: G_ }] }, { mood: 'scheme' }),
  S(10, 10, 'warmap', { points: POINTS, pins: [{ at: 10, id: 'CV', col: H.gold, pulse: true, label: 'BIÊN GIỚI', size: 34 }], routes: [{ at: 10, a: 'TL', b: 'CV', col: H.gold, bend: 0.2, w: 14, dur: 2.2, label: 'TÔNG ĐẢN', lx: 70, ly: 0 }], labels: [{ at: 10, text: 'TÔNG ĐẢN · THỦ LĨNH NGƯỜI NÙNG · QUÂN BỘ', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'scheme' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'VA', col: H.gold, pulse: true, label: 'VĨNH AN', size: 34 }], routes: [{ at: 11, a: 'TL', b: 'VA', col: '#4fb6d6', bend: -0.25, w: 14, dur: 2.2, label: 'THỦY QUÂN', lx: 90, ly: 20 }], labels: [{ at: 11, text: 'LÝ THƯỜNG KIỆT · THỦY QUÂN ĐI ĐƯỜNG BIỂN', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(12, 12, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'CV', col: H.gold, pulse: true, label: 'CÁC TRẠI BIÊN GIỚI', size: 32 }], routes: [{ at: 12, a: 'CV', b: 'UNG', col: R_, bend: 0.2, w: 12, dur: 2.0, label: 'QUÂN TỐNG', lx: 100, ly: 10 }], labels: [{ at: 12, text: 'ĐÁNH TRẠI BIÊN GIỚI · KÉO QUÂN TỐNG VỀ PHÍA TÂY', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 13, 'uc_coast', { ph: [{ at: 13, v: 0, to: 1.8 }], labels: [{ at: 13, text: 'THỦY QUÂN ĐỔ VÀO CÁC CHÂU VEN BIỂN', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'warmap', { points: POINTS, pins: [{ at: 14, id: 'UNG', col: H.red, pulse: true, label: 'UNG CHÂU', size: 40 }], zoom: { at: 14, to: 'UNG', k: 1.6 }, labels: [{ at: 14, text: 'MỤC TIÊU · UNG CHÂU · NAY LÀ NAM NINH', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'scheme' }),
  S(15, 15, 'triple', { rows: [{ at: 15, a: { icon: 'flag', text: 'VÂY THÀNH' }, b: { icon: 'dagger', text: 'DIỆT VIỆN BINH' } }, { at: 15, dl: 2.2, a: { icon: 'map', text: 'UNG CHÂU' }, b: { icon: 'target', text: 'PHÁ THẾ TẤN CÔNG' } }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(16, 17, 'uc_coast', { ph: [{ at: 16, v: 0, to: 2.0 }, { at: 17, v: 2.0, to: 3.0 }], labels: [{ at: 16, text: 'CUỐI 1075 · QUÂN TA HẠ CHÂU KHÂM', y: 92, size: 38, max: 30, fill: G_ }, { at: 17, text: 'ĐẦU 1076 · HẠ TIẾP CHÂU LIÊM', y: 92, size: 40, max: 28, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(18, 18, 'uc_siege', { ph: [{ at: 18, v: 0, to: 0.9 }], labels: [{ at: 18, text: 'HAI ĐẠO QUÂN HỘI LẠI · VÂY UNG CHÂU', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash' }),
  S(19, 19, 'hero', { cast: 'togiam', expr: 'determined', pose: 'hips', name: 'TÔ GIÁM', nameAt: 19, sub: 'TRI CHÂU UNG CHÂU · CHƯA ĐẦY BA NGHÌN QUÂN' }, { mood: 'doom' }),
  S(20, 20, 'warmap', { points: POINTS, pins: [{ at: 20, id: 'UNG', col: H.red, label: 'UNG CHÂU', size: 34 }, { at: 20, id: 'VB', col: R_, label: 'VIỆN BINH TỐNG', size: 30 }], routes: [{ at: 20, a: 'VB', b: 'UNG', col: R_, bend: 0.2, w: 12, dur: 2.2 }], labels: [{ at: 20, text: 'QUÂN TỐNG CỬ VIỆN BINH ĐẾN CỨU', y: 940, size: 38, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(21, 21, 'warmap', { points: POINTS, pins: [{ at: 21, id: 'CL', col: H.gold, pulse: true, label: 'ẢI CÔN LÔN', size: 38 }], zoom: { at: 21, to: 'CL', k: 1.7 }, labels: [{ at: 21, text: 'VIỆN BINH BỊ ĐÁNH TAN · TRƯƠNG THỦ TIẾT BỊ CHÉM', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'crash' }),
  S(22, 25, 'uc_siege', { ph: [{ at: 22, v: 0.9, to: 1.3 }, { at: 23, v: 1.3, to: 2.0 }, { at: 24, v: 2.0, to: 3.1 }, { at: 25, v: 3.1, to: 4.0 }], labels: [{ at: 22, text: 'CỐ THỦ HƠN BỐN MƯƠI NGÀY', y: 92, size: 42, max: 28, fill: R_ }, { at: 23, text: 'QUÂN TỐNG DÙNG LỬA CHẶN QUÂN LEO THÀNH', y: 92, size: 36, max: 32, fill: R_ }, { at: 24, text: 'ĐỔ BAO ĐẤT THÀNH DỐC SÁT CHÂN THÀNH', y: 92, size: 38, max: 30, fill: G_ }, { at: 25, text: 'THÀNH VỠ · TÔ GIÁM TỰ THIÊU', y: 92, size: 44, max: 26, fill: R_ }] }, { mood: 'crash', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(26, 26, 'warmap', { points: POINTS, pins: [{ at: 26, id: 'UNG', col: H.red, label: 'UNG CHÂU', size: 34 }], routes: [{ at: 26, a: 'UNG', b: 'TL', col: H.gold, bend: -0.2, w: 14, dur: 2.4, label: 'RÚT QUÂN', lx: -90, ly: 0 }], labels: [{ at: 26, text: 'PHÁ THÀNH LŨY · LẤP SÔNG · CHỦ ĐỘNG RÚT VỀ NƯỚC', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'lose' }),
  S(27, 27, 'banner', { icon: 'target', glow: H.gold, lines: [{ at: 27, text: 'ĐẢO LỘN KẾ HOẠCH', size: 58, max: 18 }, { at: 27, dl: 2.0, text: 'XÂM LƯỢC CỦA NHÀ TỐNG', size: 46, max: 22, fill: G_ }] }, { mood: 'lose' }),
  S(28, 28, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 28, text: 'ĐÁNH ĐỂ TỰ VỆ', size: 58, max: 18 }, { at: 28, dl: 2.0, text: 'KHÔNG PHẢI ĐỂ CHIẾM ĐẤT', size: 42, max: 26, fill: G_ }] }, { mood: 'lose' }),
  S(29, 29, 'banner', { icon: 'cross', glow: H.red, edge: H.red, lines: [{ at: 29, text: 'NHIỀU MẤT MÁT', size: 58, max: 18 }, { at: 29, dl: 2.0, text: 'CẢ VỚI DÂN THƯỜNG', size: 46, max: 22, fill: R_ }] }, { mood: 'lose' }),
  S(30, 30, 'events', { items: [{ at: 30, year: '1076', text: 'UNG CHÂU THẤT THỦ · QUÂN LÝ RÚT VỀ NƯỚC', icon: 'flag', col: G_, max: 22 }, { at: 30, dl: 2.4, year: '1077', text: 'NHƯ NGUYỆT · CHẶN ĐẠI QUÂN TỐNG', icon: 'sword', col: H.red, max: 24 }] }, { mood: 'lose' }),
  S(31, 31, 'endcard2', { l1: 'UNG CHÂU 1075', l2: 'ĐÁNH TRƯỚC ĐỂ CHẶN GIẶC' }, { mood: 'lose', hosts: false }),
];
