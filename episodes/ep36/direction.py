"""Direction for ep36 (ong Thanh, 'is gold really a safe haven')."""
import characters, chars_ep36
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.ong_thanh = chars_ep36.ong_thanh
CHAR = 'ong_thanh'
light('store', (1, .95, .72), (.6, .8, 1), (1.02, 1.0, .95))
light('shields', (.85, .9, 1), (1, .85, .55), (.98, .99, 1.03))
light('shine', (1, .9, .5), (1, .7, .4), (1.05, .99, .88))
light('history', (1, .9, .6), (.6, .9, .85), (1.0, 1.0, .95))
light('panic', (1, .45, .35), (.6, .6, 1), (1.06, .92, .9), .9)
light('rates', (.6, 1, .8), (1, .85, .5), (.96, 1.02, .97), .9)
light('costs', (1, .85, .65), (.7, .65, 1), (1.04, .96, .95))
light('vnrisk', (.7, .95, 1), (1, .85, .55), (.97, 1.01, 1.03))
light('guard', (1, .92, .7), (.65, .65, 1), (1.0, .98, .99))

# Part 4 covers both the 2008/2020 panics and the long declines: two scenes via a per-beat override is not supported, so it uses 'history'.
PART = {1: ('store', 450, 165, 1.0, 1.15, 1000, 'open', WORRY),
        2: ('shields', 540, 150, 1.0, 1.1, 1000, 'open', OPEN),
        3: ('shine', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        4: ('history', 540, 145, 1.0, 1.08, 1000, 'open', WORRY),
        5: ('rates', 540, 150, 1.0, 1.12, 1000, 'open', WORRY),
        6: ('costs', 540, 145, 1.0, 1.1, 1000, 'open', OPEN),
        7: ('vnrisk', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        8: ('guard', 540, 135, 1.0, 1.06, 1000, 'open', OPEN),
        9: ('store', 620, 170, 1.05, 1.2, 1000, 'open', OPEN),
        10: ('store', 540, 160, 1.0, 1.15, 1000, 'happy', OPEN)}

CARDS = soft([
    (6, 6, stat('ÔNG THÀNH MUA (số minh họa)', '950 triệu', '5 lượng × khoảng 190 triệu đồng')),
    (8, 9, stat('NẾU BÁN CUỐI THÁNG 12 (minh họa)', '≈ −31%', 'mất khoảng 300 triệu đồng', 'Giá mua vào khoảng 130,5 triệu/lượng', col=RED)),
    (48, 49, stat('KHỦNG HOẢNG 2008 · USD/OUNCE', '≈ 700', 'đáy tháng 11, thấp hơn đỉnh khoảng 30%', col=RED)),
    (51, 51, stat('SAU ĐÓ, ĐẾN THÁNG 8/2011', '≈ +170%', 'Vàng hồi phục mạnh', col=GREEN)),
    (55, 55, stat('THÁNG 3/2020', '≈ −14%', 'từ đỉnh xuống đáy, rồi phục hồi', col=RED)),
    (81, 82, stat('CHÊNH MUA – BÁN VÀNG MIẾNG SJC', '≈ 4 triệu', 'đồng mỗi lượng, khoảng 3% giá trị')),
    (107, 115, dict(type='list', title='CÂU HỎI TRƯỚC KHI MUA', items=['Bạn đang sợ điều gì?', 'Bạn giữ trong bao lâu?', 'Vàng chiếm bao nhiêu tài sản?', 'Giảm 1/3 có chịu được không?'])),
    (131, 131, stat('VIDEO TIẾP THEO', 'In tiền?', 'Vì sao không thể giàu nhờ in tiền')),
])
