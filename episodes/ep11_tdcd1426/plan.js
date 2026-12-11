// Scene plan: TỐT ĐỘNG – CHÚC ĐỘNG 1426. Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '11', epLabel: 'TRẬN 11', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b',
  hosts: { L: { cast: 'leloi', label: 'LÊ LỢI · LAM SƠN', col: '#f2c14e' }, R: { cast: 'vuongthong', label: 'VƯƠNG THÔNG · NHÀ MINH', col: '#e59a8a' } },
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
// bản đồ SƠ LƯỢC (vị trí chỉ mang tính tương đối): Đông Quan, Ninh Kiều, Tốt Động, Chúc Động, Cao Bộ
const POINTS = { DQ: { x: 700, y: 170, t: 'ĐÔNG QUAN' }, NK: { x: 520, y: 400, t: 'NINH KIỀU' }, TD: { x: 400, y: 560, t: 'TỐT ĐỘNG' }, CD: { x: 600, y: 600, t: 'CHÚC ĐỘNG' }, CB: { x: 280, y: 760, t: 'CAO BỘ' } };
const CAM = { z: [1.04, 1.14], shake: 5, pulse: { every: 0.38, amp: 0.04, from: 0 } };

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1426', kicker: 'CUỐI NĂM', fleet: 'none' }, { mood: 'plot' }),
  S(2, 2, 'march', { side: 'h', flagText: '明', labels: [{ at: 2, text: 'QUÂN MINH KÉO RA KHỎI THÀNH ĐÔNG QUAN', y: 92, size: 38, max: 28, fill: R_ }] }, { mood: 'doom' }),
  S(3, 3, 'banner', { icon: 'target', glow: H.gold, lines: [{ at: 3, text: 'MỘT CÁI BẪY', size: 62, max: 18 }, { at: 3, dl: 2.0, text: 'ĐÃ GIĂNG SẴN', size: 56, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'leloi', expr: 'determined', pose: 'hips', name: 'LÊ LỢI', nameAt: 4, sub: 'BÌNH ĐỊNH VƯƠNG · NGHĨA QUÂN LAM SƠN' }, { mood: 'plot' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'TỐT ĐỘNG', bigSize: 100, stakes: false, year: '1426', sub: 'CHÚC ĐỘNG · BẪY GIỮA ĐỒNG LẦY', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'events', { items: [{ at: 6, year: '1418', text: 'LÊ LỢI DỰNG CỜ KHỞI NGHĨA Ở LAM SƠN', icon: 'flag', max: 20 }, { at: 6, dl: 2.6, year: 'MỤC TIÊU', size: 34, text: 'CHỐNG ÁCH ĐÔ HỘ NHÀ MINH', icon: 'sword', col: G_ }] }, { mood: 'plot' }),
  S(7, 7, 'events', { items: [{ at: 7, year: '1426', text: 'LÀM CHỦ NGHỆ AN VÀ VÙNG ĐẤT PHÍA NAM', icon: 'flag', col: G_, max: 20 }, { at: 7, dl: 2.6, year: 'TIẾN RA BẮC', size: 36, text: 'NGHĨA QUÂN HÀNH QUÂN LÊN PHÍA BẮC', icon: 'sword', col: G_ }] }, { mood: 'scheme' }),
  S(8, 8, 'hero', { cast: 'vuongthong', expr: 'smug', pose: 'hips', bg: 'smoke', name: 'VƯƠNG THÔNG', nameAt: 8, sub: 'TỔNG CHỈ HUY NHÀ MINH' }, { mood: 'doom' }),
  S(9, 9, 'warmap', { points: POINTS, pins: [{ at: 9, id: 'DQ', col: H.red, pulse: true, label: 'ĐÔNG QUAN · NAY LÀ HÀ NỘI', size: 32 }, { at: 9, dl: 1.6, id: 'CB', col: H.gold, label: 'CAO BỘ', size: 34 }], routes: [{ at: 9, dl: 1.2, a: 'DQ', b: 'CB', col: H.red, bend: 0.2, w: 14, dur: 2.2, label: 'PHẢN CÔNG', lx: 50, ly: 0 }], labels: [{ at: 9, text: 'VƯƠNG THÔNG ĐÁNH VÀO CAO BỘ · CĂN CỨ QUÂN LAM SƠN', y: 940, size: 32, max: 34, fill: R_ }] }, { mood: 'doom' }),

  // ===== PHẦN 3 · Kế hoạch mai phục =====
  S(10, 10, 'banner', { icon: 'dagger', glow: H.gold, lines: [{ at: 10, text: 'BẮT ĐƯỢC TRINH SÁT GIẶC', size: 50, max: 20 }, { at: 10, dl: 2.2, text: 'BIẾT RÕ Ý ĐỒ VƯƠNG THÔNG', size: 46, max: 22, fill: G_ }] }, { mood: 'scheme' }),
  S(11, 11, 'banner', { icon: 'sword', glow: H.gold, lines: [{ at: 11, text: 'LÝ TRIỆN · ĐINH LỄ · NGUYỄN XÍ', size: 46, max: 20 }, { at: 11, dl: 2.2, text: 'MAI PHỤC Ở HAI NƠI', size: 54, max: 18, fill: G_ }] }, { mood: 'scheme' }),
  S(12, 13, 'warmap', { points: POINTS, pins: [{ at: 12, id: 'TD', col: H.gold, pulse: true, label: 'TỐT ĐỘNG', size: 38 }, { at: 13, id: 'CD', col: H.gold, pulse: true, label: 'CHÚC ĐỘNG', size: 38 }, { at: 12, id: 'CB', col: H.gold, label: 'CAO BỘ', size: 30 }], labels: [{ at: 12, text: 'TỐT ĐỘNG · ĐỒNG LẦY TRÊN ĐƯỜNG TỚI CAO BỘ', y: 940, size: 32, max: 36, fill: G_ }, { at: 13, text: 'CHÚC ĐỘNG · SÁT CHÂN NÚI · CHẶN ĐƯỜNG LUI', y: 940, size: 32, max: 36, fill: G_ }] }, { mood: 'scheme' }),
  S(14, 14, 'tdcd_field', { ph: [{ at: 14, v: 0 }], labels: [{ at: 14, text: 'QUÂN TA IM LẶNG · CHỜ GIẶC ĐI VÀO', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot' }),

  // ===== PHẦN 4 · Diễn biến =====
  S(15, 22, 'tdcd_field', {
    ph: [{ at: 15, v: 0.05, to: 1.0 }, { at: 16, v: 1.0, to: 2.0 }, { at: 17, v: 2.0, to: 2.9 }, { at: 18, v: 2.9, to: 3.0 }, { at: 19, v: 3.0, to: 3.9 }, { at: 20, v: 3.9, to: 4.8 }, { at: 21, v: 4.8, to: 6.2 }, { at: 22, v: 6.2, to: 7.0 }],
    labels: [{ at: 15, text: 'VƯƠNG THÔNG CHIA QUÂN · TIẾN VỀ CAO BỘ', y: 92, size: 36, max: 30, fill: R_ }, { at: 16, text: 'QUA NINH KIỀU · DỒN VÀO ĐỒNG LẦY TỐT ĐỘNG', y: 92, size: 36, max: 30, fill: R_ }, { at: 17, text: 'MỘT TIẾNG PHÁO NỔ VANG', y: 92, size: 46, max: 24, fill: G_ }, { at: 18, text: 'GIẶC TƯỞNG LÀ HIỆU LỆNH CỦA MÌNH', y: 92, size: 36, max: 30, fill: R_ }, { at: 19, text: 'PHỤC BINH TỪ BỐN PHÍA ĐỔ RA!', y: 92, size: 46, max: 24, fill: G_ }, { at: 20, text: 'QUÂN MINH SA LẦY · ĐỘI HÌNH TAN VỠ', y: 92, size: 38, max: 28, fill: R_ }, { at: 21, text: 'CHẠY VỀ CHÚC ĐỘNG · ĐỤNG Ổ PHỤC KÍCH THỨ HAI', y: 92, size: 36, max: 30, fill: G_ }, { at: 22, text: 'VƯƠNG THÔNG BỊ THƯƠNG · THÁO CHẠY VỀ ĐÔNG QUAN', y: 92, size: 36, max: 30, fill: R_ }],
  }, { mood: 'crash', cam: CAM }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(23, 23, 'events', { items: [{ at: 23, year: 'HÀNG VẠN', size: 44, text: 'QUÂN MINH BỊ DIỆT · BỊ BẮT', icon: 'cross', col: H.red, max: 20 }, { at: 23, dl: 2.4, year: 'THU ĐƯỢC', size: 38, text: 'RẤT NHIỀU NGỰA VÀ KHÍ GIỚI', icon: 'flag', col: G_ }] }, { mood: 'lose' }),
  S(24, 24, 'warmap', { points: POINTS, pins: [{ at: 24, id: 'DQ', col: H.red, pulse: true, label: 'ĐÔNG QUAN', size: 40 }], labels: [{ at: 24, text: 'PHẢN CÔNG THẤT BẠI · NGHĨA QUÂN VÂY CHẶT ĐÔNG QUAN', y: 940, size: 32, max: 34, fill: G_ }] }, { mood: 'lose' }),
  S(25, 25, 'poem', { title: 'BÌNH NGÔ ĐẠI CÁO', size: 34, lines: [{ at: 25, text: 'Ninh Kiều máu chảy thành sông,' }, { at: 25, dl: 2.6, text: 'Tốt Động thây chất đầy nội.' }], labels: [{ at: 25, text: 'BÌNH NGÔ ĐẠI CÁO · NGUYỄN TRÃI', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'plot', cam: { z: [1, 1.06] } }),
  S(26, 26, 'events', { items: [{ at: 26, year: '1426', text: 'TỐT ĐỘNG · CHÚC ĐỘNG', icon: 'sword', col: G_, max: 22 }, { at: 26, dl: 2.4, year: 'VIỆN BINH', size: 36, text: 'MINH SANG CỨU · MỞ ĐƯỜNG CHI LĂNG', icon: 'flag', col: H.red, max: 20 }] }, { mood: 'lose' }),
  S(27, 27, 'endcard2', { l1: 'TỐT ĐỘNG 1426', l2: 'BẺ GÃY PHẢN CÔNG QUÂN MINH' }, { mood: 'lose', hosts: false }),
];
