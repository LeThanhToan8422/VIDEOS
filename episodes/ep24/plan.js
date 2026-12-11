// Scene plan for episode 24 = video 34 (Trung Quốc đang đối mặt với những vấn đề kinh tế nào?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '24', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'borrower', label: 'ANH LÝ', col: '#e8833a' }, R: { cast: 'governor', label: 'CHUYÊN GIA', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Căn hộ của anh Lý (1-13) =====
  S(1, 5, 'card', { kicker: 'TÌNH HUỐNG GIẢ ĐỊNH', title: 'Anh Lý, 38 tuổi', max: 20, size: 66, accent: B, bullets: [{ at: 2, text: 'Làm việc ở thành phố lớn', icon: 'person', col: B }, { at: 3, text: 'Mua căn hộ từ trên giấy', icon: 'house', col: G_ }, { at: 4, text: 'Nhà là nơi giữ tài sản', icon: 'shield', col: M }] }, { mood: 'neutral', tag: 'GIẢ ĐỊNH' }),
  S(6, 9, 'compare', { left: { at: 6, icon: 'house', title: 'NỖI LO 1', sub: 'Giá nhà không còn tăng', accent: R_ }, right: { at: 8, icon: 'coin', title: 'NỖI LO 2', sub: 'Chi tiêu dè dặt hơn', accent: G_ }, mid: '+', midAt: 8, foot: 'Ví dụ giả định, vấn đề có thật', footAt: 9 }, { mood: 'worried', tag: 'GIẢ ĐỊNH' }),
  S(10, 11, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 10, text: 'Năm 2025: GDP tăng 5,0%', size: 50, max: 30 }, { at: 11, text: 'Con số nhiều nước mơ ước', size: 40, fill: M, max: 30 }] }, { mood: 'think' }),
  S(12, 13, 'list5', { items: [{ at: 12, icon: 'house', col: R_, text: 'Bất động sản' }, { at: 12, icon: 'coin', col: G_, text: 'Tiêu dùng' }, { at: 12, icon: 'person', col: B, text: 'Dân số' }, { at: 12, icon: 'doc', col: V, text: 'Nợ' }, { at: 12, icon: 'factory', col: M, text: 'Mô hình tăng trưởng' }] }, { mood: 'serious', tag: 'NĂM BÀI TOÁN' }),

  // ===== PHẦN 2 · Bất động sản (14-30) =====
  S(14, 16, 'qbig', { icon: 'house', col: R_, lines: [{ at: 14, text: 'Vấn đề 1: Bất động sản', size: 50, max: 30 }, { at: 15, text: 'Xây nhà kéo cả chuỗi việc làm', size: 40, fill: G_, max: 30 }] }, { mood: 'neutral' }),
  S(17, 19, 'compare', { left: { at: 17, icon: 'house', title: 'NĂM 2020', sub: 'Đầu tư nhà ở 12,3% GDP', accent: G_ }, right: { at: 18, icon: 'house', title: 'NĂM 2025', sub: 'Đầu tư nhà ở 6,1% GDP', accent: R_ }, mid: '→', midAt: 18, foot: 'Giảm còn khoảng một nửa (IMF)', footAt: 19 }, { mood: 'shock', tag: 'IMF' }),
  S(20, 23, 'card', { kicker: 'SỐ LIỆU CHÍNH THỨC 2025', title: 'Thị trường nhà', max: 20, size: 70, accent: R_, bullets: [{ at: 21, text: 'Đầu tư nhà đất giảm 17,2%', icon: 'cross', col: R_ }, { at: 22, text: 'Nhà bán ra giảm 8,7%', icon: 'house', col: G_ }, { at: 23, text: 'Tồn kho ≈ 30 tháng bán', icon: 'doc', col: B }] }, { mood: 'serious' }),
  S(24, 25, 'card', { kicker: 'THÁNG 1/2024', title: 'Evergrande', max: 20, size: 80, accent: R_, bullets: [{ at: 24, text: 'Lệnh thanh lý, Hồng Kông', icon: 'gov', col: G_ }, { at: 25, text: 'Nợ ước tính ≈ 300 tỷ USD', icon: 'coin', col: R_ }] }, { mood: 'shock' }),
  S(26, 29, 'flow', { title: 'VÒNG QUAY NHÀ ĐẤT', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'house', label: 'Giá tăng', at: 27, col: G_ }, { id: 'b', x: 880, y: 300, icon: 'bank', label: 'Vay thêm', at: 28, col: B },
    { id: 'c', x: 880, y: 700, icon: 'factory', label: 'Bán sớm', at: 28, col: V }, { id: 'd', x: 200, y: 700, icon: 'cross', label: 'Mất niềm tin', at: 29, col: R_ }],
    edges: [{ from: 'a', to: 'b', at: 28, label: 'tin lời' }, { from: 'b', to: 'c', at: 28 }, { from: 'c', to: 'd', at: 29, label: 'đổi chiều' }],
    badge: { at: 29, text: 'Niềm tin đổi, vòng đứt', col: R_ } }, { mood: 'think' }),
  S(30, 30, 'qbig', { icon: 'house', col: G_, lines: [{ at: 30, text: 'Căn hộ mua trên giấy', size: 48, max: 30 }, { at: 30, text: 'Thị trường kém chắc chắn', size: 42, fill: R_, max: 30 }] }, { mood: 'worried' }),

  // ===== PHẦN 3 · Nhà đất kéo theo (31-50) =====
  S(31, 32, 'qbig', { icon: 'house', col: G_, lines: [{ at: 31, text: 'Không chỉ chuyện người mua nhà', size: 44, max: 30 }, { at: 32, text: 'Nó lan sang nhiều nơi', size: 46, fill: R_, max: 30 }] }, { mood: 'think' }),
  S(33, 35, 'card', { kicker: 'LAN TỎA 1', title: 'Tài sản hộ gia đình', max: 20, size: 58, accent: B, bullets: [{ at: 34, text: 'Tài sản chủ yếu là nhà', icon: 'house', col: B }, { at: 35, text: 'Giá giảm, thấy mình nghèo', icon: 'cross', col: R_ }] }, { mood: 'neutral', tag: 'THEO ƯỚC TÍNH' }),
  S(36, 37, 'card', { kicker: 'LAN TỎA 2', title: 'Tâm lý chi tiêu', max: 20, size: 64, accent: G_, bullets: [{ at: 37, text: 'Mất giá thì thắt chi tiêu', icon: 'lock', col: G_ }] }, { mood: 'worried' }),
  S(38, 41, 'compare', { left: { at: 39, icon: 'house', title: 'NHÀ GIẢM 10%', sub: 'Cấp tỉnh (IMF)', accent: R_ }, right: { at: 40, icon: 'coin', title: 'LẠM PHÁT', sub: 'Thấp hơn ~0,7 điểm', accent: B }, mid: '→', midAt: 40, foot: 'LAN TỎA 3: mặt bằng giá', footAt: 38 }, { mood: 'think', tag: 'IMF' }),
  S(42, 44, 'card', { kicker: 'LAN TỎA 4 · ĐỊA PHƯƠNG', title: 'Chính quyền', max: 20, size: 76, accent: V, bullets: [{ at: 42, text: 'Dựa vào cấp đất để đầu tư', icon: 'gov', col: V }, { at: 43, text: 'Thị trường chậm, thu yếu', icon: 'cross', col: R_ }, { at: 44, text: 'Chuyện nợ: ở phần sau', icon: 'doc', col: G_ }] }, { mood: 'serious' }),
  S(45, 47, 'card', { kicker: 'ĐÁNH GIÁ CỦA IMF', title: 'Lực cản lớn nhất', max: 20, size: 66, accent: R_, bullets: [{ at: 45, text: 'Lực cản trong nước', icon: 'shield', col: R_ }, { at: 46, text: 'Đã sang năm thứ tư', icon: 'doc', col: G_ }, { at: 47, text: 'Cần chi lớn từ ngân sách', icon: 'coin', col: B }] }, { mood: 'serious', tag: 'IMF' }),
  S(48, 50, 'compare', { left: { at: 48, icon: 'check', title: 'ĐIỀU CHỈNH', sub: 'Không phải sụp đổ', accent: M }, right: { at: 49, icon: 'gov', title: 'HỖ TRỢ', sub: 'Nhiều biện pháp hỗ trợ', accent: B }, mid: '+', midAt: 49, foot: 'Tốc độ, điểm dừng: chưa rõ', footAt: 50 }, { mood: 'think' }),

  // ===== PHẦN 4 · Tiêu dùng (51-69) =====
  S(51, 53, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 51, text: 'Vấn đề 2: Tiêu dùng', size: 50, max: 30 }, { at: 52, text: 'Hơn 1 tỷ người, thị trường khổng lồ', size: 40, fill: M, max: 24 }, { at: 53, text: 'Vậy sao vẫn là điểm yếu?', size: 40, fill: R_, max: 30 }] }, { mood: 'think' }),
  S(54, 55, 'runbar', { title: '100 ĐỒNG GDP, NĂM 2024', at: 54, segs: [{ pct: 0.4, label: 'Hộ chi tiêu', col: G_ }, { pct: 0.6, label: 'Phần còn lại', col: B }] }, { mood: 'neutral', tag: 'NGÂN HÀNG THẾ GIỚI' }),
  S(56, 57, 'compare', { left: { at: 56, icon: 'person', title: 'TRUNG QUỐC', sub: 'Khoảng 40% GDP (2024)', accent: R_ }, right: { at: 56, icon: 'globe', title: 'NHÓM KHÁC', sub: 'Khoảng 48% GDP', accent: B }, mid: 'vs', midAt: 56, foot: 'Cứ 100 đồng, ~40 đồng về hộ', footAt: 57 }, { mood: 'serious', tag: 'PIIE' }),
  S(58, 59, 'compare', { left: { at: 58, icon: 'bag', title: 'BÁN LẺ 2025', sub: 'Tăng 3,7%', accent: G_ }, right: { at: 59, icon: 'factory', title: 'GDP 2025', sub: 'Tăng 5,0%', accent: M }, mid: '<', midAt: 59, foot: 'Tiêu dùng tăng chậm hơn', footAt: 59 }, { mood: 'think' }),
  S(60, 63, 'card', { kicker: 'VÌ SAO DÈ DẶT?', title: 'Tiết kiệm phòng thân', max: 20, size: 56, accent: M, bullets: [{ at: 61, text: 'IMF: nguyên nhân quan trọng', icon: 'doc', col: B }, { at: 62, text: 'Lương hưu, y tế chưa yên tâm', icon: 'shield', col: G_ }, { at: 63, text: 'Lao động nhập cư càng lo', icon: 'person', col: R_ }] }, { mood: 'neutral' }),
  S(64, 67, 'list5', { items: [{ at: 64, icon: 'person', col: B, text: 'Anh Lý (giả định)' }, { at: 65, icon: 'house', col: R_, text: 'Lo giá căn hộ' }, { at: 65, icon: 'shield', col: V, text: 'Lo tuổi già của bố mẹ' }, { at: 65, icon: 'doc', col: G_, text: 'Lo học hành của con' }, { at: 66, icon: 'lock', col: M, text: 'Không mua xe, để dành' }] }, { mood: 'worried', tag: 'GIẢ ĐỊNH' }),
  S(68, 69, 'compare', { left: { at: 68, icon: 'globe', title: 'QUY MÔ', sub: 'Rất lớn (tuyệt đối)', accent: M }, right: { at: 69, icon: 'factory', title: 'SẢN XUẤT', sub: 'Quy mô chưa đủ lớn', accent: R_ }, mid: 'vs', midAt: 69 }, { mood: 'think' }),

  // ===== PHẦN 5 · Giá cả không tăng (70-84) =====
  S(70, 72, 'card', { kicker: 'GIÁ CẢ NĂM 2025', title: 'Giá gần như đứng yên', max: 20, size: 56, accent: B, bullets: [{ at: 71, text: 'Lạm phát bình quân ≈ 0%', icon: 'coin', col: B }, { at: 72, text: 'Giảm phát GDP 2024: -0,4%', icon: 'cross', col: G_ }, { at: 72, text: 'Giảm phát GDP 2025: -0,7%', icon: 'cross', col: R_ }] }, { mood: 'think', tag: 'IMF' }),
  S(73, 74, 'qbig', { icon: 'q', col: G_, lines: [{ at: 73, text: 'Giá không tăng: nghe thì tốt', size: 46, max: 30 }, { at: 74, text: 'Nhưng giảm phát kéo dài đáng lo', size: 42, fill: R_, max: 22 }] }, { mood: 'serious' }),
  S(75, 79, 'flow', { title: 'VÒNG XOÁY GIẢM GIÁ', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'bag', label: 'Giá giảm', at: 75, col: R_ }, { id: 'b', x: 880, y: 300, icon: 'factory', label: 'Lợi nhuận', at: 76, col: G_ },
    { id: 'c', x: 880, y: 700, icon: 'person', label: 'Thu nhập ít', at: 77, col: B }, { id: 'd', x: 200, y: 700, icon: 'coin', label: 'Chi tiêu ít', at: 77, col: V }],
    edges: [{ from: 'a', to: 'b', at: 76, label: 'mỏng đi' }, { from: 'b', to: 'c', at: 77 }, { from: 'c', to: 'd', at: 77, label: 'ít chi' }, { from: 'd', to: 'a', at: 77, dash: true, col: R_ }],
    badge: { at: 78, text: 'Người nợ: gánh nặng hơn', col: R_ } }, { mood: 'worried' }),
  S(80, 82, 'card', { kicker: 'NGUYÊN NHÂN HAY NHẮC', title: 'Cạnh tranh giá', max: 20, size: 70, accent: G_, bullets: [{ at: 80, text: 'Cạnh tranh về giá gay gắt', icon: 'factory', col: G_ }, { at: 81, text: 'Tăng sản lượng, giảm giá', icon: 'bag', col: R_ }, { at: 82, text: 'Nhà nước nói tới hạn chế', icon: 'gov', col: B }] }, { mood: 'neutral' }),
  S(83, 84, 'compare', { left: { at: 83, icon: 'scale', title: 'ÁP LỰC', sub: 'Dịu đi từ từ (IMF)', accent: R_ }, right: { at: 84, icon: 'gov', title: 'KHUYẾN NGHỊ', sub: 'Thêm hỗ trợ chính sách', accent: M }, mid: '→', midAt: 84 }, { mood: 'serious', tag: 'IMF' }),

  // ===== PHẦN 6 · Dân số (85-100) =====
  S(85, 87, 'card', { kicker: 'VẤN ĐỀ 3 · DÂN SỐ', title: '1,405 tỷ người', max: 20, size: 76, accent: R_, bullets: [{ at: 86, text: 'Giảm 3,39 triệu người', icon: 'person', col: R_ }, { at: 87, text: 'Năm thứ tư liên tiếp giảm', icon: 'cross', col: G_ }] }, { mood: 'serious', tag: 'CUỐI 2025' }),
  S(88, 89, 'compare', { left: { at: 88, icon: 'person', title: 'SINH 2024', sub: '9,54 triệu trẻ', accent: B }, right: { at: 88, icon: 'person', title: 'SINH 2025', sub: '7,92 triệu trẻ', accent: R_ }, mid: '→', midAt: 88, foot: 'Tỷ suất sinh thấp nhất từ 1949', footAt: 89 }, { mood: 'shock' }),
  S(90, 91, 'runbar', { title: 'CƠ CẤU DÂN SỐ 2025', at: 90, segs: [{ pct: 0.159, label: '65+ tuổi', col: R_ }, { pct: 0.606, label: '16-59 tuổi', col: M }, { pct: 0.235, label: 'Còn lại', col: B }] }, { mood: 'think' }),
  S(92, 95, 'card', { kicker: 'VÌ SAO ẢNH HƯỞNG?', title: 'Tăng trưởng cần gì', max: 20, size: 60, accent: B, bullets: [{ at: 93, text: 'Nhiều người làm việc hơn', icon: 'person', col: B }, { at: 94, text: 'Hoặc năng suất cao hơn', icon: 'seed', col: M }, { at: 95, text: 'Chi lương hưu, y tế tăng', icon: 'coin', col: R_ }] }, { mood: 'neutral' }),
  S(96, 98, 'compare', { left: { at: 97, icon: 'gov', title: 'TỪ NĂM 2025', sub: 'Nam nghỉ hưu 60 lên 63, trong 15 năm', accent: M }, right: { at: 98, icon: 'q', title: 'CHƯA ĐỦ', sub: 'Chỉ là một phần của lời giải', accent: R_ }, mid: '+', midAt: 98, foot: 'Chính quyền đã có bước đi', footAt: 96 }, { mood: 'think' }),
  S(99, 100, 'list5', { items: [{ at: 99, icon: 'doc', col: G_, text: 'Chi phí nuôi dạy con' }, { at: 99, icon: 'house', col: R_, text: 'Nhà ở' }, { at: 99, icon: 'factory', col: B, text: 'Áp lực công việc' }, { at: 100, icon: 'coin', col: M, text: 'Gắn nhà ở, thu nhập' }] }, { mood: 'think', tag: 'VÌ SAO NGẠI SINH' }),

  // ===== PHẦN 7 · Nợ (101-120) =====
  S(101, 101, 'qbig', { icon: 'doc', col: R_, lines: [{ at: 101, text: 'Vấn đề 4: Nợ', size: 56, max: 30 }, { at: 101, text: 'Số liệu phụ thuộc cách tính', size: 40, fill: G_, max: 30 }] }, { mood: 'serious' }),
  S(102, 104, 'flow', { title: 'NỢ CHÍNH THỨC VÀ NỢ ẨN', nodes: [
    { id: 'g', x: 170, y: 400, icon: 'gov', label: 'Chính phủ', at: 102, col: B }, { id: 'l', x: 540, y: 400, icon: 'bank', label: 'Công ty ĐP', at: 103, col: V }, { id: 'p', x: 910, y: 400, icon: 'house', label: 'Cầu, đường', at: 104, col: G_ }],
    edges: [{ from: 'g', to: 'l', at: 103, label: 'lập ra' }, { from: 'l', to: 'p', at: 104, label: 'vay xây' }],
    badge: { at: 104, text: 'Nhiều khoản nằm ngoài sổ', col: R_ } }, { mood: 'think' }),
  S(105, 107, 'compare', { left: { at: 105, icon: 'gov', title: 'CHÍNH THỨC', sub: 'Chỉ tính sổ sách', accent: B }, right: { at: 106, icon: 'doc', title: 'MỞ RỘNG', sub: 'Khoảng 117% GDP (2024)', accent: R_ }, mid: 'vs', midAt: 106, foot: 'IMF: còn có thể tăng nữa', footAt: 107 }, { mood: 'serious', tag: 'IMF' }),
  S(108, 112, 'timeline', { title: 'NỢ ẨN ĐỊA PHƯƠNG: HAI CON SỐ', items: [{ at: 109, date: 'CÔNG BỐ CHÍNH THỨC', text: 'Khoảng 14,3 nghìn tỷ nhân dân tệ (cuối 2023)', col: B }, { at: 110, date: 'ƯỚC TÍNH KHÁC', text: 'Cỡ 50-60 nghìn tỷ nhân dân tệ', col: R_ }], badge: { at: 112, text: 'Định nghĩa khác, số khác', col: G_ } }, { mood: 'think', tag: 'SỐ LỆCH NHAU' }),
  S(113, 115, 'card', { kicker: 'THÁNG 11/2024', title: 'Hoán đổi nợ', max: 20, size: 80, accent: M, bullets: [{ at: 113, text: 'Khoảng 10 nghìn tỷ nhân dân tệ', icon: 'coin', col: G_ }, { at: 114, text: 'Trái phiếu mới thay nợ ẩn', icon: 'doc', col: B }, { at: 115, text: 'Kéo dài hạn trả, minh bạch', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(116, 118, 'compare', { left: { at: 117, icon: 'check', title: 'MINH BẠCH', sub: 'Giảm áp lực trả nợ trước mắt', accent: M }, right: { at: 118, icon: 'cross', title: 'ĐỔI DẠNG NỢ', sub: 'Chưa tạo thêm thu nhập để trả', accent: R_ }, mid: 'vs', midAt: 118, foot: 'Hai cách nhìn', footAt: 116 }, { mood: 'think', tag: 'HAI CÁCH NHÌN' }),
  S(119, 120, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 119, text: 'Nợ không phải lúc nào cũng xấu', size: 46, max: 30 }, { at: 120, text: 'Rủi ro: công trình kém sinh lời, thu từ đất yếu', size: 38, fill: R_, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 8 · Chuyển đổi mô hình (121-142) =====
  S(121, 123, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 121, text: 'Tăng trưởng bằng cách nào?', size: 50, max: 30 }, { at: 122, text: 'Mô hình quen thuộc: đầu tư và xuất khẩu', size: 40, fill: G_, max: 26 }, { at: 123, text: 'Nhà đất chậm: xuất khẩu làm chỗ dựa', size: 38, fill: M, max: 24 }] }, { mood: 'think' }),
  S(124, 125, 'compare', { left: { at: 124, icon: 'factory', title: 'XUẤT KHẨU', sub: 'Khoảng 3,77 nghìn tỷ USD (2025)', accent: B }, right: { at: 125, icon: 'coin', title: 'THẶNG DƯ', sub: 'Kỷ lục, khoảng 1,2 nghìn tỷ USD', accent: G_ }, mid: '→', midAt: 125, foot: 'Xuất sang Mỹ giảm khoảng 20%', footAt: 125 }, { mood: 'neutral', tag: 'HẢI QUAN 2025' }),
  S(126, 127, 'list5', { items: [{ at: 126, icon: 'globe', col: M, text: 'Châu Phi: tăng 26%' }, { at: 126, icon: 'globe', col: B, text: 'Đông Nam Á: tăng 13%' }, { at: 127, icon: 'check', col: G_, text: 'Mạnh về sản xuất' }, { at: 127, icon: 'cross', col: R_, text: 'Cũng là thách thức' }] }, { mood: 'think', tag: 'HÀNG ĐI ĐÂU' }),
  S(128, 129, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 128, text: 'IMF: dựa nhiều hơn vào tiêu dùng trong nước', size: 40, max: 28 }, { at: 129, text: 'Phụ thuộc xuất khẩu dễ gây căng thẳng thương mại', size: 38, fill: R_, max: 30 }] }, { mood: 'serious', tag: 'IMF' }),
  S(130, 133, 'timeline', { title: 'HƯỚNG ĐI CỦA BẮC KINH', items: [{ at: 130, date: 'KẾ HOẠCH 5 NĂM THỨ 15', text: 'Giai đoạn 2026 đến 2030', col: B }, { at: 132, date: 'TIÊU DÙNG HỘ GIA ĐÌNH', text: 'Nâng tỷ trọng, chưa nêu con số', col: M }, { at: 133, date: 'MỤC TIÊU NĂM 2026', text: 'Tăng trưởng 4,5-5%, thấp hơn', col: G_ }] }, { mood: 'neutral' }),
  S(134, 136, 'card', { kicker: 'DỰ BÁO CỦA IMF', title: 'Tăng trưởng chậm dần', max: 20, size: 58, accent: B, bullets: [{ at: 135, text: 'Năm 2025: khoảng 5,0%', icon: 'coin', col: M }, { at: 135, text: 'Năm 2026: 4,5%', icon: 'coin', col: G_ }, { at: 135, text: 'Năm 2030: khoảng 3,4%', icon: 'coin', col: R_ }, { at: 136, text: 'Dự báo có thể thay đổi', icon: 'q', col: B }] }, { mood: 'think', tag: 'DỰ BÁO' }),
  S(137, 140, 'compare', { left: { at: 137, icon: 'cross', title: 'Ý KIẾN KHÁC', sub: 'Một số nhà phân tích: 2,5-3%', accent: R_ }, right: { at: 139, icon: 'gov', title: 'CHÍNH THỨC', sub: 'Nói đáng tin: 5,0%', accent: B }, mid: 'vs', midAt: 139, foot: 'Chưa thể kiểm chứng trọn vẹn', footAt: 140 }, { mood: 'serious', tag: 'HAI CÁCH NHÌN' }),
  S(141, 142, 'qbig', { icon: 'seed', col: M, lines: [{ at: 141, text: 'Đổi mô hình là việc khó', size: 50, max: 30 }, { at: 142, text: 'Cần tăng thu nhập, củng cố an sinh, tạo yên tâm', size: 38, fill: M, max: 30 }] }, { mood: 'think' }),

  // ===== PHẦN 9 · Điều rút ra (143-165) =====
  S(143, 144, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 143, text: 'Tóm lại bức tranh', size: 50, max: 30 }, { at: 144, text: 'Một chuỗi vấn đề móc nối nhau', size: 40, fill: G_, max: 30 }] }, { mood: 'neutral' }),
  S(145, 149, 'flow', { title: 'CHUỖI VẤN ĐỀ MÓC NỐI', nodes: [
    { id: 'a', x: 200, y: 280, icon: 'house', label: 'Nhà đất yếu', at: 145, col: R_ }, { id: 'b', x: 880, y: 280, icon: 'coin', label: 'Tiêu dùng yếu', at: 146, col: G_ },
    { id: 'c', x: 880, y: 700, icon: 'person', label: 'Dân số già', at: 147, col: V }, { id: 'd', x: 200, y: 700, icon: 'doc', label: 'Nợ địa phương', at: 148, col: B },
    { id: 'e', x: 540, y: 490, icon: 'factory', label: 'Đổi mô hình', at: 149, col: M }],
    edges: [{ from: 'a', to: 'b', at: 146, label: 'kéo theo' }, { from: 'c', to: 'e', at: 149 }, { from: 'd', to: 'e', at: 149 }, { from: 'b', to: 'e', at: 149 }],
    badge: { at: 149, text: 'Chuyển sang tiêu dùng', col: M } }, { mood: 'serious' }),
  S(150, 153, 'compare', { left: { at: 150, icon: 'check', title: 'MẶT MẠNH', sub: 'Tăng ≈ 5%, sản xuất lớn, nhiều công cụ', accent: M }, right: { at: 150, icon: 'cross', title: 'MẶT KHÓ', sub: 'Nhà đất, tiêu dùng, dân số, nợ', accent: R_ }, mid: 'vs', midAt: 150, foot: 'Khó khăn không phải sụp đổ', footAt: 153 }, { mood: 'think', tag: 'CẢ HAI MẶT' }),
  S(154, 156, 'qbig', { icon: 'check', col: G_, lines: [{ at: 154, text: 'Ba điều rút ra', size: 52, max: 30 }, { at: 155, text: '1. Hơn cả con số tăng trưởng', size: 42, fill: M, max: 30 }, { at: 156, text: 'Cùng 5%, anh Lý khác nếu nhà mất giá', size: 38, fill: G_, max: 24 }] }, { mood: 'neutral' }),
  S(157, 158, 'list5', { items: [{ at: 157, icon: 'house', col: R_, text: 'Nhà đất' }, { at: 157, icon: 'coin', col: G_, text: 'Tiêu dùng' }, { at: 158, icon: 'doc', col: B, text: 'Nợ' }, { at: 158, icon: 'person', col: V, text: 'Dân số' }, { at: 158, icon: 'scale', col: M, text: 'Bốn chuyện đan xen' }] }, { mood: 'think', tag: 'ĐIỀU 2' }),
  S(159, 161, 'flow', { title: 'THẾ GIỚI CHỊU ẢNH HƯỞNG', nodes: [
    { id: 'c', x: 180, y: 400, icon: 'factory', label: 'Trung Quốc', at: 159, col: R_ }, { id: 'w', x: 540, y: 400, icon: 'globe', label: 'Thương mại', at: 160, col: B }, { id: 'v', x: 900, y: 400, icon: 'bag', label: 'Việt Nam', at: 160, col: G_ }],
    edges: [{ from: 'c', to: 'w', at: 160, label: 'giá, hàng' }, { from: 'w', to: 'v', at: 160, label: 'cung ứng' }],
    badge: { at: 161, text: 'Tùy từng lĩnh vực cụ thể', col: M } }, { mood: 'think', tag: 'ĐIỀU 3' }),
  S(162, 162, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 162, text: 'Chỉ để hiểu', size: 54, max: 30 }, { at: 162, text: 'Không phải lời khuyên đầu tư', size: 40, fill: G_, max: 30 }] }, { mood: 'serious' }),
  S(163, 165, 'qbig', { icon: 'q', col: G_, lines: [{ at: 163, text: 'Nền kinh tế mạnh có thể tăng chậm kéo dài?', size: 42, max: 27 }, { at: 164, text: 'Nhật Bản thường được nhắc tới', size: 42, fill: G_, max: 30 }, { at: 165, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(166, 167, 'cta', { next: 'Vì sao Nhật Bản tăng trưởng chậm?', nextAt: 166, likeAt: 166, subAt: 167, bellAt: 167 }, { mood: 'happy' }),
  S(168, 169, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 24 · TRUNG QUỐC', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 168 }, { mood: 'happy' }),
];
