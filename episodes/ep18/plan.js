// Scene plan for episode 18 (Vì sao tỷ giá USD/VND ảnh hưởng đến giá hàng hóa trong nước?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '18', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'boss', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'governor', label: 'NHNN', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một con số nhỏ, một lô hàng đắt lên =====
  S(1, 2, 'card', { kicker: 'XƯỞNG NHỎ CỦA CHỊ MAI', title: 'Đồ gia dụng bằng nhựa', max: 22, size: 56, accent: G_, bullets: [{ at: 1, text: 'Hộp, rổ, chậu nhựa', icon: 'bag', col: G_ }, { at: 2, text: 'Nhập hạt nhựa, trả USD', icon: 'globe', col: B }] }, { mood: 'happy' }),
  S(3, 5, 'card', { kicker: 'LÔ HÀNG GIẢ ĐỊNH', title: '10 tấn hạt nhựa', max: 22, size: 64, accent: B, bullets: [{ at: 4, text: 'Giá 1.200 USD một tấn', icon: 'coin', col: G_ }, { at: 5, text: 'Tổng cộng: 12.000 USD', icon: 'doc', col: M }] }, { mood: 'neutral' }),
  S(6, 8, 'compare', { left: { at: 6, icon: 'doc', title: 'THÁNG TRƯỚC', sub: '24.000 đ = 288 tr', accent: B }, right: { at: 7, icon: 'coin', title: 'THÁNG NÀY', sub: '25.200 đ = 302,4 tr', accent: R_ }, mid: 'vs', midAt: 7, foot: 'Cùng 12.000 USD', footAt: 8 }, { mood: 'think' }),
  S(9, 11, 'qbig', { icon: 'q', col: R_, lines: [{ at: 9, text: 'Giá hạt nhựa không đổi', size: 46, max: 26 }, { at: 10, text: 'Nhà máy nước ngoài chưa tăng giá', size: 42, max: 18 }, { at: 11, text: 'Vẫn trả thêm 14,4 triệu đồng', size: 46, fill: R_, max: 18 }] }, { mood: 'shock' }),
  S(12, 13, 'compare', { left: { at: 12, icon: 'cross', title: 'CHỊU LỖ', sub: 'Lợi nhuận mỏng đi', accent: R_ }, right: { at: 13, icon: 'bag', title: 'TĂNG GIÁ BÁN', sub: 'Người mua trả thêm', accent: G_ }, mid: 'vs', midAt: 13, foot: 'Chị sẽ làm gì?', footAt: 12 }, { mood: 'worried' }),
  S(14, 14, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 14, text: 'Một con số trên bảng tỷ giá len vào giá cả', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(15, 15, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 18 · TỶ GIÁ VÀ GIÁ CẢ', series: 'KINH TẾ VIỆT NAM', epAt: 15 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Nhắc lại nhanh: tỷ giá là gì? =====
  S(16, 18, 'card', { kicker: 'NHẮC LẠI NHANH', title: 'Tỷ giá là gì?', max: 20, size: 80, accent: B, bullets: [{ at: 16, text: 'Nhắc lại video trước', icon: 'doc', col: M }, { at: 17, text: 'Giá một đồng tiền', icon: 'scale', col: B }, { at: 18, text: '1 USD = bao nhiêu đồng?', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(19, 22, 'flow', { title: 'TỶ GIÁ ĐƯỢC QUẢN LÝ', nodes: [
    { id: 'g', x: 200, y: 400, icon: 'gov', label: 'NHNN', at: 19, col: B }, { id: 'b', x: 880, y: 400, icon: 'bank', label: 'Ngân hàng TM', at: 20, col: G_ }],
    edges: [{ from: 'g', to: 'b', at: 20, label: 'tỷ giá TT' }, { from: 'b', to: 'g', at: 21, label: 'niêm yết', dash: true, col: M }],
    badge: { at: 21, text: 'Biên độ ±5% từ 10/2022', col: G_ } }, { mood: 'neutral' }),
  S(23, 25, 'compare', { left: { at: 24, icon: 'cross', title: 'ĐỒNG MẤT GIÁ', sub: '1 USD ra nhiều đồng', accent: R_ }, right: { at: 25, icon: 'check', title: 'ĐỒNG LÊN GIÁ', sub: '1 USD ra ít đồng', accent: M }, mid: 'vs', midAt: 25, foot: 'Hai cách nói hay dùng', footAt: 23 }, { mood: 'think' }),
  S(26, 26, 'qbig', { icon: 'q', col: G_, lines: [{ at: 26, text: 'Tỷ giá đổi thì giá cả quanh bạn ra sao?', size: 44, max: 22 }] }, { mood: 'think' }),

  // ===== PHẦN 3 · Kênh thứ nhất: hàng nhập khẩu và nguyên liệu =====
  S(27, 29, 'flow', { title: 'KÊNH 1: HÀNG NHẬP KHẨU', nodes: [
    { id: 'n', x: 200, y: 400, icon: 'factory', label: 'Nhà nhập khẩu', at: 27, col: G_ }, { id: 'u', x: 540, y: 400, icon: 'coin', label: 'Đổi ra USD', at: 28, col: B }, { id: 'w', x: 880, y: 400, icon: 'globe', label: 'Nước ngoài', at: 28, col: M }],
    edges: [{ from: 'n', to: 'u', at: 28, label: 'đổi tiền' }, { from: 'u', to: 'w', at: 28, label: 'thanh toán' }],
    badge: { at: 29, text: 'USD đắt → tốn thêm đồng', col: R_ } }, { mood: 'neutral' }),
  S(30, 32, 'compare', { left: { at: 31, icon: 'doc', title: 'TỶ GIÁ 24.000', sub: 'Giá vốn 24 triệu', accent: B }, right: { at: 32, icon: 'coin', title: 'TỶ GIÁ 25.200', sub: '25,2 tr (+1,2 tr)', accent: R_ }, mid: 'vs', midAt: 32, foot: 'Máy nhập khẩu giá 1.000 USD', footAt: 30 }, { mood: 'think' }),
  S(33, 33, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 33, text: 'Phần lớn hàng nhập là để SẢN XUẤT', size: 44, fill: G_, max: 24 }] }, { mood: 'think' }),
  S(34, 36, 'card', { kicker: 'TỔNG CỤC THỐNG KÊ 2023', title: '94% là tư liệu sản xuất', max: 24, size: 52, accent: G_, bullets: [{ at: 34, text: 'Nhập khẩu hàng hóa 2023', icon: 'doc', col: B }, { at: 35, text: 'Trong tổng nhập khẩu', icon: 'scale', col: G_ }, { at: 36, text: 'Nguyên liệu: khoảng 1/2', icon: 'factory', col: G_ }, { at: 36, text: 'Máy móc, thiết bị: ~1/2', icon: 'coin', col: M }] }, { mood: 'serious' }),
  S(37, 38, 'qbig', { icon: 'factory', col: B, lines: [{ at: 37, text: 'Nhập khẩu là đầu vào của nhà máy', size: 44, max: 26 }, { at: 38, text: 'Tỷ giá đổi, chi phí nhiều ngành đổi theo', size: 42, fill: R_, max: 26 }] }, { mood: 'serious' }),
  S(39, 42, 'card', { kicker: 'NGÂN HÀNG THẾ GIỚI', title: 'Nền kinh tế rất mở', max: 22, size: 60, accent: M, bullets: [{ at: 39, text: 'Độ mở thương mại cao', icon: 'globe', col: M }, { at: 40, text: 'Xuất khẩu + nhập khẩu', icon: 'globe', col: B }, { at: 41, text: 'Lớn hơn 1,5 lần GDP', icon: 'scale', col: G_ }, { at: 42, text: 'Nhiều đường vào giá cả', icon: 'coin', col: R_ }] }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Kênh thứ hai: từ chi phí sản xuất đến giá bán =====
  S(43, 47, 'card', { kicker: 'CHI PHÍ MỘT LÔ HÀNG', title: 'Gồm hai phần', max: 20, size: 70, accent: G_, bullets: [{ at: 43, text: 'Quay lại xưởng chị Mai', icon: 'factory', col: G_ }, { at: 45, text: 'Nhập khẩu: 288 triệu', icon: 'globe', col: B }, { at: 46, text: 'Trong nước: 192 triệu', icon: 'factory', col: M }, { at: 47, text: 'Tổng cộng: 480 triệu', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(48, 51, 'compare', { left: { at: 49, icon: 'doc', title: 'LÔ HÀNG CŨ', sub: '288 + 192 = 480 tr', accent: B }, right: { at: 51, icon: 'coin', title: 'LÔ HÀNG MỚI', sub: '302,4+192 = 494,4 tr', accent: R_ }, mid: 'vs', midAt: 51, foot: 'Nguyên liệu tăng 14,4 triệu', footAt: 48 }, { mood: 'think' }),
  S(52, 54, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 52, text: 'Chi phí chỉ tăng 3%', size: 56, fill: G_, max: 20 }, { at: 53, text: 'Dù tỷ giá tăng 5%', size: 46, max: 24 }, { at: 54, text: 'Vì chỉ một phần chi phí gắn với ngoại tệ', size: 40, fill: M, max: 26 }] }, { mood: 'serious' }),
  S(55, 56, 'compare', { left: { at: 55, icon: 'bag', title: 'GIÁ THÀNH CŨ', sub: '48.000 đ mỗi cái', accent: B }, right: { at: 56, icon: 'coin', title: 'GIÁ THÀNH MỚI', sub: '49.440 đ (+1.440)', accent: R_ }, mid: 'vs', midAt: 56, foot: 'Lô hàng 10.000 sản phẩm', footAt: 55 }, { mood: 'think' }),
  S(57, 57, 'qbig', { icon: 'q', col: G_, lines: [{ at: 57, text: 'Chị Mai có ba lựa chọn', size: 52, max: 14 }] }, { mood: 'think' }),
  S(58, 60, 'list5', { items: [{ at: 58, icon: 'coin', col: G_, text: 'Tăng giá bán để bù lại' }, { at: 59, icon: 'cross', col: R_, text: 'Giữ giá, lãi thấp hơn' }, { at: 60, icon: 'scale', col: M, text: 'Chia sẻ: tăng một phần' }] }, { mood: 'neutral', tag: '3 LỰA CHỌN' }),
  S(61, 63, 'compare', { left: { at: 62, icon: 'cross', title: 'CẠNH TRANH', sub: 'Khách mua nơi rẻ hơn', accent: R_ }, right: { at: 63, icon: 'factory', title: 'CẢ NGÀNH CÙNG', sub: 'Giá chung có thể nhích', accent: G_ }, mid: 'vs', midAt: 63, foot: 'Tùy vào mức độ cạnh tranh', footAt: 61 }, { mood: 'think' }),
  S(64, 66, 'card', { kicker: 'THỰC TẾ PHỨC TẠP HƠN', title: 'Tác động đến chậm', max: 20, size: 66, accent: B, bullets: [{ at: 65, text: 'Điện, xăng, vận chuyển', icon: 'bank', col: B }, { at: 65, text: 'Hợp đồng giá cố định', icon: 'doc', col: G_ }, { at: 66, text: 'Không đồng loạt', icon: 'scale', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Kênh thứ ba: nợ bằng ngoại tệ =====
  S(67, 67, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 67, text: 'Kênh thứ ba: nợ bằng ngoại tệ', size: 46, fill: R_, max: 22 }] }, { mood: 'serious' }),
  S(68, 72, 'compare', { left: { at: 68, icon: 'doc', title: 'LÚC VAY', sub: '1 triệu USD = 24 tỷ', accent: B }, right: { at: 70, icon: 'coin', title: 'SAU 1 NĂM', sub: '= 25,2 tỷ đồng', accent: R_ }, mid: 'vs', midAt: 70, foot: 'Trả thêm 1,2 tỷ đồng', footAt: 72 }, { mood: 'worried' }),
  S(73, 74, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 73, text: 'Doanh thu chủ yếu bằng đồng Việt Nam', size: 42, max: 26 }, { at: 74, text: 'Ăn vào lợi nhuận, thiếu tiền mặt', size: 40, fill: R_, max: 18 }] }, { mood: 'shock' }),
  S(75, 76, 'compare', { left: { at: 75, icon: 'cross', title: 'TỶ GIÁ TĂNG', sub: 'Ghi nhận lỗ tỷ giá', accent: R_ }, right: { at: 76, icon: 'check', title: 'TỶ GIÁ GIẢM', sub: 'Ghi nhận lãi tỷ giá', accent: M }, mid: 'vs', midAt: 76, foot: 'Đánh giá lại nợ ngoại tệ', footAt: 75 }, { mood: 'think' }),
  S(77, 79, 'card', { kicker: 'VÌ SAO VẪN VAY USD?', title: 'Một sự đánh đổi', max: 20, size: 66, accent: G_, bullets: [{ at: 77, text: 'Vay USD có cái lợi', icon: 'check', col: M }, { at: 78, text: 'Lãi suất có thể thấp hơn', icon: 'coin', col: G_ }, { at: 78, text: 'Mua thiết bị nước ngoài', icon: 'globe', col: B }, { at: 79, text: 'Đổi lại: rủi ro tỷ giá', icon: 'balloon', col: R_ }] }, { mood: 'neutral' }),
  S(80, 82, 'list5', { items: [{ at: 80, icon: 'person', col: B, text: 'Tác động gián tiếp' }, { at: 81, icon: 'coin', col: R_, text: 'Tăng giá, cắt chi phí' }, { at: 81, icon: 'factory', col: G_, text: 'Hoãn đầu tư' }, { at: 82, icon: 'shield', col: M, text: 'Phòng ngừa rủi ro' }] }, { mood: 'serious', tag: 'DOANH NGHIỆP' }),

  // ===== PHẦN 6 · Từ giá thành đến lạm phát =====
  S(83, 85, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 83, text: 'Nhiều xưởng cùng tăng giá', size: 46, max: 16 }, { at: 84, text: 'Đó là LẠM PHÁT', size: 60, fill: R_, max: 20 }, { at: 85, text: 'Lạm phát nhập khẩu', size: 48, fill: G_, max: 24 }] }, { mood: 'serious' }),
  S(86, 89, 'compare', { left: { at: 87, icon: 'bag', title: 'RỔ CHI TIÊU', sub: '10% chịu tác động', accent: B }, right: { at: 88, icon: 'coin', title: 'TỶ GIÁ +5%', sub: '10% × 5% = 0,5 điểm', accent: R_ }, mid: '×', midAt: 88, foot: 'Giá chung tăng ~0,5 điểm %', footAt: 86 }, { mood: 'think' }),
  S(90, 91, 'qbig', { icon: 'q', col: G_, lines: [{ at: 90, text: 'Chỉ là ví dụ về cơ chế', size: 46, max: 24 }, { at: 91, text: 'Thực tế mức tác động rất khác nhau', size: 44, fill: G_, max: 20 }] }, { mood: 'think' }),
  S(92, 95, 'timeline', { title: 'CÁC NGHIÊN CỨU VỀ VIỆT NAM', items: [{ at: 93, date: '2008–2018', text: 'Tỷ giá ảnh hưởng đáng kể', col: B }, { at: 94, date: 'LAN TRUYỀN', text: 'Không trọn vẹn', col: G_ }, { at: 95, date: 'NGHIÊN CỨU KHÁC', text: 'Mức thấp hơn hoặc cao hơn', col: M }], badge: { at: 92, text: 'Kết quả không giống nhau', col: R_ } }, { mood: 'serious' }),
  S(96, 97, 'qbig', { icon: 'q', col: G_, lines: [{ at: 96, text: 'Vì sao có sự khác biệt?', size: 50, max: 14 }, { at: 97, text: 'Có nhiều lý do', size: 46, fill: G_, max: 20 }] }, { mood: 'think' }),
  S(98, 101, 'list5', { items: [{ at: 98, icon: 'factory', col: B, text: 'Tự gánh bớt chi phí' }, { at: 99, icon: 'lock', col: G_, text: 'Hàng bị quản lý giá' }, { at: 100, icon: 'globe', col: R_, text: 'Thế giới cùng tăng' }, { at: 101, icon: 'gov', col: M, text: 'NHNN điều hành chậm' }] }, { mood: 'neutral', tag: 'VÌ SAO KHÁC' }),
  S(102, 103, 'card', { kicker: 'HÃY NHỚ NGUYÊN TẮC', title: 'Tỷ giá tăng → áp lực giá', max: 13, size: 56, accent: G_, bullets: [{ at: 102, text: 'Thường tạo áp lực lên giá', icon: 'balloon', col: R_ }, { at: 103, text: 'Mức độ tùy nhiều yếu tố', icon: 'scale', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Khi đồng tiền yếu lại là cơ hội: xuất khẩu =====
  S(104, 105, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 104, text: 'Không chỉ có tác hại', size: 48, max: 24 }, { at: 105, text: 'Tỷ giá có hai mặt', size: 56, fill: G_, max: 20 }] }, { mood: 'think' }),
  S(106, 110, 'compare', { left: { at: 107, icon: 'doc', title: 'TỶ GIÁ 24.000', sub: '100.000 USD = 2,4 tỷ', accent: B }, right: { at: 109, icon: 'coin', title: 'TỶ GIÁ 25.200', sub: '= 2,52 tỷ (+120 triệu)', accent: M }, mid: 'vs', midAt: 109, foot: 'Doanh nghiệp xuất khẩu', footAt: 106 }, { mood: 'happy' }),
  S(111, 112, 'qbig', { icon: 'globe', col: M, lines: [{ at: 111, text: 'Hàng Việt rẻ hơn tính bằng USD', size: 44, max: 18 }, { at: 112, text: 'Nhưng chưa dừng ở đây', size: 46, fill: R_, max: 24 }] }, { mood: 'think' }),
  S(113, 115, 'compare', { left: { at: 114, icon: 'doc', title: 'CHI PHÍ CŨ', sub: '60.000 USD = 1,44 tỷ', accent: B }, right: { at: 115, icon: 'coin', title: 'CHI PHÍ MỚI', sub: '1,512 tỷ (+72 triệu)', accent: R_ }, mid: 'vs', midAt: 115, foot: 'Nguyên liệu nhập khẩu', footAt: 113 }, { mood: 'think' }),
  S(116, 117, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 116, text: 'Lợi thực sự: 120 − 72', size: 46, max: 26 }, { at: 117, text: '= 48 triệu đồng', size: 60, fill: G_, max: 20 }] }, { mood: 'serious' }),
  S(118, 120, 'card', { kicker: 'ĐẶC ĐIỂM VIỆT NAM', title: 'Lợi bị giảm bớt', max: 20, size: 70, accent: G_, bullets: [{ at: 119, text: 'Nhiều nguyên liệu nhập', icon: 'globe', col: R_ }, { at: 120, text: 'Thu USD, chi đồng: lợi hơn', icon: 'check', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Ai được, ai mất? =====
  S(121, 125, 'compare', { left: { at: 122, icon: 'cross', title: 'CHỊU ÁP LỰC', sub: 'Nhập khẩu, nợ USD', accent: R_ }, right: { at: 124, icon: 'check', title: 'HƯỞNG LỢI', sub: 'Xuất khẩu, kiều hối', accent: M }, mid: 'vs', midAt: 124, foot: 'Khi tỷ giá tăng', footAt: 121 }, { mood: 'think' }),
  S(126, 127, 'card', { kicker: 'KHI ĐỒNG LÊN GIÁ', title: 'Tình huống đảo chiều', max: 20, size: 60, accent: B, bullets: [{ at: 127, text: 'Hàng nhập khẩu rẻ hơn', icon: 'check', col: M }, { at: 127, text: 'Nợ USD nhẹ gánh hơn', icon: 'check', col: M }, { at: 127, text: 'Xuất khẩu kém lợi thế', icon: 'cross', col: R_ }] }, { mood: 'neutral' }),
  S(128, 129, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 128, text: 'Không có tỷ giá nào tốt cho tất cả', size: 44, max: 24 }, { at: 129, text: 'Chỉ có sự đánh đổi', size: 54, fill: G_, max: 20 }] }, { mood: 'serious' }),
  S(130, 132, 'card', { kicker: 'NHNN LUÔN PHẢI CÂN NHẮC', title: 'Mục tiêu chính sách', max: 20, size: 56, accent: B, bullets: [{ at: 131, text: 'Ổn định đồng tiền', icon: 'gov', col: B }, { at: 132, text: 'Lạm phát và xuất khẩu', icon: 'scale', col: G_ }, { at: 132, text: 'Dự trữ, an toàn ngân hàng', icon: 'bank', col: M }] }, { mood: 'serious' }),
  S(133, 134, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 133, text: 'Khó nhất không phải tỷ giá cao hay thấp', size: 42, max: 24 }, { at: 134, text: 'Mà là biến động nhanh, khó đoán', size: 44, fill: R_, max: 24 }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Kết luận và video tiếp theo =====
  S(135, 136, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 135, text: 'Tóm tắt', size: 70, fill: G_, max: 14 }, { at: 136, text: 'Tỷ giá vào giá cả qua 3 kênh', size: 44, max: 16 }] }, { mood: 'happy' }),
  S(137, 140, 'list5', { items: [{ at: 137, icon: 'globe', col: B, text: 'Kênh 1: nhập khẩu' }, { at: 138, icon: 'factory', col: G_, text: 'Kênh 2: giá thành +3%' }, { at: 140, icon: 'coin', col: R_, text: 'Kênh 3: nợ ngoại tệ' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(141, 143, 'compare', { left: { at: 141, icon: 'balloon', title: 'LẠM PHÁT', sub: 'Nhiều xưởng tăng giá', accent: R_ }, right: { at: 142, icon: 'globe', title: 'XUẤT KHẨU', sub: 'Lợi, nhưng ít hơn', accent: M }, mid: 'vs', midAt: 142, foot: 'Nếu nhập nhiều nguyên liệu', footAt: 143 }, { mood: 'think' }),
  S(144, 145, 'card', { kicker: 'VỚI NGƯỜI TIÊU DÙNG', title: 'Hiểu để bớt ngạc nhiên', max: 12, size: 56, accent: G_, bullets: [{ at: 144, text: 'Giá nhích sau biến động', icon: 'bag', col: B }, { at: 145, text: 'Chưa chắc do tỷ giá', icon: 'scale', col: M }] }, { mood: 'neutral' }),
  S(146, 148, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 146, text: 'Ước mơ lớn hơn của tiền tệ', size: 44, max: 26 }, { at: 147, text: 'Trung tâm tài chính quốc tế', size: 40, fill: B, max: 28 }, { at: 148, text: 'Việt Nam làm được không?', size: 46, fill: G_, max: 28 }] }, { mood: 'think' }),
  S(149, 149, 'card', { kicker: 'ĐIỀU KIỆN CẦN', title: 'Trung tâm tài chính', max: 20, size: 64, accent: G_, bullets: [{ at: 149, text: 'Hạ tầng', icon: 'bank', col: B }, { at: 149, text: 'Nhân lực', icon: 'person', col: G_ }, { at: 149, text: 'Thể chế', icon: 'gov', col: M }] }, { mood: 'think' }),
  S(150, 150, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 150, text: 'VIDEO TIẾP THEO', size: 50, fill: G_, max: 20 }, { at: 150, text: 'Việt Nam có thể trở thành trung tâm tài chính quốc tế không?', size: 40, max: 24 }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(151, 152, 'cta', { next: 'Trung tâm tài chính quốc tế?', nextAt: 151, likeAt: 151, subAt: 152, bellAt: 152 }, { mood: 'happy' }),
  S(153, 154, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 153 }, { mood: 'happy' }),
];
