"""ep40 'Vang, USD hay Bitcoin'. Ha, Dung, Phuong and Khoa are fictional."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

HA = person(WOMAN, top='#7A5AA8', hair='#2A1A18')
DUNG = person(MAN, top='#B8862A', hair='#141018')
PHUONG = person(DAUGHTER, top='#2A8A6A', hair='#3A2420')
KHOA = person(SON, top='#D8602A', hair='#221A2A')

def ha(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, HA, x, fy, R, face, pose, **kw)

def gold(s, x, y, w, a=0.): put(s, x, y, a, lambda c: gold_bar(c, x, y+w*.07, w))
def btc(s, x, y, r, a=0.): put(s, x, y, a, lambda c: coin(c, x, y, r, 'BTC', '#F4A23C'))
def dong(s, x, y, w, a=0., label='tiết kiệm'): put(s, x, y, a, lambda c: note(c, x, y, w, label=label))

def three(s, y=640, a=.1, step=.18, names=True):
    gold(s, 200, y, 250, a); usd(s, 540, y, 120, a+step); btc(s, 880, y, 120, a+2*step)
    if names:
        for k, (x, t) in enumerate(((200, 'vàng'), (540, 'đô la'), (880, 'Bitcoin'))): lab(s, x, y+185, t, a+k*step+.05, 40)

def price(s, vals, k, marks=(), y=360, h=580, c='#FFD97A', lo=0, hi=10):
    obj(s, lambda cr: line_chart(cr, 60, y, 960, h, vals, k, c, lo, hi, marks), .25)

def column(s, x, h, c, t, v='', base=900, w=280):
    put(s, x, base-200, 0, lambda cr: bar(cr, x, base, w, h, c, t, v))

# ---------------------------------------------------------------- Ha and three friends (1-18)
@shot(1, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    ha(s, 540, F+40, 170, 'happy', 'wave', walk=(-200, 0, .4))
    lab(s, 540, 420, 'chị Hà · 35 tuổi · Hà Nội', .35, 48)

@shot(2)
def _(s):
    cr = S(s, 'stage', (1.15, 1.25), (540, 950))
    ha(s, 540, F, 170, 'glad', 'explain')
    lab(s, 540, 560, 'nhân vật giả định', .1, 44)

@shot(3, sfx='coins@.3 coins@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    panel(s, 540, 640, 760, 330, 'cuối 2025, trong tài khoản', '300 triệu đồng', 96, .2, '#8FE8B0')
    ha(s, 540, F+100, 110, 'glad', 'present')

@shot(4, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 560, .15, lambda c: icon_shield(c, 540, 550, 300, '#3A8AD0'))
    lab(s, 540, 320, 'muốn chống lạm phát', .25, 46, '#C8202C')
    ha(s, 540, F+40, 135, 'worry', 'hold')

@shot(5, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'ba người bạn, ba lời khuyên', .1, 360, 48)
    ha(s, 540, F+100, 100, 'think', 'think')
    for k, who in enumerate((DUNG, PHUONG, KHOA)):
        act(s, who, 190+k*350, 1090, 100, 'happy', 'wave', seed=k+1, walk=(190+k*350+900, .15+k*.15, .4+k*.15))

def friend(s, who, name, pose='explain', face='glad'):
    act(s, who, 330, F+40, 160, face, pose, say=True)
    lab(s, 330, 560, name, .1, 46)

@shot(6, sfx='ding@.35')
def _(s):
    cr = S(s, 'wine')
    friend(s, DUNG, 'anh Dũng', 'point_r')
    gold(s, 790, 700, 420, .25)
    head(s, '"Vàng, không còn gì phải bàn."', .3, 380, 46, '#8A6A1A')

@shot(7, sfx='rise@.3')
def _(s):
    cr = S(s, 'wine')
    friend(s, DUNG, 'anh Dũng', 'present')
    gold(s, 790, 950, 320, .05)
    panel(s, 760, 560, 500, 320, 'vàng năm 2025', '+hơn 60%', 90, .25, '#8FE8B0')

@shot(8, sfx='ding@.3')
def _(s):
    cr = S(s, 'wine')
    friend(s, DUNG, 'anh Dũng', 'explain')
    panel(s, 760, 600, 500, 320, 'giữ giá qua', 'ngàn năm', 92, .2)
    gold(s, 780, 950, 320, .4)

@shot(9, sfx='ding@.35')
def _(s):
    cr = S(s, 'green')
    friend(s, PHUONG, 'chị Phương', 'point_r')
    usd(s, 790, 700, 200, .25)
    head(s, '"Đô la."', .3, 380, 60, '#1C7A44')

@shot(10, sfx='rise@.3 pop@.65')
def _(s):
    cr = S(s, 'green')
    friend(s, PHUONG, 'chị Phương', 'explain')
    put(s, 780, 620, .15, lambda c: globe(c, 780, 620, 190, s.t)); usd(s, 780, 620, 80, .4)
    head(s, 'có chuyện là ai cũng chạy vào đô', .55, 350, 40, '#1C7A44')

@shot(11, sfx='ding@.55')
def _(s):
    cr = S(s, 'night')
    friend(s, KHOA, 'Khoa, trẻ nhất', 'point_r')
    btc(s, 790, 700, 200, .45)

@shot(12, sfx='pop@.3')
def _(s):
    cr = S(s, 'night')
    friend(s, KHOA, 'Khoa', 'present')
    panel(s, 760, 620, 500, 320, 'Bitcoin', 'vàng mới', 100, .15, '#F4A23C')

@shot(13, sfx='click@.3 ding@.65')
def _(s):
    cr = S(s, 'night')
    friend(s, KHOA, 'Khoa', 'explain')
    panel(s, 760, 600, 520, 340, 'số lượng cố định', '21 triệu', 110, .15, '#F4A23C')
    put(s, 780, 920, .55, lambda c: lock(c, 780, 920, 150))

@shot(14, sfx='rise@.3 coins@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'đỉnh tháng 10/2025', .05, 290, 52)
    price(s, [2, 3, 2.8, 4.6, 5.8, 7, 9.2], s.ramp(.1, .7), [(6, '> 120.000 USD', -40)], 360, 560, '#F4A23C')
    lab(s, 540, 970, 'đường minh họa', .3, 32)
    act(s, KHOA, 540, F+130, 95, 'wow', 'cheer')

@shot(15, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage')
    head(s, 'cả ba đều đúng, và đều có thể sai', .35, 330, 46, '#C8202C')
    for k, (who, x) in enumerate(((DUNG, 200), (PHUONG, 540), (KHOA, 880))):
        act(s, who, x, 900, 85, 'happy', 'explain', seed=k, shadow=False)
        check_mark(cr, x-60, 960, 55, s.at(.5)); cross_mark(cr, x+60, 960, 46, s.at(.65))
    ha(s, 540, F+40, 100, 'think', 'think', seed=4)

@shot(16, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    three(s, 620, .05, .1)
    head(s, 'nhìn từ ba góc rất khác nhau', .3, 340, 46)
    for k, x in enumerate((200, 540, 880)): arrow(cr, (540+(k-1)*90, 1040), (x, 870), '#FFD97A', 20, s.ramp(.4, .7))
    ex(s, R=65, fy=F+205, pose='present')

@shot(17, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 520, 860, 240, 'TẬP CUỐI', .1, '#8A2A30', size=120)
    card_txt(s, 540, 810, 860, 190, 'Vàng · USD · tỷ giá', .4, '#2A5A8A', size=62)
    ex(s, pose='wave', face='happy')

@shot(18, sfx='coins@.4 ding@.7')
def _(s):
    cr = S(s, 'night')
    head(s, '2026: một thí nghiệm thật', .15, 320, 54, '#C8202C')
    three(s, 640, .35, .12)
    ex(s, R=80, fy=F+170, pose='point_up', face='glad')

# ---------------------------------------------------------------- purchasing power (19-32)
@shot(19, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    ha(s, 540, F+40, 160, 'think', 'think')
    lab(s, 540, 420, 'họ đã làm thế nào?', .2, 48)

@shot(20, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); classroom(s); cr = s.cr
    text(cr, '"SỨC MUA"', 540, 520, 110, '#F4F4E8')
    ex(s, R=130, fy=F+80, pose='point_up')

def basket(s, x, y, a=0.):
    def d(c):
        ell(c, x-90, y-110, 70, 60, '#E8A850', 7); ell(c, x+20, y-130, 55, 70, '#C8303A', 7); box(c, x+70, y-200, 70, 130, '#D8D4E0', 16, 7)
        poly(c, [(x-190, y-90), (x+190, y-90), (x+130, y+90), (x-130, y+90)], '#B8783A', 9)
    put(s, x, y, a, d)

@shot(21, sfx='coins@.35 pop@.65')
def _(s):
    cr = S(s, 'green')
    dong(s, 280, 640, 340, .1, 'số tiền')
    arrow(cr, (490, 640), (610, 640), '#FFD97A', 30, s.ramp(.3, .5))
    basket(s, 810, 660, .5)
    lab(s, 540, 920, 'mua được bao nhiêu hàng và dịch vụ', .55, 42)
    ex(s, pose='present')

@shot(22, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    head(s, 'lạm phát bào mòn', .05, 300, 56, '#C8202C')
    v = s.ramp(.25, .8)
    put(s, 290, 640, 0, lambda c: note(c, 290, 640, mix(440, 250, v), label='sức mua'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 300, 140+320*v, '#E8502A', 'giá'))
    ex(s, R=75, fy=F+185, pose='present', face='worry')

@shot(23, sfx='ding@.35')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 600, .1, lambda c: icon_shield(c, 540, 590, 340, '#3A8AD0'))
    head(s, 'bảo vệ sức mua, cơ bản nhất là...', .05, 300, 44)
    ex(s, pose='point_up')

def chase(s, a=.1):
    """money and prices grow at the same pace"""
    cr = s.cr; v = s.ramp(a, a+.6)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 920, 300, 180+300*v, '#3F9A5A', 'tiền của bạn'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 920, 300, 180+270*v, '#E8502A', 'giá cả'))

@shot(24, sfx='rise@.25')
def _(s):
    cr = S(s, 'stage'); chase(s)
    head(s, 'tiền tăng ít nhất NHANH BẰNG giá', .05, 290, 44, '#1C7A44')
    ex(s, R=65, fy=F+205, pose='present', face='glad')

@shot(25, sfx='thump@.4 ding@.75')
def _(s):
    cr = S(s, 'plum')
    card_txt(s, 500, 470, 760, 190, 'cái nào lên nhiều nhất?', .15, '#54506A', size=52); cross_mark(cr, 940, 390, 70, s.at(.4))
    card_txt(s, 500, 750, 760, 190, 'cái nào giữ được giỏ hàng?', .6, '#2A6A4A', size=48); check_mark(cr, 940, 670, 70, s.at(.8))
    ha(s, 540, F+100, 100, 'think', 'think')

@shot(26, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'stage')
    panel(s, 290, 620, 440, 380, 'thước đo', 'lạm phát VN', 56, .2, '#FF8A6A')
    panel(s, 790, 620, 440, 380, 'và', 'thời hạn', 76, .55, '#FFD97A')
    head(s, 'bằng tiền Việt, đúng lúc cần', .02, 300, 46)
    ha(s, 540, F+100, 100, 'glad', 'point_up')

@shot(27, sfx='ding@.45')
def _(s):
    cr = S(s, 'night')
    head(s, 'Cục Thống kê: CPI 11 tháng 2026', .05, 300, 44)
    panel(s, 540, 650, 760, 380, 'bình quân, so cùng kỳ', '≈ +4,44%', 130, .35, '#FF8A6A')
    ex(s, pose='point_up')

@shot(28, sfx='ding@.35')
def _(s):
    cr = S(s, 'night')
    head(s, 'riêng tháng 11', .05, 300, 50)
    panel(s, 540, 650, 760, 380, 'so với tháng 11 năm ngoái', '≈ +3,14%', 130, .25, '#FFD97A')
    ex(s, pose='present')

def track(s, runners=True):
    """the inflation line every asset must cross"""
    cr = s.cr
    obj(s, lambda c: box(c, 90, 400, 900, 600, '#141020', 26, 10), .2)
    line(cr, [(140, 560), (940, 560)], '#FF8A6A', 12, 1, [34, 22]); text(cr, 'mức lạm phát', 540, 520, 46, '#FF8A6A')
    for k, (x, c, t) in enumerate(((260, '#FFCE3C', 'vàng'), (540, '#8FE8B0', 'đô la'), (820, '#F4A23C', 'BTC'))):
        y = 920-200*s.ramp(.2+k*.1, .75)
        if runners: ell(cr, x, y, 78, 78, c, 8); text(cr, t, x, y+15, 44, INK)

@shot(29, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage'); track(s)
    head(s, 'phải vượt qua mới giữ được sức mua', .05, 300, 40)
    ex(s, R=65, fy=F+205, pose='point_up')

@shot(30, sfx='rise@.2 fall@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'giữ tốt 10 năm, vẫn có thể rơi 1 năm', .02, 290, 40, '#C8202C')
    price(s, [2, 3, 3.8, 5, 6.2, 8.8, 5.4], s.ramp(.1, .85))
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='present')

@shot(31, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'đứng yên cả năm, vẫn thua', .05, 290, 48, '#C8202C')
    price(s, [5, 5.05, 4.95, 5, 5.05, 5], s.ramp(.05, .5), y=360, h=330, c='#8FE8B0')
    price(s, [3, 3.6, 4.3, 5.2, 6.3, 7.5], s.ramp(.35, .85), y=720, h=300, c='#FF6A5A')
    lab(s, 250, 420, 'tài sản', .1, 36); lab(s, 250, 780, 'giá cả', .4, 36)
    ex(s, R=62, fy=F+215, pose='point_up', face='serious')

@shot(32, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'nhìn từng thứ, hai khung thời gian', .02, 290, 44)
    panel(s, 290, 640, 440, 380, 'khoảng', 'dài hạn', 84, .25)
    panel(s, 790, 640, 440, 380, 'một', 'năm cụ thể', 66, .6)
    ex(s, pose='present')

# ---------------------------------------------------------------- gold (33-49)
@shot(33, sfx='ding@.35 coins@.55')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 320, 560, 170, 'VÀNG', .05, '#8A6A1A', size=100)
    gold(s, 540, 700, 620, .3)
    ex(s, pose='point_up', face='glad')

@shot(34, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'ưu điểm', .02, 290, 52, '#1C7A44')
    panel(s, 290, 640, 440, 380, 'vàng có', 'lịch sử', 90, .2)
    panel(s, 790, 640, 440, 380, 'và sự', 'khan hiếm', 76, .6)
    ex(s, pose='present')

@shot(35, sfx='coins@.45')
def _(s):
    cr = S(s, 'night')
    head(s, 'khai thác mới mỗi năm', .02, 290, 50)
    pie(s, 540, 640, 270, .02*s.ramp(.3, .5))
    lab(s, 540, 980, 'thêm chưa tới 2% lượng đã có', .45, 46)
    gold(s, 160, 640, 200, .2)
    ex(s, x=930, R=65, fy=F+205, pose='point_up')

@shot(36, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    put(s, 640, 700, .1, lambda c: box(c, 500, 600, 280, 180, '#54506A', 24, 9)); put(s, 640, 560, .25, lambda c: text(c, 'máy in', 640, 710, 60, '#FFFFFF'))
    gold(s, 270, 690, 300, .4); cross_mark(cr, 270, 700, 130, s.at(.6))
    lab(s, 540, 270, 'không ai in thêm vàng được', .3, 46)
    act(s, OFFICIAL, 540, F+150, 95, 'worry', 'shrug')

@shot(37, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 380, 760, 180, 'lời hứa của ai đó', .15, '#54506A', size=60); cross_mark(cr, 900, 300, 80, s.at(.4))
    gold(s, 540, 700, 480, .3)
    lab(s, 540, 900, 'vàng tự đứng được', .5, 46, '#1C7A44')
    ex(s, pose='present')

@shot(38, sfx='rise@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'khi lạm phát cao, tiền mất giá', .02, 290, 44)
    price(s, [2, 2.6, 3.8, 4.4, 5.8, 6.6, 8.2], s.ramp(.1, .8))
    lab(s, 540, 1000, 'sức mua thường giữ khá tốt (minh họa)', .5, 34)
    ex(s, R=65, fy=F+205, pose='point_up', face='glad')

@shot(39, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: tv(c, 540, 620, 760, 'TẬP ĐẦU SERIES', lambda c2: gold_bar(c2, 540, 650, 380)))
    ex(s, pose='point_up', face='glad')

@shot(40, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 640, .15, lambda c: warn(c, 540, 660, 400))
    head(s, 'nhược điểm cũng rõ ràng', .2, 290, 52, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(41, sfx='thump@.4 thump@.7')
def _(s):
    cr = S(s, 'night')
    gold(s, 540, 600, 500, .05)
    card_txt(s, 290, 860, 420, 170, 'lãi: 0', .3, '#8A2A30', size=64)
    card_txt(s, 790, 860, 420, 170, 'cổ tức: 0', .6, '#8A2A30', size=60)
    ex(s, pose='shrug')

@shot(42, sfx='fall@.3 fall@.6')
def _(s):
    cr = S(s, 'wine')
    head(s, 'giảm gần một nửa: 2011 → 2015', .05, 290, 46, '#C8202C')
    price(s, [9, 8.6, 7.2, 6.4, 5.6, 5], s.ramp(.1, .7), c='#FFD97A')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='present', face='worry')

@shot(43, sfx='ding@.45')
def _(s):
    cr = S(s, 'night')
    head(s, 'đỉnh cuối tháng 1/2026', .05, 300, 50)
    panel(s, 540, 620, 800, 360, 'vàng thế giới, 1 ounce', '≈ 5.600 USD', 110, .25)
    gold(s, 540, 930, 330, .5)
    ex(s, R=75, fy=F+185, pose='point_up', face='wow')

@shot(44, sfx='fall@.25')
def _(s):
    cr = S(s, 'wine')
    head(s, 'cuối tháng 12: ≈ 3.600 USD', .05, 290, 46, '#C8202C')
    price(s, [7, 8.2, 9.4, 8, 7.4, 6.6, 5.9], s.ramp(.1, .75), [(2, '≈ 5.600', -40), (6, '≈ 3.600', 80)], 360, 580, '#FFD97A')
    lab(s, 540, 1000, 'thấp hơn đỉnh khoảng 1/3', .65, 44, '#C8202C')
    ex(s, R=65, fy=F+205, pose='present', face='serious')

@shot(45, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'từ đầu năm 2026', .02, 300, 50)
    panel(s, 540, 650, 760, 400, 'giá vàng', 'hơn −15%', 140, .2, '#FF6A5A')
    lab(s, 540, 930, 'đà năm tệ nhất kể từ 2013', .55, 44)
    ex(s, pose='present', face='worry')

@shot(46, sfx='coins@.35 pop@.65')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    panel(s, 540, 620, 800, 330, 'chênh mua bán vàng miếng', '≈ 4 triệu/lượng', 80, .35, '#FF8A6A')
    lab(s, 540, 880, 'người Việt thêm 2 chi phí', .05, 44, '#C8202C')
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(47, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'wine')
    panel(s, 540, 440, 800, 280, '1. chênh mua bán', '≈ 3%', 100, .1, '#FF8A6A')
    panel(s, 540, 780, 800, 300, '2. chênh giá thế giới, có thể co lại', '10–20+ triệu', 88, .5, '#FFD97A')
    ex(s, R=65, fy=F+205, pose='present', face='serious')

@shot(48, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 560, .1, lambda c: icon_shield(c, 540, 550, 320, '#C8922A'))
    gold(s, 540, 715, 190, .25)
    lab(s, 540, 850, 'lạm phát cao kéo dài', .45, 44); lab(s, 540, 950, 'mất niềm tin vào đồng tiền', .65, 44)
    ex(s, x=180, R=68, fy=F+200, pose='present', face='glad')

@shot(49, sfx='thump@.35')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 620, .05, lambda c: calendar(c, 540, 620, 440, 'NĂM', '2026'))
    cross_mark(cr, 800, 440, 120, s.at(.4))
    head(s, 'không phải lá chắn cho mọi năm', .15, 290, 46, '#C8202C')
    ex(s, pose='stop', face='serious')

# ---------------------------------------------------------------- dollar (50-68)
@shot(50, sfx='ding@.35 coins@.55')
def _(s):
    cr = S(s, 'green')
    card_txt(s, 540, 320, 600, 170, 'ĐÔ LA MỸ', .05, '#2A6A4A', size=90)
    usd(s, 540, 700, 270, .3)
    ex(s, pose='point_up', face='glad')

@shot(51, sfx='rise@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'vai trò trong hệ thống toàn cầu', .02, 290, 46)
    put(s, 540, 650, .1, lambda c: globe(c, 540, 650, 260, s.t)); usd(s, 540, 650, 110, .4)
    ex(s, pose='present')

@shot(52, sfx='coins@.4')
def _(s):
    cr = S(s, 'night')
    head(s, 'dự trữ ngoại hối thế giới', .02, 290, 50)
    pie(s, 540, 640, 270, .57*s.ramp(.15, .55), '#3F9A5A')
    lab(s, 540, 990, 'đô la ≈ 57%', .45, 56, '#1C7A44')
    ex(s, x=930, R=65, fy=F+205, pose='point_up')

@shot(53, sfx='rise@.3 ding@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, '2026: chỉ số đô la', .05, 290, 52)
    price(s, [3, 3.6, 3.4, 4.8, 5.6, 6.4, 7.6], s.ramp(.1, .75), [(6, '≈ +8%', -40)], c='#8FE8B0')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='present')

@shot(54, sfx='pop@.35')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='TRÁI PHIẾU MỸ'); cr = s.cr
    put(s, 340, 660, .15, lambda c: doc(c, 340, 690, 360, 'TRÁI PHIẾU', ('chính phủ Mỹ',), 'CÓ LÃI', s.ramp(.55, .7)))
    usd(s, 790, 640, 130, .4)
    act(s, PHUONG, 790, F+100, 100, 'glad', 'take')

@shot(55, sfx='rise@.25 coins@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'Fed nâng lãi suất 2026', .02, 290, 50)
    column(s, 540, 180+300*s.ramp(.2, .65), '#3A8AD0', 'lãi trái phiếu')
    usd(s, 900, 560, 90, .6)
    ex(s, x=930, R=65, fy=F+205, pose='point_up', face='glad')

@shot(56, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine')
    usd(s, 540, 640, 260, .0)
    arrow(cr, (900, 440), (900, 860), '#FF6A5A', 40, s.ramp(.2, .7))
    head(s, 'nhưng còn mặt ngược lại', .1, 290, 52, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(57, sfx='fall@.3')
def _(s):
    cr = S(s, 'night')
    head(s, '2025: chỉ số đô la', .05, 290, 52)
    price(s, [8.6, 7.6, 6, 5.4, 5.6, 4.6, 4], s.ramp(.1, .6), [(6, '≈ −9%', 80)], c='#FF6A5A')
    lab(s, 540, 1000, 'tệ nhất kể từ 2017', .55, 44, '#C8202C')
    ex(s, R=65, fy=F+205, pose='present', face='worry')

@shot(58, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    act(s, PHUONG, 540, F+40, 160, 'think', 'think')
    lab(s, 540, 420, 'với người Việt: thêm một lớp', .25, 46)

@shot(59, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage')
    head(s, '1. cái bạn quan tâm là tỷ giá', .02, 290, 46)
    usd(s, 230, 620, 140, .15); vnd(s, 850, 620, 140, .3)
    arrow(cr, (400, 620), (680, 620), '#FFD97A', 30, s.ramp(.35, .55))
    price(s, [4.6, 4.8, 4.9, 5, 5.2, 5.3], s.ramp(.55, .9), y=800, h=230, c='#8FE8B0')
    lab(s, 540, 1060, 'được điều hành rất êm (minh họa)', .65, 34)
    ex(s, R=58, fy=F+225, pose='present')

@shot(60, sfx='rise@.25 rise@.65')
def _(s):
    cr = S(s, 'night')
    head(s, '2026', .02, 270, 56)
    column(s, 300, 200*s.ramp(.15, .45), '#3A8AD0', 'tỷ giá trung tâm', '≈ +2%')
    column(s, 780, 444*s.ramp(.55, .85), '#E8502A', 'CPI 11 tháng', '+4,44%')
    ex(s, R=65, fy=F+205, pose='present')

@shot(61, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    usd(s, 250, 600, 140, .05)
    basket(s, 790, 660, .15)
    text(cr, '<', 530, 650, 150, '#FF8A6A')
    head(s, 'giữ đô tiền mặt: sức mua vẫn giảm nhẹ', .1, 290, 38, '#C8202C')
    act(s, PHUONG, 540, F+100, 100, 'sad', 'hold')

@shot(62, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    lab(s, 540, 270, '2. lãi gửi đô la của cá nhân', .05, 46, '#C8202C')
    panel(s, 540, 650, 700, 400, 'mỗi năm', '0%', 180, .45, '#FF6A5A')
    ex(s, R=85, fy=F+150, pose='point_up', face='serious')

@shot(63, sfx='ding@.35')
def _(s):
    cr = S(s, 'stage')
    head(s, 'chủ trương hạn chế đô la hóa', .15, 300, 48)
    usd(s, 540, 640, 220, .05); put(s, 760, 820, .45, lambda c: lock(c, 760, 820, 190))
    ex(s, pose='present')

@shot(64, sfx='coins@.3 thump@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    act(s, PHUONG, 290, F, 140, 'shock', 'shrug')
    usd(s, 760, 620, 160, .15)
    card_txt(s, 760, 880, 420, 170, 'không sinh lãi', .6, '#8A2A30', size=48)

@shot(65, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'khảo sát đầu tháng 12', .02, 300, 48)
    panel(s, 540, 640, 800, 380, 'gửi tiết kiệm tiền đồng', 'lãi mỗi năm', 80, .25, '#8FE8B0')
    dong(s, 540, 940, 360, .55)
    ex(s, R=75, fy=F+185, pose='point_up')

@shot(66, sfx='coins@.35 coins@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'tùy kỳ hạn và ngân hàng', .02, 300, 48)
    panel(s, 540, 620, 840, 360, 'phổ biến quanh', '4,75% – 7,5%', 110, .1, '#8FE8B0')
    for k in range(3): put(s, 240+k*300, 980, .45+k*.12, lambda c, k=k: bank_box(c, 240+k*300, 970, 230))
    ex(s, R=65, fy=F+205, pose='present', face='glad')

@shot(67, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'đô la hợp nhất khi CẦN ngoại tệ', .02, 290, 46, '#1C7A44')
    for k, t in enumerate(('sắp du học', 'chi tiêu ở nước ngoài', 'trả nợ bằng đô la')):
        card_txt(s, 540, 430+k*190, 760, 150, t, .25+k*.2, '#2A6A4A', size=56)
    ex(s, R=65, fy=F+205, pose='point_up', face='glad')

@shot(68, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine')
    head(s, 'chỉ để giữ giá, ở Việt Nam', .02, 290, 48)
    usd(s, 540, 620, 210, .1); put(s, 540, 920, .4, lambda c: warn(c, 540, 930, 180))
    lab(s, 540, 370, 'có giới hạn riêng', .5, 40, '#C8202C')
    ex(s, x=180, R=75, fy=F+185, pose='shrug')

# ---------------------------------------------------------------- bitcoin (69-88)
@shot(69, sfx='ding@.35 coins@.55')
def _(s):
    cr = S(s, 'night')
    card_txt(s, 540, 320, 600, 170, 'BITCOIN', .05, '#A85A10', size=90)
    btc(s, 540, 700, 270, .3)
    ex(s, pose='point_up', face='glad')

@shot(70, sfx='click@.35 ding@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'quy định ngay trong giao thức', .55, 290, 46)
    panel(s, 540, 620, 820, 360, 'tối đa', '21.000.000', 130, .2, '#F4A23C')
    put(s, 540, 930, .5, lambda c: lock(c, 540, 930, 170))
    ex(s, x=930, R=65, fy=F+205, pose='point_l')

@shot(71, sfx='rise@.25 pop@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'đi khắp thế giới trong vài phút', .02, 290, 44)
    put(s, 540, 660, .0, lambda c: globe(c, 540, 660, 260, s.t))
    a = s.t*2.2
    btc(s, 540+math.cos(a)*360, 660+math.sin(a)*170, 75, .15)
    lab(s, 540, 1020, 'không cần ngân hàng', .6, 46, '#1C7A44')
    ex(s, x=930, R=62, fy=F+210, pose='present')

@shot(72, sfx='thump@.55')
def _(s):
    cr = S(s, 'plum')
    act(s, KHOA, 290, F, 140, 'glad', 'present')
    for k in range(4): dong(s, 780+(k % 2)*40, 800-k*75, 280, .1+k*.08, 'in thêm')
    cross_mark(cr, 790, 690, 190, s.at(.5))
    head(s, 'với người lo in tiền: lời hứa mạnh', .15, 380, 40)

@shot(73, sfx='scratch@.45')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 500, 800, 220, 'hứa về SỐ LƯỢNG', .05, '#2A6A4A', size=64); check_mark(cr, 930, 400, 60, s.at(.25))
    card_txt(s, 540, 810, 800, 220, 'hứa về GIÁ', .45, '#8A2A30', size=72); cross_mark(cr, 930, 710, 70, s.at(.65))
    ex(s, pose='stop', face='serious')

@shot(74, sfx='rise@.25 ding@.6')
def _(s):
    cr = S(s, 'night')
    head(s, 'đỉnh ngày 6/10/2025', .02, 290, 52)
    price(s, [2.4, 3.6, 3.2, 5, 6, 7.4, 9.2], s.ramp(.05, .6), [(6, '≈ 126.000 USD', -40)], c='#F4A23C')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='point_up', face='wow')

@shot(75, sfx='fall@.25 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'cuối tháng 12/2026: ≈ 45.000 USD', .02, 290, 42, '#C8202C')
    price(s, [9.2, 8, 7.2, 5.4, 4.8, 3.8, 3.2], s.ramp(.1, .65), [(0, '≈ 126.000', -40), (6, '≈ 45.000', 80)], c='#F4A23C')
    lab(s, 540, 1000, 'thấp hơn đỉnh khoảng 65%', .6, 46, '#C8202C')
    ex(s, R=65, fy=F+205, pose='present', face='shock')

@shot(76, sfx='thump@.35')
def _(s):
    cr = S(s, 'night')
    btc(s, 540, 620, 220, .05)
    head(s, 'không phải lần đầu', .1, 300, 56, '#C8202C')
    ex(s, pose='point_up', face='serious')

@shot(77, sfx='fall@.35 thump@.75')
def _(s):
    cr = S(s, 'wine')
    head(s, '11/2021 → 6/2022', .02, 290, 52)
    price(s, [7.4, 6.6, 5.2, 5.6, 3.8, 3, 1.9], s.ramp(.15, .7), [(0, '≈ 68.800', -40), (6, '≈ 17.700', 80)], c='#F4A23C')
    lab(s, 540, 1000, 'giảm gần 3/4', .65, 50, '#C8202C')
    ex(s, R=65, fy=F+205, pose='present', face='worry')

@shot(78, sfx='rise@.4')
def _(s):
    cr = S(s, 'night')
    head(s, 'CryptoCompare 2022, thị trường gấu', .02, 290, 40)
    panel(s, 540, 640, 820, 400, 'biến động hằng năm trung bình', '≈ 79%', 160, .35, '#F4A23C')
    ex(s, pose='point_up')

@shot(79, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    y = 660+math.sin(s.t*3.4)*190
    obj(s, lambda c: line(c, [(90+k*45, 660+math.sin(k*1.4+s.t*3.4)*190*(.5+.5*math.sin(k*.5))) for k in range(21)], '#F4A23C', 14))
    head(s, 'ít tài sản nào chịu nổi', .15, 320, 52, '#C8202C')
    act(s, KHOA, 540, F+100, 100, 'shock', 'shock')

@shot(80, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'stage')
    head(s, 'còn hai vấn đề riêng', .02, 290, 52)
    panel(s, 290, 640, 440, 380, 'vấn đề', '1', 180, .2)
    panel(s, 790, 640, 440, 380, 'vấn đề', '2', 180, .55)
    ex(s, pose='point_up')

@shot(81, sfx='thump@.35 ding@.7')
def _(s):
    cr = S(s, 'night')
    head(s, '1. không tạo ra dòng tiền', .02, 290, 48, '#C8202C')
    btc(s, 260, 600, 140, .1)
    card_txt(s, 760, 520, 440, 130, 'lãi: 0', .25, '#8A2A30', size=54); card_txt(s, 760, 680, 440, 130, 'cổ tức: 0', .4, '#8A2A30', size=54)
    lab(s, 540, 850, 'giá dựa vào niềm tin người mua sau', .6, 40)
    for k, who in enumerate((SON, MAN, WOMAN)): act(s, who, 230+k*310, 1190, 58, 'think' if k < 2 else 'worry', 'give' if k < 2 else 'take', seed=k, shadow=False)
    ex(s, x=940, R=55, fy=F+230, pose='present')

@shot(82, sfx='pop@.35')
def _(s):
    cr = S(s, 'stage')
    head(s, '2. khung pháp lý', .02, 290, 56)
    put(s, 540, 640, .25, lambda c: doc(c, 540, 660, 420, 'PHÁP LÝ', ('tài sản mã hóa',), '?', s.ramp(.55, .7)))
    ex(s, pose='present', face='think')

@shot(83, sfx='ding@.4 ding@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGHỊ QUYẾT 05/2025'); cr = s.cr
    panel(s, 540, 640, 820, 380, 'thí điểm thị trường tài sản mã hóa', '5 năm', 150, .35, '#FFD97A')
    act(s, OFFICIAL, 540, F+150, 100, 'calm', 'present')

@shot(84, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'điều kiện rất chặt, theo các báo', .02, 290, 44)
    panel(s, 540, 640, 860, 400, 'vốn điều lệ tối thiểu', '10.000 tỷ đồng', 100, .3, '#FF8A6A')
    put(s, 540, 940, .6, lambda c: lock(c, 540, 940, 150))
    ex(s, x=930, R=65, fy=F+205, pose='point_up', face='serious')

@shot(85, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'nhà nước đang đi thận trọng', .02, 290, 48)
    put(s, 540, 660, .15, lambda c: (box(c, 140, 620, 800, 90, '#2A2A48', 45, 9), box(c, 155, 635, 770*.3*s.ramp(.3, .7), 60, '#FFCE3C', 30, 0)))
    lab(s, 540, 800, 'chưa mở rộng hoàn toàn', .55, 44, '#C8202C')
    act(s, OFFICIAL, 540, F+120, 100, 'serious', 'stop')

@shot(86, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    panel(s, 290, 600, 440, 360, 'tuổi đời', '≈ 17 năm', 84, .05, '#F4A23C')
    panel(s, 790, 600, 440, 360, 'nhiều lần', 'rơi sâu', 88, .3, '#FF8A6A')
    lab(s, 540, 910, 'chưa đủ lịch sử để chứng minh', .55, 46, '#C8202C')
    ex(s, pose='present', face='serious')

@shot(87, sfx='coins@.4')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 630, .1, lambda c: (box(c, 420, 510, 240, 240, '#E8E4EE', 44, 10), *[ell(c, 540+dx*60, 630+dy*60, 24, 24, '#2A2430', 0) for dx, dy in ((-1, -1), (0, 0), (1, 1))]))
    btc(s, 820, 820, 110, .25)
    head(s, 'có thể là canh bạc hấp dẫn', .15, 320, 50)
    act(s, KHOA, 540, F+120, 95, 'wow', 'cheer')

@shot(88, sfx='thump@.45')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 600, .05, lambda c: poly(c, [(370, 440), (710, 440), (690, 660), (540, 790), (390, 660)], '#54506A', 10))
    qmark(cr, 540, 680, 210, s.at(.35))
    lab(s, 540, 900, 'để "bảo vệ": chưa đủ bằng chứng', .5, 44, '#C8202C')
    ex(s, pose='stop', face='serious')

# ---------------------------------------------------------------- the experiment (89-105)
@shot(89, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'hai năm = một thí nghiệm', .05, 310, 54, '#C8202C')
    put(s, 290, 660, .25, lambda c: calendar(c, 290, 660, 360, 'NĂM', '2025'))
    put(s, 790, 660, .5, lambda c: calendar(c, 790, 660, 360, 'NĂM', '2026'))
    ex(s, pose='point_up', face='glad')

@shot(90, sfx='rise@.3 coins@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'năm 2025', .02, 290, 60)
    gold(s, 540, 850, 300, .1)
    panel(s, 540, 600, 800, 360, 'vàng', '+60–70%', 140, .25, '#8FE8B0')
    lab(s, 540, 990, 'tốt nhất từ 1979', .6, 46, '#1C7A44')
    ex(s, x=940, R=58, fy=F+220, pose='point_l', face='wow')

@shot(91, sfx='fall@.35')
def _(s):
    cr = S(s, 'green')
    head(s, 'năm 2025', .02, 290, 60)
    usd(s, 260, 640, 160, .05)
    panel(s, 740, 640, 500, 360, 'chỉ số đô la', '≈ −9%', 130, .25, '#FF6A5A')
    ex(s, pose='present')

@shot(92, sfx='rise@.25 ding@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'Bitcoin: đỉnh lịch sử tháng 10', .02, 290, 46)
    price(s, [3, 3.8, 3.4, 5, 6.2, 7.6, 9.3], s.ramp(.05, .7), [(6, 'đỉnh', -40)], c='#F4A23C')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    act(s, KHOA, 540, F+130, 90, 'happy', 'cheer')

@shot(93, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    head(s, 'năm 2026', .02, 290, 60)
    gold(s, 540, 450, 420, .1)
    card_txt(s, 540, 700, 760, 180, 'cả năm: hơn −15%', .3, '#8A2A30', size=64)
    card_txt(s, 540, 920, 760, 180, 'so đỉnh tháng 1: ≈ −1/3', .65, '#8A2A30', size=56)
    ex(s, x=940, R=55, fy=F+230, pose='point_l', face='worry')

@shot(94, sfx='rise@.25 rise@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'đô la 2026', .02, 270, 56)
    column(s, 300, 440*s.ramp(.1, .45), '#3A8AD0', 'so rổ tiền lớn', '≈ +8%')
    column(s, 780, 110*s.ramp(.55, .85), '#3F9A5A', 'so đồng Việt Nam', '≈ +2%')
    ex(s, R=65, fy=F+205, pose='present')

@shot(95, sfx='fall@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    btc(s, 270, 640, 160, .05)
    panel(s, 750, 640, 500, 360, 'Bitcoin, so với đỉnh', '≈ −65%', 130, .2, '#FF6A5A')
    head(s, 'năm 2026', .02, 290, 60)
    ex(s, pose='shrug', face='shock')

@shot(96, sfx='thump@.3 thump@.6')
def _(s):
    cr = S(s, 'wine')
    head(s, 'mua ở gần đỉnh: lỗ nặng', .02, 290, 50, '#C8202C')
    btc(s, 270, 520, 120, .05); gold(s, 810, 520, 280, .25)
    arrow(cr, (270, 680), (270, 850), '#FF6A5A', 34, s.ramp(.3, .55)); arrow(cr, (810, 660), (810, 830), '#FF6A5A', 34, s.ramp(.45, .7))
    ha(s, 540, F+40, 130, 'sad', 'cheek')

@shot(97, sfx='coins@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'nếu giữ đô la', .02, 290, 54)
    column(s, 300, 160*s.ramp(.1, .4), '#3F9A5A', 'theo tỷ giá', '≈ +2%')
    column(s, 780, 355*s.ramp(.4, .7), '#E8502A', 'lạm phát', '4,44%')
    lab(s, 540, 1040, 'vẫn thua lạm phát', .65, 48, '#C8202C')
    ex(s, x=940, R=55, fy=F+230, pose='point_l', face='serious')

@shot(98, sfx='coins@.45 ding@.75')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    panel(s, 540, 640, 820, 360, 'gửi tiết kiệm tiền đồng', '≈ 5,5–7%', 130, .3, '#8FE8B0')
    lab(s, 540, 270, 'còn nếu đơn giản gửi ngân hàng', .05, 44)
    ha(s, 540, F+100, 100, 'glad', 'give')

@shot(99, sfx='ding@.3 ding@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'bất ngờ: đứng cao nhất năm nay', .05, 280, 46, '#1C7A44')
    column(s, 160, 400*s.ramp(.2, .5), '#3F9A5A', 'tiết kiệm', base=920, w=210)
    column(s, 420, 130, '#3A8AD0', 'đô la', '+≈2%', 920, 210)
    for x, t, v in ((680, 'vàng', 'hơn −15%'), (930, 'BTC', '−65%')):
        lab(s, x, 760, v, .4, 40, '#C8202C'); lab(s, x, 960, t, .4, 36); arrow(cr, (x, 820), (x, 910), '#FF6A5A', 26, s.ramp(.45, .7))
    lab(s, 540, 1060, 'lãi cao hơn lạm phát ≈ 1–3 điểm %', .65, 36)
    ex(s, R=55, fy=F+230, pose='point_up', face='wow')

@shot(100, sfx='thump@.35')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, .1, lambda c: calendar(c, 540, 620, 440, 'CHỈ MỘT', 'NĂM'))
    head(s, 'nói thật: kết quả của một năm', .05, 290, 46, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(101, sfx='rise@.3 fall@.6')
def _(s):
    cr = S(s, 'night')
    head(s, '2025: bảng xếp hạng gần như ngược lại', .02, 290, 38)
    for k, (t, c) in enumerate((('vàng', '#8A6A1A'), ('tiết kiệm', '#2A6A4A'), ('đô la', '#54506A'))):
        card_txt(s, 540, 430+k*190, 700, 150, f'{k+1}. {t}', .2+k*.18, c, size=60)
    lab(s, 540, 960, 'xếp hạng minh họa', .7, 34)
    ex(s, R=65, fy=F+205, pose='point_up')

@shot(102, sfx='pop@.25 pop@.45 pop@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'nếu 2027...', .02, 290, 60)
    for k, t in enumerate(('lãi suất giảm', 'đô la yếu', 'lạm phát tăng')):
        card_txt(s, 540, 420+k*190, 700, 150, t, .1+k*.22, '#2A5A8A', size=60)
    lab(s, 540, 970, 'xếp hạng có thể lại đổi', .7, 44, '#C8202C')
    ex(s, R=65, fy=F+205, pose='shrug')

@shot(103, sfx='scratch@.45')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 620, 800, 240, '"tiền gửi luôn thắng"', .1, '#54506A', size=60); cross_mark(cr, 920, 490, 100, s.at(.45))
    head(s, 'bài học KHÔNG phải là', .02, 290, 50)
    ex(s, pose='stop')

@shot(104, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    three(s, 640, .05, .1, False)
    for k, x in enumerate((200, 540, 880)): cross_mark(cr, x, 870, 55, s.at(.35+k*.1))
    head(s, 'không tài sản nào thắng mọi năm', .1, 320, 46, '#C8202C')
    ex(s, pose='present', face='serious')

@shot(105, sfx='pop@.25 pop@.45 pop@.65')
def _(s):
    cr = S(s, 'night')
    head(s, 'mỗi thứ trả lời một loại rủi ro', .02, 290, 46)
    for k, (a_, b) in enumerate((('vàng', 'mất niềm tin'), ('đô la', 'cần ngoại tệ'), ('tiền gửi', 'cần an toàn'))):
        card_txt(s, 300, 440+k*190, 380, 150, a_, .15+k*.18, '#8A6A1A', size=56)
        card_txt(s, 780, 440+k*190, 500, 150, b, .25+k*.18, '#2A5A8A', size=52)
    ex(s, R=65, fy=F+205, pose='point_up')

import ep40b  # noqa: E402,F401
