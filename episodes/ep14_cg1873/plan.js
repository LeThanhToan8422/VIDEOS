// Scene plan: CẦU GIẤY 1873. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '14', epLabel: 'TRẬN 14', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'hoangtavien', label: 'HOÀNG TÁ VIÊM', col: '#f2c14e' }, R: { cast: 'garnier', label: 'FRANCIS GARNIER · PHÁP', col: '#8fb0e8' } },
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
// bản đồ: Hà Nội (bắc), Sơn Tây (tây bắc, quân Cờ Đen), Nam Kỳ (xa phía nam)
const POINTS = { HN: { x: 560, y: 330, t: 'HÀ NỘI' }, ST: { x: 340, y: 270, t: 'SƠN TÂY' }, NK: { x: 470, y: 800, t: 'NAM KỲ' }, DB: { x: 700, y: 440, t: 'ĐỒNG BẰNG SÔNG HỒNG' } };
const CAM = { z: [1.04, 1.12], shake: 4, pulse: { every: 0.4, amp: 0.035, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1873', kicker: '21 THÁNG 12', fleet: 'none' }, { mood: 'plot' }),
  S(2, 3, 'cg_field', { ph: [{ at: 2, v: 0, to: 1.0 }, { at: 3, v: 1.0, to: 1.7 }], labels: [{ at: 2, text: 'NGOÀI CỬA Ô CẦU GIẤY · PHÍA TÂY HÀ NỘI', y: 92, size: 36, max: 32, fill: G_ }, { at: 3, text: 'PHÍA TRƯỚC LÀ Ổ PHỤC KÍCH', y: 92, size: 42, max: 26, fill: R_ }] }, { mood: 'doom' }),
  S(4, 4, 'hero', { cast: 'garnier', expr: 'determined', pose: 'hips', name: 'FRANCIS GARNIER', nameAt: 4, sub: 'SĨ QUAN HẢI QUÂN PHÁP' }, { mood: 'doom' }),
  S(5, 5, 'banner', { icon: 'cross', glow: H.red, edge: H.red, lines: [{ at: 5, text: 'ÔNG SẼ KHÔNG TRỞ VỀ', size: 50, max: 24, fill: R_ }] }, { mood: 'doom' }),
  S(6, 6, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'CẦU GIẤY', bigSize: 116, stakes: false, year: '1873', sub: 'TRẬN CẦU GIẤY LẦN THỨ NHẤT', subAt: 6, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(7, 7, 'banner', { icon: 'crown', glow: H.gold, lines: [{ at: 7, text: 'NƯỚC ĐẠI NAM', size: 56, max: 18 }, { at: 7, dl: 2.0, text: 'TRIỀU VUA TỰ ĐỨC', size: 46, max: 22, fill: G_ }] }, { mood: 'plot' }),
  S(8, 8, 'warmap', { points: POINTS, pins: [{ at: 8, id: 'NK', col: '#8fb0e8', pulse: true, label: 'NAM KỲ', size: 34 }, { at: 8, dl: 1.6, id: 'HN', col: H.red, label: 'HÀ NỘI', size: 34 }], routes: [{ at: 8, dl: 1.0, a: 'NK', b: 'HN', col: '#8fb0e8', bend: -0.2, w: 14, dur: 2.6, label: 'GARNIER', lx: 100, ly: 0 }], labels: [{ at: 8, text: 'GARNIER MANG QUÂN TỪ NAM KỲ RA BẮC', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'doom' }),
  S(9, 9, 'cg_wall', { ph: [{ at: 9, v: 0, to: 1.6 }], labels: [{ at: 9, text: '20 THÁNG 11 · THÀNH HÀ NỘI THẤT THỦ', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(10, 10, 'banner', { icon: 'cross', glow: H.red, edge: H.red, lines: [{ at: 10, text: 'NGUYỄN TRI PHƯƠNG', size: 52, max: 18 }, { at: 10, dl: 2.0, text: 'BỊ THƯƠNG NẶNG · BỊ BẮT', size: 42, max: 24, fill: R_ }] }, { mood: 'lose' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'HN', col: H.red, pulse: true, label: 'HÀ NỘI', size: 34 }, { at: 11, dl: 1.2, id: 'DB', col: '#8fb0e8', label: 'CÁC TỈNH ĐỒNG BẰNG', size: 28 }], labels: [{ at: 11, text: 'CHIẾM THÊM NHIỀU TỈNH ĐỒNG BẰNG SÔNG HỒNG', y: 940, size: 32, max: 36, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(12, 12, 'hero', { cast: 'hoangtavien', expr: 'determined', pose: 'hips', name: 'HOÀNG TÁ VIÊM', nameAt: 12, sub: 'TIẾT CHẾ QUÂN VỤ BẮC KỲ · HOÀNG KẾ VIÊM' }, { mood: 'plot' }),
  S(13, 13, 'warmap', { points: POINTS, pins: [{ at: 13, id: 'ST', col: '#d9d9e0', pulse: true, label: 'SƠN TÂY', size: 34 }, { at: 13, dl: 1.0, id: 'HN', col: H.red, label: 'HÀ NỘI', size: 34 }], routes: [{ at: 13, dl: 1.0, a: 'ST', b: 'HN', col: G_, bend: 0.2, w: 14, dur: 2.4, label: 'LƯU VĨNH PHÚC', lx: 0, ly: -50 }], labels: [{ at: 13, text: 'LƯU VĨNH PHÚC · QUÂN CỜ ĐEN · NGƯỜI HOA', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'triple', { rows: [{ at: 14, a: { icon: 'scroll', text: 'SỨ THẦN THƯƠNG THUYẾT' }, b: { icon: 'flag', text: 'QUÂN TA TIẾN SÁT HÀ NỘI' } }] }, { mood: 'scheme' }),
  S(15, 15, 'cg_field', { nofr: true, ph: [{ at: 15, v: 1.6, to: 1.9 }], labels: [{ at: 15, text: 'NHỬ ĐỊCH RA KHỎI THÀNH · ĐÁNH Ở NƠI MAI PHỤC', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(16, 16, 'cg_wall', { ph: [{ at: 16, v: 1.7, to: 3.0 }], labels: [{ at: 16, text: '21 THÁNG 12 · QUÂN TA VÀ CỜ ĐEN TIẾN SÁT THÀNH', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(17, 17, 'cg_wall', { ph: [{ at: 17, v: 3.0, to: 4.3 }], labels: [{ at: 17, text: 'ĐẠI BÁC TRÊN THÀNH ĐẨY LÙI', y: 92, size: 42, max: 28, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(18, 18, 'cg_field', { ph: [{ at: 18, v: 0, to: 1.1 }], labels: [{ at: 18, text: 'GARNIER DẪN MỘT NHÓM NHỎ ĐUỔI THEO', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash' }),
  S(19, 19, 'cg_field', { ph: [{ at: 19, v: 1.1, to: 2.2 }], labels: [{ at: 19, text: 'ĐỒNG RUỘNG · BỤI TRE · Ổ PHỤC KÍCH', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(20, 20, 'cg_field', { ph: [{ at: 20, v: 2.2, to: 3.2 }], labels: [{ at: 20, text: 'GARNIER NGÃ XUỐNG GẦN CHÂN ĐÊ LA THÀNH', y: 92, size: 38, max: 30, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(21, 21, 'cg_field', { ph: [{ at: 21, v: 3.2, to: 4.6 }], labels: [{ at: 21, text: "BALNY D'AVRICOURT TỬ TRẬN GẦN ĐỀN VOI PHỤC", y: 92, size: 34, max: 34, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(22, 22, 'banner', { icon: 'cross', glow: H.red, edge: H.red, lines: [{ at: 22, text: 'QUÂN PHÁP MẤT CHỈ HUY', size: 52, max: 18, fill: R_ }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(23, 23, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 23, text: 'TIN GARNIER CHẾT', size: 54, max: 18 }, { at: 23, dl: 2.0, text: 'GÂY CHẤN ĐỘNG', size: 46, max: 22, fill: G_ }] }, { mood: 'lose' }),
  S(24, 24, 'triple', { rows: [{ at: 24, a: { icon: 'cross', text: 'KHÔNG TIẾN CÔNG NỮA' }, b: { icon: 'scroll', text: 'HAI BÊN THƯƠNG NGHỊ' } }] }, { mood: 'lose' }),
  S(25, 25, 'warmap', { points: POINTS, pins: [{ at: 25, id: 'HN', col: H.red, label: 'HÀ NỘI', size: 34 }, { at: 25, id: 'NK', col: '#8fb0e8', label: 'NAM KỲ', size: 34 }], routes: [{ at: 25, a: 'HN', b: 'NK', col: '#8fb0e8', bend: 0.2, w: 14, dur: 2.4, label: 'QUÂN PHÁP RÚT', lx: 100, ly: 0 }], labels: [{ at: 25, text: 'NĂM 1874 · QUÂN PHÁP RÚT KHỎI HÀ NỘI', y: 940, size: 34, max: 34, fill: G_ }] }, { mood: 'lose' }),
  S(26, 27, 'events', { items: [{ at: 26, year: '1874', text: 'HÒA ƯỚC GIÁP TUẤT · 15 THÁNG 3', icon: 'scroll', col: G_, max: 22 }, { at: 27, year: '1874', text: 'NAM KỲ THUỘC PHÁP · MỞ SÔNG HỒNG', icon: 'map', col: H.red, max: 22 }] }, { mood: 'lose' }),
  S(28, 28, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 28, text: 'NĂM 1883 · PHÁP TRỞ LẠI', size: 46, max: 20 }, { at: 28, dl: 2.0, text: 'LẠI THUA NGAY TẠI CẦU GIẤY', size: 40, max: 26, fill: G_ }] }, { mood: 'lose' }),
  S(29, 29, 'endcard2', { l1: 'CẦU GIẤY 1873', l2: 'PHỤC KÍCH BUỘC PHÁP RỜI HÀ NỘI' }, { mood: 'lose', hosts: false }),
];
