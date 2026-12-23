"""Direction for ep31 (bà Lan). CHAR = character fn name; PART = {part: (scene, char_x, R, zoom0, zoom1, focus_y, eyes, brow)}; CARDS = [(beat_from, beat_to, spec)]."""
from cards import GOLD, WHITE, RED, GREEN, BLUE
CHAR = 'ba_lan'
OPEN = (.25, -.3); WORRY = (.45, -.45)
PART = {1: ('home', 400, 170, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('street', 420, 170, 1.05, 1.2, 1000, 'open', OPEN),
        3: ('home_night', 400, 175, 1.1, 1.3, 1040, 'open', WORRY),
        4: ('goldshop', 540, 150, 1.0, 1.2, 1000, 'open', OPEN),
        5: ('home_night', 400, 170, 1.0, 1.15, 1000, 'open', WORRY),
        6: ('goldshop', 540, 150, 1.0, 1.25, 1000, 'open', OPEN),
        7: ('street_dusk', 540, 150, 1.05, 1.3, 1040, 'open', WORRY),
        8: ('home', 420, 170, 1.0, 1.2, 1000, 'open', OPEN),
        9: ('home', 400, 175, 1.1, 1.35, 1040, 'happy', OPEN),
        10: ('street', 540, 150, 1.0, 1.2, 1000, 'happy', OPEN)}
M = lambda *r: [(a, b, s) for a, b, s in r]
CARDS = [
 (22, 23, dict(type='stat', kicker='ĐƠN VỊ ĐO VÀNG CỦA VIỆT NAM', big='1 lượng = 37,5 g', sub=['1 lượng = 10 chỉ', '1 chỉ = 3,75 g'])),
 (25, 26, dict(type='stat', kicker='VÀNG MIẾNG SJC · CUỐI THÁNG 12/2026', big='≈ 134 triệu', sub=['đồng / lượng (giá bán ra)', '≈ 13,4 triệu đồng / chỉ'])),
 (34, 36, dict(type='stat', kicker='LẠM PHÁT NĂM 1986 (số thường được trích dẫn)', big='≈ 775%', col=RED, sub=['Con số khác nhau tùy cách tính'])),
 (44, 45, dict(type='stat', kicker='LẠM PHÁT HAI CON SỐ TRỞ LẠI', big='2008 · 2011', sub=['Mỗi lần, vàng lại là chỗ trú chân quen thuộc'])),
 (53, 53, dict(type='stat', kicker='THUẬT NGỮ', big='Thanh khoản', sub=['Khả năng bán nhanh, nhận tiền ngay'])),
 (69, 75, dict(type='bars', title='NGƯỜI VIỆT GIỮ BAO NHIÊU VÀNG? (ước tính)', rows=[('Cách cộng nhập khẩu', 450, '400–500 tấn', GOLD), ('Hiệp hội, chuyên gia', 400, '300–500 tấn', GOLD), ('So với khu vực (TBKTSG)', 2000, '≈ 2.000 tấn', RED)])),
 (77, 79, dict(type='stat', kicker='NHU CẦU VÀNG MIẾNG, VÀNG XU · VIỆT NAM 2025', big='≈ 12 tấn', sub=['Quý 1: giảm 15% so với cùng kỳ', 'Quý 4: nhu cầu đầu tư chỉ còn ≈ 7 tấn'])),
 (84, 86, dict(type='bars', title='GIÁ MỘT LƯỢNG · CUỐI THÁNG 12/2026', rows=[('Vàng thế giới quy đổi', 115, '113–118 triệu', BLUE), ('Vàng miếng SJC bán ra', 134, '≈ 134 triệu', GOLD)])),
 (105, 107, dict(type='drop', title='NĂM 2026: TỪ ĐỈNH ĐẾN CUỐI NĂM', rows=[('Vàng thế giới (USD / ounce)', '5.600', '3.600'), ('SJC (triệu đồng / lượng)', '190', '134')])),
 (128, 129, dict(type='stat', kicker='TỶ TRỌNG VÀNG TRONG DANH MỤC', big='5 – 10%', sub=['Mức thường được nhắc tới, không phải quy tắc cứng'])),
 (135, 136, dict(type='list', title='4 CÂU HỎI TRƯỚC KHI GIỮ VÀNG', items=['Giữ vàng để làm gì?', 'Giữ trong bao lâu?', 'Vàng chiếm bao nhiêu phần tài sản?', 'Giá giảm 1/3, gia đình có chịu được?'])),
 (159, 159, dict(type='stat', kicker='VIDEO TIẾP THEO', big='Ai quyết định?', sub=['Giá vàng trên thế giới do ai đặt ra?'])),
]

import re
WORRY_RE = re.compile(r'giảm|mất giá|lạm phát|rủi ro|thua lỗ|mặt trái|không ai biết|ước tính|chênh|mất cắp|cháy|khủng khiếp|đau đớn|bốc hơi|không sinh', re.I)
HAPPY_RE = re.compile(r'yên tâm|đám cưới|chào đời|tin ngay|tỉnh táo|hiểu vàng|đăng ký|cảm ơn|con gái|hiểu về|vui', re.I)
def mood(text, part_eyes, part_brow):
    """-> (eyes, brow) for a beat from its text."""
    if text.rstrip().endswith('?'): return 'open', (.5, 0)
    if HAPPY_RE.search(text): return 'happy', (.2, -.3)
    if WORRY_RE.search(text): return 'open', WORRY
    return part_eyes, part_brow
