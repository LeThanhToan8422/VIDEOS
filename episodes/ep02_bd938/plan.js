// Scene plan: BẠCH ĐẰNG 938. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '02', epLabel: 'TRẬN 02', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'ngoquyen', label: 'NGÔ QUYỀN', col: '#f2c14e' }, R: { cast: 'hoangthao', label: 'HOẰNG THÁO · NAM HÁN', col: '#e59a8a' } },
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
// bản đồ 938: Ái Châu (Thanh Hóa) ở phía nam, Đại La ở đồng bằng, Nam Hán từ phía đông bắc
const POINTS = { AC: { x: 190, y: 900, t: 'ÁI CHÂU' }, DL: { x: 300, y: 640, t: 'ĐẠI LA' }, NH: { x: 960, y: 110, t: 'NAM HÁN' } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 2, 'armada', { fleet: 'han', labels: [{ at: 1, text: 'HƠN MỘT NGHÌN NĂM BẮC THUỘC', y: 920, size: 42, max: 26, fill: R_ }, { at: 2, text: 'NHIỀU THẾ HỆ DƯỚI ÁCH CAI TRỊ PHƯƠNG BẮC', y: 920, size: 36, max: 30 }] }, { mood: 'plot' }),
  S(3, 3, 'hero', { cast: 'ngoquyen', expr: 'determined', pose: 'hips', labels: [{ at: 3, text: 'NĂM 938 · MỘT VỊ TƯỚNG QUYẾT ĐỊNH THAY ĐỔI TẤT CẢ', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot' }),
  S(4, 5, 'triple', { rows: [{ at: 4, a: { icon: 'ship', text: 'GIỮA BIỂN KHƠI' }, b: { icon: 'cross', text: 'KHÔNG ĐỐI ĐẦU' } }, { at: 5, a: { icon: 'wave', text: 'DÒNG SÔNG' }, b: { icon: 'hourglass', text: 'THỦY TRIỀU LÀ VŨ KHÍ' } }] }, { mood: 'scheme' }),
  S(6, 6, 'hero', { cast: 'ngoquyen', expr: 'smug', pose: 'hips', name: 'NGÔ QUYỀN', nameAt: 6, sub: 'VỊ TƯỚNG CỦA BẠCH ĐẰNG' }, { mood: 'plot' }),
  S(7, 7, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'BẠCH ĐẰNG', year: '938', sub: 'TRẬN ĐÁNH MỞ RA KỶ NGUYÊN ĐỘC LẬP', subAt: 7 }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(8, 8, 'events', { items: [{ at: 8, year: '937', text: 'DƯƠNG ĐÌNH NGHỆ BỊ KIỀU CÔNG TIỄN SÁT HẠI ĐỂ ĐOẠT QUYỀN', icon: 'dagger', max: 16 }] }, { mood: 'grim' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'AC', col: H.red, label: 'ÁI CHÂU' }, { at: 9, dl: 1.8, id: 'DL', col: H.red, label: 'ĐẠI LA' }], routes: [{ at: 9, dl: 0.8, a: 'AC', b: 'DL', col: H.red, bend: 0.2, w: 14, dur: 2.2 }], labels: [{ at: 9, text: 'NGÔ QUYỀN KÉO QUÂN TỪ ÁI CHÂU RA BẮC', y: 92, size: 38, max: 28, fill: G_ }] }, { mood: 'scheme' }),
  S(10, 11, 'events', { items: [{ at: 10, year: '938', text: 'KIỀU CÔNG TIỄN CẦU CỨU NAM HÁN', icon: 'scroll', col: H.red }, { at: 11, year: '938', text: 'VUA NAM HÁN ĐIỀU QUÂN XÂM LƯỢC', icon: 'ship', col: H.red }] }, { mood: 'plot' }),
  S(12, 12, 'events', { items: [{ at: 12, year: 'KẺ PHẢN BỘI', size: 34, text: 'KIỀU CÔNG TIỄN BỊ DIỆT TRỪ', icon: 'dagger', col: G_, cross: true }, { at: 12, dl: 2.0, year: 'NHƯNG', size: 34, text: 'QUÂN NAM HÁN ĐÃ KÉO TỚI', icon: 'ship', col: H.red }] }, { mood: 'grim' }),
  S(13, 14, 'warmap', { points: POINTS, pins: [{ at: 13, id: 'NH', col: H.red, label: 'NAM HÁN' }, { at: 13, dl: 1.6, id: 'BD', col: H.red, pulse: true, label: 'BẠCH ĐẰNG', size: 38 }], routes: [{ at: 13, dl: 0.6, a: 'NH', b: 'BD', col: '#e07a5a', bend: -0.25, w: 14, dur: 2.2, label: 'HOẰNG THÁO', lx: 10, ly: -20 }], labels: [{ at: 13, text: 'THỦY QUÂN NAM HÁN TIẾN VÀO BẠCH ĐẰNG', y: 940, size: 36, max: 30, fill: R_ }, { at: 14, text: 'NẾU TIẾN SÂU · ĐẤT NƯỚC LẠI RƠI VÀO HIỂM NGUY', y: 940, size: 34, max: 32, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch của Ngô Quyền =====
  S(15, 15, 'banner', { icon: 'sword', glow: H.gold, col: undefined, lines: [{ at: 15, text: 'MUỐN THẮNG KẺ MẠNH', size: 54, max: 18 }, { at: 15, dl: 2.2, text: 'KHÔNG CẦN ĐỐI ĐẦU TRỰC DIỆN', size: 54, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(16, 17, 'warmap', { points: POINTS, pins: [{ at: 16, id: 'BD', col: H.red, pulse: true, label: 'BẠCH ĐẰNG', size: 40 }], zoom: { at: 16, to: 'BD', k: 1.7 }, labels: [{ at: 16, text: 'NGÔ QUYỀN CHỌN LÀM CHIẾN TRƯỜNG', y: 92, size: 40, max: 28, fill: G_ }, { at: 17, text: 'THỦY TRIỀU MẠNH · NHIỀU CỬA LẠCH · ĐỊA HÌNH PHỨC TẠP', y: 92, size: 36, max: 32 }] }, { mood: 'scheme' }),
  S(18, 18, 'stakes', { tipAt: 18, tipDl: 1.6, labels: [{ at: 18, text: 'ĐÓNG CỌC GỖ LỚN XUỐNG LÒNG SÔNG', y: 92, size: 40, max: 28 }] }, { mood: 'scheme' }),
  S(19, 19, 'river', { fleet: 'han', ships: [1], lv: [{ at: 19, v: 1, to: 0 }], ph: [{ at: 19, v: 2.8 }], sky: 'dusk', labels: [{ at: 19, text: 'NƯỚC RÚT · CỌC LỘ RA CHẶN CHIẾN THUYỀN', y: 92, size: 38, max: 30, fill: R_ }] }, { mood: 'doom' }),
  S(20, 22, 'ambush', { stakesAt: 20, landAt: 20, landDl: 1.0, navyAt: 20, navyDl: 2.0, enemyAt: 22, labels: [{ at: 20, text: 'THỦY BINH · BỘ BINH MAI PHỤC SẴN SÀNG', y: 92, size: 36, max: 30 }, { at: 22, text: 'ĐỐI PHƯƠNG CHƯA HỀ HAY BIẾT…', y: 92, size: 44, max: 26, fill: R_ }] }, { mood: 'plot' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(23, 23, 'date', { fleet: 'han', date: '938', kicker: 'CUỐI NĂM' }, { mood: 'plot' }),
  S(24, 26, 'river', { fleet: 'han', sky: 'dawn', lv: [{ at: 24, v: 1 }], ph: [{ at: 24, v: 0, to: 1.0 }, { at: 25, v: 1.0, to: 2.2 }, { at: 26, v: 2.2, to: 3.0 }], labels: [{ at: 24, text: 'THỦY QUÂN NAM HÁN VÀO SÔNG BẠCH ĐẰNG', y: 92, size: 38, max: 28 }, { at: 25, text: 'THUYỀN NHẸ KHIÊU CHIẾN RỒI GIẢ VỜ RÚT LUI', y: 92, size: 38, max: 28, fill: G_ }, { at: 26, text: 'HOẰNG THÁO THÚC QUÂN ĐUỔI THEO', y: 92, size: 40, max: 26, fill: R_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),
  S(27, 29, 'river', {
    fleet: 'han', sky: 'dawn', lv: [{ at: 27, v: 1, to: 0.6 }, { at: 28, v: 0.6, to: 0.15 }, { at: 29, v: 0.15, to: 0 }],
    ph: [{ at: 27, v: 3.0, to: 3.4 }, { at: 28, v: 3.4, to: 4.4 }, { at: 29, v: 4.4, to: 5.2 }],
    labels: [{ at: 27, text: 'THỦY TRIỀU BẮT ĐẦU RÚT', y: 92, size: 44, max: 26 }, { at: 28, text: 'MỰC NƯỚC HẠ XUỐNG', y: 92, size: 50, max: 22, fill: R_ }, { at: 29, text: 'CỌC NHỌN LỘ RA · ĐÂM VÀO CHIẾN THUYỀN', y: 92, size: 38, max: 30, fill: R_ }],
  }, { mood: 'crash', cam: { z: [1.04, 1.1], shake: 2 } }),
  S(30, 34, 'river', {
    fleet: 'han', sky: 'dawn', lv: [{ at: 30, v: 0 }], ph: [{ at: 30, v: 5.2, to: 6.2 }, { at: 31, v: 6.2, to: 7.0 }, { at: 32, v: 7.0, to: 7.8 }, { at: 33, v: 7.8, to: 8.8 }, { at: 34, v: 8.8, to: 9.6 }],
    labels: [{ at: 30, text: 'ĐỘI HÌNH NAM HÁN RỐI LOẠN', y: 92, size: 44, max: 26, fill: R_ }, { at: 31, text: 'QUÂN TA TỪ NHIỀU HƯỚNG ĐỒNG LOẠT PHẢN CÔNG!', y: 92, size: 40, max: 28, fill: G_ }, { at: 32, text: 'TRÊN SÔNG · THUYỀN CHIẾN ÁP SÁT', y: 92, size: 44, max: 26, fill: G_ }, { at: 33, text: 'HAI BỜ · QUÂN MAI PHỤC TIẾN CÔNG', y: 92, size: 44, max: 26, fill: G_ }, { at: 34, text: 'THỦY QUÂN XÂM LƯỢC HỖN LOẠN', y: 92, size: 44, max: 26, fill: R_ }],
  }, { mood: 'crash', cam: { z: [1.06, 1.2], shake: 7, pulse: { every: 0.38, amp: 0.045, from: 0 } } }),
  S(35, 35, 'river', { fleet: 'han', sky: 'dawn', lv: [{ at: 35, v: 0 }], ph: [{ at: 35, v: 9.6, to: 10.4 }], labels: [{ at: 35, text: 'HOẰNG THÁO TỬ TRẬN', y: 92, size: 60, max: 20, fill: R_ }] }, { mood: 'lose', cam: { z: [1.1, 1.18], shake: 5 } }),
  S(36, 36, 'hero', { cast: 'ngoquyen', expr: 'proud', pose: 'hips', bg: 'smoke', name: 'THẤT BẠI NẶNG NỀ', nameAt: 36, sub: 'THỦY QUÂN NAM HÁN TAN VỠ' }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(37, 38, 'events', { items: [{ at: 37, year: '938', text: 'ĐẬP TAN CUỘC XÂM LƯỢC CỦA NAM HÁN', icon: 'sword', col: G_ }, { at: 38, year: 'ĐÔ HỘ', size: 34, text: 'ÂM MƯU ĐẶT LẠI ÁCH CAI TRỊ BỊ ĐÁNH BẠI', icon: 'cross', col: H.red, cross: true }] }, { mood: 'lose' }),
  S(39, 40, 'coloa', { year: '939', sub: 'NGÔ QUYỀN XƯNG VƯƠNG · ĐÓNG ĐÔ CỔ LOA', subAt: 39, labels: [{ at: 40, text: 'KỶ NGUYÊN ĐỘC LẬP · TỰ CHỦ', y: 92, size: 46, max: 24, fill: G_ }] }, { mood: 'lose' }),
  S(41, 41, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 41, text: 'KHÔNG CHỈ LÀ MỘT CHIẾN THẮNG QUÂN SỰ', size: 54, max: 18 }] }, { mood: 'lose' }),
  S(42, 43, 'banner', { icon: 'flag', glow: H.red, lines: [{ at: 42, text: 'DẤU MỐC CHỨNG MINH', size: 50, max: 20 }, { at: 43, text: 'DÂN TỘC VIỆT NAM TỰ QUYẾT ĐỊNH VẬN MỆNH CỦA MÌNH', size: 46, max: 20, fill: G_ }] }, { mood: 'lose' }),
  S(44, 44, 'endcard2', { l1: 'BẠCH ĐẰNG 938', l2: 'MỞ RA KỶ NGUYÊN ĐỘC LẬP' }, { mood: 'lose', hosts: false }),
];
