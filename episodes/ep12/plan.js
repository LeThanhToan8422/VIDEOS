// Scene plan for episode 12 (Việt Nam kiếm tiền từ đâu?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '12', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'engineer', label: 'ANH NAM', col: '#e8833a' }, R: { cast: 'borrower', label: 'CHỊ MAI', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một tháng của gia đình anh Nam =====
  S(1, 3, 'bars', { title: 'THU NHẬP MỖI THÁNG (GIẢ ĐỊNH)', max: 24e6, bars: [{ at: 1, v: 12e6, label: 'Anh Nam (công nhân)', col: B }, { at: 2, v: 8e6, label: 'Chị Mai (bán online)', col: M }, { at: 3, v: 20e6, label: 'Cả gia đình', col: G_ }], badge: { at: 3, text: 'Tổng 20 triệu đồng', col: G_ } }, { mood: 'neutral' }),
  S(4, 5, 'compare', { left: { at: 4, icon: 'house', title: 'CHI TIÊU', sub: 'Khoảng 15 triệu/tháng', accent: R_ }, right: { at: 5, icon: 'coin', title: 'ĐỂ DÀNH', sub: 'Khoảng 5 triệu/tháng', accent: M }, foot: 'Nhà, ăn uống, học hành, xăng xe', footAt: 4 }, { mood: 'neutral' }),
  S(6, 7, 'qbig', { icon: 'house', col: G_, lines: [{ at: 6, text: 'Chỉ là chuyện một gia đình?', size: 46, max: 16 }, { at: 7, text: 'Hãy để ý một điều', size: 54, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(8, 11, 'flow', { title: 'ĐỘNG LỰC TRONG MỘT GIA ĐÌNH', nodes: [
    { id: 'f', x: 180, y: 260, icon: 'factory', label: 'Nhà máy xuất khẩu', at: 8, col: B }, { id: 'b', x: 900, y: 260, icon: 'bag', label: 'Khách trong nước', at: 9, col: M },
    { id: 'h', x: 540, y: 430, icon: 'house', label: 'Gia đình Nam', at: 8, col: G_ }, { id: 'k', x: 540, y: 700, icon: 'bank', label: 'Ngân hàng (tiền gửi)', at: 10, col: V }],
    edges: [{ from: 'f', to: 'h', at: 8, label: 'lương' }, { from: 'b', to: 'h', at: 9, label: 'doanh thu' }, { from: 'h', to: 'k', at: 10 }],
    badge: { at: 11, text: 'Đủ cả 4 động lực', col: G_ } }, { mood: 'think' }),
  S(12, 12, 'qbig', { icon: 'q', qmarks: true, col: G_, lines: [{ at: 12, text: 'Việt Nam kiếm tiền từ đâu?', size: 54, max: 14 }] }, { mood: 'think' }),
  S(13, 13, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 12 · KIẾM TIỀN TỪ ĐÂU?', series: 'KINH TẾ VIỆT NAM', epAt: 13 }, { mood: 'happy' }),

  // ===== PHẦN 2 · GDP =====
  S(14, 16, 'card', { kicker: 'THƯỚC ĐO NỀN KINH TẾ', title: 'GDP', max: 20, size: 100, accent: G_, bullets: [{ at: 15, text: 'Tổng sản phẩm quốc nội', icon: 'doc', col: B }, { at: 16, text: 'Hàng hóa, dịch vụ cuối cùng làm ra trong 1 năm', icon: 'bag', col: G_ }] }, { mood: 'neutral' }),
  S(17, 20, 'list5', { items: [{ at: 17, icon: 'scale', col: M, text: 'GDP 2024 tăng 7,09%' }, { at: 18, icon: 'globe', col: G_, text: 'Quy mô ≈ 476 tỷ USD' }, { at: 19, icon: 'person', col: B, text: 'Bình quân ≈ 4.700 USD/người' }, { at: 20, icon: 'cross', col: R_, text: 'Chưa phải thu nhập thực tế' }] }, { mood: 'neutral', tag: 'TCTK 2024' }),
  S(21, 25, 'card', { kicker: 'CHIẾC BÁNH GDP', title: '2 góc nhìn', max: 20, size: 76, accent: B, bullets: [{ at: 22, text: 'Chi tiêu: ai mua hàng?', icon: 'bag', col: G_ }, { at: 23, text: 'Tiêu dùng · đầu tư · xuất khẩu', icon: 'coin', col: M }, { at: 24, text: 'Sản xuất: ở ngành nào?', icon: 'factory', col: B }, { at: 25, text: 'Nông, công nghiệp, dịch vụ', icon: 'seed', col: V }] }, { mood: 'think' }),
  S(26, 26, 'qbig', { icon: 'bag', col: G_, lines: [{ at: 26, text: 'Một chiếc áo chị Mai bán', size: 52, max: 14 }] }, { mood: 'happy' }),
  S(27, 29, 'compare', { left: { at: 27, icon: 'person', title: 'CHI TIÊU', sub: 'Tiêu dùng của người mua', accent: G_ }, right: { at: 28, icon: 'factory', title: 'SẢN XUẤT', sub: 'Dịch vụ bán lẻ và may mặc', accent: B }, mid: '=', midAt: 29, foot: 'Hai mặt của một đồng xu', footAt: 29 }, { mood: 'think' }),
  S(30, 30, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 30, text: 'Xem từng mặt một', size: 54, max: 22 }] }, { mood: 'neutral' }),

  // ===== PHẦN 3 · Tiêu dùng =====
  S(31, 34, 'card', { kicker: 'ĐỘNG LỰC THỨ NHẤT', title: 'Tiêu dùng', max: 20, size: 80, accent: M, bullets: [{ at: 32, text: 'Cơm, xăng, học phí, khám bệnh', icon: 'bag', col: G_ }, { at: 33, text: 'Hộ gia đình + chi của Nhà nước', icon: 'gov', col: B }, { at: 34, text: 'Năm 2024 tăng khoảng 6,57%', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(35, 37, 'qbig', { icon: 'person', col: M, lines: [{ at: 35, text: 'Vì sao tiêu dùng quan trọng?', size: 44, max: 16 }, { at: 36, text: 'Hơn 100 triệu dân', size: 56, fill: M, max: 22 }, { at: 37, text: 'Thị trường lớn cho doanh nghiệp', size: 40, fill: G_, max: 32 }] }, { mood: 'happy' }),
  S(38, 39, 'compare', { left: { at: 38, icon: 'coin', title: 'THU NHẬP TĂNG', sub: 'Chi tiêu tăng theo', accent: M }, right: { at: 39, icon: 'lock', title: 'THU NHẬP ĐỨNG', sub: 'Chi thêm là động đến tiền để dành', accent: R_ }, foot: 'Tiêu dùng phụ thuộc thu nhập', footAt: 38 }, { mood: 'think' }),
  S(40, 42, 'bars', { title: 'CHI TIÊU CỦA GIA ĐÌNH NAM', max: 200e6, bars: [{ at: 41, v: 15e6, label: 'Một tháng', col: B }, { at: 42, v: 180e6, label: 'Một năm', col: G_ }], badge: { at: 40, text: 'Một phép tính đơn giản', col: M } }, { mood: 'think' }),
  S(43, 44, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 43, text: 'Tiêu dùng không tự chạy', size: 50, max: 22 }, { at: 44, text: 'Đi theo việc làm và tiền lương', size: 42, fill: G_, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 4 · Đầu tư =====
  S(45, 47, 'card', { kicker: 'ĐỘNG LỰC THỨ HAI', title: 'Đầu tư', max: 20, size: 80, accent: B, bullets: [{ at: 46, text: 'Chi tiền tạo năng lực mới', icon: 'coin', col: G_ }, { at: 47, text: 'Nhà máy, đường, máy, nhà ở', icon: 'factory', col: B }] }, { mood: 'neutral' }),
  S(48, 49, 'qbig', { icon: 'factory', col: B, lines: [{ at: 48, text: 'Gọi là tích lũy tài sản', size: 46, max: 24 }, { at: 49, text: 'Năm 2024 tăng khoảng 7,20%', size: 46, fill: G_, max: 26 }] }, { mood: 'neutral' }),
  S(50, 51, 'qbig', { icon: 'q', qmarks: true, col: G_, lines: [{ at: 50, text: 'Tiền đầu tư đến từ đâu?', size: 48, max: 24 }, { at: 51, text: 'Từ ba nguồn chính', size: 52, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(52, 54, 'list5', { items: [{ at: 52, icon: 'bank', col: B, text: 'Tiết kiệm qua ngân hàng' }, { at: 53, icon: 'gov', col: G_, text: 'Ngân sách Nhà nước (hạ tầng)' }, { at: 54, icon: 'globe', col: V, text: 'Vốn nhà đầu tư nước ngoài' }] }, { mood: 'neutral', tag: '3 NGUỒN VỐN' }),
  S(55, 58, 'flow', { title: '5 TRIỆU CỦA GIA ĐÌNH NAM', nodes: [
    { id: 'h', x: 180, y: 300, icon: 'house', label: 'Gia đình Nam', at: 55, col: G_ }, { id: 'k', x: 900, y: 300, icon: 'bank', label: 'Ngân hàng', at: 56, col: B }, { id: 'e', x: 540, y: 700, icon: 'factory', label: 'Doanh nghiệp', at: 57, col: M }],
    edges: [{ from: 'h', to: 'k', at: 56, label: 'gửi 5 triệu' }, { from: 'k', to: 'e', at: 57, label: 'cho vay' }, { from: 'e', to: 'h', at: 58, label: 'việc làm', dash: true, col: M }],
    badge: { at: 58, text: 'Tiền gửi thành việc làm', col: G_ } }, { mood: 'happy' }),
  S(59, 61, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 59, text: 'Hạ tầng cũng là đầu tư', size: 48, max: 24 }, { at: 60, text: 'Đường, cảng: hàng đi nhanh, rẻ', size: 40, fill: B, max: 32 }, { at: 61, text: 'Đầu tư nay, sản xuất mai', size: 40, fill: G_, max: 32 }] }, { mood: 'neutral' }),
  S(62, 63, 'compare', { left: { at: 63, icon: 'check', title: 'DỰ ÁN TỐT', sub: 'Tạo việc làm, năng lực', accent: M }, right: { at: 63, icon: 'cross', title: 'DỰ ÁN KÉM', sub: 'Gánh chi phí, ít lợi ích', accent: R_ }, mid: 'vs', midAt: 63, foot: 'Đầu tư cũng có giá của nó', footAt: 62 }, { mood: 'serious' }),

  // ===== PHẦN 5 · Xuất khẩu =====
  S(64, 64, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 64, text: 'Động lực nổi bật nhất', size: 46, max: 24 }, { at: 64, text: 'XUẤT KHẨU', size: 70, fill: G_, max: 14 }] }, { mood: 'happy' }),
  S(65, 67, 'card', { kicker: 'XUẤT KHẨU HÀNG HÓA 2024', title: '405,5 tỷ USD', max: 20, size: 80, accent: G_, bullets: [{ at: 65, text: 'Tăng khoảng 14,3% so với 2023', icon: 'check', col: M }, { at: 66, text: 'Nhập khẩu khoảng 380,8 tỷ USD', icon: 'bag', col: B }, { at: 67, text: 'Xuất siêu khoảng 24,8 tỷ USD', icon: 'scale', col: G_ }] }, { mood: 'neutral', tag: 'TCTK 2024' }),
  S(68, 70, 'compare', { left: { at: 68, icon: 'factory', title: 'TCTK 2024', sub: 'Hàng hóa xuất khẩu hơn 80% GDP', accent: G_ }, right: { at: 69, icon: 'globe', title: 'WORLD BANK', sub: '2023: hàng và dịch vụ ≈ 86% GDP', accent: B }, foot: 'Rất cao so với nhiều nền kinh tế', footAt: 70 }, { mood: 'shock' }),
  S(71, 72, 'qbig', { icon: 'q', qmarks: true, col: R_, lines: [{ at: 71, text: 'Vì sao con số cao đến vậy?', size: 46, max: 26 }, { at: 72, text: 'Tính theo toàn bộ giá bán ra', size: 44, fill: G_, max: 28 }] }, { mood: 'think' }),
  S(73, 74, 'flow', { title: 'LẮP RÁP RỒI XUẤT ĐI', nodes: [{ id: 'i', x: 180, y: 400, icon: 'globe', label: 'Nhập linh kiện', at: 73, col: V }, { id: 'f', x: 540, y: 400, icon: 'factory', label: 'Nhà máy', at: 73, col: B }, { id: 'x', x: 900, y: 400, icon: 'bag', label: 'Xuất thành phẩm', at: 74, col: G_ }], edges: [{ from: 'i', to: 'f', at: 73, label: 'linh kiện' }, { from: 'f', to: 'x', at: 74, label: 'thành phẩm' }], badge: { at: 74, text: 'Giá trị thêm khá nhỏ', col: R_ } }, { mood: 'think' }),
  S(75, 76, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 75, text: 'Phải nhìn cả nhập khẩu', size: 48, max: 24 }, { at: 76, text: 'Lợi thật sự: giá trị gia tăng', size: 40, fill: G_, max: 32 }] }, { mood: 'serious' }),
  S(77, 79, 'compare', { left: { at: 78, icon: 'check', title: 'XUẤT SIÊU', sub: 'Bán ra nhiều hơn mua vào', accent: B }, right: { at: 79, icon: 'coin', title: 'GIÁ TRỊ THỰC', sub: 'Tùy hàng được làm ra thế nào', accent: G_ }, foot: 'Xuất siêu chưa phải tất cả', footAt: 77 }, { mood: 'think' }),
  S(80, 82, 'card', { kicker: 'VỚI ANH NAM', title: 'Đơn hàng nhà máy', max: 20, size: 64, accent: B, bullets: [{ at: 81, text: 'Có đơn hàng thì có ca làm thêm', icon: 'coin', col: M }, { at: 82, text: 'Đơn giảm, thu nhập hụt ngay', icon: 'cross', col: R_ }] }, { mood: 'worried' }),

  // ===== PHẦN 6 · Nhìn từ phía sản xuất =====
  S(83, 84, 'qbig', { icon: 'factory', col: B, lines: [{ at: 83, text: 'Đổi góc nhìn: phía sản xuất', size: 44, max: 16 }, { at: 84, text: 'Cơ cấu GDP năm 2024', size: 52, fill: G_, max: 22 }] }, { mood: 'neutral' }),
  S(85, 89, 'list5', { items: [{ at: 85, icon: 'seed', col: M, text: 'Nông, lâm, thủy sản: 11,9%' }, { at: 86, icon: 'factory', col: B, text: 'Công nghiệp, xây dựng: 37,6%' }, { at: 87, icon: 'bag', col: G_, text: 'Dịch vụ: 42,4%' }, { at: 88, icon: 'gov', col: V, text: 'Thuế SP trừ trợ cấp: 8,1%' }, { at: 89, icon: 'check', col: M, text: 'Tổng cộng: đúng 100%' }] }, { mood: 'neutral', tag: 'CƠ CẤU GDP 2024' }),
  S(90, 92, 'card', { kicker: 'KHU VỰC LỚN NHẤT', title: 'Dịch vụ 42,4%', max: 20, size: 70, accent: G_, bullets: [{ at: 90, text: 'Thương mại, vận tải, du lịch', icon: 'bag', col: G_ }, { at: 91, text: 'Chị Mai bán online cũng ở đây', icon: 'phone', col: B }, { at: 92, text: 'Nhiều việc làm quanh thành phố', icon: 'person', col: M }] }, { mood: 'neutral' }),
  S(93, 94, 'compare', { left: { at: 93, icon: 'factory', title: 'CÔNG NGHIỆP', sub: 'Chế biến chế tạo, điện, xây dựng', accent: B }, right: { at: 94, icon: 'person', title: 'NƠI ANH NAM', sub: 'Làm ra phần lớn hàng xuất khẩu', accent: G_ }, foot: 'Đứng thứ hai: 37,6%', footAt: 93 }, { mood: 'neutral' }),
  S(95, 96, 'qbig', { icon: 'seed', col: M, lines: [{ at: 95, text: 'Nông nghiệp chỉ ≈ 12% GDP', size: 46, max: 26 }, { at: 96, text: 'Lương thực, nguyên liệu, sinh kế', size: 38, fill: M, max: 32 }] }, { mood: 'neutral' }),
  S(97, 98, 'compare', { left: { at: 97, icon: 'seed', title: 'NÔNG NGHIỆP', sub: 'Tăng khoảng 3,3% năm 2024', accent: M }, right: { at: 97, icon: 'factory', title: 'CÔNG NGHIỆP', sub: 'Tăng trên 8% năm 2024', accent: B }, mid: 'vs', midAt: 97, foot: 'Cơ cấu dịch chuyển dần', footAt: 98 }, { mood: 'think' }),

  // ===== PHẦN 7 · FDI =====
  S(99, 100, 'qbig', { icon: 'globe', col: V, lines: [{ at: 99, text: 'FDI', size: 100, fill: V, max: 10 }, { at: 100, text: 'Nước ngoài bỏ vốn xây nhà máy ngay tại Việt Nam', size: 38, max: 32 }] }, { mood: 'think' }),
  S(101, 103, 'card', { kicker: 'FDI NĂM 2024 · BỘ KH&ĐT', title: '≈ 70% xuất khẩu', max: 20, size: 72, accent: V, bullets: [{ at: 102, text: 'FDI chiếm ≈ 70% kim ngạch XK', icon: 'factory', col: V }, { at: 103, text: 'FDI thực hiện ≈ 25 tỷ USD', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(104, 104, 'qbig', { icon: 'check', col: M, lines: [{ at: 104, text: 'FDI mang lại lợi ích', size: 50, fill: M, max: 22 }] }, { mood: 'happy' }),
  S(105, 108, 'list5', { items: [{ at: 105, icon: 'person', col: M, text: 'Tạo việc làm ổn định' }, { at: 107, icon: 'doc', col: B, text: 'Công nghệ, cách quản lý mới' }, { at: 108, icon: 'globe', col: V, text: 'Vào chuỗi cung ứng toàn cầu' }] }, { mood: 'happy', tag: 'LỢI ÍCH' }),
  S(109, 109, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 109, text: 'Nhưng cần cân nhắc', size: 52, fill: R_, max: 22 }] }, { mood: 'serious' }),
  S(110, 113, 'card', { kicker: 'MẶT THỨ HAI', title: '3 điều cần cân nhắc', max: 22, size: 56, accent: R_, bullets: [{ at: 110, text: 'Dễ bị tác động từ tập đoàn lớn', icon: 'balloon', col: R_ }, { at: 112, text: 'Nhiều nhà máy chỉ lắp ráp', icon: 'factory', col: G_ }, { at: 113, text: 'Doanh nghiệp nội cần nâng cấp', icon: 'seed', col: B }] }, { mood: 'serious' }),
  S(114, 115, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 114, text: 'FDI không tự tốt hay xấu', size: 46, max: 24 }, { at: 115, text: 'Quan trọng: học hỏi, nâng cấp', size: 40, fill: G_, max: 32 }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Ảnh hưởng đến chiếc ví =====
  S(116, 116, 'qbig', { icon: 'bag', col: G_, lines: [{ at: 116, text: 'Liên quan gì đến chiếc ví?', size: 50, max: 16 }] }, { mood: 'think' }),
  S(117, 119, 'compare', { left: { at: 118, icon: 'check', title: 'ĐỘNG LỰC TĂNG', sub: 'Nhà máy cần thêm người', accent: M }, right: { at: 119, icon: 'cross', title: 'ĐỘNG LỰC CHẬM', sub: 'Việc làm, tăng ca thu hẹp', accent: R_ }, foot: 'Thứ nhất: việc làm', footAt: 117 }, { mood: 'neutral' }),
  S(120, 122, 'flow', { title: 'THỨ HAI: SỨC MUA', nodes: [{ id: 'w', x: 180, y: 400, icon: 'person', label: 'Công nhân', at: 120, col: B }, { id: 's', x: 540, y: 400, icon: 'bag', label: 'Cửa hàng nhỏ', at: 121, col: G_ }, { id: 'q', x: 900, y: 400, icon: 'house', label: 'Quán, nhà trọ', at: 122, col: M }], edges: [{ from: 'w', to: 's', at: 121, label: 'thu nhập' }, { from: 's', to: 'q', at: 122, label: 'kéo theo' }] }, { mood: 'neutral' }),
  S(123, 125, 'card', { kicker: 'THỨ BA', title: 'Giá cả', max: 20, size: 80, accent: G_, bullets: [{ at: 124, text: 'Nhập nhiều nguyên liệu: chịu giá, tỷ giá', icon: 'globe', col: B }, { at: 125, text: 'Biến động bên ngoài vào giá trong nước', icon: 'balloon', col: R_ }] }, { mood: 'think' }),
  S(126, 127, 'qbig', { icon: 'shield', col: R_, lines: [{ at: 126, text: 'Thứ tư: rủi ro', size: 56, fill: R_, max: 22 }, { at: 127, text: 'Lợi khi thương mại thuận lợi', size: 42, fill: M, max: 28 }, { at: 127, text: 'Nhạy hơn khi cầu thế giới giảm', size: 40, fill: R_, max: 32 }] }, { mood: 'serious' }),
  S(128, 130, 'card', { kicker: 'BÀI HỌC CHO GIA ĐÌNH', title: 'Quỹ dự phòng', max: 20, size: 72, accent: M, bullets: [{ at: 129, text: 'Thu nhập gắn chặt với một ngành duy nhất', icon: 'lock', col: R_ }, { at: 130, text: 'Cân nhắc quỹ dự phòng khi đơn hàng giảm', icon: 'shield', col: M }] }, { mood: 'serious', tag: 'KHÔNG PHẢI LỜI KHUYÊN' }),

  // ===== PHẦN 9 · Kết luận =====
  S(131, 134, 'card', { kicker: 'NHÌN TỪ PHÍA CHI TIÊU', title: 'Không chỉ một nguồn', max: 22, size: 60, accent: G_, bullets: [{ at: 132, text: 'Không kiếm tiền từ một nguồn', icon: 'globe', col: B }, { at: 133, text: 'Tiêu dùng · đầu tư · xuất khẩu', icon: 'coin', col: G_ }, { at: 134, text: 'Xuất khẩu tăng nhanh nhất', icon: 'check', col: M }] }, { mood: 'happy' }),
  S(135, 137, 'list5', { items: [{ at: 135, icon: 'bag', col: G_, text: 'Dịch vụ ≈ 42%' }, { at: 135, icon: 'factory', col: B, text: 'Công nghiệp, xây dựng ≈ 38%' }, { at: 135, icon: 'seed', col: M, text: 'Nông nghiệp ≈ 12%' }, { at: 136, icon: 'globe', col: V, text: 'FDI: việc làm, công nghệ' }, { at: 137, icon: 'balloon', col: R_, text: 'Phụ thuộc, giá trị gia tăng' }] }, { mood: 'neutral', tag: 'TÓM TẮT' }),
  S(138, 140, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 138, text: 'Bức tranh chưa hoàn hảo', size: 48, max: 24 }, { at: 139, text: 'Số liệu 2024, có thể điều chỉnh', size: 40, fill: G_, max: 32 }, { at: 140, text: 'Tỷ trọng mỗi năm đổi một chút', size: 40, fill: B, max: 30 }] }, { mood: 'serious' }),
  S(141, 142, 'card', { kicker: 'VỚI MỖI GIA ĐÌNH', title: 'Ở rất gần bạn', max: 20, size: 72, accent: M, bullets: [{ at: 142, text: 'Đơn hàng của nhà máy', icon: 'factory', col: B }, { at: 142, text: 'Doanh thu của cửa hàng nhỏ', icon: 'bag', col: G_ }, { at: 142, text: 'Khoản tiền gửi ngân hàng', icon: 'bank', col: M }] }, { mood: 'happy' }),
  S(143, 144, 'qbig', { icon: 'q', qmarks: true, col: V, lines: [{ at: 143, text: 'Còn một câu hỏi chưa trả lời', size: 44, max: 16 }, { at: 144, text: 'Vì sao tập đoàn nước ngoài chọn Việt Nam?', size: 40, fill: V, max: 32 }] }, { mood: 'think' }),
  S(145, 145, 'list5', { items: [{ at: 145, icon: 'globe', col: V, text: 'Chuỗi cung ứng' }, { at: 145, icon: 'person', col: B, text: 'Lao động' }, { at: 145, icon: 'gov', col: G_, text: 'Hạ tầng' }, { at: 145, icon: 'globe', col: M, text: 'Vị trí địa lý' }, { at: 145, icon: 'doc', col: R_, text: 'Môi trường kinh doanh' }] }, { mood: 'think' }),
  S(146, 146, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 146, text: 'Video tiếp theo', size: 50, fill: G_, max: 22 }, { at: 146, text: 'Vì sao thu hút tập đoàn nước ngoài?', size: 38, max: 32 }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(147, 148, 'cta', { next: 'Vì sao Việt Nam thu hút nhiều tập đoàn nước ngoài?', nextAt: 147, likeAt: 147, subAt: 148, bellAt: 148 }, { mood: 'happy' }),
  S(149, 150, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 149 }, { mood: 'happy' }),
];
