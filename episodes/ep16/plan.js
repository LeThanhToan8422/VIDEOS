// Scene plan for episode 16 (Vì sao lương tăng nhưng vẫn thấy nghèo hơn?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '16', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'borrower', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'engineer', label: 'ANH NAM', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Lương tăng, tiền dư giảm =====
  S(1, 2, 'compare', { left: { at: 1, icon: 'person', title: 'CHỊ MAI', sub: 'Vợ chồng trẻ ở thành phố', accent: M }, right: { at: 1, icon: 'person', title: 'ANH NAM', sub: 'Cùng đi làm, cùng chi tiêu', accent: B }, foot: 'Thu nhập chung: 25 triệu/tháng', footAt: 2 }, { mood: 'neutral' }),
  S(3, 5, 'card', { kicker: 'ĐẦU NĂM · TĂNG LƯƠNG 3%', title: '25 → 25,75 triệu', max: 22, size: 56, accent: M, bullets: [{ at: 4, text: 'Hai người vui lắm', icon: 'balloon', col: G_ }, { at: 5, text: 'Tăng thêm 750.000 đ mỗi tháng', icon: 'coin', col: M }] }, { mood: 'happy' }),
  S(6, 8, 'qbig', { icon: 'doc', col: R_, lines: [{ at: 6, text: 'Cuối năm, chị Mai mở sổ chi tiêu', size: 44, max: 18 }, { at: 7, text: 'Tiền dư không nhiều lên, mà ít đi', size: 46, fill: R_, max: 20 }, { at: 8, text: 'Lương tăng thật. Tiền đi đâu?', size: 50, fill: G_, max: 16 }] }, { mood: 'worried' }),
  S(9, 10, 'compare', { left: { at: 9, icon: 'doc', title: 'TRÊN GIẤY TỜ', sub: 'Thu nhập tăng', accent: M }, right: { at: 10, icon: 'cross', title: 'ĐỜI SỐNG', sub: 'Không dễ thở hơn', accent: R_ }, mid: 'vs', midAt: 10, foot: 'Rất nhiều người cùng cảm giác', footAt: 9 }, { mood: 'think' }),
  S(11, 12, 'qbig', { icon: 'q', col: G_, lines: [{ at: 11, text: 'Đi tìm lời giải thích', size: 52, max: 12 }, { at: 12, text: 'Không than thở, mà hiểu cơ chế', size: 40, fill: G_, max: 16 }] }, { mood: 'think' }),
  S(13, 13, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 16 · LƯƠNG VÀ GIÁ CẢ', series: 'KINH TẾ VIỆT NAM', epAt: 13 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Lương danh nghĩa và thực tế =====
  S(14, 16, 'compare', { left: { at: 15, icon: 'doc', title: 'DANH NGHĨA', sub: 'Con số ghi trên bảng lương', accent: B }, right: { at: 16, icon: 'bag', title: 'THỰC TẾ', sub: 'Số hàng hóa mua được', accent: M }, mid: 'vs', midAt: 16, foot: 'Một khái niệm quan trọng', footAt: 14 }, { mood: 'neutral' }),
  S(17, 19, 'card', { kicker: 'LƯƠNG +5% · GIÁ +5%', title: 'Mua được như cũ', max: 20, size: 64, accent: G_, bullets: [{ at: 18, text: 'Lương thực tế không đổi', icon: 'scale', col: B }, { at: 19, text: 'Lương thực tế giảm đi', icon: 'cross', col: R_ }] }, { mood: 'think' }),
  S(20, 21, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 20, text: 'Đã nói về lạm phát', size: 48, max: 22 }, { at: 21, text: 'Lạm phát = tốc độ giá cả tăng lên', size: 44, fill: R_, max: 18 }] }, { mood: 'neutral' }),
  S(22, 23, 'card', { kicker: 'TỔNG CỤC THỐNG KÊ', title: 'CPI', max: 10, size: 80, accent: G_, bullets: [{ at: 22, text: 'Chỉ số giá tiêu dùng', icon: 'doc', col: B }, { at: 23, text: 'Đo giỏ hàng tiêu biểu', icon: 'bag', col: G_ }] }, { mood: 'neutral' }),
  S(24, 25, 'compare', { left: { at: 24, icon: 'coin', title: 'CPI 2023', sub: 'Bình quân ≈ 3,2%', accent: B }, right: { at: 25, icon: 'coin', title: 'CPI 2024', sub: 'Bình quân ≈ 3,6%', accent: R_ }, mid: 'vs', midAt: 25, foot: 'Nguồn: Tổng cục Thống kê', footAt: 24 }, { mood: 'neutral' }),
  S(26, 27, 'compare', { left: { at: 26, icon: 'person', title: 'THU NHẬP 2023', sub: '4,96 triệu · +6,2%', accent: B }, right: { at: 27, icon: 'person', title: 'THU NHẬP 2024', sub: '5,4 triệu · +9%', accent: M }, foot: '1 người/tháng, giá hiện hành', footAt: 26 }, { mood: 'think' }),
  S(28, 28, 'qbig', { icon: 'q', col: G_, lines: [{ at: 28, text: 'Thu nhập nhanh hơn giá, sao vẫn khó?', size: 46, max: 24 }] }, { mood: 'think' }),

  // ===== PHẦN 3 · Bức tranh chung và của bạn =====
  S(29, 31, 'qbig', { icon: 'person', col: B, lines: [{ at: 29, text: 'Đáp án 1: số bình quân', size: 48, fill: G_, max: 24 }, { at: 30, text: 'Trung bình của hàng chục triệu người', size: 42, max: 20 }, { at: 31, text: 'Có người hầu như không tăng', size: 44, fill: R_, max: 16 }] }, { mood: 'neutral' }),
  S(32, 33, 'compare', { left: { at: 33, icon: 'house', title: 'THÀNH THỊ', sub: '≈ 6,9 triệu', accent: B }, right: { at: 33, icon: 'person', title: 'NÔNG THÔN', sub: '≈ 4,5 triệu', accent: M }, foot: 'Thu nhập 1 người/tháng · KSMS 2024', footAt: 32 }, { mood: 'neutral' }),
  S(34, 34, 'compare', { left: { at: 34, icon: 'coin', title: 'CAO NHẤT', sub: '≈ 11,8 triệu/tháng', accent: G_ }, right: { at: 34, icon: 'person', title: 'THẤP NHẤT', sub: 'Thấp hơn ≈ 7,4 lần', accent: R_ }, mid: 'vs', midAt: 34, foot: 'Nhóm 20% dân số, năm 2024', footAt: 34 }, { mood: 'serious' }),
  S(35, 36, 'compare', { left: { at: 35, icon: 'person', title: 'LƯƠNG BẠN', sub: 'Tăng 3%', accent: M }, right: { at: 36, icon: 'globe', title: 'CẢ NƯỚC', sub: 'Tăng ≈ 9%', accent: B }, mid: 'vs', midAt: 36, foot: 'Không thể so trực tiếp', footAt: 36 }, { mood: 'think' }),
  S(37, 39, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 37, text: 'Một điểm tinh tế khác', size: 48, max: 22 }, { at: 38, text: 'Người thu nhập rất cao kéo số lên', size: 44, fill: G_, max: 20 }, { at: 39, text: 'Người ở giữa không giống con số đó', size: 42, fill: B, max: 18 }] }, { mood: 'think' }),
  S(40, 41, 'qbig', { icon: 'check', col: M, lines: [{ at: 40, text: 'Số liệu không sai', size: 56, fill: M, max: 20 }, { at: 41, text: 'Một con số không nói hết từng nhà', size: 44, max: 18 }] }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Lạm phát của bạn khác lạm phát trên báo =====
  S(42, 45, 'card', { kicker: 'ĐÁP ÁN 2', title: 'Giỏ hàng riêng', max: 20, size: 72, accent: G_, bullets: [{ at: 43, text: 'CPI: một giỏ hàng trung bình', icon: 'bag', col: B }, { at: 44, text: 'Nhà bạn không mua đúng giỏ đó', icon: 'cross', col: R_ }, { at: 45, text: 'Thuê nhà, học, thuốc men', icon: 'house', col: G_ }] }, { mood: 'think' }),
  S(46, 46, 'qbig', { icon: 'bag', col: R_, lines: [{ at: 46, text: 'Các nhóm hàng không tăng đều', size: 46, max: 16 }] }, { mood: 'neutral' }),
  S(47, 51, 'list5', { items: [{ at: 47, icon: 'bag', col: G_, text: 'Ăn uống: +4%' }, { at: 48, icon: 'house', col: B, text: 'Nhà ở, điện: +5,2%' }, { at: 49, icon: 'doc', col: V, text: 'Giáo dục: +5,4%' }, { at: 50, icon: 'cross', col: R_, text: 'Y tế: +7,2%' }, { at: 51, icon: 'phone', col: M, text: 'GT <1%, viễn thông −1%' }] }, { mood: 'serious', tag: 'NHÓM HÀNG 2024' }),
  S(52, 53, 'compare', { left: { at: 52, icon: 'house', title: 'THIẾT YẾU', sub: 'Ăn, ở, học, chữa bệnh', accent: R_ }, right: { at: 53, icon: 'phone', title: 'GIÁ ĐỨNG YÊN', sub: 'Không phải khoản lớn', accent: M }, mid: 'vs', midAt: 53, foot: 'Mức chung CPI 2024: ≈ 3,6%', footAt: 52 }, { mood: 'think' }),
  S(54, 56, 'qbig', { icon: 'bag', col: G_, lines: [{ at: 54, text: 'Cảm nhận giá cao hơn số công bố', size: 42, max: 22 }, { at: 55, text: 'Thức ăn, tiền nhà, tiền học: nhớ rõ', size: 42, fill: R_, max: 20 }, { at: 56, text: 'Điện thoại rẻ đi: vài năm mới mua', size: 42, fill: M, max: 18 }] }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Tính lại cho gia đình chị Mai =====
  S(57, 57, 'qbig', { icon: 'person', col: M, lines: [{ at: 57, text: 'Tính cụ thể cho nhà chị Mai', size: 48, max: 16 }] }, { mood: 'think' }),
  S(58, 59, 'list5', { items: [{ at: 58, icon: 'bag', col: G_, text: 'Ăn uống: 9 triệu' }, { at: 58, icon: 'house', col: B, text: 'Nhà ở, điện: 6 triệu' }, { at: 59, icon: 'doc', col: V, text: 'Học hành: 2 triệu' }, { at: 59, icon: 'cross', col: R_, text: 'Y tế: 1 triệu' }, { at: 59, icon: 'phone', col: M, text: 'Đi lại, khác: 4 triệu' }] }, { mood: 'neutral', tag: 'CHI 22 TRIỆU' }),
  S(60, 60, 'bars', { title: 'MỖI THÁNG (TRIỆU ĐỒNG)', max: 25e6, bars: [{ at: 60, v: 25e6, label: 'Thu nhập', col: B }, { at: 60, v: 22e6, label: 'Chi tiêu', col: R_ }, { at: 60, v: 3e6, label: 'Tiền dư', col: M }] }, { mood: 'neutral' }),
  S(61, 61, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 61, text: 'Giả sử giá tăng như năm 2024', size: 46, max: 16 }] }, { mood: 'think' }),
  S(62, 63, 'list5', { items: [{ at: 62, icon: 'bag', col: G_, text: 'Ăn uống: +4%' }, { at: 62, icon: 'house', col: B, text: 'Nhà ở: +5,2%' }, { at: 62, icon: 'doc', col: V, text: 'Giáo dục: +5,4%' }, { at: 63, icon: 'cross', col: R_, text: 'Y tế: +7,2%' }, { at: 63, icon: 'phone', col: M, text: 'Còn lại: dưới 1%' }] }, { mood: 'neutral', tag: 'GIÁ NĂM SAU' }),
  S(64, 65, 'compare', { left: { at: 64, icon: 'house', title: 'NHÀ CHỊ MAI', sub: 'Chi ≈ 22,9 triệu · +4%', accent: R_ }, right: { at: 65, icon: 'doc', title: 'CPI TRÊN BÁO', sub: 'Chỉ ≈ 3,6%', accent: B }, mid: 'vs', midAt: 65 }, { mood: 'worried' }),
  S(66, 68, 'card', { kicker: 'THU TRỪ CHI', title: 'Tiền dư giảm', max: 20, size: 72, accent: R_, bullets: [{ at: 66, text: 'Lương mới: 25,75 triệu (+3%)', icon: 'coin', col: B }, { at: 67, text: 'Tiền dư ≈ 2,9 triệu', icon: 'doc', col: G_ }, { at: 67, text: 'Ít hơn ≈ 130.000 đ mỗi tháng', icon: 'cross', col: R_ }] }, { mood: 'worried' }),
  S(69, 70, 'compare', { left: { at: 69, icon: 'coin', title: 'LƯƠNG TĂNG', sub: 'Tăng 750.000 đ', accent: M }, right: { at: 69, icon: 'bag', title: 'CHI TĂNG', sub: 'Tăng hơn 880.000 đ', accent: R_ }, mid: 'vs', midAt: 69, foot: 'Vì vậy vẫn thấy thiếu', footAt: 70 }, { mood: 'serious' }),
  S(71, 72, 'compare', { left: { at: 71, icon: 'cross', title: 'LƯƠNG +3%', sub: 'Tiền dư ít đi', accent: R_ }, right: { at: 72, icon: 'check', title: 'LƯƠNG +4%', sub: 'Tiền dư nhích lên', accent: M }, mid: 'vs', midAt: 72, foot: 'Chênh 1% quyết định cảm giác', footAt: 72 }, { mood: 'think' }),

  // ===== PHẦN 6 · Giá nhà, y tế, giáo dục =====
  S(73, 74, 'qbig', { icon: 'house', col: G_, lines: [{ at: 73, text: 'Còn một khoản: nhà ở', size: 50, max: 22 }, { at: 74, text: 'Cần phân biệt hai thứ', size: 46, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(75, 78, 'compare', { left: { at: 75, icon: 'house', title: 'CPI NHÀ Ở', sub: 'Thuê nhà, điện, nước', accent: B }, right: { at: 76, icon: 'bank', title: 'GIÁ MUA BÁN', sub: 'Thường không vào CPI', accent: R_ }, mid: 'vs', midAt: 76, foot: 'Hai thước đo khác nhau', footAt: 78 }, { mood: 'think' }),
  S(79, 81, 'card', { kicker: 'PHÉP TÍNH GIẢ ĐỊNH', title: '10 năm thu nhập', max: 20, size: 60, accent: G_, bullets: [{ at: 80, text: 'Căn hộ: 3 tỷ đồng', icon: 'house', col: B }, { at: 80, text: 'Thu nhập: 300 triệu/năm', icon: 'coin', col: M }, { at: 81, text: 'Bằng 10 năm thu nhập', icon: 'scale', col: G_ }] }, { mood: 'think' }),
  S(82, 84, 'timeline', { title: 'SAU 5 NĂM (GIẢ ĐỊNH)', items: [{ at: 82, date: 'TỐC ĐỘ', text: 'Nhà +10%/năm, thu nhập +6%', col: B }, { at: 83, date: 'SAU 5 NĂM', text: 'Nhà 4,8 tỷ, thu nhập 400 triệu', col: G_ }, { at: 84, date: 'KẾT QUẢ', text: 'Bằng ≈ 12 năm thu nhập', col: R_ }] }, { mood: 'serious' }),
  S(85, 86, 'qbig', { icon: 'house', col: R_, lines: [{ at: 85, text: 'Không cần giá nhà gấp đôi', size: 48, max: 16 }, { at: 86, text: 'Chỉ cần nhanh hơn lương nhiều năm', size: 44, fill: R_, max: 18 }] }, { mood: 'serious' }),
  S(87, 89, 'card', { kicker: 'DƯ 3 TRIỆU MỖI THÁNG', title: 'Hơn 80 năm', max: 20, size: 80, accent: R_, bullets: [{ at: 87, text: 'Dư 3 triệu = 36 triệu mỗi năm', icon: 'coin', col: B }, { at: 88, text: 'Để dành 3 tỷ: hơn 80 năm', icon: 'house', col: R_ }, { at: 89, text: 'Chạy mà vẫn đứng yên', icon: 'balloon', col: G_ }] }, { mood: 'worried' }),
  S(90, 91, 'qbig', { icon: 'doc', col: G_, lines: [{ at: 90, text: 'Mỗi nơi, mỗi lúc một khác', size: 46, max: 14 }, { at: 91, text: 'Chỉ là minh họa, không khuyên mua bán', size: 40, fill: R_, max: 20 }] }, { mood: 'serious' }),
  S(92, 96, 'card', { kicker: 'KHẢO SÁT MỨC SỐNG 2024', title: 'Học hành, chữa bệnh', max: 22, size: 54, accent: B, bullets: [{ at: 94, text: 'Giáo dục ≈ 9–10 triệu/năm', icon: 'doc', col: V }, { at: 95, text: 'Tăng hơn 1/3 so với năm 2022', icon: 'coin', col: G_ }, { at: 96, text: 'Y tế: hơn 3,5 triệu (+40%)', icon: 'cross', col: R_ }] }, { mood: 'serious' }),
  S(97, 99, 'compare', { left: { at: 98, icon: 'coin', title: 'GIÁ CẢ', sub: 'Chỉ một phần mức tăng', accent: B }, right: { at: 99, icon: 'bag', title: 'THÓI QUEN', sub: 'Học thêm, nơi đắt hơn', accent: M }, mid: '+', midAt: 99, foot: 'Giá hiện hành, so hai năm', footAt: 97 }, { mood: 'think' }),
  S(100, 102, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 100, text: 'Hai khoản có điểm chung', size: 46, max: 24 }, { at: 101, text: 'Khó cắt giảm', size: 76, fill: R_, max: 14 }, { at: 102, text: 'Ăn ngoài bớt được, học và chữa bệnh thì khó', size: 38, fill: G_, max: 28 }] }, { mood: 'serious' }),
  S(103, 105, 'phone', { title: 'KHOẢN CHI BẤT NGỜ', msgs: [
    { at: 103, who: 'HẰNG THÁNG', text: 'Chi tiêu đến không đều', col: B },
    { at: 104, who: 'NẰM VIỆN', text: 'Cả năm tiết kiệm biến mất', col: R_ },
    { at: 105, who: 'CẢM GIÁC', text: 'Bất an, thấy nghèo hơn', col: G_ }] }, { mood: 'worried' }),

  // ===== PHẦN 7 · So sánh xã hội =====
  S(106, 107, 'qbig', { icon: 'q', col: V, lines: [{ at: 106, text: 'Đến đây mới nói về tiền', size: 48, max: 14 }, { at: 107, text: 'Nghèo hơn không chỉ vì tiền', size: 50, fill: R_, max: 16 }] }, { mood: 'think' }),
  S(108, 109, 'card', { kicker: 'KINH TẾ HÀNH VI', title: 'So sánh xã hội', max: 20, size: 70, accent: V, bullets: [{ at: 109, text: 'So với người quanh ta', icon: 'person', col: G_ }] }, { mood: 'neutral' }),
  S(110, 112, 'compare', { left: { at: 110, icon: 'house', title: 'NGÀY XƯA', sub: 'So với hàng xóm', accent: B }, right: { at: 111, icon: 'phone', title: 'NGÀY NAY', sub: 'Mạng xã hội', accent: V }, foot: 'Thường là khoảnh khắc đẹp nhất', footAt: 112 }, { mood: 'think' }),
  S(113, 116, 'timeline', { title: 'NÂNG CHUẨN CHI TIÊU', items: [{ at: 113, date: 'HIỆN TƯỢNG', text: 'Thu nhập tăng, chuẩn sống tăng', col: B }, { at: 115, date: 'CHUẨN MỚI', text: 'Điện thoại, cà phê, kỳ nghỉ xa', col: G_ }], badge: { at: 116, text: 'Xa xỉ dần thành bình thường', col: M } }, { mood: 'neutral' }),
  S(117, 118, 'compare', { left: { at: 117, icon: 'check', title: 'CHUẨN XƯA', sub: 'Hơn hẳn 10 năm trước', accent: M }, right: { at: 118, icon: 'cross', title: 'CHUẨN NAY', sub: 'Vẫn thấy chưa đủ', accent: R_ }, mid: 'vs', midAt: 118 }, { mood: 'think' }),
  S(119, 120, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 119, text: 'Cảm giác của bạn không ảo', size: 48, max: 18 }, { at: 120, text: 'Tiền thật + cách nhìn của bạn', size: 42, fill: G_, max: 20 }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Hai mặt của bức tranh =====
  S(121, 125, 'card', { kicker: 'ĐỂ CÔNG BẰNG', title: 'Mặt tích cực', max: 20, size: 72, accent: M, bullets: [{ at: 122, text: 'Thu nhập nhanh hơn CPI', icon: 'check', col: M }, { at: 123, text: 'Lương tối thiểu 7/2024: +6%', icon: 'gov', col: G_ }, { at: 125, text: 'Nhiều người sống khá hơn trước', icon: 'balloon', col: B }] }, { mood: 'happy' }),
  S(126, 129, 'list5', { items: [{ at: 126, icon: 'scale', col: R_, text: 'Tăng không đều' }, { at: 127, icon: 'person', col: B, text: 'Khoảng cách còn lớn' }, { at: 128, icon: 'bag', col: G_, text: 'Thiết yếu tăng nhanh' }, { at: 129, icon: 'house', col: V, text: 'Giá nhà vượt tích lũy' }] }, { mood: 'serious', tag: 'MẶT KHÁC' }),
  S(130, 132, 'compare', { left: { at: 131, icon: 'check', title: 'GIÁ TĂNG ÍT', sub: 'Lợi người ăn lương', accent: M }, right: { at: 131, icon: 'lock', title: 'KÌM GIÁ QUÁ', sub: 'Hại sản xuất, cung', accent: R_ }, mid: 'vs', midAt: 132, foot: 'Chính sách đứng trước đánh đổi', footAt: 130 }, { mood: 'think' }),
  S(133, 134, 'qbig', { icon: 'q', col: G_, lines: [{ at: 133, text: 'Thay vì hỏi ai đúng, ai sai', size: 44, max: 16 }, { at: 134, text: 'Thu nhập của BẠN nhanh hơn giỏ hàng của BẠN?', size: 42, fill: G_, max: 26 }] }, { mood: 'think' }),

  // ===== PHẦN 9 · Tổng kết và gợi mở =====
  S(135, 136, 'qbig', { icon: 'doc', col: G_, lines: [{ at: 135, text: 'Tóm tắt lại', size: 60, max: 16 }, { at: 136, text: 'Lương tăng chưa chắc là giàu lên', size: 46, fill: R_, max: 20 }] }, { mood: 'neutral' }),
  S(137, 141, 'list5', { items: [{ at: 137, icon: 'coin', col: G_, text: 'Lương thực tế' }, { at: 138, icon: 'person', col: B, text: 'Bình quân ≠ của bạn' }, { at: 139, icon: 'bag', col: M, text: 'Mỗi nhà một giỏ hàng' }, { at: 140, icon: 'house', col: R_, text: 'Giá nhà vượt thu nhập' }, { at: 141, icon: 'balloon', col: V, text: 'So sánh, nâng chuẩn' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(142, 143, 'card', { kicker: 'VIỆC NHỎ MỖI NĂM', title: 'Tự tính lạm phát', max: 20, size: 64, accent: M, bullets: [{ at: 142, text: 'Ghi các khoản chi lớn', icon: 'doc', col: B }, { at: 143, text: 'So mức tăng với lương', icon: 'scale', col: M }] }, { mood: 'neutral' }),
  S(144, 146, 'flow', { title: 'TIỀN LƯƠNG ĐI ĐÂU?', nodes: [{ id: 'w', x: 200, y: 400, icon: 'coin', label: 'Tiền lương', at: 144, col: G_ }, { id: 't', x: 540, y: 400, icon: 'doc', label: 'Thuế', at: 145, col: R_ }, { id: 's', x: 880, y: 400, icon: 'gov', label: 'Ngân sách', at: 146, col: B }], edges: [{ from: 'w', to: 't', at: 145, label: 'bị trừ' }, { from: 't', to: 's', at: 146, label: 'nộp' }], badge: { at: 146, text: 'Thuế thu và dùng thế nào?', col: M } }, { mood: 'think' }),
  S(147, 147, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 147, text: 'Thuế được thu và dùng thế nào?', size: 48, fill: G_, max: 16 }, { at: 147, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(148, 149, 'cta', { next: 'Thuế được thu và dùng thế nào?', nextAt: 148, likeAt: 148, subAt: 149, bellAt: 149 }, { mood: 'happy' }),
  S(150, 151, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 150 }, { mood: 'happy' }),
];
