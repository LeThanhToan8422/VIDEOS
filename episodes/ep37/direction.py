"""Direction for ep37 (ong Tam, 'why printing money cannot make a country rich')."""
import characters, chars_ep37
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.ong_tam = chars_ep37.ong_tam
CHAR = 'ong_tam'
light('village', (1, .92, .65), (.6, .8, 1), (1.03, 1.0, .93))
light('ticket', (1, .95, .75), (.6, .85, 1), (1.0, 1.0, .97))
light('drought', (1, .8, .45), (.8, .6, .5), (1.07, .96, .84), .9)
light('press', (1, .85, .6), (.65, .6, 1), (1.02, .95, .97))
light('hyper', (1, .8, .55), (.7, .7, 1), (1.05, .95, .9), .9)
light('vn1986', (1, .95, .7), (.7, .8, .9), (1.02, 1.0, .93))
light('world', (.75, .88, 1), (1, .85, .55), (.96, .98, 1.04), .9)
light('limits', (1, .85, .65), (.7, .65, 1), (1.03, .96, .96), .9)
light('rebuild', (1, .93, .65), (.6, .82, 1), (1.02, 1.01, .93))

PART = {1: ('village', 450, 150, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('ticket', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        3: ('drought', 540, 145, 1.0, 1.12, 1000, 'open', OPEN),
        4: ('press', 540, 140, 1.0, 1.08, 1000, 'open', WORRY),
        5: ('hyper', 540, 135, 1.0, 1.06, 1000, 'open', WORRY),
        6: ('vn1986', 540, 140, 1.0, 1.08, 1000, 'open', WORRY),
        7: ('world', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        8: ('limits', 540, 135, 1.0, 1.06, 1000, 'open', OPEN),
        9: ('rebuild', 540, 145, 1.0, 1.12, 1000, 'open', OPEN),
        10: ('village', 540, 145, 1.0, 1.12, 1000, 'happy', OPEN)}

CARDS = soft([
    (13, 15, dict(type='bars', title='LÀNG PHƯỚC: GIÁ MỘT Ổ BÁNH MÌ (đồng)', rows=[('Trước khi in thêm: 100 đồng', 1, '1', GREEN), ('Sau khi in gấp đôi: 200 đồng', 2, '2', RED)])),
    (52, 52, stat('LẠM PHÁT MỸ · 2021–2022', '≈ 9%', 'cao nhất trong bốn mươi năm', col=RED)),
    (71, 71, stat('NGƯỠNG SIÊU LẠM PHÁT (CAGAN, 1956)', '> 50%', 'mỗi tháng')),
    (76, 77, stat('ĐỨC · 1923', '≈ 4 nghìn tỷ', 'mác đổi một đô la (tháng 11)', 'Lạm phát một tháng đỉnh: khoảng 29.500%', col=RED)),
    (81, 81, stat('HUNGARY · THÁNG 7/1946 (HANKE)', '≈ 15 giờ', 'giá lại tăng gấp đôi', col=RED)),
    (86, 86, stat('ZIMBABWE', '100 nghìn tỷ', 'mệnh giá một tờ tiền, gần như', 'không mua nổi ổ bánh mì')),
    (95, 95, stat('VIỆT NAM · LẠM PHÁT 1986 (số thường được trích dẫn)', '≈ 775%', 'Con số khác nhau tùy cách tính', col=RED)),
    (132, 133, stat('VENEZUELA · 2018', 'Cắt 5 số 0', 'IMF dự báo lạm phát tới 1.000.000%', col=RED)),
    (149, 152, dict(type='list', title='3 ĐIỀU MANG THEO', items=['Của cải là hàng hóa và năng suất', 'In tiền chỉ giúp qua cơn sốc', 'Tùy thể chế, niềm tin, quy mô'])),
    (155, 156, stat('VIDEO TIẾP THEO', 'Dự trữ ngoại hối', 'Vì sao quốc gia nào cũng cần?')),
])
