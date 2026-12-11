// Scene plan for episode 28 folder = video 38 (Vì sao giá dầu có thể làm cả thế giới khủng hoảng?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '28', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'boss', label: 'ANH HÙNG', col: '#e8833a' }, R: { cast: 'captain', label: 'THUYỀN TRƯỞNG TÀU DẦU', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Chiếc xe tải của anh Hùng =====
  S(1, 4, 'card', { kicker: 'ANH HÙNG · TP.HCM', title: 'Hãng xe tải nhỏ', max: 28, size: 70, accent: G_, bullets: [{ at: 1, text: 'Mười xe tải đi các tỉnh', icon: 'factory', col: G_ }, { at: 2, text: 'Sáng nào cũng đổ đầy dầu', icon: 'coin', col: B }, { at: 4, text: 'Giá dầu thế giới tăng vọt', icon: 'balloon', col: R_ }] }, { mood: 'neutral' }),
  S(5, 8, 'compare', { left: { at: 5, icon: 'coin', title: 'NHIÊN LIỆU', sub: 'Giả sử 30% chi phí xe', accent: G_ }, right: { at: 6, icon: 'balloon', title: 'DẦU +20%', sub: 'Chi phí xe tăng ~6%', accent: R_ }, mid: 'vs', midAt: 6, foot: 'Chỉ là con số giả định', footAt: 8 }, { mood: 'think' }),
  S(9, 10, 'flow', { title: 'GIÁ DẦU LAN RA', nodes: [
    { id: 'd', x: 200, y: 250, icon: 'coin', label: 'Giá dầu', at: 9, col: R_ }, { id: 'c', x: 540, y: 250, icon: 'factory', label: 'Giá cước', at: 9, col: G_ }, { id: 'h', x: 880, y: 250, icon: 'bag', label: 'Giá hàng', at: 9, col: B },
    { id: 'p', x: 540, y: 660, icon: 'person', label: 'Người đi chợ', at: 10, col: M }],
    edges: [{ from: 'd', to: 'c', at: 9 }, { from: 'c', to: 'h', at: 9 }, { from: 'h', to: 'p', at: 10 }],
    badge: { at: 10, text: 'Cuối cùng người dân trả', col: R_ } }, { mood: 'serious' }),
  S(11, 14, 'qbig', { icon: 'q', col: G_, lines: [{ at: 11, text: 'Chất lỏng đen dưới lòng đất', size: 44, max: 30 }, { at: 12, text: 'Ai quyết định giá của nó?', size: 46, fill: G_, max: 30 }, { at: 13, text: 'Cú sốc lan ra bằng cách nào?', size: 42, fill: M, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 2 · Dầu mỏ là máu của nền kinh tế? =====
  S(15, 18, 'card', { kicker: 'DẦU MỎ LÀ GÌ', title: 'Đầu vào của mọi thứ', max: 28, size: 60, accent: G_, bullets: [{ at: 15, text: 'Xăng, diesel, dầu máy bay', icon: 'coin', col: G_ }, { at: 16, text: 'Nhựa, phân bón, hóa chất', icon: 'factory', col: B }, { at: 17, text: '~104 triệu thùng mỗi ngày', icon: 'globe', col: M }] }, { mood: 'neutral' }),
  S(19, 21, 'list5', { items: [{ at: 19, icon: 'globe', col: G_, text: 'Đầu vào chuỗi cung ứng' }, { at: 20, icon: 'bag', col: B, text: 'Áo thun: chở bông, vải' }, { at: 21, icon: 'house', col: M, text: 'Bữa ăn: máy cày, phân' }] }, { mood: 'neutral', tag: 'DẦU Ở KHẮP NƠI' }),
  S(22, 25, 'card', { kicker: 'IATA · NĂM 2025', title: 'Vận tải nhạy nhất', max: 28, size: 66, accent: B, bullets: [{ at: 22, text: 'Hàng không: ~25% chi phí', icon: 'factory', col: B }, { at: 25, text: 'Tàu biển, xe tải: đáng kể', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(26, 27, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 26, text: 'Giá dầu đổi hướng', size: 52, fill: R_, max: 30 }, { at: 27, text: 'Giá thành nhiều thứ đổi theo', size: 42, max: 30 }] }, { mood: 'serious' }),
  S(28, 30, 'compare', { left: { at: 28, icon: 'check', title: 'XUẤT KHẨU', sub: 'Dầu cao: thu nhiều hơn', accent: M }, right: { at: 29, icon: 'cross', title: 'NHẬP KHẨU', sub: 'Dầu cao: chi nhiều hơn', accent: R_ }, mid: 'vs', midAt: 29, foot: 'Cùng giá, người vui người lo', footAt: 30 }, { mood: 'think' }),

  // ===== PHẦN 3 · Giá dầu vì sao dao động dữ dội? =====
  S(31, 37, 'card', { kicker: 'CUNG VÀ CẦU', title: 'Thị trường dễ giật mạnh', max: 28, size: 60, accent: B, bullets: [{ at: 32, text: 'Cầu khó đổi nhanh', icon: 'person', col: B }, { at: 35, text: 'Cung khó tăng nhanh', icon: 'factory', col: G_ }, { at: 37, text: 'Giá có thể nhảy rất mạnh', icon: 'balloon', col: R_ }] }, { mood: 'neutral' }),
  S(38, 40, 'qbig', { icon: 'phone', col: M, lines: [{ at: 38, text: 'Giao dịch tài chính mỗi ngày', size: 44, max: 30 }, { at: 39, text: 'Giá phản ánh cả dự đoán', size: 44, fill: G_, max: 30 }, { at: 40, text: 'Tin đồn cũng đủ làm giá chao đảo', size: 38, fill: R_, max: 38 }] }, { mood: 'think' }),
  S(41, 43, 'timeline', { title: 'NĂM 2008', items: [{ at: 41, date: 'THÁNG 7/2008', text: 'Brent chạm đỉnh ~147 USD/thùng', col: R_ }, { at: 43, date: 'CUỐI 2008', text: 'Khủng hoảng: giá dưới 40 USD', col: B }] }, { mood: 'serious' }),
  S(44, 47, 'card', { kicker: '20/04/2020 · ĐẠI DỊCH', title: 'Dầu WTI giá âm', max: 28, size: 66, accent: R_, bullets: [{ at: 44, text: 'Cả thế giới ở yên nhà', icon: 'house', col: B }, { at: 45, text: 'Tháng 5: âm hơn 37 USD', icon: 'cross', col: R_ }, { at: 47, text: 'Chỉ là hợp đồng đáo hạn', icon: 'doc', col: G_ }] }, { mood: 'serious' }),
  S(48, 49, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 48, text: 'Năm 2022: Nga tấn công U-crai-na', size: 40, max: 36 }, { at: 49, text: 'Brent trung bình ~100 USD', size: 46, fill: G_, max: 30 }, { at: 49, text: 'Cao nhất từ năm 2013', size: 40, fill: R_, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 4 · OPEC và OPEC+ =====
  S(50, 52, 'card', { kicker: 'AI ĐIỀU CHỈNH VÒI DẦU', title: 'OPEC và OPEC cộng', max: 28, size: 62, accent: G_, bullets: [{ at: 50, text: 'OPEC lập năm 1960', icon: 'gov', col: G_ }, { at: 51, text: 'Từ 2016: có thêm Nga', icon: 'globe', col: B }, { at: 52, text: 'Sản lượng ~40-46% thế giới', icon: 'coin', col: M }] }, { mood: 'neutral' }),
  S(53, 53, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 53, text: 'Thành viên OPEC nắm', size: 42, max: 30 }, { at: 53, text: '~79% trữ lượng dầu', size: 52, fill: G_, max: 30 }, { at: 53, text: 'đã xác minh (năm 2024)', size: 38, fill: M, max: 30 }] }, { mood: 'neutral' }),
  S(54, 56, 'compare', { left: { at: 54, icon: 'shield', title: 'CẮT GIẢM', sub: 'Muốn đỡ giá', accent: B }, right: { at: 56, icon: 'factory', title: 'TĂNG BƠM', sub: 'Lấy lại thị phần', accent: G_ }, mid: 'vs', midAt: 56 }, { mood: 'think' }),
  S(57, 58, 'card', { kicker: 'THÁNG 4/2020', title: 'Cắt giảm kỷ lục', max: 28, size: 66, accent: R_, bullets: [{ at: 57, text: 'Cắt 9,7 triệu thùng/ngày', icon: 'scale', col: R_ }, { at: 58, text: 'Nhiều người: vẫn chưa đủ', icon: 'q', col: G_ }] }, { mood: 'serious' }),
  S(59, 62, 'list5', { items: [{ at: 59, icon: 'lock', col: R_, text: 'Sức mạnh có giới hạn' }, { at: 60, icon: 'factory', col: B, text: 'Dầu đá phiến của Mỹ' }, { at: 61, icon: 'bag', col: G_, text: 'Bơm vượt hạn mức' }, { at: 62, icon: 'scale', col: M, text: 'Lợi ích khác nhau' }] }, { mood: 'serious', tag: 'ĐIỂM YẾU' }),
  S(63, 64, 'qbig', { icon: 'gov', col: B, lines: [{ at: 63, text: 'Chỉnh được vòi dầu', size: 50, fill: G_, max: 30 }, { at: 63, text: 'không tự quyết giá', size: 46, fill: R_, max: 30 }, { at: 64, text: 'Cầu, đối thủ, nền kinh tế cũng có tiếng nói', size: 36, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 5 · Địa chính trị =====
  S(65, 66, 'card', { kicker: 'ĐỊA CHÍNH TRỊ', title: 'Dầu thành vũ khí', max: 28, size: 66, accent: R_, bullets: [{ at: 65, text: 'Dầu ở vài khu vực', icon: 'globe', col: G_ }, { at: 66, text: 'Người dùng ở khắp nơi', icon: 'person', col: B }] }, { mood: 'serious' }),
  S(67, 70, 'timeline', { title: 'CÚ SỐC DẦU 1973', items: [{ at: 67, date: 'NĂM 1973', text: 'Các nước Ả Rập ngừng bán dầu', col: R_ }, { at: 68, date: 'VÀI THÁNG', text: 'Giá từ ~3 lên gần 12 USD/thùng', col: G_ }, { at: 69, date: 'PHƯƠNG TÂY', text: 'Xếp hàng dài ở trạm xăng', col: B }], badge: { at: 70, text: 'Suy thoái, lạm phát cao', col: R_ } }, { mood: 'serious' }),
  S(71, 72, 'card', { kicker: 'ĐIỂM NGHẼN TRÊN BIỂN', title: 'Eo biển Hormuz', max: 28, size: 66, accent: B, bullets: [{ at: 71, text: 'Nổi tiếng nhất thế giới', icon: 'globe', col: G_ }, { at: 72, text: 'Giữa Iran và Ả Rập', icon: 'gov', col: B }] }, { mood: 'neutral' }),
  S(73, 75, 'list5', { items: [{ at: 73, icon: 'coin', col: G_, text: '~20 triệu thùng/ngày' }, { at: 74, icon: 'globe', col: B, text: '~1/5 tiêu thụ thế giới' }, { at: 75, icon: 'factory', col: M, text: '84% dầu thô đến châu Á' }] }, { mood: 'neutral', tag: 'EIA · NĂM 2024' }),
  S(76, 77, 'compare', { left: { at: 76, icon: 'globe', title: 'QUA EO BIỂN', sub: '~20 triệu thùng/ngày', accent: B }, right: { at: 77, icon: 'factory', title: 'ĐƯỜNG ỐNG', sub: 'Đi vòng chỉ ~2,6 triệu', accent: R_ }, mid: 'vs', midAt: 77, foot: 'Khả năng đi vòng rất nhỏ', footAt: 77 }, { mood: 'serious' }),
  S(78, 79, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 78, text: 'Chỉ cần nguy cơ gián đoạn', size: 44, fill: R_, max: 30 }, { at: 78, text: 'thị trường đã phản ứng', size: 42, max: 30 }, { at: 79, text: 'Giá phản ánh cả nỗi sợ', size: 46, fill: G_, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 6 · Vận tải =====
  S(80, 85, 'flow', { title: 'BIỂN ĐỎ VÀ KÊNH XUY-Ê', nodes: [
    { id: 'a', x: 200, y: 250, icon: 'factory', label: 'Châu Á', at: 80, col: G_ }, { id: 'b', x: 540, y: 250, icon: 'lock', label: 'Kênh Xuy-ê', at: 82, col: R_ }, { id: 'c', x: 880, y: 250, icon: 'bank', label: 'Châu Âu', at: 80, col: B },
    { id: 'd', x: 540, y: 660, icon: 'globe', label: 'Mũi Hảo Vọng', at: 85, col: M }],
    edges: [{ from: 'a', to: 'b', at: 82 }, { from: 'b', to: 'c', at: 82 }, { from: 'a', to: 'd', at: 85 }, { from: 'd', to: 'c', at: 85 }],
    badge: { at: 83, text: 'Tàu qua Xuy-ê giảm ~42%', col: R_ } }, { mood: 'serious' }),
  S(86, 87, 'card', { kicker: 'ĐI VÒNG', title: 'Chi phí tăng thêm', max: 28, size: 66, accent: R_, bullets: [{ at: 86, text: 'Nhiên liệu, lương, tàu', icon: 'coin', col: G_ }, { at: 87, text: 'Dần vào giá cước, giá hàng', icon: 'bag', col: R_ }] }, { mood: 'serious' }),
  S(88, 90, 'compare', { left: { at: 88, icon: 'coin', title: 'GIÁ DẦU CAO', sub: 'Cước vận tải đắt lên', accent: G_ }, right: { at: 89, icon: 'lock', title: 'ĐI VÒNG', sub: 'Tốn thêm nhiên liệu', accent: R_ }, mid: '+', midAt: 89, foot: 'Hai chiều tác động nhau', footAt: 90 }, { mood: 'think' }),
  S(91, 95, 'flow', { title: 'CHUỖI DÀI ĐẾN XE TẢI', nodes: [
    { id: 'a', x: 200, y: 250, icon: 'coin', label: 'Dầu thô', at: 91, col: G_ }, { id: 'b', x: 540, y: 250, icon: 'factory', label: 'Nhà máy lọc', at: 92, col: B }, { id: 'c', x: 880, y: 250, icon: 'house', label: 'Trạm đổ', at: 92, col: M },
    { id: 'd', x: 540, y: 660, icon: 'person', label: 'Xe anh Hùng', at: 93, col: R_ }],
    edges: [{ from: 'a', to: 'b', at: 92 }, { from: 'b', to: 'c', at: 92 }, { from: 'c', to: 'd', at: 93 }],
    badge: { at: 95, text: 'Giao chậm, cước cao hơn', col: R_ } }, { mood: 'think' }),

  // ===== PHẦN 7 · Từ giá dầu đến lạm phát =====
  S(96, 97, 'qbig', { icon: 'q', col: G_, lines: [{ at: 96, text: 'Giá dầu tác động lạm phát thế nào?', size: 44, max: 24 }, { at: 97, text: 'Qua hai tầng', size: 54, fill: G_, max: 30 }] }, { mood: 'think' }),
  S(98, 100, 'compare', { left: { at: 98, icon: 'coin', title: 'TRỰC TIẾP', sub: 'Xăng, vé bay tăng ngay', accent: R_ }, right: { at: 99, icon: 'bag', title: 'GIÁN TIẾP', sub: 'Chi phí vào giá bán', accent: B }, mid: '+', midAt: 99, foot: 'Tầng này đến chậm hơn', footAt: 100 }, { mood: 'neutral' }),
  S(101, 103, 'card', { kicker: 'IMF · QUY TẮC ƯỚC LƯỢNG', title: 'Năng lượng +10%', max: 28, size: 66, accent: B, bullets: [{ at: 101, text: 'Kéo dài khoảng một năm', icon: 'doc', col: B }, { at: 102, text: 'Lạm phát +0,4 điểm %', icon: 'balloon', col: R_ }, { at: 102, text: 'Sản lượng -0,1 đến 0,2%', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),
  S(104, 105, 'qbig', { icon: 'doc', col: B, lines: [{ at: 104, text: 'IMF: 72 nền kinh tế, 1970-2015', size: 40, max: 30 }, { at: 105, text: 'Tác động yếu dần', size: 50, fill: G_, max: 30 }, { at: 105, text: 'nhờ chính sách tốt hơn', size: 40, fill: M, max: 30 }] }, { mood: 'neutral' }),
  S(106, 108, 'flow', { title: 'VÒNG XOÁY GIÁ CẢ', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'balloon', label: 'Giá tăng', at: 106, col: R_ }, { id: 'b', x: 540, y: 400, icon: 'person', label: 'Đòi tăng lương', at: 107, col: B }, { id: 'c', x: 880, y: 400, icon: 'factory', label: 'DN tăng giá', at: 107, col: G_ }],
    edges: [{ from: 'a', to: 'b', at: 107 }, { from: 'b', to: 'c', at: 107 }],
    badge: { at: 108, text: 'Niềm tin giúp cú sốc qua', col: M } }, { mood: 'serious' }),
  S(109, 111, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 109, text: 'Nước nhập khẩu: gánh nặng', size: 42, fill: R_, max: 30 }, { at: 110, text: 'Nước xuất khẩu: khoản thu', size: 42, fill: M, max: 30 }, { at: 111, text: 'Thế giới chia hai phía', size: 46, fill: G_, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 8 · Có cách nào giảm cú sốc? =====
  S(112, 113, 'qbig', { icon: 'shield', col: B, lines: [{ at: 112, text: 'Các nước không đứng yên', size: 48, max: 30 }, { at: 113, text: 'Vài công cụ thường dùng', size: 42, fill: G_, max: 30 }] }, { mood: 'neutral' }),
  S(114, 116, 'list5', { items: [{ at: 114, icon: 'lock', col: B, text: 'Dự trữ chiến lược' }, { at: 115, icon: 'globe', col: G_, text: 'Đa dạng nguồn, tuyến' }, { at: 116, icon: 'gov', col: M, text: 'Điều tiết giá nội địa' }] }, { mood: 'neutral', tag: 'CÁC CÔNG CỤ' }),
  S(117, 118, 'timeline', { title: 'NGHỊ ĐỊNH 80/2023', items: [{ at: 117, date: 'NĂM 2023', text: 'Giá xăng dầu điều hành mỗi 7 ngày', col: B }, { at: 118, date: 'THỨ NĂM', text: 'Theo sát thế giới, không đổi ngày', col: M }] }, { mood: 'neutral' }),
  S(119, 123, 'list5', { items: [{ at: 119, icon: 'seed', col: M, text: 'Xe điện, điện tái tạo' }, { at: 121, icon: 'lock', col: B, text: 'Dự trữ: tốn kho chứa' }, { at: 122, icon: 'gov', col: R_, text: 'Kìm giá: ngân sách lo' }, { at: 123, icon: 'coin', col: G_, text: 'Chuyển đổi: vốn lớn' }] }, { mood: 'serious', tag: 'CÁI GIÁ PHẢI TRẢ' }),
  S(124, 127, 'card', { kicker: 'CŨNG KHÔNG TOÀN TÁC HẠI', title: 'Giá cao gieo mầm', max: 28, size: 62, accent: M, bullets: [{ at: 124, text: 'Khuyến khích khai thác mới', icon: 'factory', col: G_ }, { at: 125, text: 'Xe tiết kiệm, điện sạch', icon: 'seed', col: M }, { at: 126, text: 'Thập niên 70: tìm mỏ mới', icon: 'globe', col: B }] }, { mood: 'think' }),
  S(128, 128, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 128, text: 'Giá quá thấp thì sao?', size: 48, fill: R_, max: 30 }, { at: 128, text: 'Nước xuất khẩu thiệt hại', size: 42, max: 30 }, { at: 128, text: 'Có thể gây bất ổn', size: 40, fill: G_, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Ảnh hưởng đến bạn =====
  S(129, 130, 'card', { kicker: 'QUAY LẠI VỚI ANH HÙNG', title: 'Dầu tăng 20%', max: 28, size: 70, accent: G_, bullets: [{ at: 129, text: 'Nhiên liệu ~30% chi phí', icon: 'coin', col: G_ }, { at: 130, text: 'Chi phí xe tăng ~6%', icon: 'balloon', col: R_ }] }, { mood: 'neutral' }),
  S(131, 132, 'compare', { left: { at: 131, icon: 'check', title: 'TẠM THỜI', sub: 'Giữ giá cước', accent: M }, right: { at: 132, icon: 'cross', title: 'KÉO DÀI', sub: 'Buộc tăng giá cước', accent: R_ }, mid: 'vs', midAt: 132, foot: 'Chỉ là con số giả định', footAt: 132 }, { mood: 'think' }),
  S(133, 134, 'list5', { items: [{ at: 133, icon: 'coin', col: G_, text: 'Tiền xăng, vé xe' }, { at: 134, icon: 'bag', col: B, text: 'Vé bay, giá rau, hàng' }] }, { mood: 'neutral', tag: 'TÁC ĐỘNG ĐẾN BẠN' }),
  S(135, 135, 'qbig', { icon: 'shield', col: M, lines: [{ at: 135, text: 'Không cú tăng nào', size: 46, max: 30 }, { at: 135, text: 'cũng thành khủng hoảng', size: 46, fill: G_, max: 30 }] }, { mood: 'think' }),
  S(136, 136, 'list5', { items: [{ at: 136, icon: 'balloon', col: R_, text: 'Giá tăng bao nhiêu' }, { at: 136, icon: 'scale', col: B, text: 'Kéo dài bao lâu' }, { at: 136, icon: 'gov', col: M, text: 'Nền kinh tế đối phó' }] }, { mood: 'neutral', tag: '3 YẾU TỐ' }),
  S(137, 138, 'card', { kicker: 'CÚ SỐC LỚN THẬT SỰ', title: 'Nhiều thứ chồng lên', max: 28, size: 62, accent: R_, bullets: [{ at: 137, text: 'Cung cắt, cầu đổi đột ngột', icon: 'factory', col: G_ }, { at: 138, text: 'Tuyến nghẽn, mất niềm tin', icon: 'lock', col: R_ }] }, { mood: 'serious' }),
  S(139, 140, 'list5', { items: [{ at: 139, icon: 'coin', col: G_, text: 'Đầu vào chung' }, { at: 140, icon: 'scale', col: B, text: 'Cung cầu chỉnh chậm' }, { at: 140, icon: 'globe', col: R_, text: 'Địa chính trị chi phối' }] }, { mood: 'neutral', tag: 'VÌ SAO DẦU RUNG CHUYỂN' }),
  S(141, 142, 'qbig', { icon: 'q', col: G_, lines: [{ at: 141, text: 'Tác động tùy thời gian,', size: 42, max: 30 }, { at: 141, text: 'chính sách, khả năng thích ứng', size: 38, fill: M, max: 30 }, { at: 142, text: 'Không dự báo giá, không khuyên đầu tư', size: 38, fill: R_, max: 40 }] }, { mood: 'serious' }),
  S(143, 145, 'card', { kicker: 'VIDEO TIẾP THEO', title: 'Đức kiếm tiền thế nào?', max: 28, size: 60, accent: G_, bullets: [{ at: 143, text: 'Cường quốc công nghiệp', icon: 'factory', col: G_ }, { at: 145, text: 'Xuất khẩu, máy móc, rủi ro', icon: 'globe', col: B }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(146, 147, 'cta', { next: 'Đức kiếm tiền thế nào?', nextAt: 146, likeAt: 146, subAt: 147, bellAt: 147 }, { mood: 'happy' }),
  S(148, 149, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 28 · GIÁ DẦU', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 148 }, { mood: 'happy' }),
];
