"""Direction for ep33 (anh Quan, 'why domestic gold differs from world gold')."""
import characters, chars_ep33
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.anh_quan = chars_ep33.anh_quan
CHAR = 'anh_quan'
light('wedding', (1, .85, .55), (1, .6, .6), (1.05, .97, .9))
light('calc', (.85, .92, 1), (1, .85, .55), (.98, .99, 1.03))
light('bridge', (1, .92, .65), (.6, .8, 1), (1.03, 1.0, .93))
light('fx', (.6, 1, .8), (1, .85, .5), (.96, 1.02, .97), .9)
light('tender', (1, .9, .65), (.7, .6, 1), (1.02, .97, .95))
light('scenario', (1, .75, .55), (.6, .7, 1), (1.04, .95, .93), .9)
light('balance', (1, .92, .7), (.6, .85, 1), (1.0, .99, .98))

PART = {1: ('wedding', 420, 165, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('calc', 560, 155, 1.0, 1.15, 1000, 'open', OPEN),
        3: ('bridge', 430, 155, 1.0, 1.15, 1000, 'open', WORRY),
        4: ('goldshop', 600, 155, 1.0, 1.2, 1000, 'open', OPEN),
        5: ('fx', 540, 155, 1.0, 1.18, 1000, 'open', OPEN),
        6: ('tender', 540, 155, 1.0, 1.18, 1000, 'open', OPEN),
        7: ('scenario', 540, 150, 1.0, 1.15, 1000, 'open', WORRY),
        8: ('balance', 540, 155, 1.0, 1.15, 1000, 'open', OPEN),
        9: ('wedding', 560, 170, 1.05, 1.2, 1000, 'open', OPEN),
        10: ('street', 540, 150, 1.0, 1.2, 1000, 'happy', OPEN)}

CARDS = soft([
    (4, 5, stat('GIÁ CUỐI THÁNG 12/2026 (khoảng)', '≈ 134 triệu', 'Vàng miếng SJC bán ra, một lượng', 'Vàng thế giới ≈ 3.600 USD/ounce')),
    (8, 9, dict(type='bars', title='MỘT LƯỢNG VÀNG (triệu đồng, khoảng)', rows=[('Thế giới quy đổi', 115, '113–118', BLUE), ('SJC bán ra', 134, '≈ 134', GOLD)])),
    (22, 23, stat('QUY ĐỔI VÍ DỤ', '≈ 113 triệu', '3.600 USD/ounce × 1,2 ≈ 4.340 USD/lượng', 'Tỷ giá ví dụ 26.000 đồng/USD')),
    (26, 27, stat('CHÊNH LỆCH THÁNG 12/2026', '16 – 20+ triệu', 'đồng mỗi lượng, tùy tỷ giá dùng để tính', 'Chưa gồm thuế và phí')),
    (33, 36, stat('2012', 'Nghị định 24', 'Nhà nước độc quyền sản xuất vàng miếng', 'và xuất nhập khẩu vàng nguyên liệu')),
    (47, 48, stat('CHÊNH LỆCH NĂM 2025 (WGC)', '> 550 USD', 'mỗi ounce, có thời điểm', col=RED)),
    (60, 61, stat('CÙNG VÀNG 99,99%', 'Nhẫn < SJC', 'Vàng nhẫn trơn thường rẻ hơn một chút', 'Khoảng cách thay đổi theo thời kỳ')),
    (66, 68, stat('GIỮA THÁNG 12/2026 · TỶ GIÁ TRUNG TÂM', '≈ 25.700', 'đồng một đô la · tăng hơn 2% từ đầu năm', 'Ngân hàng, tự do: có lúc trên 26.000')),
    (75, 76, stat('2013 · ĐẤU THẦU VÀNG MIẾNG', '76 phiên', 'Trúng thầu hơn 1,8 triệu lượng')),
    (79, 80, dict(type='bars', title='PHIÊN ĐẤU THẦU 23/4/2024 (lượng)', rows=[('Chào bán', 16800, '16.800', GOLD), ('Được mua', 3400, '3.400', RED)])),
    (84, 86, stat('26/8/2025', 'Nghị định 232', 'Bãi bỏ độc quyền nhà nước', 'Chuyển sang cấp phép, có hạn mức')),
    (99, 101, dict(type='bars', title='VÍ DỤ: CHÊNH THU HẸP TỪ 20 XUỐNG 10', rows=[('Lúc mua: 100 + 20', 120, '120', GOLD), ('Sau đó: 100 + 10', 110, '110 (lỗ 10)', RED)])),
    (107, 108, stat('SJC SÁNG 23/12/2026 (triệu đồng/lượng)', '130,5 | 134,5', 'Mua vào | Bán ra', 'Chênh 4 triệu đồng')),
    (109, 109, stat('MUA RỒI BÁN LẠI NGAY', '≈ −3%', 'trước khi giá vàng kịp thay đổi', col=RED)),
    (129, 134, dict(type='list', title='3 ĐIỀU ANH QUÂN CẦN HIỂU', items=['Giá = thế giới + chênh + phí', 'Khoản chênh có thể co lại nhanh', 'Vàng cưới khác với đầu tư'])),
    (141, 141, stat('VIDEO TIẾP THEO', 'USD mất giá?', 'Kinh tế Việt Nam sẽ ra sao')),
])
