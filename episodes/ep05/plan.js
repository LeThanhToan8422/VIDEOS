// Scene plan for episode 05 (Lãi suất ngân hàng được quyết định như thế nào?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '05', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ',
  hosts: { L: { cast: 'borrower', label: 'NGƯỜI VAY', col: '#e8833a' }, R: { cast: 'banker', label: 'NGÂN HÀNG', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một phần trăm =====
  S(1, 3, 'qbig', { icon: 'house', col: G_, lines: [{ at: 1, text: 'Anh Nam vay 2 tỷ đồng mua nhà', size: 44, max: 28 }, { at: 2, text: 'Lãi suất 8%/năm, cố định 20 năm', size: 42, fill: B, max: 30 }, { at: 3, text: 'Trả mỗi tháng ≈ 16,7 triệu', size: 48, fill: G_, max: 26 }] }, { mood: 'neutral' }),
  S(4, 6, 'compare', { left: { at: 4, icon: 'bank', title: '8%/NĂM', sub: '≈ 16,7 triệu mỗi tháng', accent: M }, right: { at: 5, icon: 'bank', title: '9%/NĂM', sub: '≈ 18 triệu mỗi tháng', accent: R_ }, foot: 'Chênh hơn 1,2 triệu mỗi tháng', footAt: 6 }, { mood: 'think' }),
  S(7, 8, 'qbig', { icon: 'coin', col: R_, glow: R_, lines: [{ at: 7, text: 'Cả 20 năm: trả thêm ≈ 300 triệu', size: 44, fill: R_, max: 28 }, { at: 8, text: 'Chỉ vì 1%', size: 100, fill: G_, max: 10 }] }, { mood: 'shock' }),
  S(9, 11, 'qbig', { icon: 'q', qmarks: true, col: G_, lines: [{ at: 9, text: 'Con số nhỏ này do ai quyết định?', size: 44, max: 28 }, { at: 10, text: 'Ngân hàng muốn đặt bao nhiêu cũng được?', size: 40, fill: R_, max: 32 }, { at: 11, text: 'Hay một cơ quan quyết định chung?', size: 42, fill: M, max: 30 }] }, { mood: 'think' }),
  S(12, 13, 'qbig', { icon: 'scale', col: B, lines: [{ at: 12, text: 'Câu trả lời không đơn giản', size: 46 }, { at: 13, text: 'Lãi suất hình thành như thế nào?', size: 44, fill: G_, max: 28 }] }, { mood: 'think' }),
  S(14, 14, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 05 · LÃI SUẤT', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ', epAt: 14 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Lãi suất là gì =====
  S(15, 17, 'card', { kicker: 'ĐỊNH NGHĨA ĐƠN GIẢN NHẤT', title: 'Lãi suất = giá của tiền', max: 22, size: 56, accent: G_, bullets: [{ at: 16, text: 'Chi phí của quyền dùng tiền vay', icon: 'coin', col: G_ }, { at: 17, text: 'Giá của việc dùng tiền người khác', icon: 'person', col: M }] }, { mood: 'neutral' }),
  S(18, 21, 'compare', { left: { at: 18, icon: 'person', title: 'BẠN GỬI TIỀN', sub: 'Ngân hàng trả lãi cho bạn', accent: M }, right: { at: 20, icon: 'bank', title: 'BẠN VAY TIỀN', sub: 'Bạn trả lãi cho ngân hàng', accent: R_ }, mid: 'giá', midAt: 19, foot: 'Ai dùng tiền của người khác thì trả giá', footAt: 21 }, { mood: 'think' }),
  S(22, 24, 'card', { kicker: 'NHƯ MỌI MỨC GIÁ', title: 'Cung và cầu', max: 20, size: 80, accent: B, bullets: [{ at: 23, text: 'Nhiều người cần vay, tiền ít → lãi suất tăng', icon: 'balloon', col: R_ }, { at: 24, text: 'Tiền dư, ít người vay → lãi suất giảm', icon: 'seed', col: M }] }, { mood: 'think' }),
  S(25, 26, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 25, text: 'Không chỉ có cung cầu', size: 46 }, { at: 26, text: 'Còn quyết định của ngân hàng trung ương', size: 40, fill: G_, max: 32 }] }, { mood: 'serious' }),

  // ===== PHẦN 3 · Hai tầng =====
  S(27, 28, 'qbig', { icon: 'scale', col: B, lines: [{ at: 27, text: 'Ở Việt Nam: lãi suất có 2 tầng', size: 46, max: 26 }, { at: 28, text: 'Tầng 1: lãi suất điều hành của Ngân hàng Nhà nước', size: 38, fill: G_, max: 36 }] }, { mood: 'neutral' }),
  S(29, 31, 'card', { kicker: 'LUẬT NGÂN HÀNG NHÀ NƯỚC', title: 'Thống đốc quyết định công cụ', max: 22, size: 52, accent: G_, bullets: [{ at: 30, text: 'Tái cấp vốn, lãi suất, tỷ giá, dự trữ bắt buộc', icon: 'gov', col: G_ }, { at: 31, text: 'Công bố lãi suất tái cấp vốn, lãi suất cơ bản', icon: 'doc', col: B }] }, { mood: 'serious', tag: 'LUẬT' }),
  S(32, 34, 'flow', { title: 'LÃI SUẤT ĐIỀU HÀNH LÀ GIÁ CHO AI?', nodes: [{ id: 'g', x: 200, y: 400, icon: 'gov', label: 'Ngân hàng Nhà nước', at: 33, col: G_ }, { id: 'b', x: 880, y: 400, icon: 'bank', label: 'Tổ chức tín dụng', at: 33, col: B }], edges: [{ from: 'g', to: 'b', at: 34, label: 'vay ngắn hạn' }], badge: { at: 32, text: 'Không phải lãi bạn vay', col: R_ } }, { mood: 'think' }),
  S(35, 38, 'card', { kicker: 'TẦNG 2 · NGÂN HÀNG TM', title: 'Lãi suất gửi và vay', max: 22, size: 54, accent: M, bullets: [{ at: 36, text: 'Chủ yếu do ngân hàng và khách hàng thỏa thuận', icon: 'person', col: M }, { at: 37, text: 'Dựa trên cung cầu vốn, nhu cầu, tín nhiệm', icon: 'scale', col: B }, { at: 38, text: 'Mỗi ngân hàng, mỗi khách có thể khác nhau', icon: 'bank', col: G_ }] }, { mood: 'neutral' }),
  S(39, 42, 'flow', { title: 'HAI TẦNG LIÊN QUAN CHẶT CHẼ', nodes: [{ id: 'g', x: 180, y: 330, icon: 'gov', label: 'Ngân hàng Nhà nước', at: 40, col: G_ }, { id: 'b', x: 540, y: 330, icon: 'bank', label: 'Ngân hàng thương mại', at: 41, col: B }, { id: 'p', x: 900, y: 330, icon: 'person', label: 'Bạn', at: 41, col: M }], edges: [{ from: 'g', to: 'b', at: 40, label: 'chi phí vốn' }, { from: 'b', to: 'p', at: 41, label: 'theo' }], badge: { at: 42, text: 'NHTW làm điểm tham chiếu', col: G_ } }, { mood: 'think' }),
  S(43, 45, 'card', { kicker: 'ĐÔI KHI CÓ MỨC TRẦN', title: 'Lãi suất tối đa', max: 20, size: 70, accent: R_, bullets: [{ at: 44, text: 'Một số khoản vay ngắn hạn bằng VND, lĩnh vực ưu tiên', icon: 'bag', col: B }, { at: 45, text: 'Không vượt mức Thống đốc quy định từng thời kỳ', icon: 'lock', col: R_ }] }, { mood: 'serious', tag: 'MỨC TRẦN' }),

  // ===== PHẦN 4 · Lớp lãi suất cho vay =====
  S(46, 48, 'flow', { title: 'NGÂN HÀNG PHẢI CÓ TIỀN ĐỂ CHO VAY', nodes: [{ id: 'p', x: 200, y: 400, icon: 'person', label: 'Người gửi tiền', at: 48, col: M }, { id: 'b', x: 880, y: 400, icon: 'bank', label: 'Ngân hàng', at: 47, col: B }], edges: [{ from: 'p', to: 'b', at: 48, label: 'tiền gửi' }], badge: { at: 48, text: 'Phải trả lãi tiền gửi', col: R_ } }, { mood: 'think' }),
  S(49, 50, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 49, text: 'Ngân hàng kiếm tiền từ chênh lệch lãi', size: 42, max: 30 }, { at: 50, text: 'Lớp 1: chi phí vận hành', size: 46, fill: B, max: 26 }] }, { mood: 'neutral' }),
  S(51, 56, 'compare', { left: { at: 52, icon: 'factory', title: 'DOANH NGHIỆP LỚN', sub: 'Tài chính vững → lãi suất thấp hơn', accent: M }, right: { at: 55, icon: 'person', title: 'LỊCH SỬ TÍN DỤNG YẾU', sub: 'Rủi ro cao → lãi suất cao hơn', accent: R_ }, mid: 'rủi ro', midAt: 54, foot: 'Lớp 2: phần bù rủi ro', footAt: 51 }, { mood: 'think' }),
  S(57, 58, 'qbig', { icon: 'bank', col: B, lines: [{ at: 57, text: 'Ngân hàng cũng là một doanh nghiệp', size: 42, max: 30 }, { at: 58, text: 'Lớp 3: lợi nhuận cho cổ đông', size: 46, fill: G_, max: 28 }] }, { mood: 'neutral' }),
  S(59, 62, 'list5', { items: [{ at: 60, icon: 'coin', col: G_, text: 'Chi phí huy động vốn' }, { at: 60, icon: 'factory', col: B, text: 'Chi phí vận hành' }, { at: 60, icon: 'shield', col: R_, text: 'Phần bù rủi ro' }, { at: 60, icon: 'seed', col: M, text: 'Lợi nhuận' }] }, { mood: 'serious', tag: 'LÃI SUẤT CHO VAY' }),

  // ===== PHẦN 5 · Ngân hàng trung ương tăng giảm lãi suất =====
  S(63, 64, 'qbig', { icon: 'q', qmarks: true, col: G_, lines: [{ at: 63, text: 'Vì sao NHTW tăng hoặc giảm lãi suất?', size: 42, max: 30 }, { at: 64, text: 'Giữ kinh tế ổn định, giá cả ổn định', size: 42, fill: G_, max: 32 }] }, { mood: 'think' }),
  S(65, 67, 'card', { kicker: 'VÍ DỤ · FED (MỸ)', title: 'Hai mục tiêu', max: 24, size: 80, accent: B, bullets: [{ at: 66, text: 'Việc làm tối đa · giá cả ổn định', icon: 'person', col: M }, { at: 67, text: 'Lạm phát thấp, ổn định: 2% mỗi năm', icon: 'scale', col: G_ }] }, { mood: 'serious' }),
  S(68, 70, 'flow', { title: 'CÔNG CỤ CHÍNH CỦA FED', nodes: [{ id: 'a', x: 200, y: 400, icon: 'bank', label: 'Ngân hàng', at: 69, col: B }, { id: 'b', x: 880, y: 400, icon: 'bank', label: 'Ngân hàng', at: 69, col: M }], edges: [{ from: 'a', to: 'b', at: 70, label: 'vay qua đêm' }], badge: { at: 68, text: 'Mục tiêu lãi suất liên bang', col: G_ } }, { mood: 'neutral' }),
  S(71, 72, 'compare', { left: { at: 71, icon: 'balloon', title: 'KINH TẾ QUÁ NÓNG', sub: 'Giá tăng nhanh → TĂNG lãi suất', accent: R_ }, right: { at: 72, icon: 'bank', title: 'VAY ĐẮT HƠN', sub: 'Vay ít, chi tiêu ít → giá hạ nhiệt', accent: B }, mid: '→', midAt: 72 }, { mood: 'think' }),
  S(73, 74, 'compare', { left: { at: 73, icon: 'cross', title: 'KINH TẾ YẾU', sub: 'Ngại vay, ngại chi → GIẢM lãi suất', accent: B }, right: { at: 74, icon: 'seed', title: 'VAY RẺ HƠN', sub: 'Kích thích chi tiêu, đầu tư, việc làm', accent: M }, mid: '→', midAt: 74 }, { mood: 'think' }),
  S(75, 77, 'timeline', { title: 'FED NĂM 2023', items: [{ at: 76, date: '26/7/2023', text: 'Nâng mục tiêu lãi suất liên bang', col: R_ }, { at: 76, date: '5,25% – 5,5%', text: 'Mức mục tiêu mới', col: G_ }, { at: 77, date: 'CAM KẾT', text: 'Đưa lạm phát về 2%', col: B }] }, { mood: 'serious' }),
  S(78, 79, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 78, text: 'Lãi suất = công cụ kiểm soát lạm phát', size: 42, max: 30 }, { at: 79, text: 'Cho đi vay trở nên ĐẮT hơn', size: 48, fill: R_, max: 26 }] }, { mood: 'serious' }),

  // ===== PHẦN 6 · Lãi suất chạm cuộc sống =====
  S(80, 82, 'qbig', { icon: 'person', col: M, lines: [{ at: 80, text: 'Chỉ liên quan ngân hàng và chuyên gia?', size: 40, max: 32 }, { at: 81, text: 'Lãi suất chạm vào cuộc sống nhiều cách', size: 42, fill: G_, max: 32 }, { at: 82, text: 'Thứ nhất: người đi vay', size: 46, fill: B, max: 26 }] }, { mood: 'think' }),
  S(83, 84, 'qbig', { icon: 'house', col: R_, lines: [{ at: 83, text: '+1% → trả thêm mỗi tháng', size: 46, fill: R_, max: 28 }, { at: 84, text: 'Vay thả nổi: khoản trả đổi theo thị trường', size: 40, fill: G_, max: 32 }] }, { mood: 'worried' }),
  S(85, 87, 'card', { kicker: 'THỨ HAI', title: 'Người gửi tiền', max: 20, size: 80, accent: M, bullets: [{ at: 86, text: 'Lãi suất cao → tiền tiết kiệm sinh lời nhiều hơn', icon: 'coin', col: G_ }, { at: 87, text: 'Nhớ so sánh với lạm phát (video sau)', icon: 'balloon', col: R_ }] }, { mood: 'neutral' }),
  S(88, 90, 'card', { kicker: 'THỨ BA', title: 'Doanh nghiệp', max: 20, size: 80, accent: B, bullets: [{ at: 89, text: 'Vốn đắt: hoãn mở rộng, giảm đầu tư, cắt tuyển dụng', icon: 'factory', col: R_ }, { at: 90, text: 'Vốn rẻ: nhiều dự án mới được thực hiện', icon: 'seed', col: M }] }, { mood: 'neutral' }),
  S(91, 94, 'compare', { left: { at: 92, icon: 'house', title: 'LÃI SUẤT THẤP', sub: 'Dễ vay mua nhà, cổ phiếu → cầu tăng, giá có thể tăng', accent: M }, right: { at: 94, icon: 'house', title: 'LÃI SUẤT TĂNG', sub: 'Nhu cầu giảm → giá có thể chững lại hoặc giảm', accent: R_ }, foot: 'Thứ tư: giá tài sản', footAt: 91 }, { mood: 'think' }),
  S(95, 96, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 95, text: 'Thứ năm: toàn bộ nền kinh tế', size: 44, fill: B, max: 28 }, { at: 96, text: 'Lãi suất tác động đến tốc độ tăng trưởng', size: 40, fill: G_, max: 32 }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Cố định hay thả nổi =====
  S(97, 99, 'card', { kicker: 'CÁCH 1', title: 'Lãi suất cố định', max: 20, size: 80, accent: M, bullets: [{ at: 99, text: 'Giữ nguyên trong thời gian đã thỏa thuận', icon: 'lock', col: M }] }, { mood: 'neutral', tag: 'CỐ ĐỊNH' }),
  S(100, 102, 'card', { kicker: 'CÁCH 2', title: 'Lãi suất thả nổi', max: 20, size: 80, accent: B, bullets: [{ at: 101, text: 'Đổi từng kỳ theo công thức hợp đồng', icon: 'doc', col: B }, { at: 102, text: 'Gắn với mặt bằng lãi suất thị trường', icon: 'scale', col: G_ }] }, { mood: 'neutral', tag: 'THẢ NỔI' }),
  S(103, 105, 'flow', { title: 'VAY MUA NHÀ DÀI HẠN THƯỜNG THẾ NÀY', nodes: [{ id: 'f', x: 200, y: 400, icon: 'lock', label: 'Cố định', at: 104, col: M }, { id: 'v', x: 880, y: 400, icon: 'balloon', label: 'Thả nổi', at: 104, col: B }], edges: [{ from: 'f', to: 'v', at: 104, label: 'sau thời gian đầu' }], badge: { at: 105, text: 'Đọc kỹ hợp đồng', col: R_ } }, { mood: 'serious' }),
  S(106, 109, 'compare', { left: { at: 107, icon: 'balloon', title: 'LÃI SUẤT TĂNG +1%', sub: 'Anh Nam trả thêm mỗi tháng', accent: R_ }, right: { at: 109, icon: 'seed', title: 'LÃI SUẤT GIẢM', sub: 'Khoản trả của anh giảm theo', accent: M }, foot: 'Quay lại anh Nam (vay thả nổi)', footAt: 106 }, { mood: 'think' }),
  S(110, 112, 'qbig', { icon: 'scale', col: B, lines: [{ at: 110, text: 'Thả nổi: chia sẻ rủi ro với ngân hàng', size: 42, max: 30 }, { at: 111, text: 'Lãi suất tăng → người vay chịu thêm', size: 42, fill: R_, max: 30 }, { at: 112, text: 'Lãi suất giảm → người vay được lợi', size: 42, fill: M, max: 30 }] }, { mood: 'think' }),
  S(113, 116, 'compare', { left: { at: 114, icon: 'lock', title: 'CỐ ĐỊNH', sub: 'Yên tâm: biết trước số tiền phải trả', accent: M }, right: { at: 115, icon: 'cross', title: 'NHƯNG…', sub: 'Thị trường giảm, bạn vẫn trả mức cũ', accent: R_ }, foot: 'Không có lựa chọn nào luôn tốt hơn', footAt: 116 }, { mood: 'think' }),
  S(117, 120, 'qbig', { icon: 'shield', col: G_, lines: [{ at: 117, text: 'Điều quan trọng: chịu đựng được', size: 42, max: 30 }, { at: 118, text: 'Trước khi vay, thử tính:', size: 44, fill: G_, max: 28 }, { at: 119, text: 'Lãi tăng thêm 1–2%, thu nhập còn trả nổi?', size: 38, fill: B, max: 36 }, { at: 120, text: 'Nếu không: khoản vay quá rủi ro', size: 42, fill: R_, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 8 · Bài toán cân bằng =====
  S(121, 123, 'compare', { left: { at: 122, icon: 'balloon', title: 'GIÁ TĂNG NHANH', sub: 'Tăng lãi suất', accent: R_ }, right: { at: 123, icon: 'cross', title: 'NỀN KINH TẾ YẾU', sub: 'Giảm lãi suất', accent: M }, foot: 'Tăng quá mạnh: doanh nghiệp khó khăn, việc làm giảm', footAt: 123 }, { mood: 'think' }),
  S(124, 125, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 124, text: 'Giảm quá sâu, quá lâu → tiền rẻ vào đầu cơ', size: 40, max: 34 }, { at: 125, text: 'Giá tài sản tăng nhanh · lạm phát quay lại', size: 40, fill: R_, max: 34 }] }, { mood: 'worried' }),
  S(126, 128, 'qbig', { icon: 'seed', col: B, lines: [{ at: 126, text: 'Tác động cần THỜI GIAN mới thấm', size: 44, max: 30 }, { at: 127, text: 'Quyết định hôm nay, kết quả sau nhiều tháng', size: 40, fill: G_, max: 34 }, { at: 128, text: 'Phải quyết định dựa trên dự báo', size: 42, fill: M, max: 30 }] }, { mood: 'think' }),
  S(129, 131, 'card', { kicker: 'Ở VIỆT NAM', title: 'Nhiều mục tiêu cùng lúc', max: 22, size: 54, accent: G_, bullets: [{ at: 130, text: 'Chỉ tiêu lạm phát hằng năm, Chính phủ trình Quốc hội', icon: 'gov', col: G_ }, { at: 131, text: 'Ổn định tỷ giá, an toàn hệ thống ngân hàng', icon: 'shield', col: B }] }, { mood: 'serious' }),
  S(132, 133, 'qbig', { icon: 'scale', col: M, lines: [{ at: 132, text: 'Quyết định lãi suất luôn là sự CÂN BẰNG', size: 42, max: 30 }, { at: 133, text: 'Không có công thức đúng mọi hoàn cảnh', size: 40, fill: G_, max: 34 }] }, { mood: 'think' }),

  // ===== PHẦN 9 · Kết luận =====
  S(134, 135, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 134, text: 'Tóm tắt lại', size: 50 }, { at: 135, text: 'Lãi suất là GIÁ của việc dùng tiền', size: 44, fill: G_, max: 30 }] }, { mood: 'neutral' }),
  S(136, 141, 'list5', { items: [{ at: 136, icon: 'scale', col: G_, text: 'Cung cầu · chi phí · rủi ro' }, { at: 137, icon: 'gov', col: B, text: 'NHNN điều hành chính sách' }, { at: 138, icon: 'bank', col: M, text: 'Ngân hàng TM thỏa thuận' }, { at: 139, icon: 'shield', col: V, text: 'NHTW đổi lãi suất để ổn định' }, { at: 140, icon: 'person', col: R_, text: 'Hiểu lãi suất = hiểu ví mình' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(142, 144, 'qbig', { icon: 'q', qmarks: true, col: R_, lines: [{ at: 142, text: 'Còn một câu hỏi quan trọng', size: 46 }, { at: 143, text: 'Lãi ghi trên giấy ≠ tiền bạn thực sự lời', size: 40, fill: G_, max: 34 }, { at: 144, text: 'Vì còn có LẠM PHÁT', size: 52, fill: R_, max: 24 }] }, { mood: 'think' }),
  S(145, 146, 'qbig', { icon: 'q', qmarks: true, col: G_, lines: [{ at: 145, text: 'Vì sao gửi tiền ngân hàng có thể không giúp bạn giàu lên?', size: 38, max: 40 }, { at: 146, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(147, 148, 'cta', { next: 'Vì sao gửi tiền ngân hàng có thể không giúp bạn giàu lên?', nextAt: 147, likeAt: 147, subAt: 148, bellAt: 148 }, { mood: 'happy' }),
  S(149, 150, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ', epAt: 149 }, { mood: 'happy' }),
];
