"""Direction for ep32 (chi Hanh, 'who sets the gold price'). Self-registers its character and lights so shared files stay untouched."""
import re
import characters, chars_ep32, stage
from cards import GOLD, RED, GREEN, BLUE

characters.chi_hanh = chars_ep32.chi_hanh
CHAR = 'chi_hanh'


def _light(a, b, tint, cap=.92):
    return dict(lights=[((.8, -.4), a, .9), ((-.8, -.15), b, .45)], tint=(tint, .2), halo=('dark', .3, .6), feet=1500, cap=cap)


stage.LIGHT.update({
    'hanh_shop': _light((1, .9, .6), (.6, .9, .85), (1.04, .99, .9)),
    'london': _light((.75, .85, 1), (1, .8, .55), (.95, .97, 1.05), .9),
    'phonefix': _light((1, .75, .4), (.8, .6, .5), (1.06, .95, .82), .9),
    'mine': _light((1, .9, .6), (.6, .8, 1), (1.05, .98, .9)),
    'vault': _light((.9, .95, 1), (1, .85, .5), (.98, .99, 1.04)),
    'rates': _light((.6, 1, .8), (1, .85, .5), (.96, 1.02, .97), .9),
    'panic': _light((1, .45, .35), (.6, .6, 1), (1.06, .92, .9), .9),
})

OPEN = (.25, -.3); WORRY = (.45, -.45)


def pose(i, text, brow):
    """Gesture follows the sentence: question -> open arms, numbers/enumeration -> point, holding -> hold."""
    if text.rstrip().endswith('?'): return 'wide'
    if re.search(r'giữ|cầm|cất|dự trữ', text): return 'hold'
    if re.search(r'tấn|%|phạt|^Nhóm|^Một, |^Hai, |^Ba, |^Bốn, |10 giờ|30 giây', text): return 'point'
    if re.search(r'bạn|Hãy|đăng ký|Chúng ta', text): return 'wide' if brow[0] < .4 else 'down'
    return 'down'
PART = {1: ('hanh_shop', 400, 170, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('london', 390, 155, 1.0, 1.18, 1000, 'open', OPEN),
        3: ('phonefix', 540, 160, 1.0, 1.2, 1000, 'open', WORRY),
        4: ('mine', 660, 155, 1.0, 1.18, 1000, 'open', OPEN),
        5: ('goldshop', 420, 155, 1.0, 1.2, 1000, 'open', OPEN),
        6: ('vault', 360, 155, 1.0, 1.18, 1000, 'open', OPEN),
        7: ('rates', 540, 155, 1.0, 1.18, 1000, 'open', OPEN),
        8: ('panic', 660, 160, 1.02, 1.2, 1010, 'open', WORRY),
        9: ('hanh_shop', 600, 170, 1.05, 1.2, 1000, 'open', OPEN),
        10: ('street', 540, 150, 1.0, 1.2, 1000, 'happy', OPEN)}


def stat(kicker, big, *sub, **kw):
    return dict(type='stat', kicker=kicker, big=big, sub=list(sub), **kw)


CARDS = [
    (14, 16, stat('VÀNG THẾ GIỚI NĂM 2026 · USD/OUNCE', '5.600 → 3.600', 'Đỉnh cuối tháng 1 · cuối tháng 12 (khoảng)')),
    (27, 28, stat('GIÁ VÀNG LBMA · GIỜ LONDON', '10:30 · 15:00', 'Hai phiên đấu giá điện tử mỗi ngày', 'ICE Benchmark Administration điều hành')),
    (30, 31, stat('MỖI VÒNG ĐẤU GIÁ', '≈ 30 giây', 'Đến khi lượng mua và bán gần khớp nhau')),
    (39, 40, stat('2014 · ANH PHẠT BARCLAYS', '> £26 triệu', 'Liên quan đến việc ấn định giá vàng', col=RED)),
    (53, 55, dict(type='bars', title='NGUỒN CUNG VÀNG NĂM 2025 (WGC)', rows=[('Khai thác mỏ', 3672, '≈ 3.672 tấn', GOLD), ('Tái chế', 1404, '≈ 1.404 tấn', GREEN)])),
    (56, 57, stat('VÀNG ĐÃ KHAI THÁC, CÒN TỒN TẠI · CUỐI 2025', '≈ 219.900 tấn', 'Mỗi năm chỉ thêm chưa tới 2%', 'Ước tính của Hội đồng Vàng Thế giới')),
    (65, 66, stat('TỔNG NHU CẦU VÀNG NĂM 2025 (WGC)', '≈ 5.002 tấn', 'Kỷ lục · đến từ bốn nhóm chính')),
    (70, 71, stat('1 · TRANG SỨC · 2025', '≈ 1.542 tấn', 'Giảm 18% về khối lượng', 'Giá trị chi tiêu vẫn kỷ lục')),
    (73, 75, stat('2 · NHÀ ĐẦU TƯ · 2025', '≈ 2.175 tấn', 'Riêng quỹ ETF tăng thêm khoảng 801 tấn')),
    (78, 80, stat('3 · NGÂN HÀNG TRUNG ƯƠNG · MUA RÒNG 2025', '≈ 863 tấn', 'Ba Lan mua nhiều nhất: khoảng 102 tấn')),
    (81, 81, stat('4 · CÔNG NGHỆ · 2025', '≈ 323 tấn', 'Vi mạch và thiết bị điện tử')),
    (82, 83, dict(type='bars', title='AI MUA VÀNG NĂM 2025? (khoảng, tấn)', rows=[('Nhà đầu tư', 2175, '2.175', GOLD), ('Trang sức', 1542, '1.542', BLUE), ('Ngân hàng trung ương', 863, '863', GREEN), ('Công nghệ', 323, '323', RED)])),
    (87, 87, stat('NGÂN HÀNG TRUNG ƯƠNG ĐANG NẮM', '≈ 18%', 'toàn bộ lượng vàng trên mặt đất')),
    (99, 100, stat('CÁI VAN THỨ NHẤT', 'Lãi suất thực', 'Lãi suất trừ đi lạm phát')),
    (108, 108, stat('CÁI VAN THỨ HAI', 'Đồng đô la', 'Đô la mạnh: cầu vàng có xu hướng giảm')),
    (111, 111, stat('NĂM 2025', 'Vàng +60–70%', 'Chỉ số đô la giảm khoảng 9%', col=GREEN)),
    (114, 114, stat('VÀNG TỪ ĐẦU NĂM 2026 ĐẾN 21/12', '> −15%', 'Trên đà năm tệ nhất kể từ 2013', col=RED)),
    (125, 126, stat('THÁNG 3 NĂM 2020', 'Vàng cũng giảm', 'Tuần tệ nhất của vàng từ năm 1983', 'Sau đó hồi phục', col=RED)),
    (139, 144, dict(type='list', title='4 ĐIỀU MANG THEO', items=['Giá chuẩn là kết quả đấu giá', 'Nguồn cung vàng tăng rất chậm', 'Lãi suất, đô la, NHTW, tâm lý', 'Không ai biết chắc giá đi đâu'])),
    (146, 147, stat('GIÁ TRONG NƯỚC CAO HƠN THẾ GIỚI QUY ĐỔI', '10 – 20+ triệu', 'đồng mỗi lượng (khoảng)')),
    (149, 149, stat('VIDEO TIẾP THEO', 'Vì sao chênh?', 'Giá vàng trong nước và giá vàng thế giới')),
]

WORRY_RE = re.compile(r'giảm|mất|phạt|thao túng|lạm dụng|sợ|hoảng|bán tiếp|đóng băng|phong tỏa|sập|rơi|tệ nhất|nghi ngờ', re.I)
HAPPY_RE = re.compile(r'đăng ký|hiểu về|kỷ lục|quay lại|tiếp theo', re.I)


def mood(text, part_eyes, part_brow):
    if text.rstrip().endswith('?'): return 'open', (.5, 0)
    if WORRY_RE.search(text): return 'open', WORRY
    if HAPPY_RE.search(text): return 'happy', (.2, -.3)
    return part_eyes, part_brow

CARDS = [(a, b, dict(sp, soft=True)) for a, b, sp in CARDS]
