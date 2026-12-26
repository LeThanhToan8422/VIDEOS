"""Direction for ep35 (chi Linh, 'why the dollar rises when the world is unstable')."""
import characters, chars_ep35
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.chi_linh = chars_ep35.chi_linh
CHAR = 'chi_linh'
light('office', (1, .9, .65), (.6, .8, 1), (1.02, 1.0, .96))
light('safety', (.85, .9, 1), (1, .85, .55), (.98, .99, 1.03))
light('pipes', (.6, .92, 1), (1, .85, .55), (.95, 1.01, 1.03), .9)
light('treasury', (1, .92, .65), (.6, .9, .8), (1.01, 1.0, .94))
light('smile', (1, .88, .65), (.7, .6, 1), (1.02, .96, .98))
light('emerging', (1, .72, .45), (.6, .7, 1), (1.05, .95, .9), .9)
light('rules', (1, .95, .75), (.6, .8, 1), (1.0, .99, .99))
light('panic', (1, .45, .35), (.6, .6, 1), (1.06, .92, .9), .9)

PART = {1: ('office', 460, 165, 1.0, 1.15, 1000, 'open', WORRY),
        2: ('safety', 540, 150, 1.0, 1.12, 1000, 'open', OPEN),
        3: ('pipes', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        4: ('panic', 620, 160, 1.02, 1.18, 1000, 'open', WORRY),
        5: ('treasury', 540, 150, 1.0, 1.12, 1000, 'open', OPEN),
        6: ('smile', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        7: ('emerging', 540, 145, 1.0, 1.1, 1000, 'open', WORRY),
        8: ('rules', 540, 150, 1.0, 1.1, 1000, 'open', OPEN),
        9: ('office', 620, 170, 1.05, 1.2, 1000, 'open', OPEN),
        10: ('office', 540, 160, 1.0, 1.15, 1000, 'happy', OPEN)}

CARDS = soft([
    (12, 13, dict(type='bars', title='NĂM 2026 (khoảng)', rows=[('Chỉ số đô la: tăng', 8, '+8%', GREEN), ('Vàng: giảm từ đỉnh', 33, '−1/3', RED)])),
    (28, 29, stat('DỰ TRỮ NGOẠI HỐI TOÀN CẦU (IMF)', '≈ 57%', 'là đô la Mỹ', 'trên tổng khoảng 13.000 tỷ USD')),
    (30, 30, stat('GIAO DỊCH NGOẠI HỐI CÓ ĐÔ LA · 2022 (BIS)', '≈ 88%', 'có đô la ở một phía')),
    (31, 31, stat('THỊ TRƯỜNG NGOẠI HỐI (BIS)', '≈ 9.600 tỷ', 'đô la mỗi ngày')),
    (33, 34, stat('NỢ BẰNG ĐÔ LA NGOÀI NƯỚC MỸ (BIS)', '≈ 13.000 tỷ', 'đô la · người vay phi ngân hàng')),
    (54, 54, stat('THÁNG 3 NĂM 2020', 'Vàng cũng giảm', 'Tuần tệ nhất kể từ năm 1983', col=RED)),
    (57, 58, stat('ĐÔ LA NGÂN HÀNG · CUỐI 11 ĐẦU 12/2026', '+480 đồng', '≈ 1,8% trong khoảng một tuần')),
    (78, 78, stat('NĂM 2025', 'Đô la −9%', 'Vàng tăng hơn 60%', col=RED)),
    (102, 102, dict(type='bars', title='TRONG NĂM 2026 (khoảng)', rows=[('Chỉ số đô la DXY', 8, '+8%', BLUE), ('Đô la so với đồng Việt Nam', 2, '+2%', GOLD)])),
    (104, 104, dict(type='bars', title='DỰ TRỮ NGOẠI HỐI VIỆT NAM (tỷ USD)', rows=[('Đỉnh năm 2022', 111, '> 111', GOLD), ('Giữa năm 2026', 88, '≈ 88', RED)])),
    (121, 122, dict(type='list', title='VÌ SAO ĐÔ LA LÊN KHI BẤT ỔN', items=['Phần lớn nợ tính bằng đô la', 'Thương mại, dự trữ dùng đô la', 'Hoảng loạn cần tiền mặt ngay', 'Không phải quy luật tuyệt đối'])),
    (126, 126, stat('VIDEO TIẾP THEO', 'Vàng an toàn?', 'Trong mọi cuộc khủng hoảng')),
])
