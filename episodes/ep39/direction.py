"""Direction for ep39 (Ha in Tokyo and Tuan in Zurich, strong vs weak currency)."""
import json, pathlib
import characters, chars_ep39
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood as base_mood

characters.duo = chars_ep39.duo
CHAR = 'duo'
light('call', (1, .9, .7), (.6, .75, 1), (1.0, .99, 1.01))
light('meaning', (1, .92, .7), (.6, 1, .85), (.98, 1.01, .97))
light('zurich', (.9, .95, 1), (1, .85, .55), (.98, .99, 1.04))
light('snb', (1, .7, .55), (.65, .6, 1), (1.05, .94, .95), .9)
light('tokyo', (1, .75, .6), (.7, .65, 1), (1.05, .96, .94), .9)
light('race', (1, .9, .65), (.6, .75, 1), (1.02, .99, .94))
light('vnflow', (1, .92, .65), (.6, .9, 1), (1.02, 1.0, .95))
light('roles', (1, .9, .7), (.7, .65, 1), (1.01, .97, 1.0))
light('recap', (1, .92, .7), (.6, .85, 1), (1.0, .99, .99))

PART = {1: ('call', 540, 150, 1.0, 1.08, 1000, 'open', OPEN),
        2: ('meaning', 540, 150, 1.0, 1.08, 1000, 'open', OPEN),
        3: ('zurich', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        4: ('snb', 540, 145, 1.0, 1.1, 1000, 'open', WORRY),
        5: ('tokyo', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        6: ('race', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        7: ('vnflow', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        8: ('roles', 540, 135, 1.0, 1.06, 1000, 'open', OPEN),
        9: ('recap', 540, 145, 1.0, 1.08, 1000, 'open', OPEN),
        10: ('call', 540, 150, 1.0, 1.1, 1000, 'happy', OPEN)}

_beats = json.load(open(pathlib.Path(__file__).with_name('beats.json'), encoding='utf-8'))
_by_text = {b['text']: b['id'] for b in _beats}


def who(i):
    """(who is on screen, who is speaking) for a beat."""
    if i in (6, 7): return 'both', 'ha'
    if i in (8, 9, 10): return 'both', 'tuan'
    if i == 3: return 'both', 'ha'
    if i == 4: return 'both', 'tuan'
    if 29 <= i <= 56: return 'tuan', 'tuan'
    if 57 <= i <= 93: return 'ha', 'ha'
    if i in (120, 121): return 'both', 'ha'
    if i == 122: return 'both', 'tuan'
    return 'both', 'both'


def mood(text, eyes, brow):
    chars_ep39.STATE['show'], chars_ep39.STATE['talk'] = who(_by_text[text])
    return base_mood(text, eyes, brow)


CARDS = soft([
    (45, 45, stat('THỤY SĨ · TỪ 2011', '1,20', 'franc đổi 1 euro: mức sàn')),
    (47, 47, stat('15/1/2015 · LÃI SUẤT', '−0,75%', 'đồng thời bỏ mức sàn 1,20')),
    (49, 49, stat('FRANC TĂNG SO VỚI EURO', '≈ 30%', 'có lúc, theo nhiều báo cáo')),
    (69, 69, stat('THÁNG 6/2024', '> 160 yên', 'đổi 1 đô la', 'Yên yếu nhất kể từ 1986')),
    (70, 70, stat('NĂM 2026', '≈ 163 yên', 'đổi 1 đô la (khoảng)')),
    (101, 101, dict(type='bars', title='TRONG NĂM 2026 (khoảng)', rows=[('Chỉ số đô la', 8, '+8%', BLUE), ('Đô la so với đồng Việt Nam', 2, '+2%', GOLD)])),
    (125, 129, dict(type='list', title='3 ĐIỀU MANG THEO', items=['Mạnh, yếu chỉ là hướng giá', 'Tốc độ thay đổi quan trọng', 'Lợi thế đến từ năng suất'])),
    (133, 134, stat('VIDEO CUỐI SERIES', 'Vàng, USD, BTC?', 'Tài sản nào giữ sức mua')),
])
