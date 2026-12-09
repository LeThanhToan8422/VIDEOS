// Scene plan: BẠCH ĐẰNG 1288. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'TRẬN ĐÁNH LỊCH SỬ', epNo: '01', epLabel: 'TRẬN 01', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'hungdao', label: 'TRẦN HƯNG ĐẠO', col: '#f2c14e' }, R: { cast: 'omanhi', label: 'Ô MÃ NHI · NGUYÊN MÔNG', col: '#8fb0e0' } },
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

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'armada', { labels: [{ at: 1, text: 'ĐỘI QUÂN TỪNG CHINH PHỤC GẦN NHƯ CẢ THẾ GIỚI', y: 920, size: 38, max: 30 }] }, { mood: 'plot' }),
  S(2, 3, 'warmap', { lamp: true, pins: [{ at: 2, id: 'BD', col: H.red, pulse: true, label: 'BẠCH ĐẰNG' }], zoom: { at: 3, to: 'BD', k: 1.45 }, labels: [{ at: 2, text: 'TRẦN HƯNG ĐẠO', y: 92, size: 58, fill: G_ }, { at: 3, text: 'KHÔNG ĐỐI ĐẦU TRỰC DIỆN', y: 92, size: 48, fill: G_, max: 24 }] }, { mood: 'scheme', cam: { z: [1, 1.07] } }),
  S(4, 4, 'triple', { rows: [{ at: 4, a: { icon: 'wave', text: 'DÒNG SÔNG' }, b: { icon: 'sword', text: 'CHIẾN TRƯỜNG' } }, { at: 4, dl: 2.0, a: { icon: 'hourglass', text: 'THỦY TRIỀU' }, b: { icon: 'target', text: 'VŨ KHÍ' } }, { at: 4, dl: 4.0, a: { icon: 'crown', text: 'TỰ TIN CỦA ĐỊCH' }, b: { icon: 'cross', text: 'CON ĐƯỜNG DIỆT VONG' } }] }, { mood: 'scheme' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'BẠCH ĐẰNG', year: '1288', sub: 'CÁI BẪY NHẤN CHÌM HẠM ĐỘI NGUYÊN MÔNG', subAt: 5 }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'march', { labels: [{ at: 6, text: 'CUỐI 1287 · NGUYÊN MÔNG TRÀN VÀO ĐẠI VIỆT', y: 100, size: 40, max: 26, fill: R_ }] }, { mood: 'plot' }),
  S(7, 7, 'march', { cityAt: 7, flagAt: 7, hillAt: 7, hillDl: 2.6, labels: [{ at: 7, text: 'CHIẾM THĂNG LONG · QUÂN TRẦN CHƯA BỊ TIÊU DIỆT', y: 100, size: 38, max: 28 }] }, { mood: 'grim' }),
  S(8, 8, 'village', { stampAt: 8, stampDl: 2.4, labels: [{ at: 8, text: 'QUÂN NGUYÊN THIẾU LƯƠNG, KIỆT QUỆ', y: 930, size: 38, max: 28 }] }, { mood: 'hungry' }),
  S(9, 9, 'naval', { mapAt: 9, labels: [{ at: 9, text: 'ĐẦU 1288 · TRẦN KHÁNH DƯ ĐÁNH TAN THUYỀN LƯƠNG', y: 930, size: 36, max: 30 }] }, { mood: 'crash' }),
  S(10, 12, 'warmap', {
    pins: [{ at: 10, id: 'TL', col: H.yuan, label: 'THĂNG LONG' }, { at: 11, id: 'LS', col: H.yuan }, { at: 12, id: 'BD', col: H.red, pulse: true, label: 'BẠCH ĐẰNG', size: 38 }],
    routes: [{ at: 11, a: 'TL', b: 'VK', col: H.yuan, bend: 0.3 }, { at: 11, dl: 1.0, a: 'VK', b: 'LS', col: H.yuan, bend: -0.3, label: 'ĐƯỜNG BỘ', lx: 80, ly: -10 }, { at: 11, dl: 2.2, a: 'VK', b: 'BD', col: H.gold2 === H.gold ? G_ : '#ffb347', bend: -0.25, label: 'ĐƯỜNG SÔNG', lx: -30, ly: 50 }],
    labels: [{ at: 10, text: 'MẤT TIẾP TẾ · BUỘC PHẢI RÚT QUÂN', y: 940, size: 42, max: 26, fill: R_ }, { at: 11, text: 'THOÁT HOAN: BỘ · Ô MÃ NHI: SÔNG', y: 930, size: 34, max: 40 }, { at: 12, text: 'MỘT CÁI BẪY KHỔNG LỒ ĐANG CHỜ', y: 940, size: 42, max: 26, fill: R_ }],
  }, { mood: 'hungry' }),

  // ===== PHẦN 3 · Chuẩn bị trận địa =====
  S(13, 14, 'warmap', { pins: [{ at: 13, id: 'BD', col: H.red, pulse: true, label: 'BẠCH ĐẰNG', size: 40 }], zoom: { at: 13, to: 'BD', k: 1.7 }, labels: [{ at: 13, text: 'NƠI QUYẾT CHIẾN', y: 92, size: 54, fill: G_ }, { at: 14, text: 'KẾ ĐÓNG CỌC CỦA NGÔ QUYỀN · 938', y: 92, size: 40, max: 28, fill: G_ }] }, { mood: 'scheme' }),
  S(15, 15, 'stakes', { tipAt: 15, tipDl: 1.9, labels: [{ at: 15, text: 'BÍ MẬT ĐÓNG CỌC DƯỚI LÒNG SÔNG', y: 92, size: 40, max: 28 }] }, { mood: 'scheme' }),
  S(16, 16, 'ambush', { stakesAt: 16, landAt: 16, landDl: 1.2, navyAt: 16, navyDl: 2.6, labels: [{ at: 16, text: 'THỦY BINH · BỘ BINH MAI PHỤC HAI BỜ', y: 92, size: 36, max: 30 }] }, { mood: 'plot' }),
  S(17, 18, 'banner', { icon: 'stake', glow: H.red, lines: [{ at: 17, text: 'ĐÁNG SỢ NHẤT KHÔNG CHỈ LÀ NHỮNG CHIẾC CỌC', size: 48, max: 22 }, { at: 18, text: 'THỦY TRIỀU!', size: 112, fill: G_, max: 10 }] }, { mood: 'doom' }),
  S(19, 20, 'river', { ships: [1], lv: [{ at: 19, v: 0.2 }, { at: 20, v: 1, to: 0 }], ph: [{ at: 19, v: 2.8 }], sky: 'dusk', labels: [{ at: 19, text: 'NƯỚC DÂNG · CỌC CHÌM DƯỚI MẶT NƯỚC', y: 92, size: 40, max: 28 }, { at: 20, text: 'NƯỚC RÚT · CỌC LỘ RA, CHIẾN THUYỀN MẮC KẸT', y: 92, size: 40, max: 28, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 4 · Cao trào =====
  S(21, 21, 'date', { date: '9.4.1288', lunar: 'Mồng 8 tháng 3 âm lịch', lunarAt: 21 }, { mood: 'plot' }),
  S(22, 23, 'river', { sky: 'dawn', lv: [{ at: 22, v: 1 }], ph: [{ at: 22, v: 0, to: 1.5 }, { at: 23, v: 1.5, to: 3.0 }], labels: [{ at: 22, text: 'THUYỀN CHIẾN Ô MÃ NHI VÀO SÔNG BẠCH ĐẰNG', y: 92, size: 38, max: 28 }, { at: 23, text: 'THUYỀN NHẸ KHIÊU CHIẾN RỒI GIẢ VỜ THUA CHẠY', y: 92, size: 38, max: 28, fill: G_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),
  S(24, 27, 'river', {
    sky: 'dawn', lv: [{ at: 24, v: 1, to: 0.55 }, { at: 25, v: 0.55, to: 0.12 }, { at: 26, v: 0.12, to: 0 }, { at: 27, v: 0 }],
    ph: [{ at: 24, v: 3.0, to: 3.4 }, { at: 25, v: 3.4, to: 4.2 }, { at: 26, v: 4.2, to: 5.0 }, { at: 27, v: 5.0, to: 5.4 }],
    labels: [{ at: 24, text: 'THỦY TRIỀU BẮT ĐẦU RÚT', y: 92, size: 44, max: 26 }, { at: 25, text: 'CÁI BẪY KHÉP LẠI!', y: 92, size: 56, max: 22, fill: R_ }, { at: 26, text: 'BÃI CỌC NGẦM DẦN LỘ RA', y: 92, size: 44, max: 26 }, { at: 27, text: 'MẮC CẠN · VA VÀO CỌC · HỖN LOẠN', y: 92, size: 42, max: 28, fill: R_ }],
  }, { mood: 'crash', cam: { z: [1.04, 1.1], shake: 2 } }),
  S(28, 32, 'river', {
    sky: 'dawn', lv: [{ at: 28, v: 0 }], ph: [{ at: 28, v: 5.4, to: 6.6 }, { at: 29, v: 6.6, to: 7.6 }, { at: 30, v: 7.6, to: 8.4 }, { at: 31, v: 8.4, to: 9.2 }, { at: 32, v: 9.2, to: 10 }],
    labels: [{ at: 28, text: 'THỦY BỘ ĐẠI VIỆT ĐỒNG LOẠT TIẾN CÔNG!', y: 92, size: 42, max: 26, fill: G_ }, { at: 29, text: 'TIẾNG TRỐNG TRẬN VANG DẬY', y: 92, size: 46, max: 24, fill: G_ }, { at: 30, text: 'LỬA CHÁY TRÊN SÔNG', y: 92, size: 54, max: 20, fill: R_ }, { at: 31, text: 'KHÔNG THỂ XOAY XỞ', y: 92, size: 52, max: 20 }, { at: 32, text: 'THỦY QUÂN XÂM LƯỢC TAN VỠ!', y: 92, size: 48, max: 22, fill: G_ }],
  }, { mood: 'crash', cam: { z: [1.06, 1.2], shake: 7, pulse: { every: 0.38, amp: 0.045, from: 4.95 } } }),

  // ===== PHẦN 5 · Kết thúc =====
  S(33, 34, 'result', { capAt: 33, shipsAt: 34 }, { mood: 'lose' }),
  S(35, 35, 'invasions', {}, { mood: 'lose' }),
  S(36, 36, 'victory', { labels: [{ at: 36, text: 'BẠCH ĐẰNG · CHIẾN CÔNG HIỂN HÁCH', y: 930, size: 38, max: 30, fill: G_ }] }, { mood: 'lose' }),
  S(37, 37, 'banner', { icon: 'scroll', glow: H.gold, lines: [{ at: 37, text: 'CHIẾN THẮNG ẤY CHỨNG MINH MỘT ĐIỀU', size: 56, max: 18 }] }, { mood: 'lose' }),
  S(38, 38, 'lessons', { items: [{ at: 38, dl: 0.6, icon: 'flag', text: 'QUÂN SỐ', cross: true }, { at: 38, dl: 2.0, icon: 'sword', text: 'VŨ KHÍ', cross: true }] }, { mood: 'lose' }),
  S(39, 39, 'lessons', { items: [{ at: 39, dl: 0.6, icon: 'brain', text: 'TRÍ TUỆ', edge: H.red }, { at: 39, dl: 2.6, icon: 'hourglass', text: 'KIÊN NHẪN', edge: H.red }, { at: 39, dl: 4.8, icon: 'target', text: 'NẮM BẮT THỜI CƠ', edge: H.red, size: 56 }] }, { mood: 'lose' }),
  S(40, 40, 'endcard', { l1: 'BẠCH ĐẰNG 1288', l2: 'HÀO KHÍ NGÀN NĂM KHÔNG TẮT' }, { mood: 'lose', hosts: false }),
];
