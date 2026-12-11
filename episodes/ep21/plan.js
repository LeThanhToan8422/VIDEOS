// Scene plan for episode 21 (video 31: Vì sao Mỹ có thể in tiền?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '21', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'depositor', label: 'ANH MINH', col: '#e8833a' }, R: { cast: 'governor', label: 'NHÀ KINH TẾ', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Câu hỏi của anh Minh (1-12) =====
  S(1, 3, 'card', { kicker: 'NHÂN VẬT GIẢ ĐỊNH', title: 'Anh Minh, 30 tuổi', max: 20, size: 66, accent: G_, bullets: [{ at: 1, text: 'Kỹ sư ở Hà Nội', icon: 'person', col: B }, { at: 3, text: 'Tiết kiệm 500 triệu đồng', icon: 'coin', col: M }] }, { mood: 'neutral', tag: 'GIẢ ĐỊNH' }),
  S(4, 4, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 4, text: 'Mỹ bơm hàng nghìn tỷ đô la', size: 48, max: 18 }] }, { mood: 'shock' }),
  S(5, 7, 'compare', { left: { at: 5, icon: 'coin', title: 'IN THẬT NHIỀU', sub: 'Ai cũng giàu?', accent: G_ }, right: { at: 6, icon: 'q', title: 'ĐÔ LA CÒN ĐÓ', sub: 'Vì sao vẫn có giá?', accent: B }, mid: 'vs', midAt: 6, foot: 'Không đơn giản như "in tiền"', footAt: 7 }, { mood: 'think' }),
  S(8, 12, 'list5', { items: [{ at: 8, icon: 'bank', col: B, text: 'Từ máy in đến Fed' }, { at: 9, icon: 'globe', col: G_, text: 'Vì sao đô la đặc biệt' }, { at: 10, icon: 'coin', col: M, text: 'Năm 2020: chuyện gì' }, { at: 11, icon: 'balloon', col: R_, text: 'Khi in vượt tầm' }, { at: 12, icon: 'scale', col: V, text: 'Giới hạn ở đâu?' }] }, { mood: 'neutral', tag: 'VIDEO NÀY' }),

  // ===== PHẦN 2 · In tiền thực ra là gì? (13-27) =====
  S(13, 14, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 13, text: 'Máy in chạy ngày đêm?', size: 48, max: 22 }, { at: 14, text: 'Thực tế khác khá nhiều', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(15, 16, 'compare', { left: { at: 15, icon: 'coin', title: 'TIỀN MẶT', sub: 'Phần nhỏ nhất', accent: R_ }, right: { at: 16, icon: 'bank', title: 'SỐ DƯ TK', sub: 'Con số trên máy tính', accent: M }, mid: 'vs', midAt: 16 }, { mood: 'neutral' }),
  S(17, 21, 'flow', { title: 'NGÂN HÀNG CHO VAY', nodes: [{ id: 'b', x: 200, y: 400, icon: 'bank', label: 'Ngân hàng', at: 18, col: B }, { id: 'p', x: 880, y: 400, icon: 'person', label: 'Bạn', at: 19, col: M }], edges: [{ from: 'b', to: 'p', at: 20, coins: true, label: 'ghi số dư' }], badge: { at: 21, text: 'Tiền gửi mới ra đời', col: G_ } }, { mood: 'think' }),
  S(22, 24, 'card', { kicker: 'NGÂN HÀNG ANH · 2014', title: 'Ai tạo ra tiền?', max: 20, size: 66, accent: B, bullets: [{ at: 22, text: 'Bài viết năm 2014', icon: 'doc', col: B }, { at: 23, text: 'Phần lớn tiền: từ cho vay', icon: 'bank', col: M }, { at: 24, text: '79% tiền gửi, 3% tiền mặt', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(25, 26, 'card', { kicker: 'CHO VAY CÓ GIỚI HẠN', title: 'Ba lực cản', max: 20, size: 70, accent: R_, bullets: [{ at: 25, text: 'Lợi nhuận', icon: 'coin', col: G_ }, { at: 26, text: 'Quy định an toàn', icon: 'shield', col: B }, { at: 26, text: 'Chính sách tiền tệ', icon: 'gov', col: M }] }, { mood: 'serious' }),
  S(27, 27, 'qbig', { icon: 'gov', col: B, lines: [{ at: 27, text: 'Fed: Cục Dự trữ Liên bang Mỹ', size: 46, max: 18 }] }, { mood: 'neutral' }),

  // ===== PHẦN 3 · Fed tạo ra tiền như thế nào? (28-48) =====
  S(28, 30, 'card', { kicker: 'FED LÀ AI?', title: 'Fed', max: 20, size: 96, accent: B, bullets: [{ at: 28, text: 'Ngân hàng trung ương Mỹ', icon: 'gov', col: B }, { at: 29, text: 'Tạo ra "tiền dự trữ"', icon: 'coin', col: G_ }, { at: 30, text: 'Số dư ngân hàng tại Fed', icon: 'bank', col: M }] }, { mood: 'neutral' }),
  S(31, 34, 'flow', { title: 'FED MUA TRÁI PHIẾU', nodes: [{ id: 'f', x: 200, y: 400, icon: 'gov', label: 'Fed', at: 31, col: B }, { id: 's', x: 880, y: 400, icon: 'bank', label: 'Tổ chức tài chính', at: 32, col: G_ }], edges: [{ from: 'f', to: 's', at: 33, coins: true, label: 'ghi có' }], badge: { at: 34, text: 'Tiền mới ra đời', col: M } }, { mood: 'think' }),
  S(35, 36, 'compare', { left: { at: 35, icon: 'coin', title: 'FED MUA NHIỀU', sub: 'Nới lỏng định lượng', accent: M }, right: { at: 36, icon: 'scale', title: 'FED THU HẸP', sub: 'Tiền dự trữ giảm', accent: R_ }, mid: 'vs', midAt: 36 }, { mood: 'neutral' }),
  S(37, 39, 'qbig', { icon: 'q', col: R_, lines: [{ at: 37, text: 'Một hiểu nhầm phổ biến', size: 44, fill: R_, max: 22 }, { at: 38, text: 'Fed không đưa tiền thẳng cho chính phủ', size: 40, max: 40 }, { at: 39, text: 'Chỉ mua bán trên thị trường mở', size: 38, fill: G_, max: 34 }] }, { mood: 'serious' }),
  S(40, 44, 'timeline', { title: 'FED VÀ BỘ TÀI CHÍNH', items: [{ at: 40, date: 'NY FED', text: 'Nghiên cứu về việc mua trực tiếp', col: B }, { at: 41, date: '1935', text: 'Cấm Fed mua thẳng từ Bộ Tài chính', col: R_ }, { at: 42, date: '1981', text: 'Ngoại lệ cuối cùng hết hạn', col: G_ }, { at: 43, date: 'HIỆN NAY', text: 'Chính phủ phải vay hoặc thu thuế', col: M }] }, { mood: 'think' }),
  S(45, 48, 'card', { kicker: 'MỤC TIÊU CỦA FED', title: '2% lạm phát', max: 20, size: 76, accent: G_, bullets: [{ at: 46, text: 'Dài hạn, đo bằng chỉ số PCE', icon: 'scale', col: G_ }, { at: 47, text: 'Và việc làm tối đa', icon: 'person', col: B }, { at: 48, text: 'Phanh và chân ga', icon: 'gov', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Vì sao đồng đô la đặc biệt? (49-67) =====
  S(49, 52, 'qbig', { icon: 'globe', col: B, lines: [{ at: 49, text: 'Nước nào cũng có ngân hàng trung ương', size: 40, max: 22 }, { at: 51, text: 'Đô la: tiền của cả thế giới', size: 46, fill: G_, max: 30 }] }, { mood: 'think' }),
  S(53, 56, 'compare', { left: { at: 53, icon: 'globe', title: '88%', sub: 'Ngoại hối có đô la', accent: B }, right: { at: 55, icon: 'bank', title: '~57%', sub: 'Dự trữ của NHTW', accent: G_ }, mid: 'vs', midAt: 55, foot: 'BIS năm 2022 · IMF năm 2025', footAt: 56 }, { mood: 'neutral', tag: 'ĐÔ LA' }),
  S(57, 61, 'timeline', { title: 'VÌ SAO ĐÔ LA Ở TRUNG TÂM', items: [{ at: 57, date: 'LỊCH SỬ', text: 'Vị thế bắt nguồn từ lịch sử', col: B }, { at: 58, date: '1944', text: 'Bretton Woods: đô la gắn với vàng', col: G_ }, { at: 59, date: '1971', text: 'Nixon chấm dứt đổi đô la ra vàng', col: R_ }, { at: 60, date: 'SAU ĐÓ', text: 'Thị trường Mỹ lớn, sâu, dễ giao dịch', col: M }] }, { mood: 'think' }),
  S(62, 63, 'flow', { title: 'ĐÔ LA TRONG THƯƠNG MẠI', nodes: [{ id: 'w', x: 200, y: 400, icon: 'globe', label: 'Nhiều nước', at: 62, col: B }, { id: 'u', x: 880, y: 400, icon: 'gov', label: 'Nước Mỹ', at: 62, col: G_ }], edges: [{ from: 'w', to: 'u', at: 62, coins: true, label: 'cần đô la' }], badge: { at: 63, text: 'Vay chi phí thấp hơn', col: M } }, { mood: 'neutral' }),
  S(64, 67, 'qbig', { icon: 'lock', col: G_, lines: [{ at: 64, text: 'Có người gọi là đặc quyền', size: 44, max: 30 }, { at: 65, text: 'Nhưng không miễn phí', size: 46, fill: R_, max: 20 }, { at: 66, text: 'Dựa trên niềm tin', size: 44, fill: B, max: 20 }, { at: 67, text: 'Niềm tin có thể bị bào mòn', size: 40, fill: G_, max: 32 }] }, { mood: 'serious' }),

  // ===== PHẦN 5 · Năm 2020 (68-83) =====
  S(68, 69, 'qbig', { icon: 'q', col: G_, lines: [{ at: 68, text: 'Trở lại anh Minh', size: 46, max: 22 }, { at: 69, text: 'Tiêu đề ấy từ đâu ra?', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(70, 72, 'card', { kicker: 'ĐẦU NĂM 2020', title: 'Đại dịch', max: 20, size: 84, accent: R_, bullets: [{ at: 71, text: 'Cửa hàng đóng, mất việc', icon: 'cross', col: R_ }, { at: 72, text: 'Fed mua trái phiếu ồ ạt', icon: 'bank', col: B }] }, { mood: 'worried' }),
  S(73, 75, 'compare', { left: { at: 73, icon: 'bank', title: 'TRƯỚC DỊCH', sub: '4,2–4,3 nghìn tỷ đô la', accent: B }, right: { at: 74, icon: 'bank', title: 'THÁNG 3/2022', sub: '~8,9 nghìn tỷ đô la', accent: R_ }, mid: '→', midAt: 74, foot: 'Tài sản của Fed tăng hơn gấp đôi', footAt: 75 }, { mood: 'shock', tag: 'TÀI SẢN FED' }),
  S(76, 80, 'gauge', { at: 76, v0: 0.1, v1: 0.85, moveAt: 78, dur: 3, label: 'TIỀN M2 TĂNG/NĂM', sub: 'Đỉnh 26,9% vào tháng 2/2021', badge: { at: 80, text: 'Mạnh hơn cả sau 2008', col: R_ } }, { mood: 'shock', tag: 'LƯỢNG TIỀN' }),
  S(81, 83, 'card', { kicker: 'MẶT TÍCH CỰC', title: 'Cứu hệ thống', max: 20, size: 70, accent: M, bullets: [{ at: 81, text: 'Thị trường không đóng băng', icon: 'shield', col: M }, { at: 82, text: 'Hộ gia đình có thu nhập', icon: 'house', col: B }, { at: 83, text: 'Nhưng tiền đi về đâu?', icon: 'q', col: G_ }] }, { mood: 'think' }),

  // ===== PHẦN 6 · Lạm phát quay trở lại (84-102) =====
  S(84, 85, 'qbig', { icon: 'bag', col: R_, lines: [{ at: 84, text: 'Năm 2021–2022', size: 46, max: 22 }, { at: 85, text: 'Giá cả tăng nhanh', size: 50, fill: R_, max: 20 }] }, { mood: 'worried' }),
  S(86, 88, 'card', { kicker: 'LẠM PHÁT MỸ 6/2022', title: '9,1%', max: 20, size: 92, accent: R_, bullets: [{ at: 86, text: 'So với cùng kỳ năm trước', icon: 'bag', col: B }, { at: 87, text: 'Cao nhất từ cuối năm 1981', icon: 'cross', col: R_ }, { at: 88, text: 'Giá thực phẩm +10,4%', icon: 'house', col: G_ }] }, { mood: 'shock', tag: 'LẠM PHÁT' }),
  S(89, 92, 'list5', { items: [{ at: 89, icon: 'q', col: G_, text: 'Nhiều nguyên nhân' }, { at: 90, icon: 'factory', col: B, text: 'Chuỗi cung ứng đứt gãy' }, { at: 91, icon: 'globe', col: R_, text: 'Ukraine: năng lượng' }, { at: 92, icon: 'bag', col: M, text: 'Mua hàng thay dịch vụ' }] }, { mood: 'neutral', tag: 'NGUYÊN NHÂN' }),
  S(93, 96, 'flow', { title: 'M2 ĐI TRƯỚC LẠM PHÁT', nodes: [{ id: 'm', x: 200, y: 400, icon: 'coin', label: 'Tiền tăng nhanh', at: 93, col: G_ }, { id: 'p', x: 880, y: 400, icon: 'bag', label: 'Giá cả', at: 95, col: R_ }], edges: [{ from: 'm', to: 'p', at: 94, coins: true, label: 'trễ ~1 năm' }], badge: { at: 96, text: 'Một mảnh ghép', col: B } }, { mood: 'think' }),
  S(97, 99, 'compare', { left: { at: 97, icon: 'cross', title: 'LẠM PHÁT', sub: 'Vượt xa mục tiêu 2%', accent: R_ }, right: { at: 98, icon: 'gov', title: 'FED ĐỔI HƯỚNG', sub: 'Tăng lãi, thu hẹp', accent: B }, mid: '→', midAt: 98, foot: 'Tài sản Fed: 8,9 → 6,5 nghìn tỷ', footAt: 99 }, { mood: 'serious' }),
  S(100, 102, 'card', { kicker: 'CÁI GIÁ', title: 'Chiếc phanh', max: 20, size: 80, accent: R_, bullets: [{ at: 100, text: 'Không miễn phí', icon: 'cross', col: R_ }, { at: 101, text: 'Vay nợ đắt hơn', icon: 'house', col: B }, { at: 102, text: 'Giá cả trở lại kiểm soát', icon: 'check', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Khi in tiền vượt khỏi tầm kiểm soát (103-123) =====
  S(103, 104, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 103, text: 'Lạm phát 9% đã đau', size: 46, max: 22 }, { at: 104, text: 'Siêu lạm phát còn khác xa', size: 44, fill: R_, max: 30 }] }, { mood: 'serious' }),
  S(105, 109, 'timeline', { title: 'NƯỚC ĐỨC NĂM 1923', items: [{ at: 105, date: 'SAU CHIẾN TRANH', text: 'Nợ bồi thường lớn, thiếu tiền', col: B }, { at: 107, date: 'IN TIỀN', text: 'Ngân hàng trung ương in tiền bù vào', col: G_ }, { at: 108, date: 'THÁNG 11/1923', text: '1 đô la đổi khoảng một nghìn tỷ mác', col: R_ }] }, { mood: 'shock' }),
  S(110, 112, 'card', { kicker: 'ZIMBABWE NĂM 2008', title: 'Thâm hụt, in tiền', max: 20, size: 64, accent: R_, bullets: [{ at: 110, text: 'Sản xuất sụp đổ', icon: 'factory', col: R_ }, { at: 111, text: 'In tiền bù thâm hụt', icon: 'coin', col: G_ }, { at: 112, text: 'Số liệu chính thức ngừng', icon: 'doc', col: B }] }, { mood: 'worried' }),
  S(113, 115, 'balloon', { text: 'GIÁ CẢ', popAt: 114, foot: 'Đỉnh ~79,6 tỷ %/tháng (ước tính) · gấp đôi sau ~25 giờ' }, { mood: 'shock', tag: 'ƯỚC TÍNH' }),
  S(116, 120, 'list5', { items: [{ at: 116, icon: 'q', col: G_, text: 'Điểm chung là gì?' }, { at: 117, icon: 'gov', col: R_, text: 'Hết thu, không vay' }, { at: 118, icon: 'coin', col: B, text: 'Tiền tăng, hàng không' }, { at: 119, icon: 'person', col: V, text: 'Đua nhau tiêu tiền' }, { at: 120, icon: 'lock', col: M, text: 'Người giữ tiền thiệt' }] }, { mood: 'serious', tag: 'ĐIỂM CHUNG' }),
  S(121, 123, 'compare', { left: { at: 121, icon: 'check', title: 'ĐÔ LA', sub: 'Fed độc lập, được tin', accent: M }, right: { at: 123, icon: 'cross', title: 'MÁC 1923', sub: 'Mất tin, mất kiểm soát', accent: R_ }, mid: 'vs', midAt: 123, foot: 'Fed chịu đau để kéo giá xuống', footAt: 122 }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Giới hạn thật sự (124-144) =====
  S(124, 125, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 124, text: 'Giới hạn nằm ở đâu?', size: 50, max: 20 }, { at: 125, text: 'Bốn giới hạn', size: 56, fill: G_, max: 20 }] }, { mood: 'think' }),
  S(126, 130, 'card', { kicker: 'GIỚI HẠN 1', title: 'Lạm phát', max: 20, size: 84, accent: R_, bullets: [{ at: 127, text: 'Tiền không phải của cải', icon: 'cross', col: R_ }, { at: 128, text: 'Của cải: hàng hóa, dịch vụ', icon: 'factory', col: B }, { at: 130, text: 'Tiền đuổi theo bánh mì', icon: 'bag', col: G_ }] }, { mood: 'serious', tag: 'GIỚI HẠN 1' }),
  S(131, 133, 'balloon', { text: 'NIỀM TIN', popAt: 133, foot: 'Giới hạn 2: niềm tin giảm → giá trị đồng tiền giảm' }, { mood: 'worried', tag: 'GIỚI HẠN 2' }),
  S(134, 136, 'list5', { items: [{ at: 134, icon: 'gov', col: B, text: 'Giới hạn 3: thể chế' }, { at: 135, icon: 'bank', col: G_, text: 'NHTW độc lập' }, { at: 135, icon: 'lock', col: R_, text: 'Cấm tài trợ trực tiếp' }, { at: 136, icon: 'scale', col: M, text: 'Cam kết lạm phát thấp' }] }, { mood: 'neutral', tag: 'GIỚI HẠN 3' }),
  S(137, 139, 'flow', { title: 'GIỚI HẠN 4 · NỢ', nodes: [{ id: 'g', x: 180, y: 400, icon: 'gov', label: 'Vay nhiều', at: 137, col: B }, { id: 'd', x: 540, y: 400, icon: 'doc', label: 'Trả lãi', at: 138, col: R_ }, { id: 'p', x: 900, y: 400, icon: 'person', label: 'Người dân', at: 139, col: M }], edges: [{ from: 'g', to: 'd', at: 138, label: 'lãi nợ' }, { from: 'd', to: 'p', at: 139, coins: true, label: 'thuế' }] }, { mood: 'serious', tag: 'GIỚI HẠN 4' }),
  S(140, 144, 'compare', { left: { at: 140, icon: 'cross', title: 'TẠO QUÁ ÍT', sub: 'Phá sản, mất việc', accent: R_ }, right: { at: 142, icon: 'balloon', title: 'TẠO QUÁ MỨC', sub: 'Giá cả mất kiểm soát', accent: G_ }, mid: 'vs', midAt: 142, foot: 'Chính sách tiền tệ như đi trên dây', footAt: 144 }, { mood: 'think', tag: 'HAI MẶT' }),

  // ===== PHẦN 9 · Liên quan gì đến anh Minh và chúng ta (145-161) =====
  S(145, 147, 'qbig', { icon: 'q', col: G_, lines: [{ at: 145, text: 'Anh Minh và 500 triệu', size: 46, max: 28 }, { at: 146, text: 'Chuyện Mỹ liên quan gì?', size: 44, fill: G_, max: 30 }, { at: 147, text: 'Thật ra rất nhiều', size: 52, fill: M, max: 20 }] }, { mood: 'think' }),
  S(148, 149, 'flow', { title: 'ĐÔ LA → VIỆT NAM', nodes: [{ id: 'u', x: 180, y: 400, icon: 'coin', label: 'Đô la', at: 148, col: G_ }, { id: 'v', x: 540, y: 400, icon: 'factory', label: 'Việt Nam', at: 148, col: B }, { id: 'p', x: 900, y: 400, icon: 'bag', label: 'Giá hàng', at: 149, col: M }], edges: [{ from: 'u', to: 'v', at: 148, label: 'tỷ giá' }, { from: 'v', to: 'p', at: 149, coins: true, label: 'nhập khẩu' }] }, { mood: 'neutral' }),
  S(150, 151, 'compare', { left: { at: 150, icon: 'bank', title: 'LÃI SUẤT', sub: 'Thấp hơn lạm phát', accent: B }, right: { at: 150, icon: 'coin', title: 'SỨC MUA', sub: 'Mất dần', accent: R_ }, mid: '→', midAt: 150, foot: 'Cần nhìn lãi suất thực', footAt: 151 }, { mood: 'serious' }),
  S(152, 153, 'list5', { items: [{ at: 152, icon: 'q', col: G_, text: 'Ai tạo ra tiền?' }, { at: 153, icon: 'bank', col: B, text: 'Tạo bằng cách nào?' }, { at: 153, icon: 'scale', col: M, text: 'Nhằm mục đích gì?' }, { at: 153, icon: 'bag', col: R_, text: 'Hàng hóa theo kịp?' }] }, { mood: 'think', tag: 'ĐỌC TIN' }),
  S(154, 155, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 154, text: 'Không phải lời khuyên đầu tư', size: 44, fill: R_, max: 34 }, { at: 155, text: 'Mà là cách nhìn', size: 52, fill: G_, max: 20 }] }, { mood: 'serious' }),
  S(156, 158, 'card', { kicker: 'TÓM LẠI', title: 'Giới hạn luôn có', max: 20, size: 70, accent: G_, bullets: [{ at: 156, text: 'Đô la được cả thế giới tin', icon: 'globe', col: B }, { at: 157, text: 'Bốn giới hạn vẫn còn đó', icon: 'scale', col: G_ }, { at: 158, text: 'Vượt giới hạn: cái giá đắt', icon: 'cross', col: R_ }] }, { mood: 'serious' }),
  S(159, 161, 'qbig', { icon: 'gov', col: B, lines: [{ at: 159, text: 'Một cái tên luôn xuất hiện', size: 44, max: 32 }, { at: 160, text: 'Fed là gì?', size: 64, fill: G_, max: 20 }, { at: 160, text: 'Vì sao một quyết định của Fed làm thế giới chao đảo?', size: 36, max: 26 }, { at: 161, text: 'Video tiếp theo', size: 50, fill: M, max: 20 }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(162, 163, 'cta', { next: 'FED là gì và vì sao quan trọng?', nextAt: 162, likeAt: 162, subAt: 163, bellAt: 163 }, { mood: 'happy' }),
  S(164, 165, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 21 · MỸ IN TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 164 }, { mood: 'happy' }),
];
