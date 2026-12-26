"""Direction for ep38 (bac Binh, 'what are foreign reserves')."""
import characters, chars_ep38
from cards import GOLD, RED, GREEN, BLUE
from ep_common import OPEN, WORRY, light, stat, soft, pose, mood

characters.bac_binh = chars_ep38.bac_binh
CHAR = 'bac_binh'
light('grocery', (1, .92, .65), (.6, .85, 1), (1.02, 1.0, .94))
light('tinbox', (1, .92, .7), (.6, .75, 1), (.99, .99, 1.02))
light('holdings', (1, .92, .7), (.6, 1, .85), (.98, 1.01, .97))
light('uses', (1, .9, .7), (.7, .65, 1), (1.01, .97, 1.0))
light('asia97', (1, .5, .4), (.6, .6, 1), (1.06, .92, .9), .9)
light('vault', (.9, .95, 1), (1, .85, .5), (.98, .99, 1.04))
light('tradeoff', (1, .92, .7), (.6, .85, 1), (1.0, .99, .98))
light('vnres', (1, .88, .55), (.7, .7, 1), (1.05, .98, .9), .9)
light('myths', (.85, .9, 1), (1, .85, .55), (.98, .99, 1.03))

PART = {1: ('grocery', 440, 160, 1.0, 1.15, 1000, 'open', OPEN),
        2: ('holdings', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        3: ('uses', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        4: ('asia97', 540, 145, 1.0, 1.1, 1000, 'open', WORRY),
        5: ('vault', 540, 150, 1.0, 1.15, 1000, 'open', OPEN),
        6: ('tradeoff', 540, 135, 1.0, 1.06, 1000, 'open', OPEN),
        7: ('vnres', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        8: ('myths', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        9: ('tinbox', 540, 140, 1.0, 1.08, 1000, 'open', OPEN),
        10: ('grocery', 540, 155, 1.0, 1.15, 1000, 'happy', OPEN)}

CARDS = soft([
    (24, 25, stat('DỰ TRỮ NGOẠI TỆ TOÀN CẦU · CUỐI 2025', '≈ 13.000 tỷ', 'đô la (IMF)', 'Đô la Mỹ ≈ 57%, nhân dân tệ ≈ 2%')),
    (26, 26, stat('NGÂN HÀNG TRUNG ƯƠNG NẮM', '≈ 18%', 'lượng vàng trên mặt đất')),
    (41, 41, stat('NGƯỠNG THAM KHẢO', '≈ 3 tháng', 'nhập khẩu · mỗi nước có hoàn cảnh riêng')),
    (61, 62, stat('TRUNG QUỐC · CUỐI THÁNG 11/2026', '≈ 3.384 tỷ', 'đô la · giảm khoảng 21 tỷ trong tháng')),
    (64, 65, stat('VÀNG CỦA TRUNG QUỐC · CUỐI 11/2026', '≈ 78,94 triệu', 'ounce · tăng 640 nghìn ounce', 'khoảng 20 tấn')),
    (66, 66, stat('NHTW MUA RÒNG VÀNG · 2025', '≈ 863 tấn', 'mức cao so với lịch sử')),
    (96, 96, dict(type='bars', title='TRONG NĂM 2026 (khoảng)', rows=[('Đô la trên thế giới', 8, '+8%', BLUE), ('Đô la so với đồng Việt Nam', 2, '+2%', GOLD)])),
    (101, 104, stat('ĐỀ XUẤT SỬA NGHỊ ĐỊNH 50/2014', 'Thêm SDR', 'và công cụ can thiệp tỷ giá', 'Mới là đề xuất, chưa có hiệu lực')),
    (127, 129, dict(type='list', title='3 ĐIỀU MANG THEO', items=['Ngoại tệ, vàng, SDR của NHTW', 'Tỷ giá, thanh toán, tin, đệm', 'Có chi phí, phải đánh đổi'])),
    (133, 133, stat('VIDEO TIẾP THEO', 'Mạnh hay yếu?', 'Đồng tiền nào có lợi cho quốc gia')),
])
