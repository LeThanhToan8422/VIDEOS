// Scene plan for episode 26 = video 36 (Vì sao đồng USD trở thành đồng tiền quyền lực nhất thế giới?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '26', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'engineer', label: 'ANH KHOA', col: '#e8833a' }, R: { cast: 'governor', label: 'NHÀ KINH TẾ', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một hợp đồng bằng đô la =====
  S(1, 4, 'card', { kicker: 'ANH KHOA · BÌNH DƯƠNG', title: 'Máy nhập từ Đức', max: 20, size: 66, accent: G_, bullets: [{ at: 1, text: 'Xưởng cơ khí nhỏ', icon: 'factory', col: G_ }, { at: 2, text: 'Mua máy từ nhà cung cấp Đức', icon: 'coin', col: B }, { at: 3, text: 'Họ đòi trả bằng đô la Mỹ', icon: 'q', col: M }] }, { mood: 'neutral' }),
  S(5, 7, 'compare', { left: { at: 5, icon: 'doc', title: '100.000 USD', sub: 'Hợp đồng (giả định)', accent: B }, right: { at: 6, icon: 'cross', title: 'USD +3%', sub: 'Phải bỏ thêm 3.000 USD', accent: R_ }, mid: 'vs', midAt: 6, foot: 'Máy vẫn y nguyên', footAt: 7 }, { mood: 'think' }),
  S(8, 11, 'qbig', { icon: 'q', col: G_, lines: [{ at: 8, text: 'Mỹ không có mặt', size: 56, fill: G_, max: 28 }, { at: 9, text: 'trong giao dịch này', size: 44, max: 34 }, { at: 10, text: 'Máy, xưởng đều không ở Mỹ', size: 40, fill: B, max: 34 }, { at: 11, text: 'Vì sao đô la chen vào giữa?', size: 44, fill: R_, max: 34 }] }, { mood: 'think' }),
  S(12, 15, 'timeline', { title: 'ĐƯỜNG ĐI CỦA ĐÔ LA', items: [{ at: 12, date: '1944', text: 'Hội nghị Bretton Woods ở Mỹ', col: B }, { at: 13, date: '1971', text: 'Nixon ngừng đổi đô la ra vàng', col: G_ }, { at: 14, date: 'NGÀY NAY', text: 'Thương mại, tài chính, niềm tin', col: M }], badge: { at: 15, text: 'Hãy cùng tìm hiểu', col: R_ } }, { mood: 'neutral' }),
  S(16, 16, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 26 · ĐỒNG USD', series: 'KINH TẾ THẾ GIỚI', epAt: 16 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Đồng tiền quyền lực là gì =====
  S(17, 19, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 17, text: 'Đồng tiền quyền lực?', size: 56, fill: G_, max: 28 }, { at: 18, text: 'Không phải nước giàu nhất', size: 42, fill: R_, max: 34 }, { at: 19, text: 'Mà là mức độ được sử dụng', size: 42, fill: M, max: 34 }] }, { mood: 'think' }),
  S(20, 23, 'list5', { items: [{ at: 20, icon: 'globe', col: R_, text: 'Tiền quốc tế: 3 việc' }, { at: 21, icon: 'doc', col: G_, text: 'Định giá, ghi hợp đồng' }, { at: 22, icon: 'phone', col: B, text: 'Phương tiện thanh toán' }, { at: 23, icon: 'lock', col: M, text: 'Nơi cất giữ giá trị' }] }, { mood: 'neutral', tag: 'BA VAI TRÒ' }),
  S(24, 26, 'card', { kicker: 'BIS · KHẢO SÁT 2022', title: 'Thị trường ngoại hối', max: 22, size: 60, accent: B, bullets: [{ at: 24, text: 'Đô la đứng đầu cả ba việc', icon: 'coin', col: G_ }, { at: 25, text: 'Có mặt trong ~88% giao dịch', icon: 'globe', col: B }, { at: 26, text: 'Mỗi giao dịch có 2 đồng tiền', icon: 'scale', col: M }] }, { mood: 'neutral' }),
  S(27, 29, 'card', { kicker: 'IMF · ECB · ƯỚC TÍNH', title: 'Dự trữ và hóa đơn', max: 22, size: 60, accent: G_, bullets: [{ at: 27, text: 'Dự trữ ngoại hối: ~57%', icon: 'bank', col: B }, { at: 28, text: 'Hóa đơn xuất khẩu: ~40%', icon: 'doc', col: G_ }, { at: 29, text: 'Hãy so với quy mô kinh tế', icon: 'q', col: M }] }, { mood: 'neutral' }),
  S(30, 32, 'compare', { left: { at: 30, icon: 'factory', title: 'KINH TẾ MỸ', sub: '~26% sản lượng thế giới (2024)', accent: B }, right: { at: 31, icon: 'coin', title: 'ĐỒNG ĐÔ LA', sub: 'Phần dùng lớn hơn nhiều', accent: G_ }, mid: 'vs', midAt: 31, foot: 'Câu hỏi đặt ra: vì sao?', footAt: 32 }, { mood: 'think' }),

  // ===== PHẦN 3 · Thế giới trước đô la thống trị =====
  S(33, 35, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 33, text: 'Thế giới trước năm 1944', size: 54, fill: G_, max: 28 }, { at: 34, text: 'Nhiều nước gắn tiền với vàng', size: 42, max: 34 }, { at: 35, text: 'Ai cũng biết một đồng đổi bao nhiêu vàng', size: 38, fill: M, max: 34 }] }, { mood: 'neutral' }),
  S(36, 38, 'flow', { title: 'HỖN LOẠN TIỀN TỆ', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'factory', label: 'Chiến tranh', at: 36, col: R_ }, { id: 'b', x: 540, y: 400, icon: 'coin', label: 'Bỏ vàng, hạ giá', at: 37, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'lock', label: 'Thuế quan', at: 37, col: B }],
    edges: [{ from: 'a', to: 'b', at: 37 }, { from: 'b', to: 'c', at: 37 }],
    badge: { at: 38, text: 'Thương mại bị co lại', col: R_ } }, { mood: 'serious' }),
  S(39, 40, 'card', { kicker: 'CUỐI CHIẾN TRANH', title: 'Cần luật chơi chung', max: 20, size: 64, accent: M, bullets: [{ at: 39, text: 'Tránh lặp lại hỗn loạn', icon: 'shield', col: B }, { at: 40, text: 'Tiền ổn định hơn', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(41, 44, 'compare', { left: { at: 41, icon: 'cross', title: 'CHÂU ÂU · Á', sub: 'Chiến tranh tàn phá', accent: R_ }, right: { at: 42, icon: 'factory', title: 'NƯỚC MỸ', sub: 'Nhà máy còn nguyên', accent: M }, mid: 'vs', midAt: 43, foot: 'Mỹ nắm phần lớn vàng tiền tệ', footAt: 43 }, { mood: 'think' }),

  // ===== PHẦN 4 · Bretton Woods =====
  S(45, 46, 'timeline', { title: 'BRETTON WOODS · 1944', items: [{ at: 45, date: 'THÁNG 7/1944', text: 'Đại biểu 44 quốc gia họp', col: B }, { at: 46, date: 'NEW HAMPSHIRE', text: 'Khu nghỉ dưỡng vùng núi ở Mỹ', col: G_ }] }, { mood: 'neutral' }),
  S(47, 49, 'flow', { title: 'HỆ THỐNG BRETTON WOODS', nodes: [
    { id: 'v', x: 540, y: 250, icon: 'coin', label: 'Vàng · 35 USD/oz', at: 47, col: G_ }, { id: 'd', x: 540, y: 520, icon: 'bank', label: 'Đô la Mỹ', at: 47, col: B }, { id: 'o', x: 540, y: 790, icon: 'globe', label: 'Tiền các nước ±1%', at: 48, col: M }],
    edges: [{ from: 'v', to: 'd', at: 47 }, { from: 'd', to: 'o', at: 48 }],
    badge: { at: 49, text: 'Đô la ở trung tâm', col: G_ } }, { mood: 'neutral' }),
  S(50, 51, 'card', { kicker: 'HAI TỔ CHỨC MỚI', title: 'Còn tồn tại đến nay', max: 22, size: 60, accent: B, bullets: [{ at: 50, text: 'Hội nghị lập hai tổ chức', icon: 'gov', col: B }, { at: 51, text: 'IMF: hỗ trợ khi thiếu USD', icon: 'shield', col: G_ }, { at: 51, text: 'World Bank: tái thiết', icon: 'factory', col: M }] }, { mood: 'neutral' }),
  S(52, 55, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 52, text: 'Cả thế giới cần đô la', size: 52, fill: G_, max: 28 }, { at: 53, text: 'Muốn buôn bán phải có đô la', size: 40, max: 34 }, { at: 54, text: 'Kiếm từ xuất khẩu, giữ dự trữ', size: 38, fill: B, max: 34 }, { at: 55, text: 'Đô la thành nền tảng hệ thống', size: 40, fill: M, max: 34 }] }, { mood: 'neutral' }),
  S(56, 57, 'card', { kicker: 'CAM KẾT CỦA MỸ', title: 'Đổi đô la ra vàng', max: 22, size: 60, accent: R_, bullets: [{ at: 56, text: 'Giữ giá 35 USD mỗi ao-xơ', icon: 'lock', col: G_ }, { at: 57, text: 'Một cam kết khó duy trì', icon: 'q', col: R_ }] }, { mood: 'serious' }),

  // ===== PHẦN 5 · 1971 =====
  S(58, 59, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 58, text: 'Mâu thuẫn trong hệ thống', size: 50, fill: R_, max: 28 }, { at: 59, text: 'Thế giới cần ngày càng nhiều đô la', size: 42, max: 34 }] }, { mood: 'serious' }),
  S(60, 61, 'compare', { left: { at: 60, icon: 'coin', title: 'ĐÔ LA RA NGOÀI', sub: 'Qua nhập khẩu, chi tiêu, đầu tư', accent: B }, right: { at: 61, icon: 'lock', title: 'VÀNG MỸ', sub: 'Không tăng theo kịp', accent: R_ }, mid: 'vs', midAt: 61 }, { mood: 'think' }),
  S(62, 63, 'card', { kicker: 'NGHỊCH LÝ TRIFFIN', title: 'Robert Triffin', max: 22, size: 70, accent: G_, bullets: [{ at: 62, text: 'Nêu vấn đề từ cuối 1950', icon: 'doc', col: B }, { at: 63, text: 'Gọi là nghịch lý Triffin', icon: 'q', col: G_ }] }, { mood: 'neutral' }),
  S(64, 65, 'qbig', { icon: 'bank', col: R_, lines: [{ at: 64, text: 'Cuối thập niên 1960', size: 48, fill: G_, max: 28 }, { at: 64, text: 'Đô la ngoài nước nhiều hơn vàng Mỹ', size: 40, max: 34 }, { at: 65, text: 'Nhiều nước đòi đổi lấy vàng', size: 42, fill: R_, max: 34 }] }, { mood: 'serious' }),
  S(66, 68, 'timeline', { title: 'NGÀY 15/8/1971', items: [{ at: 66, date: '15/08/1971', text: 'Nixon ngừng đổi đô la ra vàng', col: R_ }, { at: 67, date: 'KÈM THEO', text: 'Thuế phụ thu 10% hàng nhập khẩu', col: G_ }, { at: 68, date: 'GỌI LÀ', text: 'Tạm thời, nhưng không quay lại', col: B }] }, { mood: 'serious' }),
  S(69, 70, 'compare', { left: { at: 69, icon: 'cross', title: 'HỆ THỐNG CŨ', sub: 'Sụp đổ, chuyển sang thả nổi', accent: R_ }, right: { at: 70, icon: 'q', title: 'KỲ VỌNG', sub: 'Đô la sẽ mất vị thế', accent: B }, mid: 'vs', midAt: 70 }, { mood: 'think' }),
  S(71, 72, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 71, text: 'Điều đó không xảy ra', size: 54, fill: R_, max: 28 }, { at: 72, text: 'Vì sao đô la vẫn đứng vững?', size: 46, fill: G_, max: 34 }] }, { mood: 'think' }),

  // ===== PHẦN 6 · Thương mại quốc tế =====
  S(73, 76, 'card', { kicker: 'LÝ DO THỨ NHẤT', title: 'Hiệu ứng mạng lưới', max: 22, size: 62, accent: B, bullets: [{ at: 73, text: 'Thói quen thành chuẩn', icon: 'seed', col: M }, { at: 75, text: 'Ai cũng đã quen đô la', icon: 'globe', col: B }, { at: 76, text: 'Đơn giản nhất, rẻ nhất', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(77, 79, 'flow', { title: 'HỢP ĐỒNG CỦA ANH KHOA', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'person', label: 'Anh Khoa', at: 77, col: G_ }, { id: 'b', x: 540, y: 400, icon: 'factory', label: 'Nhà cung cấp Đức', at: 77, col: B }, { id: 'c', x: 880, y: 400, icon: 'bag', label: 'Linh kiện', at: 78, col: M }],
    edges: [{ from: 'a', to: 'b', at: 77, label: 'tính USD' }, { from: 'b', to: 'c', at: 78, label: 'cũng USD' }],
    badge: { at: 79, text: 'Đỡ lệch giá thu chi', col: G_ } }, { mood: 'think' }),
  S(80, 81, 'card', { kicker: 'GOPINATH VÀ CỘNG SỰ', title: 'Đồng tiền thống trị', max: 22, size: 60, accent: G_, bullets: [{ at: 80, text: 'Giá thường ghi bằng một tiền', icon: 'doc', col: B }, { at: 81, text: 'Phần USD lớn hơn phần Mỹ', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(82, 83, 'compare', { left: { at: 82, icon: 'coin', title: 'USD + EURO', sub: 'Trên 80% hóa đơn thương mại', accent: G_ }, right: { at: 83, icon: 'globe', title: 'NHÂN DÂN TỆ', sub: 'Dưới 2% hóa đơn', accent: R_ }, mid: 'vs', midAt: 83, foot: 'Cơ cấu khá ổn định (IMF 2025)', footAt: 82 }, { mood: 'neutral' }),
  S(84, 85, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 84, text: 'Dầu mỏ, hàng hóa', size: 52, fill: G_, max: 28 }, { at: 84, text: 'chủ yếu định giá bằng đô la', size: 40, max: 34 }, { at: 85, text: 'Nước nhập năng lượng cần đô la', size: 40, fill: M, max: 34 }] }, { mood: 'neutral' }),
  S(86, 87, 'card', { kicker: 'HIỆU ỨNG MẠNG LƯỚI', title: 'Khó bị thay thế', max: 22, size: 64, accent: M, bullets: [{ at: 86, text: 'Đã thành chuẩn mực', icon: 'check', col: M }, { at: 87, text: 'Càng đông càng hữu ích', icon: 'person', col: B }] }, { mood: 'neutral' }),

  // ===== PHẦN 7 · Thị trường tài chính và niềm tin =====
  S(88, 92, 'list5', { items: [{ at: 88, icon: 'bank', col: B, text: 'Thị trường sâu, rộng' }, { at: 89, icon: 'shield', col: M, text: 'An toàn, rút được ngay' }, { at: 90, icon: 'coin', col: G_, text: 'Trái phiếu Mỹ, rất lớn' }, { at: 91, icon: 'scale', col: B, text: 'Luật lệ ổn định' }, { at: 92, icon: 'doc', col: R_, text: 'Giải quyết tranh chấp' }] }, { mood: 'neutral', tag: 'LÝ DO THỨ HAI' }),
  S(93, 95, 'qbig', { icon: 'shield', col: G_, lines: [{ at: 93, text: 'Vai trò người cứu hộ', size: 54, fill: G_, max: 28 }, { at: 94, text: 'Năm 2008: Fed mở đường hoán đổi', size: 40, max: 34 }, { at: 95, text: 'Ngân hàng trung ương có đô la để cho vay', size: 38, fill: M, max: 34 }] }, { mood: 'think' }),
  S(96, 97, 'compare', { left: { at: 96, icon: 'bank', title: 'THÁNG 12/2008', sub: 'Đỉnh hơn 580 tỷ USD', accent: B }, right: { at: 97, icon: 'globe', title: 'NĂM 2020', sub: 'Đỉnh khoảng 449 tỷ USD', accent: G_ }, mid: 'vs', midAt: 97, foot: 'Đường hoán đổi của Fed', footAt: 96 }, { mood: 'neutral' }),
  S(98, 99, 'card', { kicker: 'THEO NHIỀU NHÀ KINH TẾ', title: 'Người cho vay cuối cùng', max: 30, size: 46, accent: G_, bullets: [{ at: 98, text: 'Của hệ thống toàn cầu', icon: 'gov', col: B }, { at: 99, text: 'Khủng hoảng: cần đô la', icon: 'balloon', col: R_ }] }, { mood: 'serious' }),
  S(100, 101, 'qbig', { icon: 'lock', col: M, lines: [{ at: 100, text: 'Tất cả gộp thành niềm tin', size: 50, fill: M, max: 28 }, { at: 101, text: 'Đổi được, giữ được, dùng được', size: 40, fill: G_, max: 34 }] }, { mood: 'serious' }),

  // ===== PHẦN 8 · Đặc quyền và cái giá =====
  S(102, 103, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 102, text: 'Không chỉ có lợi ích', size: 54, fill: G_, max: 28 }, { at: 103, text: 'Có đặc quyền, và cả tranh cãi', size: 42, fill: R_, max: 34 }] }, { mood: 'think' }),
  S(104, 105, 'card', { kicker: 'PHÁP · NĂM 1965', title: 'Đặc quyền quá mức', max: 22, size: 62, accent: G_, bullets: [{ at: 104, text: 'Bộ trưởng Tài chính Pháp', icon: 'gov', col: B }, { at: 105, text: 'Mỹ vay dễ, thường rẻ hơn', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(106, 109, 'list5', { items: [{ at: 106, icon: 'cross', col: R_, text: 'Cái giá không nhỏ' }, { at: 107, icon: 'bank', col: B, text: 'Giữ nhiều dự trữ USD' }, { at: 108, icon: 'gov', col: G_, text: 'Chịu tác động từ Fed' }, { at: 109, icon: 'balloon', col: M, text: 'Vay nợ USD, vốn nhạy' }] }, { mood: 'serious', tag: 'CÁC NƯỚC KHÁC' }),
  S(110, 110, 'qbig', { icon: 'gov', col: B, lines: [{ at: 110, text: 'Mỹ cũng có góc nhìn riêng', size: 50, fill: B, max: 28 }] }, { mood: 'think' }),
  S(111, 112, 'compare', { left: { at: 111, icon: 'scale', title: 'NGHĨA VỤ', sub: 'Hỗ trợ khi thế giới thiếu USD', accent: B }, right: { at: 112, icon: 'factory', title: 'XUẤT KHẨU', sub: 'Đô la mạnh, khó cạnh tranh', accent: R_ }, mid: 'vs', midAt: 112 }, { mood: 'think' }),
  S(113, 115, 'card', { kicker: 'MỐI LO KHÁC', title: 'Trừng phạt tài chính', max: 22, size: 62, accent: R_, bullets: [{ at: 113, text: 'Dùng đô la để trừng phạt', icon: 'lock', col: R_ }, { at: 114, text: 'Một số nước đa dạng hóa', icon: 'globe', col: B }, { at: 115, text: 'Chưa thống nhất lợi, hại', icon: 'q', col: G_ }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Liệu đô la có bị thay thế =====
  S(116, 117, 'qbig', { icon: 'q', col: G_, lines: [{ at: 116, text: 'Đô la sắp bị thay thế?', size: 54, fill: G_, max: 28 }, { at: 117, text: 'Chậm hơn nhiều người tưởng', size: 40, max: 34 }] }, { mood: 'think' }),
  S(118, 119, 'compare', { left: { at: 118, icon: 'bank', title: 'NĂM 1999', sub: '~71% dự trữ toàn cầu', accent: B }, right: { at: 118, icon: 'coin', title: 'GẦN ĐÂY', sub: '~57% đến 59% (IMF)', accent: G_ }, mid: 'vs', midAt: 118, foot: 'Giảm chậm, chưa tới 1 điểm/năm', footAt: 119 }, { mood: 'neutral' }),
  S(120, 120, 'qbig', { icon: 'globe', col: M, lines: [{ at: 120, text: 'Tiền rời đô la', size: 50, fill: M, max: 28 }, { at: 120, text: 'chia sang nhiều đồng nhỏ', size: 42, max: 34 }, { at: 120, text: 'không chỉ một đối thủ', size: 40, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(121, 122, 'compare', { left: { at: 121, icon: 'globe', title: 'EURO', sub: 'Chưa có trái phiếu chung', accent: B }, right: { at: 122, icon: 'lock', title: 'NHÂN DÂN TỆ', sub: 'Chưa tự do chuyển đổi', accent: R_ }, mid: 'vs', midAt: 122 }, { mood: 'think' }),
  S(123, 125, 'card', { kicker: 'BÀI HỌC LỊCH SỬ', title: 'Không có gì vĩnh viễn', max: 22, size: 58, accent: G_, bullets: [{ at: 123, text: 'Vị thế đô la không vĩnh viễn', icon: 'balloon', col: R_ }, { at: 124, text: 'Bảng Anh từng giữ vị thế', icon: 'bank', col: B }, { at: 125, text: 'Thay đổi tiền tệ rất chậm', icon: 'seed', col: M }] }, { mood: 'neutral' }),
  S(126, 129, 'flow', { title: 'QUAY LẠI VỚI ANH KHOA', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'person', label: 'Anh Khoa', at: 126, col: G_ }, { id: 'b', x: 540, y: 400, icon: 'q', label: 'Không cần đoán USD', at: 127, col: B }, { id: 'c', x: 880, y: 400, icon: 'shield', label: 'Hiểu rủi ro tỷ giá', at: 128, col: M }],
    edges: [{ from: 'a', to: 'b', at: 127 }, { from: 'b', to: 'c', at: 128 }],
    badge: { at: 129, text: 'Bài học thực tế', col: G_ } }, { mood: 'happy' }),
  S(130, 132, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 130, text: 'Quyền lực không do Mỹ ra lệnh', size: 44, fill: G_, max: 34 }, { at: 131, text: 'Lịch sử, thương mại, tài chính, niềm tin', size: 38, max: 34 }, { at: 132, text: 'Không phải lời khuyên đầu tư', size: 40, fill: R_, max: 34 }] }, { mood: 'serious' }),
  S(133, 134, 'card', { kicker: 'VIDEO TIẾP THEO', title: 'BRICS và trật tự mới', max: 22, size: 60, accent: G_, bullets: [{ at: 133, text: 'Các nước muốn thay đổi gì?', icon: 'q', col: G_ }, { at: 134, text: 'Làm được gì, còn vướng gì?', icon: 'globe', col: B }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(135, 136, 'cta', { next: 'BRICS và trật tự kinh tế mới', nextAt: 135, likeAt: 135, subAt: 136, bellAt: 136 }, { mood: 'happy' }),
  S(137, 138, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', ep: 'TẬP 26 · ĐỒNG USD', series: 'KINH TẾ THẾ GIỚI', epAt: 137 }, { mood: 'happy' }),
];
