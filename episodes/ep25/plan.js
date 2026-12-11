// Scene plan for episode 25 (video 35: Vì sao Nhật Bản từng là cường quốc nhưng tăng trưởng chậm suốt nhiều năm). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '25', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'borrower', label: 'ANH KENJI', col: '#e8833a' }, R: { cast: 'governor', label: 'CHUYÊN GIA', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Căn hộ của anh Kenji =====
  S(1, 4, 'card', { kicker: 'GIẢ ĐỊNH · NĂM 1989', title: 'Anh Kenji, 30 tuổi', max: 20, size: 72, accent: G_, bullets: [{ at: 2, text: 'Văn phòng ở Tokyo', icon: 'person', col: B }, { at: 3, text: 'Vay lớn mua căn hộ', icon: 'house', col: G_ }, { at: 4, text: 'Giá nhà chưa từng giảm?', icon: 'q', col: R_ }] }, { mood: 'neutral', tag: 'GIẢ ĐỊNH' }),
  S(5, 7, 'compare', { left: { at: 5, icon: 'globe', title: 'HẠNG HAI', sub: 'Kinh tế lớn thứ hai thế giới', accent: G_ }, right: { at: 6, icon: 'factory', title: 'XUẤT KHẨU', sub: 'Điện tử, ô tô Nhật khắp nơi', accent: M }, mid: '+', midAt: 6, foot: 'Cả thế giới học mô hình Nhật', footAt: 7 }, { mood: 'happy' }),
  S(8, 10, 'timeline', { title: 'BA MƯƠI NĂM SAU', items: [{ at: 8, date: 'NĂM 1989', text: 'Cường quốc đang hưng phấn', col: G_ }, { at: 9, date: '30 NĂM SAU', text: 'Kinh tế gần như đi ngang', col: R_ }, { at: 10, date: 'GIÁ · LƯƠNG · DÂN SỐ', text: 'Giá, lương nhích chậm; trẻ ít dần', col: B }] }, { mood: 'think' }),
  S(11, 12, 'qbig', { icon: 'q', col: G_, lines: [{ at: 11, text: 'Chuyện gì đã xảy ra với Nhật Bản?', size: 46, max: 22 }, { at: 12, text: 'Từ thần tốc đến trì trệ kéo dài', size: 40, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(13, 13, 'list5', { items: [{ at: 13, icon: 'balloon', col: R_, text: 'Bong bóng tài sản' }, { at: 13, icon: 'coin', col: B, text: 'Giảm phát' }, { at: 13, icon: 'person', col: G_, text: 'Dân số' }, { at: 13, icon: 'gov', col: M, text: 'Chính sách kinh tế' }] }, { mood: 'neutral', tag: 'BỐN YẾU TỐ' }),
  S(14, 14, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 14, text: 'Không có nguyên nhân duy nhất', size: 46, max: 20 }, { at: 14, text: 'Các nhà kinh tế vẫn tranh luận', size: 40, fill: G_, max: 22 }] }, { mood: 'serious' }),

  // ===== PHẦN 2 · Một cường quốc ở đỉnh cao =====
  S(15, 16, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 15, text: 'Nhật từng nhanh đến mức nào?', size: 46, max: 22 }, { at: 16, text: 'Tái thiết sau chiến tranh', size: 42, fill: G_, max: 22 }] }, { mood: 'neutral' }),
  S(17, 17, 'card', { kicker: 'THẬP NIÊN 1980 · IMF', title: 'Khoảng 4%/năm', max: 20, size: 80, accent: M, bullets: [{ at: 17, text: 'Cao so với nước giàu', icon: 'check', col: M }] }, { mood: 'happy', tag: 'TĂNG TRƯỞNG' }),
  S(18, 20, 'compare', { left: { at: 18, icon: 'globe', title: 'NĂM 1994', sub: '≈ 18% GDP toàn cầu', accent: G_ }, right: { at: 19, icon: 'q', title: 'CÁC NGUỒN', sub: 'Từ 17,8% đến 18,4%', accent: B }, mid: '≈', midAt: 19, foot: 'Gần 1/5 nền kinh tế thế giới', footAt: 20 }, { mood: 'neutral' }),
  S(21, 22, 'list5', { items: [{ at: 21, icon: 'check', col: M, text: 'Kỷ luật, tiết kiệm cao' }, { at: 21, icon: 'factory', col: G_, text: 'Xuất khẩu mạnh' }, { at: 21, icon: 'seed', col: B, text: 'Công nghệ tốt' }, { at: 22, icon: 'house', col: R_, text: 'Mua tòa nhà nước ngoài' }] }, { mood: 'happy', tag: 'VẺ HÀO NHOÁNG' }),
  S(23, 24, 'balloon', { text: '¥ ¥ ¥', foot: 'Giá đất và cổ phiếu phồng rất nhanh' }, { mood: 'shock' }),

  // ===== PHẦN 3 · Bong bóng tài sản hình thành =====
  S(25, 28, 'flow', { title: 'THỎA THUẬN PLAZA 1985', nodes: [{ id: 'a', x: 180, y: 420, icon: 'gov', label: 'Các nước lớn', at: 25, col: B }, { id: 'b', x: 540, y: 420, icon: 'coin', label: 'USD yếu đi', at: 26, col: R_ }, { id: 'c', x: 900, y: 420, icon: 'coin', label: 'Yên mạnh lên', at: 27, col: G_ }],
    edges: [{ from: 'a', to: 'b', at: 26, label: 'ký' }, { from: 'b', to: 'c', at: 27, label: 'kéo theo' }], badge: { at: 28, text: 'Xuất khẩu Nhật đắt hơn', col: R_ } }, { mood: 'think' }),
  S(29, 29, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 29, text: 'Ngân hàng Nhật hạ lãi suất', size: 46, max: 20 }] }, { mood: 'neutral' }),
  S(30, 31, 'compare', { left: { at: 30, icon: 'bank', title: 'THÁNG 9/1985', sub: 'Lãi suất chiết khấu 5%', accent: B }, right: { at: 30, icon: 'bank', title: 'THÁNG 2/1987', sub: 'Hạ còn 2,5%', accent: M }, mid: '→', midAt: 30, foot: 'Giữ mức thấp hơn hai năm', footAt: 31 }, { mood: 'neutral', tag: 'TIỀN RẺ' }),
  S(32, 34, 'flow', { title: 'VÒNG XOÁY BONG BÓNG', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'coin', label: 'Tiền rẻ', at: 32, col: G_ }, { id: 'b', x: 880, y: 300, icon: 'bank', label: 'Vay mua tài sản', at: 33, col: B },
    { id: 'c', x: 880, y: 700, icon: 'house', label: 'Giá tăng', at: 34, col: R_ }, { id: 'd', x: 200, y: 700, icon: 'q', label: 'Kỳ vọng tăng nữa', at: 34, col: V }],
    edges: [{ from: 'a', to: 'b', at: 33, label: 'vay' }, { from: 'b', to: 'c', at: 34 }, { from: 'c', to: 'd', at: 34, label: 'tin' }, { from: 'd', to: 'a', at: 34, dash: true, col: R_ }] }, { mood: 'think' }),
  S(35, 36, 'card', { kicker: 'BONG BÓNG TÀI SẢN', title: 'Giá tăng vì kỳ vọng', max: 20, size: 60, accent: R_, bullets: [{ at: 35, text: 'Không còn vì giá trị thực', icon: 'cross', col: R_ }, { at: 36, text: 'Tiền tệ nới lỏng quá tay', icon: 'coin', col: G_ }] }, { mood: 'serious' }),
  S(37, 38, 'card', { kicker: 'NGÀY 29/12/1989', title: 'Nikkei ≈ 38.900', max: 20, size: 72, accent: G_, bullets: [{ at: 37, text: 'Đỉnh của thời kỳ bong bóng', icon: 'balloon', col: G_ }, { at: 38, text: 'Kenji mua nhà lúc này', icon: 'house', col: R_ }] }, { mood: 'shock', tag: 'ĐỈNH' }),
  S(39, 40, 'qbig', { icon: 'house', col: G_, lines: [{ at: 39, text: 'Hoàng cung đắt hơn California?', size: 44, max: 20 }, { at: 40, text: 'Giai thoại, chưa kiểm chứng', size: 40, fill: R_, max: 32 }] }, { mood: 'think', tag: 'GIAI THOẠI' }),

  // ===== PHẦN 4 · Bong bóng vỡ =====
  S(41, 42, 'timeline', { title: 'LÃI SUẤT CHIẾT KHẤU', items: [{ at: 41, date: 'THÁNG 5/1989', text: 'Bắt đầu tăng lãi suất, từ 2,5%', col: B }, { at: 42, date: 'THÁNG 8/1990', text: 'Lên tới 6%', col: R_ }] }, { mood: 'serious' }),
  S(43, 45, 'compare', { left: { at: 43, icon: 'cross', title: 'MỒI LỬA?', sub: 'Thắt chặt làm bong bóng vỡ', accent: R_ }, right: { at: 44, icon: 'balloon', title: 'ĐÃ QUÁ LỚN', sub: 'Sớm muộn gì cũng vỡ', accent: G_ }, mid: 'vs', midAt: 44, foot: 'Các nhà kinh tế còn tranh luận', footAt: 45 }, { mood: 'think', tag: 'TRANH LUẬN' }),
  S(46, 48, 'timeline', { title: 'CHỈ SỐ NIKKEI', items: [{ at: 46, date: 'ĐỈNH 12/1989', text: 'Khoảng 38.900 điểm', col: G_ }, { at: 47, date: 'NĂM 1990', text: 'Giảm gần 40% trong một năm', col: R_ }, { at: 48, date: 'ĐÁY NĂM 2009', text: 'Khoảng 7.000 điểm, mất khoảng 82%', col: V }] }, { mood: 'shock' }),
  S(49, 51, 'card', { kicker: 'GIÁ ĐẤT · ƯỚC TÍNH', title: 'Đất thương mại, sáu thành phố', max: 20, size: 54, accent: R_, bullets: [{ at: 49, text: 'Giảm từ năm 1990', icon: 'house', col: R_ }, { at: 50, text: 'Kéo dài khoảng 15 năm', icon: 'doc', col: B }, { at: 51, text: 'Mất khoảng 85–87%', icon: 'cross', col: R_ }] }, { mood: 'serious', tag: 'BONG BÓNG VỠ' }),
  S(52, 54, 'compare', { left: { at: 52, icon: 'house', title: 'CĂN HỘ', sub: 'Giá có thể thấp hơn nợ', accent: R_ }, right: { at: 53, icon: 'doc', title: 'KHOẢN NỢ', sub: 'Vẫn còn nguyên', accent: B }, mid: 'vs', midAt: 53, foot: 'Kenji không dám chi tiêu', footAt: 54 }, { mood: 'serious', tag: 'GIẢ ĐỊNH' }),
  S(55, 56, 'flow', { title: 'VÌ SAO KINH TẾ CHẬM LẠI', nodes: [{ id: 'a', x: 180, y: 420, icon: 'person', label: 'Hàng triệu hộ', at: 55, col: B }, { id: 'b', x: 540, y: 420, icon: 'doc', label: 'Ưu tiên trả nợ', at: 56, col: R_ }, { id: 'c', x: 900, y: 420, icon: 'bag', label: 'Chi tiêu giảm', at: 56, col: G_ }],
    edges: [{ from: 'a', to: 'b', at: 56, label: 'chọn' }, { from: 'b', to: 'c', at: 56, label: 'làm' }], badge: { at: 56, text: 'Kinh tế bắt đầu chậm lại', col: R_ } }, { mood: 'think' }),

  // ===== PHẦN 5 · Nợ xấu =====
  S(57, 60, 'flow', { title: 'TÀI SẢN MẤT GIÁ, NỢ XẤU', nodes: [{ id: 'a', x: 180, y: 420, icon: 'bank', label: 'Khoản vay', at: 57, col: B }, { id: 'b', x: 540, y: 420, icon: 'house', label: 'Tài sản thế chấp', at: 58, col: G_ }, { id: 'c', x: 900, y: 420, icon: 'cross', label: 'Nợ xấu', at: 59, col: R_ }],
    edges: [{ from: 'a', to: 'b', at: 58, label: 'bảo đảm' }, { from: 'b', to: 'c', at: 59, label: 'mất giá', col: R_ }], badge: { at: 60, text: 'Nợ xấu: khó trả đủ', col: R_ } }, { mood: 'serious' }),
  S(61, 63, 'card', { kicker: 'XỬ LÝ CHẬM', title: 'Ngân hàng zombie', max: 20, size: 66, accent: V, bullets: [{ at: 61, text: 'Nhật xử lý khá chậm', icon: 'cross', col: R_ }, { at: 62, text: 'Gia hạn nợ cho công ty yếu', icon: 'doc', col: G_ }, { at: 63, text: 'Tên gọi trong nghiên cứu', icon: 'q', col: V }] }, { mood: 'serious' }),
  S(64, 66, 'timeline', { title: 'CÚ SỐC TÀI CHÍNH', items: [{ at: 64, date: 'NĂM 1997', text: 'Hệ thống tài chính chịu cú sốc lớn', col: R_ }, { at: 65, date: 'SỤP ĐỔ', text: 'Hokkaido Takushoku, Yamaichi', col: G_ }, { at: 66, date: 'NĂM 1999', text: 'Nợ xấu ngân hàng ≈ 7,8% (ước tính)', col: B }] }, { mood: 'shock' }),
  S(67, 69, 'list5', { items: [{ at: 67, icon: 'bank', col: B, text: 'Bơm vốn vào ngân hàng' }, { at: 67, icon: 'shield', col: M, text: 'Bảo đảm tiền gửi' }, { at: 68, icon: 'check', col: G_, text: 'Ngăn bank run lan' }, { at: 69, icon: 'doc', col: R_, text: 'Dọn nợ xấu, nhiều năm' }] }, { mood: 'neutral', tag: 'CỨU TRỢ' }),
  S(70, 71, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 70, text: 'Tiền không chảy vào nơi đáng đầu tư', size: 42, max: 22 }, { at: 71, text: 'Trả nợ thay vì đầu tư', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(72, 74, 'compare', { left: { at: 72, icon: 'cross', title: 'SAU BÓNG VỠ', sub: '1–1,5%/năm (IMF)', accent: R_ }, right: { at: 73, icon: 'factory', title: 'THẬP NIÊN 80', sub: 'Khoảng 4%/năm', accent: M }, mid: 'vs', midAt: 73, foot: 'Tùy giai đoạn chọn, xu hướng rõ', footAt: 74 }, { mood: 'serious', tag: 'TĂNG TRƯỞNG' }),

  // ===== PHẦN 6 · Giảm phát =====
  S(75, 76, 'card', { kicker: 'GIẢM PHÁT', title: 'Giá không còn tăng', max: 20, size: 66, accent: B, bullets: [{ at: 75, text: 'Từ cuối thập niên 1990', icon: 'doc', col: B }, { at: 76, text: 'Kéo dài ≈ 15 năm, mức nhẹ', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),
  S(77, 78, 'compare', { left: { at: 77, icon: 'check', title: 'GIÁ GIẢM', sub: 'Người đi chợ có vẻ lợi', accent: M }, right: { at: 78, icon: 'person', title: 'ĐỜI SỐNG', sub: 'Thất nghiệp thấp, khá ổn định', accent: B }, mid: '+', midAt: 78 }, { mood: 'neutral' }),
  S(79, 79, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 79, text: 'Giảm phát gây vài vấn đề', size: 48, max: 30 }] }, { mood: 'serious' }),
  S(80, 81, 'flow', { title: 'VÒNG XOÁY GIẢM PHÁT', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'q', label: 'Chờ giá rẻ hơn', at: 80, col: B }, { id: 'b', x: 880, y: 300, icon: 'bag', label: 'Trì hoãn mua', at: 80, col: G_ },
    { id: 'c', x: 880, y: 700, icon: 'cross', label: 'Cầu yếu đi', at: 81, col: R_ }, { id: 'd', x: 200, y: 700, icon: 'coin', label: 'Giảm giá tiếp', at: 81, col: V }],
    edges: [{ from: 'a', to: 'b', at: 80, label: 'nên' }, { from: 'b', to: 'c', at: 81 }, { from: 'c', to: 'd', at: 81, label: 'buộc' }, { from: 'd', to: 'a', at: 81, dash: true, col: R_ }] }, { mood: 'think' }),
  S(82, 83, 'compare', { left: { at: 82, icon: 'doc', title: 'KHOẢN NỢ', sub: 'Số tiền cố định bằng yên', accent: R_ }, right: { at: 83, icon: 'coin', title: 'LƯƠNG', sub: 'Gần như không nhúc nhích', accent: G_ }, mid: 'vs', midAt: 83, foot: 'Gánh nặng thực tế càng lớn', footAt: 83 }, { mood: 'serious', tag: 'GIẢ ĐỊNH' }),
  S(84, 85, 'card', { kicker: 'NGHIÊN CỨU CỦA RIETI', title: 'Lương trì trệ', max: 20, size: 80, accent: V, bullets: [{ at: 84, text: 'Ngại tăng lương, đầu tư', icon: 'cross', col: R_ }, { at: 85, text: 'Năng suất chậm từ ~1995', icon: 'factory', col: B }] }, { mood: 'neutral' }),
  S(86, 88, 'timeline', { title: 'NGÂN HÀNG NHẬT BẢN RA TAY', items: [{ at: 86, date: 'LÃI SUẤT ≈ 0', text: 'Hạ lãi suất gần mức không', col: B }, { at: 87, date: 'MUA TRÁI PHIẾU', text: 'Mua lượng lớn; lãi suất âm từ 2016', col: G_ }, { at: 88, date: 'THÁNG 1/2013', text: 'Đặt mục tiêu lạm phát 2%', col: M }] }, { mood: 'think' }),
  S(89, 91, 'compare', { left: { at: 89, icon: 'cross', title: 'LÃI ÂM', sub: 'Chấm dứt tháng 3/2024', accent: R_ }, right: { at: 90, icon: 'bank', title: 'TĂNG ĐẦU', sub: 'Sau 17 năm, từ 2007', accent: M }, mid: '→', midAt: 90, foot: 'Cuộc chiến giảm phát rất dài', footAt: 91 }, { mood: 'serious', tag: 'THÁNG 3/2024' }),

  // ===== PHẦN 7 · Dân số =====
  S(92, 92, 'qbig', { icon: 'person', col: R_, lines: [{ at: 92, text: 'Yếu tố dài hạn nhất: dân số', size: 46, max: 30 }] }, { mood: 'neutral' }),
  S(93, 94, 'compare', { left: { at: 93, icon: 'person', title: 'NĂM 1995', sub: 'Tuổi 15–64: ≈ 87 triệu', accent: G_ }, right: { at: 94, icon: 'person', title: 'NĂM 2024', sub: 'Tuổi 15–64: ≈ 74 triệu', accent: R_ }, mid: '→', midAt: 94, foot: 'Lực lượng lao động giảm dần', footAt: 94 }, { mood: 'serious', tag: 'DÂN SỐ' }),
  S(95, 97, 'compare', { left: { at: 95, icon: 'globe', title: 'NĂM 2008', sub: 'Đỉnh ≈ 128 triệu người', accent: G_ }, right: { at: 96, icon: 'globe', title: '10/2024', sub: '≈ 123,8 triệu, kể cả người nước ngoài', accent: R_ }, mid: '→', midAt: 96, foot: 'Bộ Nội vụ và Truyền thông Nhật', footAt: 97 }, { mood: 'serious', tag: 'DÂN SỐ' }),
  S(98, 100, 'card', { kicker: 'NĂM 2024', title: 'Nhật Bản già hóa', max: 20, size: 70, accent: R_, bullets: [{ at: 98, text: 'Từ 65 tuổi trở lên: 29,3%', icon: 'person', col: R_ }, { at: 99, text: 'Trẻ chào đời ≈ 686.000', icon: 'seed', col: G_ }, { at: 100, text: 'Tỷ suất sinh ≈ 1,15', icon: 'doc', col: B }] }, { mood: 'serious', tag: 'KỶ LỤC' }),
  S(101, 104, 'list5', { items: [{ at: 101, icon: 'q', col: B, text: 'Tác động nhiều đường' }, { at: 102, icon: 'person', col: R_, text: 'Ít người đi làm' }, { at: 103, icon: 'bag', col: G_, text: 'Tiêu dùng nội địa yếu' }, { at: 104, icon: 'coin', col: V, text: 'Lương hưu, y tế tăng' }] }, { mood: 'think', tag: 'GIÀ HÓA' }),
  S(105, 107, 'compare', { left: { at: 105, icon: 'person', title: 'DÂN SỐ', sub: 'Giải thích một phần', accent: R_ }, right: { at: 106, icon: 'factory', title: 'NĂNG SUẤT', sub: 'Trên mỗi người đi làm cũng chậm', accent: B }, mid: '+', midAt: 106, foot: 'Còn câu chuyện tiền lương', footAt: 107 }, { mood: 'think' }),

  // ===== PHẦN 8 · Chính sách =====
  S(108, 109, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 108, text: 'Nhật đã làm gì để thoát ra?', size: 46, max: 30 }, { at: 109, text: 'Họ thử rất nhiều thứ', size: 42, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(110, 112, 'card', { kicker: 'CÁCH THỨ NHẤT', title: 'Chi tiêu công', max: 20, size: 80, accent: B, bullets: [{ at: 111, text: 'Gói kích thích, hạ tầng', icon: 'gov', col: B }, { at: 112, text: 'Tránh suy thoái sâu hơn', icon: 'shield', col: M }] }, { mood: 'neutral' }),
  S(113, 115, 'compare', { left: { at: 113, icon: 'doc', title: 'NỢ CHÍNH PHỦ', sub: 'Cao nhất nước giàu', accent: R_ }, right: { at: 114, icon: 'q', title: 'HƠN 200% GDP', sub: 'Ước tính của IMF', accent: G_ }, mid: '=', midAt: 114, foot: 'Mỗi nguồn một khác, đều cao', footAt: 115 }, { mood: 'serious', tag: 'ƯỚC TÍNH' }),
  S(116, 118, 'card', { kicker: 'TỪ NĂM 2012', title: 'Abenomics', max: 20, size: 76, accent: M, bullets: [{ at: 117, text: 'Nới lỏng tiền tệ', icon: 'coin', col: G_ }, { at: 117, text: 'Kích thích tài khóa', icon: 'gov', col: B }, { at: 117, text: 'Cải cách cơ cấu', icon: 'factory', col: M }, { at: 118, text: 'Chứng khoán, lợi nhuận lên', icon: 'check', col: M }] }, { mood: 'neutral', tag: 'BA MŨI TÊN' }),
  S(119, 120, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 119, text: 'Lạm phát nhích dần lên', size: 46, max: 22 }, { at: 120, text: 'Mục tiêu 2% khó giữ vững', size: 42, fill: R_, max: 32 }] }, { mood: 'serious', tag: 'THEO FED' }),
  S(121, 124, 'list5', { items: [{ at: 121, icon: 'scale', col: G_, text: 'Tranh luận chưa dứt' }, { at: 122, icon: 'doc', col: R_, text: 'Xử lý nợ xấu sớm hơn' }, { at: 123, icon: 'coin', col: B, text: 'Kích thích sớm, mạnh' }, { at: 124, icon: 'factory', col: M, text: 'Cải cách cơ cấu' }] }, { mood: 'think', tag: 'TRANH LUẬN' }),
  S(125, 125, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 125, text: 'Già đi và mang nợ lớn', size: 46, max: 22 }, { at: 125, text: 'Ít dư địa để thử sai', size: 44, fill: G_, max: 22 }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Bức tranh cân bằng và bài học =====
  S(126, 128, 'compare', { left: { at: 126, icon: 'check', title: 'MẶT TÍCH CỰC', sub: 'Công nghệ, thương hiệu, chất lượng sống', accent: M }, right: { at: 128, icon: 'person', title: 'ỔN ĐỊNH', sub: 'Thất nghiệp thấp, đời sống ổn định', accent: B }, mid: '+', midAt: 128, foot: 'Nói Nhật thất bại là quá đơn giản', footAt: 126 }, { mood: 'neutral' }),
  S(129, 133, 'timeline', { title: 'QUY MÔ TƯƠNG ĐỐI', items: [{ at: 129, date: 'ĐÃ THAY ĐỔI', text: 'Vị thế của Nhật không còn như xưa', col: B }, { at: 130, date: 'NĂM 2010', text: 'Trung Quốc vượt lên hạng hai', col: R_ }, { at: 131, date: 'NĂM 2023', text: 'Đức vượt: 4,4 vs 4,2 nghìn tỷ USD', col: G_ }, { at: 133, date: 'THỊ PHẦN GDP', text: '≈ 18% (1994) → ≈ 4% theo ước tính', col: V }] }, { mood: 'serious' }),
  S(134, 134, 'qbig', { icon: 'balloon', col: G_, lines: [{ at: 134, text: 'Nikkei vượt đỉnh năm 1989', size: 46, max: 32 }, { at: 134, text: 'Sau 34 năm, tháng 2/2024', size: 42, fill: G_, max: 32 }] }, { mood: 'happy' }),
  S(135, 137, 'card', { kicker: 'ANH KENJI · GIẢ ĐỊNH', title: 'Kết quả rất khác', max: 20, size: 66, accent: V, bullets: [{ at: 135, text: 'Chỉ số hồi ≠ ai cũng hồi', icon: 'q', col: B }, { at: 136, text: 'Tùy tài sản và thời điểm', icon: 'scale', col: G_ }, { at: 137, text: 'Không phải khuyên đầu tư', icon: 'lock', col: R_ }] }, { mood: 'serious' }),
  S(138, 139, 'qbig', { icon: 'q', col: G_, lines: [{ at: 138, text: 'Nhật Bản dạy ta điều gì?', size: 48, max: 32 }, { at: 139, text: 'Bốn bài học thường được nhắc', size: 42, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(140, 143, 'list5', { items: [{ at: 140, icon: 'balloon', col: R_, text: 'Bong bóng: tín dụng rẻ' }, { at: 141, icon: 'doc', col: G_, text: 'Nợ xấu xử lý chậm' }, { at: 142, icon: 'coin', col: B, text: 'Giảm phát khó thoát' }, { at: 143, icon: 'person', col: M, text: 'Dân số già hóa dài hạn' }] }, { mood: 'neutral', tag: 'BỐN BÀI HỌC' }),
  S(144, 146, 'compare', { left: { at: 144, icon: 'cross', title: 'THẬN TRỌNG', sub: 'So Nhật với Việt Nam', accent: R_ }, right: { at: 145, icon: 'globe', title: 'MỖI NƯỚC KHÁC', sub: 'Dân số, thể chế, giai đoạn phát triển', accent: B }, mid: 'vs', midAt: 145, foot: 'Một tấm gương để học hỏi', footAt: 146 }, { mood: 'serious' }),
  S(147, 147, 'qbig', { icon: 'person', col: G_, lines: [{ at: 147, text: 'Bài học đời thường của Kenji', size: 44, max: 32 }, { at: 147, text: 'Đừng vay quá sức vì tin giá chỉ tăng', size: 40, fill: G_, max: 24 }] }, { mood: 'think' }),
  S(148, 149, 'flow', { title: 'LỰA CHỌN CHÍNH SÁCH', nodes: [{ id: 'a', x: 180, y: 420, icon: 'coin', label: 'Một đồng tiền', at: 148, col: G_ }, { id: 'b', x: 540, y: 420, icon: 'gov', label: 'Chính sách', at: 148, col: B }, { id: 'c', x: 900, y: 420, icon: 'person', label: 'Cả thế hệ', at: 148, col: M }],
    edges: [{ from: 'a', to: 'b', at: 148, label: 'cùng' }, { from: 'b', to: 'c', at: 148, label: 'tác động' }], badge: { at: 149, text: 'Bất ổn → một đồng tiền', col: G_ } }, { mood: 'think' }),
  S(150, 151, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 150, text: 'Vì sao USD quyền lực nhất thế giới?', size: 44, fill: G_, max: 22 }, { at: 151, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(152, 153, 'cta', { next: 'Vì sao đồng USD quyền lực nhất?', nextAt: 152, likeAt: 152, subAt: 153, bellAt: 153 }, { mood: 'happy' }),
  S(154, 155, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 25 · NHẬT BẢN TRÌ TRỆ', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 154 }, { mood: 'happy' }),
];
