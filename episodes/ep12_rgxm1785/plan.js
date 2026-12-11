// Scene plan: RẠCH GẦM – XOÀI MÚT 1785. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '12', epLabel: 'TRẬN 12', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'nguyenhue', label: 'NGUYỄN HUỆ · TÂY SƠN', col: '#f2c14e' }, R: { cast: 'chieutang', label: 'CHIÊU TĂNG · QUÂN XIÊM', col: '#e59a8a' } },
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
// bản đồ phía nam (nền bản đồ chung): Quy Nhơn (đông bắc), Xiêm (tây), Gia Định, Trà Tân, Mỹ Tho, Rạch Gầm – Xoài Mút (trên sông Tiền)
const POINTS = { QN: { x: 800, y: 280, t: 'QUY NHƠN' }, XM: { x: 110, y: 430, t: 'XIÊM' }, GD: { x: 420, y: 930, t: 'GIA ĐỊNH' }, TT: { x: 330, y: 780, t: 'TRÀ TÂN' }, MT: { x: 560, y: 850, t: 'MỸ THO' }, RG: { x: 720, y: 720, t: 'RẠCH GẦM – XOÀI MÚT' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1785', kicker: 'ĐẦU NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'rgxm_river', { ph: [{ at: 2, v: 0, to: 1.7 }], labels: [{ at: 2, text: 'THUYỀN CHIẾN XIÊM TIẾN TRÊN SÔNG TIỀN · NHẮM MỸ THO', y: 92, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'banner', { icon: 'target', glow: H.red, lines: [{ at: 3, text: 'MỘT CÁI BẪY', size: 58, max: 18 }, { at: 3, dl: 2.0, text: 'ĐÃ GIĂNG SẴN HAI BÊN BỜ SÔNG', size: 40, max: 26, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'nguyenhue', expr: 'determined', pose: 'hips', name: 'NGUYỄN HUỆ', nameAt: 4, sub: 'TƯỚNG TÂY SƠN · NGƯỜI GIĂNG BẪY' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'RẠCH GẦM', bigSize: 108, stakes: false, ships: false, year: '1785', sub: 'XOÀI MÚT · MAI PHỤC TRÊN SÔNG TIỀN', subAt: 5 }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'warmap', { points: POINTS, pins: [{ at: 6, id: 'QN', col: H.gold, label: 'QUY NHƠN', size: 30 }, { at: 6, id: 'GD', col: H.gold, pulse: true, label: 'GIA ĐỊNH', size: 36 }], routes: [{ at: 6, a: 'QN', b: 'GD', col: H.gold, bend: 0.25, w: 14, dur: 2.2, label: 'TÂY SƠN', lx: 60, ly: 0 }], labels: [{ at: 6, text: '1783 · TÂY SƠN CHIẾM GIA ĐỊNH · NGUYỄN ÁNH CHẠY TRỐN', y: 92, size: 32, max: 36, fill: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 7, text: 'NGUYỄN ÁNH', size: 58, max: 18 }, { at: 7, dl: 1.6, text: 'CẦU VIỆN VUA XIÊM', size: 52, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(8, 8, 'warmap', { points: POINTS, pins: [{ at: 8, id: 'XM', col: H.red, label: 'XIÊM', size: 36 }], routes: [{ at: 8, a: 'XM', b: 'GD', col: H.red, bend: -0.2, w: 14, dur: 2.4, label: 'CHIÊU TĂNG · CHIÊU SƯƠNG', lx: 200, ly: -30 }], labels: [{ at: 8, text: 'GIỮA 1784 · QUÂN XIÊM KÉO VÀO GIA ĐỊNH', y: 92, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'TT', col: H.red, pulse: true, label: 'TRÀ TÂN', size: 36 }, { at: 9, id: 'MT', col: H.gold, label: 'MỸ THO', size: 34 }], labels: [{ at: 9, text: 'QUÂN XIÊM ĐÓNG Ở TRÀ TÂN · GẦN MỸ THO', y: 92, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),
  S(10, 10, 'banner', { icon: 'cross', glow: H.red, lines: [{ at: 10, text: 'XIÊM CƯỚP BÓC DÂN LÀNH', size: 50, max: 18 }, { at: 10, dl: 2.0, text: 'NGƯỜI DÂN NGẢ THEO TÂY SƠN', size: 42, max: 22, fill: G_ }] }, { mood: 'doom' }),
  S(11, 11, 'warmap', { points: POINTS, pins: [{ at: 11, id: 'MT', col: H.gold, pulse: true, label: 'MỸ THO', size: 34 }], routes: [{ at: 11, a: 'QN', b: 'MT', col: H.gold, bend: 0.2, w: 14, dur: 2.2, label: 'NGUYỄN HUỆ', lx: 60, ly: 0 }], labels: [{ at: 11, text: 'CUỐI 1784 · NGUYỄN HUỆ VÀO NAM CHỈ HUY', y: 92, size: 34, max: 32, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch mai phục =====
  S(12, 12, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'MT', col: H.gold, pulse: true, label: 'MỸ THO', size: 36 }, { at: 12, id: 'TT', col: H.red, label: 'TRÀ TÂN', size: 30 }], labels: [{ at: 12, text: 'ĐẦU 1785 · NGUYỄN HUỆ ĐẾN MỸ THO', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(13, 13, 'banner', { icon: 'target', glow: H.gold, lines: [{ at: 13, text: 'KHÔNG ĐÁNH THẲNG', size: 54, max: 18 }, { at: 13, dl: 2.0, text: 'DỤ ĐỊCH VÀO BẪY', size: 56, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'triple', { rows: [{ at: 14, a: { icon: 'dagger', text: 'QUẤY PHÁ NHỎ LẺ' }, b: { icon: 'scroll', text: 'VỜ XIN GIẢNG HÒA' } }, { at: 14, dl: 2.4, a: { icon: 'brain', text: 'ĐỊCH CHỦ QUAN' }, b: { icon: 'target', text: 'TIẾN VÀO BẪY' } }] }, { mood: 'scheme' }),
  S(15, 15, 'warmap', { points: POINTS, pins: [{ at: 15, id: 'RG', col: H.gold, pulse: true, label: 'RẠCH GẦM – XOÀI MÚT', size: 34 }], zoom: { at: 15, to: 'RG', k: 1.6 }, labels: [{ at: 15, text: 'KHÚC SÔNG TIỀN LÀM TRẬN ĐỊA', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(16, 17, 'rgxm_river', { empty: true, tags: true, ph: [{ at: 16, v: 0 }, { at: 17, v: 1.9 }], labels: [{ at: 16, text: 'THỦY BINH GIẤU TRONG HAI RẠCH · CHỜ CHẶN HAI ĐẦU', y: 92, size: 32, max: 34, fill: G_ }, { at: 17, text: 'PHÁO BINH · BỘ BINH NẤP HAI BỜ VÀ CÙ LAO', y: 92, size: 32, max: 34, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(18, 22, 'rgxm_river', { ph: [{ at: 18, v: 0, to: 1.7 }, { at: 19, v: 1.7, to: 2.6 }, { at: 20, v: 2.6, to: 3.4 }, { at: 21, v: 3.4, to: 3.8 }, { at: 22, v: 3.8, to: 5.4 }], labels: [{ at: 18, text: 'QUÂN XIÊM RỜI TRÀ TÂN · LỌT VÀO TRẬN ĐỊA', y: 92, size: 34, max: 32, fill: R_ }, { at: 19, text: 'THỦY BINH TÂY SƠN CHẶN CẢ ĐẦU LẪN ĐUÔI', y: 92, size: 36, max: 30, fill: G_ }, { at: 20, text: 'PHÁO BINH · BỘ BINH BẮN DỒN VÀO GIỮA', y: 92, size: 36, max: 30, fill: G_ }, { at: 21, text: 'KHÔNG THỂ TIẾN · KHÔNG THỂ LUI', y: 92, size: 42, max: 26, fill: R_ }, { at: 22, text: 'GẦN NHƯ TOÀN BỘ CHIẾN THUYỀN XIÊM BỊ PHÁ HỦY', y: 92, size: 36, max: 30, fill: R_ }] }, { mood: 'crash', cam: CAM }),
  S(23, 23, 'warmap', { points: POINTS, pins: [{ at: 23, id: 'RG', col: H.red, label: 'RẠCH GẦM – XOÀI MÚT', size: 30 }], routes: [{ at: 23, a: 'RG', b: 'XM', col: H.red, bend: 0.3, w: 14, dur: 2.6, label: 'CHIÊU TĂNG · CHIÊU SƯƠNG', lx: 40, ly: -40 }], labels: [{ at: 23, text: 'TÀN QUÂN ĐI BỘ QUA CHÂN LẠP VỀ XIÊM', y: 92, size: 34, max: 32, fill: R_ }] }, { mood: 'lose' }),
  S(24, 24, 'banner', { icon: 'flag', glow: H.red, lines: [{ at: 24, text: 'NGUYỄN ÁNH BỎ CHẠY', size: 54, max: 18 }, { at: 24, dl: 2.0, text: 'CHỈ CÒN VÀI NGƯỜI THEO', size: 46, max: 22, fill: R_ }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(25, 25, 'rgxm_victory', { labels: [{ at: 25, text: 'CUỘC CAN THIỆP CỦA XIÊM BỊ CHẶN ĐỨNG', y: 880, size: 36, max: 30, fill: G_ }] }, { mood: 'lose' }),
  S(26, 26, 'banner', { icon: 'ship', glow: H.red, lines: [{ at: 26, text: 'NGUYỄN ÁNH', size: 56, max: 18 }, { at: 26, dl: 1.6, text: 'TRỐN SANG XIÊM', size: 54, max: 18, fill: R_ }] }, { mood: 'lose' }),
  S(27, 27, 'hero', { cast: 'nguyenhue', expr: 'happy', pose: 'cheer', name: 'NGUYỄN HUỆ', nameAt: 27, sub: 'TÊN TUỔI VANG KHẮP CẢ NƯỚC' }, { mood: 'lose' }),
  S(28, 28, 'events', { items: [{ at: 28, year: '1785', text: 'RẠCH GẦM – XOÀI MÚT · ĐÁNH BẠI QUÂN XIÊM', icon: 'ship', col: G_, max: 22 }, { at: 28, dl: 2.2, year: '1789', size: 36, text: 'ĐỐNG ĐA · ĐẠI PHÁ QUÂN THANH', icon: 'sword', col: H.red, max: 24 }] }, { mood: 'lose' }),
  S(29, 29, 'endcard2', { l1: 'RẠCH GẦM 1785', l2: 'MAI PHỤC TRÊN SÔNG TIỀN' }, { mood: 'lose', hosts: false }),
];
