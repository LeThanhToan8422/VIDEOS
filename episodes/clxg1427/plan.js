// Scene plan: CHI LĂNG – XƯƠNG GIANG 1427. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '04', epLabel: 'TRẬN 04', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'leloi', label: 'LÊ LỢI · LAM SƠN', col: '#f2c14e' }, R: { cast: 'lieuthang', label: 'LIỄU THĂNG · NHÀ MINH', col: '#e59a8a' } },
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
// bản đồ: Quảng Tây (bắc), Vân Nam (tây bắc), Lạng Sơn, ải Chi Lăng, Xương Giang, Đông Quan
const POINTS = { QT: { x: 760, y: 50, t: 'QUẢNG TÂY' }, VN: { x: 140, y: 120, t: 'VÂN NAM' }, CL: { x: 640, y: 250, t: 'ẢI CHI LĂNG' }, XG: { x: 560, y: 380, t: 'XƯƠNG GIANG' }, DQ: { x: 300, y: 640, t: 'ĐÔNG QUAN' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1427', kicker: 'NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'h', flagText: '明', labels: [{ at: 2, text: 'VIỆN BINH NHÀ MINH KÉO VÀO NƯỚC TA', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'warmap', { points: POINTS, pins: [{ at: 3, id: 'DQ', col: H.red, pulse: true, label: 'ĐÔNG QUAN', size: 36 }], routes: [{ at: 3, a: 'QT', b: 'DQ', col: '#e07a5a', bend: 0.2, w: 14, dur: 2.0 }], labels: [{ at: 3, text: 'ĐẠO QUÂN CỨU VIỆN SỤP ĐỔ CHỈ TRONG THỜI GIAN NGẮN', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'doom' }),
  S(4, 4, 'hero', { cast: 'leloi', expr: 'determined', pose: 'hips', name: 'LÊ LỢI', nameAt: 4, sub: 'BÌNH ĐỊNH VƯƠNG · NGHĨA QUÂN LAM SƠN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'CHI LĂNG', stakes: false, year: '1427', sub: 'XƯƠNG GIANG · CẠM BẪY DIỆT VIỆN BINH', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'events', { items: [{ at: 6, year: '1418', text: 'LÊ LỢI DỰNG CỜ KHỞI NGHĨA Ở LAM SƠN', icon: 'flag', max: 20 }, { at: 6, dl: 2.6, year: 'MỤC TIÊU', size: 34, text: 'CHỐNG ÁCH ĐÔ HỘ NHÀ MINH', icon: 'sword', col: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 7, text: 'QUÂN LAM SƠN', size: 62, max: 18 }, { at: 7, dl: 2.0, text: 'CHUYỂN SANG PHẢN CÔNG', size: 50, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(8, 8, 'events', { items: [{ at: 8, year: 'CUỐI 1426', size: 40, text: 'THẮNG LỚN Ở TỐT ĐỘNG · CHÚC ĐỘNG', icon: 'sword', max: 20, col: G_ }] }, { mood: 'crash' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'DQ', col: H.red, pulse: true, label: 'ĐÔNG QUAN · NAY LÀ HÀ NỘI', size: 32 }], labels: [{ at: 9, text: 'QUÂN MINH CO VỀ THÀNH ĐÔNG QUAN · BỊ VÂY HÃM', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'scheme' }),
  S(10, 10, 'banner', { icon: 'hourglass', glow: H.red, lines: [{ at: 10, text: 'VƯƠNG THÔNG', size: 60, max: 18 }, { at: 10, dl: 2.0, text: 'CHỈ CÒN CHỜ VIỆN BINH', size: 48, max: 20, fill: R_ }] }, { mood: 'doom' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'QT', col: H.red, label: 'QUẢNG TÂY', size: 34 }, { at: 11, dl: 1.6, id: 'LS', col: H.red, label: 'LẠNG SƠN', size: 34 }], routes: [{ at: 11, a: 'QT', b: 'LS', col: H.red, bend: 0.2, w: 14, dur: 2.0, label: 'LIỄU THĂNG', lx: 40, ly: -10 }], labels: [{ at: 11, text: 'LIỄU THĂNG DẪN ĐẠI QUÂN TIẾN VÀO LẠNG SƠN', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(12, 12, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'VN', col: H.red, pulse: true, label: 'VÂN NAM', size: 34 }], routes: [{ at: 12, a: 'VN', b: 'DQ', col: '#e07a5a', bend: -0.2, w: 14, dur: 2.2, label: 'MỘC THẠNH', lx: 60, ly: 0 }], labels: [{ at: 12, text: 'MỘC THẠNH DẪN MỘT ĐẠO QUÂN KHÁC TỪ VÂN NAM', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch của Lê Lợi =====
  S(13, 13, 'triple', { rows: [{ at: 13, a: { icon: 'flag', text: 'VIỆN BINH MINH' }, b: { icon: 'cross', text: 'CHẶN TRƯỚC ĐÔNG QUAN' } }, { at: 13, dl: 2.2, a: { icon: 'hourglass', text: 'PHẢI ĐÁNH SỚM' }, b: { icon: 'target', text: 'DIỆT TRƯỚC KHI HỢP QUÂN' } }] }, { mood: 'scheme' }),
  S(14, 14, 'warmap', { points: POINTS, pins: [{ at: 14, id: 'CL', col: H.red, pulse: true, label: 'ẢI CHI LĂNG', size: 40 }], zoom: { at: 14, to: 'CL', k: 1.8 }, labels: [{ at: 14, text: 'THUNG LŨNG HIỂM TRỞ · NHIỀU ĐẦM LẦY', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(15, 15, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 15, text: 'LÊ SÁT · LƯU NHÂN CHÚ', size: 52, max: 18 }, { at: 15, dl: 2.2, text: 'QUÂN TINH NHUỆ MAI PHỤC TỪ TRƯỚC', size: 40, max: 24, fill: G_ }] }, { mood: 'scheme' }),
  S(16, 16, 'banner', { icon: 'flag', glow: H.gold, lines: [{ at: 16, text: 'TRẦN LỰU', size: 62, max: 18 }, { at: 16, dl: 2.0, text: 'GIẢ THUA ĐỂ DỤ ĐỊCH VÀO TRẬN', size: 44, max: 22, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(17, 21, 'valley', {
    ph: [{ at: 17, v: 0.2, to: 1 }, { at: 18, v: 1, to: 1.9 }, { at: 19, v: 1.9, to: 2.2 }, { at: 20, v: 2.2, to: 3.3 }, { at: 21, v: 3.3, to: 5.6 }],
    labels: [{ at: 17, text: 'LIỄU THĂNG TIẾN VÀO LẠNG SƠN', y: 92, size: 40, max: 28, fill: R_ }, { at: 18, text: 'QUÂN TA RÚT CHẠY · ĐỊCH CHỦ QUAN TRUY ĐUỔI', y: 92, size: 36, max: 32, fill: G_ }, { at: 19, text: 'DỒN VÀO ĐỒNG LẦY TRƯỚC ẢI CHI LĂNG', y: 92, size: 38, max: 30, fill: R_ }, { at: 20, text: 'PHỤC BINH ĐỔ RA TỪ BỐN PHÍA!', y: 92, size: 46, max: 24, fill: G_ }, { at: 21, text: 'QUÂN MINH SA LẦY · TAN RÃ', y: 92, size: 46, max: 24, fill: R_ }],
  }, { mood: 'crash', cam: CAM }),
  S(22, 22, 'hero', { cast: 'lieuthang', expr: 'smug', pose: 'hips', bg: 'smoke', name: 'LIỄU THĂNG', nameAt: 22, sub: '20.9 ÂM LỊCH 1427 · NÚI MÃ YÊN' }, { mood: 'lose' }),
  S(23, 25, 'poem', { title: 'BÌNH NGÔ ĐẠI CÁO', size: 30, lines: [{ at: 24, text: 'Ngày mười tám, trận Chi Lăng, Liễu Thăng thất thế;' }, { at: 25, text: 'Ngày hai mươi, trận Mã Yên, Liễu Thăng cụt đầu.' }], labels: [{ at: 23, text: 'BÌNH NGÔ ĐẠI CÁO · NGUYỄN TRÃI', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),
  S(26, 26, 'warmap', { points: POINTS, pins: [{ at: 26, id: 'VN', col: H.red, label: 'VÂN NAM', size: 32 }], routes: [{ at: 26, a: 'LS', b: 'VN', col: '#e07a5a', bend: 0.25, w: 14, dur: 1.8, label: 'MỘC THẠNH RÚT CHẠY', lx: 70, ly: 0 }], labels: [{ at: 26, text: 'MỘC THẠNH NGHE TIN · HOẢNG SỢ RÚT CHẠY', y: 940, size: 34, max: 32, fill: G_ }] }, { mood: 'plot' }),
  S(27, 27, 'warmap', { points: POINTS, pins: [{ at: 27, id: 'XG', col: H.red, pulse: true, label: 'XƯƠNG GIANG', size: 40 }], zoom: { at: 27, to: 'XG', k: 1.7 }, labels: [{ at: 27, text: 'QUÂN MINH CÒN LẠI BỊ VÂY ĐÁNH Ở XƯƠNG GIANG', y: 92, size: 34, max: 32, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(28, 28, 'events', { items: [{ at: 28, year: 'THÔI TỤ', size: 40, text: 'HOÀNG PHÚC · HAI TƯỚNG BỊ BẮT', icon: 'cross', col: H.red }, { at: 28, dl: 2.4, year: 'TAN VỠ', size: 38, text: 'ĐẠO VIỆN BINH BỊ DIỆT HOÀN TOÀN', icon: 'flag', col: G_ }] }, { mood: 'crash' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(29, 29, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 29, text: 'VƯƠNG THÔNG', size: 60, max: 18 }, { at: 29, dl: 2.0, text: 'XIN GIẢNG HÒA', size: 52, max: 18, fill: G_ }] }, { mood: 'lose' }),
  S(30, 30, 'date', { date: '10.12.1427', kicker: 'HỘI THỀ ĐÔNG QUAN', fleet: 'none' }, { mood: 'lose' }),
  S(31, 31, 'events', { items: [{ at: 31, year: '1427', text: 'LÊ LỢI CHO QUÂN MINH RÚT VỀ NƯỚC', icon: 'flag', col: G_ }, { at: 31, dl: 2.4, year: 'KẾT THÚC', size: 34, text: 'CHIẾN TRANH ĐƯỢC CHẤM DỨT', icon: 'scroll', col: G_ }] }, { mood: 'lose' }),
  S(32, 32, 'events', { items: [{ at: 32, year: '1428', text: 'LÊ LỢI LÊN NGÔI · LẬP NHÀ HẬU LÊ', icon: 'crown', col: G_ }] }, { mood: 'lose' }),
  S(33, 33, 'endcard2', { l1: 'CHI LĂNG 1427', l2: 'CHẤM DỨT ÁCH ĐÔ HỘ NHÀ MINH' }, { mood: 'lose', hosts: false }),
];
