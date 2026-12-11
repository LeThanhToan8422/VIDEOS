// Scene plan for episode 20 (10 năm tới kinh tế Việt Nam, finale series 03). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '20', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'borrower', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'governor', label: 'CHUYÊN GIA', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Hai con đường của chị Mai =====
  S(1, 6, 'bars', { title: 'LƯƠNG CHỊ MAI SAU 10 NĂM (GIẢ ĐỊNH)', max: 30e6, bars: [{ at: 1, v: 15e6, label: 'Hôm nay', col: B }, { at: 4, v: 20e6, label: 'Thu nhập thực +3%/năm', col: G_ }, { at: 5, v: 27e6, label: 'Thu nhập thực +6%/năm', col: M }], badge: { at: 6, text: 'Chênh ≈ 7 triệu/tháng', col: R_ } }, { mood: 'think', tag: 'GIẢ ĐỊNH' }),
  S(7, 8, 'qbig', { icon: 'q', col: G_, lines: [{ at: 7, text: 'Vài phần trăm mỗi năm', size: 46, max: 26 }, { at: 8, text: 'Việt Nam đứng trước những con đường nào?', size: 40, fill: G_, max: 24 }] }, { mood: 'think' }),
  S(9, 10, 'compare', { left: { at: 9, icon: 'cross', title: 'KHÔNG PHẢI', sub: 'Dự báo chắc chắn', accent: R_ }, right: { at: 10, icon: 'scale', title: 'KỊCH BẢN', sub: 'Khả năng có thể xảy ra, kèm đánh đổi', accent: M }, mid: 'vs', midAt: 10 }, { mood: 'serious', tag: 'KỊCH BẢN' }),
  S(11, 11, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 20 · 10 NĂM TỚI', series: 'KINH TẾ VIỆT NAM', epAt: 11 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Nhìn lại =====
  S(12, 12, 'qbig', { icon: 'seed', col: G_, lines: [{ at: 12, text: 'Nhìn lại các mảnh ghép', size: 50, max: 22 }] }, { mood: 'neutral' }),
  S(13, 18, 'list5', { items: [{ at: 13, icon: 'house', col: R_, text: 'Vì sao nhà đắt dần' }, { at: 15, icon: 'factory', col: G_, text: 'Kiếm tiền từ đâu' }, { at: 16, icon: 'globe', col: B, text: 'Vì sao FDI chọn ta' }, { at: 17, icon: 'bank', col: M, text: 'Đồng tiền được quản lý' }, { at: 18, icon: 'doc', col: V, text: 'Nợ công' }] }, { mood: 'neutral', tag: 'ĐÃ ĐI QUA' }),
  S(19, 22, 'list5', { items: [{ at: 19, icon: 'coin', col: G_, text: 'Lương tăng vẫn nghèo' }, { at: 21, icon: 'doc', col: B, text: 'Thuế thu và chi' }, { at: 21, icon: 'coin', col: R_, text: 'Tỷ giá và giá hàng' }, { at: 22, icon: 'globe', col: M, text: 'Trung tâm tài chính' }] }, { mood: 'neutral', tag: 'ĐÃ ĐI QUA' }),
  S(23, 25, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 23, text: 'Các chủ đề không tách rời', size: 44, max: 26 }, { at: 24, text: 'Cùng một cỗ máy', size: 56, fill: G_, max: 20 }, { at: 25, text: 'Mười năm nữa, cỗ máy vận hành thế nào?', size: 40, fill: M, max: 26 }] }, { mood: 'think' }),

  // ===== PHẦN 3 · Kịch bản không phải dự báo =====
  S(26, 29, 'card', { kicker: 'BA LOẠI THÔNG TIN', title: 'Mục tiêu', max: 20, size: 80, accent: B, bullets: [{ at: 28, text: 'Điều mong muốn đạt tới', icon: 'check', col: M }, { at: 29, text: 'Cho biết định hướng, không đảm bảo kết quả', icon: 'cross', col: R_ }] }, { mood: 'neutral' }),
  S(30, 32, 'card', { kicker: 'LOẠI THỨ HAI', title: 'Dự phóng', max: 20, size: 80, accent: G_, bullets: [{ at: 31, text: 'Tính từ giả định: sinh, tử, tăng trưởng', icon: 'doc', col: B }, { at: 32, text: 'Giả định đổi thì kết quả đổi', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),
  S(33, 35, 'card', { kicker: 'LOẠI THỨ BA', title: 'Kịch bản', max: 20, size: 80, accent: M, bullets: [{ at: 34, text: 'Nếu điều này xảy ra, hệ quả có thể là gì', icon: 'q', col: M }, { at: 35, text: 'Giúp hiểu các lựa chọn, không chọn thay', icon: 'balloon', col: G_ }] }, { mood: 'serious' }),
  S(36, 39, 'card', { kicker: 'VÍ DỤ MỤC TIÊU', title: 'Đại hội 14 của Đảng', max: 20, size: 60, accent: R_, bullets: [{ at: 37, text: 'Công bố tháng 1/2026', icon: 'gov', col: G_ }, { at: 38, text: 'GDP bình quân từ 10%/năm, 2026–2030', icon: 'coin', col: M }, { at: 39, text: 'GDP/người khoảng 8.500 USD năm 2030', icon: 'globe', col: B }] }, { mood: 'serious' }),
  S(40, 41, 'compare', { left: { at: 40, icon: 'person', title: 'NĂM 2025', sub: 'Hơn 5.000 USD/người', accent: B }, right: { at: 41, icon: 'gov', title: 'MỤC TIÊU 2030', sub: 'Khoảng 8.500 USD/người', accent: R_ }, mid: '→', midAt: 41, foot: 'Cần tăng khoảng 11%/năm tính bằng USD', footAt: 41 }, { mood: 'shock' }),
  S(42, 43, 'qbig', { icon: 'q', col: G_, lines: [{ at: 42, text: 'Đó là mục tiêu cao', size: 50, fill: R_, max: 22 }, { at: 43, text: 'Mục tiêu, dự phóng, hay kịch bản?', size: 44, fill: G_, max: 22 }] }, { mood: 'think' }),

  // ===== PHẦN 4 · Con số 6% và đích 2045 =====
  S(44, 47, 'card', { kicker: 'TẦM NHÌN 2045', title: 'Nước thu nhập cao', max: 20, size: 66, accent: G_, bullets: [{ at: 45, text: 'Ngân hàng Thế giới, tháng 11/2024', icon: 'globe', col: B }, { at: 46, text: 'GDP/người cần tăng khoảng 6%/năm, 20 năm', icon: 'coin', col: M }, { at: 47, text: 'Số này nghĩa là gì?', icon: 'q', col: G_ }] }, { mood: 'neutral' }),
  S(48, 53, 'timeline', { title: 'SAU 20 NĂM, THU NHẬP GẤP MẤY LẦN?', items: [{ at: 48, date: 'TĂNG 6%/NĂM', text: 'Gấp đôi sau ~12 năm, hơn 3 lần sau 20 năm', col: M }, { at: 52, date: 'TĂNG 4%/NĂM', text: 'Sau 20 năm: gấp khoảng 2,2 lần', col: R_ }, { at: 53, date: 'TĂNG 5%/NĂM', text: 'Sau 20 năm: gấp khoảng 2,7 lần', col: G_ }] }, { mood: 'think' }),
  S(54, 55, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 54, text: 'Chênh vài phần trăm mỗi năm', size: 46, max: 15 }, { at: 55, text: 'Cộng dồn thành bài toán lãi kép', size: 44, fill: G_, max: 16 }] }, { mood: 'think' }),
  S(56, 57, 'card', { kicker: 'MƯỜI NĂM TỚI', title: 'Năm kịch bản', max: 20, size: 76, accent: M, bullets: [{ at: 56, text: 'Công nghiệp · Công nghệ', icon: 'factory', col: G_ }, { at: 57, text: 'Dân số già hóa', icon: 'person', col: R_ }, { at: 57, text: 'Tiêu dùng · Năng suất', icon: 'seed', col: M }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),

  // ===== PHẦN 5 · Kịch bản công nghiệp =====
  S(58, 61, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 58, text: 'KỊCH BẢN 1: CÔNG NGHIỆP', size: 44, fill: G_, max: 24 }, { at: 59, text: 'Xuất khẩu: khoảng 1/2 GDP', size: 44, max: 26 }, { at: 60, text: 'Cứ 2 việc làm, 1 nhờ xuất khẩu', size: 42, fill: B, max: 16 }, { at: 61, text: 'Khu vực FDI đóng vai trò lớn', size: 40, fill: M, max: 17 }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(62, 66, 'card', { kicker: 'KỊCH BẢN · HƯỚNG 1', title: 'Giữ mô hình cũ', max: 20, size: 64, accent: B, bullets: [{ at: 63, text: 'Nhà máy, gia công, lắp ráp', icon: 'factory', col: B }, { at: 64, text: 'Đã chứng minh, nhiều việc làm', icon: 'check', col: M }, { at: 66, text: 'WB: công thức cũ chưa đủ lên thu nhập cao', icon: 'cross', col: R_ }] }, { mood: 'serious', tag: 'KỊCH BẢN' }),
  S(67, 72, 'card', { kicker: 'KỊCH BẢN · HƯỚNG 2', title: 'Nâng cấp', max: 20, size: 70, accent: M, bullets: [{ at: 67, text: 'Sản xuất cần kỹ năng, công nghệ cao hơn', icon: 'seed', col: M }, { at: 68, text: 'Doanh nghiệp trong nước nối sâu chuỗi cung ứng', icon: 'globe', col: B }, { at: 70, text: 'Lao động kỹ năng cao (WB 2024)', icon: 'person', col: G_ }, { at: 72, text: 'Mục tiêu 2030: công nghiệp hiện đại', icon: 'gov', col: V }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(73, 76, 'compare', { left: { at: 73, icon: 'coin', title: 'NÂNG CẤP', sub: 'Cần đầu tư lớn và thời gian', accent: M }, right: { at: 75, icon: 'shield', title: 'RỦI RO', sub: 'Phụ thuộc cầu bên ngoài', accent: R_ }, mid: 'vs', midAt: 75, foot: 'Không con đường nào hết rủi ro', footAt: 76 }, { mood: 'serious', tag: 'ĐÁNH ĐỔI' }),

  // ===== PHẦN 6 · Kịch bản công nghệ =====
  S(77, 79, 'card', { kicker: 'KỊCH BẢN 2', title: 'Công nghệ', max: 20, size: 80, accent: B, bullets: [{ at: 78, text: 'Tháng 12/2024: Nghị quyết 57', icon: 'doc', col: G_ }, { at: 79, text: 'Đột phá khoa học, công nghệ, chuyển đổi số', icon: 'phone', col: B }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(80, 83, 'compare', { left: { at: 80, icon: 'phone', title: 'MỤC TIÊU 2030', sub: 'Chi R&D 2% GDP · kinh tế số ≥ 30% GDP', accent: B }, right: { at: 83, icon: 'globe', title: 'TẦM NHÌN 2045', sub: 'Kinh tế số tối thiểu 50% GDP', accent: M }, mid: '→', midAt: 83, foot: 'Đại hội 14 cũng nhắc số 30% GDP', footAt: 82 }, { mood: 'neutral' }),
  S(84, 88, 'compare', { left: { at: 84, icon: 'check', title: 'THUẬN LỢI', sub: 'R&D tăng, ứng dụng rộng, nhiều việc kỹ năng cao', accent: M }, right: { at: 87, icon: 'cross', title: 'CHẬM HƠN', sub: 'Ngân sách, nhân lực chưa theo kịp', accent: R_ }, mid: 'vs', midAt: 87, foot: 'Hai kịch bản công nghệ', footAt: 84 }, { mood: 'think', tag: 'KỊCH BẢN' }),
  S(89, 90, 'qbig', { icon: 'seed', col: R_, lines: [{ at: 89, text: 'Nghiên cứu có rủi ro và độ trễ', size: 44, max: 16 }, { at: 90, text: 'Đầu tư hôm nay, kết quả sau nhiều năm', size: 40, fill: G_, max: 16 }] }, { mood: 'serious', tag: 'ĐÁNH ĐỔI' }),
  S(91, 93, 'card', { kicker: 'VỚI NGƯỜI LAO ĐỘNG', title: 'Công việc thay đổi', max: 20, size: 56, accent: V, bullets: [{ at: 92, text: 'Nghề cũ thu hẹp, nghề mới xuất hiện', icon: 'person', col: V }, { at: 93, text: 'Kỹ năng học thêm quan trọng không kém', icon: 'check', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 7 · Dân số già hóa =====
  S(94, 96, 'card', { kicker: 'KỊCH BẢN 3', title: 'Dân số già hóa', max: 20, size: 70, accent: R_, bullets: [{ at: 95, text: 'Dự phóng từ điều tra giữa kỳ 2024', icon: 'doc', col: B }, { at: 96, text: 'Dân số 2024: khoảng 101,3 triệu người', icon: 'person', col: G_ }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(97, 99, 'compare', { left: { at: 98, icon: 'person', title: 'NĂM 2024', sub: 'Từ 60 tuổi: ≈ 14,2 triệu', accent: B }, right: { at: 99, icon: 'person', title: 'NĂM 2034', sub: 'Từ 60 tuổi: ≈ 20,9 triệu', accent: R_ }, mid: '→', midAt: 99, foot: 'Phương án trung bình · +6,7 triệu', footAt: 97 }, { mood: 'serious', tag: 'DỰ PHÓNG' }),
  S(100, 106, 'timeline', { title: 'CÁC MỐC DÂN SỐ (DỰ PHÓNG)', items: [{ at: 100, date: 'KHOẢNG 2034', text: 'Bắt đầu dân số già: 65 tuổi trở lên ≈ 14%', col: R_ }, { at: 102, date: 'KHOẢNG 2036', text: 'Kết thúc thời kỳ dân số vàng', col: G_ }, { at: 105, date: '2019 → 2039', text: 'WB: tỷ lệ phụ thuộc người cao tuổi 0,11 → 0,22', col: B }], badge: { at: 106, text: 'Giả định đổi, kết quả đổi', col: M } }, { mood: 'think', tag: 'DỰ PHÓNG' }),
  S(107, 108, 'qbig', { icon: 'person', col: R_, lines: [{ at: 107, text: 'Điều này nghĩa là gì?', size: 48, max: 22 }, { at: 108, text: 'Ít người trẻ gánh mỗi người cao tuổi', size: 42, fill: R_, max: 22 }] }, { mood: 'serious' }),
  S(109, 112, 'list5', { items: [{ at: 109, icon: 'check', col: M, text: 'Không chỉ là tin xấu' }, { at: 110, icon: 'person', col: B, text: 'Làm việc lâu hơn nếu muốn' }, { at: 111, icon: 'seed', col: G_, text: 'Nâng kỹ năng mỗi người' }, { at: 112, icon: 'shield', col: V, text: 'Phát triển dịch vụ chăm sóc' }] }, { mood: 'neutral', tag: 'ĐỀ XUẤT' }),
  S(113, 113, 'qbig', { icon: 'house', col: G_, lines: [{ at: 113, text: 'Không chỉ là chuyện GDP', size: 48, max: 15 }, { at: 113, text: 'Còn là gia đình và an sinh', size: 44, fill: G_, max: 16 }] }, { mood: 'think' }),

  // ===== PHẦN 8 · Tiêu dùng và năng suất =====
  S(114, 117, 'card', { kicker: 'KỊCH BẢN 4', title: 'Tiêu dùng', max: 20, size: 80, accent: G_, bullets: [{ at: 115, text: 'Trung lưu dự kiến mở rộng', icon: 'person', col: G_ }, { at: 116, text: 'Euromonitor 2019 · World Data Lab 2021', icon: 'doc', col: B }, { at: 117, text: 'Mỗi nơi định nghĩa một kiểu, số liệu khá cũ', icon: 'cross', col: R_ }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(118, 120, 'compare', { left: { at: 118, icon: 'check', title: 'THU NHẬP ĐỀU', sub: 'Nhu cầu trong nước làm chỗ dựa', accent: M }, right: { at: 119, icon: 'house', title: 'GIÁ TĂNG NHANH', sub: 'Nhà, y tế, giáo dục tăng nhanh hơn lương', accent: R_ }, mid: 'vs', midAt: 119 }, { mood: 'think', tag: 'KỊCH BẢN' }),
  S(121, 125, 'card', { kicker: 'KỊCH BẢN 5', title: 'Năng suất', max: 20, size: 80, accent: B, bullets: [{ at: 122, text: 'Một giờ, một đồng vốn tạo ra bao nhiêu giá trị', icon: 'coin', col: G_ }, { at: 123, text: 'Lao động tăng chậm: dựa nhiều hơn vào năng suất', icon: 'person', col: B }, { at: 125, text: 'NQ 57: năng suất đóng góp trên 55% năm 2030', icon: 'doc', col: M }] }, { mood: 'neutral', tag: 'KỊCH BẢN' }),
  S(126, 128, 'compare', { left: { at: 126, icon: 'check', title: 'TĂNG NHANH', sub: 'Tăng trưởng cao mà không cần thêm nhiều vốn, lao động', accent: M }, right: { at: 127, icon: 'cross', title: 'TĂNG CHẬM', sub: 'Khó vượt nhóm thu nhập trung bình', accent: R_ }, mid: 'vs', midAt: 127, foot: 'Nguy cơ các nhà kinh tế hay nhắc', footAt: 128 }, { mood: 'serious', tag: 'KỊCH BẢN' }),

  // ===== PHẦN 9 · Đánh đổi và điều rút ra =====
  S(129, 132, 'flow', { title: 'CÁC KỊCH BẢN ĐAN XEN', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'factory', label: 'Công nghiệp', at: 129, col: G_ }, { id: 'b', x: 880, y: 300, icon: 'person', label: 'Kỹ năng', at: 131, col: B },
    { id: 'c', x: 880, y: 700, icon: 'doc', label: 'Giáo dục', at: 131, col: M }, { id: 'd', x: 200, y: 700, icon: 'coin', label: 'Ngân sách', at: 131, col: V }],
    edges: [{ from: 'a', to: 'b', at: 131, label: 'cần' }, { from: 'b', to: 'c', at: 131, label: 'cần' }, { from: 'c', to: 'd', at: 131, label: 'cần' }, { from: 'd', to: 'a', at: 131, label: 'nuôi', dash: true, col: G_ }],
    badge: { at: 132, text: 'Năng suất giúp bù áp lực', col: M } }, { mood: 'think' }),
  S(133, 136, 'list5', { items: [{ at: 133, icon: 'scale', col: G_, text: 'Mỗi lựa chọn có đánh đổi' }, { at: 134, icon: 'coin', col: B, text: 'Tăng nhanh cần đầu tư lớn' }, { at: 135, icon: 'shield', col: M, text: 'Bảo vệ yếu thế cần nguồn lực' }, { at: 136, icon: 'balloon', col: R_, text: 'Nâng cấp: chấp nhận rủi ro' }] }, { mood: 'serious', tag: 'ĐÁNH ĐỔI' }),
  S(137, 138, 'card', { kicker: 'ĐIỀU 1', title: 'Đọc kèm giả định', max: 20, size: 66, accent: B, bullets: [{ at: 138, text: 'Đó là loại thông tin nào?', icon: 'q', col: G_ }] }, { mood: 'neutral' }),
  S(139, 140, 'compare', { left: { at: 139, icon: 'person', title: '+3%/NĂM', sub: 'Lương tương đương ≈ 20 triệu', accent: R_ }, right: { at: 140, icon: 'person', title: '+6%/NĂM', sub: 'Lương tương đương ≈ 27 triệu', accent: M }, mid: 'vs', midAt: 140, foot: 'Điều 2: chênh vài %, khác biệt lớn', footAt: 139 }, { mood: 'think' }),
  S(141, 144, 'card', { kicker: 'ĐIỀU 3 · TỰ HỎI', title: 'Với mỗi người', max: 20, size: 66, accent: M, bullets: [{ at: 142, text: 'Thu nhập có nhanh hơn giá cả?', icon: 'coin', col: G_ }, { at: 143, text: 'Kỹ năng và kế hoạch tài chính có vững?', icon: 'shield', col: B }, { at: 144, text: 'Không phải khuyên đầu tư', icon: 'lock', col: R_ }] }, { mood: 'serious' }),
  S(145, 146, 'flow', { title: 'KHÔNG ĐỨNG RIÊNG', nodes: [{ id: 'w', x: 180, y: 400, icon: 'globe', label: 'Thế giới', at: 145, col: B }, { id: 'v', x: 540, y: 400, icon: 'factory', label: 'Việt Nam', at: 145, col: G_ }, { id: 'p', x: 900, y: 400, icon: 'coin', label: 'Ví của bạn', at: 146, col: M }], edges: [{ from: 'w', to: 'v', at: 145, label: 'biến động' }, { from: 'v', to: 'p', at: 146, label: 'chạm đến' }] }, { mood: 'think' }),
  S(147, 149, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 147, text: 'Một đồng tiền ai cũng chịu ảnh hưởng', size: 44, max: 22 }, { at: 148, text: 'Vì sao Mỹ có thể in tiền?', size: 44, fill: G_, max: 15 }, { at: 149, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(150, 151, 'cta', { next: 'Vì sao Mỹ có thể in tiền?', nextAt: 150, likeAt: 150, subAt: 151, bellAt: 151 }, { mood: 'happy' }),
  S(152, 153, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 152 }, { mood: 'happy' }),
];
