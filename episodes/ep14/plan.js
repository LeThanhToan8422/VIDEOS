// Scene plan for episode 14 (Đồng tiền Việt Nam được quản lý thế nào). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '14', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'borrower', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'governor', label: 'NHNN', col: '#4aa8d8' } } };
import { C } from '/studio/engine/lib.js';

const relKey = k => k === 'at' || /At$/.test(k);
function rel(o, from) {
  if (Array.isArray(o)) return o.map(x => rel(x, from));
  if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = (relKey(k) && typeof o[k] === 'number') ? o[k] - from : rel(o[k], from); return r; }
  return o;
}
const S = (from, to, scene, params = {}, o = {}) => ({ from, to, scene, params: rel(params, from), ...o });
const M = C.mint, R_ = C.coral, G_ = C.gold, B = C.blue, V = C.violet;

export const PLAN = [
  // ===== PHẦN 1 · Cùng một khoản học phí, hai con số =====
  S(1, 2, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 1, text: 'Con gái chị Mai đi du học', size: 46, max: 26 }, { at: 2, text: 'Học phí 20.000 USD mỗi năm', size: 44, fill: G_, max: 28 }] }, { mood: 'neutral' }),
  S(3, 6, 'bars', { title: 'HỌC PHÍ 20.000 USD (GIẢ ĐỊNH)', max: 600e6, bars: [
    { at: 3, label: 'Đầu năm: 24.000 đ/USD', v: 480e6, col: B }, { at: 5, label: 'Lúc chuyển: 25.000 đ/USD', v: 500e6, col: R_ }],
    badge: { at: 6, text: 'Chênh 20 triệu (≈ 4%)', col: R_ } }, { mood: 'shock' }),
  S(7, 9, 'qbig', { icon: 'person', col: M, lines: [{ at: 7, text: 'Số liệu là giả định', size: 44, max: 26 }, { at: 8, text: 'Chị Mai không đổi gì cả', size: 46, fill: M, max: 26 }, { at: 9, text: 'Chỉ giá USD bằng đồng thay đổi', size: 40, fill: R_, max: 20 }] }, { mood: 'think' }),
  S(10, 12, 'qbig', { icon: 'q', col: G_, lines: [{ at: 10, text: 'Ai quyết định giá đó?', size: 52, max: 24 }, { at: 11, text: 'Thị trường tự do, hay có người điều hành?', size: 40, fill: B, max: 22 }, { at: 12, text: 'Nhà nước có công cụ gì?', size: 46, fill: G_, max: 26 }] }, { mood: 'think' }),
  S(13, 13, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 14 · QUẢN LÝ ĐỒNG TIỀN', series: 'KINH TẾ VIỆT NAM', epAt: 13 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Quản lý đồng tiền nghĩa là gì =====
  S(14, 16, 'card', { kicker: 'THEO LUẬT NHNN', title: 'Ổn định giá trị đồng tiền', max: 30, size: 50, accent: G_, bullets: [{ at: 15, text: 'Chính sách tiền tệ quốc gia', icon: 'gov', col: B }, { at: 16, text: 'Mục tiêu cốt lõi: lạm phát', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),
  S(17, 21, 'compare', { left: { at: 17, icon: 'house', title: 'ĐỐI NỘI', sub: 'Sức mua trong nước: lạm phát', accent: M }, right: { at: 20, icon: 'globe', title: 'ĐỐI NGOẠI', sub: 'Tỷ giá: đổi được bao nhiêu ngoại tệ', accent: B }, foot: 'Ổn định có hai mặt', footAt: 17 }, { mood: 'think' }),
  S(22, 23, 'qbig', { icon: 'bank', col: B, lines: [{ at: 22, text: 'Tập trước: lãi suất, ngân hàng TW', size: 40, max: 22 }, { at: 23, text: 'Hôm nay: mặt đối ngoại', size: 50, fill: G_, max: 24 }] }, { mood: 'neutral' }),
  S(24, 25, 'list5', { items: [{ at: 24, icon: 'globe', col: G_, text: 'Tỷ giá hối đoái' }, { at: 25, icon: 'coin', col: B, text: 'Lãi suất' }, { at: 25, icon: 'bank', col: M, text: 'Tái cấp vốn' }, { at: 25, icon: 'lock', col: R_, text: 'Dự trữ bắt buộc' }, { at: 25, icon: 'scale', col: V, text: 'Thị trường mở' }] }, { mood: 'serious', tag: 'CÔNG CỤ CỦA THỐNG ĐỐC' }),

  // ===== PHẦN 3 · Tỷ giá là gì, vì sao quan trọng =====
  S(26, 27, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 26, text: 'Tỷ giá là gì?', size: 64, fill: G_, max: 20 }, { at: 27, text: 'Giá một đồng tiền tính bằng đồng tiền khác', size: 38, max: 20 }] }, { mood: 'neutral' }),
  S(28, 30, 'flow', { title: 'NỀN KINH TẾ MỞ', nodes: [{ id: 'vn', x: 220, y: 400, icon: 'house', label: 'Việt Nam', at: 28, col: M }, { id: 'w', x: 860, y: 400, icon: 'globe', label: 'Thế giới', at: 28, col: B }], edges: [{ from: 'vn', to: 'w', at: 29, label: 'thương mại', coins: 3 }], badge: { at: 30, text: 'Mọi giao dịch: đổi tiền', col: G_ } }, { mood: 'neutral' }),
  S(31, 31, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 31, text: 'Tỷ giá đổi, nhiều người cảm nhận', size: 44, max: 18 }] }, { mood: 'think' }),
  S(32, 35, 'list5', { items: [{ at: 32, icon: 'globe', col: B, text: 'Du học như chị Mai' }, { at: 33, icon: 'factory', col: G_, text: 'Doanh nghiệp nhập USD' }, { at: 34, icon: 'doc', col: R_, text: 'Người vay ngoại tệ' }, { at: 35, icon: 'person', col: M, text: 'Người nhận tiền gửi về' }] }, { mood: 'neutral', tag: 'AI CẢM NHẬN?' }),
  S(36, 37, 'qbig', { icon: 'q', col: G_, lines: [{ at: 36, text: 'Tác động lên giá hàng: video riêng', size: 40, max: 20 }, { at: 37, text: 'Ai điều hành tỷ giá, bằng cách nào?', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),

  // ===== PHẦN 4 · Tỷ giá trung tâm và biên độ =====
  S(38, 40, 'card', { kicker: 'CƠ CHẾ ĐIỀU HÀNH', title: 'Không thả nổi, không cố định', max: 32, size: 46, accent: B, bullets: [{ at: 39, text: 'Tỷ giá trung tâm và biên độ', icon: 'scale', col: G_ }, { at: 40, text: 'NHNN công bố tỷ giá hằng ngày', icon: 'gov', col: B }] }, { mood: 'neutral' }),
  S(41, 46, 'timeline', { title: 'TỶ GIÁ TRUNG TÂM USD/VND', items: [{ at: 41, date: '4/1/2016', text: 'Bắt đầu áp dụng cơ chế', col: B }, { at: 42, date: 'MỖI NGÀY', text: 'NHNN công bố trên website', col: G_ }, { at: 43, date: 'CĂN CỨ', text: 'Liên NH, đối tác, vĩ mô', col: M }], badge: { at: 46, text: 'Đổi hằng ngày, hai chiều', col: M } }, { mood: 'serious' }),
  S(47, 49, 'qbig', { icon: 'shield', col: B, lines: [{ at: 47, text: 'Rồi đến BIÊN ĐỘ', size: 56, fill: G_, max: 20 }, { at: 48, text: 'Ngân hàng mua bán USD giao ngay', size: 40, max: 20 }, { at: 49, text: 'Giá niêm yết không vượt khung', size: 42, fill: B, max: 18 }] }, { mood: 'serious' }),
  S(50, 51, 'compare', { left: { at: 50, icon: 'lock', title: 'TRƯỚC 17/10/2022', sub: 'Biên độ ± 3%', accent: B }, right: { at: 51, icon: 'shield', title: 'TỪ 17/10/2022', sub: 'Biên độ ± 5%', accent: R_ }, mid: '→', midAt: 51 }, { mood: 'serious', tag: 'BIÊN ĐỘ' }),
  S(52, 54, 'card', { kicker: 'VÍ DỤ GIẢ ĐỊNH', title: 'Trung tâm: 24.000 đ', max: 22, size: 60, accent: G_, bullets: [{ at: 53, text: 'Biên độ 5% = 1.200 đồng', icon: 'scale', col: B }, { at: 54, text: 'Từ 22.800 đến 25.200 đồng', icon: 'coin', col: G_ }] }, { mood: 'think' }),
  S(55, 56, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 55, text: 'Biên độ chỉ là khung cho phép', size: 44, max: 18 }, { at: 56, text: 'Giá cụ thể: từng ngân hàng quyết định', size: 40, fill: B, max: 20 }] }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Năm 2022, áp lực lên đồng tiền =====
  S(57, 58, 'qbig', { icon: 'q', col: R_, lines: [{ at: 57, text: 'Khi áp lực lên đồng tiền tăng?', size: 46, max: 16 }, { at: 58, text: 'Nhìn lại năm 2022', size: 56, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(59, 64, 'timeline', { title: 'NĂM 2022: VÌ SAO ĐÔ LA MẠNH?', items: [{ at: 59, date: 'ĐẦU NĂM 2022', text: 'Fed và nhiều NHTW tăng lãi suất', col: B }, { at: 61, date: 'XUNG ĐỘT NGA-UKRAINE', text: 'Xăng dầu, hàng hóa tăng giá', col: R_ }, { at: 62, date: 'HỆ QUẢ', text: 'USD hấp dẫn, nhu cầu USD tăng', col: G_ }], badge: { at: 64, text: 'IMF cũng ghi nhận áp lực', col: M } }, { mood: 'serious', tag: '2022' }),
  S(65, 67, 'card', { kicker: 'THÔNG CÁO 17/10/2022', title: 'NHNN phản ứng', max: 22, size: 64, accent: B, bullets: [{ at: 66, text: 'Theo dõi sát thị trường', icon: 'gov', col: B }, { at: 67, text: 'Sẵn sàng bán ngoại tệ', icon: 'coin', col: G_ }] }, { mood: 'serious' }),
  S(68, 68, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 68, text: 'Ba công cụ chính', size: 62, fill: G_, max: 20 }] }, { mood: 'neutral' }),
  S(69, 71, 'list5', { items: [{ at: 69, icon: 'globe', col: G_, text: 'Trung tâm: tín hiệu' }, { at: 70, icon: 'shield', col: B, text: 'Biên độ: giới hạn' }, { at: 71, icon: 'coin', col: M, text: 'Dự trữ: kho USD' }] }, { mood: 'neutral', tag: '3 CÔNG CỤ' }),

  // ===== PHẦN 6 · Dự trữ ngoại hối =====
  S(72, 72, 'card', { kicker: 'DỰ TRỮ NGOẠI HỐI', title: 'Tài sản bằng ngoại tệ', max: 30, size: 50, accent: G_, bullets: [{ at: 72, text: 'Nhà nước giữ, NHNN quản lý', icon: 'gov', col: B }] }, { mood: 'neutral' }),
  S(73, 75, 'list5', { items: [{ at: 73, icon: 'coin', col: G_, text: 'Ngoại tệ nước ngoài' }, { at: 74, icon: 'doc', col: B, text: 'Chứng khoán ngoại tệ' }, { at: 75, icon: 'globe', col: V, text: 'SDR và vị thế tại IMF' }, { at: 75, icon: 'seed', col: R_, text: 'Vàng do NHNN quản lý' }] }, { mood: 'neutral', tag: 'GỒM NHỮNG GÌ' }),
  S(76, 77, 'card', { kicker: 'MỤC ĐÍCH THEO LUẬT', title: 'Vì sao giữ dự trữ?', max: 22, size: 56, accent: M, bullets: [{ at: 76, text: 'Hỗ trợ chính sách tiền tệ', icon: 'scale', col: B }, { at: 77, text: 'Bảo đảm thanh toán', icon: 'shield', col: M }] }, { mood: 'neutral' }),
  S(78, 81, 'compare', { left: { at: 79, icon: 'person', title: 'CHỊ MAI', sub: 'Quỹ tiết kiệm dự phòng', accent: M }, right: { at: 81, icon: 'gov', title: 'QUỐC GIA', sub: 'Dự trữ ngoại hối', accent: B }, mid: '=', midAt: 81, foot: 'Quỹ dự phòng, khác quy mô', footAt: 78 }, { mood: 'happy' }),
  S(82, 82, 'flow', { title: 'KHI THỊ TRƯỜNG THIẾU ĐÔ LA', nodes: [{ id: 'n', x: 220, y: 400, icon: 'gov', label: 'NHNN', at: 82, col: B }, { id: 'm', x: 860, y: 400, icon: 'globe', label: 'Thị trường', at: 82, col: G_ }], edges: [{ from: 'n', to: 'm', at: 82, label: 'bán USD', coins: 3 }], badge: { at: 82, text: 'Cân cung cầu, bớt áp lực', col: M } }, { mood: 'serious' }),
  S(83, 83, 'qbig', { icon: 'shield', col: M, lines: [{ at: 83, text: 'Bằng chứng: đủ sức trả nợ nước ngoài và nhập khẩu', size: 40, max: 26 }] }, { mood: 'neutral' }),
  S(84, 86, 'card', { kicker: 'QUẢN LÝ DỰ TRỮ', title: 'Ai quản lý?', max: 20, size: 70, accent: B, bullets: [{ at: 84, text: 'Thủ tướng quyết định', icon: 'gov', col: B }, { at: 85, text: 'NHNN báo cáo, Bộ TC thanh tra', icon: 'doc', col: G_ }, { at: 86, text: 'An toàn, thanh khoản, sinh lời', icon: 'check', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Dự trữ hữu hạn =====
  S(87, 88, 'qbig', { icon: 'q', col: G_, lines: [{ at: 87, text: 'Sao không dùng dự trữ thật nhiều?', size: 44, max: 18 }, { at: 88, text: 'Vì dự trữ là hữu hạn', size: 54, fill: R_, max: 22 }] }, { mood: 'think' }),
  S(89, 93, 'gauge', { at: 89, v0: 0.8, v1: 0.45, moveAt: 89, dur: 3, label: 'DỰ TRỮ NGOẠI HỐI', sub: 'Bán USD can thiệp: kho vơi dần', badge: { at: 93, text: 'Chỉ nên hiểu là xu hướng giảm', col: R_ } }, { mood: 'serious', tag: '2022' }),
  S(94, 97, 'compare', { left: { at: 94, icon: 'lock', title: 'GIỮ QUÁ CHẶT', sub: 'Tiêu hao dự trữ, niềm tin yếu', accent: R_ }, right: { at: 97, icon: 'balloon', title: 'LINH HOẠT HƠN', sub: 'Giữ dự trữ, đồng tiền biến động', accent: B }, mid: 'vs', midAt: 97, foot: 'Một bài toán khó', footAt: 94 }, { mood: 'think' }),
  S(98, 99, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 98, text: 'IMF khuyến khích linh hoạt hơn', size: 44, max: 18 }, { at: 99, text: 'NHNN phải cân nhắc nhiều mục tiêu', size: 42, fill: G_, max: 20 }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Ưu điểm và đánh đổi =====
  S(100, 103, 'card', { kicker: 'MẶT TỐT', title: 'Tỷ giá ít biến động', max: 22, size: 60, accent: M, bullets: [{ at: 101, text: 'Doanh nghiệp dễ tính chi phí', icon: 'factory', col: G_ }, { at: 102, text: 'Người vay bớt lo cú sốc', icon: 'person', col: B }, { at: 103, text: 'Có điểm tham chiếu rõ ràng', icon: 'check', col: M }] }, { mood: 'happy' }),
  S(104, 104, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 104, text: 'Còn cái giá phải trả?', size: 54, fill: R_, max: 22 }] }, { mood: 'think' }),
  S(105, 111, 'list5', { items: [{ at: 105, icon: 'coin', col: R_, text: 'Dự trữ hữu hạn' }, { at: 106, icon: 'scale', col: G_, text: 'Giữ tỷ giá, cân lãi' }, { at: 108, icon: 'cross', col: B, text: 'Công cụ kéo ngược nhau' }, { at: 110, icon: 'globe', col: V, text: 'Giá lệch giá chợ' }] }, { mood: 'serious', tag: 'GIỚI HẠN' }),
  S(112, 113, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 112, text: 'Không có chế độ nào hoàn hảo', size: 44, max: 18 }, { at: 113, text: 'Ổn định, linh hoạt, nguồn lực', size: 44, fill: G_, max: 20 }] }, { mood: 'neutral' }),

  // ===== PHẦN 9 · Kết luận =====
  S(114, 117, 'compare', { left: { at: 114, icon: 'house', title: 'TRONG NƯỚC', sub: 'Giá trị: lạm phát', accent: M }, right: { at: 117, icon: 'globe', title: 'NGOÀI NƯỚC', sub: 'Giá trị: tỷ giá', accent: B }, foot: 'Quản lý đồng tiền = giữ giá trị', footAt: 114 }, { mood: 'neutral' }),
  S(118, 121, 'list5', { items: [{ at: 118, icon: 'globe', col: G_, text: 'Trung tâm: mỗi ngày' }, { at: 119, icon: 'shield', col: B, text: 'Biên độ ±5% từ 10/2022' }, { at: 120, icon: 'coin', col: R_, text: 'Áp lực: bán dự trữ' }, { at: 121, icon: 'scale', col: M, text: 'Dự trữ là hữu hạn' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(122, 123, 'qbig', { icon: 'person', col: M, lines: [{ at: 122, text: 'Với chị Mai: tỷ giá không đứng yên', size: 42, max: 20 }, { at: 123, text: 'Hiểu cơ chế, lập kế hoạch thực tế', size: 42, fill: M, max: 20 }] }, { mood: 'happy' }),
  S(124, 126, 'flow', { title: 'NHÀ NƯỚC CŨNG CẦN TIỀN', nodes: [{ id: 'g', x: 220, y: 400, icon: 'gov', label: 'Nhà nước', at: 124, col: B }, { id: 'l', x: 860, y: 400, icon: 'bank', label: 'Người cho vay', at: 125, col: G_ }], edges: [{ from: 'l', to: 'g', at: 125, label: 'vay', coins: 3 }], badge: { at: 126, text: 'Khoản vay: nợ công', col: R_ } }, { mood: 'think' }),
  S(127, 128, 'qbig', { icon: 'gov', col: R_, lines: [{ at: 127, text: 'Nợ công là gì?', size: 66, fill: R_, max: 18 }, { at: 127, text: 'Ai sẽ phải trả?', size: 50, fill: G_, max: 24 }, { at: 128, text: 'Video tiếp theo', size: 46, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(129, 130, 'cta', { next: 'Nợ công Việt Nam là gì?', nextAt: 129, likeAt: 129, subAt: 130, bellAt: 130 }, { mood: 'happy' }),
  S(131, 132, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 131 }, { mood: 'happy' }),
];
