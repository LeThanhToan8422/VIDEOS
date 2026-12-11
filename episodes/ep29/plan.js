// Scene plan for episode 29 / video 39 (Đức kiếm tiền như thế nào để trở thành cường quốc công nghiệp?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '29', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'boss', label: 'ÔNG KLAUS · CHỦ XƯỞNG', col: '#e8833a' }, R: { cast: 'engineer', label: 'KỸ SƯ', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một xưởng van ở nam nước Đức =====
  S(1, 3, 'card', { kicker: 'ÔNG KLAUS · NAM ĐỨC', title: 'Xưởng van nhỏ', max: 20, size: 70, accent: G_, bullets: [{ at: 1, text: 'Khoảng 40 công nhân', icon: 'factory', col: G_ }, { at: 2, text: 'Chỉ làm van công nghiệp', icon: 'factory', col: B }, { at: 3, text: 'Rất ít nơi làm được', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(4, 6, 'list5', { items: [{ at: 4, icon: 'globe', col: B, text: 'Đơn hàng từ nước ngoài' }, { at: 5, icon: 'person', col: G_, text: 'Khách: TQ, Mỹ, Ả Rập' }, { at: 6, icon: 'q', col: M, text: 'Không chạy theo giá rẻ' }] }, { mood: 'neutral', tag: 'VÍ DỤ GIẢ ĐỊNH' }),
  S(7, 8, 'qbig', { icon: 'shield', col: M, lines: [{ at: 7, text: 'Van chạy hàng chục năm', size: 44, max: 30 }, { at: 8, text: 'Khách trả thêm cho độ tin cậy', size: 42, fill: G_, max: 36 }] }, { mood: 'neutral' }),
  S(9, 9, 'qbig', { icon: 'q', col: G_, lines: [{ at: 9, text: 'Ít dầu mỏ, ít khoáng sản', size: 46, max: 30 }, { at: 9, text: 'mà vẫn kiếm nhiều tiền?', size: 46, fill: G_, max: 30 }] }, { mood: 'think' }),
  S(10, 10, 'list5', { items: [{ at: 10, icon: 'factory', col: G_, text: 'Công nghiệp chế tạo' }, { at: 10, icon: 'globe', col: B, text: 'Xuất khẩu' }, { at: 10, icon: 'house', col: M, text: 'DN vừa và nhỏ' }, { at: 10, icon: 'factory', col: V, text: 'Năng suất' }] }, { mood: 'think', tag: 'BỐN CHÌA KHÓA' }),
  S(11, 11, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 29 · NƯỚC ĐỨC', series: 'KINH TẾ THẾ GIỚI', epAt: 11 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Những con số =====
  S(12, 13, 'card', { kicker: 'DESTATIS · NĂM 2024', title: 'Công nghiệp chế tạo', max: 22, size: 60, accent: B, bullets: [{ at: 12, text: 'Vài con số quan trọng', icon: 'doc', col: B }, { at: 13, text: '19,7% giá trị gia tăng', icon: 'factory', col: G_ }] }, { mood: 'neutral' }),
  S(14, 15, 'compare', { left: { at: 14, icon: 'factory', title: 'ĐỨC', sub: '19,7% nền kinh tế', accent: G_ }, right: { at: 14, icon: 'house', title: 'PHÁP', sub: '10,6% nền kinh tế', accent: B }, mid: 'vs', midAt: 14, foot: 'Đức gần gấp đôi Pháp', footAt: 15 }, { mood: 'neutral' }),
  S(16, 17, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 16, text: 'Xuất khẩu khoảng 40% kinh tế', size: 46, fill: G_, max: 30 }, { at: 17, text: 'Năm 2024, tùy cách tính', size: 40, max: 36 }] }, { mood: 'neutral' }),
  S(18, 19, 'card', { kicker: 'XUẤT KHẨU HÀNG HÓA', title: 'Hạng 3 thế giới', max: 22, size: 64, accent: G_, bullets: [{ at: 18, text: 'Sau Trung Quốc và Mỹ', icon: 'globe', col: B }, { at: 19, text: '~1,7 nghìn tỷ USD, 2023', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(20, 20, 'list5', { items: [{ at: 20, icon: 'factory', col: G_, text: 'Ô tô, phụ tùng: 17%' }, { at: 20, icon: 'factory', col: B, text: 'Máy móc: 14%' }, { at: 20, icon: 'bag', col: M, text: 'Hóa chất: 9%' }] }, { mood: 'neutral', tag: 'XUẤT KHẨU 2023' }),
  S(21, 22, 'qbig', { icon: 'seed', col: M, lines: [{ at: 21, text: 'Hơn 80 triệu dân', size: 50, fill: G_, max: 30 }, { at: 21, text: 'hạng 3 thế giới về xuất khẩu', size: 42, max: 36 }, { at: 22, text: 'Biến nguyên liệu thành giá trị cao', size: 42, fill: M, max: 36 }] }, { mood: 'think' }),
  S(23, 26, 'timeline', { title: 'ĐỐI TÁC LỚN NHẤT CỦA ĐỨC', items: [{ at: 23, date: '2016–2023', text: 'Trung Quốc đứng đầu', col: R_ }, { at: 25, date: '2024', text: 'Mỹ lấy lại vị trí số một', col: B }], badge: { at: 26, text: 'Luôn theo dõi khách hàng', col: G_ } }, { mood: 'think' }),

  // ===== PHẦN 3 · Vì sao chế tạo kiếm được nhiều tiền =====
  S(27, 31, 'flow', { title: 'VÍ DỤ GIẢ ĐỊNH: CHIẾC VAN', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'bag', label: 'Mua: 100 euro', at: 28, col: B }, { id: 'b', x: 540, y: 400, icon: 'factory', label: 'Xưởng Klaus', at: 27, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'coin', label: 'Bán: 2000 euro', at: 29, col: M }],
    edges: [{ from: 'a', to: 'b', at: 28, label: 'thép' }, { from: 'b', to: 'c', at: 29, label: 'gia công' }],
    badge: { at: 31, text: 'Giá trị gia tăng', col: G_ } }, { mood: 'think' }),
  S(32, 34, 'compare', { left: { at: 33, icon: 'cross', title: 'THÉP THÔ', sub: 'Giá theo thị trường', accent: R_ }, right: { at: 34, icon: 'check', title: 'VAN CHÍNH XÁC', sub: 'Giá cao hơn nhiều', accent: M }, mid: 'vs', midAt: 34, foot: 'Con số chỉ là giả định', footAt: 32 }, { mood: 'think' }),
  S(35, 36, 'card', { kicker: 'LỢI THẾ CỦA CHẾ TẠO', title: 'Việc làm ổn định', max: 22, size: 62, accent: B, bullets: [{ at: 35, text: 'Kéo theo nhà cung cấp', icon: 'factory', col: B }, { at: 36, text: 'Trường nghề, dịch vụ', icon: 'person', col: G_ }] }, { mood: 'neutral' }),
  S(37, 39, 'flow', { title: 'QUANH MỘT NHÀ MÁY', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'factory', label: 'Xưởng linh kiện', at: 38, col: B }, { id: 'b', x: 540, y: 400, icon: 'factory', label: 'Nhà máy lớn', at: 37, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'house', label: 'Quán ăn, vận tải', at: 38, col: M }],
    edges: [{ from: 'a', to: 'b', at: 38 }, { from: 'b', to: 'c', at: 38 }],
    badge: { at: 39, text: 'Tiền được tiêu tiếp', col: G_ } }, { mood: 'neutral' }),
  S(40, 42, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 40, text: 'Không phải con đường dễ', size: 48, fill: R_, max: 30 }, { at: 41, text: 'Máy đắt, uy tín nhiều năm', size: 40, max: 36 }, { at: 42, text: 'Thế giới chậm, xuất khẩu chậm', size: 40, fill: G_, max: 36 }] }, { mood: 'serious' }),

  // ===== PHẦN 4 · Mittelstand =====
  S(43, 46, 'card', { kicker: 'IfM BONN · MITTELSTAND', title: 'Mittelstand', max: 22, size: 76, accent: G_, bullets: [{ at: 43, text: 'Doanh nghiệp vừa và nhỏ', icon: 'house', col: B }, { at: 44, text: '99,2% doanh nghiệp Đức', icon: 'factory', col: G_ }, { at: 45, text: 'Hơn 1/2 lao động (2023)', icon: 'person', col: M }] }, { mood: 'neutral' }),
  S(47, 49, 'compare', { left: { at: 48, icon: 'person', title: 'IfM BONN', sub: '~70% người học nghề', accent: M }, right: { at: 49, icon: 'doc', title: 'LIÊN BANG', sub: 'Tính khác, cao hơn', accent: B }, mid: 'vs', midAt: 49, foot: 'Học nghề tại DN vừa, nhỏ', footAt: 47 }, { mood: 'neutral' }),
  S(50, 54, 'card', { kicker: 'DOANH NGHIỆP GIA ĐÌNH', title: 'Nghĩ xa hơn một quý', max: 20, size: 60, accent: B, bullets: [{ at: 50, text: 'Truyền qua nhiều đời', icon: 'house', col: B }, { at: 51, text: 'Nghĩ 10–20 năm tới', icon: 'seed', col: M }, { at: 53, text: 'Ít vay, ít mở rộng nhanh', icon: 'lock', col: G_ }, { at: 54, text: 'Bền, nhưng đổi chậm', icon: 'scale', col: R_ }] }, { mood: 'neutral' }),
  S(55, 59, 'flow', { title: 'MẠNG LƯỚI NHÀ CUNG CẤP', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'factory', label: 'Xưởng nhỏ', at: 56, col: B }, { id: 'b', x: 540, y: 400, icon: 'bank', label: 'Tập đoàn lớn', at: 55, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'globe', label: 'Thị trường TG', at: 58, col: M }],
    edges: [{ from: 'a', to: 'b', at: 57, label: 'linh kiện' }, { from: 'b', to: 'c', at: 58, label: 'xuất khẩu' }],
    badge: { at: 59, text: 'Hàng triệu DN làm tốt', col: G_ } }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Nhà vô địch thầm lặng =====
  S(60, 61, 'qbig', { icon: 'seed', col: G_, lines: [{ at: 60, text: 'Hidden Champions', size: 56, fill: G_, max: 26 }, { at: 60, text: 'Nhà vô địch thầm lặng', size: 44, max: 30 }, { at: 61, text: 'Khái niệm của GS Hermann Simon', size: 38, fill: M, max: 36 }] }, { mood: 'think' }),
  S(62, 63, 'list5', { items: [{ at: 62, icon: 'globe', col: G_, text: 'Top 3 thế giới' }, { at: 63, icon: 'check', col: B, text: 'Hoặc số 1 châu lục' }, { at: 63, icon: 'coin', col: M, text: 'Doanh thu < 5 tỷ euro' }, { at: 63, icon: 'q', col: R_, text: 'Ít người biết đến' }] }, { mood: 'neutral', tag: 'TIÊU CHÍ' }),
  S(64, 65, 'card', { kicker: 'THEO ÔNG SIMON · 2015', title: 'Đức có hơn 1.300', max: 20, size: 66, accent: G_, bullets: [{ at: 64, text: 'Gần một nửa thế giới', icon: 'globe', col: B }, { at: 65, text: 'Số cũ, không chính thức', icon: 'doc', col: R_ }] }, { mood: 'neutral' }),
  S(66, 68, 'compare', { left: { at: 67, icon: 'person', title: 'KHÔNG BÁN LẺ', sub: 'Ít xuất hiện quảng cáo', accent: B }, right: { at: 68, icon: 'factory', title: 'NHÀ MÁY CẦN', sub: 'Khách trả giá tốt', accent: M }, mid: 'vs', midAt: 68, foot: 'Xưởng của ông Klaus', footAt: 66 }, { mood: 'neutral' }),
  S(69, 71, 'card', { kicker: 'BÍ QUYẾT', title: 'Chuyên sâu', max: 22, size: 76, accent: M, bullets: [{ at: 69, text: 'Chọn một ngách nhỏ', icon: 'seed', col: M }, { at: 70, text: 'Làm tốt hơn người khác', icon: 'check', col: G_ }, { at: 71, text: 'Hiểu khách từng chi tiết', icon: 'person', col: B }] }, { mood: 'happy' }),
  S(72, 74, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 72, text: 'Mặt trái của chuyên sâu', size: 48, fill: R_, max: 30 }, { at: 73, text: 'Phụ thuộc vài thị trường, vài ngành', size: 40, max: 36 }, { at: 74, text: 'Công nghệ đổi: có thể khó khăn', size: 40, fill: G_, max: 36 }] }, { mood: 'serious' }),

  // ===== PHẦN 6 · Người thợ, trường nghề, nghiên cứu =====
  S(75, 77, 'flow', { title: 'ĐÀO TẠO NGHỀ KÉP', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'doc', label: 'Trường nghề', at: 76, col: B }, { id: 'b', x: 540, y: 400, icon: 'person', label: 'Học viên', at: 75, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'factory', label: 'Doanh nghiệp', at: 76, col: M }],
    edges: [{ from: 'b', to: 'a', at: 76, label: 'lý thuyết' }, { from: 'b', to: 'c', at: 76, label: 'thực hành' }],
    badge: { at: 77, text: 'Học và nhận lương nhỏ', col: G_ } }, { mood: 'neutral' }),
  S(78, 79, 'card', { kicker: 'CEDEFOP · CUỐI 2023', title: 'Khoảng 1,2 triệu', max: 22, size: 70, accent: G_, bullets: [{ at: 78, text: 'Người đang học nghề kép', icon: 'person', col: B }, { at: 79, text: 'Tự đào tạo thợ cho xưởng', icon: 'factory', col: M }] }, { mood: 'happy' }),
  S(80, 80, 'qbig', { icon: 'doc', col: B, lines: [{ at: 80, text: 'Nghiên cứu và phát triển', size: 50, fill: B, max: 30 }] }, { mood: 'neutral' }),
  S(81, 83, 'compare', { left: { at: 81, icon: 'factory', title: 'ĐỨC', sub: '3,13–3,17% (2023–24)', accent: G_ }, right: { at: 82, icon: 'globe', title: 'EU', sub: '~2,2% năm 2023', accent: B }, mid: 'vs', midAt: 82, foot: 'Doanh nghiệp chi hơn 2/3', footAt: 83 }, { mood: 'neutral' }),
  S(84, 87, 'list5', { items: [{ at: 84, icon: 'cross', col: R_, text: 'Cũng có chỗ yếu' }, { at: 85, icon: 'person', col: B, text: 'Trẻ học nghề giảm' }, { at: 86, icon: 'doc', col: G_, text: 'Hợp đồng mới 2024 giảm' }, { at: 87, icon: 'house', col: M, text: 'Dân số già đi' }] }, { mood: 'serious', tag: 'MẶT HẠN CHẾ' }),
  S(88, 89, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 88, text: 'Không chỉ cần máy móc', size: 50, fill: G_, max: 30 }, { at: 89, text: 'Cần đủ người biết vận hành', size: 42, max: 36 }] }, { mood: 'serious' }),
  S(90, 92, 'card', { kicker: 'NGƯỜI TRẺ Ở ĐỨC', title: 'Một con đường thực tế', max: 22, size: 58, accent: M, bullets: [{ at: 90, text: 'Có nghề trong tay sớm', icon: 'check', col: M }, { at: 91, text: 'Có thể học cao hơn sau', icon: 'seed', col: B }, { at: 92, text: 'Nhiều nhà vẫn ưu tiên ĐH', icon: 'scale', col: G_ }] }, { mood: 'think' }),

  // ===== PHẦN 7 · Năng suất =====
  S(93, 94, 'card', { kicker: 'NĂNG SUẤT', title: 'Giá trị mỗi giờ làm', max: 22, size: 60, accent: B, bullets: [{ at: 93, text: 'Tạo ra bao nhiêu giá trị', icon: 'coin', col: G_ }, { at: 94, text: 'Máy tốt, quy trình tốt', icon: 'factory', col: B }] }, { mood: 'neutral' }),
  S(95, 95, 'qbig', { icon: 'q', col: G_, lines: [{ at: 95, text: 'Đức: năng suất cao?', size: 54, fill: G_, max: 26 }] }, { mood: 'think' }),
  S(96, 99, 'compare', { left: { at: 96, icon: 'person', title: 'GIỜ LÀM', sub: '~1.335 giờ/năm (2023)', accent: B }, right: { at: 97, icon: 'q', title: 'LƯU Ý', sub: 'Bán thời gian phổ biến', accent: R_ }, mid: 'vs', midAt: 97, foot: 'Nhóm thấp nhất các nước OECD', footAt: 98 }, { mood: 'think' }),
  S(100, 103, 'compare', { left: { at: 100, icon: 'factory', title: 'MÁY CŨ', sub: 'Mức hiện tại', accent: R_ }, right: { at: 101, icon: 'factory', title: 'MÁY MỚI', sub: '+10% (giả định)', accent: M }, mid: 'vs', midAt: 101, foot: 'Sức mạnh của năng suất', footAt: 103 }, { mood: 'happy' }),
  S(104, 105, 'card', { kicker: 'THEO MỘT SỐ ƯỚC TÍNH', title: 'Năng suất đi ngang', max: 22, size: 62, accent: R_, bullets: [{ at: 104, text: 'Gần như phẳng từ ~2009', icon: 'scale', col: R_ }, { at: 105, text: 'Chi phí tăng nhanh hơn', icon: 'coin', col: G_ }, { at: 105, text: 'Hàng Đức đắt hơn đối thủ', icon: 'bag', col: B }] }, { mood: 'serious' }),
  S(106, 107, 'list5', { items: [{ at: 106, icon: 'factory', col: G_, text: 'Tự động hóa' }, { at: 107, icon: 'phone', col: B, text: 'Trí tuệ nhân tạo' }, { at: 107, icon: 'doc', col: M, text: 'Bớt thủ tục hành chính' }] }, { mood: 'think', tag: 'HƯỚNG TĂNG NĂNG SUẤT' }),
  S(108, 110, 'compare', { left: { at: 108, icon: 'person', title: 'NHIỀU GIỜ', sub: 'Một số người ủng hộ', accent: R_ }, right: { at: 109, icon: 'factory', title: 'ĐẦU TƯ TỐT', sub: 'Không chỉ làm lâu hơn', accent: M }, mid: 'vs', midAt: 109, foot: 'Cả hai đều có lý', footAt: 110 }, { mood: 'think' }),

  // ===== PHẦN 8 · Sức ép =====
  S(111, 112, 'qbig', { icon: 'shield', col: R_, lines: [{ at: 111, text: 'Không phải công thức bất bại', size: 46, max: 30 }, { at: 112, text: 'Nhiều sức ép cùng lúc', size: 46, fill: R_, max: 30 }] }, { mood: 'serious' }),
  S(113, 115, 'card', { kicker: 'SỨC ÉP 1', title: 'Năng lượng', max: 22, size: 76, accent: R_, bullets: [{ at: 113, text: 'Gánh nặng chi phí', icon: 'coin', col: R_ }, { at: 114, text: 'Khí đốt rẻ từ Nga bị cắt', icon: 'cross', col: B }, { at: 115, text: 'Cao hơn nhiều so với Mỹ', icon: 'scale', col: G_ }] }, { mood: 'serious' }),
  S(116, 118, 'compare', { left: { at: 116, icon: 'globe', title: 'TQ TRƯỚC', sub: 'Khách hàng lớn', accent: B }, right: { at: 117, icon: 'factory', title: 'TQ NAY', sub: 'Tự làm máy móc, xe hơi', accent: R_ }, mid: 'vs', midAt: 117, foot: 'Mỹ lại đứng đầu từ năm 2024', footAt: 118 }, { mood: 'serious' }),
  S(119, 120, 'card', { kicker: 'SỨC ÉP 3 · DESTATIS', title: 'Thuế quan, nhu cầu yếu', max: 22, size: 54, accent: R_, bullets: [{ at: 119, text: 'Thế giới chậm lại', icon: 'globe', col: B }, { at: 120, text: 'Xuất khẩu 2025 giảm tiếp', icon: 'cross', col: R_ }, { at: 120, text: 'Thuế Mỹ, euro mạnh, TQ', icon: 'scale', col: G_ }] }, { mood: 'serious' }),
  S(121, 122, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 121, text: 'Kinh tế gần như đi ngang', size: 48, fill: R_, max: 30 }, { at: 122, text: 'Cuối 2024 chỉ hơn 2019 khoảng 0,3%', size: 38, max: 36 }, { at: 122, text: 'Theo một số ước tính', size: 36, fill: G_, max: 36 }] }, { mood: 'serious' }),
  S(123, 124, 'card', { kicker: 'DESTATIS · NĂM 2025', title: 'Sản lượng công nghiệp', max: 22, size: 54, accent: R_, bullets: [{ at: 123, text: 'Yếu đi rõ rệt', icon: 'factory', col: R_ }, { at: 124, text: '11 tháng đầu: giảm ~1,2%', icon: 'cross', col: G_ }] }, { mood: 'serious' }),
  S(125, 127, 'list5', { items: [{ at: 125, icon: 'person', col: R_, text: 'Mất việc làm năm 2025' }, { at: 126, icon: 'scale', col: G_, text: 'Từ ~124 đến ~177 nghìn' }, { at: 127, icon: 'factory', col: B, text: 'Ô tô chịu thiệt nặng' }] }, { mood: 'serious', tag: 'TÙY CÁCH THỐNG KÊ' }),
  S(128, 128, 'qbig', { icon: 'q', col: G_, lines: [{ at: 128, text: 'Nguyên nhân chính là gì?', size: 52, fill: G_, max: 26 }] }, { mood: 'think' }),
  S(129, 130, 'list5', { items: [{ at: 129, icon: 'coin', col: R_, text: 'Năng lượng' }, { at: 129, icon: 'person', col: B, text: 'Chi phí lao động' }, { at: 129, icon: 'factory', col: G_, text: 'Phụ thuộc xe xăng' }, { at: 130, icon: 'check', col: M, text: 'Không chỉ một lý do' }] }, { mood: 'think', tag: 'CÒN TRANH LUẬN' }),

  // ===== PHẦN 9 · Đức cho ta biết điều gì =====
  S(131, 133, 'compare', { left: { at: 132, icon: 'check', title: 'THÍCH NGHI', sub: 'Chuyên sâu, thợ giỏi', accent: M }, right: { at: 133, icon: 'cross', title: 'BỊ ÉP', sub: 'Điện đắt, đối thủ rẻ', accent: R_ }, mid: 'vs', midAt: 133, foot: 'Quay lại với ông Klaus', footAt: 131 }, { mood: 'think' }),
  S(134, 139, 'list5', { items: [{ at: 134, icon: 'q', col: G_, text: 'Bài học thận trọng' }, { at: 135, icon: 'factory', col: B, text: 'Kiếm tiền từ kỹ năng' }, { at: 136, icon: 'house', col: M, text: 'DN nhỏ + học nghề' }, { at: 138, icon: 'factory', col: G_, text: 'Năng suất: cần cố gắng' }, { at: 139, icon: 'globe', col: R_, text: 'Dễ chịu tác động ngoài' }] }, { mood: 'neutral', tag: 'RÚT RA' }),
  S(140, 143, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 140, text: 'Mỗi nước một hoàn cảnh', size: 46, max: 30 }, { at: 141, text: 'Làm sao vừa giỏi vừa bền?', size: 46, fill: G_, max: 30 }, { at: 142, text: 'Không phải lời khuyên đầu tư', size: 38, fill: R_, max: 36 }, { at: 143, text: 'Một mô hình đang thích nghi', size: 38, fill: M, max: 36 }] }, { mood: 'think' }),
  S(144, 147, 'card', { kicker: 'VIDEO TIẾP THEO', title: 'Ai thực sự kiểm soát?', max: 22, size: 56, accent: G_, bullets: [{ at: 144, text: 'Dòng chảy tiền, hàng hóa', icon: 'coin', col: G_ }, { at: 145, text: 'Và cả quyền lực', icon: 'gov', col: B }, { at: 146, text: 'Quốc gia, tập đoàn', icon: 'bank', col: M }, { at: 147, text: 'Tổ chức quốc tế', icon: 'globe', col: R_ }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(148, 149, 'cta', { next: 'Ai kiểm soát kinh tế toàn cầu?', nextAt: 148, likeAt: 148, subAt: 149, bellAt: 149 }, { mood: 'happy' }),
  S(150, 151, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 29 · NƯỚC ĐỨC', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 150 }, { mood: 'happy' }),
];
