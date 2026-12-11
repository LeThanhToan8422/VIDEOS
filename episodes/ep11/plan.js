// Scene plan for episode 11 (Vì sao giá nhà ở Việt Nam ngày càng đắt đỏ?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '11', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'depositor', label: 'CHỊ MAI', col: '#3f9d86' }, R: { cast: 'banker', label: 'NGÂN HÀNG', col: '#4aa8d8' } } };
import { C } from '/studio/engine/lib.js';

const relKey = k => k === 'at' || /At$/.test(k);
function rel(o, from) {
  if (Array.isArray(o)) return o.map(x => rel(x, from));
  if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = (relKey(k) && typeof o[k] === 'number') ? o[k] - from : rel(o[k], from); return r; }
  return o;
}
const S = (from, to, scene, params = {}, o = {}) => ({ from, to, scene, params: rel(params, from), ...o });
const M = C.mint, R_ = C.coral, G_ = C.gold, B = C.blue, V = C.violet;
const SER = 'KINH TẾ VIỆT NAM';

export const PLAN = [
  // ===== PHẦN 1 · Căn hộ ba tỷ và chiếc túi tiết kiệm =====
  S(1, 2, 'phone', { title: 'VÍ CỦA CHỊ MAI', msgs: [
    { at: 1, who: 'CHỊ MAI', text: 'Nhân viên văn phòng, thành phố lớn', col: B },
    { at: 2, who: 'THU NHẬP HAI VỢ CHỒNG', text: 'Khoảng 40 triệu/tháng', col: G_ },
    { at: 2, who: 'ĐỂ DÀNH', text: '10 triệu mỗi tháng', col: M }] }, { mood: 'neutral' }),
  S(3, 3, 'qbig', { icon: 'house', col: G_, lines: [{ at: 3, text: 'Muốn mua căn hộ', size: 48, max: 26 }, { at: 3, text: '3 TỶ ĐỒNG', size: 80, fill: G_, max: 14 }] }, { mood: 'happy' }),
  S(4, 5, 'bars', { title: 'CHỈ DỰA VÀO TIẾT KIỆM (TRIỆU ĐỒNG)', max: 3600e6, bars: [
    { at: 4, label: 'Để dành 1 năm', v: 120e6, col: M }, { at: 5, label: 'Căn hộ', v: 3000e6, col: R_ }],
    badge: { at: 5, text: 'Cần 25 năm, chưa tính lãi', col: G_ } }, { mood: 'think' }),
  S(6, 6, 'qbig', { icon: 'bank', col: B, lines: [{ at: 6, text: 'Hầu hết gia đình phải vay ngân hàng', size: 44, max: 28 }] }, { mood: 'neutral' }),
  S(7, 8, 'card', { kicker: 'VÍ DỤ GIẢ ĐỊNH', title: 'Vay 2 tỷ, trong 20 năm', max: 22, size: 56, accent: G_, bullets: [
    { at: 7, text: 'Trả trước 1 tỷ, vay 2 tỷ', icon: 'coin', col: G_ },
    { at: 7, text: 'Lãi suất 8% một năm', icon: 'bank', col: B },
    { at: 8, text: 'Trả 16,7 tr/tháng, >40% lương', icon: 'doc', col: R_ }] }, { mood: 'serious' }),
  S(9, 9, 'qbig', { icon: 'house', col: R_, lines: [{ at: 9, text: 'Ví dụ giả định', size: 40, fill: G_, max: 26 }, { at: 9, text: 'Nhà ngày càng xa tầm tay', size: 46, max: 26 }] }, { mood: 'worried' }),
  S(10, 11, 'qbig', { icon: 'q', col: G_, qmarks: true, lines: [{ at: 10, text: 'Vì sao giá nhà cao thế?', size: 48, max: 24 }, { at: 11, text: 'Chỉ vì đầu cơ?', size: 56, fill: R_, max: 20 }] }, { mood: 'think' }),
  S(12, 13, 'list5', { items: [
    { at: 12, icon: 'house', col: G_, text: 'Đất đai' }, { at: 13, icon: 'scale', col: B, text: 'Cung và cầu' },
    { at: 13, icon: 'bank', col: M, text: 'Tín dụng' }, { at: 13, icon: 'coin', col: R_, text: 'Lãi suất' }, { at: 13, icon: 'person', col: V, text: 'Thu nhập' }] }, { mood: 'neutral', tag: 'TỪNG LỚP NGUYÊN NHÂN' }),
  S(14, 14, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 11 · GIÁ NHÀ ĐẮT ĐỎ', series: SER, epAt: 14 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Một căn nhà được tạo thành từ những gì =====
  S(15, 16, 'qbig', { icon: 'house', col: G_, lines: [{ at: 15, text: 'Giá một căn nhà gồm những gì?', size: 48, max: 24 }, { at: 16, text: 'Nhiều phần cộng lại', size: 52, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(17, 23, 'list5', { items: [
    { at: 17, icon: 'house', col: G_, text: 'Quyền sử dụng đất' }, { at: 19, icon: 'factory', col: B, text: 'Chi phí xây dựng' },
    { at: 20, icon: 'coin', col: R_, text: 'Chi phí tài chính' }, { at: 22, icon: 'doc', col: V, text: 'Thuế, phí, tiếp thị' }, { at: 23, icon: 'bag', col: M, text: 'Lợi nhuận kỳ vọng' }] }, { mood: 'neutral', tag: 'GIÁ CĂN HỘ' }),
  S(24, 25, 'card', { kicker: 'THEO BỘ XÂY DỰNG', title: 'Đất, tài chính: tỷ trọng lớn', max: 30, size: 44, accent: B, bullets: [
    { at: 24, text: 'Giá đất, chi phí lãi vay', icon: 'coin', col: R_ },
    { at: 25, text: 'Không quy hết cho đất đai', icon: 'scale', col: G_ }] }, { mood: 'serious' }),
  S(26, 27, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 26, text: 'Không có thủ phạm duy nhất', size: 46, max: 28 }, { at: 27, text: 'Nhiều yếu tố cộng lại', size: 50, fill: G_, max: 22 }] }, { mood: 'neutral' }),

  // ===== PHẦN 3 · Nhu cầu ở các thành phố =====
  S(28, 28, 'qbig', { icon: 'person', col: M, lines: [{ at: 28, text: 'Bắt đầu từ phía CẦU', size: 54, max: 22 }] }, { mood: 'neutral' }),
  S(29, 30, 'card', { kicker: 'TỔNG CỤC THỐNG KÊ 2023', title: '38% dân số ở thành thị', max: 22, size: 60, accent: M, bullets: [
    { at: 30, text: 'Tăng đều qua nhiều năm', icon: 'check', col: M },
    { at: 30, text: 'Rời quê lên phố học, làm việc', icon: 'person', col: B }] }, { mood: 'neutral' }),
  S(31, 32, 'compare', { left: { at: 31, icon: 'factory', title: 'VIỆC LÀM', sub: 'Trường học, bệnh viện ở phố lớn', accent: B }, right: { at: 32, icon: 'house', title: 'HÀ NỘI, TP.HCM', sub: 'Nhu cầu ở luôn rất mạnh', accent: R_ }, mid: '→', midAt: 32 }, { mood: 'think' }),
  S(33, 34, 'card', { kicker: 'NGƯỜI TRẺ SỐNG RIÊNG', title: 'Hộ gia đình tách nhỏ', max: 22, size: 60, accent: B, bullets: [
    { at: 34, text: 'Cùng dân số, cần nhiều nhà hơn', icon: 'house', col: G_ }] }, { mood: 'neutral' }),
  S(35, 35, 'qbig', { icon: 'house', col: G_, lines: [{ at: 35, text: 'Còn một yếu tố văn hóa', size: 50, max: 24 }] }, { mood: 'think' }),
  S(36, 37, 'compare', { left: { at: 36, icon: 'house', title: 'MUA ĐỂ Ở', sub: 'Chỗ ở, sự ổn định', accent: M }, right: { at: 37, icon: 'coin', title: 'MUA GIỮ GIÁ', sub: 'Tài sản để dành', accent: G_ }, mid: '+', midAt: 37, foot: 'Cùng đổ vào một thị trường', footAt: 37 }, { mood: 'think' }),
  S(38, 40, 'qbig', { icon: 'scale', col: B, lines: [{ at: 38, text: 'Chỉ có cầu thì chưa đủ', size: 48, max: 24 }, { at: 39, text: 'Còn phụ thuộc nhà xây thêm', size: 42, fill: G_, max: 28 }, { at: 40, text: 'Đây là phía CUNG', size: 56, fill: M, max: 22 }] }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Nguồn cung khó tăng nhanh =====
  S(41, 42, 'qbig', { icon: 'house', col: R_, lines: [{ at: 41, text: 'Đất trung tâm có hạn', size: 52, max: 22 }, { at: 42, text: 'Không thể tạo thêm đất', size: 46, fill: R_, max: 28 }] }, { mood: 'serious' }),
  S(43, 45, 'card', { kicker: 'ĐẶC ĐIỂM PHÁP LÝ', title: 'Đất đai: sở hữu toàn dân', max: 28, size: 46, accent: G_, bullets: [
    { at: 44, text: 'Nhà nước đại diện chủ sở hữu', icon: 'gov', col: G_ },
    { at: 45, text: 'Giao đất, cho thuê đất', icon: 'doc', col: B }] }, { mood: 'neutral' }),
  S(46, 48, 'flow', { title: 'CÁC BƯỚC CỦA MỘT DỰ ÁN', nodes: [
    { id: 'a', x: 200, y: 280, icon: 'doc', label: 'Quy hoạch', at: 46, col: B }, { id: 'b', x: 880, y: 280, icon: 'house', label: 'Giao đất', at: 47, col: G_ },
    { id: 'c', x: 880, y: 660, icon: 'coin', label: 'Tiền sử dụng đất', at: 47, col: R_ }, { id: 'd', x: 200, y: 660, icon: 'factory', label: 'Xin phép xây', at: 47, col: M }],
    edges: [{ from: 'a', to: 'b', at: 47 }, { from: 'b', to: 'c', at: 47 }, { from: 'c', to: 'd', at: 47 }],
    badge: { at: 48, text: 'Mỗi bước tốn thời gian', col: G_ } }, { mood: 'think' }),
  S(49, 51, 'card', { kicker: 'THEO BỘ XÂY DỰNG', title: 'Vướng mắc đẩy chi phí lên', max: 28, size: 46, accent: R_, bullets: [
    { at: 49, text: 'Chuẩn bị dự án kéo dài', icon: 'doc', col: B },
    { at: 50, text: 'Chi phí cuối vào giá bán', icon: 'coin', col: R_ },
    { at: 51, text: 'Cung nhiều ở phân khúc cao', icon: 'house', col: G_ }] }, { mood: 'serious' }),
  S(52, 54, 'timeline', { title: 'LUẬT MỚI CÓ HIỆU LỰC', items: [
    { at: 52, date: 'QUỐC HỘI', text: 'Sửa đổi nhiều quy định', col: B },
    { at: 53, date: '01/08/2024', text: 'Luật Đất đai, Nhà ở, Kinh doanh BĐS', col: G_ },
    { at: 54, date: 'SỚM HƠN DỰ KIẾN', text: 'So với kế hoạch ban đầu', col: M }] }, { mood: 'neutral' }),
  S(55, 56, 'compare', { left: { at: 55, icon: 'gov', title: 'TRƯỚC ĐÂY', sub: 'Khung giá đất của Chính phủ', accent: B }, right: { at: 56, icon: 'house', title: 'NAY', sub: 'Tỉnh xây bảng giá, chỉnh hằng năm', accent: G_ }, mid: '→', midAt: 56, foot: 'Nhằm sát giá thị trường hơn', footAt: 56 }, { mood: 'neutral' }),
  S(57, 60, 'compare', { left: { at: 58, icon: 'check', title: 'MẶT TỐT', sub: 'Bồi thường, định giá minh bạch hơn', accent: M }, right: { at: 59, icon: 'cross', title: 'MẶT TRÁI', sub: 'Có thể tăng chi phí đất dự án', accent: R_ }, foot: 'Cần nhìn hai mặt', footAt: 57 }, { mood: 'think' }),
  S(61, 62, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 61, text: 'Cung bị giới hạn: đất, thủ tục', size: 42, max: 30 }, { at: 62, text: 'Cầu nhanh hơn cung, giá lên', size: 46, fill: R_, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 5 · Tín dụng =====
  S(63, 66, 'flow', { title: 'TIỀN VAY ĐI ĐÂU?', nodes: [
    { id: 'p', x: 180, y: 400, icon: 'person', label: 'Người gửi', at: 63, col: M }, { id: 'b', x: 540, y: 400, icon: 'bank', label: 'Ngân hàng', at: 64, col: B },
    { id: 'e', x: 900, y: 400, icon: 'globe', label: 'Nền kinh tế', at: 65, col: G_ }],
    edges: [{ from: 'p', to: 'b', at: 64, label: 'gửi tiền' }, { from: 'b', to: 'e', at: 65, label: 'cho vay' }],
    badge: { at: 66, text: 'Vậy tiền vay đi đâu?', col: G_ } }, { mood: 'think' }),
  S(67, 70, 'card', { kicker: 'NHNN · THÁNG 10/2024', title: '≈ 3,15 triệu tỷ đồng', max: 24, size: 60, accent: G_, bullets: [
    { at: 68, text: 'Dư nợ tín dụng cho BĐS', icon: 'house', col: B },
    { at: 69, text: 'Khoảng 20% tổng dư nợ', icon: 'bank', col: G_ },
    { at: 70, text: 'Cứ 5 đồng vay, ~1 đồng vào BĐS', icon: 'coin', col: R_ }] }, { mood: 'serious' }),
  S(71, 73, 'compare', { left: { at: 72, icon: 'factory', title: 'DOANH NGHIỆP', sub: 'Vay để làm dự án', accent: B }, right: { at: 73, icon: 'person', title: 'NGƯỜI DÂN', sub: 'Vay để mua nhà', accent: M }, foot: 'Tiền vay đến từ hai phía', footAt: 71 }, { mood: 'neutral' }),
  S(74, 77, 'compare', { left: { at: 74, icon: 'check', title: 'VAY DỄ', sub: 'Mua nhiều hơn, giá cao hơn', accent: M }, right: { at: 76, icon: 'lock', title: 'SIẾT TÍN DỤNG', sub: 'Khó vay, chủ đầu tư thiếu vốn', accent: R_ }, mid: 'vs', midAt: 76, foot: 'Tín dụng tác động cả cung lẫn cầu', footAt: 77 }, { mood: 'think' }),
  S(78, 79, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 78, text: 'Lãi suất: vai trò rất lớn', size: 46, max: 28 }, { at: 79, text: 'Quay lại chị Mai', size: 54, fill: G_, max: 22 }] }, { mood: 'think' }),
  S(80, 82, 'list5', { items: [
    { at: 80, icon: 'bank', col: B, text: 'Lãi 8%: 16,7 tr/tháng' }, { at: 81, icon: 'check', col: M, text: 'Lãi 6%: 14,3 tr/tháng' }, { at: 82, icon: 'cross', col: R_, text: 'Lãi 9%: 18 tr/tháng' }] }, { mood: 'think', tag: 'VAY 2 TỶ · 20 NĂM' }),
  S(83, 84, 'card', { kicker: 'LIÊN HỆ TẬP LÃI SUẤT', title: 'Lãi thấp, giá có thể lên', max: 28, size: 48, accent: M, bullets: [
    { at: 83, text: 'Nhiều người đủ sức vay hơn', icon: 'person', col: M },
    { at: 84, text: 'Cơ chế như tập lãi suất', icon: 'bank', col: B }] }, { mood: 'neutral' }),

  // ===== PHẦN 6 · Giá nhà và thu nhập =====
  S(85, 87, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 85, text: 'Giá nhà so với thu nhập?', size: 50, max: 24 }, { at: 86, text: 'Bằng bao nhiêu năm thu nhập', size: 42, fill: G_, max: 30 }, { at: 87, text: 'Mỗi nguồn tính một kiểu', size: 42, fill: R_, max: 26 }] }, { mood: 'think' }),
  S(88, 90, 'compare', { left: { at: 88, icon: 'house', title: 'HÀ NỘI, TP.HCM', sub: 'Căn hộ trung bình: hơn 20 năm thu nhập', accent: B }, right: { at: 90, icon: 'cross', title: 'TP.HCM', sub: 'Thậm chí còn cao hơn', accent: R_ }, foot: 'Ước tính của một số tổ chức', footAt: 89 }, { mood: 'serious' }),
  S(91, 92, 'card', { kicker: 'LƯU Ý', title: 'Chỉ là ước tính quy mô', max: 26, size: 50, accent: G_, bullets: [
    { at: 91, text: 'Các nguồn dao động khá nhiều', icon: 'scale', col: B },
    { at: 92, text: 'Không phải con số chính xác', icon: 'cross', col: R_ }] }, { mood: 'serious' }),
  S(93, 94, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 93, text: 'Mọi ước tính cùng hướng', size: 46, max: 26 }, { at: 94, text: 'Giá nhà xa thu nhập', size: 48, fill: R_, max: 28 }] }, { mood: 'serious' }),
  S(95, 95, 'qbig', { icon: 'q', col: G_, lines: [{ at: 95, text: 'Vì sao có khoảng cách?', size: 50, max: 24 }] }, { mood: 'think' }),
  S(96, 98, 'compare', { left: { at: 96, icon: 'house', title: 'GIÁ NHÀ', sub: 'Đất, vị trí, kỳ vọng thị trường', accent: R_ }, right: { at: 97, icon: 'person', title: 'THU NHẬP', sub: 'Năng suất lao động, tiền lương', accent: M }, mid: 'vs', midAt: 97, foot: 'Không tăng cùng tốc độ', footAt: 98 }, { mood: 'think' }),
  S(99, 99, 'qbig', { icon: 'person', col: M, lines: [{ at: 99, text: 'Quay lại chị Mai', size: 56, max: 22 }] }, { mood: 'neutral' }),
  S(100, 102, 'compare', { left: { at: 100, icon: 'house', title: 'GIÁ 3 TỶ', sub: 'Vay 2 tỷ: 16,7 tr/tháng', accent: B }, right: { at: 101, icon: 'house', title: 'GIÁ 3,3 TỶ', sub: 'Vay 2,3 tỷ: 19,2 tr/tháng', accent: R_ }, mid: '→', midAt: 101, foot: 'Giá +10%: trả thêm 2,5 tr', footAt: 100 }, { mood: 'worried' }),
  S(103, 103, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 103, text: 'Giá nhanh hơn thu nhập', size: 46, max: 26 }, { at: 103, text: 'Khoảng cách rộng thêm', size: 48, fill: R_, max: 24 }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Kỳ vọng, đầu cơ, nhà ở xã hội =====
  S(104, 107, 'flow', { title: 'KỲ VỌNG TỰ THỰC HIỆN', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'person', label: 'Tin giá tăng', at: 105, col: B }, { id: 'b', x: 880, y: 300, icon: 'bag', label: 'Mua sớm', at: 105, col: G_ },
    { id: 'c', x: 540, y: 680, icon: 'house', label: 'Giá tăng thật', at: 106, col: R_ }],
    edges: [{ from: 'a', to: 'b', at: 105, label: 'sợ lỡ' }, { from: 'b', to: 'c', at: 106, label: 'đẩy giá' }, { from: 'c', to: 'a', at: 107, label: 'củng cố', dash: true, col: R_ }],
    badge: { at: 104, text: 'Yếu tố khó đo hơn', col: G_ } }, { mood: 'think' }),
  S(108, 110, 'compare', { left: { at: 108, icon: 'balloon', title: 'ĐẦU CƠ', sub: 'Có thể đẩy giá lên thêm', accent: R_ }, right: { at: 110, icon: 'person', title: 'NGƯỜI MUA', sub: 'Phần lớn là gia đình cần ở', accent: M }, foot: 'Không chỉ do đầu cơ', footAt: 109 }, { mood: 'neutral' }),
  S(111, 115, 'card', { kicker: 'NHÀ Ở XÃ HỘI · 2023', title: 'Ít nhất 1 triệu căn hộ', max: 22, size: 58, accent: M, bullets: [
    { at: 113, text: 'Cho người thu nhập thấp, KCN', icon: 'person', col: M },
    { at: 114, text: 'Giai đoạn 2021 đến 2030', icon: 'doc', col: B },
    { at: 115, text: 'Tăng cung, giá hợp thu nhập', icon: 'house', col: G_ }] }, { mood: 'happy' }),
  S(116, 116, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 116, text: 'Không hề đơn giản', size: 52, max: 24 }] }, { mood: 'serious' }),
  S(117, 118, 'list5', { items: [
    { at: 117, icon: 'house', col: G_, text: 'Quỹ đất' }, { at: 117, icon: 'coin', col: B, text: 'Vốn' }, { at: 117, icon: 'doc', col: V, text: 'Quy định đối tượng mua' }, { at: 118, icon: 'gov', col: M, text: 'Nhiều bên phối hợp' }] }, { mood: 'serious', tag: 'CẦN GÌ?' }),
  S(119, 120, 'card', { kicker: 'CÔNG CỤ KHÁC', title: 'Các hướng cân nhắc', max: 22, size: 60, accent: B, bullets: [
    { at: 119, text: 'Đẩy nhanh thủ tục dự án', icon: 'doc', col: B },
    { at: 120, text: 'Hoàn thiện dữ liệu thị trường', icon: 'globe', col: M },
    { at: 120, text: 'Điều chỉnh tín dụng BĐS', icon: 'bank', col: G_ }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Ai được, ai mất =====
  S(121, 122, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 121, text: 'Nhìn công bằng hơn', size: 52, max: 24 }, { at: 122, text: 'Giá cao không xấu với ai', size: 44, fill: G_, max: 26 }] }, { mood: 'neutral' }),
  S(123, 126, 'list5', { items: [
    { at: 123, icon: 'house', col: G_, text: 'Chủ nhà: tài sản tăng' }, { at: 124, icon: 'factory', col: B, text: 'Chủ đầu tư, xây dựng' },
    { at: 125, icon: 'bag', col: M, text: 'Vật liệu, nội thất' }, { at: 126, icon: 'gov', col: V, text: 'Ngân sách: thu từ đất' }] }, { mood: 'happy', tag: 'AI ĐƯỢC?' }),
  S(127, 129, 'card', { kicker: 'NGƯỜI CHƯA CÓ NHÀ', title: 'Gánh nặng với người trẻ', max: 28, size: 48, accent: R_, bullets: [
    { at: 128, text: 'Để dành lâu hơn, vay nhiều hơn', icon: 'coin', col: G_ },
    { at: 128, text: 'Phần lớn thu nhập để trả nợ', icon: 'doc', col: R_ },
    { at: 129, text: 'Ảnh hưởng chi tiêu, gia đình', icon: 'person', col: B }] }, { mood: 'worried' }),
  S(130, 132, 'flow', { title: 'RỦI RO VĨ MÔ', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'house', label: 'Giá nhà giảm', at: 131, col: R_ }, { id: 'b', x: 880, y: 300, icon: 'person', label: 'Khó trả nợ', at: 131, col: G_ },
    { id: 'c', x: 880, y: 660, icon: 'bank', label: 'Ngân hàng', at: 131, col: B }, { id: 'd', x: 200, y: 660, icon: 'gov', label: 'NHNN', at: 132, col: M }],
    edges: [{ from: 'a', to: 'b', at: 131 }, { from: 'b', to: 'c', at: 131 }, { from: 'd', to: 'c', at: 132, label: 'theo dõi', dash: true, col: M }],
    badge: { at: 130, text: 'Rủi ro từ tín dụng BĐS', col: R_ } }, { mood: 'serious' }),
  S(133, 134, 'compare', { left: { at: 134, icon: 'house', title: 'THÀNH PHỐ LỚN', sub: 'Giá cao', accent: R_ }, right: { at: 134, icon: 'house', title: 'NHIỀU TỈNH', sub: 'Giá thấp hơn nhiều', accent: M }, mid: 'vs', midAt: 134, foot: 'Giá tăng không đều mọi nơi', footAt: 133 }, { mood: 'neutral' }),
  S(135, 137, 'card', { kicker: 'GIÁ NHÀ "ĐÚNG"?', title: 'Phụ thuộc nhiều thứ', max: 28, size: 54, accent: G_, bullets: [
    { at: 136, text: 'Vị trí và chất lượng', icon: 'house', col: B },
    { at: 136, text: 'Khả năng chi trả người mua', icon: 'person', col: M },
    { at: 137, text: 'Chính sách: ổn định, tiếp cận', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),

  // ===== PHẦN 9 · Tổng kết =====
  S(138, 139, 'qbig', { icon: 'house', col: G_, lines: [{ at: 138, text: 'Tóm tắt lại', size: 50, max: 22 }, { at: 139, text: 'Giá nhà do nhiều lớp tạo ra', size: 44, fill: G_, max: 30 }] }, { mood: 'happy' }),
  S(140, 141, 'list5', { items: [
    { at: 140, icon: 'house', col: G_, text: 'Đất đai và thủ tục' }, { at: 140, icon: 'factory', col: B, text: 'Xây dựng, tài chính' },
    { at: 141, icon: 'person', col: M, text: 'Cung cầu thành phố lớn' }, { at: 141, icon: 'bank', col: R_, text: 'Tín dụng và lãi suất' }, { at: 141, icon: 'balloon', col: V, text: 'Kỳ vọng thị trường' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(142, 145, 'card', { kicker: 'BỐN ĐIỀU CẦN NHỚ', title: 'Cầu, cung, vay, thu nhập', max: 28, size: 46, accent: B, bullets: [
    { at: 142, text: 'Cầu tăng: đô thị hóa', icon: 'person', col: M },
    { at: 143, text: 'Cung hạn chế: đất, thủ tục', icon: 'house', col: G_ },
    { at: 144, text: 'Tín dụng: sức mua và rủi ro', icon: 'bank', col: B },
    { at: 145, text: 'Giá xa thu nhập: khó mua hơn', icon: 'scale', col: R_ }] }, { mood: 'neutral' }),
  S(146, 148, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 146, text: 'Giảm giá nhanh có đánh đổi', size: 42, max: 30 }, { at: 147, text: 'Hiểu bức tranh, tự quyết định', size: 40, fill: G_, max: 30 }, { at: 148, text: 'Không phải lời khuyên', size: 46, fill: R_, max: 28 }] }, { mood: 'serious' }),
  S(149, 150, 'qbig', { icon: 'house', col: B, lines: [{ at: 149, text: 'Nhà ở chỉ là một phần', size: 48, max: 24 }, { at: 150, text: 'Thu nhập đến từ nền kinh tế', size: 42, fill: G_, max: 30 }] }, { mood: 'think' }),
  S(151, 154, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 151, text: 'Việt Nam kiếm tiền từ đâu?', size: 46, fill: G_, max: 28 }, { at: 152, text: 'Xuất khẩu, tiêu dùng, đầu tư', size: 40, max: 32 }, { at: 153, text: 'Video tiếp theo', size: 50, fill: M, max: 24 }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(155, 156, 'cta', { next: 'Việt Nam kiếm tiền từ đâu?', nextAt: 155, likeAt: 155, subAt: 156, bellAt: 156 }, { mood: 'happy' }),
  S(157, 158, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: SER, epAt: 157 }, { mood: 'happy' }),
];
