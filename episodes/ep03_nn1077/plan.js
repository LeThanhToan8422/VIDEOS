// Scene plan: NHƯ NGUYỆT 1077. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '03', epLabel: 'TRẬN 03', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'lythuongkiet', label: 'LÝ THƯỜNG KIỆT', col: '#f2c14e' }, R: { cast: 'quachquy', label: 'QUÁCH QUỲ · NHÀ TỐNG', col: '#e59a8a' } },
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
// bản đồ: Ung Châu (Quảng Tây) ở phía bắc, Khâm/Liêm ven biển phía đông bắc, Như Nguyệt trên sông Cầu phía đông bắc Thăng Long
const POINTS = { UNG: { x: 700, y: 60, t: 'UNG CHÂU' }, KL: { x: 840, y: 250, t: 'KHÂM · LIÊM' }, NN: { x: 430, y: 520, t: 'NHƯ NGUYỆT' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1077', kicker: 'ĐẦU NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'h', labels: [{ at: 2, text: 'ĐẠI QUÂN NHÀ TỐNG TIẾN GẦN THĂNG LONG', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(3, 4, 'nnline', { ph: [{ at: 3, v: 0 }], wallAt: 3, labels: [{ at: 3, text: 'BỊ CHẶN LẠI · CHỈ BỞI MỘT DÒNG SÔNG', y: 92, size: 40, max: 28, fill: G_ }, { at: 4, text: 'SÔNG NHƯ NGUYỆT · MỘT ĐOẠN CỦA SÔNG CẦU', y: 92, size: 38, max: 30 }] }, { mood: 'plot' }),
  S(5, 5, 'hero', { cast: 'lythuongkiet', expr: 'determined', pose: 'hips', name: 'LÝ THƯỜNG KIỆT', nameAt: 5, sub: 'THÁI ÚY NHÀ LÝ · NGƯỜI GIỮ CHIẾN TUYẾN' }, { mood: 'plot' }),
  S(6, 6, 'poem', { lines: [], labels: [{ at: 6, text: 'MỘT BÀI THƠ KHẲNG ĐỊNH CHỦ QUYỀN NƯỚC NAM', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'NHƯ NGUYỆT', year: '1077', sub: 'DÒNG SÔNG CHẶN ĐỨNG QUÂN TỐNG', subAt: 7, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(8, 8, 'events', { items: [{ at: 8, year: '1072', text: 'LÝ NHÂN TÔNG LÊN NGÔI KHI MỚI 7 TUỔI', icon: 'crown', max: 20 }, { at: 8, dl: 2.6, year: 'THÁI ÚY', size: 34, text: 'LÝ THƯỜNG KIỆT PHÒ TÁ TRIỀU ĐÌNH', icon: 'sword', col: G_ }] }, { mood: 'plot' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'UNG', col: H.red, pulse: true, label: 'UNG CHÂU', size: 36 }], labels: [{ at: 9, text: 'NHÀ TỐNG CHUẨN BỊ ĐEM QUÂN ĐÁNH ĐẠI VIỆT', y: 940, size: 36, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(10, 10, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 10, text: 'TIÊN PHÁT CHẾ NHÂN', size: 60, max: 18 }, { at: 10, dl: 2.2, text: 'ĐÁNH TRƯỚC ĐỂ CHẶN THẾ GIẶC', size: 48, max: 20, fill: G_ }] }, { mood: 'scheme' }),
  S(11, 13, 'warmap', {
    points: POINTS,
    pins: [{ at: 11, id: 'KL', col: H.red, label: 'KHÂM · LIÊM', size: 34 }, { at: 12, id: 'UNG', col: H.red, pulse: true, label: 'UNG CHÂU', size: 34 }],
    routes: [{ at: 11, dl: 0.4, a: 'VK', b: 'KL', col: H.red, bend: 0.2, w: 14, dur: 2.0 }, { at: 12, dl: 0.2, a: 'LS', b: 'UNG', col: H.red, bend: -0.2, w: 14, dur: 1.8 }],
    labels: [{ at: 11, text: 'CUỐI 1075 · HẠ CHÂU KHÂM VÀ CHÂU LIÊM', y: 940, size: 36, max: 30, fill: G_ }, { at: 12, text: 'VÂY HÃM THÀNH UNG CHÂU · HƠN 40 NGÀY', y: 940, size: 36, max: 30, fill: G_ }, { at: 13, text: 'KẾ HOẠCH XÂM LƯỢC CỦA TỐNG BỊ ĐẢO LỘN', y: 940, size: 36, max: 30, fill: G_ }],
  }, { mood: 'scheme' }),
  S(14, 14, 'hero', { cast: 'quachquy', expr: 'smug', pose: 'hips', name: 'QUÁCH QUỲ', nameAt: 14, sub: 'CHỦ SOÁI NHÀ TỐNG · PHÓ TƯỚNG TRIỆU TIẾT' }, { mood: 'doom' }),
  S(15, 15, 'warmap', { points: POINTS, pins: [{ at: 15, id: 'NN', col: H.red, pulse: true, label: 'NHƯ NGUYỆT', size: 36 }], routes: [{ at: 15, a: 'UNG', b: 'LS', col: '#e07a5a', bend: -0.2, w: 14, dur: 1.2 }, { at: 15, dl: 1.0, a: 'LS', b: 'NN', col: '#e07a5a', bend: 0.2, w: 14, dur: 1.6 }], labels: [{ at: 15, text: 'ĐẦU 1077 · QUÂN TỐNG TIẾN VÀO ĐẠI VIỆT', y: 940, size: 36, max: 30, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch của Lý Thường Kiệt =====
  S(16, 16, 'triple', { rows: [{ at: 16, a: { icon: 'flag', text: 'ĐẠI QUÂN TỐNG' }, b: { icon: 'cross', text: 'KHÔNG ĐỐI ĐẦU TRỰC DIỆN' } }, { at: 16, dl: 2.2, a: { icon: 'wave', text: 'CHỌN MỘT DÒNG SÔNG' }, b: { icon: 'target', text: 'LẬP TRẬN ĐỊA PHÒNG THỦ' } }] }, { mood: 'scheme' }),
  S(17, 17, 'warmap', { points: POINTS, pins: [{ at: 17, id: 'NN', col: H.red, pulse: true, label: 'NHƯ NGUYỆT', size: 40 }], zoom: { at: 17, to: 'NN', k: 1.8 }, labels: [{ at: 17, text: 'CON ĐƯỜNG TẤT YẾU TIẾN VỀ THĂNG LONG', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(18, 19, 'nnline', { ph: [{ at: 18, v: 0 }], wallAt: 18, spikesAt: 19, labels: [{ at: 18, text: 'BỜ NAM · LŨY ĐẤT · CỌC TRE DÀY NHIỀU TẦNG', y: 92, size: 36, max: 32, fill: G_ }, { at: 19, text: 'DƯỚI LÒNG SÔNG · CHÔNG NGẦM CHÔN SẴN', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(20, 20, 'warmap', { points: { ...POINTS, BD: { x: 790, y: 565, t: 'BẠCH ĐẰNG' } }, pins: [{ at: 20, id: 'BD', col: H.red, pulse: true, label: 'CỬA SÔNG BẠCH ĐẰNG', size: 32 }], routes: [{ at: 20, a: 'KL', b: 'BD', col: '#e07a5a', bend: -0.25, w: 14, dur: 2.0, label: 'THỦY BINH TỐNG', lx: 40, ly: -10 }], labels: [{ at: 20, text: 'THỦY QUÂN TA CHẶN ĐÁNH THỦY BINH TỐNG', y: 940, size: 36, max: 30, fill: G_ }] }, { mood: 'plot' }),
  S(21, 21, 'banner', { icon: 'hourglass', glow: H.gold, lines: [{ at: 21, text: 'GIỮ VỮNG PHÒNG TUYẾN', size: 58, max: 18 }, { at: 21, dl: 2.2, text: 'ĐỂ GIẶC TỰ KIỆT SỨC', size: 52, max: 18, fill: G_ }] }, { mood: 'scheme' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(22, 22, 'date', { date: '1.1077', kicker: 'GIỮA THÁNG MỘT', fleet: 'none' }, { mood: 'plot' }),
  S(23, 23, 'nnline', { ph: [{ at: 23, v: 0, to: 0.8 }], spikes: true, labels: [{ at: 23, text: 'QUÂN TỐNG DỪNG LẠI TRƯỚC DÒNG SÔNG', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'worried', cam: { z: [1, 1.05] } }),
  S(24, 25, 'nnline', { ph: [{ at: 24, v: 1, to: 2 }, { at: 25, v: 2, to: 3.7 }], spikes: true, labels: [{ at: 24, text: 'CẦU PHAO · BÈ LỚN · VƯỢT SÔNG', y: 92, size: 42, max: 28, fill: R_ }, { at: 25, text: 'LẦN NÀO CŨNG BỊ ĐÁNH BẬT', y: 92, size: 46, max: 24, fill: G_ }] }, { mood: 'crash', cam: { z: [1.02, 1.1], shake: 3 } }),
  S(26, 27, 'nnline', { ph: [{ at: 26, v: 3.9, to: 4.7 }, { at: 27, v: 4.7, to: 5.9 }], spikes: true, labels: [{ at: 26, text: 'TIẾP TẾ QUÁ DÀI · KHÍ HẬU NÓNG ẨM · BỆNH TẬT', y: 92, size: 34, max: 34, fill: R_ }, { at: 27, text: 'GIẰNG CO KÉO DÀI NHIỀU TUẦN', y: 92, size: 44, max: 26 }] }, { mood: 'worried' }),
  S(28, 32, 'poem', { lines: [{ at: 29, text: 'Nam quốc sơn hà Nam đế cư,' }, { at: 30, text: 'Tiệt nhiên định phận tại thiên thư.' }, { at: 31, text: 'Như hà nghịch lỗ lai xâm phạm,' }, { at: 32, text: 'Nhữ đẳng hành khan thủ bại hư.' }], labels: [{ at: 28, text: 'TƯƠNG TRUYỀN · LÝ THƯỜNG KIỆT NGÂM THƠ GIỮA ĐÊM', y: 92, size: 34, max: 34, fill: G_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),
  S(33, 33, 'nnline', { ph: [{ at: 33, v: 6, to: 6 }], night: [{ at: 33, v: 1 }], spikes: true, labels: [{ at: 33, text: 'QUÂN TA PHẤN CHẤN · QUÂN TỐNG HOANG MANG', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash', cam: { z: [1.02, 1.08] } }),
  S(34, 35, 'nnline', { ph: [{ at: 34, v: 6, to: 7.4 }, { at: 35, v: 7.4, to: 8.6 }], night: [{ at: 34, v: 1 }], spikes: true, labels: [{ at: 34, text: 'LÝ THƯỜNG KIỆT TUNG QUÂN VƯỢT SÔNG PHẢN CÔNG!', y: 92, size: 38, max: 30, fill: G_ }, { at: 35, text: 'QUÂN TỐNG THIỆT HẠI NẶNG · CHUYỂN SANG PHÒNG THỦ', y: 92, size: 36, max: 32, fill: R_ }] }, { mood: 'crash', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(36, 36, 'hero', { cast: 'lythuongkiet', expr: 'determined', pose: 'hips', bg: 'smoke', name: 'KHÔNG TRUY KÍCH', nameAt: 36, sub: 'LÝ THƯỜNG KIỆT · DỪNG ĐÚNG LÚC' }, { mood: 'lose' }),
  S(37, 37, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 37, text: 'CHỦ ĐỘNG GIẢNG HÒA', size: 58, max: 18 }, { at: 37, dl: 2.2, text: 'CHẤM DỨT CHIẾN TRANH · BẢO TOÀN LỰC LƯỢNG', size: 40, max: 24, fill: G_ }] }, { mood: 'lose' }),
  S(38, 39, 'events', { items: [{ at: 38, year: '1077', text: 'QUÁCH QUỲ ĐỒNG Ý RÚT QUÂN VỀ NƯỚC', icon: 'flag', col: G_ }, { at: 39, year: 'THẤT BẠI', size: 34, text: 'CUỘC XÂM LƯỢC CỦA NHÀ TỐNG', icon: 'cross', col: H.red }] }, { mood: 'lose' }),
  S(40, 40, 'poem', { lines: [{ at: 40, text: 'Nam quốc sơn hà Nam đế cư,' }, { at: 40, dl: 0.6, text: 'Tiệt nhiên định phận tại thiên thư.' }, { at: 40, dl: 1.2, text: 'Như hà nghịch lỗ lai xâm phạm,' }, { at: 40, dl: 1.8, text: 'Nhữ đẳng hành khan thủ bại hư.' }], labels: [{ at: 40, text: 'BẢN TUYÊN NGÔN ĐỘC LẬP ĐẦU TIÊN CỦA DÂN TỘC', y: 92, size: 34, max: 34, fill: G_ }] }, { mood: 'lose' }),
  S(41, 41, 'lessons', { items: [{ at: 41, dl: 0.4, icon: 'sword', text: 'ĐÁNH', edge: H.red }, { at: 41, dl: 1.8, icon: 'scroll', text: 'ĐÀM' }, { at: 41, dl: 3.2, icon: 'brain', text: 'BIẾT TIẾN · BIẾT DỪNG', size: 46 }] }, { mood: 'lose' }),
  S(42, 42, 'endcard2', { l1: 'NHƯ NGUYỆT 1077', l2: 'NƯỚC NAM ĐƯỢC KHẲNG ĐỊNH' }, { mood: 'lose', hosts: false }),
];
