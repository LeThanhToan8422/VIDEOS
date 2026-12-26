"""Direction for ep40 (chi Ha and three friends: gold, USD or Bitcoin)."""
import json, pathlib
import characters, chars_ep40
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood as base_mood

characters.hoi_ban = chars_ep40.hoi_ban
CHAR = 'hoi_ban'
light('f_save', (1, .92, .68), (.6, .85, 1), (1.02, 1.0, .95))
light('f_power', (1, .85, .6), (.7, .65, 1), (1.04, .96, .95), .9)
light('f_gold', (1, .9, .55), (.7, .7, 1), (1.05, .99, .9), .9)
light('f_usd', (.95, 1, .8), (1, .85, .55), (.98, 1.01, .96))
light('f_btc', (.85, .85, 1), (1, .7, .45), (.96, .96, 1.06))
light('f_race', (1, .92, .7), (.6, .85, 1), (1.0, .99, .98))
light('f_table', (1, .9, .7), (.7, .65, 1), (1.01, .97, 1.0))
light('f_tips', (.85, .9, 1), (1, .85, .55), (.98, .99, 1.03))
light('f_jars', (1, .9, .68), (.7, .65, 1), (1.02, .98, .97))
light('f_series', (1, .85, .55), (.6, .6, 1), (1.05, .95, .92), .9)

PART = {1: ('f_save', 540, 150, 1.0, 1.08, 1000, 'open', OPEN),
        2: ('f_power', 540, 145, 1.0, 1.08, 1000, 'open', OPEN),
        3: ('f_gold', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        4: ('f_usd', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        5: ('f_btc', 540, 145, 1.0, 1.1, 1000, 'open', WORRY),
        6: ('f_race', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        7: ('f_table', 540, 135, 1.0, 1.06, 1000, 'open', OPEN),
        8: ('f_tips', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        9: ('f_jars', 540, 145, 1.0, 1.08, 1000, 'open', OPEN),
        10: ('f_series', 540, 150, 1.0, 1.1, 1000, 'happy', OPEN)}

_beats = json.load(open(pathlib.Path(__file__).with_name('beats.json'), encoding='utf-8'))
_by_text = {b['text']: b['id'] for b in _beats}


def who(i):
    """(friend on screen next to Ha, who is speaking)."""
    if i in (6, 7, 8): return 'dung', 'dung'
    if i in (9, 10): return 'phuong', 'phuong'
    if 11 <= i <= 14: return 'khoa', 'khoa'
    return None, 'ha'


def mood(text, eyes, brow):
    chars_ep40.STATE['friend'], chars_ep40.STATE['talk'] = who(_by_text[text])
    return base_mood(text, eyes, brow)


CARDS = soft([
    (27, 28, stat('CPI VIỆT NAM · 2026', '+4,44%', 'bình quân 11 tháng', 'Riêng tháng 11: +3,14% so cùng kỳ')),
    (43, 45, stat('VÀNG THẾ GIỚI · 2026 (khoảng)', '5.600 → 3.600', 'đô la một ounce', 'Từ đầu năm: giảm hơn 15%')),
    (46, 47, stat('VÀNG MIẾNG TRONG NƯỚC', '≈ 3%', 'chênh lệch mua bán (khoảng)')),
    (52, 53, stat('ĐÔ LA · DỰ TRỮ THẾ GIỚI', '≈ 57%', 'chỉ số đô la 2026: khoảng +8%')),
    (62, 64, stat('TIỀN GỬI USD CÁ NHÂN Ở VN', '0%/năm')),
    (65, 66, stat('TIẾT KIỆM VND · ĐẦU THÁNG 12', '4,75–7,5%', 'một năm, tùy kỳ hạn và ngân hàng')),
    (74, 75, stat('BITCOIN (khoảng)', '126.000 → 45.000', 'đô la · đỉnh 6/10/2025', 'Thấp hơn đỉnh khoảng 65%')),
    (77, 77, stat('2021 → 2022 (khoảng)', '68.800 → 17.700', 'đô la · giảm gần ba phần tư')),
    (94, 94, dict(type='bars', title='ĐÔ LA NĂM 2026 (khoảng)', rows=[('So với rổ tiền tệ lớn', 8, '+8%', BLUE), ('So với đồng Việt Nam', 2, '+2%', GOLD)])),
    (98, 99, stat('ƯỚC TÍNH NĂM 2026', '+1 đến 3 điểm', 'lãi tiết kiệm VND trừ lạm phát', 'Chỉ là kết quả một năm')),
    (133, 134, stat('GỢI Ý CỦA MỘT SỐ CHUYÊN GIA', 'Vàng 5–10%', 'tài sản · không phải quy tắc')),
    (147, 147, stat('LƯU Ý', 'Không phải', 'lời khuyên đầu tư')),
    (156, 158, stat('SERIES MỚI', 'Chứng khoán', 'hoạt động như thế nào?')),
])
