// Scene plan: NGỌC HỒI – ĐỐNG ĐA 1789. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '13', epLabel: 'TRẬN 13', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'quangtrung', label: 'QUANG TRUNG · QUÂN TÂY SƠN', col: '#f2c14e' }, R: { cast: 'tonsinghi', label: 'TÔN SĨ NGHỊ · QUÂN THANH', col: '#e59a8a' } },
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
// bản đồ: Lạng Sơn (cửa ải phía bắc), Thăng Long, Hà Hồi + Ngọc Hồi (phía nam Thăng Long), Tam Điệp (Ninh Bình), Phú Xuân (xa phía nam)
const POINTS = { LS: { x: 640, y: 70, t: 'LẠNG SƠN' }, TL: { x: 400, y: 330, t: 'THĂNG LONG' }, NH: { x: 470, y: 450, t: 'NGỌC HỒI' }, HH: { x: 250, y: 520, t: 'HÀ HỒI' }, TD: { x: 300, y: 700, t: 'TAM ĐIỆP' }, PX: { x: 560, y: 860, t: 'PHÚ XUÂN' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1789', kicker: 'TẾT KỶ DẬU', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'nhdd_march', { labels: [{ at: 2, text: 'QUÂN THANH ĂN TẾT · QUÂN TÂY SƠN BẤT NGỜ ẬP ĐẾN', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'doom', cam: { z: [1.02, 1.1] } }),
  S(3, 3, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 3, text: 'CHỈ TRONG VÀI NGÀY', size: 54, max: 18 }, { at: 3, dl: 2.0, text: 'QUÂN THANH TAN VỠ', size: 52, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'quangtrung', expr: 'determined', pose: 'hips', name: 'QUANG TRUNG', nameAt: 4, sub: 'NGUYỄN HUỆ · QUÂN TÂY SƠN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'NGỌC HỒI', bigSize: 120, stakes: false, year: '1789', sub: 'ĐỐNG ĐA · ĐẠI PHÁ QUÂN THANH', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'warmap', { points: POINTS, pins: [{ at: 6, id: 'LS', col: H.red, label: 'LẠNG SƠN', size: 32 }, { at: 6, id: 'TL', col: H.red, pulse: true, label: 'THĂNG LONG', size: 36 }], routes: [{ at: 6, a: 'LS', b: 'TL', col: H.red, bend: 0.2, w: 14, dur: 2.2, label: 'QUÂN THANH', lx: 40, ly: -10 }], labels: [{ at: 6, text: 'CUỐI 1788 · QUÂN THANH VÀO CHIẾM THĂNG LONG', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(7, 7, 'banner', { icon: 'crown', glow: H.red, lines: [{ at: 7, text: 'LÊ CHIÊU THỐNG', size: 56, max: 18 }, { at: 7, dl: 2.0, text: 'ĐƯỢC ĐƯA TRỞ LẠI NGÔI VUA', size: 42, max: 26, fill: R_ }] }, { mood: 'doom' }),
  S(8, 8, 'warmap', { points: POINTS, pins: [{ at: 8, id: 'TD', col: H.gold, pulse: true, label: 'TAM ĐIỆP', size: 38 }, { at: 8, id: 'TL', col: H.red, label: 'THĂNG LONG', size: 30 }], routes: [{ at: 8, a: 'TL', b: 'TD', col: G_, bend: -0.2, w: 14, dur: 2.0 }], labels: [{ at: 8, text: 'QUÂN TÂY SƠN LUI VỀ GIỮ PHÒNG TUYẾN TAM ĐIỆP', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'PX', col: H.gold, label: 'PHÚ XUÂN', size: 34 }, { at: 9, id: 'TD', col: H.gold, label: 'TAM ĐIỆP', size: 32 }], routes: [{ at: 9, a: 'PX', b: 'TD', col: G_, bend: 0.2, w: 14, dur: 2.2, label: 'QUANG TRUNG', lx: 60, ly: 0 }], labels: [{ at: 9, text: 'NGUYỄN HUỆ LÊN NGÔI · HIỆU QUANG TRUNG · RA BẮC', y: 330, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(10, 10, 'hero', { cast: 'tonsinghi', expr: 'smug', pose: 'hips', name: 'TÔN SĨ NGHỊ', nameAt: 10, sub: 'TƯỚNG CHỈ HUY QUÂN THANH · CHỦ QUAN' }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(11, 11, 'triple', { rows: [{ at: 11, a: { icon: 'flag', text: 'TIẾN QUÂN THẦN TỐC' }, b: { icon: 'target', text: 'ĐÚNG DỊP TẾT' } }, { at: 11, dl: 2.2, a: { icon: 'cross', text: 'QUÂN THANH LƠI LỎNG' }, b: { icon: 'sword', text: 'ĐÁNH BẤT NGỜ' } }] }, { mood: 'scheme' }),
  S(12, 12, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 12, text: 'THEO SÁCH · HẸN BA QUÂN', size: 44, max: 24 }, { at: 12, dl: 2.0, text: 'ĂN TẾT Ở THĂNG LONG MỒNG BẢY', size: 38, max: 28, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 13, 'warmap', { points: POINTS, pins: [{ at: 13, id: 'TD', col: H.gold, pulse: true, label: 'TAM ĐIỆP', size: 34 }, { at: 13, id: 'TL', col: H.red, label: 'THĂNG LONG', size: 32 }], routes: [{ at: 13, a: 'TD', b: 'HH', col: G_, bend: 0.25, w: 11, dur: 1.6 }, { at: 13, dl: 0.5, a: 'TD', b: 'NH', col: G_, bend: -0.1, w: 11, dur: 1.8 }, { at: 13, dl: 1.0, a: 'NH', b: 'TL', col: G_, bend: 0.1, w: 11, dur: 1.4 }], labels: [{ at: 13, text: 'CHIA NHIỀU ĐẠO · TIẾN NHANH', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'nhdd_fort', { mode: 'ngochoi', ph: [{ at: 14, v: 0, to: 1.9 }], labels: [{ at: 14, text: 'MŨI CHỦ LỰC · VOI CHIẾN · MỘC CHE ĐẠN', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme', cam: { z: [1.02, 1.1] } }),

  // ===== PHẦN 4 · Diễn biến =====
  S(15, 15, 'nhdd_march', { labels: [{ at: 15, text: 'ĐÊM GIAO THỪA · RỜI TAM ĐIỆP · TIẾN RA BẮC', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'plot', cam: { z: [1.02, 1.1] } }),
  S(16, 17, 'nhdd_fort', { mode: 'hahoi', ph: [{ at: 16, v: 0, to: 1.7 }, { at: 17, v: 1.7, to: 3.4 }], labels: [{ at: 16, text: 'ĐÊM MỒNG BA TẾT · VÂY ĐỒN HÀ HỒI · KÊU GỌI HÀNG', y: 92, size: 34, max: 34, fill: G_ }, { at: 17, text: 'QUÂN THANH ĐẦU HÀNG GẦN NHƯ KHÔNG ĐÁNH', y: 92, size: 36, max: 30, fill: R_ }] }, { mood: 'scheme', cam: { z: [1.02, 1.1] } }),
  S(18, 18, 'date', { date: '30.1.1789', kicker: 'SÁNG MỒNG NĂM TẾT', lunar: 'Tết Kỷ Dậu · đồn Ngọc Hồi', lunarAt: 18, fleet: 'none' }, { mood: 'plot' }),
  S(19, 19, 'nhdd_fort', { mode: 'ngochoi', ph: [{ at: 19, v: 0, to: 2.7 }], labels: [{ at: 19, text: 'NGỌC HỒI · MỘC RƠM ƯỚT · VOI CHIẾN XÔNG LÊN', y: 92, size: 36, max: 32, fill: G_ }] }, { mood: 'crash', cam: CAM }),
  S(20, 20, 'hero', { cast: 'quangtrung', expr: 'determined', pose: 'hips', bg: 'smoke', name: 'QUANG TRUNG', nameAt: 20, sub: 'CƯỠI VOI · ĐÍCH THÂN ĐỐC CHIẾN' }, { mood: 'crash' }),
  S(21, 21, 'nhdd_fort', { mode: 'ngochoi', ph: [{ at: 21, v: 2.7, to: 4.8 }], labels: [{ at: 21, text: 'ĐỒN NGỌC HỒI BỊ PHÁ', y: 92, size: 46, max: 26, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(22, 22, 'nhdd_fort', { mode: 'ngochoi', mound: true, ph: [{ at: 22, v: 1.8, to: 4.8 }], labels: [{ at: 22, text: 'ĐỐNG ĐA · CÁC ĐỒN QUANH THĂNG LONG TAN VỠ', y: 92, size: 34, max: 34, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(23, 23, 'nhdd_flee', { labels: [{ at: 23, text: 'TÔN SĨ NGHỊ BỎ CHẠY VỀ PHÍA BẮC', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'crash' }),
  S(24, 24, 'nhdd_city', { labels: [{ at: 24, text: 'NGAY TRONG NGÀY · QUANG TRUNG TIẾN VÀO THĂNG LONG', y: 92, size: 34, max: 34, fill: G_ }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(25, 25, 'warmap', { points: POINTS, pins: [{ at: 25, id: 'TL', col: H.gold, pulse: true, label: 'THĂNG LONG', size: 38 }], routes: [{ at: 25, a: 'TL', b: 'LS', col: H.red, bend: -0.2, w: 14, dur: 2.2, label: 'QUÂN THANH', lx: 60, ly: 0 }], labels: [{ at: 25, text: 'QUÂN THANH BỊ ĐÁNH BẬT KHỎI THĂNG LONG', y: 930, size: 32, max: 30, fill: G_ }] }, { mood: 'lose' }),
  S(26, 26, 'events', { items: [{ at: 26, year: '25.1', text: 'ĐÊM GIAO THỪA 1789 · XUẤT PHÁT TỪ TAM ĐIỆP', icon: 'flag', col: G_, max: 22 }, { at: 26, dl: 2.2, year: '30.1', text: 'MỒNG NĂM TẾT · VÀO THĂNG LONG', icon: 'sword', col: H.red, max: 22 }] }, { mood: 'lose' }),
  S(27, 27, 'banner', { icon: 'cross', glow: H.red, lines: [{ at: 27, text: 'ĐƯA NHÀ LÊ TRỞ LẠI', size: 52, max: 20 }, { at: 27, dl: 2.0, text: 'ĐÃ THẤT BẠI', size: 56, max: 18, fill: R_ }] }, { mood: 'lose' }),
  S(28, 28, 'banner', { icon: 'drum', glow: H.gold, lines: [{ at: 28, text: 'MỒNG NĂM TẾT · HỘI GÒ ĐỐNG ĐA', size: 40, max: 26 }, { at: 28, dl: 2.2, text: 'TƯỞNG NHỚ CHIẾN THẮNG', size: 46, max: 22, fill: G_ }] }, { mood: 'lose' }),
  S(29, 29, 'endcard2', { l1: 'NGỌC HỒI – ĐỐNG ĐA', l2: '1789 · ĐẠI PHÁ QUÂN THANH' }, { mood: 'lose', hosts: false }),
];
