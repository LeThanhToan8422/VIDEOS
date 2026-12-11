// Scene plan: LÊ HOÀN 981 · ĐẠI PHÁ QUÂN TỐNG. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '07', epLabel: 'TRẬN 07', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'lehoan', label: 'LÊ HOÀN · ĐẠI CỒ VIỆT', col: '#f2c14e' }, R: { cast: 'haunhanbao', label: 'HẦU NHÂN BẢO · QUÂN TỐNG', col: '#e59a8a' } },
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
// bản đồ: phương bắc (nước Tống), Lạng Sơn, ải Chi Lăng, cửa sông Bạch Đằng, biển
const POINTS = { BAC: { x: 470, y: 50, t: 'PHƯƠNG BẮC' }, LS: { x: 600, y: 140, t: 'LẠNG SƠN' }, CL: { x: 640, y: 270, t: 'VÙNG CHI LĂNG' }, BD: { x: 790, y: 565, t: 'CỬA BẠCH ĐẰNG' }, BIEN: { x: 960, y: 640, t: 'BIỂN' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '981', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'h', flagText: '宋', labels: [{ at: 2, text: 'NHÀ TỐNG ĐEM QUÂN SANG ĐÁNH NƯỚC TA', y: 92, size: 38, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'hero', { cast: 'lehoan', expr: 'determined', pose: 'hips', name: 'LÊ HOÀN', nameAt: 3, sub: 'VUA ĐẠI CỒ VIỆT · VỪA LÊN NGÔI' }, { mood: 'plot' }),
  S(4, 4, 'events', { items: [{ at: 4, year: '938', text: 'NGÔ QUYỀN · TRẬN KHÁC', icon: 'cross', col: R_, max: 20 }, { at: 4, dl: 1.8, year: '1288', size: 36, text: 'TRẦN HƯNG ĐẠO · TRẬN KHÁC', icon: 'cross', col: R_, max: 20 }, { at: 4, dl: 3.8, year: '981', text: 'LÊ HOÀN · QUÂN TỐNG · TRẬN NÀY', icon: 'flag', col: G_, max: 20 }], labels: [{ at: 4, dl: 3.8, text: 'KHÁC NĂM · KHÁC PHE · KHÁC TƯỚNG', y: 960, size: 34, max: 34, fill: G_ }] }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'LÊ HOÀN', bigSize: 120, stakes: false, year: '981', sub: 'ĐẠI PHÁ QUÂN TỐNG', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'events', { items: [{ at: 6, year: '968', text: 'ĐINH BỘ LĨNH THỐNG NHẤT ĐẤT NƯỚC', icon: 'flag', max: 20 }, { at: 6, dl: 2.4, year: 'QUỐC HIỆU', size: 34, text: 'ĐẠI CỒ VIỆT', icon: 'crown', col: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'events', { items: [{ at: 7, year: '979', text: 'VUA ĐINH TIÊN HOÀNG BỊ ÁM HẠI', icon: 'cross', col: R_, max: 20 }] }, { mood: 'doom' }),
  S(8, 8, 'banner', { icon: 'hourglass', glow: H.red, lines: [{ at: 8, text: 'CON NỐI NGÔI CÒN NHỎ', size: 54, max: 18 }, { at: 8, dl: 2.0, text: 'TRIỀU ĐÌNH RỐI REN', size: 52, max: 18, fill: R_ }] }, { mood: 'doom' }),
  S(9, 9, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 9, text: 'NHÀ TỐNG', size: 62, max: 18 }, { at: 9, dl: 1.8, text: 'TÍNH CHUYỆN ĐEM QUÂN SANG', size: 46, max: 20, fill: R_ }] }, { mood: 'doom' }),
  S(10, 10, 'events', { items: [{ at: 10, year: '980', text: 'LÊ HOÀN ĐƯỢC SUY TÔN LÊN NGÔI', icon: 'crown', col: G_, max: 20 }, { at: 10, dl: 2.8, year: 'TRƯỚC ĐÓ', size: 32, text: 'THẬP ĐẠO TƯỚNG QUÂN', icon: 'sword', col: G_ }] }, { mood: 'scheme' }),
  S(11, 11, 'hero', { cast: 'haunhanbao', expr: 'smug', pose: 'hips', name: 'HẦU NHÂN BẢO', nameAt: 11, sub: 'CHỈ HUY QUÂN TỐNG · THEO SỬ CŨ' }, { mood: 'doom' }),
  S(12, 12, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'LS', col: H.red, label: 'LẠNG SƠN', size: 32 }, { at: 12, dl: 1.4, id: 'BD', col: H.red, label: 'BẠCH ĐẰNG', size: 32 }], routes: [{ at: 12, a: 'BAC', b: 'LS', col: H.red, bend: 0.2, w: 14, dur: 1.6, label: 'ĐẠO BỘ', lx: 50, ly: 0 }, { at: 12, dl: 1.4, a: 'BIEN', b: 'BD', col: '#e07a5a', bend: -0.2, w: 14, dur: 1.4, label: 'ĐẠO THỦY', lx: 70, ly: -30 }], labels: [{ at: 12, text: 'QUÂN TỐNG CHIA HAI ĐẠO · THỦY VÀ BỘ', y: 940, size: 30, max: 40, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(13, 13, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 13, text: 'LÊ HOÀN', size: 64, max: 18 }, { at: 13, dl: 1.4, text: 'ĐÍCH THÂN CẦM QUÂN', size: 52, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'banner', { icon: 'map', glow: H.gold, lines: [{ at: 14, text: 'DỰA SÔNG NÚI HIỂM TRỞ', size: 50, max: 18 }, { at: 14, dl: 2.2, text: 'CHẶN GIẶC TRÊN SÔNG VÀ TRÊN BỘ', size: 40, max: 22, fill: G_ }] }, { mood: 'scheme' }),
  S(15, 15, 'triple', { rows: [{ at: 15, a: { icon: 'map', text: 'HAI ĐẠO XA NHAU' }, b: { icon: 'cross', text: 'KHÓ PHỐI HỢP' } }, { at: 15, dl: 2.6, a: { icon: 'hourglass', text: 'BỊ CẦM CHÂN' }, b: { icon: 'cross', text: 'HAO MÒN DẦN' } }] }, { mood: 'scheme' }),
  S(16, 16, 'banner', { icon: 'target', glow: H.gold, lines: [{ at: 16, text: 'DỤ ĐỊCH VÀO CHỖ HIỂM', size: 52, max: 18 }, { at: 16, dl: 2.0, text: 'TRẬN ĐỊA CHUẨN BỊ SẴN', size: 46, max: 20, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(17, 18, 'lh_river', { ph: [{ at: 17, v: 0.3, to: 1.2 }, { at: 18, v: 1.2, to: 2.7 }], labels: [{ at: 17, text: 'ĐẦU 981 · THỦY QUÂN TỐNG VÀO CỬA BẠCH ĐẰNG', y: 92, size: 36, max: 32, fill: R_ }, { at: 18, text: 'QUÂN TA CHẶN ĐÁNH · GIỮ CHÂN GIẶC TRÊN SÔNG', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(19, 19, 'warmap', { points: POINTS, pins: [{ at: 19, id: 'LS', col: H.red, label: 'LẠNG SƠN', size: 30 }, { at: 19, dl: 1.2, id: 'CL', col: H.red, pulse: true, label: 'VÙNG CHI LĂNG', size: 38 }], zoom: { at: 19, to: 'CL', k: 1.6 }, labels: [{ at: 19, text: 'THEO SỬ CŨ · ĐẠO BỘ QUÂN TỐNG TIẾN VÀO CHI LĂNG', y: 92, size: 32, max: 36, fill: R_ }] }, { mood: 'scheme' }),
  S(20, 20, 'lh_valley', { ph: [{ at: 20, v: 0.2, to: 3.3 }], labels: [{ at: 20, text: 'DỤ ĐỊCH VÀO CHỖ HIỂM · PHỤC BINH ĐỔ RA ĐÁNH!', y: 92, size: 38, max: 28, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(21, 21, 'events', { items: [{ at: 21, year: 'BỊ GIẾT', size: 40, text: 'HẦU NHÂN BẢO · CHỈ HUY QUÂN TỐNG', icon: 'cross', col: R_, max: 20 }, { at: 21, dl: 2.6, year: 'NƠI NGÃ', size: 36, text: 'SÁCH CHÉP KHÔNG GIỐNG NHAU', icon: 'scroll', col: G_ }] }, { mood: 'crash' }),
  S(22, 22, 'lh_valley', { ph: [{ at: 22, v: 3.3, to: 5.6 }], labels: [{ at: 22, text: 'MẤT CHỦ TƯỚNG · QUÂN TỐNG TAN VỠ', y: 92, size: 42, max: 26, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(23, 23, 'events', { items: [{ at: 23, year: 'BỊ BẮT', size: 40, text: 'QUÁCH QUÂN BIỆN · TRIỆU PHỤNG HUÂN', icon: 'cross', col: R_, max: 20 }] }, { mood: 'crash' }),
  S(24, 24, 'lh_river', { ph: [{ at: 24, v: 2.7, to: 4.6 }], labels: [{ at: 24, text: 'THỦY QUÂN TỐNG THÁO CHẠY RA BIỂN', y: 92, size: 42, max: 26, fill: G_ }] }, { mood: 'crash', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(25, 25, 'lh_victory', { stakes: false, labels: [{ at: 25, text: 'MÙA XUÂN 981 · TỐNG THẤT BẠI HOÀN TOÀN', y: 930, size: 38, max: 30, fill: G_ }] }, { mood: 'lose' }),
  S(26, 26, 'events', { items: [{ at: 26, year: 'VỀ SAU', size: 40, text: 'TRẢ HAI TƯỚNG BỊ BẮT · HAI NƯỚC GIAO HẢO', icon: 'scroll', col: G_, max: 20 }] }, { mood: 'lose' }),
  S(27, 27, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 27, text: 'NỀN ĐỘC LẬP ĐƯỢC GIỮ VỮNG', size: 46, max: 18 }, { at: 27, dl: 2.2, text: 'DO NHÀ ĐINH VỪA DỰNG NÊN', size: 42, max: 22, fill: G_ }] }, { mood: 'lose' }),
  S(28, 28, 'events', { items: [{ at: 28, year: '938', text: 'NGÔ QUYỀN', icon: 'ship', col: G_ }, { at: 28, dl: 2.2, year: '981', text: 'LÊ HOÀN', icon: 'flag', col: H.red }, { at: 28, dl: 4.0, year: '1288', size: 36, text: 'TRẦN HƯNG ĐẠO', icon: 'ship', col: G_ }], labels: [{ at: 28, text: 'MỘT DÒNG BẠCH ĐẰNG · BA THỜI', y: 960, size: 34, max: 36, fill: G_ }] }, { mood: 'lose' }),
  S(29, 29, 'endcard2', { l1: 'LÊ HOÀN 981', l2: 'ĐẠI PHÁ QUÂN TỐNG' }, { mood: 'lose', hosts: false }),
];
