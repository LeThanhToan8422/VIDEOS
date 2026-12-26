"""ep39 beats 57-138."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep39 import HA, TUAN, ha, tuan, yen, chf, tokyo, zurich, videocall, side, crate, price

# ---------------------------------------------------------------- weak (57-77)
@shot(57, sfx='fall@.3')
def _(s):
    cr = S(s, 'wine'); side(s, False)
    yen(s, 540, mix(520, 800, s.ramp(.1, .6)), 200, 0); arrow(cr, (850, 480), (850, 900), '#FF6A5A', 40, s.ramp(.15, .6))
    ex(s, pose='point_up')

@shot(58, sfx='coins@.4 ding@.7')
def _(s):
    cr = S(s, 'green'); side(s, False)
    put(s, 300, 820, .1, lambda c: crate(c, 300, 850, 350, 'HÀNG XUẤT'))
    put(s, 720, 640, .3, lambda c: (poly(c, [(600, 560), (820, 560), (880, 640), (820, 720), (600, 720)], '#FFF4DC', 8), text(c, 'RẺ', 720, 670, 84, '#1C7A44')))
    act(s, BOSS, 830, 1190, 85, 'happy', 'cheer', seed=1)
    lab(s, 540, 450, 'xuất khẩu cạnh tranh hơn', .55, 42)
    ex(s, R=68, fy=F+200, pose='present', face='glad')

@shot(59, sfx='coins@.45')
def _(s):
    cr = S(s, 'stage'); side(s, False)
    put(s, 290, 620, .05, lambda c: factory(c, 290, 740, 340))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 280, 220+220*s.ramp(.35, .75), '#3F9A5A', 'lãi quy ra nội tệ'))
    lab(s, 420, 870, 'nếu yếu tố khác không đổi', .15, 36)
    ex(s, R=68, fy=F+200, pose='point_up')

@shot(60, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    s.cam(1.0, 1.08); tokyo(s); cr = s.cr
    for k, who in enumerate((SON, WOMAN, BOSS)):
        act(s, who, 200+k*340, F+40, 120, 'happy', 'point_up' if k == 1 else 'wave', seed=k, walk=(200+k*340-1000, k*.08, .45+k*.08))
    lab(s, 540, 450, 'du lịch quốc tế có xu hướng tăng', .45, 40, '#1C7A44')

@shot(61, sfx='pop@.3 ding@.7')
def _(s):
    cr = S(s, 'green'); side(s, False)
    put(s, 790, 780, .1, lambda c: crate(c, 790, 800, 300, 'nhập: ĐẮT'))
    put(s, 290, 780, .2, lambda c: crate(c, 290, 800, 300, 'hàng nội'))
    act(s, WOMAN, mix(780, 320, s.ramp(.35, .7)), 1270, 90, 'happy', 'point_l', legs='walk' if .35 < s.u < .7 else 'stand', yaw=-60 if .35 < s.u < .7 else 0)
    lab(s, 540, 450, 'người mua chuyển sang hàng nội', .5, 40)
    ex(s, x=900, R=65, fy=F+205, pose='present')

@shot(62, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 620, .1, lambda c: warn(c, 540, 660, 380))
    head(s, 'nhưng cũng có mặt trái', .2, 290, 54, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(63, sfx='pop@.2 pop@.35 pop@.5 rise@.75')
def _(s):
    cr = S(s, 'night'); side(s, False)
    put(s, 220, 600, .1, lambda c: oil(c, 220, 700, 200)); lab(s, 220, 770, 'năng lượng', .15, 36)
    put(s, 540, 620, .25, lambda c: (ell(c, 540, 620, 130, 90, '#E8A850', 8), ell(c, 520, 590, 40, 30, '#C8303A', 6), ell(c, 590, 610, 36, 26, '#3F9A5A', 6))); lab(s, 540, 770, 'thực phẩm', .3, 36)
    put(s, 860, 640, .4, lambda c: crate(c, 860, 710, 220, 'liệu')); lab(s, 860, 770, 'nguyên liệu', .45, 36)
    a = s.ramp(.6, .85)
    arrow(cr, (340, 960), (mix(340, 740, a), 880), '#FF6A5A', 30, a); lab(s, 820, 960, 'lạm phát', .75, 46, '#C8202C')
    ex(s, R=65, fy=F+205, pose='point_up', face='worry')

@shot(64, sfx='fall@.3')
def _(s):
    cr = S(s, 'wine'); side(s, False)
    v = s.ramp(.1, .75)
    put(s, 540, 540, 0, lambda c: note(c, 540, 540, mix(620, 320, v), label='sức mua'))
    act(s, LAN, 290, 1050, 105, 'sad', 'hold'); act(s, MAN, 790, 1050, 105, 'worry', 'cheek', seed=1)
    ex(s, R=65, fy=F+205, pose='present')

@shot(65, sfx='thump@.35')
def _(s):
    cr = S(s, 'night'); side(s, False)
    w = 320+180*s.ramp(.2, .7)
    put(s, 640, 700, 0, lambda c: (box(c, 640-w/2, 920-w, w, w, '#54506A', 24, 9), text(c, 'NỢ $', 640, 920-w*.4, w*.24, '#FFFFFF')))
    act(s, MAN, 190, 1050, 110, 'shock', 'cheek')
    lab(s, 540, 1020, 'nợ ngoại tệ nặng thêm', .45, 46, '#C8202C')
    ex(s, x=930, R=65, fy=F+205, pose='present', face='serious')

@shot(66, sfx='coins@.3 rise@.6')
def _(s):
    cr = S(s, 'wine')
    head(s, 'mất niềm tin → vốn bỏ chạy', .02, 280, 48, '#C8202C')
    for k in range(14):
        a = s.t*2.4+k*.45; r = 50+k*22
        obj(s, lambda c, a=a, r=r, k=k: note(c, 540+math.cos(a)*r, 640+math.sin(a)*r*.7, 90+k*5, rot=a), .1)
    lab(s, 540, 970, 'vòng xoáy như ở các nước siêu lạm phát', .6, 38)
    ex(s, R=65, fy=F+205, pose='point_up', face='shock')

@shot(67, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); tokyo(s); cr = s.cr
    yen(s, 540, 620, 180, .2)
    lab(s, 540, 450, 'Nhật Bản, ví dụ sinh động', .1, 46)
    ex(s, R=110, fy=F+90, pose='point_up')

@shot(68, sfx='rise@.35 fall@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'lãi suất: Nhật rất thấp, Mỹ tăng mạnh', .02, 270, 40)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 900, 300, 70, '#E8502A', 'Nhật'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 300, 100+420*s.ramp(.25, .6), '#3A8AD0', 'Mỹ'))
    yen(s, 540, mix(520, 800, s.ramp(.6, .9)), 100, .55)
    ex(s, R=65, fy=F+205, pose='present')

@shot(69, sfx='fall@.35 ding@.7')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 430, .05, lambda c: calendar(c, 540, 430, 300, 'THÁNG 6', '2024'))
    panel(s, 540, 780, 780, 300, '1 đô la đổi được', '> 160 yên', 120, .35, '#FF8A6A')
    lab(s, 540, 1000, 'yếu nhất kể từ 1986', .65, 46, '#C8202C')
    ex(s, R=65, fy=F+205, pose='point_up', face='wow')

@shot(70, sfx='fall@.45')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 440, .05, lambda c: calendar(c, 540, 440, 320, 'NĂM', '2026'))
    panel(s, 540, 800, 780, 300, '1 đô la đổi được', '≈ 163 yên', 120, .35, '#FF6A5A')
    ex(s, R=68, fy=F+200, pose='present', face='serious')

@shot(71, sfx='thump@.3 thump@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ NHẬT'); cr = s.cr
    put(s, 290, 680, .25, lambda c: calendar(c, 290, 680, 300, 'THÁNG', '4'))
    put(s, 640, 680, .45, lambda c: calendar(c, 640, 680, 300, 'THÁNG', '5'))
    yen(s, 900, 960, 80, 0); arrow(cr, (900, 1180), (900, 1060), '#3FBF5A', 30, s.ramp(.55, .75))
    lab(s, 540, 270, 'can thiệp mạnh để chặn đà rơi', .1, 44, '#C8202C')
    act(s, OFFICIAL, 430, F+150, 100, 'serious', 'stop')

@shot(72, sfx='rise@.2 scratch@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'tác động nhanh chóng bị xóa', .02, 270, 46)
    price(s, [6, 7, 8.2, 5.8, 6.4, 7.2, 8.4, 9], s.ramp(.1, .8), [(3, 'can thiệp', 80)], c='#FF6A5A')
    lab(s, 540, 1000, 'yên trên 1 đô la (đường minh họa)', .3, 34)
    ex(s, R=65, fy=F+205, pose='shrug')

@shot(73, sfx='pop@.25 pop@.5 coins@.75')
def _(s):
    cr = S(s, 'green')
    head(s, 'ai được lợi?', .02, 280, 52, '#1C7A44')
    put(s, 270, 620, .1, lambda c: (box(c, 120, 580, 300, 100, '#C8303A', 40, 8), box(c, 180, 520, 170, 80, '#C8303A', 30, 8), ell(c, 180, 690, 45, 45, '#2A2430', 7), ell(c, 360, 690, 45, 45, '#2A2430', 7))); lab(s, 270, 800, 'ô tô', .15, 38)
    put(s, 800, 620, .35, lambda c: (box(c, 660, 520, 280, 190, '#17141C', 18, 8), box(c, 680, 540, 240, 150, '#3A8AD0', 8, 0))); lab(s, 800, 800, 'điện tử', .4, 38)
    for k, who in enumerate((MAN, WOMAN)): act(s, who, 380+k*320, 1220, 62, 'happy', 'wave', seed=k, shadow=False)
    lab(s, 540, 890, '+ rất đông du khách', .65, 42)
    ex(s, x=940, R=62, fy=F+210, pose='point_l', face='glad')

@shot(74, sfx='rise@.3 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'người dân Nhật trả nhiều hơn', .02, 270, 46, '#C8202C')
    a = s.ramp(.15, .55)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 900, 300, 200+300*a, '#E8502A', 'giá năng lượng, ăn'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 300, 200+70*a, '#3A8AD0', 'tiền lương'))
    lab(s, 540, 1020, 'lương không tăng kịp giá (minh họa)', .65, 36)
    ex(s, R=62, fy=F+210, pose='present', face='worry')

@shot(75, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 600, 0, lambda c: scale(c, .2*math.sin(s.t*2), lambda c2, x, y: factory(c2, x, y, 190), lambda c2, x, y: house(c2, x, y, 160), 540, 420, 290))
    head(s, 'giúp ngành này, làm khổ ngành khác', .1, 280, 40)
    ex(s, x=180, R=80, fy=F+170, pose='present')

@shot(76, sfx='pop@.2 pop@.5')
def _(s):
    cr = S(s, 'green')
    chf(s, 290, 620, 170, .05); yen(s, 790, 620, 170, .25)
    for k, x in enumerate((290, 790)): check_mark(cr, x-80, 880, 60, s.at(.45+k*.1)); cross_mark(cr, x+80, 880, 50, s.at(.55+k*.1))
    head(s, 'mạnh hay yếu đều có hai mặt', .02, 290, 46)
    ex(s, pose='present')

@shot(77, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 720, 380))
    head(s, 'vậy các nước nên làm gì?', .15, 290, 52)
    ex(s, pose='think', face='think')

# ---------------------------------------------------------------- devaluation race (78-93)
@shot(78, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 540, 640, .2, lambda c: (box(c, 440, 560, 200, 200, '#8A2A30', 30, 9), text(c, '?', 540, 710, 150, '#FFD97A')))
    head(s, 'một cám dỗ có từ lâu', .1, 290, 52)
    ex(s, pose='point_up', face='think')

@shot(79, sfx='fall@.45')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, 0, lambda c: coin(c, 540, mix(480, 780, s.ramp(.35, .75)), 180, '₫', '#F4A23C'))
    arrow(cr, (840, 440), (840, 860), '#FF6A5A', 40, s.ramp(.35, .75))
    head(s, 'sao không cố tình hạ giá?', .15, 290, 52, '#C8202C')
    ex(s, pose='shrug', face='think')

@shot(80, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 540, 640, .15, lambda c: calendar(c, 540, 640, 460, 'THẬP NIÊN', '1930'))
    head(s, 'nhiều nước đã thử', .4, 290, 52)
    ex(s, pose='point_up')

def race(s, n=4, a=.05, fall=(.3, .9)):
    for k in range(n):
        x = 160+k*(760/(n-1))
        v = s.ramp(fall[0]+k*.08, fall[0]+k*.08+.3)
        put(s, x, 600, a+k*.05, lambda c, x=x, v=v, k=k: coin(c, x, mix(480, 800, v), 100, ('$', '€', '£', '¥')[k % 4]))
        arrow(s.cr, (x, 880), (x, 980), '#FF6A5A', 24, v)

@shot(81, sfx='fall@.3 fall@.45 fall@.6')
def _(s):
    cr = S(s, 'night'); race(s)
    head(s, 'lần lượt phá giá để giành lợi thế', .02, 280, 42)
    ex(s, R=68, fy=F+200, pose='present')

@shot(82, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine'); race(s, 4, 0, (-1, -1))
    head(s, 'tất cả cùng làm → không ai thắng', .2, 290, 46, '#C8202C')
    cross_mark(cr, 540, 720, 220, s.at(.55))
    ex(s, pose='shrug', face='serious')

@shot(83, sfx='fall@.3')
def _(s):
    cr = S(s, 'night')
    head(s, 'thương mại thế giới co lại', .02, 270, 48, '#C8202C')
    r = 300-150*s.ramp(.1, .75)
    put(s, 540, 650, 0, lambda c: globe(c, 540, 650, r, s.t))
    for k, (dx, dy) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
        arrow(cr, (540+dx*430, 650+dy*330), (540+dx*(r+30), 650+dy*(r+30)), '#FF6A5A', 26, s.ramp(.2, .6))
    lab(s, 540, 1040, 'mỗi nước đều thiệt', .6, 44)
    ex(s, x=180, R=65, fy=F+205, pose='present', face='worry')

@shot(84, sfx='thump@.4')
def _(s):
    cr = S(s, 'stage')
    panel(s, 540, 620, 860, 380, 'chính sách', '"bần cùng hóa láng giềng"', 62, .25, '#FF8A6A')
    head(s, 'các nhà kinh tế gọi là', .02, 290, 48)
    ex(s, pose='point_up')

@shot(85, sfx='ding@.5')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 620, .1, lambda c: doc(c, 540, 640, 440, 'CAM KẾT', ('không cạnh tranh', 'phá giá'), 'ĐỒNG Ý', s.ramp(.45, .65)))
    for k, x in enumerate((140, 940)): act(s, (MAN, WOMAN)[k], x, 1050, 75, 'happy', 'give' if k == 0 else 'take', seed=k)
    ex(s, R=65, fy=F+205, pose='present')

@shot(86, sfx='pop@.35')
def _(s):
    cr = S(s, 'night')
    head(s, 'Mỹ theo dõi nước thặng dư lớn', .02, 280, 46)
    put(s, 540, 620, .1, lambda c: globe(c, 540, 620, 230, s.t))
    x = 540+math.sin(s.t*1.6)*200
    put(s, x, 620, .2, lambda c: (ell(c, x, 620, 140, 140, '#BFE0EA', 14, .45), line(c, [(x+105, 725), (x+220, 860)], '#4A4458', 44)))
    act(s, OFFICIAL, 180, F+150, 90, 'serious', 'hang', look=(.7, -.6))
    ex(s, x=900, R=65, fy=F+205, pose='point_up')

@shot(87, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 640, .05, lambda c: (ell(c, 540, 720, 300, 80, '#E8E4EE', 9), ell(c, 540, 690, 180, 110, '#E8A850', 9)))
    cross_mark(cr, 810, 540, 90, s.at(.45))
    head(s, 'phá giá không phải bữa trưa miễn phí', .1, 290, 40, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(88, sfx='click@.3')
def _(s):
    cr = S(s, 'stage')
    head(s, 'lợi ích xuất khẩu đến CHẬM', .02, 270, 46)
    put(s, 290, 560, .1, lambda c: doc(c, 290, 580, 260, 'HỢP ĐỒNG'))
    put(s, 780, 560, .3, lambda c: clockface_spin(c, 780, 560, 150, s.t*.6))
    obj(s, lambda c: (line(c, [(100, 900), (980, 900)], '#8A90A8', 18), boat(c, mix(120, 560, s.u), 890, 260, False)))
    lab(s, 540, 1020, 'hợp đồng, chuỗi cung ứng cần thời gian', .5, 38)
    ex(s, x=930, R=62, fy=F+210, pose='present')

@shot(89, sfx='rise@.25 thump@.6')
def _(s):
    cr = S(s, 'wine')
    head(s, 'lạm phát đến NHANH', .02, 280, 54, '#C8202C')
    a = s.ramp(.1, .4)
    put(s, 540, 700, 0, lambda c: bar(c, 540, 930, 360, 160+360*a, '#E8502A', 'giá'))
    arrow(cr, (860, 920), (860, 460), '#FF6A5A', 40, a)
    ex(s, x=180, R=70, fy=F+195, pose='point_up', face='shock')

@shot(90, sfx='pop@.2 rise@.6')
def _(s):
    cr = S(s, 'night')
    head(s, 'nhập nhiều nguyên liệu để xuất khẩu', .05, 280, 40)
    put(s, 200, 680, .1, lambda c: crate(c, 200, 740, 240, 'nhập'))
    put(s, 540, 640, .25, lambda c: factory(c, 540, 760, 300))
    put(s, 880, 680, .4, lambda c: crate(c, 880, 740, 240, 'xuất'))
    for k in (0, 1): arrow(cr, (330+k*380, 680), (380+k*380, 680), '#FFD97A', 22, s.ramp(.3+k*.2, .5+k*.2))
    ex(s, pose='point_up')

@shot(91, sfx='rise@.3 fall@.65')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    panel(s, 290, 660, 440, 380, 'Việt Nam: chi phí đầu vào', 'TĂNG', 100, .2, '#FF8A6A')
    panel(s, 790, 660, 440, 380, 'lợi thế', 'bị bào mòn', 66, .55, '#FFD97A')
    head(s, 'đồng yếu đi cũng có giá', .02, 290, 48, '#C8202C')
    ex(s, pose='present')

@shot(92, sfx='thump@.4')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 640, .05, lambda c: coin(c, 290, 640, 140, 'rẻ', '#C8D8F0'))
    put(s, 790, 700, .4, lambda c: bar(c, 790, 880, 300, 360, '#3F9A5A', 'năng suất cao'))
    text(cr, '≠', 540, 690, 150, '#FF8A6A')
    head(s, 'không gì thay được năng suất', .1, 290, 46)
    ex(s, pose='point_up', face='serious')

@shot(93, sfx='ding@.45')
def _(s):
    cr = S(s, 'green')
    head(s, 'lợi thế bền vững đến từ', .02, 270, 48, '#1C7A44')
    card_txt(s, 500, 480, 760, 190, 'làm ra TỐT hơn, RẺ hơn', .2, '#2A6A4A', size=52); check_mark(cr, 940, 400, 60, s.at(.4))
    card_txt(s, 500, 760, 760, 190, 'đồng tiền rẻ', .65, '#54506A', size=60); cross_mark(cr, 940, 680, 55, s.at(.8))
    ex(s, pose='present')

# ---------------------------------------------------------------- Vietnam (94-108)
@shot(94, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    head(s, 'còn Việt Nam thì sao?', .2, 320, 54, '#C8202C')
    put(s, 540, 640, .25, lambda c: coin(c, 540, 640, 170, '₫', '#F4A23C'))
    ex(s, R=115, fy=F+80, pose='point_up')

@shot(95, sfx='rise@.4 ding@.75')
def _(s):
    cr = S(s, 'stage')
    head(s, 'một nền kinh tế xuất khẩu lớn', .05, 280, 46)
    obj(s, lambda c: (sea(c, s.t, 880), boat(c, mix(150, 800, s.u), 860, 420, False), box(c, mix(150, 800, s.u)-120, 720, 110, 80, '#E8503A', 8, 6), box(c, mix(150, 800, s.u), 720, 110, 80, '#3A8AD0', 8, 6)))
    panel(s, 540, 500, 760, 260, 'xuất khẩu sang Mỹ 2025', 'KỶ LỤC', 100, .45, '#8FE8B0')
    ex(s, R=62, fy=F+215, pose='point_up', face='glad')

@shot(96, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'night')
    head(s, 'đồng thời nhập rất nhiều', .02, 280, 48)
    put(s, 290, 700, .2, lambda c: crate(c, 290, 780, 340, 'nguyên liệu'))
    put(s, 790, 680, .5, lambda c: (box(c, 660, 640, 260, 140, '#8A90A8', 20, 8), ell(c, 720, 640, 50, 50, '#B8C0CC', 8), ell(c, 850, 640, 70, 70, '#B8C0CC', 8))); lab(s, 790, 860, 'máy móc', .55, 40)
    ex(s, pose='present')

@shot(97, sfx='ding@.45')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 600, 0, lambda c: scale(c, math.sin(s.t*2)*.05, lambda c2, x, y: text(c2, 'xuất', x, y, 60, '#FFFFFF'), lambda c2, x, y: text(c2, 'nhập', x, y, 60, '#FFFFFF'), 540, 420, 290))
    head(s, 'cả hai phía đều có trọng lượng', .1, 280, 44)
    ex(s, x=180, R=80, fy=F+170, pose='present')

@shot(98, sfx='thump@.25 thump@.65')
def _(s):
    cr = S(s, 'wine')
    panel(s, 290, 620, 440, 420, 'quá mạnh', 'khó xuất khẩu', 52, .1, '#FF8A6A')
    panel(s, 790, 620, 440, 420, 'quá yếu', 'lạm phát, nợ', 56, .55, '#FF8A6A')
    put(s, 290, 640, .25, lambda c: warn(c, 290, 660, 170)); put(s, 790, 640, .7, lambda c: warn(c, 790, 660, 170))
    ex(s, pose='present', face='serious')

def band(s, move=True):
    cr = s.cr
    obj(s, lambda c: box(c, 90, 400, 900, 520, '#141020', 26, 10), .2)
    for y, t, col_ in ((480, '+5%', '#FF8A6A'), (660, 'tỷ giá trung tâm', '#FFD97A'), (840, '−5%', '#FF8A6A')):
        line(cr, [(120, y), (960, y)], col_, 10, 1, [30, 20] if t[0] in '+−' else None); text(cr, t, 540, y-22, 40, col_)
    pts = [(120+k*30, 660+math.sin(k*.55)*70+math.sin(k*1.3)*25) for k in range(29)]
    n = max(2, int(len(pts)*(s.ramp(.1, .9) if move else 1)))
    line(cr, pts[:n], '#8FE8B0', 14); ell(cr, *pts[n-1], 18, 18, '#8FE8B0', 6)

@shot(99, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    card_txt(s, 540, 660, 800, 220, 'đường giữa: tỷ giá linh hoạt', .35, '#2A6A4A', size=48)
    act(s, OFFICIAL, 540, F+150, 105, 'calm', 'present')

@shot(100, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage'); band(s)
    head(s, 'biên độ ±5% quanh tỷ giá trung tâm', .05, 280, 40)
    lab(s, 540, 1000, 'dao động nhẹ (đường minh họa)', .5, 36)
    ex(s, R=65, fy=F+205, pose='point_up')

@shot(101, sfx='rise@.25 rise@.6')
def _(s):
    cr = S(s, 'night')
    head(s, '2026', .02, 270, 56)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 920, 300, 130*s.ramp(.1, .4), '#C8922A', 'đô la / đồng', '+≈2%'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 920, 300, 520*s.ramp(.5, .8), '#3A8AD0', 'chỉ số đô la', '+≈8%'))
    ex(s, R=65, fy=F+205, pose='present')

@shot(102, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (coin(c, 540, 640, 150, '₫', '#F4A23C'), coin(c, 220, 500, 80, '€'), coin(c, 860, 500, 80, '¥'), coin(c, 220, 840, 80, '£'), coin(c, 860, 840, 80, '$')))
    head(s, 'so với nhiều đồng tiền khác', .2, 290, 46)
    lab(s, 540, 1020, 'theo phép ước lượng đơn giản', .4, 36)
    ex(s, R=65, fy=F+205, pose='point_up')

@shot(103, sfx='rise@.35')
def _(s):
    cr = S(s, 'green')
    coin_y = mix(720, 540, s.ramp(.15, .55))
    put(s, 420, 640, 0, lambda c: coin(c, 420, coin_y, 170, '₫', '#F4A23C')); arrow(cr, (700, 860), (700, 440), '#3FBF5A', 40, s.ramp(.15, .55))
    head(s, 'đồng Việt Nam mạnh lên tương đối', .05, 280, 42)
    lab(s, 540, 970, 'cần theo dõi: xuất khẩu ngoài Mỹ', .55, 40, '#C8202C')
    ex(s, R=68, fy=F+200, pose='present')

@shot(104, sfx='coins@.3 coins@.6')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 700, 0, lambda c: tank(s, 540, 960, 420, 500, mix(.85, .55, s.ramp(.2, .7)), 'dự trữ'))
    for k in range(4):
        v = (s.u*1.5+k/4) % 1; obj(s, lambda c, v=v: coin(c, mix(750, 1020, v), mix(640, 520, v), 46, '$'), .1)
    head(s, 'cái giá của ổn định: áp lực dự trữ', .1, 280, 42)
    ex(s, x=180, R=70, fy=F+195, pose='present', face='serious')

@shot(105, sfx='thump@.4')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 620, 760, 240, 'cố làm yếu đồng tiền', .1, '#54506A', size=56); cross_mark(cr, 910, 490, 100, s.at(.45))
    head(s, 'Việt Nam không theo đuổi', .02, 290, 50)
    ex(s, pose='stop')

@shot(106, sfx='ding@.3 ding@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'mục tiêu được nêu rõ', .02, 290, 50)
    card_txt(s, 540, 500, 760, 200, 'ổn định tỷ giá', .25, '#2A6A4A', size=68); check_mark(cr, 950, 420, 60, s.at(.4))
    card_txt(s, 540, 780, 760, 200, 'kiềm chế lạm phát', .6, '#2A6A4A', size=62); check_mark(cr, 950, 700, 60, s.at(.75))
    ex(s, pose='point_up', face='glad')

@shot(107, sfx='pop@.3')
def _(s):
    cr = S(s, 'night')
    head(s, 'thặng dư thương mại lớn với Mỹ', .02, 280, 44)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 900, 300, 440*s.ramp(.1, .5), '#E8A23A', 'bán sang Mỹ'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 300, 130*s.ramp(.2, .6), '#3A8AD0', 'mua từ Mỹ'))
    lab(s, 540, 1020, 'cột minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='present')

@shot(108, sfx='thump@.35')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F, 140, 'think', 'think')
    lab(s, 540, 270, 'sức ép → thận trọng, có thể cả lý do chính trị', .3, 34, '#C8202C')

# ---------------------------------------------------------------- who are you (109-118)
def whoami(s, who, t, good, face, label_good, a=.05):
    """one viewpoint: a person, and whether a weak or strong currency helps"""
    head(s, t, a, 280, 48)
    act(s, who, 290, 1000, 115, face, 'present')
    card_txt(s, 760, 620, 470, 200, label_good, .35, '#2A6A4A' if good else '#8A2A30', size=44)

@shot(109, sfx='ding@.5')
def _(s):
    cr = S(s, 'plum')
    head(s, 'thay vì hỏi mạnh hay yếu...', .02, 290, 48)
    card_txt(s, 540, 620, 720, 260, 'BẠN LÀ AI?', .55, '#8A2A30', size=100)
    ex(s, pose='point_up', face='glad')

@shot(110, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'stage'); whoami(s, BOSS, 'nhà xuất khẩu', True, 'happy', 'yếu: có lợi')
    card_txt(s, 760, 860, 470, 200, 'mạnh: khó', .65, '#8A2A30', size=44)
    ex(s, R=68, fy=F+200, pose='point_up')

@shot(111, sfx='pop@.45')
def _(s):
    cr = S(s, 'green'); whoami(s, MAN, 'nhà nhập khẩu', True, 'happy', 'mạnh: có lợi')
    card_txt(s, 760, 860, 470, 200, 'yếu: khó', .6, '#8A2A30', size=44)
    lab(s, 290, 420, 'ngược lại', .15, 40)
    ex(s, R=68, fy=F+200, pose='present')

@shot(112, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'stage'); whoami(s, DAUGHTER, 'du học, mua hàng ngoại', True, 'glad', 'mạnh: nhẹ gánh')
    ex(s, R=68, fy=F+200, pose='point_up', face='glad')

@shot(113, sfx='pop@.3')
def _(s):
    cr = S(s, 'night'); whoami(s, LAN, 'người gửi tiết kiệm nội tệ', False, 'worry', 'tiền yếu đi...')
    put(s, 760, 880, .55, lambda c: note(c, 760, 880, 300, label='tiết kiệm'))
    ex(s, R=68, fy=F+200, pose='present')

@shot(114, sfx='fall@.3')
def _(s):
    cr = S(s, 'wine')
    v = s.ramp(.1, .75)
    put(s, 540, 450, 0, lambda c: note(c, 540, 450, mix(520, 300, v), label='sức mua'))
    put(s, 790, 850, .2, lambda c: crate(c, 790, 900, 280, 'hàng nhập'))
    act(s, LAN, 290, 1070, 110, 'sad', 'hold')
    head(s, 'bị bào mòn với hàng nhập', .15, 280, 46, '#C8202C')
    ex(s, R=65, fy=F+205, pose='present', face='serious')

@shot(115, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine'); whoami(s, SON, 'người có nợ ngoại tệ', False, 'shock', 'yếu: nợ nặng thêm')
    put(s, 760, 880, .5, lambda c: (box(c, 660, 800, 200, 190, '#54506A', 20, 9), text(c, 'NỢ $', 760, 920, 60, '#FFFFFF')))
    ex(s, R=68, fy=F+200, pose='point_up', face='serious')

@shot(116, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'green'); whoami(s, WOMAN, 'ngành du lịch', True, 'happy', 'yếu: hút khách')
    card_txt(s, 760, 860, 470, 200, 'mạnh: mất khách', .65, '#8A2A30', size=44)
    ex(s, R=68, fy=F+200, pose='present')

@shot(117, sfx='thump@.45')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (coin(c, 540, 640, 220, '?'),))
    for k, who in enumerate((BOSS, MAN, LAN, WOMAN)): act(s, who, 150+k*260, 1080, 62, 'think', 'shrug', seed=k, shadow=False)
    head(s, 'không đồng tiền nào thắng hết mọi người', .2, 290, 38, '#C8202C')
    ex(s, R=62, fy=F+215, pose='stop')

@shot(118, sfx='ding@.35')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 600, 0, lambda c: scale(c, math.sin(s.t*2.5)*.16, lambda c2, x, y: text(c2, 'được', x, y, 60, '#8FE8B0'), lambda c2, x, y: text(c2, 'thiệt', x, y, 60, '#FF8A6A'), 540, 420, 290))
    head(s, 'luôn là một sự đánh đổi', .4, 280, 50)
    ex(s, x=180, R=80, fy=F+170, pose='present')

# ---------------------------------------------------------------- back to Ha and Tuan (119-134)
@shot(119, sfx='click@.2 ding@.5')
def _(s):
    s.cam(1.0, 1.05); stage(s, 'night'); videocall(s, 'happy', 'happy', 'wave', 'wave')

@shot(120, sfx='pop@.3 coins@.65')
def _(s):
    s.cam(1.0, 1.08); tokyo(s); cr = s.cr
    ha(s, 330, F+40, 150, 'glad', 'present')
    for k, who in enumerate((SON, BOSS)): act(s, who, 700+k*220, F+40, 110, 'happy', 'wave', seed=k)
    lab(s, 540, 450, 'tiền yếu: du lịch nhộn nhịp, xuất khẩu ăn nên', .2, 34, '#1C7A44')

@shot(121, sfx='fall@.35')
def _(s):
    s.cam(1.0, 1.08); tokyo(s); cr = s.cr
    ha(s, 330, F+40, 155, 'sad', 'phone')
    put(s, 780, 800, 0, lambda c: bar(c, 780, 1000, 240, 440-220*s.ramp(.25, .7), '#E8502A', ''))
    lab(s, 540, 450, 'thu nhập tính ra ngoại tệ giảm', .2, 40, '#C8202C')

@shot(122, sfx='rise@.25 thump@.7')
def _(s):
    s.cam(1.0, 1.08); zurich(s); cr = s.cr
    tuan(s, 290, F+40, 150, 'happy' if s.u < .5 else 'worry', 'present')
    put(s, 780, 900, .45, lambda c: (factory(c, 780, 900, 300),)); act(s, BOSS, 800, F+120, 90, 'worry', 'carry', seed=1)
    lab(s, 540, 400, 'sức mua lớn, nhưng hãng xuất khẩu phải gồng', .2, 34)

@shot(123, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage')
    ha(s, 290, F, 150, 'glad', 'explain'); tuan(s, 790, F, 150, 'glad', 'explain', seed=1)
    head(s, 'không ai sai, không đồng nào "tốt hơn"', .2, 450, 40, '#1C7A44')

@shot(124, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'plum')
    head(s, 'ba điều mang theo', .02, 300, 54)
    for k in range(3): panel(s, 220+k*320, 640, 270, 340, 'điều', str(k+1), 170, .2+k*.2)
    ex(s, pose='point_up', face='glad')

@shot(125, sfx='ding@.35')
def _(s):
    cr = S(s, 'green')
    head(s, '1. mạnh/yếu chỉ là HƯỚNG của giá', .02, 270, 42)
    chf(s, 290, 640, 150, .1); yen(s, 790, 640, 150, .2)
    arrow(cr, (290, 930), (290, 830), '#3FBF5A', 30, s.ramp(.25, .45)); arrow(cr, (790, 830), (790, 930), '#FF6A5A', 30, s.ramp(.25, .45))
    lab(s, 540, 1020, 'không phải chất lượng nền kinh tế', .55, 40)
    ex(s, x=540, R=62, fy=F+215, pose='present')

@shot(126, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 720, 380))
    head(s, 'luôn hỏi: VÌ SAO?', .2, 290, 58, '#C8202C')
    ex(s, pose='think', face='think')

@shot(127, sfx='click@.35')
def _(s):
    cr = S(s, 'night')
    head(s, '2. tốc độ quan trọng không kém mức độ', .02, 270, 38)
    put(s, 290, 640, .15, lambda c: clockface_spin(c, 290, 640, 170, s.t*4))
    put(s, 790, 700, .4, lambda c: bar(c, 790, 880, 300, 360, '#E8A23A', 'mức độ'))
    ex(s, pose='present')

@shot(128, sfx='rise@.2 fall@.55')
def _(s):
    cr = S(s, 'wine')
    head(s, 'đổi chiều nhanh gây đau hơn', .02, 270, 44, '#C8202C')
    price(s, [3, 3, 3.2, 8.6, 7.2], s.ramp(.1, .4), y=350, h=280, c='#8FE8B0')
    price(s, [8, 7.9, 7.4, 3.2, 2.2], s.ramp(.5, .85), y=660, h=280, c='#FF6A5A')
    lab(s, 260, 400, 'franc 2015', .15, 36); lab(s, 830, 720, 'yên 2024', .55, 36)
    ex(s, R=62, fy=F+215, pose='point_up', face='serious')

@shot(129, sfx='pop@.3 pop@.55 pop@.75')
def _(s):
    cr = S(s, 'green')
    head(s, '3. bền vững không đến từ tỷ giá', .02, 270, 42)
    for k, t in enumerate(('năng suất', 'niềm tin', 'thể chế vững')):
        card_txt(s, 500, 420+k*190, 700, 150, t, .25+k*.22, '#2A6A4A', size=60); check_mark(cr, 930, 420+k*190, 50, s.at(.35+k*.22))
    ex(s, R=68, fy=F+200, pose='present')

@shot(130, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 620, 760, 240, 'LỜI KHUYÊN ĐẦU TƯ', .05, '#54506A', size=60); cross_mark(cr, 910, 490, 100, s.at(.35))
    red(s, 'đây không phải lời khuyên đầu tư', .45, 920, 44)
    ex(s, face='serious', pose='stop')

@shot(131, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'gần hết series rồi', .1, 290, 56)
    put(s, 540, 640, .15, lambda c: (box(c, 140, 590, 800, 100, '#2A2A48', 50, 9), box(c, 155, 605, 770*.9*s.ramp(.2, .7), 70, '#3FBF5A', 35, 0)))
    ex(s, pose='point_up', face='glad')

@shot(132, sfx='pop@.2 pop@.35 pop@.5 pop@.65 pop@.8')
def _(s):
    cr = S(s, 'night')
    head(s, 'chúng ta đã nói về', .02, 270, 48)
    for k, t in enumerate(('vàng', 'đô la', 'tỷ giá', 'dự trữ', 'giới hạn in tiền')):
        card_txt(s, 540, 390+k*135, 620, 110, t, .1+k*.16, ('#8A6A1A', '#2A6A4A', '#2A5A8A', '#6A3A6A', '#8A2A30')[k], size=50)
    ex(s, x=180, R=65, fy=F+205, pose='present')

@shot(133, sfx='coins@.55 pop@.65 pop@.8')
def _(s):
    cr = S(s, 'plum')
    head(s, 'ít tiền nhàn rỗi, muốn giữ sức mua?', .05, 270, 40)
    put(s, 210, 640, .55, lambda c: gold_bar(c, 210, 660, 280)); usd(s, 560, 640, 120, .65)
    put(s, 880, 640, .8, lambda c: coin(c, 880, 640, 120, 'BTC', '#F4A23C'))
    act(s, MAN, 540, 1270, 80, 'think', 'think')
    ex(s, x=900, R=65, fy=F+205, pose='point_l')

@shot(134, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, HA, 'BTC?')
    lab(s, 540, 960, 'vàng, USD hay Bitcoin?', .3, 42, '#C8202C')

outro(shot, 135, EXPERT, HA)
