// Scene plan for episode 17 (Thuế được thu và sử dụng như thế nào?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '17', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'borrower', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'governor', label: 'NHÀ NƯỚC', col: '#d6b24a' } } };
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
  // ===== PHẦN 1 · Một tờ phiếu lương và một hóa đơn =====
  S(1, 2, 'phone', { title: 'PHIẾU LƯƠNG CỦA CHỊ MAI', msgs: [
    { at: 1, who: 'CHỊ MAI', text: 'Nhân viên văn phòng', col: B },
    { at: 2, who: 'PHIẾU LƯƠNG', text: 'Một dòng nhỏ: thuế thu nhập cá nhân', col: G_ }] }, { mood: 'neutral' }),
  S(3, 4, 'compare', { left: { at: 3, icon: 'bag', title: 'GIÁ MÓN ĐỒ', sub: '100.000 đ', accent: B }, right: { at: 4, icon: 'doc', title: 'PHẢI TRẢ', sub: '110.000 đ, có 10.000 đ thuế VAT', accent: R_ }, mid: 'vs', midAt: 4, foot: 'VAT còn gọi là thuế vát', footAt: 4 }, { mood: 'think' }),
  S(5, 8, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 5, text: 'Một ngày, đóng thuế hai lần', size: 44, max: 15 }, { at: 6, text: 'Tiền thuế đi đâu?', size: 50, fill: G_, max: 24 }, { at: 7, text: 'Ai quyết định tiêu nó?', size: 46, fill: B, max: 26 }, { at: 8, text: 'Vì sao thuế là nguồn sống?', size: 42, fill: R_, max: 28 }] }, { mood: 'think' }),
  S(9, 9, 'flow', { title: 'ĐƯỜNG ĐI CỦA ĐỒNG THUẾ', nodes: [
    { id: 'a', x: 180, y: 300, icon: 'person', label: 'Chị Mai', at: 9, col: M }, { id: 'b', x: 540, y: 300, icon: 'factory', label: 'Doanh nghiệp', at: 9, col: B },
    { id: 'c', x: 900, y: 300, icon: 'gov', label: 'Ngân sách', at: 9, col: G_ }, { id: 'd', x: 540, y: 680, icon: 'house', label: 'Cuộc sống', at: 9, col: V }],
    edges: [{ from: 'a', to: 'b', at: 9, label: 'nộp thuế' }, { from: 'b', to: 'c', at: 9, label: 'nộp thuế' }, { from: 'c', to: 'd', at: 9, label: 'chi tiêu', dash: true, col: G_ }] }, { mood: 'neutral' }),
  S(10, 10, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 17 · THUẾ', series: 'KINH TẾ VIỆT NAM', epAt: 10 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Thuế là gì và vì sao phải có thuế? =====
  S(11, 13, 'card', { kicker: 'ĐỊNH NGHĨA ĐƠN GIẢN', title: 'Thuế là gì?', max: 20, size: 80, accent: G_, bullets: [{ at: 12, text: 'Nhà nước thu bắt buộc', icon: 'gov', col: G_ }, { at: 13, text: 'Theo luật, chi chung', icon: 'doc', col: B }] }, { mood: 'neutral' }),
  S(14, 15, 'list5', { items: [{ at: 14, icon: 'house', col: B, text: 'Đường sá, cầu cống' }, { at: 15, icon: 'doc', col: G_, text: 'Trường học' }, { at: 15, icon: 'shield', col: M, text: 'Bệnh viện, an ninh' }, { at: 15, icon: 'person', col: V, text: 'Lương công chức' }] }, { mood: 'neutral', tag: 'NHU CẦU CHUNG' }),
  S(16, 18, 'qbig', { icon: 'house', col: B, lines: [{ at: 16, text: 'Khó để mỗi người tự mua', size: 44, max: 26 }, { at: 17, text: 'Không ai tự xây quốc lộ', size: 44, fill: B, max: 26 }, { at: 18, text: 'Cùng góp tiền theo luật', size: 46, fill: G_, max: 26 }] }, { mood: 'think' }),
  S(19, 21, 'card', { kicker: 'LUẬT NGÂN SÁCH NHÀ NƯỚC', title: 'Một quỹ chung', max: 20, size: 64, accent: G_, bullets: [{ at: 20, text: 'Thuế, phí gom quỹ chung', icon: 'coin', col: G_ }, { at: 21, text: 'Không gắn chi cụ thể', icon: 'lock', col: B }] }, { mood: 'neutral' }),
  S(22, 23, 'flow', { title: 'TIỀN THUẾ XĂNG ĐI ĐÂU?', nodes: [
    { id: 'x', x: 180, y: 400, icon: 'coin', label: 'Thuế xăng', at: 22, col: R_ }, { id: 'q', x: 540, y: 400, icon: 'gov', label: 'Quỹ chung', at: 22, col: G_ }, { id: 'p', x: 900, y: 400, icon: 'house', label: 'Mọi khoản chi', at: 23, col: B }],
    edges: [{ from: 'x', to: 'q', at: 22, label: 'gom lại' }, { from: 'q', to: 'p', at: 23, label: 'phân bổ' }], badge: { at: 23, text: 'Theo dự toán Quốc hội', col: G_ } }, { mood: 'think' }),
  S(24, 25, 'compare', { left: { at: 24, icon: 'coin', title: 'THU', sub: 'Thu như thế nào?', accent: M }, right: { at: 24, icon: 'gov', title: 'CHI', sub: 'Chi như thế nào?', accent: B }, mid: 'vs', midAt: 24, foot: 'Hôm nay đi qua cả hai nửa', footAt: 25 }, { mood: 'happy' }),

  // ===== PHẦN 3 · Thuế trực thu và thuế gián thu =====
  S(26, 29, 'card', { kicker: 'HAI NHÓM LỚN', title: 'Thuế trực thu', max: 20, size: 72, accent: B, bullets: [{ at: 28, text: 'Chịu thuế = nộp thuế', icon: 'person', col: B }, { at: 29, text: 'Thu nhập cá nhân, DN', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(30, 32, 'card', { kicker: 'NHÓM THỨ HAI', title: 'Thuế gián thu', max: 20, size: 72, accent: R_, bullets: [{ at: 31, text: 'DN nộp, người mua gánh', icon: 'bag', col: R_ }, { at: 32, text: 'Ví dụ quen nhất: VAT', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(33, 35, 'compare', { left: { at: 34, icon: 'cross', title: 'TRỰC THU', sub: 'Thấy số tiền bị trừ', accent: B }, right: { at: 35, icon: 'bag', title: 'GIÁN THU', sub: 'Đã nằm sẵn trong giá', accent: R_ }, mid: 'vs', midAt: 35, foot: 'Khác biệt rất quan trọng', footAt: 33 }, { mood: 'think' }),
  S(36, 37, 'qbig', { icon: 'person', col: M, lines: [{ at: 36, text: 'Thu nhập thấp vẫn đóng thuế', size: 44, max: 28 }, { at: 37, text: 'Ai cũng là người đóng thuế', size: 46, fill: M, max: 26 }] }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Thuế thu nhập cá nhân =====
  S(38, 41, 'card', { kicker: 'THUẾ THU NHẬP CÁ NHÂN', title: 'Biểu thuế lũy tiến', max: 22, size: 60, accent: G_, bullets: [{ at: 40, text: 'Thu nhập chia thành nhiều bậc', icon: 'doc', col: B }, { at: 41, text: 'Bậc cao hơn, thuế suất cao hơn', icon: 'coin', col: R_ }] }, { mood: 'neutral' }),
  S(42, 44, 'card', { kicker: 'LUẬT SỐ 109/2025/QH15', title: 'Hiệu lực 1/7/2026', max: 22, size: 56, accent: B, bullets: [{ at: 43, text: 'Hiệu lực từ ngày 1/7/2026', icon: 'doc', col: B }, { at: 44, text: 'Lương, kinh doanh: từ 2026', icon: 'check', col: M }] }, { mood: 'serious' }),
  S(45, 49, 'list5', { items: [{ at: 45, icon: 'coin', col: M, text: 'Đến 10 triệu: 5%' }, { at: 46, icon: 'coin', col: B, text: '10–30 triệu: 10%' }, { at: 47, icon: 'coin', col: G_, text: '30–60 triệu: 20%' }, { at: 48, icon: 'coin', col: V, text: '60–100 triệu: 30%' }, { at: 49, icon: 'coin', col: R_, text: 'Trên 100 triệu: 35%' }] }, { mood: 'serious', tag: 'TRIỆU ĐỒNG/THÁNG' }),
  S(50, 53, 'compare', { left: { at: 51, icon: 'person', title: 'BẢN THÂN', sub: '15,5 triệu/tháng', accent: M }, right: { at: 52, icon: 'person', title: 'PHỤ THUỘC', sub: '6,2 triệu/người/tháng', accent: B }, foot: 'Giảm trừ trước, rồi mới tính thuế', footAt: 50 }, { mood: 'neutral' }),
  S(54, 57, 'card', { kicker: 'VÍ DỤ GIẢ ĐỊNH', title: 'Chị Mai lương 30 triệu', max: 22, size: 56, accent: G_, bullets: [{ at: 56, text: 'Bỏ qua bảo hiểm bắt buộc', icon: 'doc', col: B }, { at: 57, text: '30 − 15,5 = 14,5 triệu', icon: 'coin', col: G_ }] }, { mood: 'think' }),
  S(58, 62, 'card', { kicker: 'BƯỚC HAI', title: 'Chia theo bậc', max: 20, size: 72, accent: B, bullets: [{ at: 59, text: '10 triệu × 5% = 500.000 đ', icon: 'coin', col: M }, { at: 60, text: '4,5 triệu × 10% = 450.000 đ', icon: 'coin', col: B }, { at: 61, text: 'Nộp 950.000 đ/tháng, khoảng 3%', icon: 'check', col: G_ }] }, { mood: 'think' }),
  S(63, 64, 'compare', { left: { at: 63, icon: 'person', title: 'CÓ 1 CON', sub: 'Tính thuế còn 8,3 triệu', accent: B }, right: { at: 64, icon: 'check', title: 'THUẾ CÒN', sub: 'Khoảng 415.000 đ/tháng', accent: M }, mid: '→', midAt: 64 }, { mood: 'happy' }),
  S(65, 67, 'qbig', { icon: 'q', col: R_, lines: [{ at: 65, text: 'Một hiểu lầm phổ biến', size: 46, max: 26 }, { at: 66, text: 'Lên bậc cao: cả lương bị thuế cao?', size: 42, fill: R_, max: 21 }, { at: 67, text: 'Điều này không đúng', size: 50, fill: M, max: 24 }] }, { mood: 'serious' }),
  S(68, 69, 'compare', { left: { at: 68, icon: 'coin', title: 'PHẦN TĂNG', sub: 'Thêm 1 triệu, thuế 10% = 100.000 đ', accent: R_ }, right: { at: 69, icon: 'check', title: 'CHỊ MAI GIỮ', sub: '900.000 đ', accent: M }, mid: '→', midAt: 69, foot: 'Chỉ phần tăng thêm chịu bậc cao', footAt: 68 }, { mood: 'think' }),
  S(70, 72, 'card', { kicker: 'MỤC ĐÍCH', title: 'Biểu thuế lũy tiến', max: 22, size: 60, accent: M, bullets: [{ at: 71, text: 'Cao hơn đóng tỷ lệ lớn hơn', icon: 'scale', col: G_ }, { at: 72, text: 'Thu nhập thấp được bảo vệ', icon: 'shield', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Thuế VAT =====
  S(73, 75, 'card', { kicker: 'THUẾ GIÁ TRỊ GIA TĂNG', title: 'Thuế vát (VAT)', max: 20, size: 70, accent: R_, bullets: [{ at: 74, text: 'Đánh vào giá trị thêm', icon: 'factory', col: B }, { at: 75, text: 'Ví dụ giả định: thuế suất 10%', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(76, 81, 'flow', { title: 'VAT 10% QUA 3 KHÂU', nodes: [
    { id: 'f', x: 180, y: 260, icon: 'seed', label: 'Nông dân', at: 76, col: M }, { id: 'm', x: 540, y: 260, icon: 'factory', label: 'Nhà máy', at: 77, col: B }, { id: 's', x: 900, y: 260, icon: 'bag', label: 'Cửa hàng', at: 79, col: G_ },
    { id: 'g', x: 420, y: 640, icon: 'gov', label: 'Nhà nước', at: 76, col: R_ }],
    edges: [{ from: 'f', to: 'm', at: 77, label: 'bán 100 đ' }, { from: 'm', to: 's', at: 77, label: 'bán 150 đ' }, { from: 'f', to: 'g', at: 76, label: 'nộp 10', col: R_ }, { from: 'm', to: 'g', at: 78, label: 'nộp 5', col: R_ }, { from: 's', to: 'g', at: 79, label: 'nộp 5', col: R_ }],
    badge: { at: 80, text: 'Tổng thu: 10 + 5 + 5 = 20', col: G_ } }, { mood: 'think' }),
  S(82, 84, 'qbig', { icon: 'bag', col: G_, lines: [{ at: 82, text: 'Ai thực sự gánh số thuế?', size: 46, max: 26 }, { at: 83, text: 'Người tiêu dùng', size: 54, fill: R_, max: 20 }, { at: 84, text: 'Doanh nghiệp chỉ thu hộ', size: 44, fill: B, max: 26 }] }, { mood: 'think' }),
  S(85, 89, 'compare', { left: { at: 85, icon: 'bag', title: 'LUẬT VAT', sub: 'Mức phổ thông: 10%', accent: R_ }, right: { at: 86, icon: 'doc', title: 'NQ 204/2025', sub: 'Giảm 2 điểm, còn 8%', accent: M }, mid: 'vs', midAt: 86, foot: 'Từ 1/7/2025 đến hết 31/12/2026', footAt: 89 }, { mood: 'serious', tag: 'VAT 2025-2026' }),
  S(90, 91, 'card', { kicker: 'KHÔNG ĐƯỢC GIẢM', title: 'Một số nhóm', max: 20, size: 72, accent: R_, bullets: [{ at: 90, text: 'Viễn thông, tài chính', icon: 'cross', col: R_ }, { at: 90, text: 'Ngân hàng, chứng khoán', icon: 'bank', col: B }, { at: 90, text: 'Bảo hiểm, bất động sản', icon: 'house', col: M }, { at: 91, text: 'Có thể đổi sau 2026', icon: 'doc', col: G_ }] }, { mood: 'serious' }),

  // ===== PHẦN 6 · Thuế thu nhập doanh nghiệp =====
  S(92, 94, 'card', { kicker: 'LOẠI THUẾ THỨ BA', title: 'Thuế doanh nghiệp', max: 20, size: 66, accent: B, bullets: [{ at: 93, text: 'Đánh vào thu nhập chịu thuế', icon: 'factory', col: B }, { at: 94, text: 'Doanh thu trừ chi phí hợp lý', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(95, 97, 'compare', { left: { at: 96, icon: 'factory', title: 'PHỔ THÔNG', sub: 'Thuế suất 20%', accent: B }, right: { at: 97, icon: 'doc', title: 'MỨC KHÁC', sub: 'DN nhỏ, khai thác tài nguyên', accent: G_ }, foot: 'Luật 67/2025, từ 1/10/2025', footAt: 95 }, { mood: 'serious' }),
  S(98, 102, 'list5', { items: [{ at: 98, icon: 'coin', col: B, text: 'Doanh thu: 1 tỷ đồng' }, { at: 99, icon: 'doc', col: R_, text: 'Chi phí: 800 triệu' }, { at: 100, icon: 'check', col: G_, text: 'Lợi nhuận: 200 triệu' }, { at: 101, icon: 'gov', col: V, text: 'Thuế 20%: 40 triệu' }, { at: 102, icon: 'bank', col: M, text: 'Giữ lại: 160 triệu' }] }, { mood: 'think', tag: 'XƯỞNG MAY · GIẢ ĐỊNH' }),
  S(103, 104, 'qbig', { icon: 'factory', col: B, lines: [{ at: 103, text: 'Vì sao liên quan đến bạn?', size: 46, max: 26 }, { at: 104, text: 'Doanh nghiệp tạo việc làm', size: 46, fill: B, max: 26 }] }, { mood: 'think' }),
  S(105, 107, 'compare', { left: { at: 105, icon: 'cross', title: 'THUẾ QUÁ NẶNG', sub: 'Ngại đầu tư, ngại tuyển dụng', accent: R_ }, right: { at: 106, icon: 'cross', title: 'THUẾ QUÁ NHẸ', sub: 'Thiếu nguồn chi hạ tầng, y tế', accent: G_ }, foot: 'Một sự cân bằng không dễ', footAt: 107 }, { mood: 'serious' }),

  // ===== PHẦN 7 · Tiền thuế đi đâu? =====
  S(108, 111, 'card', { kicker: 'NĂM 2024 · ƯỚC TÍNH', title: 'Hơn 2 triệu tỷ đồng', max: 22, size: 54, accent: G_, bullets: [{ at: 109, text: 'Thông tin từ Bộ Tài chính', icon: 'gov', col: B }, { at: 110, text: 'Tổng thu ngân sách 2024', icon: 'coin', col: G_ }, { at: 111, text: 'Có thể khác số quyết toán', icon: 'doc', col: R_ }] }, { mood: 'neutral' }),
  S(112, 115, 'card', { kicker: 'LUẬT NGÂN SÁCH NHÀ NƯỚC', title: 'Các nhóm chi chính', max: 22, size: 56, accent: B, bullets: [{ at: 113, text: 'Đầu tư: đường, cầu, hạ tầng', icon: 'house', col: B }, { at: 114, text: 'Thường xuyên: lương, y tế', icon: 'person', col: G_ }, { at: 115, text: 'Trả nợ lãi, dự trữ, viện trợ', icon: 'coin', col: R_ }] }, { mood: 'neutral' }),
  S(116, 118, 'flow', { title: 'AI QUYẾT ĐỊNH THU CHI?', nodes: [
    { id: 'g', x: 180, y: 400, icon: 'gov', label: 'Chính phủ', at: 116, col: B }, { id: 'q', x: 540, y: 400, icon: 'scale', label: 'Quốc hội', at: 117, col: G_ }, { id: 'p', x: 900, y: 400, icon: 'person', label: 'Người dân', at: 118, col: M }],
    edges: [{ from: 'g', to: 'q', at: 117, label: 'dự toán' }, { from: 'q', to: 'p', at: 118, label: 'đại diện', dash: true, col: M }], badge: { at: 118, text: 'Qua cơ quan đại diện', col: G_ } }, { mood: 'think' }),
  S(119, 122, 'card', { kicker: 'BỘI CHI', title: 'Chi nhiều hơn thu', max: 20, size: 66, accent: R_, bullets: [{ at: 120, text: 'Phần thiếu phải đi vay', icon: 'coin', col: R_ }, { at: 121, text: 'Chỉ vay cho đầu tư phát triển', icon: 'check', col: M }, { at: 122, text: 'Liên quan đến nợ công', icon: 'balloon', col: G_ }] }, { mood: 'serious' }),

  // ===== PHẦN 8 · Ưu và nhược =====
  S(123, 124, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 123, text: 'Không hệ thống thuế nào hoàn hảo', size: 46, max: 20 }, { at: 124, text: 'Hãy nhìn các mặt của vấn đề', size: 44, fill: G_, max: 16 }] }, { mood: 'think' }),
  S(125, 127, 'compare', { left: { at: 125, icon: 'check', title: 'ƯU: LŨY TIẾN', sub: 'Công bằng theo khả năng đóng góp', accent: M }, right: { at: 126, icon: 'cross', title: 'NHƯỢC: BẬC CAO', sub: 'Giảm động lực đầu tư', accent: R_ }, foot: 'Hai mặt của thuế lũy tiến', footAt: 125 }, { mood: 'think' }),
  S(128, 130, 'compare', { left: { at: 128, icon: 'check', title: 'ƯU: VAT', sub: 'Nguồn thu rộng và ổn định', accent: M }, right: { at: 129, icon: 'cross', title: 'NHƯỢC: VAT', sub: 'Người thu nhập thấp chịu tỷ lệ lớn hơn', accent: R_ } }, { mood: 'think' }),
  S(131, 134, 'compare', { left: { at: 131, icon: 'coin', title: 'GIẢM THUẾ', sub: 'Dân và doanh nghiệp có thêm tiền chi', accent: M }, right: { at: 134, icon: 'gov', title: 'TĂNG THUẾ', sub: 'Thêm nguồn lực, giảm thu nhập khả dụng', accent: R_ }, foot: 'Giảm thuế: ngân sách thu ít, có thể phải vay', footAt: 132 }, { mood: 'think' }),
  S(135, 137, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 135, text: 'Không chỉ thu bao nhiêu', size: 46, max: 26 }, { at: 136, text: 'Mà chi có hiệu quả không', size: 46, fill: G_, max: 26 }, { at: 137, text: 'Minh bạch và giám sát chi tiêu', size: 40, fill: M, max: 30 }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Kết luận =====
  S(138, 144, 'list5', { items: [{ at: 138, icon: 'gov', col: G_, text: 'Thuế: góp bắt buộc' }, { at: 140, icon: 'person', col: B, text: 'Thu nhập: trực thu' }, { at: 141, icon: 'bag', col: R_, text: 'VAT: gián thu' }, { at: 142, icon: 'scale', col: V, text: 'Quốc hội phân bổ' }, { at: 143, icon: 'doc', col: M, text: 'Phiếu lương, hóa đơn' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(145, 146, 'flow', { title: 'MỘT YẾU TỐ ÂM THẦM', nodes: [{ id: 'a', x: 200, y: 400, icon: 'globe', label: 'Tỷ giá USD/VND', at: 145, col: G_ }, { id: 'b', x: 880, y: 400, icon: 'bag', label: 'Giá hàng hóa', at: 146, col: R_ }], edges: [{ from: 'a', to: 'b', at: 146, label: 'kéo theo?', dash: true, col: G_ }] }, { mood: 'think' }),
  S(147, 147, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 147, text: 'Tỷ giá USD/VND và giá hàng', size: 56, fill: G_, max: 14 }, { at: 147, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(148, 149, 'cta', { next: 'Tỷ giá USD/VND ảnh hưởng giá hàng', nextAt: 148, likeAt: 148, subAt: 149, bellAt: 149 }, { mood: 'happy' }),
  S(150, 151, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 150 }, { mood: 'happy' }),
];
