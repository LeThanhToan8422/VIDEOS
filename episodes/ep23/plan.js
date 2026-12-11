// Scene plan for episode 23 (video 33: Mỹ nợ hàng nghìn tỷ USD: ai là người cho Mỹ vay tiền?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '23', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'depositor', label: 'BÁC HÙNG', col: '#e8833a' }, R: { cast: 'governor', label: 'NGÂN HÀNG TW', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Khoản vay 1000 đô la của bác Hùng (1-15) =====
  S(1, 3, 'card', { kicker: 'BÁC HÙNG · HÀ NỘI', title: 'Cho Mỹ vay 1000 USD', max: 20, size: 66, accent: G_, bullets: [{ at: 1, text: 'Người nghỉ hưu ở Hà Nội', icon: 'person', col: G_ }, { at: 2, text: 'Không để tiền nằm yên', icon: 'coin', col: B }, { at: 3, text: 'Cho chính phủ Mỹ vay', icon: 'gov', col: M }] }, { mood: 'neutral' }),
  S(4, 6, 'compare', { left: { at: 4, icon: 'coin', title: 'GỐC 1000 USD', sub: 'Trái phiếu 10 năm', accent: G_ }, right: { at: 5, icon: 'check', title: 'LÃI 40 USD', sub: '4% một năm (giả định)', accent: M }, mid: '+', midAt: 5, foot: 'Chỉ là con số giả định', footAt: 6 }, { mood: 'think' }),
  S(7, 8, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 7, text: 'Một việc rất bình thường', size: 48, max: 40 }, { at: 8, text: 'Bác đã cho Mỹ vay tiền', size: 48, fill: G_, max: 40 }] }, { mood: 'neutral' }),
  S(9, 11, 'flow', { title: 'AI CHO MỸ VAY?', nodes: [
    { id: 'p', x: 200, y: 250, icon: 'person', label: 'Bác Hùng', at: 9, col: G_ }, { id: 'q', x: 540, y: 250, icon: 'bank', label: 'Quỹ, ngân hàng', at: 10, col: B }, { id: 'r', x: 880, y: 250, icon: 'globe', label: 'Nước ngoài, Fed', at: 10, col: M },
    { id: 'h', x: 540, y: 660, icon: 'gov', label: 'Chính phủ Mỹ', at: 9, col: V }],
    edges: [{ from: 'p', to: 'h', at: 10 }, { from: 'q', to: 'h', at: 10 }, { from: 'r', to: 'h', at: 10 }],
    badge: { at: 11, text: 'Hàng chục nghìn tỷ USD', col: G_ } }, { mood: 'think' }),
  S(12, 14, 'list5', { items: [{ at: 12, icon: 'q', col: G_, text: 'Mỹ đang nợ bao nhiêu?' }, { at: 13, icon: 'person', col: B, text: 'Ai là người cho vay?' }, { at: 14, icon: 'coin', col: M, text: 'Lãi vay tốn bao nhiêu?' }] }, { mood: 'think', tag: '3 CÂU HỎI' }),
  S(15, 15, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 23 · NỢ CÔNG MỸ', series: 'KINH TẾ THẾ GIỚI', epAt: 15 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Một con số khổng lồ (16-32) =====
  S(16, 18, 'card', { kicker: 'GAO · 30/09/2025', title: 'Tổng nợ liên bang Mỹ', max: 22, size: 60, accent: R_, bullets: [{ at: 17, text: 'Khoảng 37,6 nghìn tỷ USD', icon: 'coin', col: R_ }, { at: 18, text: 'Năm trước: ~35,5 nghìn tỷ', icon: 'doc', col: B }] }, { mood: 'serious' }),
  S(19, 20, 'qbig', { icon: 'q', col: G_, lines: [{ at: 19, text: 'Con số khó hình dung', size: 52, max: 40 }, { at: 20, text: 'Cần tách làm hai phần', size: 46, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(21, 23, 'card', { kicker: 'NĂM TÀI KHÓA 2025', title: 'Phần thứ nhất', max: 22, size: 64, accent: B, bullets: [{ at: 21, text: 'Nợ do công chúng nắm giữ', icon: 'person', col: B }, { at: 22, text: 'Vay nhà đầu tư bên ngoài', icon: 'bank', col: G_ }, { at: 23, text: 'Khoảng 30,3 nghìn tỷ USD', icon: 'coin', col: M }] }, { mood: 'neutral' }),
  S(24, 26, 'card', { kicker: 'NĂM TÀI KHÓA 2025', title: 'Phần thứ hai', max: 22, size: 64, accent: M, bullets: [{ at: 24, text: 'Nợ nội bộ ~7,4 nghìn tỷ', icon: 'gov', col: M }, { at: 25, text: 'Nợ các quỹ tín thác', icon: 'doc', col: B }, { at: 26, text: 'Chính phủ tự nợ chính mình', icon: 'lock', col: G_ }] }, { mood: 'neutral' }),
  S(27, 29, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 27, text: 'Ta quan tâm nợ công chúng', size: 44, max: 40 }, { at: 28, text: 'Gần 100% quy mô GDP', size: 52, fill: R_, max: 40 }, { at: 29, text: 'Gần bằng cả năm của nền kinh tế', size: 38, fill: G_, max: 40 }] }, { mood: 'serious' }),
  S(30, 30, 'qbig', { icon: 'q', col: G_, lines: [{ at: 30, text: 'Nợ lớn chưa là kết luận', size: 52, max: 40 }] }, { mood: 'think' }),
  S(31, 32, 'compare', { left: { at: 31, icon: 'check', title: 'THU NHẬP CAO', sub: 'Gánh được nợ lớn hơn', accent: M }, right: { at: 31, icon: 'cross', title: 'THU NHẬP THẤP', sub: 'Dễ quá sức hơn', accent: R_ }, mid: 'vs', midAt: 31, foot: 'Ai cho vay, điều kiện nào?', footAt: 32 }, { mood: 'think' }),

  // ===== PHẦN 3 · Trái phiếu chính phủ hoạt động ra sao (33-50) =====
  S(33, 34, 'card', { kicker: 'BỘ TÀI CHÍNH MỸ', title: 'Chứng khoán Treasury', max: 22, size: 60, accent: B, bullets: [{ at: 33, text: 'Vay qua chứng khoán nợ', icon: 'doc', col: B }, { at: 34, text: 'Có ba loại chính', icon: 'q', col: G_ }] }, { mood: 'neutral' }),
  S(35, 37, 'list5', { items: [{ at: 35, icon: 'coin', col: G_, text: 'Ngắn hạn: đến 1 năm' }, { at: 36, icon: 'bank', col: B, text: 'Trung hạn: 2–10 năm' }, { at: 37, icon: 'gov', col: M, text: 'Dài hạn: 20–30 năm' }] }, { mood: 'neutral', tag: '3 LOẠI' }),
  S(38, 41, 'flow', { title: 'TỪ ĐẤU GIÁ ĐẾN THỊ TRƯỜNG', nodes: [
    { id: 'g', x: 200, y: 250, icon: 'gov', label: 'Bộ Tài chính', at: 38, col: G_ }, { id: 'a', x: 540, y: 250, icon: 'scale', label: 'Phiên đấu giá', at: 39, col: B }, { id: 'n', x: 880, y: 250, icon: 'person', label: 'Nhà đầu tư', at: 39, col: M },
    { id: 'm', x: 540, y: 660, icon: 'globe', label: 'Bán lại, mua lại', at: 40, col: V }],
    edges: [{ from: 'g', to: 'a', at: 39 }, { from: 'a', to: 'n', at: 39 }, { from: 'n', to: 'm', at: 40 }],
    badge: { at: 41, text: 'Thị trường lớn, sôi động', col: G_ } }, { mood: 'neutral' }),
  S(42, 43, 'qbig', { icon: 'scale', col: B, lines: [{ at: 42, text: 'Một điều cần biết', size: 50, max: 40 }, { at: 43, text: 'Giá và lợi suất đi ngược chiều', size: 44, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(44, 46, 'compare', { left: { at: 44, icon: 'cross', title: 'LÃI MỚI CAO', sub: 'Trái phiếu cũ rẻ đi', accent: R_ }, right: { at: 46, icon: 'check', title: 'LÃI MỚI THẤP', sub: 'Trái phiếu cũ đắt hơn', accent: M }, mid: 'vs', midAt: 46 }, { mood: 'think' }),
  S(47, 48, 'card', { kicker: 'THƯỚC ĐO CHUNG', title: 'Lãi suất trái phiếu', max: 22, size: 60, accent: G_, bullets: [{ at: 47, text: 'Thước đo quan trọng', icon: 'scale', col: G_ }, { at: 48, text: 'Ảnh hưởng lãi vay khắp nơi', icon: 'globe', col: B }] }, { mood: 'neutral' }),
  S(49, 50, 'qbig', { icon: 'lock', col: M, lines: [{ at: 49, text: 'Không phải tiền tặng', size: 52, fill: R_, max: 40 }, { at: 50, text: 'Mỗi trái phiếu là lời hứa trả gốc và lãi', size: 40, fill: M, max: 40 }] }, { mood: 'serious' }),

  // ===== PHẦN 4 · Người cho vay lớn nhất ở trong nước (51-64) =====
  S(51, 52, 'qbig', { icon: 'q', col: G_, lines: [{ at: 51, text: 'Mỹ nợ Trung Quốc, Nhật?', size: 50, max: 40 }, { at: 52, text: 'Không hẳn như vậy', size: 50, fill: R_, max: 40 }] }, { mood: 'think' }),
  S(53, 54, 'card', { kicker: 'PETERSON · CUỐI 2025', title: 'Nhà đầu tư trong nước', max: 22, size: 56, accent: M, bullets: [{ at: 53, text: 'Khoảng 22 nghìn tỷ USD', icon: 'coin', col: M }, { at: 54, text: 'Hơn hai phần ba tổng nợ', icon: 'check', col: G_ }, { at: 54, text: '2015: khoảng 7 nghìn tỷ', icon: 'doc', col: B }] }, { mood: 'neutral' }),
  S(55, 59, 'list5', { items: [{ at: 55, icon: 'coin', col: G_, text: 'Hưu trí, tương hỗ' }, { at: 55, icon: 'bank', col: B, text: 'Bảo hiểm, ngân hàng' }, { at: 55, icon: 'person', col: M, text: 'Bang, hộ gia đình' }, { at: 57, icon: 'shield', col: R_, text: 'Tài sản an toàn' }, { at: 58, icon: 'check', col: G_, text: 'Dễ bán khi cần tiền' }] }, { mood: 'neutral', tag: 'AI MUA?' }),
  S(60, 62, 'card', { kicker: 'NỢ NỘI BỘ · ĐẦU 2026', title: 'Quỹ an sinh xã hội', max: 22, size: 60, accent: B, bullets: [{ at: 60, text: 'Phần chính phủ tự nợ', icon: 'gov', col: B }, { at: 61, text: 'Nắm ~2,3 nghìn tỷ USD', icon: 'coin', col: G_ }, { at: 62, text: 'Người lao động đóng góp', icon: 'person', col: M }] }, { mood: 'neutral' }),
  S(63, 64, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 63, text: 'Chủ nợ chính: người Mỹ', size: 50, fill: G_, max: 40 }, { at: 64, text: 'Trực tiếp hoặc qua quỹ, ngân hàng', size: 40, max: 40 }] }, { mood: 'neutral' }),

  // ===== PHẦN 5 · Nhật Bản, Anh và Trung Quốc (65-84) =====
  S(65, 68, 'card', { kicker: 'NƯỚC NGOÀI · 6/2025', title: 'Nhà đầu tư nước ngoài', max: 22, size: 56, accent: B, bullets: [{ at: 65, text: 'Người nước ngoài cho vay', icon: 'globe', col: B }, { at: 66, text: 'Khoảng 9,1 nghìn tỷ USD', icon: 'coin', col: G_ }, { at: 67, text: 'Khoảng 32% nợ công chúng', icon: 'scale', col: M }, { at: 68, text: 'CRFB: quanh một phần ba', icon: 'doc', col: R_ }] }, { mood: 'neutral' }),
  S(69, 72, 'timeline', { title: 'TỶ TRỌNG NƯỚC NGOÀI', items: [{ at: 70, date: '1970', text: 'Chỉ khoảng 5% nợ công chúng', col: B }, { at: 71, date: '2011', text: 'Lên tới khoảng 49%', col: R_ }, { at: 72, date: '2025', text: 'Giảm còn khoảng 32%', col: M }] }, { mood: 'think' }),
  S(73, 75, 'list5', { items: [{ at: 73, icon: 'globe', col: G_, text: 'Nhật: ~1,15 nghìn tỷ' }, { at: 74, icon: 'globe', col: B, text: 'Anh: ~860 tỷ' }, { at: 75, icon: 'globe', col: R_, text: 'Trung Quốc: ~760 tỷ' }] }, { mood: 'neutral', tag: 'USD · 6/2025' }),
  S(76, 76, 'qbig', { icon: 'q', col: G_, lines: [{ at: 76, text: 'Hai điều cần lưu ý', size: 54, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(77, 79, 'compare', { left: { at: 77, icon: 'doc', title: 'NƠI LƯU KÝ', sub: 'Theo nơi lưu ký', accent: B }, right: { at: 78, icon: 'q', title: 'CHỦ THỰC', sub: 'Có thể ở nước khác', accent: R_ }, mid: 'vs', midAt: 78, foot: 'Chỉ phản ánh gần đúng', footAt: 79 }, { mood: 'serious' }),
  S(80, 81, 'qbig', { icon: 'globe', col: R_, lines: [{ at: 80, text: 'Giảm nắm giữ', size: 52, fill: R_, max: 40 }, { at: 80, text: 'không có nghĩa là rời thị trường', size: 40, max: 40 }, { at: 81, text: 'Vẫn là chủ nợ nước ngoài lớn', size: 42, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(82, 84, 'flow', { title: 'VÌ SAO NƯỚC NGOÀI MUA?', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'coin', label: 'Dự trữ ngoại hối', at: 82, col: G_ }, { id: 'b', x: 540, y: 400, icon: 'shield', label: 'An toàn, dễ bán', at: 83, col: B }, { id: 'c', x: 880, y: 400, icon: 'globe', label: 'Thương mại USD', at: 83, col: M }],
    edges: [{ from: 'a', to: 'b', at: 83 }, { from: 'b', to: 'c', at: 84 }],
    badge: { at: 84, text: 'USD dùng nhiều nhất', col: G_ } }, { mood: 'neutral' }),

  // ===== PHẦN 6 · Ngân hàng trung ương (85-99) =====
  S(85, 88, 'card', { kicker: 'NGÂN HÀNG TRUNG ƯƠNG', title: 'Fed: chủ nợ đặc biệt', max: 22, size: 58, accent: B, bullets: [{ at: 85, text: 'Cục Dự trữ Liên bang Mỹ', icon: 'gov', col: B }, { at: 87, text: 'Mua bằng tiền dự trữ mới', icon: 'coin', col: G_ }, { at: 88, text: 'Công cụ chính sách tiền tệ', icon: 'scale', col: M }] }, { mood: 'neutral' }),
  S(89, 92, 'timeline', { title: 'FED VÀ TRÁI PHIẾU', items: [{ at: 89, date: 'COVID-19', text: 'Tăng gấp đôi nắm giữ', col: M }, { at: 90, date: '06/2022', text: 'Thu hẹp bảng cân đối', col: B }, { at: 91, date: '01/12/2025', text: 'Dừng; đã giảm hơn 2 nghìn tỷ', col: G_ }] }, { mood: 'think' }),
  S(93, 94, 'flow', { title: 'KHI FED NGỪNG MUA', nodes: [
    { id: 'f', x: 200, y: 400, icon: 'gov', label: 'Fed ngừng mua', at: 93, col: B }, { id: 'i', x: 540, y: 400, icon: 'person', label: 'Nhà đầu tư khác', at: 93, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'coin', label: 'Chi phí vay', at: 94, col: R_ }],
    edges: [{ from: 'f', to: 'i', at: 93, label: 'mua thêm' }, { from: 'i', to: 'c', at: 94, label: 'đòi lãi cao' }],
    badge: { at: 94, text: 'Chi phí vay có thể tăng', col: R_ } }, { mood: 'think' }),
  S(95, 97, 'compare', { left: { at: 95, icon: 'shield', title: 'ĐỘC LẬP', sub: 'Không in tiền để chi tiêu', accent: B }, right: { at: 97, icon: 'q', title: 'TRANH LUẬN', sub: 'Tác động phụ của chương trình', accent: R_ }, mid: 'vs', midAt: 97, foot: 'Mục tiêu: lạm phát, ổn định', footAt: 96 }, { mood: 'serious' }),
  S(98, 99, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 98, text: 'Người cho vay không chỉ tư nhân', size: 44, max: 40 }, { at: 99, text: 'Còn một thể chế đặc biệt', size: 46, fill: G_, max: 40 }] }, { mood: 'neutral' }),

  // ===== PHẦN 7 · Cái giá của khoản nợ: tiền lãi (100-116) =====
  S(100, 103, 'flow', { title: 'TIỀN LÃI ĐẾN TỪ ĐÂU?', nodes: [
    { id: 't', x: 200, y: 400, icon: 'coin', label: 'Thuế, vay mới', at: 103, col: M }, { id: 'g', x: 540, y: 400, icon: 'gov', label: 'Ngân sách Mỹ', at: 101, col: B }, { id: 'p', x: 880, y: 400, icon: 'person', label: 'Bác Hùng', at: 100, col: G_ }],
    edges: [{ from: 'g', to: 'p', at: 101, label: '40 USD' }, { from: 't', to: 'g', at: 103 }] }, { mood: 'think' }),
  S(104, 106, 'card', { kicker: 'LÃI RÒNG · NĂM TC 2025', title: 'Mỹ trả lãi mỗi năm', max: 22, size: 60, accent: R_, bullets: [{ at: 104, text: 'Số liệu Bộ Tài chính, CBO', icon: 'doc', col: B }, { at: 105, text: 'Khoảng 970 tỷ USD', icon: 'coin', col: R_ }, { at: 106, text: '~3,2% GDP; ~13,8% chi tiêu', icon: 'scale', col: G_ }] }, { mood: 'serious' }),
  S(107, 108, 'compare', { left: { at: 107, icon: 'coin', title: 'NĂM 2025', sub: '~970 tỷ USD · 3,2% GDP', accent: G_ }, right: { at: 107, icon: 'doc', title: 'DỰ BÁO 2035', sub: '1,8 nghìn tỷ USD', accent: R_ }, mid: 'vs', midAt: 107, foot: '4,1% GDP: chỉ là dự báo', footAt: 108 }, { mood: 'serious' }),
  S(109, 110, 'qbig', { icon: 'q', col: G_, lines: [{ at: 109, text: 'Vì sao chi phí lãi tăng?', size: 50, max: 40 }, { at: 110, text: 'Có hai lý do', size: 46, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(111, 112, 'list5', { items: [{ at: 111, icon: 'coin', col: R_, text: 'Nợ ngày càng lớn' }, { at: 112, icon: 'doc', col: B, text: 'Nợ cũ đáo hạn, vay mới' }] }, { mood: 'think', tag: '2 LÝ DO' }),
  S(113, 115, 'card', { kicker: 'VẤN ĐỀ CỤ THỂ', title: 'Mỗi đô la trả lãi', max: 22, size: 60, accent: R_, bullets: [{ at: 113, text: 'Lãi chiếm chỗ chi tiêu', icon: 'cross', col: R_ }, { at: 114, text: 'Đường sá, quốc phòng, y tế', icon: 'factory', col: B }, { at: 115, text: 'Ít chỗ cho ưu tiên khác', icon: 'lock', col: G_ }] }, { mood: 'serious' }),
  S(116, 116, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 116, text: 'Chi phí lãi vay', size: 52, max: 40 }, { at: 116, text: 'quan trọng hơn cả con số nợ', size: 42, fill: G_, max: 40 }] }, { mood: 'think' }),

  // ===== PHẦN 8 · Mỹ có nguy cơ không trả được nợ? (117-133) =====
  S(117, 118, 'qbig', { icon: 'q', col: R_, lines: [{ at: 117, text: 'Mỹ có vỡ nợ không?', size: 54, fill: R_, max: 40 }, { at: 118, text: 'Nhìn từ hai phía', size: 46, fill: G_, max: 40 }] }, { mood: 'think' }),
  S(119, 123, 'list5', { items: [{ at: 119, icon: 'shield', col: G_, text: 'Có lợi thế đặc biệt' }, { at: 120, icon: 'coin', col: B, text: 'Vay bằng chính USD' }, { at: 121, icon: 'factory', col: M, text: 'Nền kinh tế rất lớn' }, { at: 122, icon: 'lock', col: G_, text: 'Tài sản trú ẩn' }, { at: 123, icon: 'check', col: M, text: 'Luôn trả nợ đúng hạn' }] }, { mood: 'neutral', tag: 'PHÍA 1' }),
  S(124, 126, 'flow', { title: 'VÒNG XOÁY NỢ', nodes: [
    { id: 'n', x: 200, y: 400, icon: 'doc', label: 'Nợ tăng nhanh', at: 124, col: B }, { id: 'r', x: 540, y: 400, icon: 'person', label: 'Đòi lãi cao hơn', at: 125, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'coin', label: 'Chi phí lãi nặng', at: 126, col: R_ }],
    edges: [{ from: 'n', to: 'r', at: 125 }, { from: 'r', to: 'c', at: 126 }],
    badge: { at: 126, text: 'Vòng xoáy khó thoát', col: R_ } }, { mood: 'serious' }),
  S(127, 129, 'card', { kicker: 'RỦI RO CHÍNH TRỊ', title: 'Mức trần nợ', max: 22, size: 70, accent: B, bullets: [{ at: 127, text: 'Rủi ro nằm ở chính trị', icon: 'gov', col: B }, { at: 128, text: 'Do Quốc hội quyết định', icon: 'scale', col: G_ }, { at: 129, text: 'Tranh cãi, thị trường lo', icon: 'q', col: R_ }] }, { mood: 'neutral' }),
  S(130, 133, 'compare', { left: { at: 130, icon: 'check', title: 'KHÔNG PHẢI', sub: 'Lo Mỹ sắp vỡ nợ ngay', accent: M }, right: { at: 131, icon: 'q', title: 'LO NGẠI', sub: 'Quỹ đạo nợ, tiền lãi', accent: R_ }, mid: 'vs', midAt: 131, foot: 'Giữ niềm tin tốn bao nhiêu?', footAt: 133 }, { mood: 'think' }),

  // ===== PHẦN 9 · Ảnh hưởng đến bạn (134-152) =====
  S(134, 136, 'qbig', { icon: 'person', col: G_, lines: [{ at: 134, text: 'Quay lại bác Hùng', size: 52, fill: G_, max: 40 }, { at: 135, text: 'Nợ chính phủ không xa xôi', size: 44, max: 40 }, { at: 136, text: 'Nó là tài sản của người khác', size: 40, fill: M, max: 40 }] }, { mood: 'neutral' }),
  S(137, 139, 'card', { kicker: 'ĐIỀU 1 · LÃI SUẤT', title: 'Thước đo của thế giới', max: 22, size: 56, accent: B, bullets: [{ at: 137, text: 'Ba điều đáng chú ý', icon: 'q', col: G_ }, { at: 138, text: 'Lãi suất trái phiếu Mỹ', icon: 'scale', col: B }, { at: 139, text: 'Lãi vay nhiều nước theo', icon: 'globe', col: M }] }, { mood: 'neutral' }),
  S(140, 142, 'flow', { title: 'DÒNG VỐN VÀ TỶ GIÁ', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'bank', label: 'Trái phiếu Mỹ', at: 140, col: G_ }, { id: 'b', x: 540, y: 400, icon: 'coin', label: 'Tỷ giá đô la', at: 141, col: B }, { id: 'c', x: 880, y: 400, icon: 'factory', label: 'Hàng nhập, nợ', at: 142, col: M }],
    edges: [{ from: 'a', to: 'b', at: 141, label: 'vốn ra vào' }, { from: 'b', to: 'c', at: 142 }],
    badge: { at: 142, text: 'Ảnh hưởng cả Việt Nam', col: R_ } }, { mood: 'think' }),
  S(143, 145, 'qbig', { icon: 'scale', col: M, lines: [{ at: 143, text: 'Nợ không tự biến mất', size: 52, fill: R_, max: 40 }, { at: 144, text: 'Cân bằng chi tiêu, thuế, vay', size: 40, max: 40 }, { at: 145, text: 'Phải trả lãi, giữ niềm tin', size: 42, fill: M, max: 40 }] }, { mood: 'neutral' }),
  S(146, 148, 'card', { kicker: 'LƯU Ý', title: 'Không khuyên đầu tư', max: 22, size: 64, accent: R_, bullets: [{ at: 146, text: 'Không khuyên mua hay bán', icon: 'cross', col: R_ }, { at: 147, text: 'Người cho vay là có thật', icon: 'person', col: B }, { at: 148, text: 'Cái giá thật: tiền lãi', icon: 'coin', col: G_ }] }, { mood: 'serious' }),
  S(149, 150, 'compare', { left: { at: 149, icon: 'check', title: 'NỢ AI?', sub: 'Chủ yếu người Mỹ', accent: M }, right: { at: 150, icon: 'cross', title: 'RỦI RO', sub: 'Lãi vay nặng, niềm tin', accent: R_ }, mid: 'vs', midAt: 150, foot: 'Không phải vỡ nợ ngay', footAt: 150 }, { mood: 'think' }),
  S(151, 152, 'card', { kicker: 'VIDEO TIẾP THEO', title: 'Kinh tế Trung Quốc', max: 22, size: 60, accent: G_, bullets: [{ at: 151, text: 'Trung Quốc gặp vấn đề gì?', icon: 'q', col: G_ }, { at: 152, text: 'Bất động sản, nợ, dân số', icon: 'factory', col: B }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA (153-156) =====
  S(153, 154, 'cta', { next: 'Trung Quốc gặp khó gì?', nextAt: 153, likeAt: 153, subAt: 154, bellAt: 154 }, { mood: 'happy' }),
  S(155, 156, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 23 · NỢ CÔNG MỸ', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 155 }, { mood: 'happy' }),
];
