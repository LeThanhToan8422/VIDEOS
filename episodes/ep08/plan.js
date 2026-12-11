// Scene plan for episode 08 (Thẻ tín dụng). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '08', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ',
  hosts: { L: { cast: 'borrower', label: 'CHỦ THẺ', col: '#e8833a' }, R: { cast: 'banker', label: 'NGÂN HÀNG', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Ngân hàng cho dùng tiền trước, họ lấy gì? =====
  S(1, 4, 'phone', { title: 'THẺ TÍN DỤNG CỦA CHỊ MAI', msgs: [
    { at: 1, who: 'QUẸT THẺ', text: 'Điện thoại 20.000.000 đ', col: G_ },
    { at: 2, who: 'CUỐI THÁNG', text: 'Trả đúng 20.000.000 đ', col: B },
    { at: 3, who: 'LÃI PHẢI TRẢ', text: '0 đ', col: M },
    { at: 4, who: 'HOÀN TIỀN', text: 'Còn được tặng lại một chút', col: G_ }] }, { mood: 'happy' }),
  S(5, 7, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 5, text: 'Ngân hàng làm từ thiện?', size: 46, max: 26 }, { at: 6, text: 'Không phải vậy', size: 56, fill: R_, max: 20 }, { at: 7, text: 'Thẻ tín dụng: mảng kinh doanh lớn', size: 40, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(8, 10, 'compare', { left: { at: 8, icon: 'check', title: 'TRẢ ĐÚNG HẠN', sub: 'Trả theo cách họ không nhìn thấy', accent: M }, right: { at: 10, icon: 'cross', title: 'KHÔNG TRẢ HẾT', sub: 'Phần còn lại đến từ họ', accent: R_ }, foot: 'Vậy tiền đó đến từ đâu?', footAt: 8 }, { mood: 'think' }),
  S(11, 11, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 08 · THẺ TÍN DỤNG', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ', epAt: 11 }, { mood: 'happy' }),

  // ===== PHẦN 2 · Thẻ tín dụng là gì, một cú quẹt đi qua ai =====
  S(12, 15, 'card', { kicker: 'THEO QUY ĐỊNH CỦA NHNN', title: 'Thẻ tín dụng', max: 20, size: 80, accent: G_, bullets: [{ at: 14, text: 'Giao dịch trong hạn mức tín dụng đã cấp', icon: 'card', col: G_ }, { at: 15, text: 'Theo thỏa thuận với tổ chức phát hành', icon: 'doc', col: B }] }, { mood: 'neutral' }),
  S(16, 18, 'qbig', { icon: 'card', col: G_, lines: [{ at: 16, text: 'Một khoản vay có sẵn trong ví', size: 44, max: 30 }, { at: 17, text: 'Không tiêu tiền của mình', size: 44, fill: B, max: 28 }, { at: 18, text: 'Tiêu tiền ngân hàng, trong hạn mức', size: 40, fill: G_, max: 35 }] }, { mood: 'neutral' }),
  S(19, 24, 'timeline', { title: 'THẺ TÍN DỤNG RA ĐỜI', items: [{ at: 20, date: '1950', text: 'Diners Club (Mỹ): trả đủ cuối tháng', col: B }, { at: 22, date: '1958', text: 'BankAmericard: 60.000 thẻ gửi sẵn', col: G_ }, { at: 23, date: 'FRESNO, CALIFORNIA', text: 'Khách được trả dần, chịu lãi phần nợ', col: M }], badge: { at: 24, text: 'Mốc có thể khác giữa các tài liệu', col: R_ } }, { mood: 'neutral' }),
  S(25, 26, 'qbig', { icon: 'card', col: B, lines: [{ at: 25, text: 'Bên trong một cú quẹt thẻ', size: 46, max: 26 }, { at: 26, text: 'Vài giây · 5 bên tham gia', size: 50, fill: G_, max: 26 }] }, { mood: 'think' }),
  S(27, 36, 'list5', { items: [{ at: 27, icon: 'person', col: M, text: 'Chủ thẻ: chính là bạn' }, { at: 28, icon: 'bag', col: G_, text: 'Cửa hàng chấp nhận thẻ' }, { at: 29, icon: 'bank', col: B, text: 'NH thanh toán (acquirer)' }, { at: 32, icon: 'bank', col: R_, text: 'NH phát hành (issuer)' }, { at: 34, icon: 'globe', col: V, text: 'Mạng lưới: Visa, Mastercard' }] }, { mood: 'serious', tag: '5 BÊN' }),
  S(37, 38, 'card', { kicker: 'NHNN PHÂN VAI TƯƠNG TỰ', title: '3 vai trò riêng', max: 20, size: 70, accent: B, bullets: [{ at: 37, text: 'Tổ chức phát hành thẻ', icon: 'bank', col: R_ }, { at: 38, text: 'Tổ chức thanh toán thẻ · chuyển mạch thẻ', icon: 'globe', col: B }] }, { mood: 'serious', tag: 'QUY ĐỊNH' }),
  S(39, 44, 'flow', { title: 'DÒNG CHẢY CỦA MỘT CÚ QUẸT', nodes: [
    { id: 'me', x: 200, y: 250, icon: 'person', label: 'Chủ thẻ', at: 39, col: M }, { id: 'sh', x: 540, y: 250, icon: 'bag', label: 'Cửa hàng', at: 39, col: G_ }, { id: 'aq', x: 880, y: 250, icon: 'bank', label: 'NH thanh toán', at: 39, col: B },
    { id: 'nw', x: 880, y: 660, icon: 'globe', label: 'Mạng lưới thẻ', at: 39, col: V }, { id: 'is', x: 200, y: 660, icon: 'bank', label: 'NH phát hành', at: 39, col: R_ }],
    edges: [{ from: 'me', to: 'sh', at: 40, label: 'quẹt thẻ' }, { from: 'sh', to: 'aq', at: 41, label: 'yêu cầu' }, { from: 'aq', to: 'nw', at: 41, label: 'chuyển' }, { from: 'nw', to: 'is', at: 41, label: 'chuyển' }, { from: 'is', to: 'me', at: 43, label: 'chấp thuận', dash: true, col: M }],
    badge: { at: 42, text: 'Kiểm tra: hợp lệ, hạn mức', col: G_ } }, { mood: 'think' }),
  S(45, 47, 'qbig', { icon: 'coin', col: R_, lines: [{ at: 45, text: 'Tiền thật chưa chạy ngay', size: 44, max: 28 }, { at: 46, text: 'Bù trừ, quyết toán diễn ra sau', size: 40, fill: B, max: 32 }, { at: 47, text: 'Cửa hàng KHÔNG nhận đủ tiền', size: 46, fill: R_, max: 28 }] }, { mood: 'shock' }),

  // ===== PHẦN 3 · Phí giao dịch =====
  S(48, 50, 'qbig', { icon: 'bag', col: G_, lines: [{ at: 48, text: 'Món hàng 1 triệu đồng', size: 46, max: 26 }, { at: 49, text: 'Cửa hàng không nhận đủ 1 triệu', size: 42, fill: R_, max: 30 }, { at: 50, text: 'Họ trả phí chiết khấu thương mại', size: 38, fill: G_, max: 32 }] }, { mood: 'think' }),
  S(51, 55, 'list5', { items: [{ at: 51, icon: 'coin', col: G_, text: 'Phí liên ngân hàng (lớn nhất)' }, { at: 54, icon: 'bank', col: B, text: 'Phí của NH thanh toán' }, { at: 55, icon: 'globe', col: V, text: 'Phí của mạng lưới thẻ' }] }, { mood: 'neutral', tag: 'PHÍ CHIẾT KHẤU' }),
  S(56, 58, 'card', { kicker: 'VÍ DỤ CỦA FED · 100 USD', title: '70–90% LÀ INTERCHANGE', max: 24, size: 48, accent: G_, bullets: [{ at: 57, text: 'NH phát hành giữ 1,70 USD', icon: 'bank', col: R_ }, { at: 58, text: 'NH thanh toán 0,40 · mạng lưới 0,10', icon: 'globe', col: B }, { at: 58, text: 'Cửa hàng nhận 97,80 USD', icon: 'bag', col: G_ }] }, { mood: 'serious' }),
  S(59, 61, 'acct', { title: 'CHIA 1 TRIỆU ĐỒNG (MINH HỌA)', cards: [
    { at: 59, x: 300, y: 280, icon: 'bank', title: 'NH phát hành', b0: 0, b1: 17000, changeAt: 59, col: R_, numCol: R_ },
    { at: 60, x: 780, y: 280, icon: 'bank', title: 'NH thanh toán', b0: 0, b1: 4000, changeAt: 60, col: B, numCol: B },
    { at: 60, x: 300, y: 640, icon: 'globe', title: 'Mạng lưới', b0: 0, b1: 1000, changeAt: 60, col: V, numCol: V },
    { at: 60, x: 780, y: 640, icon: 'bag', title: 'Cửa hàng nhận', b0: 0, b1: 978000, changeAt: 60, col: G_, numCol: G_ }],
    badge: { at: 61, text: 'Mức phí thực tế thay đổi', col: G_ } }, { mood: 'think' }),
  S(62, 63, 'compare', { left: { at: 62, icon: 'person', title: 'CHỊ MAI', sub: 'Trả đúng hạn, 0 đồng lãi', accent: M }, right: { at: 63, icon: 'bag', title: 'CỬA HÀNG', sub: 'Là bên trả phí mỗi cú quẹt', accent: R_ }, mid: '→', midAt: 63 }, { mood: 'think' }),
  S(64, 67, 'flow', { title: 'HOÀN TIỀN ĐẾN TỪ ĐÂU?', nodes: [{ id: 's', x: 180, y: 400, icon: 'bag', label: 'Cửa hàng', at: 64, col: G_ }, { id: 'i', x: 540, y: 400, icon: 'bank', label: 'NH phát hành', at: 65, col: R_ }, { id: 'm', x: 900, y: 400, icon: 'person', label: 'Chủ thẻ', at: 66, col: M }], edges: [{ from: 's', to: 'i', at: 65, label: 'phí liên NH' }, { from: 'i', to: 'm', at: 66, label: 'hoàn tiền' }], badge: { at: 67, text: 'Hoàn tiền = phí chia lại', col: M } }, { mood: 'neutral' }),

  // ===== PHẦN 4 · Miễn lãi =====
  S(68, 70, 'card', { kicker: 'ĐIỀU HẤP DẪN NHẤT', title: 'Thời gian miễn lãi', max: 22, size: 64, accent: M, bullets: [{ at: 69, text: 'Từ chốt sao kê đến ngày đến hạn', icon: 'doc', col: B }, { at: 70, text: 'Trả hết dư nợ → thường không phải trả lãi', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(71, 72, 'compare', { left: { at: 71, icon: 'doc', title: 'Ở MỸ', sub: 'Sao kê đến tay ≥ 21 ngày trước hạn', accent: B }, right: { at: 72, icon: 'bank', title: 'Ở VIỆT NAM', sub: 'Do từng ngân hàng quy định', accent: G_ }, foot: 'Đọc điều khoản của chính thẻ bạn', footAt: 72 }, { mood: 'think' }),
  S(73, 75, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 73, text: 'Một điều kiện nhiều người bỏ qua', size: 40, max: 32 }, { at: 74, text: 'Miễn lãi chỉ khi trả HẾT số dư', size: 44, fill: M, max: 31 }, { at: 75, text: 'Trả thiếu → có thể mất miễn lãi', size: 42, fill: R_, max: 32 }] }, { mood: 'serious' }),
  S(76, 77, 'card', { kicker: 'KHI TRẢ THIẾU', title: 'Mất ân hạn', max: 20, size: 80, accent: R_, bullets: [{ at: 76, text: 'Lãi tính từ ngày mua, không phải ngày đến hạn', icon: 'cross', col: R_ }, { at: 77, text: 'Mất ân hạn tháng này, cả tháng sau', icon: 'balloon', col: G_ }] }, { mood: 'worried' }),
  S(78, 81, 'acct', { title: 'VÍ DỤ GIẢ ĐỊNH · LÃI 24%/NĂM', cards: [
    { at: 79, x: 540, y: 300, icon: 'card', title: 'Chị Mai mua hàng', b0: 5000000, col: B, numCol: G_ },
    { at: 80, x: 540, y: 660, icon: 'coin', title: 'Lãi 30 ngày', b0: 0, b1: 98600, changeAt: 81, col: R_, numCol: R_ }],
    badge: { at: 80, text: '5 triệu × 24% × 30 / 365', col: G_ } }, { mood: 'think' }),
  S(82, 85, 'card', { kicker: 'MỘT CÁI BẪY KHÁC', title: 'Rút tiền mặt', max: 20, size: 80, accent: R_, bullets: [{ at: 83, text: 'Miễn lãi thường chỉ cho mua sắm', icon: 'bag', col: B }, { at: 84, text: 'Lãi tính ngay từ ngày rút, kèm phí', icon: 'coin', col: R_ }, { at: 85, text: 'NHNN có giới hạn riêng: kiểm tra quy định', icon: 'gov', col: G_ }] }, { mood: 'serious' }),

  // ===== PHẦN 5 · Ngân hàng kiếm tiền từ đâu =====
  S(86, 87, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 86, text: 'Ngân hàng phát hành có 3 nguồn thu', size: 40, max: 36 }, { at: 87, text: 'Nguồn 1: phí liên ngân hàng', size: 44, fill: G_, max: 28 }] }, { mood: 'neutral' }),
  S(88, 91, 'compare', { left: { at: 88, icon: 'card', title: 'THẺ TÍN DỤNG', sub: 'Không thế chấp, nợ xấu cao → lãi cao', accent: R_ }, right: { at: 90, icon: 'house', title: 'VAY CÓ ĐẢM BẢO', sub: 'Có tài sản, rủi ro thấp → lãi thấp', accent: M }, foot: 'Nguồn 2: lãi trên dư nợ', footAt: 88 }, { mood: 'think' }),
  S(92, 92, 'card', { kicker: 'NGUỒN 3', title: 'Các loại phí', max: 20, size: 80, accent: B, bullets: [{ at: 92, text: 'Thường niên · chậm thanh toán', icon: 'doc', col: B }, { at: 92, text: 'Rút tiền mặt · đổi ngoại tệ', icon: 'coin', col: G_ }] }, { mood: 'neutral' }),
  S(93, 97, 'acct', { title: 'MỸ 2022 (CFPB)', cards: [
    { at: 95, x: 300, y: 300, icon: 'coin', title: 'Tiền lãi', b0: 105, unit: 'usd', col: R_, numCol: R_ },
    { at: 95, x: 780, y: 300, icon: 'doc', title: 'Tiền phí', b0: 25, unit: 'usd', col: B, numCol: B },
    { at: 97, x: 540, y: 660, icon: 'cross', title: 'Phí chậm trả', b0: 14.5, unit: 'usd', col: G_, numCol: G_ }],
    badge: { at: 96, text: 'Tổng cộng ≈ 130 tỷ USD', col: G_ } }, { mood: 'shock' }),
  S(98, 101, 'timeline', { title: 'TIỀN LÃI CỦA CÔNG TY THẺ MỸ', items: [{ at: 98, date: 'NĂM 2022', text: 'Lãi ≈ 105 tỷ USD', col: B }, { at: 99, date: 'NĂM 2024', text: 'Lãi ≈ 160 tỷ USD', col: R_ }, { at: 100, date: 'VÌ SAO TĂNG', text: 'Nhiều chủ thẻ, lãi cao, dư nợ lớn', col: G_ }], badge: { at: 101, text: 'Số liệu Mỹ, không phải Việt Nam', col: M } }, { mood: 'serious' }),
  S(102, 105, 'compare', { left: { at: 102, icon: 'cross', title: 'KHÔNG TRẢ HẾT', sub: 'Chiếm phần rất lớn lãi và phí', accent: R_ }, right: { at: 103, icon: 'check', title: 'TRẢ HẾT MỖI THÁNG', sub: 'Hưởng phần lớn điểm thưởng', accent: M }, foot: 'Mô hình dựa nhiều vào người không trả hết', footAt: 105 }, { mood: 'think' }),

  // ===== PHẦN 6 · Bẫy thanh toán tối thiểu =====
  S(106, 107, 'qbig', { icon: 'lock', col: R_, glow: R_, lines: [{ at: 106, text: 'Phần nguy hiểm nhất', size: 48, max: 26 }, { at: 107, text: 'BẪY THANH TOÁN TỐI THIỂU', size: 46, fill: R_, max: 24 }] }, { mood: 'serious' }),
  S(108, 111, 'phone', { title: 'SAO KÊ THẺ TÍN DỤNG', msgs: [
    { at: 108, who: 'MỘT CON SỐ NHỎ', text: 'Thanh toán tối thiểu', col: G_ },
    { at: 109, who: 'TRẢ ĐỦ SỐ NÀY', text: 'Không bị phí chậm trả', col: M },
    { at: 110, who: 'NHƯNG', text: 'Không có nghĩa là hết nợ', col: R_ },
    { at: 111, who: 'PHẦN LỚN NỢ', text: 'Hoãn sang tháng sau, kèm lãi', col: R_ }] }, { mood: 'serious' }),
  S(112, 117, 'card', { kicker: 'VÍ DỤ GIẢ ĐỊNH', title: 'Chị Mai nợ 20 triệu', max: 22, size: 56, accent: G_, bullets: [{ at: 115, text: 'Lãi 24%/năm = 2% mỗi tháng', icon: 'coin', col: R_ }, { at: 116, text: 'Tối thiểu: 5% dư nợ, không dưới 100.000 đ', icon: 'doc', col: B }, { at: 117, text: 'Không tiêu thêm, không phí thêm', icon: 'lock', col: M }] }, { mood: 'neutral' }),
  S(118, 122, 'acct', { title: 'THÁNG THỨ NHẤT', cards: [
    { at: 118, x: 300, y: 280, icon: 'coin', title: 'Lãi 2%', b0: 400000, col: R_, numCol: R_ },
    { at: 119, x: 780, y: 280, icon: 'card', title: 'Trả tối thiểu 5%', b0: 1000000, col: B, numCol: B },
    { at: 120, x: 540, y: 640, icon: 'doc', title: 'Dư nợ', b0: 20000000, b1: 19400000, changeAt: 122, col: G_, numCol: G_ }],
    badge: { at: 121, text: 'Chỉ 600.000 đ giảm nợ gốc', col: R_ } }, { mood: 'think' }),
  S(123, 126, 'acct', { title: 'THÁNG THỨ HAI', cards: [
    { at: 123, x: 300, y: 280, icon: 'coin', title: 'Lãi', b0: 388000, col: R_, numCol: R_ },
    { at: 124, x: 780, y: 280, icon: 'card', title: 'Trả tối thiểu', b0: 970000, col: B, numCol: B },
    { at: 125, x: 540, y: 640, icon: 'doc', title: 'Dư nợ', b0: 19400000, b1: 18818000, changeAt: 125, col: G_, numCol: G_ }],
    badge: { at: 126, text: 'Nợ gốc giảm ngày càng chậm', col: R_ } }, { mood: 'worried' }),
  S(127, 128, 'qbig', { icon: 'q', col: R_, lines: [{ at: 127, text: 'Cứ trả đúng mức tối thiểu', size: 44, max: 28 }, { at: 128, text: '≈ 102 tháng, tức 8,5 năm', size: 52, fill: R_, max: 24 }] }, { mood: 'shock' }),
  S(129, 131, 'card', { kicker: 'TRẢ TỐI THIỂU 20 TRIỆU NỢ', title: 'Đắt hơn khoảng 63%', max: 22, size: 56, accent: R_, bullets: [{ at: 129, text: 'Món đồ ban đầu: 20 triệu', icon: 'card', col: B }, { at: 129, text: 'Tiền lãi: khoảng 12,6 triệu', icon: 'coin', col: R_ }, { at: 130, text: 'Tổng đã trả: khoảng 32,6 triệu', icon: 'doc', col: G_ }] }, { mood: 'shock' }),
  S(132, 136, 'compare', { left: { at: 132, icon: 'cross', title: 'TRẢ TỐI THIỂU', sub: 'Lãi khoảng 12,6 triệu · 8,5 năm', accent: R_ }, right: { at: 133, icon: 'check', title: '2 TRIỆU/THÁNG', sub: 'Lãi khoảng 2,5 triệu · 12 tháng', accent: M }, foot: 'Chênh nhau ≈ 10 triệu tiền lãi', footAt: 136 }, { mood: 'think' }),
  S(137, 138, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 137, text: 'Mỗi ngân hàng tính một kiểu', size: 42, max: 30 }, { at: 138, text: 'Trả tối thiểu = con đường dài và ĐẮT nhất', size: 40, fill: R_, max: 32 }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Thẻ ghi nợ vs tín dụng =====
  S(139, 142, 'compare', { left: { at: 141, icon: 'card', title: 'THẺ GHI NỢ', sub: 'Trong số tiền có trong tài khoản', accent: B }, right: { at: 142, icon: 'card', title: 'THẺ TÍN DỤNG', sub: 'Trong hạn mức ngân hàng cấp', accent: R_ }, mid: 'vs', midAt: 142, foot: 'Hai loại thẻ trông giống hệt nhau', footAt: 139 }, { mood: 'think' }),
  S(143, 149, 'acct', { title: 'KHÁC BIỆT CỐT LÕI: TIỀN CỦA AI?', cards: [
    { at: 144, x: 290, y: 400, icon: 'person', title: 'Thẻ ghi nợ', sub: 'Trừ ngay · hết tiền là hết', b0: 5000000, b1: 4000000, changeAt: 145, col: B, numCol: B },
    { at: 147, x: 790, y: 400, icon: 'bank', title: 'Thẻ tín dụng', sub: 'Tiền ngân hàng, trả sau', b0: 0, b1: -1000000, changeAt: 147, col: R_, numCol: R_ }],
    badge: { at: 149, text: 'Trả thiếu thì mất lãi', col: R_ } }, { mood: 'think' }),
  S(150, 153, 'compare', { left: { at: 150, icon: 'check', title: 'ƯU ĐIỂM', sub: 'Lịch sử tín dụng, hoàn tiền', accent: M }, right: { at: 151, icon: 'balloon', title: 'RỦI RO', sub: 'Quẹt thẻ không như đưa tiền ra', accent: R_ }, foot: 'Không loại nào tốt hơn tuyệt đối', footAt: 153 }, { mood: 'think' }),
  S(154, 154, 'qbig', { icon: 'q', col: G_, lines: [{ at: 154, text: 'Công cụ thanh toán, hay một khoản vay?', size: 44, max: 28 }] }, { mood: 'think' }),
  S(155, 158, 'compare', { left: { at: 156, icon: 'shield', title: 'TÍN DỤNG (MỸ)', sub: 'Chủ thẻ chịu tối đa 50 USD', accent: M }, right: { at: 157, icon: 'cross', title: 'GHI NỢ (MỸ)', sub: 'Tùy báo nhanh hay chậm, thiệt hại có thể lớn hơn', accent: R_ }, foot: 'Ở Việt Nam: xem điều khoản, quy định tra soát', footAt: 158 }, { mood: 'serious', tag: 'GIAN LẬN' }),

  // ===== PHẦN 8 · Dùng thẻ an toàn =====
  S(159, 162, 'card', { kicker: 'TRÁNH NGUỒN LÃI', title: 'Hiểu số trên sao kê', max: 22, size: 54, accent: G_, bullets: [{ at: 161, text: 'Số tối thiểu: chỉ để tránh bị phạt', icon: 'cross', col: R_ }, { at: 162, text: 'Số dư cuối kỳ: số cần trả để không mất lãi', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(163, 165, 'card', { kicker: 'THỨ HAI', title: 'Biết chắc sẽ trả đủ', max: 22, size: 56, accent: B, bullets: [{ at: 164, text: 'Thẻ không phải thu nhập thêm', icon: 'coin', col: R_ }, { at: 165, text: 'Là tiền của tháng sau, tiêu trước', icon: 'doc', col: B }] }, { mood: 'serious' }),
  S(166, 169, 'list5', { items: [{ at: 166, icon: 'cross', col: R_, text: 'Tránh rút tiền mặt' }, { at: 167, icon: 'phone', col: B, text: 'Nhắc nhở hoặc trả tự động' }, { at: 168, icon: 'doc', col: G_, text: 'Đọc kỹ biểu phí, đừng nhìn quà' }] }, { mood: 'neutral', tag: 'NGUYÊN TẮC 3-5' }),
  S(170, 172, 'card', { kicker: 'VỀ AN TOÀN', title: 'Giữ kín thông tin thẻ', max: 22, size: 52, accent: M, bullets: [{ at: 171, text: 'Số thẻ, mã xác minh, OTP, mật khẩu', icon: 'lock', col: M }, { at: 172, text: 'Ngân hàng thật không hỏi OTP qua điện thoại', icon: 'phone', col: R_ }] }, { mood: 'serious' }),
  S(173, 175, 'phone', { title: 'ỨNG DỤNG NGÂN HÀNG', msgs: [
    { at: 173, who: 'NHẬP THẺ', text: 'Chỉ trên web, ứng dụng đáng tin', col: M },
    { at: 174, who: 'THÔNG BÁO GIAO DỊCH', text: 'Thẻ ****: -3.500.000 đ', col: G_ },
    { at: 175, who: 'KHOẢN CHI LẠ?', text: 'Báo ngân hàng ngay', col: R_ }] }, { mood: 'serious' }),
  S(176, 177, 'qbig', { icon: 'bank', col: G_, lines: [{ at: 176, text: 'Thẻ sinh ra để ngân hàng có lời', size: 42, max: 32 }, { at: 177, text: 'Lợi nhuận đến từ CỬA HÀNG, không từ túi bạn', size: 40, fill: M, max: 32 }] }, { mood: 'neutral' }),

  // ===== PHẦN 9 · Kết luận =====
  S(178, 184, 'list5', { items: [{ at: 179, icon: 'card', col: B, text: 'Một cú quẹt: 5 bên' }, { at: 180, icon: 'coin', col: G_, text: 'Ngân hàng thu từ 3 nguồn' }, { at: 181, icon: 'check', col: M, text: 'Miễn lãi: phải trả hết' }, { at: 182, icon: 'lock', col: R_, text: 'Tối thiểu: bẫy kéo dài nợ' }, { at: 184, icon: 'balloon', col: V, text: '8,5 năm, lãi 12,6 triệu' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(185, 187, 'qbig', { icon: 'card', col: G_, lines: [{ at: 185, text: 'Thẻ tín dụng là công cụ', size: 46, max: 26 }, { at: 186, text: 'Dùng đúng: tiện và an toàn', size: 42, fill: M, max: 30 }, { at: 187, text: 'Dùng sai: khoản vay đắt nhất', size: 42, fill: R_, max: 30 }] }, { mood: 'serious' }),
  S(188, 190, 'flow', { title: 'TIỀN ĐI GIỮA CÁC QUỐC GIA', nodes: [{ id: 'a', x: 200, y: 400, icon: 'bank', label: 'Ngân hàng của bạn', at: 188, col: B }, { id: 'b', x: 880, y: 400, icon: 'globe', label: 'Ngân hàng nước ngoài', at: 190, col: M }], edges: [{ from: 'a', to: 'b', at: 189, label: 'bay qua biên giới?', dash: true, col: G_ }] }, { mood: 'think' }),
  S(191, 192, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 191, text: 'SWIFT là gì?', size: 80, fill: G_, max: 14 }, { at: 192, text: 'Video tiếp theo', size: 50, fill: M }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(193, 194, 'cta', { next: 'SWIFT là gì? Tiền đi giữa các nước', nextAt: 193, likeAt: 193, subAt: 194, bellAt: 194 }, { mood: 'happy' }),
  S(195, 196, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ', epAt: 195 }, { mood: 'happy' }),
];
