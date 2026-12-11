// Scene plan: ĐIỆN BIÊN PHỦ 1954. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '15', epLabel: 'TRẬN 15', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'vonguyengiap', label: 'VÕ NGUYÊN GIÁP · VIỆT NAM', col: '#f2c14e' }, R: { cast: 'decastries', label: 'DE CASTRIES · PHÁP', col: '#9fb6e0' } },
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
const CAM = { z: [1.04, 1.12], shake: 3, pulse: { every: 0.5, amp: 0.025, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'dbp_date', { date: '1954', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'dbp_valley', { ph: [{ at: 2, v: 0, to: 1.8 }], labels: [{ at: 2, text: 'LÒNG CHẢO MƯỜNG THANH', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot' }),
  S(3, 3, 'dbp_hero', { cast: 'decastries', expr: 'smug', pose: 'hips', name: 'CHRISTIAN DE CASTRIES', nameAt: 3, sub: 'CHỈ HUY PHÍA PHÁP' }, { mood: 'plot' }),
  S(4, 4, 'dbp_hero', { cast: 'vonguyengiap', expr: 'determined', pose: 'hips', name: 'VÕ NGUYÊN GIÁP', nameAt: 4, sub: 'ĐẠI TƯỚNG · CHỈ HUY CHIẾN DỊCH' }, { mood: 'scheme' }),
  S(5, 5, 'dbp_title', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'ĐIỆN BIÊN PHỦ', bigSize: 96, stakes: false, year: '1954', sub: '13/3 – 7/5/1954', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 7, 'dbp_valley', { ph: [{ at: 6, v: 0.2, to: 1.6 }, { at: 7, v: 1.6, to: 2.0 }], labels: [{ at: 6, text: 'LÒNG CHẢO GIỮA NÚI RỪNG', y: 92, size: 40, max: 28, fill: G_ }, { at: 7, text: 'CỨ ĐIỂM DÀY ĐẶC · CÓ SÂN BAY TIẾP TẾ', y: 92, size: 36, max: 30, fill: '#9fb6e0' }] }, { mood: 'plot' }),
  S(8, 8, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 8, text: 'ĐỊNH ĐÁNH NHANH', size: 54, max: 18 }, { at: 8, dl: 2.0, text: 'THẮNG NHANH', size: 62, max: 18, fill: G_ }] }, { mood: 'plot' }),
  S(9, 9, 'banner', { icon: 'hourglass', glow: H.gold, lines: [{ at: 9, text: '26/1/1954', size: 80, max: 18, fill: G_ }, { at: 9, dl: 2.0, text: 'HOÃN CUỘC TIẾN CÔNG', size: 48, max: 22 }] }, { mood: 'scheme' }),
  S(10, 10, 'triple', { rows: [{ at: 10, a: { icon: 'target', text: 'CỨ ĐIỂM RẤT MẠNH' }, b: { icon: 'map', text: 'ĐỊA HÌNH TRỐNG TRẢI' } }, { at: 10, dl: 2.4, a: { icon: 'cross', text: 'ĐÁNH NHANH CHƯA CHẮC THẮNG' }, b: { icon: 'brain', text: 'CÂN NHẮC LẠI' } }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(11, 11, 'banner', { icon: 'brain', glow: H.gold, lines: [{ at: 11, text: 'PHƯƠNG CHÂM MỚI', size: 46, max: 20 }, { at: 11, dl: 1.8, text: 'ĐÁNH CHẮC, TIẾN CHẮC', size: 58, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(12, 14, 'dbp_guns', { ph: [{ at: 12, v: 0, to: 1.2 }, { at: 13, v: 1.2, to: 2.6 }, { at: 14, v: 2.6, to: 3.8 }], labels: [{ at: 12, text: 'PHÁO KÉO RA KHỎI TRẬN ĐỊA', y: 92, size: 38, max: 28, fill: G_ }, { at: 13, text: 'KÉO PHÁO BẰNG SỨC NGƯỜI VƯỢT NÚI', y: 92, size: 36, max: 30, fill: G_ }, { at: 14, text: 'TRẬN ĐỊA PHÁO GIẤU KÍN TRÊN SƯỜN NÚI', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(15, 15, 'dbp_valley', { ph: [{ at: 15, v: 2.5, to: 3.5 }], labels: [{ at: 15, text: '13/3/1954 · MỞ MÀN Ở HIM LAM', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(16, 16, 'dbp_valley', { ph: [{ at: 16, v: 3.5, to: 4.1 }], labels: [{ at: 16, text: 'HÔM SAU · CỤM CỨ ĐIỂM ĐỘC LẬP', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(17, 17, 'dbp_valley', { ph: [{ at: 17, v: 4.1, to: 4.8 }], labels: [{ at: 17, text: '30/3 · ĐỢT HAI · CÁC ĐỒI BAO QUANH', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(18, 18, 'dbp_valley', { ph: [{ at: 18, v: 4.8, to: 5.9 }], labels: [{ at: 18, text: 'ĐÀO HÀO · SIẾT DẦN VÒNG VÂY', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(19, 19, 'banner', { icon: 'target', glow: H.red, lines: [{ at: 19, text: 'TỪ 1/5/1954', size: 62, max: 18, fill: G_ }, { at: 19, dl: 1.8, text: 'ĐỢT TIẾN CÔNG THỨ BA', size: 50, max: 22 }] }, { mood: 'crash' }),
  S(20, 20, 'dbp_valley', { ph: [{ at: 20, v: 5.8, to: 6.8 }], labels: [{ at: 20, text: 'CHIỀU 7/5/1954 · MƯỜNG THANH', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'lose', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(21, 21, 'dbp_end', { labels: [{ at: 21, text: 'THẮNG LỢI SAU 56 NGÀY ĐÊM', y: 905, size: 38, max: 34, fill: G_ }] }, { mood: 'lose' }),
  S(22, 22, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 22, text: '8/5/1954', size: 80, max: 18, fill: G_ }, { at: 22, dl: 2.0, text: 'HỘI NGHỊ GIƠ-NE-VƠ VỀ ĐÔNG DƯƠNG', size: 40, max: 24 }] }, { mood: 'lose' }),
  S(23, 23, 'events', { items: [{ at: 23, year: '1954', text: 'ĐIỆN BIÊN PHỦ · TRẬN ĐÁNH QUYẾT ĐỊNH CUỘC KHÁNG CHIẾN CHỐNG PHÁP', icon: 'target', col: G_, max: 24 }] }, { mood: 'lose' }),
  S(24, 24, 'lessons', { items: [{ at: 24, dl: 0.4, icon: 'brain', text: 'MỘT QUYẾT ĐỊNH KHÓ', edge: H.red, size: 50 }, { at: 24, dl: 2.2, icon: 'hourglass', text: 'BIẾT DỪNG LẠI', size: 54 }, { at: 24, dl: 4.0, icon: 'target', text: 'ĐÁNH CHẮC, TIẾN CHẮC', size: 46 }] }, { mood: 'lose' }),
  S(25, 25, 'dbp_endcard', { l1: 'ĐIỆN BIÊN PHỦ 1954', l2: 'CHẮC THẮNG MỚI ĐÁNH' }, { mood: 'lose', hosts: false }),
];
