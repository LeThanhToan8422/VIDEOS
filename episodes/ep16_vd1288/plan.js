// Scene plan: VÂN ĐỒN 1288 (bản thử "nhân vật 2D trong thế giới 3D low-poly"). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = {
  name: 'MỘT PHÚT SỬ VIỆT', epNo: '16', epLabel: 'TRẬN 16', series: 'CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM', theme: 'history', accent: '#c8312b', three: true,
  hosts: { L: { cast: 'khanhdu', label: 'TRẦN KHÁNH DƯ · ĐẠI VIỆT', col: '#f2c14e' }, R: { cast: 'vanho', label: 'TRƯƠNG VĂN HỔ · NGUYÊN MÔNG', col: '#e59a8a' } },
};
import { H } from '/studio/engine/war.js';

const relKey = k => k === 'at' || /At$/.test(k);
function rel(o, from) {
  if (Array.isArray(o)) return o.map(x => rel(x, from));
  if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = (relKey(k) && typeof o[k] === 'number') ? o[k] - from : rel(o[k], from); return r; }
  return o;
}
const S = (from, to, scene, params = {}, o = {}) => ({ from, to, scene, params: rel(params, from), ...o });
const G_ = H.gold;
// cảnh 3D: s = [giờ câu chuyện bắt đầu, kết thúc]; cam = vị trí/hướng nhìn camera đầu và cuối đoạn
const D3 = (from, to, s, p0, l0, p1, l1, extra = {}, o = {}) => S(from, to, 'three', { s, cam: { p0, l0, p1, l1 }, ...extra }, o);

export const PLAN = [
  // ===== PHẦN 1 · Mở đầu =====
  S(1, 1, 'date', { date: '1288', kicker: 'ĐẦU NĂM', fleet: 'none' }, { mood: 'plot' }),
  D3(2, 2, [1, 6], [38, 16, 58], [80, 3, 0], [50, 13, 48], [64, 4, 0], { labels: [{ at: 2, text: 'ĐOÀN THUYỀN LƯƠNG VÀO VÙNG BIỂN VÂN ĐỒN', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'plot' }),
  D3(3, 3, [5, 9.5], [-12, 9, 26], [12, 4, -12], [-4, 10, 20], [18, 5, -14], { labels: [{ at: 3, text: 'BẪY GIĂNG SẴN GIỮA CÁC HÒN ĐẢO', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(4, 4, 'hero', { cast: 'khanhdu', expr: 'determined', pose: 'hips', name: 'TRẦN KHÁNH DƯ', nameAt: 4, sub: 'NHÂN HUỆ VƯƠNG · NGƯỜI GIĂNG BẪY' }, { mood: 'scheme' }),
  S(5, 5, 'titlecard', { kicker: 'TRẬN ĐÁNH LỊCH SỬ', big: 'VÂN ĐỒN', bigSize: 130, stakes: false, year: '1288', sub: 'CẮT ĐỨT LƯƠNG THỰC CỦA GIẶC', subAt: 5, ships: false }, { mood: 'plot' }),

  // ===== PHẦN 2 · Bối cảnh =====
  S(6, 6, 'banner', { icon: 'sword', glow: H.red, lines: [{ at: 6, text: 'CUỐI NĂM 1287', size: 56, max: 18, fill: G_ }, { at: 6, dl: 1.6, text: 'NGUYÊN MÔNG ĐÁNH LẦN THỨ BA', size: 50, max: 18 }] }, { mood: 'plot' }),
  S(7, 7, 'events', { items: [{ at: 7, year: 'ĐẠI QUÂN', text: 'THOÁT HOAN CHỈ HUY', icon: 'flag', col: '#9fb6e0' }, { at: 7, dl: 1.8, year: 'THỦY QUÂN', text: 'Ô MÃ NHI · ĐƯỜNG BIỂN', icon: 'sword', col: '#9fb6e0' }] }, { mood: 'plot' }),
  S(8, 8, 'hero', { cast: 'vanho', expr: 'smug', pose: 'hips', name: 'TRƯƠNG VĂN HỔ', nameAt: 8, sub: 'CHỈ HUY ĐOÀN THUYỀN LƯƠNG' }, { mood: 'plot' }),
  D3(9, 9, [2, 7], [50, 12, 44], [86, 4, 0], [40, 11, 40], [76, 4, 0], { labels: [{ at: 9, text: '17 VẠN THẠCH LƯƠNG · THEO SỬ CŨ', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'doom' }),
  D3(10, 10, [7, 10], [-14, 9, 4], [6, 5, -26], [-8, 8, -2], [6, 5, -26], { labels: [{ at: 10, text: 'GIỮ VÙNG BIỂN ĐÔNG BẮC', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  S(11, 11, 'triple', { rows: [{ at: 11, a: { icon: 'cross', text: 'BỊ CÁCH CHỨC' }, b: { icon: 'map', text: 'VỀ CHÍ LINH LÀM THAN CỦI' } }, { at: 11, dl: 2.6, a: { icon: 'scroll', text: 'ĐƯỢC TRIỆU LẠI' }, b: { icon: 'target', text: 'TRẤN GIỮ VÂN ĐỒN' } }] }, { mood: 'scheme' }),

  // ===== PHẦN 3 · Kế hoạch =====
  S(12, 12, 'banner', { icon: 'target', glow: H.red, lines: [{ at: 12, text: 'Ô MÃ NHI VƯỢT QUA', size: 54, max: 18 }, { at: 12, dl: 1.8, text: 'QUÂN TA ĐÁNH KHÔNG NỔI', size: 50, max: 18, fill: G_ }] }, { mood: 'grim' }),
  S(13, 13, 'banner', { icon: 'hourglass', glow: H.gold, lines: [{ at: 13, text: 'XIN HOÃN VÀI BA NGÀY', size: 56, max: 18, fill: G_ }, { at: 13, dl: 1.8, text: 'LẬP CÔNG CHUỘC TỘI', size: 52, max: 18 }] }, { mood: 'scheme' }),
  S(14, 14, 'banner', { icon: 'flag', glow: H.red, lines: [{ at: 14, text: 'Ô MÃ NHI ĐI THẲNG', size: 54, max: 18 }, { at: 14, dl: 1.8, text: 'VỀ VẠN KIẾP', size: 62, max: 18, fill: G_ }, { at: 14, dl: 3.4, text: 'BỎ LẠI THUYỀN LƯƠNG', size: 46, max: 20 }] }, { mood: 'doom' }),
  D3(15, 15, [6, 10], [-10, 9, 24], [14, 4, -10], [-2, 8, 18], [16, 5, -14], { labels: [{ at: 15, text: 'GOM TÀN BINH · MAI PHỤC GIỮA ĐẢO', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'scheme' }),
  D3(16, 16, [6, 11], [30, 11, 34], [58, 4, 0], [22, 10, 30], [48, 4, 0], { labels: [{ at: 16, text: 'KHÔNG CÓ CHIẾN THUYỀN HỘ TỐNG', y: 92, size: 36, max: 30, fill: '#ff8f86' }] }, { mood: 'doom' }),

  // ===== PHẦN 4 · Diễn biến =====
  D3(17, 17, [9, 13], [8, 13, 44], [40, 3, 0], [6, 12, 40], [32, 3, 0], { labels: [{ at: 17, text: 'ĐẦU NĂM 1288 · VÙNG ĐẢO VÂN ĐỒN', y: 92, size: 36, max: 30, fill: G_ }] }, { mood: 'doom' }),
  D3(18, 18, [12, 16], [-2, 9, 22], [24, 4, -6], [4, 10, 26], [28, 4, 0], { shake: .25 }, { mood: 'crash' }),
  D3(19, 19, [16, 21], [10, 11, 32], [32, 4, 0], [18, 12, 34], [30, 4, 0], { shake: .3 }, { mood: 'crash' }),
  D3(20, 20, [20, 25], [18, 12, 36], [34, 3, 0], [26, 13, 36], [38, 3, 0], { shake: .25, labels: [{ at: 20, text: 'ĐUỔI ĐÁNH TỚI CỬA LỤC', y: 92, size: 38, max: 30, fill: G_ }] }, { mood: 'crash' }),
  D3(21, 21, [25, 29], [30, 13, 38], [38, 1, 0], [34, 14, 38], [40, 1, 0], { labels: [{ at: 21, text: 'LƯƠNG BỊ ĐÁNH CHÌM · NHIỀU GIẶC BỊ BẮT', y: 92, size: 34, max: 32, fill: G_ }] }, { mood: 'crash' }),
  D3(22, 22, [28, 35], [24, 12, 34], [18, 3, -6], [14, 14, 30], [8, 4, -12], { labels: [{ at: 22, text: 'TRƯƠNG VĂN HỔ BỎ CHẠY VỀ PHƯƠNG BẮC', y: 92, size: 34, max: 32, fill: '#ff8f86' }] }, { mood: 'lose' }),

  // ===== PHẦN 5 · Kết quả và dấu ấn =====
  S(23, 23, 'banner', { icon: 'hourglass', glow: H.red, lines: [{ at: 23, text: 'QUÂN NGUYÊN THIẾU LƯƠNG', size: 52, max: 18 }, { at: 23, dl: 1.8, text: 'NGÀY MỘT QUẪN BÁCH', size: 54, max: 18, fill: G_ }] }, { mood: 'lose' }),
  S(24, 24, 'banner', { icon: 'flag', glow: H.red, lines: [{ at: 24, text: 'THOÁT HOAN CHỜ LƯƠNG', size: 52, max: 18 }, { at: 24, dl: 1.6, text: 'Ở THĂNG LONG', size: 52, max: 18 }, { at: 24, dl: 3.2, text: 'PHẢI RÚT QUÂN', size: 62, max: 18, fill: G_ }] }, { mood: 'lose' }),
  S(25, 25, 'date', { date: '4.1288', kicker: 'BẠCH ĐẰNG', fleet: 'yuan' }, { mood: 'lose' }),
  S(26, 26, 'events', { items: [{ at: 26, year: '1288', text: 'VÂN ĐỒN · BẺ GÃY ĐƯỜNG TIẾP TẾ CỦA GIẶC', icon: 'target', col: G_, max: 22 }] }, { mood: 'lose' }),
  S(27, 27, 'lessons', { items: [{ at: 27, dl: 0.4, icon: 'cross', text: 'TỪNG BỊ CÁCH CHỨC', edge: H.red, size: 50 }, { at: 27, dl: 2.0, icon: 'hourglass', text: 'XIN CHUỘC TỘI', size: 54 }, { at: 27, dl: 3.6, icon: 'target', text: 'MỘT TRẬN PHỤC KÍCH', size: 50 }] }, { mood: 'lose' }),
  S(28, 28, 'endcard', { l1: 'VÂN ĐỒN 1288', l2: 'CHẶN ĐỨNG THUYỀN LƯƠNG' }, { mood: 'lose', hosts: false }),
];
