// Scene plan: CHƯƠNG DƯƠNG – HÀM TỬ 1285. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '05', epLabel: 'TRẬN 05', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'quangkhai', label: 'TRẦN QUANG KHẢI · NHÀ TRẦN', col: '#f2c14e' }, R: { cast: 'toado', label: 'TOA ĐÔ · QUÂN NGUYÊN', col: '#e59a8a' } },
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
// bản đồ: Lạng Sơn (bắc), Thăng Long, Chương Dương (phía nam Thăng Long, bên sông Hồng), Hàm Tử (cửa sông phía đông nam), Chiêm Thành (nam)
const POINTS = { TL: { x: 330, y: 380, t: 'THĂNG LONG' }, LS: { x: 620, y: 70, t: 'LẠNG SƠN' }, CD: { x: 360, y: 520, t: 'CHƯƠNG DƯƠNG' }, HT: { x: 640, y: 560, t: 'HÀM TỬ' }, CT: { x: 200, y: 930, t: 'CHIÊM THÀNH' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1285', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { labels: [{ at: 2, text: 'NGUYÊN MÔNG XÂM LƯỢC LẦN THỨ HAI · CHIẾM THĂNG LONG', y: 92, size: 36, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'warmap', { points: POINTS, pins: [{ at: 3, id: 'TL', col: H.red, pulse: true, label: 'THĂNG LONG', size: 38 }], labels: [{ at: 3, text: 'CHỈ VÀI THÁNG SAU · QUÂN TRẦN PHẢN CÔNG GIÀNH LẠI', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'hungdao', expr: 'determined', pose: 'hips', name: 'HƯNG ĐẠO VƯƠNG', nameAt: 4, sub: 'TRẦN QUỐC TUẤN · TỔNG CHỈ HUY QUÂN TRẦN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'CHƯƠNG DƯƠNG', bigSize: 104, stakes: false, year: '1285', sub: 'HÀM TỬ · GIÀNH LẠI KINH THÀNH', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'warmap', { points: POINTS, pins: [{ at: 6, id: 'LS', col: H.red, pulse: true, label: 'LẠNG SƠN', size: 34 }], routes: [{ at: 6, a: 'LS', b: 'TL', col: H.red, bend: 0.2, w: 14, dur: 2.2, label: 'THOÁT HOAN', lx: 40, ly: -10 }], labels: [{ at: 6, text: 'CUỐI 1284 · THOÁT HOAN TIẾN TỪ PHÍA BẮC', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(7, 7, 'warmap', { points: POINTS, pins: [{ at: 7, id: 'CT', col: H.red, label: 'CHIÊM THÀNH', size: 34 }], routes: [{ at: 7, a: 'CT', b: 'TL', col: '#e07a5a', bend: -0.2, w: 14, dur: 2.2, label: 'TOA ĐÔ', lx: 50, ly: 0 }], labels: [{ at: 7, text: 'TOA ĐÔ ĐÁNH RA TỪ PHÍA NAM · ĐỊNH HỢP QUÂN', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(8, 8, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 8, text: 'QUÂN TRẦN CHỦ ĐỘNG RÚT LUI', size: 54, max: 18 }, { at: 8, dl: 2.2, text: 'BẢO TOÀN LỰC LƯỢNG', size: 48, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(9, 9, 'date', { date: '1285', kicker: 'ĐẦU NĂM', fleet: 'none' }, { mood: 'doom' }),
  S(10, 10, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 10, text: 'VUA TÔI NHÀ TRẦN', size: 56, max: 18 }, { at: 10, dl: 2.0, text: 'CHƯA HỀ CHỊU THUA', size: 52, max: 18, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch phản công =====
  S(11, 12, 'triple', { rows: [{ at: 11, a: { icon: 'map', text: 'XA HẬU PHƯƠNG' }, b: { icon: 'cross', text: 'THIẾU LƯƠNG THỰC' } }, { at: 11, dl: 2.2, a: { icon: 'wave', text: 'KHÍ HẬU NÓNG ẨM' }, b: { icon: 'target', text: 'ĐÓ LÀ CƠ HỘI' } }] }, { mood: 'scheme' }),
  S(13, 13, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 13, text: 'KẾ HƯNG ĐẠO VƯƠNG', size: 56, max: 18 }, { at: 13, dl: 2.0, text: 'ĐÁNH HAI HƯỚNG · KHÔNG CHO HỢP QUÂN', size: 40, max: 26, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'warmap', { points: POINTS, pins: [{ at: 14, id: 'HT', col: H.gold, pulse: true, label: 'HÀM TỬ', size: 38 }], routes: [{ at: 14, a: 'CT', b: 'HT', col: '#e07a5a', bend: -0.2, w: 14, dur: 1.6, label: 'TOA ĐÔ', lx: 40, ly: 0 }], labels: [{ at: 14, text: 'PHÍA NAM · TRẦN NHẬT DUẬT · TRẦN QUỐC TOẢN · NGUYỄN KHOÁI', y: 940, size: 30, max: 38, fill: G_ }] }, { mood: 'scheme' }),
  S(15, 15, 'warmap', { points: POINTS, pins: [{ at: 15, id: 'CD', col: H.gold, pulse: true, label: 'CHƯƠNG DƯƠNG', size: 36 }, { at: 15, id: 'TL', col: H.red, label: 'THĂNG LONG', size: 32 }], routes: [{ at: 15, a: 'CD', b: 'TL', col: H.gold, bend: 0.2, w: 14, dur: 1.6 }], labels: [{ at: 15, text: 'PHÍA BẮC · TRẦN QUANG KHẢI CHỈ HUY QUÂN CHỦ LỰC', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(16, 17, 'riverbattle', { ph: [{ at: 16, v: 0.2, to: 2.0 }, { at: 17, v: 2.0, to: 3.0 }], labels: [{ at: 16, text: 'HÀM TỬ · QUÂN TA ĐÁNH BẠI ĐẠO QUÂN TOA ĐÔ', y: 92, size: 36, max: 32, fill: G_ }, { at: 17, text: 'TOA ĐÔ BUỘC PHẢI RÚT LUI', y: 92, size: 44, max: 26, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(18, 18, 'warmap', { points: POINTS, pins: [{ at: 18, id: 'CD', col: H.gold, pulse: true, label: 'CHƯƠNG DƯƠNG', size: 40 }], zoom: { at: 18, to: 'CD', k: 1.7 }, labels: [{ at: 18, text: 'MÙA HÈ 1285 · BẾN CHƯƠNG DƯƠNG · SÔNG HỒNG', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(19, 21, 'riverbattle', { ph: [{ at: 19, v: 0.8, to: 2.2 }, { at: 20, v: 2.2, to: 3.6 }, { at: 21, v: 3.6, to: 5.4 }], labels: [{ at: 19, text: 'THỦY QUÂN VÀ BỘ BINH TẤN CÔNG DỒN DẬP', y: 92, size: 38, max: 30, fill: G_ }, { at: 20, text: 'QUÂN NGUYÊN TAN VỠ · TOA ĐÔ TỬ TRẬN', y: 92, size: 40, max: 28, fill: R_ }, { at: 21, text: 'QUÂN TRẦN TIẾN VỀ THĂNG LONG', y: 92, size: 44, max: 26, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(22, 22, 'warmap', { points: POINTS, pins: [{ at: 22, id: 'TL', col: H.gold, pulse: true, label: 'THĂNG LONG', size: 38 }], routes: [{ at: 22, a: 'TL', b: 'LS', col: '#e07a5a', bend: -0.2, w: 14, dur: 2.0, label: 'THOÁT HOAN RÚT CHẠY', lx: 60, ly: 0 }], labels: [{ at: 22, text: 'THOÁT HOAN BỎ THÀNH · RÚT SANG BỜ BẮC SÔNG HỒNG', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'crash' }),
  S(23, 25, 'poem', { title: 'CHƯƠNG DƯƠNG · HÀM TỬ', size: 40, lines: [{ at: 24, text: 'Chương Dương cướp giáo giặc,' }, { at: 25, text: 'Hàm Tử bắt quân thù.' }], labels: [{ at: 23, text: 'TƯƠNG TRUYỀN · TRẦN QUANG KHẢI NGÂM THƠ', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(26, 26, 'victory', { stakes: false, labels: [{ at: 26, text: 'THĂNG LONG ĐƯỢC GIẢI PHÓNG', y: 930, size: 40, max: 28, fill: G_ }] }, { mood: 'lose' }),
  S(27, 27, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 27, text: 'ĐẢO NGƯỢC CỤC DIỆN', size: 58, max: 18 }, { at: 27, dl: 2.0, text: 'TỪ THẾ BỊ ĐỘNG SANG PHẢN CÔNG', size: 44, max: 24, fill: G_ }] }, { mood: 'lose' }),
  S(28, 28, 'lessons', { items: [{ at: 28, dl: 0.4, icon: 'flag', text: 'VUA TÔI', edge: H.red }, { at: 28, dl: 1.8, icon: 'sword', text: 'TOÀN DÂN' }, { at: 28, dl: 3.2, icon: 'brain', text: 'MỘT LÒNG', size: 46 }] }, { mood: 'lose' }),
  S(29, 29, 'events', { items: [{ at: 29, year: '1285', text: 'CHƯƠNG DƯƠNG · HÀM TỬ · GIÀNH LẠI KINH THÀNH', icon: 'flag', col: G_, max: 22 }, { at: 29, dl: 2.4, year: '1288', size: 36, text: 'QUÂN NGUYÊN TRỞ LẠI · THẤT BẠI Ở BẠCH ĐẰNG', icon: 'ship', col: H.red, max: 24 }] }, { mood: 'lose' }),
  S(30, 30, 'endcard2', { l1: 'CHƯƠNG DƯƠNG 1285', l2: 'GIÀNH LẠI KINH THÀNH' }, { mood: 'lose', hosts: false }),
];
