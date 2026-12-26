"""Direction for ep34 (chi Mai, 'what if the USD falls hard')."""
import characters, chars_ep34
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.chi_mai = chars_ep34.chi_mai
CHAR = 'chi_mai'
light('workshop', (1, .95, .75), (.6, .85, 1), (1.02, 1.0, .95))
light('dxy', (.7, .82, 1), (1, .8, .55), (.95, .97, 1.05), .9)
light('band', (.75, 1, .85), (1, .85, .5), (.97, 1.02, .97), .9)
light('port', (1, .92, .65), (.6, .8, 1), (1.03, 1.0, .93))
light('imports', (1, .85, .55), (.7, .75, 1), (1.04, .98, .9))
light('loan', (1, .88, .65), (.7, .6, 1), (1.02, .96, .98))
light('groups', (1, .95, .75), (.6, .8, 1), (1.0, .99, .99))
light('vault', (.9, .95, 1), (1, .85, .5), (.98, .99, 1.04))

PART = {1: ('workshop', 450, 165, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('dxy', 540, 150, 1.0, 1.12, 1000, 'open', OPEN),
        3: ('band', 540, 150, 1.0, 1.12, 1000, 'open', OPEN),
        4: ('port', 500, 155, 1.0, 1.18, 1000, 'open', OPEN),
        5: ('imports', 560, 155, 1.0, 1.15, 1000, 'open', OPEN),
        6: ('loan', 480, 155, 1.0, 1.15, 1000, 'open', WORRY),
        7: ('vault', 540, 155, 1.0, 1.18, 1000, 'open', WORRY),
        8: ('groups', 540, 150, 1.0, 1.12, 1000, 'open', OPEN),
        9: ('workshop', 620, 170, 1.05, 1.2, 1000, 'open', OPEN),
        10: ('workshop', 540, 160, 1.0, 1.15, 1000, 'happy', OPEN)}

CARDS = soft([
    (22, 23, stat('CHỈ SỐ ĐÔ LA · NĂM 2025', '≈ −9%', 'Mức giảm cả năm mạnh nhất kể từ 2017', col=RED)),
    (27, 29, dict(type='bars', title='TỪ ĐẦU NĂM 2026 (khoảng)', rows=[('Chỉ số đô la DXY', 8, '+8%', BLUE), ('Tỷ giá trung tâm USD/VND', 2, '+2%', GOLD)])),
    (35, 36, stat('TỶ GIÁ TRUNG TÂM · 23/12/2026', '25.719', 'đồng một đô la · biên độ ±5%', 'Khoảng 24.400 – 27.000 đồng')),
    (47, 48, stat('XUẤT KHẨU SANG MỸ · 2025 (ước tính)', '≈ 150 tỷ USD', 'Khoảng một phần ba tổng xuất khẩu')),
    (49, 49, stat('THẶNG DƯ VỚI MỸ · 11 THÁNG 2025', '≈ 120 tỷ USD', 'Theo Bloomberg')),
    (67, 68, stat('ĐỒNG VIỆT NAM SO VỚI RỔ DXY · 2026', '≈ +6%', 'Mạnh lên tương đối', 'Ước lượng đơn giản, không phải số chính thức')),
    (75, 75, stat('VÀNG NĂM 2025', '+60–70%', 'Tính bằng đô la · tốt nhất từ 1979', col=GREEN)),
    (87, 87, stat('TỶ GIÁ TĂNG 2%', 'Nợ nặng thêm 2%', 'tính theo tiền đồng')),
    (95, 96, stat('DƯ NỢ CHÍNH PHỦ (báo cáo Chính phủ)', '≈ 3/4', 'là vay trong nước, chủ yếu bằng đồng')),
    (100, 101, dict(type='bars', title='DỰ TRỮ NGOẠI HỐI (tỷ USD, khoảng)', rows=[('Đỉnh: tháng 1/2022', 111.8, '> 111,8', GOLD), ('Giữa tháng 6/2026', 87.6, '≈ 87,6', RED)])),
    (128, 132, dict(type='list', title='4 CÂU HỎI CỦA CHỊ MAI', items=['Thu bằng tiền gì, chi bằng tiền gì?', 'Nợ ngoại tệ bao nhiêu, khi nào trả?', 'Khách ở đâu, có nhạy với giá?', 'Có cần phòng ngừa rủi ro tỷ giá?'])),
    (140, 140, stat('VIDEO TIẾP THEO', 'Vì sao USD tăng?', 'Khi thế giới bất ổn')),
])
