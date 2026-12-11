// Scene plan: KHỞI NGHĨA HAI BÀ TRƯNG 40–43. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '06', epLabel: 'TRẬN 06', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'trungtrac', label: 'TRƯNG TRẮC · HAI BÀ TRƯNG', col: '#f2c14e' }, R: { cast: 'maviem', label: 'MÃ VIỆN · NHÀ HÁN', col: '#e59a8a' } },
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
// bản đồ (vị trí chỉ mang tính minh họa; vị trí chính xác của Lãng Bạc và Cấm Khê còn tranh cãi nên không ghi chi tiết)
const POINTS = { ML: { x: 420, y: 400, t: 'MÊ LINH' }, LB: { x: 660, y: 470, t: 'LÃNG BẠC' }, CK: { x: 250, y: 500, t: 'CẤM KHÊ' }, CC: { x: 300, y: 800, t: 'CỬU CHÂN' }, HAN: { x: 700, y: 70, t: 'NHÀ HÁN' }, N: { x: 330, y: 60, t: 'PHƯƠNG BẮC' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '40', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'hbt_rally', { labels: [{ at: 2, text: 'DỰNG CỜ KHỞI NGHĨA · ĐÁNH ĐUỔI THÁI THÚ', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'plot' }),
  S(3, 3, 'armada', { fleet: 'han', labels: [{ at: 3, text: 'ĐẠI QUÂN NHÀ HÁN KÉO SANG TRẢ THÙ', y: 92, size: 38, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(4, 4, 'hero', { cast: 'trungtrac', expr: 'determined', pose: 'hips', name: 'TRƯNG TRẮC', nameAt: 4, sub: 'CÙNG EM GÁI TRƯNG NHỊ' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'KHỞI NGHĨA', big: 'HAI BÀ TRƯNG', bigSize: 96, stakes: false, year: '40 – 43', sub: 'MÊ LINH · LÃNG BẠC', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'march', { side: 'h', flagText: '漢', labels: [{ at: 6, text: 'GIAO CHỈ DƯỚI ÁCH ĐÔ HỘ NHÀ ĐÔNG HÁN', y: 92, size: 36, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(7, 7, 'banner', { icon: 'dagger', glow: H.red, lines: [{ at: 7, text: 'THÁI THÚ TÔ ĐỊNH', size: 56, max: 18 }, { at: 7, dl: 2.0, text: 'THAM LAM · TÀN BẠO', size: 48, max: 20, fill: R_ }] }, { mood: 'doom' }),
  S(8, 8, 'date', { date: '40', kicker: 'MÙA XUÂN', fleet: 'none' }, { mood: 'scheme' }),
  S(9, 11, 'hbt_rally', { fleeAt: 11, labels: [{ at: 9, text: 'TRƯNG TRẮC · TRƯNG NHỊ DỰNG CỜ KHỞI NGHĨA', y: 92, size: 34, max: 34, fill: G_ }, { at: 10, text: 'CÁC THỦ LĨNH KHẮP NƠI HƯỞNG ỨNG', y: 92, size: 36, max: 32, fill: G_ }, { at: 11, text: 'TÔ ĐỊNH BỎ CHẠY VỀ PHƯƠNG BẮC', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'plot' }),
  S(12, 12, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'ML', col: H.gold, pulse: true, label: 'MÊ LINH', size: 34 }, { at: 12, id: 'CC', col: H.gold, label: 'CỬU CHÂN', size: 32 }], routes: [{ at: 12, a: 'ML', b: 'CC', col: H.gold, bend: 0.2, w: 14, dur: 1.8 }], labels: [{ at: 12, text: 'LAN SANG CỬU CHÂN VÀ NHẬT NAM', y: 940, size: 36, max: 32, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 13, 'banner', { icon: 'map', glow: H.gold, lines: [{ at: 13, text: '65 THÀNH ĐƯỢC LẤY LẠI', size: 52, max: 24 }, { at: 13, dl: 2.0, text: 'THEO SỬ CŨ', size: 46, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'hero', { cast: 'trungtrac', expr: 'proud', pose: 'hips', name: 'TRƯNG VƯƠNG', nameAt: 14, sub: 'TRƯNG TRẮC · ĐÓNG ĐÔ Ở MÊ LINH' }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(15, 15, 'banner', { icon: 'crown', col: H.red, glow: H.red, lines: [{ at: 15, text: 'VUA HÁN QUANG VŨ', size: 54, max: 18 }, { at: 15, dl: 2.0, text: 'KHÔNG CHỊU BỎ MẤT GIAO CHỈ', size: 42, max: 24, fill: R_ }] }, { mood: 'doom' }),
  S(16, 16, 'hero', { cast: 'maviem', expr: 'smug', pose: 'crossed', name: 'MÃ VIỆN', nameAt: 16, sub: 'PHỤC BA TƯỚNG QUÂN · NHÀ HÁN' }, { mood: 'doom' }),
  S(17, 17, 'warmap', { points: POINTS, pins: [{ at: 17, id: 'ML', col: H.gold, label: 'MÊ LINH', size: 32 }, { at: 17, id: 'LB', col: H.gold, pulse: true, label: 'LÃNG BẠC', size: 36 }], routes: [{ at: 17, a: 'ML', b: 'LB', col: H.gold, bend: 0.2, w: 14, dur: 1.8 }], labels: [{ at: 17, text: 'QUÂN HAI BÀ TỪ MÊ LINH KÉO RA ĐÓN ĐÁNH', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(18, 18, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 18, text: 'TƯƠNG TRUYỀN', size: 50, max: 18, fill: G_ }, { at: 18, dl: 1.6, text: 'NHIỀU NỮ TƯỚNG CÙNG CẦM QUÂN', size: 44, max: 22 }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(19, 20, 'hbt_clash', { ph: [{ at: 19, v: 0, to: 1.3 }, { at: 20, v: 1.3, to: 3.5 }], labels: [{ at: 19, text: 'NĂM 42 · LÃNG BẠC · HAI QUÂN GIAO CHIẾN', y: 92, size: 36, max: 30, fill: G_ }, { at: 20, text: 'NGHĨA QUÂN THẤT THẾ · NHIỀU THỦ LĨNH TAN RÃ', y: 92, size: 36, max: 30, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(21, 21, 'warmap', { points: POINTS, pins: [{ at: 21, id: 'LB', col: H.red, label: 'LÃNG BẠC', size: 32 }, { at: 21, id: 'CK', col: H.gold, pulse: true, label: 'CẤM KHÊ', size: 38 }], routes: [{ at: 21, a: 'LB', b: 'CK', col: H.gold, bend: 0.2, w: 14, dur: 1.8, label: 'LUI QUÂN', lx: 0, ly: -20 }], labels: [{ at: 21, text: 'LUI VỀ CẤM KHÊ · TIẾP TỤC CHỐNG CỰ', y: 940, size: 32, max: 40, fill: G_ }] }, { mood: 'lose' }),
  S(22, 22, 'warmap', { points: POINTS, pins: [{ at: 22, id: 'CK', col: H.gold, label: 'CẤM KHÊ', size: 34 }], routes: [{ at: 22, a: 'LB', b: 'CK', col: H.red, bend: -0.2, w: 14, dur: 1.6}], labels: [{ at: 22, text: 'MÃ VIỆN TRUY KÍCH TỚI CÙNG', y: 940, size: 36, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(23, 23, 'date', { date: '43', kicker: 'SANG NĂM', fleet: 'none' }, { mood: 'lose' }),
  S(24, 24, 'hbt_hat', { cast: 'trungtrac', labels: [{ at: 24, text: 'TƯƠNG TRUYỀN · SÔNG HÁT', y: 92, size: 40, max: 28, fill: G_ }] }, { mood: 'lose' }),
  S(25, 25, 'warmap', { points: POINTS, pins: [{ at: 25, id: 'CC', col: H.gold, pulse: true, label: 'CỬU CHÂN', size: 38 }], labels: [{ at: 25, text: 'CHỐNG CỰ ĐẾN CUỐI NĂM 43', y: 940, size: 36, max: 36, fill: G_ }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(26, 26, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 26, text: 'NGƯỜI VIỆT TỰ LÀM CHỦ', size: 52, max: 18 }, { at: 26, dl: 2.0, text: 'MẤY NĂM NGẮN NGỦI', size: 46, max: 20, fill: G_ }] }, { mood: 'lose' }),
  S(27, 27, 'march', { side: 'h', flagText: '漢', labels: [{ at: 27, text: 'NHÀ HÁN LẬP LẠI ÁCH ĐÔ HỘ', y: 92, size: 40, max: 28, fill: R_ }, { at: 27, dl: 2.2, slot: 1, text: 'HƠN 300 THỦ LĨNH BỊ ĐÀY SANG LINH LĂNG', y: 175, size: 32, max: 36, fill: R_ }] }, { mood: 'doom' }),
  S(28, 29, 'lessons', { items: [{ at: 28, dl: 0.4, icon: 'flag', text: 'KHỞI NGHĨA ĐẦU TIÊN', size: 52, edge: H.red }, { at: 29, dl: 0.2, icon: 'crown', text: 'DO PHỤ NỮ LÃNH ĐẠO', size: 52 }] }, { mood: 'lose' }),
  S(30, 30, 'banner', { icon: 'bronzedrum', glow: H.gold, lines: [{ at: 30, text: 'ĐỀN THỜ HAI BÀ', size: 56, max: 18 }, { at: 30, dl: 2.0, text: 'TƯỞNG NHỚ QUA BAO ĐỜI', size: 46, max: 22, fill: G_ }] }, { mood: 'lose' }),
  S(31, 31, 'endcard2', { l1: 'HAI BÀ TRƯNG · 40', l2: 'KHÁT VỌNG ĐỘC LẬP ĐẦU TIÊN' }, { mood: 'lose', hosts: false }),
];
