// Scene plan: BÔ CÔ 1408. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '10', epLabel: 'TRẬN 10', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'giandinh', label: 'GIẢN ĐỊNH ĐẾ · HẬU TRẦN', col: '#f2c14e' }, R: { cast: 'mocthanh', label: 'MỘC THẠNH · QUÂN MINH', col: '#9fd4b8' } },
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
// bản đồ (sơ đồ minh họa): Ninh Bình (Hậu Trần), Bô Cô (Nam Định), Đông Quan (Thăng Long), Cổ Lộng, Vân Nam (bắc)
const POINTS = { NB: { x: 330, y: 700, t: 'NINH BÌNH' }, BC: { x: 560, y: 640, t: 'BÔ CÔ' }, DQ: { x: 330, y: 400, t: 'ĐÔNG QUAN' }, CL: { x: 520, y: 480, t: 'CỔ LỘNG' }, VN: { x: 130, y: 90, t: 'VÂN NAM' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1408', kicker: 'CUỐI NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'h', flagText: '明', labels: [{ at: 2, text: 'NHÀ HỒ SỤP ĐỔ · QUÂN MINH CHIẾM ĐÓNG', y: 92, size: 36, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'warmap', { points: POINTS, pins: [{ at: 3, id: 'NB', col: H.gold, pulse: true, label: 'NINH BÌNH', size: 38 }], labels: [{ at: 3, text: 'MỘT NGỌN CỜ KHÔI PHỤC NHÀ TRẦN DẤY LÊN', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'giandinh', expr: 'determined', pose: 'hips', name: 'GIẢN ĐỊNH ĐẾ', nameAt: 4, sub: 'TRẦN NGỖI · VUA HẬU TRẦN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'BÔ CÔ', bigSize: 130, stakes: false, year: '1408', sub: 'HẬU TRẦN ĐẠI PHÁ QUÂN MINH', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'banner', { icon: 'flag', glow: H.red, lines: [{ at: 6, text: 'NHÀ MINH CAI TRỊ', size: 56, max: 18 }, { at: 6, dl: 2.0, text: 'KHẮP NƯỚC TA', size: 50, max: 18, fill: R_ }] }, { mood: 'doom' }),
  S(7, 7, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 7, text: 'GIẢN ĐỊNH ĐẾ · TRẦN NGỖI', size: 46, max: 20 }, { at: 7, dl: 2.0, text: 'NHÂN DANH NHÀ TRẦN · DẤY BINH CHỐNG MINH', size: 36, max: 26, fill: G_ }] }, { mood: 'scheme' }),
  S(8, 8, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 8, text: 'ĐẶNG TẤT CẦM QUÂN', size: 54, max: 18 }, { at: 8, dl: 2.0, text: 'NGHĨA SĨ KÉO VỀ THEO', size: 46, max: 20, fill: G_ }] }, { mood: 'plot' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'NB', col: H.gold, label: 'NINH BÌNH', size: 32 }, { at: 9, id: 'DQ', col: H.red, pulse: true, label: 'ĐÔNG QUAN', size: 36 }], routes: [{ at: 9, a: 'NB', b: 'DQ', col: H.gold, bend: 0.2, w: 14, dur: 2.0, label: 'HẬU TRẦN', lx: -80, ly: 0 }], labels: [{ at: 9, text: 'QUÂN HẬU TRẦN TIẾN VỀ PHÍA BẮC · ĐÔNG QUAN', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch / thế trận =====
  S(10, 10, 'warmap', { points: POINTS, pins: [{ at: 10, id: 'VN', col: H.red, label: 'VÂN NAM', size: 34 }], routes: [{ at: 10, a: 'VN', b: 'BC', col: H.red, bend: 0.25, w: 14, dur: 2.4, label: 'MỘC THẠNH', lx: 90, ly: -10 }], labels: [{ at: 10, text: 'MỘC THẠNH TỪ VÂN NAM SANG TIẾP VIỆN', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'BC', col: H.red, pulse: true, label: 'BẾN BÔ CÔ', size: 40 }], zoom: { at: 11, to: 'BC', k: 1.6 }, labels: [{ at: 11, text: 'MỘC THẠNH HỢP VỚI LỮ NGHỊ · BÔ CÔ · NAM ĐỊNH', y: 92, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(12, 12, 'banner', { icon: 'target', glow: H.gold, lines: [{ at: 12, text: 'ĐÓN ĐÁNH NGAY', size: 58, max: 18 }, { at: 12, dl: 2.0, text: 'TẠI BẾN BÔ CÔ', size: 50, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 14, 'triple', { rows: [{ at: 13, a: { icon: 'ship', text: 'QUÂN THỦY' }, b: { icon: 'sword', text: 'QUÂN BỘ' } }, { at: 14, a: { icon: 'flag', text: 'HAI BÊN ĐỐI ĐẦU' }, b: { icon: 'target', text: 'TRẬN LỚN SẮP NỔ' } }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(15, 20, 'bc_river', { ph: [{ at: 15, v: 0.4, to: 1.4 }, { at: 16, v: 1.4, to: 2.6 }, { at: 17, v: 2.6, to: 3.4 }, { at: 18, v: 3.4, to: 4.2 }, { at: 19, v: 4.2, to: 5.0 }, { at: 20, v: 5.0, to: 5.4 }], labels: [{ at: 15, text: 'VUA ĐÍCH THÂN THÚC TRỐNG', y: 92, size: 42, max: 28, fill: G_ }, { at: 16, text: 'ĐẶNG TẤT CHỈ HUY · TỪ SÁNG ĐẾN CHIỀU', y: 92, size: 36, max: 30, fill: G_ }, { at: 18, text: 'QUÂN MINH BỊ ĐÁNH TAN · LỮ NGHỊ BỊ DIỆT', y: 92, size: 36, max: 30, fill: R_ }, { at: 19, text: 'MỘC THẠNH CHẠY VÀO THÀNH CỔ LỘNG', y: 92, size: 38, max: 28, fill: R_ }] }, { mood: 'crash', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(21, 21, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 21, text: 'BÔ CÔ', size: 70, max: 18 }, { at: 21, dl: 2.0, text: 'THẮNG LỢI LỚN CỦA HẬU TRẦN', size: 42, max: 24, fill: G_ }] }, { mood: 'lose' }),
  S(22, 23, 'triple', { rows: [{ at: 22, a: { icon: 'flag', text: 'VUA: ĐÁNH NGAY' }, b: { icon: 'target', text: 'TƯỚNG: DIỆT TÀN QUÂN' } }, { at: 23, a: { icon: 'cross', text: 'KHÔNG QUYẾT' }, b: { icon: 'wave', text: 'MẤT CƠ HỘI' } }] }, { mood: 'lose' }),
  S(24, 24, 'events', { items: [{ at: 24, year: '1409', text: 'VUA NGHE GIÈM PHA · GIẾT ĐẶNG TẤT, NGUYỄN CẢNH CHÂN', icon: 'cross', col: H.red, max: 22 }] }, { mood: 'lose' }),
  S(25, 26, 'events', { items: [{ at: 25, year: '1409', text: 'LẬP TRẦN QUÝ KHOÁNG · TRÙNG QUANG ĐẾ', icon: 'crown', col: G_, max: 24 }, { at: 26, dl: 0.2, year: 'SAU ĐÓ', size: 36, text: 'HẬU TRẦN MẤT HAI TƯỚNG GIỎI · SUY YẾU DẦN', icon: 'cross', col: H.red, max: 24 }] }, { mood: 'lose' }),
  S(27, 27, 'lessons', { items: [{ at: 27, dl: 0.4, icon: 'flag', text: 'ĐỒNG LÒNG', edge: H.red }, { at: 27, dl: 2.0, icon: 'cross', text: 'CHIA RẼ', size: 46 }] }, { mood: 'lose' }),
  S(28, 28, 'endcard2', { l1: 'BÔ CÔ 1408', l2: 'TRẬN THẮNG LỚN HẬU TRẦN' }, { mood: 'lose', hosts: false }),
];
