// Scene plan for episode 27 = video 37 (BRICS muốn thay đổi trật tự kinh tế thế giới như thế nào?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '27', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'borrower', label: 'CHỊ LAN', col: '#e8833a' }, R: { cast: 'governor', label: 'CHUYÊN GIA', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Hai lần đổi tiền của chị Lan (1-11) =====
  S(1, 6, 'flow', { title: 'CHỊ LAN NHẬP LINH KIỆN', nodes: [
    { id: 'a', x: 180, y: 400, icon: 'person', label: 'Chị Lan', at: 1, col: R_ }, { id: 'b', x: 540, y: 400, icon: 'coin', label: 'Đô la Mỹ', at: 4, col: G_ }, { id: 'c', x: 900, y: 400, icon: 'factory', label: 'Đối tác Ấn Độ', at: 1, col: B }],
    edges: [{ from: 'a', to: 'b', at: 4, label: 'đổi lần 1' }, { from: 'b', to: 'c', at: 4, label: 'đổi lần 2', sym: '₹' }],
    badge: { at: 5, text: 'Hai lần đổi, hai lần phí', col: R_ } }, { mood: 'think', tag: 'GIẢ ĐỊNH' }),
  S(7, 9, 'qbig', { icon: 'q', col: G_, lines: [{ at: 7, text: 'Vì sao phải nhờ tiền nước thứ ba?', size: 44, max: 36 }, { at: 8, text: 'Một nhóm nước tìm lời đáp', size: 40, fill: G_, max: 34 }, { at: 9, text: 'BRICS', size: 70, fill: M }] }, { mood: 'think' }),
  S(10, 10, 'compare', { left: { at: 10, icon: 'globe', title: 'BRICS', sub: 'Muốn đổi trật tự thế nào?', accent: M }, right: { at: 10, icon: 'coin', title: 'ĐÔ LA MỸ', sub: 'Bị thách thức đến đâu?', accent: G_ }, mid: 'vs', midAt: 10 }, { mood: 'think', tag: 'VIDEO 37' }),
  S(11, 11, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 27 · BRICS VÀ ĐÔ LA', series: 'KINH TẾ THẾ GIỚI', epAt: 11 }, { mood: 'happy' }),

  // ===== PHẦN 2 · BRICS là gì (12-27) =====
  S(12, 15, 'card', { kicker: 'NGUỒN GỐC TÊN GỌI', title: 'Năm 2001: BRIC', max: 20, size: 76, accent: G_, bullets: [{ at: 13, text: 'Goldman Sachs đặt tên', icon: 'doc', col: B }, { at: 14, text: 'Brazil · Nga · Ấn Độ · TQ', icon: 'globe', col: M }, { at: 15, text: 'Chưa phải một tổ chức', icon: 'cross', col: R_ }] }, { mood: 'neutral' }),
  S(16, 17, 'timeline', { title: 'TỪ BRIC ĐẾN BRICS', items: [{ at: 16, date: 'TỪ 2009', text: 'Họp thượng đỉnh lần đầu', col: B }, { at: 17, date: '2010 – 2011', text: 'Nam Phi tham gia: thêm chữ S', col: M }] }, { mood: 'neutral' }),
  S(18, 21, 'timeline', { title: 'MỞ RỘNG TỪ 2024', items: [{ at: 18, date: 'TỪ 2024', text: 'Nhóm mở rộng mạnh', col: G_ }, { at: 19, date: 'THÁNG 1/2024', text: 'Ai Cập, Ethiopia, Iran, UAE', col: B }, { at: 20, date: 'THÁNG 1/2025', text: 'Indonesia gia nhập', col: M }, { at: 21, date: 'THEO BRAZIL', text: '11 thành viên chính thức', col: V }] }, { mood: 'neutral', tag: 'MỐC THỜI GIAN' }),
  S(22, 22, 'qbig', { icon: 'q', col: R_, lines: [{ at: 22, text: 'Ả Rập Xê Út', size: 56, fill: G_ }, { at: 22, text: 'Được mời, tình trạng chưa rõ', size: 42, max: 34 }] }, { mood: 'think' }),
  S(23, 24, 'card', { kicker: 'KAZAN · THÁNG 10/2024', title: 'Nước đối tác', max: 20, size: 76, accent: B, bullets: [{ at: 23, text: 'Hạng mới của nhóm', icon: 'gov', col: B }, { at: 24, text: 'Việt Nam: thứ 10, 6/2025', icon: 'globe', col: M }] }, { mood: 'neutral' }),
  S(25, 25, 'qbig', { icon: 'q', col: R_, lines: [{ at: 25, text: 'Danh sách còn thay đổi', size: 50, max: 30 }, { at: 25, text: 'Luôn kiểm tra mốc thời gian', size: 40, fill: G_, max: 34 }] }, { mood: 'serious', tag: 'LƯU Ý' }),
  S(26, 27, 'compare', { left: { at: 26, icon: 'cross', title: 'KHÔNG PHẢI', sub: 'Liên minh có hiệp ước, khu thương mại tự do', accent: R_ }, right: { at: 27, icon: 'globe', title: 'DIỄN ĐÀN', sub: 'Hợp tác giữa các chính phủ', accent: M }, mid: 'vs', midAt: 27 }, { mood: 'neutral' }),

  // ===== PHẦN 3 · BRICS lớn đến đâu (28-42) =====
  S(28, 31, 'card', { kicker: 'THEO IMF · NĂM 2025', title: 'GDP sức mua', max: 20, size: 76, accent: M, bullets: [{ at: 30, text: 'BRICS (11): khoảng 40%', icon: 'globe', col: M }, { at: 30, text: 'G7: khoảng 28%', icon: 'bank', col: B }, { at: 31, text: 'Dân số: ≈ 49,5% (2026)', icon: 'person', col: G_ }] }, { mood: 'neutral', tag: 'QUY MÔ' }),
  S(32, 34, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 32, text: 'Sức mua tương đương', size: 50, max: 30 }, { at: 33, text: 'Điều chỉnh theo mặt bằng giá', size: 40, fill: G_, max: 34 }, { at: 34, text: 'Phở Hà Nội rẻ hơn New York', size: 40, fill: M, max: 34 }] }, { mood: 'think' }),
  S(35, 36, 'compare', { left: { at: 35, icon: 'scale', title: 'SỨC MUA', sub: 'Khoảng 40% GDP', accent: M }, right: { at: 35, icon: 'coin', title: 'TỶ GIÁ', sub: 'Ước tính ≈ 28%', accent: R_ }, mid: 'vs', midAt: 35, foot: 'G7 vẫn chiếm phần lớn hơn', footAt: 36 }, { mood: 'serious' }),
  S(37, 40, 'list5', { items: [{ at: 37, icon: 'globe', col: B, text: 'Mỗi nước một khác' }, { at: 38, icon: 'factory', col: G_, text: 'Quy mô rất khác nhau' }, { at: 39, icon: 'coin', col: R_, text: 'Xuất, nhập khẩu dầu' }, { at: 40, icon: 'gov', col: M, text: 'Quan hệ với phương Tây' }] }, { mood: 'neutral', tag: 'KHÁC BIỆT' }),
  S(41, 42, 'qbig', { icon: 'person', col: G_, lines: [{ at: 41, text: 'Không phải một khối thống nhất', size: 44, max: 30 }, { at: 42, text: 'Giống câu lạc bộ nhiều tính cách', size: 40, fill: G_, max: 36 }] }, { mood: 'think' }),

  // ===== PHẦN 4 · Vì sao đô la đứng đầu (43-60) =====
  S(43, 44, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 43, text: 'Vị trí của đồng đô la Mỹ', size: 50, max: 30 }, { at: 44, text: 'Thứ nhất: dự trữ ngoại hối', size: 42, fill: G_, max: 34 }] }, { mood: 'neutral' }),
  S(45, 47, 'gauge', { at: 45, v0: 0, v1: 0.57, moveAt: 45, dur: 2, label: 'Đô la ≈ 57% dự trữ', sub: 'Dự trữ ngoại hối · IMF 2025', badge: { at: 46, text: 'Dao động nhỏ, do tỷ giá', col: G_ } }, { mood: 'neutral', tag: 'DỰ TRỮ' }),
  S(48, 50, 'gauge', { at: 48, v0: 0, v1: 0.89, moveAt: 49, dur: 2, label: 'Đô la ≈ 89% giao dịch', sub: 'Khảo sát BIS · tháng 4/2025', badge: { at: 50, text: 'Năm 2022: 88%', col: B } }, { mood: 'neutral', tag: 'GIAO DỊCH' }),
  S(51, 52, 'compare', { left: { at: 51, icon: 'coin', title: 'ĐÔ LA MỸ', sub: '≈ 89% giao dịch', accent: G_ }, right: { at: 51, icon: 'globe', title: 'EURO', sub: '≈ 29% giao dịch', accent: B }, mid: 'vs', midAt: 51, foot: 'Mỗi giao dịch được tính hai lần', footAt: 52 }, { mood: 'think' }),
  S(53, 54, 'card', { kicker: 'THANH TOÁN QUỐC TẾ', title: 'Nhân dân tệ', max: 20, size: 76, accent: R_, bullets: [{ at: 54, text: 'Khoảng 3% giá trị (2025)', icon: 'coin', col: R_ }, { at: 54, text: 'Hạng 5 hoặc 6 · SWIFT', icon: 'globe', col: B }] }, { mood: 'neutral', tag: 'THANH TOÁN' }),
  S(55, 58, 'qbig', { icon: 'q', col: G_, lines: [{ at: 55, text: 'Vì sao ai cũng dùng đô la?', size: 44, max: 30 }, { at: 56, text: 'Vì ai cũng đang dùng', size: 46, fill: G_, max: 30 }, { at: 57, text: 'Như một ngôn ngữ chung', size: 42, max: 32 }, { at: 58, text: 'Hiệu ứng mạng lưới', size: 48, fill: M, max: 18 }] }, { mood: 'think' }),
  S(59, 60, 'compare', { left: { at: 59, icon: 'check', title: 'LỢI ÍCH', sub: 'Nước phát hành vay dễ hơn', accent: M }, right: { at: 60, icon: 'lock', title: 'CHỈ TRÍCH', sub: 'Thành công cụ trừng phạt', accent: R_ }, mid: 'vs', midAt: 60 }, { mood: 'serious' }),

  // ===== PHẦN 5 · Vì sao muốn bớt phụ thuộc (61-74) =====
  S(61, 63, 'card', { kicker: 'NĂM 2022', title: 'Dự trữ bị đóng băng', max: 20, size: 60, accent: R_, bullets: [{ at: 62, text: 'Dự trữ của NHTW Nga', icon: 'bank', col: B }, { at: 63, text: 'Khoảng 300 tỷ USD', icon: 'coin', col: G_ }, { at: 63, text: 'Ước tính: 280 – 340 tỷ', icon: 'doc', col: M }] }, { mood: 'serious', tag: 'NĂM 2022' }),
  S(64, 65, 'compare', { left: { at: 64, icon: 'shield', title: 'PHƯƠNG TÂY', sub: 'Trừng phạt cần thiết', accent: B }, right: { at: 65, icon: 'lock', title: 'NGA', sub: 'Tiền dự trữ có thể bị đóng băng', accent: R_ }, mid: 'vs', midAt: 65 }, { mood: 'serious' }),
  S(66, 67, 'qbig', { icon: 'check', col: M, lines: [{ at: 66, text: 'Chưa có làn sóng bán đô la', size: 46, max: 28 }, { at: 67, text: 'Tỷ trọng vẫn quanh 57%', size: 44, fill: G_, max: 22 }] }, { mood: 'neutral' }),
  S(68, 70, 'card', { kicker: 'THƯƠNG MẠI NGA – TRUNG', title: 'Rúp và nhân dân tệ', max: 20, size: 56, accent: V, bullets: [{ at: 69, text: 'Tổng thống Nga: ≈ 90%', icon: 'gov', col: B }, { at: 69, text: 'Thủ tướng Nga: trên 95%', icon: 'gov', col: M }, { at: 70, text: 'Chưa kiểm toán độc lập', icon: 'cross', col: R_ }] }, { mood: 'serious', tag: 'NĂM 2024' }),
  S(71, 74, 'flow', { title: 'VAY ĐÔ LA, THU NỘI TỆ', nodes: [
    { id: 'a', x: 200, y: 300, icon: 'coin', label: 'Nợ đô la', at: 71, col: G_ }, { id: 'b', x: 880, y: 300, icon: 'person', label: 'Thu nội tệ', at: 71, col: B }, { id: 'c', x: 540, y: 700, icon: 'doc', label: 'Gánh nợ', at: 73, col: R_ }],
    edges: [{ from: 'b', to: 'a', at: 72, label: 'trả nợ' }, { from: 'a', to: 'c', at: 73, label: 'đắt hơn', col: R_ }],
    badge: { at: 74, text: 'Giảm rủi ro tỷ giá', col: M } }, { mood: 'think' }),

  // ===== PHẦN 6 · Công cụ của BRICS (75-89) =====
  S(75, 78, 'card', { kicker: 'CÔNG CỤ 1 · NDB', title: 'Ngân hàng NDB', max: 20, size: 70, accent: B, bullets: [{ at: 75, text: 'Thượng Hải, từ năm 2015', icon: 'bank', col: B }, { at: 76, text: 'Vốn được phép 100 tỷ USD', icon: 'coin', col: G_ }, { at: 77, text: 'Cuối 2021: 30 tỷ, 82 dự án', icon: 'doc', col: M }, { at: 78, text: 'Brazil: ≈ 33 tỷ, 96 dự án', icon: 'gov', col: V }] }, { mood: 'neutral', tag: 'CÔNG CỤ' }),
  S(79, 80, 'compare', { left: { at: 79, icon: 'check', title: 'MỤC TIÊU 2023', sub: 'Nội tệ: <20% lên 30%', accent: M }, right: { at: 80, icon: 'cross', title: 'NHẬN XÉT', sub: 'Đa số vẫn là đô la', accent: R_ }, mid: 'vs', midAt: 80 }, { mood: 'serious' }),
  S(81, 82, 'card', { kicker: 'CÔNG CỤ 2 · CRA', title: 'Quỹ dự phòng', max: 20, size: 76, accent: G_, bullets: [{ at: 81, text: 'Cam kết 100 tỷ USD (2014)', icon: 'shield', col: G_ }, { at: 82, text: 'Đỡ cán cân thanh toán', icon: 'scale', col: B }] }, { mood: 'neutral', tag: 'CÔNG CỤ' }),
  S(83, 85, 'flow', { title: 'CÔNG CỤ 3 · THANH TOÁN', nodes: [{ id: 'a', x: 200, y: 450, icon: 'bank', label: 'Nước A', at: 83, col: B }, { id: 'b', x: 880, y: 450, icon: 'bank', label: 'Nước B', at: 83, col: M }], edges: [{ from: 'a', to: 'b', at: 84, label: 'nội tệ' }], badge: { at: 85, text: 'Nhanh · rẻ · an toàn', col: G_ } }, { mood: 'neutral', tag: 'CÔNG CỤ' }),
  S(86, 87, 'compare', { left: { at: 86, icon: 'phone', title: 'ẤN ĐỘ', sub: 'Ưu tiên thanh toán xuyên biên giới', accent: B }, right: { at: 87, icon: 'doc', title: 'TUYÊN BỐ', sub: 'Mô tả khác nhau', accent: G_ }, mid: '→', midAt: 87, foot: 'Hội nghị New Delhi, tháng 9/2026', footAt: 86 }, { mood: 'neutral' }),
  S(88, 89, 'qbig', { icon: 'q', col: R_, lines: [{ at: 88, text: 'Chưa có đồng tiền chung BRICS', size: 46, max: 18 }, { at: 89, text: 'Ngoại trưởng Ấn Độ, 12/2024: chưa có đề xuất', size: 38, fill: G_, max: 24 }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Rào cản và phản ứng (90-105) =====
  S(90, 92, 'card', { kicker: 'RÀO CẢN 1', title: 'Chưa cùng quan điểm', max: 20, size: 62, accent: R_, bullets: [{ at: 91, text: 'Ấn Độ chưa ủng hộ bỏ đô la', icon: 'person', col: B }, { at: 92, text: 'Thành viên chưa đồng nhất', icon: 'globe', col: G_ }] }, { mood: 'serious', tag: 'RÀO CẢN' }),
  S(93, 94, 'compare', { left: { at: 93, icon: 'coin', title: 'TIỀN CHUNG', sub: 'Phối hợp ngân sách, tiền tệ rất sâu', accent: G_ }, right: { at: 94, icon: 'gov', title: 'EURO', sub: 'Mất nhiều thập kỷ, dù các nước gần hơn', accent: B }, mid: 'vs', midAt: 94, foot: 'Rào cản 2', footAt: 93 }, { mood: 'think', tag: 'RÀO CẢN' }),
  S(95, 98, 'list5', { items: [{ at: 95, icon: 'coin', col: G_, text: 'Đồng tiền thay thế' }, { at: 96, icon: 'globe', col: R_, text: 'Nhân dân tệ ≈ 3%' }, { at: 97, icon: 'check', col: M, text: 'Có ý kiến: lên nhanh' }, { at: 98, icon: 'cross', col: B, text: 'Có ý kiến: chững lại' }] }, { mood: 'think', tag: 'RÀO CẢN 3' }),
  S(99, 102, 'card', { kicker: 'PHẢN ỨNG TỪ MỸ', title: 'Đe dọa thuế 100%', max: 20, size: 60, accent: R_, bullets: [{ at: 100, text: 'Tháng 11/2024, đắc cử', icon: 'gov', col: B }, { at: 101, text: 'Nếu làm suy yếu đô la', icon: 'lock', col: R_ }, { at: 102, text: 'Nhắc lại đầu năm 2025', icon: 'doc', col: G_ }] }, { mood: 'serious', tag: 'PHẢN ỨNG' }),
  S(103, 105, 'compare', { left: { at: 103, icon: 'check', title: 'ỦNG HỘ', sub: 'Đa dạng, giảm rủi ro', accent: M }, right: { at: 104, icon: 'cross', title: 'PHẢN ĐỐI', sub: 'Chia nhỏ, phí tăng', accent: R_ }, mid: 'vs', midAt: 104, foot: 'Cả hai đều có cơ sở', footAt: 105 }, { mood: 'think', tag: 'HAI PHÍA' }),

  // ===== PHẦN 8 · Việt Nam và người dân (106-120) =====
  S(106, 109, 'card', { kicker: 'VIỆT NAM · THÁNG 6/2025', title: 'Nước đối tác', max: 20, size: 76, accent: R_, bullets: [{ at: 107, text: 'Độc lập, tự chủ, đa dạng', icon: 'gov', col: G_ }, { at: 108, text: 'Không phải thành viên', icon: 'cross', col: R_ }, { at: 109, text: 'Linh hoạt, không chọn phe', icon: 'scale', col: M }] }, { mood: 'neutral' }),
  S(110, 112, 'compare', { left: { at: 110, icon: 'factory', title: 'XUẤT KHẨU', sub: '≈ 1/2 GDP (WB 2024)', accent: G_ }, right: { at: 111, icon: 'person', title: 'VIỆC LÀM', sub: '1/2 số việc làm', accent: B }, mid: '+', midAt: 111, foot: 'Thay đổi toàn cầu chạm đến ta', footAt: 112 }, { mood: 'think', tag: 'NỀN KINH TẾ MỞ' }),
  S(113, 114, 'flow', { title: 'CHỊ LAN: BỚT 1 LẦN ĐỔI', nodes: [{ id: 'a', x: 200, y: 450, icon: 'person', label: 'Chị Lan', at: 113, col: R_ }, { id: 'b', x: 880, y: 450, icon: 'factory', label: 'Đối tác Ấn', at: 113, col: B }], edges: [{ from: 'a', to: 'b', at: 114, label: 'đồng–rupi', sym: '₫' }], badge: { at: 114, text: 'Bớt 1 lần đổi, 1 lần phí', col: M } }, { mood: 'happy' }),
  S(115, 116, 'compare', { left: { at: 115, icon: 'check', title: 'TÍCH CỰC', sub: 'Bớt một lần đổi tiền', accent: M }, right: { at: 116, icon: 'cross', title: 'TIÊU CỰC', sub: 'Thị trường nhỏ: chênh tỷ giá lớn', accent: R_ }, mid: 'vs', midAt: 116 }, { mood: 'think' }),
  S(117, 117, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 117, text: 'Hai kịch bản cho thế giới', size: 48, max: 30 }] }, { mood: 'think', tag: 'KỊCH BẢN' }),
  S(118, 120, 'compare', { left: { at: 118, icon: 'seed', title: 'ĐA DẠNG HÓA', sub: 'Đô la vẫn đứng đầu, thêm lựa chọn', accent: M }, right: { at: 119, icon: 'lock', title: 'PHÂN MẢNH', sub: 'Nhiều hệ thống riêng, kém tương thích', accent: R_ }, mid: 'vs', midAt: 119, foot: 'Để suy nghĩ, không phải dự báo', footAt: 120 }, { mood: 'serious', tag: 'KỊCH BẢN' }),

  // ===== PHẦN 9 · Điều rút ra (121-134) =====
  S(121, 123, 'card', { kicker: 'ĐIỀU 1', title: 'Không phải một khối', max: 20, size: 62, accent: B, bullets: [{ at: 122, text: 'Lớn về dân số, GDP sức mua', icon: 'globe', col: M }, { at: 123, text: 'Khác nhau về lợi ích', icon: 'scale', col: G_ }] }, { mood: 'neutral' }),
  S(124, 125, 'compare', { left: { at: 124, icon: 'coin', title: 'ĐÔ LA', sub: '≈ 57% dự trữ · ≈ 89% giao dịch', accent: G_ }, right: { at: 125, icon: 'bank', title: 'ĐƯỜNG MỚI', sub: 'NDB, nội tệ, thanh toán xuyên biên giới', accent: M }, mid: 'vs', midAt: 125, foot: 'Điều 2: đô la vẫn dẫn đầu rõ', footAt: 124 }, { mood: 'serious' }),
  S(126, 126, 'qbig', { icon: 'seed', col: M, lines: [{ at: 126, text: 'Điều 3', size: 50, fill: G_ }, { at: 126, text: 'Nếu đổi thay, sẽ từ từ nhiều năm', size: 40, max: 40 }] }, { mood: 'neutral' }),
  S(127, 129, 'card', { kicker: 'VỚI CHỊ LAN', title: 'Câu hỏi thực tế', max: 20, size: 66, accent: M, bullets: [{ at: 128, text: 'Thêm lựa chọn nhanh, rẻ?', icon: 'coin', col: G_ }, { at: 129, text: 'Không phải khuyên đầu tư', icon: 'lock', col: R_ }] }, { mood: 'serious' }),
  S(130, 132, 'flow', { title: 'ĐÔ LA VÀ DẦU MỎ', nodes: [{ id: 'o', x: 180, y: 400, icon: 'factory', label: 'Dầu mỏ', at: 130, col: G_ }, { id: 'u', x: 540, y: 400, icon: 'coin', label: 'Đô la Mỹ', at: 131, col: B }, { id: 'p', x: 900, y: 400, icon: 'bag', label: 'Giá cả', at: 132, col: R_ }], edges: [{ from: 'o', to: 'u', at: 131, label: 'định giá' }, { from: 'u', to: 'p', at: 132, label: 'lan ra' }] }, { mood: 'think' }),
  S(133, 134, 'qbig', { icon: 'q', col: G_, lines: [{ at: 133, text: 'Vì sao giá dầu có thể làm cả thế giới khủng hoảng?', size: 42, max: 34 }, { at: 134, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA (135-138) =====
  S(135, 136, 'cta', { next: 'Vì sao giá dầu gây khủng hoảng?', nextAt: 135, likeAt: 135, subAt: 136, bellAt: 136 }, { mood: 'happy' }),
  S(137, 138, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', ep: 'TẬP 27 · BRICS VÀ ĐÔ LA', series: 'KINH TẾ THẾ GIỚI', epAt: 137 }, { mood: 'happy' }),
];
