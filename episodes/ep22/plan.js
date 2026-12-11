// Scene plan for episode 22 (FED là gì? Vì sao một quyết định của FED làm cả thế giới chao đảo?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '22', series: 'KINH TẾ THẾ GIỚI',
  hosts: { L: { cast: 'boss', label: 'ANH HÙNG · CHỦ XƯỞNG', col: '#e8833a' }, R: { cast: 'governor', label: 'NGÂN HÀNG TRUNG ƯƠNG', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Một cuộc họp ở Washington, một hóa đơn ở Bình Dương =====
  S(1, 4, 'card', { kicker: 'ANH HÙNG · BÌNH DƯƠNG', title: 'Nhập hạt nhựa bằng USD', max: 20, size: 64, accent: G_, bullets: [{ at: 1, text: 'Công ty nhựa gia dụng', icon: 'factory', col: G_ }, { at: 2, text: 'Nhân vật giả định', icon: 'q', col: B }, { at: 3, text: 'Trả bằng đô la Mỹ', icon: 'coin', col: M }, { at: 4, text: 'Mỗi lô 100.000 USD', icon: 'bag', col: R_ }] }, { mood: 'neutral' }),
  S(5, 7, 'flow', { title: 'CUỘC HỌP Ở WASHINGTON', nodes: [
    { id: 'f', x: 200, y: 300, icon: 'gov', label: 'FED, Mỹ', at: 5, col: B }, { id: 'b', x: 880, y: 300, icon: 'factory', label: 'Bình Dương', at: 5, col: G_ }],
    edges: [{ from: 'f', to: 'b', at: 6, label: '12.000 km', dash: true }],
    badge: { at: 7, text: 'Anh chưa từng đến đó', col: R_ } }, { mood: 'think' }),
  S(8, 9, 'compare', { left: { at: 8, icon: 'coin', title: 'TỶ GIÁ CŨ', sub: '25.000 đồng mỗi USD', accent: B }, right: { at: 9, icon: 'cross', title: 'TỶ GIÁ MỚI', sub: '25.750 đồng, tăng 3%', accent: R_ }, mid: 'vs', midAt: 9, foot: 'Chỉ là con số giả định', footAt: 9 }, { mood: 'think', tag: 'GIẢ ĐỊNH' }),
  S(10, 12, 'bars', { title: 'LÔ HÀNG 100.000 USD', max: 3000e6, bars: [{ at: 10, v: 2500e6, label: 'Trước', col: B }, { at: 10, v: 2575e6, label: 'Sau', col: R_ }], badge: { at: 10, text: '+75 triệu đồng', col: R_ } }, { mood: 'shock' }),
  S(13, 15, 'qbig', { icon: 'q', col: G_, lines: [{ at: 13, text: 'FED là ai?', size: 60, fill: G_, max: 20 }, { at: 14, text: 'Vì sao một cuộc họp ở Mỹ làm rung chuyển thế giới?', size: 38, max: 30 }, { at: 15, text: 'Và Việt Nam chịu tác động ra sao?', size: 40, fill: M, max: 34 }] }, { mood: 'think' }),
  S(16, 16, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 22 · FED LÀ GÌ?', series: 'KINH TẾ THẾ GIỚI', epAt: 16 }, { mood: 'happy' }),

  // ===== PHẦN 2 · FED là gì và ai ra quyết định =====
  S(17, 18, 'card', { kicker: 'ĐỊNH NGHĨA', title: 'FED là gì?', max: 20, size: 70, accent: G_, bullets: [{ at: 17, text: 'Ngân hàng trung ương Mỹ', icon: 'gov', col: B }, { at: 18, text: 'Lập ngày 23/12/1913', icon: 'doc', col: G_ }] }, { mood: 'neutral' }),
  S(19, 20, 'flow', { title: 'HỆ THỐNG DỰ TRỮ LIÊN BANG', nodes: [
    { id: 'h', x: 540, y: 250, icon: 'gov', label: 'Hội đồng thống đốc', at: 19, col: G_ },
    { id: 'r1', x: 200, y: 650, icon: 'bank', label: 'Khu vực', at: 20, col: B }, { id: 'r2', x: 540, y: 650, icon: 'bank', label: 'Khu vực', at: 20, col: B }, { id: 'r3', x: 880, y: 650, icon: 'bank', label: 'Khu vực', at: 20, col: B }],
    edges: [{ from: 'h', to: 'r1', at: 20 }, { from: 'h', to: 'r2', at: 20 }, { from: 'h', to: 'r3', at: 20 }],
    badge: { at: 20, text: '12 ngân hàng khu vực', col: M } }, { mood: 'neutral' }),
  S(21, 22, 'card', { kicker: 'HỘI ĐỒNG THỐNG ĐỐC', title: '7 thành viên', max: 20, size: 70, accent: B, bullets: [{ at: 21, text: 'Tổng thống đề cử', icon: 'person', col: B }, { at: 21, text: 'Thượng viện phê chuẩn', icon: 'check', col: M }, { at: 21, text: 'Nhiệm kỳ 14 năm', icon: 'scale', col: G_ }, { at: 22, text: 'Ít chịu áp lực chính trị', icon: 'shield', col: R_ }] }, { mood: 'neutral' }),
  S(23, 26, 'list5', { items: [{ at: 23, icon: 'gov', col: G_, text: 'FOMC: ủy ban lãi suất' }, { at: 24, icon: 'person', col: B, text: '7 thống đốc' }, { at: 25, icon: 'bank', col: M, text: 'Chủ tịch Niu Oóc' }, { at: 25, icon: 'bank', col: V, text: '4 chủ tịch luân phiên' }, { at: 26, icon: 'doc', col: R_, text: 'Họp 8+ lần mỗi năm' }] }, { mood: 'neutral', tag: 'FOMC · 12 PHIẾU' }),
  S(27, 28, 'compare', { left: { at: 27, icon: 'person', title: 'VIỆC LÀM', sub: 'Việc làm tối đa', accent: M }, right: { at: 27, icon: 'coin', title: 'GIÁ CẢ', sub: 'Ổn định, mục tiêu 2%', accent: G_ }, mid: '+', midAt: 27, foot: 'Mục tiêu 2% từ 1/2012', footAt: 28 }, { mood: 'neutral', tag: 'NHIỆM VỤ KÉP' }),
  S(29, 32, 'qbig', { icon: 'globe', col: R_, lines: [{ at: 29, text: 'Chữ "Mỹ" nằm trong nhiệm vụ', size: 44, fill: R_, max: 30 }, { at: 30, text: 'Trách nhiệm: việc làm, giá cả của người Mỹ', size: 38, max: 34 }, { at: 31, text: 'Không có dòng nào lo cho Việt Nam', size: 38, fill: B, max: 34 }, { at: 32, text: 'Gốc rễ của mọi câu chuyện', size: 42, fill: G_, max: 34 }] }, { mood: 'serious' }),

  // ===== PHẦN 3 · Lãi suất của FED hoạt động ra sao =====
  S(33, 36, 'card', { kicker: 'CÔNG CỤ SỐ MỘT', title: 'Lãi suất của FED', max: 20, size: 66, accent: B, bullets: [{ at: 33, text: 'Công cụ nổi tiếng nhất', icon: 'coin', col: G_ }, { at: 34, text: 'Ngân hàng Mỹ vay qua đêm', icon: 'bank', col: B }, { at: 35, text: 'Đặt khoảng mục tiêu', icon: 'scale', col: M }, { at: 36, text: 'Giữ lãi suất trong khoảng', icon: 'check', col: R_ }] }, { mood: 'neutral' }),
  S(37, 39, 'flow', { title: 'SÓNG LAN KHẮP THỊ TRƯỜNG', nodes: [
    { id: 'f', x: 540, y: 250, icon: 'gov', label: 'Lãi suất FED', at: 37, col: G_ },
    { id: 'a', x: 200, y: 650, icon: 'house', label: 'Vay nhà, xe', at: 38, col: B }, { id: 'b', x: 540, y: 650, icon: 'card', label: 'Thẻ tín dụng', at: 38, col: M }, { id: 'c', x: 880, y: 650, icon: 'coin', label: 'Tiết kiệm', at: 39, col: R_ }],
    edges: [{ from: 'f', to: 'a', at: 38 }, { from: 'f', to: 'b', at: 38 }, { from: 'f', to: 'c', at: 39 }],
    badge: { at: 39, text: 'Cả cổ phiếu, trái phiếu', col: V } }, { mood: 'think' }),
  S(40, 42, 'compare', { left: { at: 40, icon: 'cross', title: 'LÃI TĂNG', sub: 'Vay đắt, chi tiêu giảm, lạm phát dịu', accent: B }, right: { at: 42, icon: 'check', title: 'LÃI GIẢM', sub: 'Tiền rẻ, kinh tế được kích thích', accent: M }, mid: 'vs', midAt: 42, foot: 'Quá tay: lạm phát quay lại', footAt: 42 }, { mood: 'think' }),
  S(43, 46, 'card', { kicker: 'KHÔNG CÓ THUỐC MIỄN PHÍ', title: 'Hai mặt của lãi suất', max: 20, size: 60, accent: R_, bullets: [{ at: 44, text: 'Tăng mạnh: mất việc làm', icon: 'cross', col: R_ }, { at: 45, text: 'Giảm lâu: bong bóng giá', icon: 'balloon', col: G_ }, { at: 46, text: 'Tác động đến chậm', icon: 'q', col: B }] }, { mood: 'serious' }),
  S(47, 48, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 47, text: 'Một ví dụ điển hình', size: 54, fill: G_, max: 20 }, { at: 48, text: 'Cuối thập niên 70: lạm phát rất cao', size: 40, fill: R_, max: 34 }] }, { mood: 'think' }),
  S(49, 52, 'timeline', { title: 'THỜI KỲ VOLCKER', gap: 190, items: [{ at: 49, date: 'CHỦ TỊCH FED', text: 'Ông Paul Volcker', col: B }, { at: 50, date: '1980 – 1981', text: 'Lãi suất gần 20%', col: R_ }, { at: 51, date: '1981 – 1982', text: 'Suy thoái nặng, thất nghiệp cao', col: G_ }], badge: { at: 52, text: 'Cái giá của liều thuốc mạnh', col: R_ } }, { mood: 'serious' }),

  // ===== PHẦN 4 · Vì sao quyết định vượt ra ngoài nước Mỹ =====
  S(53, 54, 'qbig', { icon: 'coin', col: G_, lines: [{ at: 53, text: 'Sức ảnh hưởng đến từ đâu?', size: 46, max: 34 }, { at: 54, text: 'Từ đồng tiền FED quản lý: đô la Mỹ', size: 42, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(55, 57, 'gauge', { at: 55, v0: 0, v1: 0.88, moveAt: 56, dur: 2.2, label: '88% giao dịch', sub: 'Ngoại hối có USD, BIS tháng 4/2022', badge: { at: 57, text: '7,5 nghìn tỷ USD mỗi ngày', col: G_ } }, { mood: 'neutral' }),
  S(58, 60, 'card', { kicker: 'IMF · CUỐI NĂM 2024', title: 'USD trong dự trữ', max: 20, size: 66, accent: B, bullets: [{ at: 58, text: 'Ngoại tệ ngân hàng TW giữ', icon: 'bank', col: B }, { at: 59, text: 'Khoảng 58% tổng dự trữ', icon: 'coin', col: G_ }, { at: 60, text: 'Chỉ là mức xấp xỉ', icon: 'q', col: R_ }] }, { mood: 'neutral' }),
  S(61, 62, 'list5', { items: [{ at: 61, icon: 'bag', col: G_, text: 'Thanh toán hàng hóa' }, { at: 62, icon: 'globe', col: B, text: 'Đơn vị đi vay toàn cầu' }] }, { mood: 'neutral', tag: 'USD DÙNG ĐỂ' }),
  S(63, 65, 'qbig', { icon: 'scale', col: M, lines: [{ at: 63, text: 'Lãi suất FED không chỉ của riêng Mỹ', size: 42, max: 40 }, { at: 64, text: 'Giá tham chiếu của đồng tiền số một', size: 40, fill: G_, max: 40 }, { at: 65, text: 'Đổi một chỗ, đổi khắp nơi', size: 44, fill: M, max: 40 }] }, { mood: 'think' }),

  // ===== PHẦN 5 · Dòng vốn đổi chiều =====
  S(66, 68, 'flow', { title: 'KHI LÃI SUẤT MỸ THẤP', nodes: [
    { id: 'i', x: 540, y: 250, icon: 'person', label: 'Nhà đầu tư', at: 66, col: G_ },
    { id: 'u', x: 200, y: 650, icon: 'bank', label: 'Mỹ: lãi thấp', at: 67, col: B }, { id: 'e', x: 880, y: 650, icon: 'globe', label: 'Nước mới nổi', at: 67, col: M }],
    edges: [{ from: 'i', to: 'u', at: 67, dash: true, coins: false }, { from: 'i', to: 'e', at: 68, label: 'vốn chảy vào' }],
    badge: { at: 68, text: 'Đồng tiền mạnh lên', col: M } }, { mood: 'think' }),
  S(69, 71, 'compare', { left: { at: 69, icon: 'bank', title: 'MỸ: LÃI CAO', sub: 'USD hấp dẫn, được xem là an toàn', accent: B }, right: { at: 71, icon: 'cross', title: 'ĐỒNG KHÁC', sub: 'Chịu áp lực mất giá', accent: R_ }, mid: '+', midAt: 71, foot: 'Một phần vốn quay về Mỹ', footAt: 70 }, { mood: 'serious' }),
  S(72, 74, 'card', { kicker: 'HAI HỆ QUẢ', title: 'Khi USD mạnh lên', max: 20, size: 66, accent: R_, bullets: [{ at: 73, text: 'Tăng lãi suất giữ vốn', icon: 'coin', col: G_ }, { at: 74, text: 'Nợ USD nặng hơn', icon: 'cross', col: R_ }] }, { mood: 'serious' }),
  S(75, 77, 'timeline', { title: 'CƠN HOẢNG LOẠN 2013', gap: 200, items: [{ at: 75, date: 'NĂM 2013', text: 'Một ví dụ nổi tiếng', col: B }, { at: 76, date: 'T5/2013 · BERNANKE', text: 'Có thể giảm mua trái phiếu', col: G_ }, { at: 77, date: 'NGAY SAU ĐÓ', text: 'Vốn đảo chiều khỏi nước mới nổi', col: R_ }] }, { mood: 'shock' }),
  S(78, 79, 'list5', { items: [{ at: 78, icon: 'globe', col: G_, text: 'Brazil' }, { at: 79, icon: 'globe', col: B, text: 'Ấn Độ' }, { at: 79, icon: 'globe', col: M, text: 'Indonesia' }, { at: 79, icon: 'globe', col: R_, text: 'Thổ Nhĩ Kỳ' }, { at: 79, icon: 'globe', col: V, text: 'Nam Phi' }] }, { mood: 'neutral', tag: '5 NƯỚC MONG MANH' }),
  S(80, 82, 'compare', { left: { at: 80, icon: 'cross', title: 'BỊ ẢNH HƯỞNG', sub: 'Cả nước nền tảng tốt cũng chịu tác động', accent: R_ }, right: { at: 82, icon: 'shield', title: 'CHỊU TỐT', sub: 'Dự trữ dồi dào, ít nợ ngoại tệ', accent: M }, mid: 'vs', midAt: 82, foot: 'Các nghiên cứu chưa thống nhất', footAt: 80 }, { mood: 'think' }),

  // ===== PHẦN 6 · Chu kỳ tăng lãi suất gần đây =====
  S(83, 84, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 83, text: 'Nhìn lại giai đoạn gần đây', size: 46, max: 34 }, { at: 84, text: 'Sau đại dịch, Mỹ lạm phát cao', size: 42, fill: R_, max: 34 }] }, { mood: 'think' }),
  S(85, 86, 'card', { kicker: '2022 – 2023', title: 'Chu kỳ tăng lãi suất', max: 20, size: 66, accent: R_, bullets: [{ at: 85, text: 'Từ 3/2022: bắt đầu tăng', icon: 'doc', col: B }, { at: 86, text: '11 lần tăng đến 7/2023', icon: 'coin', col: G_ }] }, { mood: 'serious' }),
  S(87, 88, 'gauge', { at: 87, v0: 0.02, v1: 0.85, moveAt: 87, dur: 2.4, label: '5,25% – 5,5%', sub: 'Mục tiêu lãi suất, tháng 7/2023', badge: { at: 88, text: 'Cao nhất trong 22 năm', col: R_ } }, { mood: 'shock' }),
  S(89, 89, 'qbig', { icon: 'balloon', col: R_, lines: [{ at: 89, text: 'Nhanh nhất trong bốn thập kỷ', size: 48, fill: R_, max: 18 }] }, { mood: 'serious' }),
  S(90, 92, 'compare', { left: { at: 90, icon: 'house', title: 'NGƯỜI MỸ', sub: 'Vay mua nhà đắt hơn nhiều', accent: B }, right: { at: 91, icon: 'globe', title: 'THẾ GIỚI', sub: 'USD hấp dẫn, tỷ giá chịu áp lực', accent: R_ }, mid: 'vs', midAt: 91 }, { mood: 'think' }),
  S(93, 94, 'qbig', { icon: 'coin', col: B, lines: [{ at: 93, text: 'Sau khủng hoảng 2008', size: 46, fill: B, max: 34 }, { at: 93, text: 'FED đưa lãi suất gần 0, giữ rất lâu', size: 40, max: 34 }, { at: 94, text: 'Hai thời kỳ trái ngược, cùng gửi tín hiệu', size: 38, fill: G_, max: 34 }] }, { mood: 'think' }),

  // ===== PHẦN 7 · Việt Nam năm 2022 =====
  S(95, 98, 'card', { kicker: 'VIỆT NAM · NĂM 2024', title: 'Nền kinh tế mở', max: 20, size: 70, accent: G_, bullets: [{ at: 95, text: 'Độ mở rất lớn', icon: 'globe', col: B }, { at: 96, text: 'Xuất nhập khẩu hơn GDP', icon: 'factory', col: G_ }, { at: 97, text: 'Hơn 170% GDP (World Bank)', icon: 'coin', col: M }, { at: 98, text: 'Khó đứng ngoài biến động', icon: 'lock', col: R_ }] }, { mood: 'neutral' }),
  S(99, 99, 'qbig', { icon: 'cross', col: R_, lines: [{ at: 99, text: 'Năm 2022: USD leo thang so với đồng Việt Nam', size: 44, max: 30 }] }, { mood: 'serious' }),
  S(100, 102, 'compare', { left: { at: 100, icon: 'bank', title: 'NHNN BÁO CÁO', sub: 'Đồng giảm ~4% đến đầu tháng 10', accent: B }, right: { at: 101, icon: 'cross', title: 'NGÂN HÀNG', sub: 'Giảm ~7,5% đến ngày 20/10', accent: R_ }, mid: 'vs', midAt: 101, foot: 'Khác tỷ giá, khác thời điểm', footAt: 102 }, { mood: 'think' }),
  S(103, 103, 'qbig', { icon: 'gov', col: B, lines: [{ at: 103, text: 'Ngân hàng Nhà nước phản ứng', size: 50, fill: B, max: 28 }] }, { mood: 'serious' }),
  S(104, 106, 'timeline', { title: 'NHNN ỨNG PHÓ NĂM 2022', gap: 200, items: [{ at: 104, date: '23/09/2022', text: 'Tái cấp vốn lên 5%', col: B }, { at: 105, date: '17/10/2022', text: 'Biên độ tỷ giá từ ±3% lên ±5%', col: G_ }, { at: 106, date: '24/10/2022', text: 'Tái cấp vốn tiếp lên 6%', col: R_ }] }, { mood: 'serious' }),
  S(107, 109, 'qbig', { icon: 'shield', col: G_, lines: [{ at: 107, text: 'Theo một số ước tính', size: 40, max: 34 }, { at: 108, text: 'Bán hơn 10 tỷ USD từ dự trữ', size: 48, fill: G_, max: 30 }, { at: 109, text: 'Không phải số liệu chính thức', size: 38, fill: R_, max: 34 }] }, { mood: 'think' }),
  S(110, 111, 'flow', { title: 'TỪ WASHINGTON ĐẾN HÀ NỘI', nodes: [
    { id: 's', x: 540, y: 250, icon: 'gov', label: 'NHNN mua USD', at: 110, col: B },
    { id: 'f', x: 200, y: 650, icon: 'globe', label: 'FED, Mỹ', at: 111, col: G_ }, { id: 't', x: 880, y: 650, icon: 'coin', label: 'Công cụ', at: 111, col: M }],
    edges: [{ from: 'f', to: 's', at: 111, label: 'áp lực' }, { from: 's', to: 't', at: 111 }],
    badge: { at: 111, text: 'Lãi suất, tỷ giá, dự trữ', col: R_ } }, { mood: 'think' }),

  // ===== PHẦN 8 · Hai mặt của đồng đô la mạnh =====
  S(112, 113, 'qbig', { icon: 'q', col: G_, lines: [{ at: 112, text: 'USD mạnh chỉ gây hại cho Việt Nam?', size: 44, max: 34 }, { at: 113, text: 'Không hẳn: hãy nhìn cả hai mặt', size: 46, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(114, 115, 'card', { kicker: 'MẶT THUẬN LỢI', title: 'Đồng yếu đi', max: 20, size: 70, accent: M, bullets: [{ at: 114, text: 'Hàng xuất khẩu rẻ hơn', icon: 'factory', col: M }, { at: 115, text: 'Kiều hối USD thêm đồng', icon: 'coin', col: G_ }] }, { mood: 'happy' }),
  S(116, 120, 'list5', { items: [{ at: 116, icon: 'cross', col: R_, text: 'Nhập khẩu đắt hơn' }, { at: 117, icon: 'factory', col: G_, text: 'Xăng dầu, giá nội địa' }, { at: 118, icon: 'coin', col: B, text: 'Vay USD trả nhiều đồng' }, { at: 119, icon: 'bank', col: M, text: 'Lãi suất nội địa nhích' }, { at: 120, icon: 'person', col: V, text: 'Vay vốn đắt hơn chung' }] }, { mood: 'worried', tag: 'MẶT KHÓ KHĂN' }),
  S(121, 124, 'compare', { left: { at: 121, icon: 'scale', title: 'FED', sub: 'Đối phó lạm phát của nước Mỹ', accent: B }, right: { at: 124, icon: 'globe', title: 'HỆ QUẢ', sub: 'Là hệ quả, không phải mục đích', accent: R_ }, mid: 'vs', midAt: 124, foot: 'Không nhắm vào nước nào', footAt: 122 }, { mood: 'neutral' }),
  S(125, 126, 'qbig', { icon: 'globe', col: V, lines: [{ at: 125, text: 'FED cũng nhìn phản ứng quay ngược', size: 42, max: 34 }, { at: 126, text: 'Thế giới bất ổn cũng ảnh hưởng kinh tế Mỹ', size: 40, fill: G_, max: 34 }] }, { mood: 'think' }),
  S(127, 129, 'card', { kicker: 'NHIỀU NGUYÊN NHÂN', title: 'Không chỉ do FED', max: 20, size: 70, accent: B, bullets: [{ at: 127, text: 'Cán cân thương mại', icon: 'scale', col: B }, { at: 128, text: 'Tâm lý thị trường, giá dầu', icon: 'factory', col: G_ }, { at: 129, text: 'FED: không phải duy nhất', icon: 'gov', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Những điều rút ra =====
  S(130, 132, 'card', { kicker: 'QUAY LẠI VỚI ANH HÙNG', title: 'Hiểu để bớt giật mình', max: 30, size: 54, accent: G_, bullets: [{ at: 131, text: 'Không kiểm soát được FED', icon: 'lock', col: R_ }, { at: 132, text: 'Nhưng hiểu được cơ chế', icon: 'check', col: M }] }, { mood: 'neutral' }),
  S(133, 134, 'flow', { title: 'KHI CÓ TIN TĂNG LÃI SUẤT', nodes: [
    { id: 'a', x: 200, y: 400, icon: 'gov', label: 'FED tăng lãi', at: 133, col: B }, { id: 'b', x: 540, y: 400, icon: 'coin', label: 'Áp lực tỷ giá', at: 133, col: G_ }, { id: 'c', x: 880, y: 400, icon: 'factory', label: 'Chi phí nhập', at: 133, col: R_ }],
    edges: [{ from: 'a', to: 'b', at: 133 }, { from: 'b', to: 'c', at: 133 }],
    badge: { at: 134, text: 'Hiểu quy luật, bớt lo', col: M } }, { mood: 'think' }),
  S(135, 137, 'qbig', { icon: 'lock', col: R_, lines: [{ at: 135, text: 'Hiểu không có nghĩa là đoán trước', size: 44, fill: R_, max: 34 }, { at: 136, text: 'Chuyên gia cũng hay dự báo sai', size: 40, max: 34 }, { at: 137, text: 'Không phải lời khuyên đầu tư', size: 42, fill: G_, max: 34 }] }, { mood: 'serious' }),
  S(138, 138, 'qbig', { icon: 'check', col: M, lines: [{ at: 138, text: 'Điều rút ra', size: 60, fill: M, max: 20 }] }, { mood: 'neutral' }),
  S(139, 143, 'list5', { items: [{ at: 139, icon: 'globe', col: G_, text: 'Đồng tiền cả thế giới' }, { at: 140, icon: 'coin', col: B, text: 'Qua dòng vốn và tỷ giá' }, { at: 141, icon: 'factory', col: M, text: 'VN mở, có cách ứng phó' }, { at: 143, icon: 'scale', col: R_, text: 'Người thiệt, người lợi' }] }, { mood: 'neutral', tag: '4 ĐIỀU RÚT RA' }),
  S(144, 147, 'card', { kicker: 'VIDEO TIẾP THEO', title: 'Ai cho Mỹ vay tiền?', max: 22, size: 60, accent: G_, bullets: [{ at: 144, text: 'Còn một câu hỏi lớn', icon: 'q', col: G_ }, { at: 145, text: 'Mỹ nợ hàng nghìn tỷ USD', icon: 'gov', col: R_ }, { at: 146, text: 'Ai là người cho Mỹ vay?', icon: 'bank', col: B }] }, { mood: 'happy' }),

  // ===== PHẦN 10 · CTA =====
  S(148, 149, 'cta', { next: 'Ai cho Mỹ vay tiền?', nextAt: 148, likeAt: 148, subAt: 149, bellAt: 149 }, { mood: 'happy' }),
  S(150, 151, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 22 · FED LÀ GÌ?', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ THẾ GIỚI', epAt: 150 }, { mood: 'happy' }),
];
