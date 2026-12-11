// Scene plan for episode 19 (Việt Nam có thể trở thành trung tâm tài chính quốc tế không?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '19', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'boss', label: 'CHỊ MAI', col: '#e8833a' }, R: { cast: 'banker', label: 'NHÀ ĐẦU TƯ · NGÂN HÀNG', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một khoản chuyển tiền, ba cửa ải =====
  S(1, 3, 'card', { kicker: 'CHỊ MAI · TP.HCM', title: 'Cần vay 1 tỷ đồng', max: 20, size: 70, accent: G_, bullets: [{ at: 1, text: 'Công ty nhỏ xuất khẩu đồ gỗ', icon: 'factory', col: G_ }, { at: 2, text: 'Vay 1 tỷ để mở rộng xưởng', icon: 'coin', col: B }, { at: 3, text: 'Chị cần ba thứ', icon: 'q', col: M }] }, { mood: 'neutral' }),
  S(4, 6, 'list5', { items: [{ at: 4, icon: 'coin', col: G_, text: 'Vốn trong, ngoài nước' }, { at: 5, icon: 'scale', col: B, text: 'Hợp đồng, tranh chấp' }, { at: 6, icon: 'globe', col: M, text: 'Chuyển VND, ngoại tệ' }] }, { mood: 'think', tag: 'BA THỨ CẦN' }),
  S(7, 10, 'compare', { left: { at: 7, icon: 'cross', title: 'PHÍ 1%', sub: '10 triệu trên 1 tỷ', accent: R_ }, right: { at: 9, icon: 'check', title: 'PHÍ 0,5%', sub: 'Tiết kiệm 5 triệu đồng', accent: M }, mid: 'vs', midAt: 9, foot: 'Chỉ là con số giả định', footAt: 10 }, { mood: 'think' }),
  S(11, 14, 'flow', { title: 'BA THỨ CẦN LÀM DỄ HƠN', nodes: [
    { id: 'v', x: 200, y: 250, icon: 'coin', label: 'Vốn', at: 11, col: G_ }, { id: 'p', x: 540, y: 250, icon: 'scale', label: 'Pháp lý', at: 11, col: B }, { id: 'c', x: 880, y: 250, icon: 'globe', label: 'Chuyển tiền', at: 11, col: M },
    { id: 'h', x: 540, y: 660, icon: 'bank', label: 'Trung tâm tài chính', at: 12, col: V }],
    edges: [{ from: 'v', to: 'h', at: 12 }, { from: 'p', to: 'h', at: 12 }, { from: 'c', to: 'h', at: 12 }],
    badge: { at: 14, text: 'Mục tiêu có thực tế không?', col: G_ } }, { mood: 'think' }),
  S(15, 15, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 19 · TRUNG TÂM TC', series: 'KINH TẾ VIỆT NAM', epAt: 15 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Trung tâm tài chính quốc tế là gì =====
  S(16, 17, 'card', { kicker: 'ĐỊNH NGHĨA', title: 'Trung tâm tài chính quốc tế', max: 20, size: 60, accent: G_, bullets: [{ at: 16, text: 'Một thành phố hoặc một khu vực', icon: 'house', col: B }, { at: 17, text: 'Khách trong và ngoài nước', icon: 'globe', col: M }] }, { mood: 'neutral' }),
  S(18, 19, 'list5', { items: [{ at: 18, icon: 'bank', col: B, text: 'Ngân hàng, bảo hiểm' }, { at: 18, icon: 'coin', col: G_, text: 'Chứng khoán, quỹ' }, { at: 18, icon: 'scale', col: V, text: 'Luật sư · kiểm toán' }, { at: 18, icon: 'phone', col: M, text: 'Công nghệ tài chính' }, { at: 19, icon: 'globe', col: R_, text: 'Cùng phục vụ dòng vốn' }] }, { mood: 'neutral', tag: 'AI Ở ĐÓ' }),
  S(20, 21, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 20, text: 'Niu Oóc · Lân Đôn', size: 50, fill: G_, max: 26 }, { at: 20, text: 'Hồng Công · Xin-ga-po', size: 50, fill: B, max: 26 }, { at: 21, text: 'Mỗi nơi một thế mạnh riêng', size: 42, fill: M, max: 26 }] }, { mood: 'neutral' }),
  S(22, 25, 'list5', { items: [{ at: 22, icon: 'bank', col: G_, text: 'Niu Oóc: phố Wall' }, { at: 23, icon: 'shield', col: B, text: 'Lân Đôn: bảo hiểm' }, { at: 24, icon: 'globe', col: R_, text: 'Hồng Công: nối TQ' }, { at: 25, icon: 'coin', col: M, text: 'Xin-ga-po: cửa ngõ ĐNÁ' }] }, { mood: 'neutral', tag: '4 TRUNG TÂM' }),
  S(26, 27, 'qbig', { icon: 'lock', col: M, lines: [{ at: 26, text: 'Điểm chung: sự tin cậy', size: 48, fill: M, max: 24 }, { at: 27, text: 'Nhà đầu tư tin vào luật lệ và cách vận hành', size: 40, max: 26 }] }, { mood: 'serious' }),
  S(28, 29, 'card', { kicker: 'GFCI 38 · 25/09/2025', title: 'Bảng xếp hạng toàn cầu', max: 22, size: 56, accent: B, bullets: [{ at: 28, text: 'Z/Yen (Lân Đôn): 2 lần/năm', icon: 'doc', col: B }, { at: 29, text: 'Ấn bản 38: 120 trung tâm', icon: 'globe', col: G_ }] }, { mood: 'neutral' }),
  S(30, 31, 'card', { kicker: 'TOP 4 · GFCI 38', title: 'Bốn cái tên đứng đầu', max: 22, size: 56, accent: G_, bullets: [{ at: 30, text: 'Niu Oóc · Lân Đôn', icon: 'bank', col: G_ }, { at: 30, text: 'Hồng Công · Xin-ga-po', icon: 'bank', col: B }, { at: 31, text: 'Chỉ cách nhau 1 điểm', icon: 'scale', col: M }] }, { mood: 'think' }),
  S(32, 33, 'compare', { left: { at: 32, icon: 'person', title: 'KHẢO SÁT', sub: 'Ý kiến chuyên gia và nhiều chỉ số', accent: B }, right: { at: 33, icon: 'q', title: 'TƯƠNG ĐỐI', sub: 'Chỉ phản ánh nhận định chung', accent: R_ }, mid: 'vs', midAt: 33 }, { mood: 'serious' }),

  // ===== PHẦN 3 · Vì sao quan trọng =====
  S(34, 34, 'qbig', { icon: 'q', col: G_, lines: [{ at: 34, text: 'Vì sao các nước muốn có trung tâm tài chính?', size: 46, max: 24 }] }, { mood: 'think' }),
  S(35, 40, 'list5', { items: [{ at: 35, icon: 'coin', col: G_, text: 'Vốn: nhiều lựa chọn' }, { at: 37, icon: 'person', col: B, text: 'Việc làm thu nhập cao' }, { at: 39, icon: 'shield', col: M, text: 'Uy tín, nhân tài' }] }, { mood: 'neutral', tag: '3 LÝ DO' }),
  S(41, 42, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 41, text: 'Không tự xuất hiện', size: 54, fill: R_, max: 24 }, { at: 41, text: 'chỉ vì một quyết định hành chính', size: 40, max: 17 }, { at: 42, text: 'Cần điều kiện nền tảng', size: 46, fill: G_, max: 24 }] }, { mood: 'serious' }),
  S(43, 46, 'compare', { left: { at: 43, icon: 'check', title: 'CƠ HỘI', sub: 'Vốn, việc làm, uy tín', accent: M }, right: { at: 44, icon: 'balloon', title: 'RỦI RO', sub: 'Vốn vào nhanh, rút cũng nhanh', accent: R_ }, mid: 'vs', midAt: 44, foot: 'Có cả cơ hội lẫn chi phí', footAt: 46 }, { mood: 'think' }),

  // ===== PHẦN 4 · Điều kiện nền tảng =====
  S(47, 52, 'card', { kicker: 'ĐIỀU KIỆN 1', title: 'Thể chế và pháp lý', max: 22, size: 64, accent: B, bullets: [{ at: 47, text: 'Luật rõ ràng, ổn định, dự đoán', icon: 'scale', col: B }, { at: 50, text: 'Z/Yen: quan trọng hơn chi phí', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(53, 56, 'compare', { left: { at: 53, icon: 'scale', title: 'TRANH CHẤP', sub: 'Xử lý công bằng, nhanh chóng', accent: B }, right: { at: 55, icon: 'factory', title: 'HẠ TẦNG', sub: 'Văn phòng, thanh toán, lưu ký', accent: G_ }, mid: '+', midAt: 55, foot: 'Điều kiện 2 và 3', footAt: 53 }, { mood: 'neutral' }),
  S(57, 60, 'card', { kicker: 'ĐIỀU KIỆN 4 · 5 · 6', title: 'Ba điều kiện còn lại', max: 22, size: 60, accent: M, bullets: [{ at: 57, text: 'Nhân lực: tài chính, pháp lý', icon: 'person', col: B }, { at: 59, text: 'Thanh khoản: thị trường đủ lớn', icon: 'coin', col: G_ }, { at: 60, text: 'Tiền tệ: chuyển đổi thuận lợi', icon: 'globe', col: M }] }, { mood: 'neutral' }),
  S(61, 62, 'qbig', { icon: 'seed', col: G_, lines: [{ at: 61, text: 'Không xây xong trong vài năm', size: 46, max: 16 }, { at: 62, text: 'Uy tín tích lũy qua nhiều thập kỷ', size: 42, fill: G_, max: 18 }] }, { mood: 'serious' }),
  S(63, 64, 'compare', { left: { at: 63, icon: 'coin', title: 'ƯU ĐÃI', sub: 'Chỉ là điểm khởi đầu', accent: G_ }, right: { at: 64, icon: 'shield', title: 'MÔI TRƯỜNG', sub: 'Giữ chân nhà đầu tư lâu dài', accent: M }, mid: 'vs', midAt: 64 }, { mood: 'think' }),

  // ===== PHẦN 5 · Đồng tiền và dòng vốn =====
  S(65, 67, 'card', { kicker: 'ĐIỀU KIỆN KHÓ NHẤT', title: 'Tiền tệ và dòng vốn', max: 22, size: 64, accent: R_, bullets: [{ at: 65, text: 'Điều kiện thứ sáu: tiền tệ', icon: 'q', col: R_ }, { at: 66, text: 'VND chưa tự do chuyển đổi', icon: 'coin', col: G_ }, { at: 67, text: 'Ngoại tệ do NHNN quản lý', icon: 'gov', col: B }] }, { mood: 'serious' }),
  S(68, 70, 'qbig', { icon: 'gov', col: B, lines: [{ at: 68, text: 'NHNN: lựa chọn có tính toán', size: 46, max: 16 }, { at: 69, text: 'Cân bằng hội nhập và ổn định vĩ mô', size: 40, fill: M, max: 20 }, { at: 70, text: 'Lý do rất dễ hiểu', size: 46, fill: G_, max: 24 }] }, { mood: 'think' }),
  S(71, 74, 'compare', { left: { at: 71, icon: 'check', title: 'VỐN VÀO', sub: 'Hưởng lợi từ nguồn vốn lớn', accent: M }, right: { at: 72, icon: 'cross', title: 'VỐN ĐỔ RA', sub: 'Tỷ giá, thị trường biến động', accent: R_ }, mid: 'vs', midAt: 72, foot: 'Đánh đổi nhiều nước phải cân nhắc', footAt: 73 }, { mood: 'think' }),
  S(75, 77, 'qbig', { icon: 'house', col: G_, lines: [{ at: 75, text: 'Nền kinh tế như một ngôi nhà', size: 44, max: 16 }, { at: 76, text: 'Cửa sổ mở: không khí lưu thông', size: 40, fill: M, max: 18 }, { at: 77, text: 'Mở bao nhiêu? Lúc nào? Ở đâu?', size: 42, fill: G_, max: 16 }] }, { mood: 'think' }),
  S(78, 79, 'card', { kicker: 'THIẾT KẾ CỦA VIỆT NAM', title: 'Mở có giới hạn', max: 22, size: 54, accent: G_, bullets: [{ at: 78, text: 'Thử nghiệm trong phạm vi hẹp', icon: 'shield', col: B }, { at: 79, text: 'Không mở cả nền kinh tế', icon: 'lock', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 6 · Kế hoạch công bố =====
  S(80, 81, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 80, text: 'Việt Nam đã làm gì?', size: 60, fill: G_, max: 20 }, { at: 81, text: 'Những gì được công bố chính thức', size: 42, max: 22 }] }, { mood: 'think' }),
  S(82, 83, 'timeline', { title: 'NGHỊ QUYẾT 222/2025/QH15', items: [{ at: 82, date: '27/06/2025', text: 'Quốc hội thông qua nghị quyết', col: B }, { at: 83, date: '01/09/2025', text: 'Nghị quyết có hiệu lực', col: M }] }, { mood: 'neutral' }),
  S(84, 85, 'compare', { left: { at: 84, icon: 'bank', title: 'TP.HCM', sub: 'Địa điểm thứ nhất', accent: G_ }, right: { at: 84, icon: 'globe', title: 'ĐÀ NẴNG', sub: 'Địa điểm thứ hai', accent: B }, mid: '+', midAt: 84, foot: 'Chính phủ ban hành nghị định', footAt: 85 }, { mood: 'neutral' }),
  S(86, 89, 'timeline', { title: 'NGHỊ ĐỊNH 323/2025/NĐ-CP', items: [{ at: 86, date: '18/12/2025', text: 'Chính phủ ký nghị định', col: B }, { at: 87, date: 'CƠ CẤU', text: '1 hội đồng, 2 cơ quan điều hành', col: G_ }, { at: 88, date: '21/12/2025', text: 'Thủ tướng công bố thành lập', col: M }], badge: { at: 89, text: 'Một trung tâm, hai điểm đến', col: R_ } }, { mood: 'neutral' }),
  S(90, 92, 'card', { kicker: 'MỐC THỜI GIAN', title: 'Giai đoạn thử nghiệm', max: 22, size: 60, accent: R_, bullets: [{ at: 90, text: 'Chính phủ báo cáo Quốc hội', icon: 'gov', col: B }, { at: 91, text: 'Luật riêng chậm nhất 30/03/2034', icon: 'doc', col: G_ }, { at: 92, text: 'Thử nghiệm có thời hạn rõ ràng', icon: 'check', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Hai thành phố, hai định hướng =====
  S(93, 94, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 93, text: 'Hai thành phố, hai định hướng', size: 46, max: 16 }, { at: 94, text: 'Một trung tâm, hai điểm đến', size: 46, fill: G_, max: 16 }, { at: 94, text: 'Phân vai, không cạnh tranh nội bộ', size: 38, fill: M, max: 20 }] }, { mood: 'neutral' }),
  S(95, 97, 'compare', { left: { at: 95, icon: 'bank', title: 'TP.HCM', sub: 'Quy mô lớn: chứng khoán, quỹ', accent: G_ }, right: { at: 97, icon: 'seed', title: 'ĐÀ NẴNG', sub: 'Fintech, tài sản, tài chính xanh', accent: M }, mid: 'vs', midAt: 97 }, { mood: 'think' }),
  S(98, 100, 'card', { kicker: 'CƠ CHẾ ĐẶC BIỆT', title: 'Chính sách riêng', max: 22, size: 70, accent: B, bullets: [{ at: 98, text: 'Thuế, ngoại hối, lao động', icon: 'coin', col: G_ }, { at: 99, text: 'Tranh chấp: cơ chế riêng', icon: 'scale', col: B }, { at: 100, text: 'Chi tiết: các nghị định', icon: 'doc', col: M }] }, { mood: 'neutral' }),
  S(101, 101, 'qbig', { icon: 'seed', col: M, lines: [{ at: 101, text: 'Cho phép thử mô hình mới', size: 50, fill: M, max: 24 }, { at: 101, text: 'mà luật hiện hành chưa quy định', size: 40, max: 18 }, { at: 101, text: 'nhưng phải quản lý chặt chẽ', size: 40, fill: G_, max: 28 }] }, { mood: 'think' }),
  S(102, 103, 'timeline', { title: 'HOẠT ĐỘNG CHÍNH THỨC', items: [{ at: 102, date: '11/02/2026', text: 'TP.HCM bắt đầu hoạt động', col: G_ }, { at: 103, date: 'CÒN PHẢI ĐỢI', text: 'Bao nhiêu vốn? Cần thêm thời gian', col: R_ }] }, { mood: 'think' }),

  // ===== PHẦN 8 · Lợi thế và thách thức =====
  S(104, 107, 'card', { kicker: 'NHÌN CÂN BẰNG', title: 'Lợi thế của Việt Nam', max: 22, size: 60, accent: M, bullets: [{ at: 104, text: 'Kinh tế mở, hội nhập sâu', icon: 'globe', col: B }, { at: 106, text: 'Hai thành phố, lao động trẻ', icon: 'person', col: G_ }, { at: 107, text: 'Không gian thử nghiệm riêng', icon: 'seed', col: M }] }, { mood: 'happy' }),
  S(108, 108, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 108, text: 'Nhưng thách thức không nhỏ', size: 50, fill: R_, max: 16 }] }, { mood: 'serious' }),
  S(109, 117, 'list5', { items: [{ at: 109, icon: 'globe', col: R_, text: 'Cạnh tranh khu vực' }, { at: 111, icon: 'person', col: B, text: 'Nhân lực trình độ cao' }, { at: 114, icon: 'shield', col: G_, text: 'Niềm tin vào thể chế' }, { at: 116, icon: 'scale', col: M, text: 'Mở cửa và ổn định' }] }, { mood: 'serious', tag: '4 THÁCH THỨC' }),
  S(118, 118, 'qbig', { icon: 'q', col: G_, lines: [{ at: 118, text: 'Kết quả cuối cùng?', size: 54, fill: G_, max: 24 }, { at: 118, text: 'Chưa ai khẳng định trước', size: 44, max: 26 }] }, { mood: 'think' }),
  S(119, 121, 'compare', { left: { at: 119, icon: 'check', title: 'THỰC THI', sub: 'Nhất quán và minh bạch', accent: M }, right: { at: 120, icon: 'shield', title: 'RỦI RO', sub: 'Dòng vốn, an ninh tài chính', accent: R_ }, mid: 'vs', midAt: 120, foot: 'Cả hai góc nhìn đều hợp lý', footAt: 121 }, { mood: 'think' }),
  S(122, 123, 'card', { kicker: 'THEO DÕI THEO THỜI GIAN', title: 'Các tín hiệu cụ thể', max: 22, size: 54, accent: B, bullets: [{ at: 122, text: 'Số thành viên thực hoạt động', icon: 'person', col: B }, { at: 123, text: 'Chất lượng dịch vụ, niềm tin', icon: 'check', col: M }] }, { mood: 'neutral' }),

  // ===== PHẦN 9 · Ảnh hưởng đến bạn =====
  S(124, 127, 'card', { kicker: 'QUAY LẠI VỚI CHỊ MAI', title: 'Nếu trung tâm hiệu quả', max: 22, size: 60, accent: G_, bullets: [{ at: 124, text: 'Thêm lựa chọn vốn, pháp lý', icon: 'coin', col: G_ }, { at: 126, text: 'Chi phí hợp lý hơn', icon: 'check', col: M }, { at: 127, text: 'Thêm việc làm cho người trẻ', icon: 'person', col: B }] }, { mood: 'happy' }),
  S(128, 129, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 128, text: 'Không phải phép màu', size: 56, fill: R_, max: 22 }, { at: 129, text: 'Không tự động làm vay vốn dễ dàng', size: 40, max: 18 }, { at: 129, text: 'Giá cả, thu nhập không đổi ngay', size: 40, fill: G_, max: 18 }] }, { mood: 'serious' }),
  S(130, 132, 'flow', { title: 'TÁC ĐỘNG ĐẾN NGƯỜI DÂN', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'bank', label: 'Trung tâm', at: 130, col: G_ }, { id: 'b', x: 540, y: 400, icon: 'factory', label: 'Việc làm, dịch vụ', at: 130, col: B }, { id: 'c', x: 880, y: 400, icon: 'person', label: 'Người dân', at: 131, col: M }],
    edges: [{ from: 'a', to: 'b', at: 130, label: 'gián tiếp' }, { from: 'b', to: 'c', at: 131, label: 'chậm' }],
    badge: { at: 132, text: 'Cần giám sát để hạn chế rủi ro', col: R_ } }, { mood: 'serious' }),
  S(133, 134, 'qbig', { icon: 'q', col: G_, lines: [{ at: 133, text: 'Làm được hay không?', size: 54, max: 22 }, { at: 133, text: 'Chưa có câu trả lời chắc chắn', size: 42, fill: R_, max: 18 }, { at: 134, text: 'Có kế hoạch, có mốc thời gian', size: 42, fill: M, max: 16 }] }, { mood: 'think' }),
  S(135, 137, 'card', { kicker: 'VIDEO TIẾP THEO', title: '10 năm tới của kinh tế', max: 22, size: 56, accent: G_, bullets: [{ at: 135, text: 'Kinh tế VN 10 năm tới ra sao?', icon: 'q', col: G_ }, { at: 137, text: 'Công nghiệp, công nghệ, dân số', icon: 'factory', col: B }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(138, 139, 'cta', { next: '10 năm tới kinh tế Việt Nam?', nextAt: 138, likeAt: 138, subAt: 139, bellAt: 139 }, { mood: 'happy' }),
  S(140, 141, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 140 }, { mood: 'happy' }),
];
