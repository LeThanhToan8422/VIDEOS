// Scene plan for episode 13 (Vì sao Việt Nam thu hút nhiều tập đoàn nước ngoài?). Beat ids in params are ABSOLUTE; S() converts them to segment-relative indices.
export const BRAND = { name: 'SAU ĐỒNG TIỀN', epNo: '13', series: 'KINH TẾ VIỆT NAM',
  hosts: { L: { cast: 'engineer', label: 'CÔNG NHÂN', col: '#e8833a' }, R: { cast: 'boss', label: 'NHÀ ĐẦU TƯ', col: '#4aa8d8' } } };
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
  // ===== PHẦN 1 · Chị Mai và nhà máy mới =====
  S(1, 2, 'qbig', { icon: 'person', col: G_, lines: [{ at: 1, text: 'Chị Mai, 28 tuổi', size: 54, max: 22 }, { at: 2, text: 'Quanh làng chỉ có ruộng lúa', size: 42, fill: M, max: 16 }] }, { mood: 'neutral' }),
  S(3, 4, 'card', { kicker: 'MỘT NGÀY NỌ', title: 'Nhà máy mới', max: 20, size: 80, accent: B, bullets: [{ at: 3, text: 'Biển hiệu tập đoàn ngoại', icon: 'factory', col: B }, { at: 4, text: 'Nhà máy tuyển, chị nộp đơn', icon: 'person', col: G_ }] }, { mood: 'happy' }),
  S(5, 7, 'card', { kicker: 'VÍ DỤ GIẢ ĐỊNH', title: '1.000 công nhân', max: 22, size: 64, accent: G_, bullets: [{ at: 5, text: 'Khoảng 10 triệu đồng/tháng', icon: 'coin', col: G_ }, { at: 6, text: 'Con số giả định để dễ tính', icon: 'doc', col: B }, { at: 7, text: '10 tỷ/tháng = 120 tỷ đồng/năm', icon: 'bank', col: M }] }, { mood: 'think' }),
  S(8, 9, 'flow', { title: 'TIỀN LƯƠNG KHÔNG NẰM YÊN', nodes: [
    { id: 'f', x: 180, y: 400, icon: 'factory', label: 'Nhà máy', at: 8, col: B }, { id: 'p', x: 540, y: 400, icon: 'person', label: 'Công nhân', at: 8, col: G_ }, { id: 's', x: 900, y: 400, icon: 'bag', label: 'Quán, phòng trọ', at: 9, col: M }],
    edges: [{ from: 'p', to: 's', at: 9, label: 'chi tiêu' }],
    badge: { at: 9, text: 'Tiền chảy vào quanh vùng', col: G_ } }, { mood: 'happy' }),
  S(10, 13, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 10, text: 'Chuyện của chị Mai không hiếm', size: 42, max: 16 }, { at: 12, text: 'Vì sao họ chọn Việt Nam?', size: 50, fill: G_, max: 16 }, { at: 13, text: 'Chỉ mang lại lợi ích?', size: 46, fill: R_, max: 24 }] }, { mood: 'think' }),
  S(14, 14, 'title', { name: 'SAU ĐỒNG TIỀN', ep: 'TẬP 13 · FDI VÀO VIỆT NAM', series: 'KINH TẾ VIỆT NAM', epAt: 14 }, { mood: 'happy' }),

  // ===== PHẦN 2 · FDI là gì và quy mô =====
  S(15, 16, 'qbig', { icon: 'globe', col: B, lines: [{ at: 15, text: 'Một thuật ngữ cần hiểu', size: 44, max: 16 }, { at: 16, text: 'FDI = đầu tư trực tiếp nước ngoài', size: 44, fill: G_, max: 17 }] }, { mood: 'neutral' }),
  S(17, 19, 'card', { kicker: 'NÓI ĐƠN GIẢN', title: 'Bỏ vốn ở nước khác', max: 22, size: 60, accent: B, bullets: [{ at: 17, text: 'Xây nhà máy, mở công ty', icon: 'factory', col: B }, { at: 18, text: 'Nắm cổ phần, điều hành', icon: 'doc', col: G_ }, { at: 19, text: 'Gắn máy móc, kéo dài nhiều năm', icon: 'lock', col: M }] }, { mood: 'neutral' }),
  S(20, 22, 'compare', { left: { at: 20, icon: 'doc', title: 'VỐN ĐĂNG KÝ', sub: 'Số tiền cam kết', accent: B }, right: { at: 22, icon: 'coin', title: 'VỐN THỰC HIỆN', sub: 'Giải ngân thật', accent: M }, mid: 'vs', midAt: 22, foot: 'Hai con số cần phân biệt', footAt: 20 }, { mood: 'think' }),
  S(23, 24, 'card', { kicker: 'TỔNG CỤC THỐNG KÊ · 2024', title: '≈ 25 tỷ USD', max: 22, size: 80, accent: G_, bullets: [{ at: 23, text: 'Vốn FDI thực hiện tại Việt Nam', icon: 'coin', col: G_ }, { at: 24, text: 'Cao nhất từ trước đến nay', icon: 'check', col: M }] }, { mood: 'happy' }),
  S(25, 28, 'compare', { left: { at: 25, icon: 'factory', title: 'VỐN NGOẠI', sub: '≈ 72 USD', accent: B }, right: { at: 27, icon: 'person', title: 'TRONG NƯỚC', sub: '≈ 28 USD', accent: R_ }, mid: 'vs', midAt: 27, foot: 'Trên 100 USD xuất khẩu, 2024', footAt: 25 }, { mood: 'shock', tag: '70% XUẤT KHẨU' }),
  S(29, 30, 'qbig', { icon: 'q', col: G_, lines: [{ at: 29, text: 'Vì sao dòng vốn chọn Việt Nam?', size: 44, max: 16 }, { at: 30, text: 'Bốn lý do chính', size: 56, fill: G_, max: 20 }] }, { mood: 'think' }),

  // ===== PHẦN 3 · Lý do 1: chuỗi cung ứng =====
  S(31, 34, 'flow', { title: 'CHUỖI CUNG ỨNG', nodes: [
    { id: 'a', x: 180, y: 400, icon: 'globe', label: 'Linh kiện', at: 31, col: V }, { id: 'b', x: 540, y: 400, icon: 'factory', label: 'Lắp ráp', at: 32, col: B }, { id: 'c', x: 900, y: 400, icon: 'bag', label: 'Bán khắp thế giới', at: 33, col: G_ }],
    edges: [{ from: 'a', to: 'b', at: 32, label: 'nhiều nước' }, { from: 'b', to: 'c', at: 33, label: 'xuất đi' }],
    badge: { at: 34, text: 'Cả hệ thống này là chuỗi', col: M } }, { mood: 'neutral' }),
  S(35, 37, 'card', { kicker: 'LÝ DO 1', title: 'Đa dạng hóa', max: 20, size: 80, accent: B, bullets: [{ at: 35, text: 'Không dồn hết vào một nơi', icon: 'factory', col: B }, { at: 36, text: 'Dồn một chỗ thì rất rủi ro', icon: 'cross', col: R_ }, { at: 37, text: 'Dịch bệnh, thiên tai, tắc cảng', icon: 'shield', col: G_ }] }, { mood: 'serious' }),
  S(38, 40, 'qbig', { icon: 'globe', col: V, lines: [{ at: 38, text: 'Theo nhiều nhà phân tích', size: 40, max: 16 }, { at: 39, text: 'Tìm thêm nơi sản xuất ở châu Á', size: 42, fill: B, max: 16 }, { at: 40, text: 'Việt Nam được nhắc đến', size: 46, fill: G_, max: 24 }] }, { mood: 'neutral' }),
  S(41, 43, 'card', { kicker: 'CẦN LƯU Ý', title: 'Không phải mệnh lệnh', max: 22, size: 56, accent: R_, bullets: [{ at: 42, text: 'Mỗi DN tự tính chi phí, rủi ro', icon: 'scale', col: B }, { at: 43, text: 'Phải có lợi thế cụ thể', icon: 'check', col: M }] }, { mood: 'serious' }),

  // ===== PHẦN 4 · Lý do 2: lao động =====
  S(44, 46, 'compare', { left: { at: 44, icon: 'person', title: 'DÂN SỐ', sub: '≈ 101 triệu người', accent: B }, right: { at: 46, icon: 'factory', title: 'LAO ĐỘNG 15+', sub: '≈ 53 triệu người', accent: M }, mid: 'vs', midAt: 46, foot: 'Lý do 2: con người · năm 2024', footAt: 44 }, { mood: 'neutral' }),
  S(47, 48, 'qbig', { icon: 'factory', col: G_, lines: [{ at: 47, text: 'Nhà máy cần hàng nghìn công nhân', size: 42, max: 17 }, { at: 48, text: 'Chi phí nhân công cạnh tranh', size: 44, fill: M, max: 15 }] }, { mood: 'neutral' }),
  S(49, 51, 'list5', { items: [{ at: 49, icon: 'cross', col: R_, text: 'Rẻ chưa phải tất cả' }, { at: 50, icon: 'person', col: G_, text: 'Chịu khó, học nhanh' }, { at: 50, icon: 'check', col: B, text: 'Giữ kỷ luật sản xuất' }, { at: 51, icon: 'factory', col: M, text: 'Tỉ mỉ, ổn định' }] }, { mood: 'think', tag: 'NHÀ ĐẦU TƯ MUỐN' }),
  S(52, 53, 'compare', { left: { at: 52, icon: 'factory', title: 'NHÀ MÁY', sub: 'Thu nhập đều đặn hơn', accent: M }, right: { at: 52, icon: 'seed', title: 'LÀM NÔNG', sub: 'Ít đều đặn hơn', accent: G_ }, mid: 'vs', midAt: 52, foot: 'Có giúp chị Mai tiến xa hơn?', footAt: 53 }, { mood: 'think' }),

  // ===== PHẦN 5 · Lý do 3: vị trí và hạ tầng =====
  S(54, 57, 'card', { kicker: 'LÝ DO 3', title: 'Bản đồ', max: 20, size: 80, accent: B, bullets: [{ at: 55, text: 'Bờ biển dài hơn 3.000 km', icon: 'globe', col: B }, { at: 56, text: 'Ra biển, tới thị trường lớn', icon: 'bag', col: G_ }, { at: 57, text: 'Biên giới bắc: nhập linh kiện', icon: 'factory', col: M }] }, { mood: 'neutral' }),
  S(58, 60, 'flow', { title: 'HẠ TẦNG CHO NHÀ ĐẦU TƯ', nodes: [
    { id: 'k', x: 180, y: 400, icon: 'factory', label: 'Khu công nghiệp', at: 58, col: B }, { id: 'r', x: 540, y: 400, icon: 'gov', label: 'Cao tốc', at: 59, col: G_ }, { id: 'p', x: 900, y: 400, icon: 'globe', label: 'Cảng nước sâu', at: 59, col: V }],
    edges: [{ from: 'k', to: 'r', at: 59, label: 'đường' }, { from: 'r', to: 'p', at: 59, label: 'hàng hóa' }],
    badge: { at: 60, text: 'Thuê đất: đã có điện, nước', col: M } }, { mood: 'neutral' }),
  S(61, 62, 'qbig', { icon: 'shield', col: M, lines: [{ at: 61, text: 'Ổn định chính trị và xã hội', size: 44, max: 15 }, { at: 62, text: 'Là nhận định của nhà đầu tư', size: 40, fill: G_, max: 15 }] }, { mood: 'serious' }),
  S(63, 63, 'qbig', { icon: 'house', col: R_, lines: [{ at: 63, text: 'Hạ tầng vẫn đang hoàn thiện', size: 46, fill: R_, max: 16 }] }, { mood: 'think' }),

  // ===== PHẦN 6 · Lý do 4: hiệp định thương mại =====
  S(64, 66, 'card', { kicker: 'LÝ DO 4', title: 'Hiệp định thương mại', max: 22, size: 54, accent: G_, bullets: [{ at: 65, text: 'Hai bên giảm hoặc xóa thuế', icon: 'doc', col: B }, { at: 66, text: 'Hàng vào thị trường đối tác rẻ', icon: 'bag', col: M }] }, { mood: 'neutral' }),
  S(67, 71, 'timeline', { title: 'HIỆP ĐỊNH CỦA VIỆT NAM', items: [{ at: 68, date: '2019', text: 'CPTPP có hiệu lực', col: B }, { at: 70, date: '2020', text: 'EVFTA (với EU) có hiệu lực', col: G_ }, { at: 71, date: 'CÒN NỮA', text: 'Nhiều hiệp định khác', col: M }], badge: { at: 71, text: 'Số lượng tùy cách đếm', col: R_ } }, { mood: 'neutral' }),
  S(72, 74, 'qbig', { icon: 'globe', col: G_, lines: [{ at: 72, text: 'Sản xuất một nơi, bán nhiều nơi', size: 40, max: 17 }, { at: 73, text: 'Hàng có thể chịu thuế thấp hơn', size: 42, fill: M, max: 16 }, { at: 74, text: 'Nếu đúng quy tắc xuất xứ', size: 44, fill: G_, max: 15 }] }, { mood: 'think' }),
  S(75, 77, 'card', { kicker: 'ƯU ĐÃI ĐỊA PHƯƠNG', title: 'Chính sách ưu đãi', max: 22, size: 60, accent: B, bullets: [{ at: 76, text: 'Ưu đãi thuế hoặc tiền thuê đất', icon: 'coin', col: G_ }, { at: 77, text: 'Tùy luật và từng dự án', icon: 'doc', col: B }] }, { mood: 'neutral' }),
  S(78, 79, 'qbig', { icon: 'scale', col: R_, lines: [{ at: 78, text: 'Bức tranh có vẻ rất sáng', size: 46, fill: G_, max: 15 }, { at: 79, text: 'Còn mặt trái thì sao?', size: 52, fill: R_, max: 22 }] }, { mood: 'serious' }),

  // ===== PHẦN 7 · Mặt trái 1: phụ thuộc, liên kết mỏng =====
  S(80, 81, 'card', { kicker: 'NHỚ LẠI CON SỐ', title: 'Hơn 70% xuất khẩu', max: 22, size: 60, accent: R_, bullets: [{ at: 81, text: 'Do khối FDI đóng góp, 2024', icon: 'factory', col: B }] }, { mood: 'serious' }),
  S(82, 84, 'flow', { title: 'KHI TẬP ĐOÀN ĐỔI KẾ HOẠCH', nodes: [
    { id: 'g', x: 180, y: 400, icon: 'factory', label: 'Tập đoàn', at: 82, col: B }, { id: 'o', x: 540, y: 400, icon: 'bag', label: 'Đơn hàng', at: 83, col: G_ }, { id: 'v', x: 900, y: 400, icon: 'person', label: 'Làng chị Mai', at: 84, col: R_ }],
    edges: [{ from: 'g', to: 'o', at: 83, label: 'đổi hướng' }, { from: 'o', to: 'v', at: 84, label: 'giảm việc', dash: true, col: R_ }],
    badge: { at: 84, text: 'Việc làm hàng nghìn người', col: R_ } }, { mood: 'worried' }),
  S(85, 87, 'qbig', { icon: 'seed', col: M, lines: [{ at: 85, text: 'Một vấn đề khác: độ lan tỏa', size: 42, max: 16 }, { at: 86, text: 'Nhà máy mang công nghệ, kỹ năng', size: 40, fill: B, max: 16 }, { at: 87, text: 'Nếu DN trong nước vào được chuỗi', size: 40, fill: G_, max: 16 }] }, { mood: 'think' }),
  S(88, 90, 'compare', { left: { at: 88, icon: 'person', title: 'TRONG NƯỚC', sub: 'Nhỏ, thiếu thông tin', accent: R_ }, right: { at: 90, icon: 'factory', title: 'DN FDI', sub: 'Chuẩn chất lượng cao', accent: B }, mid: 'vs', midAt: 90, foot: 'Ngân hàng Thế giới: liên kết mỏng', footAt: 88 }, { mood: 'serious' }),
  S(91, 93, 'card', { kicker: 'HỆ QUẢ', title: 'Giữ lại ít giá trị', max: 22, size: 60, accent: R_, bullets: [{ at: 91, text: 'Nhập nhiều linh kiện ngoại', icon: 'globe', col: V }, { at: 92, text: 'Trong nước chủ yếu là lắp ráp', icon: 'factory', col: B }, { at: 93, text: 'Giá trị gia tăng thấp hơn', icon: 'coin', col: R_ }] }, { mood: 'serious' }),
  S(94, 96, 'qbig', { icon: 'check', col: M, lines: [{ at: 94, text: 'Cũng có ngành tích cực hơn', size: 44, fill: M, max: 15 }, { at: 95, text: 'Pin mặt trời: DN nội tăng năng suất', size: 38, fill: G_, max: 17 }, { at: 96, text: 'Không giống nhau ở mọi lĩnh vực', size: 40, fill: R_, max: 16 }] }, { mood: 'neutral' }),

  // ===== PHẦN 8 · Mặt trái 2: kỹ năng, hạ tầng, môi trường =====
  S(97, 99, 'compare', { left: { at: 97, icon: 'factory', title: 'HIỆN TẠI', sub: 'Lắp ráp, thu nhập đều', accent: B }, right: { at: 99, icon: 'person', title: 'MUỐN TIẾN LÊN', sub: 'Kỹ thuật viên, quản lý', accent: M }, mid: '→', midAt: 99, foot: 'Chị Mai cần thêm kỹ năng', footAt: 97 }, { mood: 'think' }),
  S(100, 102, 'compare', { left: { at: 100, icon: 'coin', title: 'CHỈ DỰA VÀO RẺ', sub: 'Nơi khác rẻ hơn thì vốn đi', accent: R_ }, right: { at: 102, icon: 'check', title: 'KỸ NĂNG', sub: 'Lợi thế bền hơn', accent: M }, mid: 'vs', midAt: 102, foot: 'Nút thắt: nhân lực kỹ năng cao', footAt: 100 }, { mood: 'serious' }),
  S(103, 106, 'list5', { items: [{ at: 103, icon: 'house', col: R_, text: 'Hạ tầng còn thách thức' }, { at: 104, icon: 'gov', col: B, text: 'Đường, cảng, kho bãi' }, { at: 105, icon: 'coin', col: G_, text: 'Chi phí logistics cao' }, { at: 106, icon: 'lock', col: M, text: 'Cần điện ổn định' }] }, { mood: 'serious', tag: 'HẠ TẦNG' }),
  S(107, 109, 'card', { kicker: 'MÔI TRƯỜNG VÀ ĐẤT ĐAI', title: 'Chi phí môi trường', max: 22, size: 58, accent: R_, bullets: [{ at: 108, text: 'Nhà máy cần đất, điện, nước', icon: 'factory', col: B }, { at: 109, text: 'Quản lý lỏng: dân gánh hậu quả', icon: 'person', col: R_ }] }, { mood: 'worried' }),
  S(110, 112, 'qbig', { icon: 'scale', col: G_, lines: [{ at: 110, text: 'Cạnh tranh giữa các nơi', size: 46, max: 15 }, { at: 111, text: 'Ưu đãi thành một cuộc đua', size: 44, fill: R_, max: 15 }, { at: 112, text: 'Cần cân nhắc lợi ích lâu dài', size: 42, fill: M, max: 15 }] }, { mood: 'serious' }),

  // ===== PHẦN 9 · Kết luận =====
  S(113, 115, 'list5', { items: [{ at: 113, icon: 'check', col: G_, text: 'Bốn lý do cộng lại' }, { at: 114, icon: 'globe', col: V, text: 'Chuỗi cung ứng đa dạng' }, { at: 115, icon: 'person', col: M, text: 'Lao động dồi dào' }, { at: 115, icon: 'house', col: B, text: 'Vị trí địa lý tốt' }, { at: 115, icon: 'doc', col: R_, text: 'Nhiều hiệp định (FTA)' }] }, { mood: 'happy', tag: 'TÓM TẮT' }),
  S(116, 117, 'card', { kicker: 'KẾT QUẢ NĂM 2024', title: 'FDI kỷ lục', max: 20, size: 80, accent: G_, bullets: [{ at: 116, text: 'Vốn thực hiện ≈ 25 tỷ USD', icon: 'coin', col: G_ }, { at: 117, text: 'Hơn 70% xuất khẩu', icon: 'factory', col: B }] }, { mood: 'happy' }),
  S(118, 120, 'card', { kicker: 'CÂU HỎI QUAN TRỌNG HƠN', title: 'Giữ lại bao nhiêu giá trị?', max: 14, size: 54, accent: R_, bullets: [{ at: 119, text: 'DN nội vào được chuỗi?', icon: 'factory', col: B }, { at: 120, text: 'Kỹ năng, hạ tầng theo kịp?', icon: 'scale', col: M }] }, { mood: 'serious' }),
  S(121, 122, 'compare', { left: { at: 121, icon: 'seed', title: 'BƯỚC ĐỆM', sub: 'Để chị Mai tiến lên', accent: M }, right: { at: 122, icon: 'cross', title: 'CÔNG ĐOẠN', sub: 'Dễ bị thay thế', accent: R_ }, mid: 'vs', midAt: 122, foot: 'Việc làm của chị Mai là gì?', footAt: 121 }, { mood: 'think' }),
  S(123, 126, 'flow', { title: 'ĐÔ LA VÀO, ĐỒNG TIỀN RA', nodes: [
    { id: 'f', x: 180, y: 400, icon: 'factory', label: 'Tập đoàn FDI', at: 123, col: B }, { id: 'd', x: 540, y: 400, icon: 'coin', label: 'Đô la, lợi nhuận', at: 124, col: G_ }, { id: 'v', x: 900, y: 400, icon: 'gov', label: 'Đồng Việt Nam', at: 125, col: M }],
    edges: [{ from: 'f', to: 'd', at: 124, label: 'kiếm lời' }, { from: 'd', to: 'v', at: 125, label: 'đổi tiền' }],
    badge: { at: 126, text: 'Ai quyết định tỷ giá?', col: G_ } }, { mood: 'think' }),
  S(127, 127, 'qbig', { icon: 'gov', col: G_, lines: [{ at: 127, text: 'Đồng tiền Việt Nam', size: 52, fill: G_, max: 20 }, { at: 127, text: 'được quản lý thế nào?', size: 46, fill: M, max: 24 }] }, { mood: 'think' }),

  // ===== PHẦN 10 · CTA =====
  S(128, 129, 'cta', { next: 'Đồng tiền Việt Nam quản lý ra sao?', nextAt: 128, likeAt: 128, subAt: 129, bellAt: 129 }, { mood: 'happy' }),
  S(130, 131, 'title', { name: 'SAU ĐỒNG TIỀN', tag: 'Hiểu về tiền. Hiểu về cuộc sống.', series: 'KINH TẾ VIỆT NAM', epAt: 130 }, { mood: 'happy' }),
];
