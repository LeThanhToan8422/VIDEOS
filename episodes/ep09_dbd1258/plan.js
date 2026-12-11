// Scene plan: ĐÔNG BỘ ĐẦU 1258. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '09', epLabel: 'TRẬN 09', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'trantaiong', label: 'TRẦN THÁI TÔNG · NHÀ TRẦN', col: '#f2c14e' }, R: { cast: 'ngotluong', label: 'NGỘT LƯƠNG HỢP THAI · MÔNG CỔ', col: '#e59a8a' } },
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
// bản đồ: biên giới phía bắc, Bạch Hạc, Bình Lệ Nguyên (Vĩnh Phúc), Thăng Long
const POINTS = { TL: { x: 330, y: 600, t: 'THĂNG LONG' }, BG: { x: 640, y: 90, t: 'BIÊN GIỚI PHÍA BẮC' }, BH: { x: 380, y: 270, t: 'BẠCH HẠC' }, BL: { x: 450, y: 430, t: 'BÌNH LỆ NGUYÊN' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1258', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'y', flagText: '蒙', labels: [{ at: 2, text: 'QUÂN MÔNG CỔ TIẾN VÀO ĐẠI VIỆT', y: 92, size: 38, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 3, text: 'VUA TÔI NHÀ TRẦN', size: 56, max: 18 }, { at: 3, dl: 2.0, text: 'KHÔNG CHỊU KHUẤT PHỤC', size: 50, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'trantaiong', expr: 'determined', pose: 'hips', name: 'TRẦN THÁI TÔNG', nameAt: 4, sub: 'VUA NHÀ TRẦN · NGƯỜI CẦM QUÂN' }, { mood: 'plot' }),
  S(5, 5, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 5, text: 'KHÁNG CHIẾN', size: 58, max: 18 }, { at: 5, dl: 1.8, text: 'ĐẦU TIÊN CỦA NHÀ TRẦN CHỐNG MÔNG CỔ', size: 38, max: 26, fill: G_ }] }, { mood: 'plot' }),
  S(6, 6, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'ĐÔNG BỘ ĐẦU', bigSize: 100, stakes: false, year: '1258', sub: 'TRẬN PHẢN CÔNG GIÀNH LẠI THĂNG LONG', subAt: 6, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(7, 7, 'dbd_hero', { cast: 'ngotluong', expr: 'smug', pose: 'hips', name: 'NGỘT LƯƠNG HỢP THAI', nameAt: 7, sub: 'TƯỚNG MÔNG CỔ · MÙA THU 1257' }, { mood: 'doom' }),
  S(8, 8, 'banner', { icon: 'cross', glow: H.red, lines: [{ at: 8, text: 'KHÔNG CHO MƯỢN ĐƯỜNG', size: 50, max: 20 }, { at: 8, dl: 2.0, text: 'GIAM SỨ GIẢ', size: 56, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'BG', col: H.red, label: 'BIÊN GIỚI', size: 34 }], routes: [{ at: 9, a: 'BG', b: 'TL', col: H.red, bend: 0.2, w: 14, dur: 2.4, label: 'QUÂN MÔNG CỔ', lx: 60, ly: 0 }], labels: [{ at: 9, text: 'QUÂN MÔNG CỔ VƯỢT BIÊN GIỚI TIẾN VÀO', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(10, 10, 'warmap', { points: POINTS, pins: [{ at: 10, id: 'BL', col: H.gold, pulse: true, label: 'BÌNH LỆ NGUYÊN', size: 36 }], labels: [{ at: 10, text: 'GIỮA THÁNG 1/1258 · VUA TRẦN CHỈ HUY', y: 940, size: 32, max: 40, fill: G_ }] }, { mood: 'plot' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'BL', col: H.gold, label: 'BÌNH LỆ NGUYÊN', size: 32 }, { at: 11, id: 'TL', col: H.red, label: 'THĂNG LONG', size: 32 }], routes: [{ at: 11, a: 'BL', b: 'TL', col: H.red, bend: 0.2, w: 14, dur: 1.8 }], labels: [{ at: 11, text: 'KHÔNG GIỮ ĐƯỢC PHÒNG TUYẾN', y: 940, size: 32, max: 36, fill: R_ }] }, { mood: 'doom' }),
  S(12, 12, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 12, text: 'TRIỀU ĐÌNH RÚT KHỎI THĂNG LONG', size: 46, max: 18 }, { at: 12, dl: 2.2, text: 'BẢO TOÀN LỰC LƯỢNG', size: 52, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 13, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 13, text: 'THÁI SƯ TRẦN THỦ ĐỘ · THEO SỬ CŨ', size: 38, max: 22, fill: G_ }, { at: 13, dl: 2.2, text: '"ĐẦU THẦN CHƯA RƠI XUỐNG ĐẤT, XIN BỆ HẠ ĐỪNG LO"', size: 44, max: 22 }] }, { mood: 'plot' }),

  // ===== PHẦN 3 · Kế hoạch phản công =====
  S(14, 14, 'dbd_city', { ph: [{ at: 14, v: 0, to: 0.7 }], labels: [{ at: 14, text: 'THĂNG LONG VẮNG NGƯỜI · KHÔNG CÓ LƯƠNG THỰC', y: 92, size: 36, max: 30, fill: R_ }] }, { mood: 'hungry' }),
  S(15, 15, 'dbd_city', { ph: [{ at: 15, v: 2.7 }], labels: [{ at: 15, text: 'SỨ GIẢ BỊ GIAM · MỘT NGƯỜI ĐÃ CHẾT', y: 960, size: 30, max: 40, fill: R_ }] }, { mood: 'grim' }),
  S(16, 16, 'banner', { icon: 'wave', glow: H.gold, lines: [{ at: 16, text: 'VƯỜN KHÔNG NHÀ TRỐNG', size: 58, max: 18 }, { at: 16, dl: 2.0, text: 'KẾ CỦA NHÀ TRẦN', size: 46, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(17, 18, 'triple', { rows: [{ at: 17, a: { icon: 'map', text: 'ĐẤT LẠ' }, b: { icon: 'cross', text: 'THIẾU LƯƠNG THỰC' } }, { at: 17, dl: 2.2, a: { icon: 'hourglass', text: 'NGÀY MỘT MỆT MỎI' }, b: { icon: 'target', text: 'THỜI CƠ PHẢN CÔNG' } }] }, { mood: 'hungry' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(19, 19, 'banner', { icon: 'hourglass', glow: H.red, lines: [{ at: 19, text: 'CHỈ GIỮ ĐƯỢC THĂNG LONG', size: 46, max: 20 }, { at: 19, dl: 2.0, text: 'KHOẢNG 9 NGÀY', size: 62, max: 18, fill: R_ }] }, { mood: 'grim' }),
  S(20, 22, 'dbd_camp', { ph: [{ at: 20, v: 0, to: 1.9 }, { at: 21, v: 1.9, to: 3.2 }, { at: 22, v: 3.2, to: 5.4 }], labels: [{ at: 20, text: 'CUỐI THÁNG 1/1258 · ĐÊM · BẾN ĐÔNG BỘ ĐẦU', y: 92, size: 36, max: 32, fill: G_ }, { at: 21, text: 'TẬP KÍCH ĐẠI BẢN DOANH GIẶC', y: 92, size: 42, max: 28, fill: G_ }, { at: 22, text: 'QUÂN MÔNG CỔ THUA TRẬN · MỞ ĐƯỜNG MÁU', y: 92, size: 38, max: 30, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(23, 23, 'warmap', { points: POINTS, pins: [{ at: 23, id: 'TL', col: H.gold, pulse: true, label: 'THĂNG LONG', size: 40 }], labels: [{ at: 23, text: 'QUÂN TRẦN TIẾN VÀO THĂNG LONG', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'lose' }),
  S(24, 24, 'warmap', { points: POINTS, pins: [{ at: 24, id: 'BH', col: H.red, label: 'BẠCH HẠC', size: 34 }], routes: [{ at: 24, a: 'TL', b: 'BH', col: '#e07a5a', bend: -0.2, w: 14, dur: 2.0, label: 'GIẶC TẤN CHẠY', lx: 70, ly: 0 }], labels: [{ at: 24, text: 'MÔNG CỔ THÁO CHẠY VỀ PHÍA BẮC', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(25, 25, 'victory', { stakes: false, labels: [{ at: 25, text: 'THĂNG LONG ĐƯỢC GIẢI PHÓNG', y: 930, size: 40, max: 28, fill: G_ }] }, { mood: 'lose' }),
  S(26, 26, 'lessons', { items: [{ at: 26, dl: 0.4, icon: 'flag', text: 'LUI ĐÚNG LÚC', edge: H.red, size: 56 }, { at: 26, dl: 2.0, icon: 'brain', text: 'GIỮ LỰC LƯỢNG', size: 52 }, { at: 26, dl: 3.6, icon: 'sword', text: 'PHẢN CÔNG KHI GIẶC YẾU', size: 40 }] }, { mood: 'lose' }),
  S(27, 27, 'events', { items: [{ at: 27, year: '1258', text: 'ĐÔNG BỘ ĐẦU · GIÀNH LẠI KINH THÀNH', icon: 'flag', col: G_, max: 22 }, { at: 27, dl: 2.4, year: '1285 · 1288', size: 36, text: 'NGUYÊN MÔNG TRỞ LẠI · VẪN THẤT BẠI', icon: 'ship', col: H.red, max: 18 }] }, { mood: 'lose' }),
  S(28, 28, 'endcard2', { l1: 'ĐÔNG BỘ ĐẦU 1258', l2: 'GIÀNH LẠI KINH THÀNH' }, { mood: 'lose', hosts: false }),
];
