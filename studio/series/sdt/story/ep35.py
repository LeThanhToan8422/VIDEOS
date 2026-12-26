"""ep35 'Vì sao đồng USD tăng giá khi thế giới bất ổn?'. Chị Linh is a fictional CFO."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

LINH = person(WOMAN, top='#5A4A8A', hair='#241A22', blush=True)

def linh(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, LINH, x, fy, R, face, pose, **kw)

def screen(s, fall=1.):
    """the morning market screen"""
    cr = s.cr
    obj(s, lambda c: box(c, 90, 330, 900, 560, '#141020', 26, 10))
    for k, (lab_, c_) in enumerate((('giá dầu  ▲', '#FF8A6A'), ('chứng khoán châu Á  ▼', '#FF5A4A'), ('đô la  ▲', '#8FE8B0'))):
        if s.u > k*.18*fall: text(cr, lab_.replace('▲', 'TĂNG').replace('▼', 'GIẢM'), 540, 440+k*170, 56, c_, maxw=840)

# ---------------------------------------------------------------- chị Linh (1-16)
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); office(s); cr = s.cr
    linh(s, 540, F+40, 170, 'glad', 'wave' if s.u > .45 else 'hang', walk=(-160, 0, .35))
    head(s, 'chị Linh · giám đốc tài chính', .25, 370, 48, '#C8202C'); lab(s, 540, 500, 'nhập khẩu thiết bị · TP.HCM', .55, 38)

@shot(2)
def _(s):
    s.cam(1.35, 1.48, 540, 930); office(s)
    linh(s, 540, F, 180, 'happy', 'explain')
    lab(s, 540, 620, 'nhân vật giả định', .1, 40)

@shot(3, sfx='thump@.3 rise@.4 fall@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    screen(s)
    linh(s, 540, F+90, 122, 'wow' if s.u > .3 else 'calm', 'cheek' if s.u > .5 else 'hang', look=(0, -1))

@shot(4, sfx='click@.45')
def _(s):
    s.cam(1.0, 1.12, 540, 800); office(s); cr = s.cr
    def scr(c, sx, sy, sw, sh):
        box(c, sx, sy, sw, 90, '#22407A', 0, 0); text(c, 'TỶ GIÁ USD/VND', 540, sy+62, 38, '#FFFFFF'); text(c, '26.···', 540, sy+sh*.55, 100, '#1C2438')
    obj(s, lambda c: phone(c, 540, 660, 560, 640, scr))
    big_hand(cr, (320, 1090), -1.0, LINH['skin'], 'grip', 1, k=1.6)
    linh(s, 870, F+130, 100, 'serious', 'hang', look=(-.6, -.6))

@shot(5, sfx='rise@.1 ding@.6')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: line_chart(c, 90, 400, 900, 480, [1, 1.1, 1.05, 1.2, 1.25, 1.5, 1.9], s.ramp(.05, .7), '#8FE8B0'))
    head(s, 'giá đô la nhích lên (minh họa)', .1, 310, 42)
    linh(s, 540, F+100, 118, 'worry', 'think')

@shot(6, sfx='thump@.5')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (calendar(c, 300, 640, 360, 'SẮP ĐẾN HẠN', '!'), box(c, 620, 500, 340, 290, '#8A2A30', 24, 9)))
    text(cr, 'NỢ', 790, 600, 80, '#FFFFFF'); text(cr, 'bằng đô la', 790, 710, 44, '#FFE9A8')
    obj(s, lambda c: clockface_spin(c, 880, 420, 80, s.t))
    linh(s, 540, F+90, 125, 'worry', 'cheek')

@shot(7)
def _(s):
    s.cam(1.2, 1.4, 540, 950); office(s); cr = s.cr
    linh(s, 540, F, 185, 'doubt', 'think')
    qmark(cr, 850, 620, 200, s.at(.3))

@shot(8, sfx='coins@.3')
def _(s):
    cr = S(s, 'plum')
    sea(cr, s.t, 900, amp=30)
    usd(s, 540, 480, 140)
    for k, who in enumerate((MAN, WOMAN, BOSS)):
        x = mix((60, 1020, 120)[k], 540+(k-1)*190, s.ramp(.1, .8))
        act(s, who, x, 1000, 66, 'worry', 'hang', legs='walk' if s.u < .8 else 'stand', yaw=60 if k != 1 else -60, seed=k)
    head(s, 'bất ổn → lao vào đồng tiền Mỹ?', .2, 290, 44, '#C8202C')
    linh(s, 160, F+130, 100, 'think', 'point_r')

@shot(9, sfx='pop@.25 pop@.5 pop@.75')
def _(s):
    cr = S(s, 'wine')
    usd(s, 540, 420, 130)
    for k, (t_, a) in enumerate((('nợ công khổng lồ', .15), ('chính trị chia rẽ', .45), ('thuế quan gây tranh cãi', .7))):
        card_txt(s, 540, 650+k*150, 760, 120, t_, a, '#8A2A30', size=52)
    ex(s, 170, F+150, 85, 'doubt', 'point_up')

@shot(10, sfx='pop@.2 ding@.55')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 660, .05, lambda c: note(c, 290, 660, 380, '#7FBF8A', 'tiền giấy', -.05))
    put(s, 790, 660, .45, lambda c: gold_bar(c, 790, 660, 340, ''))
    qmark(cr, 540, 560, 220, s.at(.65))
    head(s, 'sao không tìm đến VÀNG?', .15, 300, 48, '#C8202C')
    linh(s, 540, F+100, 118, 'doubt', 'shrug')

@shot(11, sfx='ding@.2')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: (card(c, 540, 620, 760, 440), text(c, 'CÂU HỎI HÔM NAY', 540, 500, 54, '#2A2A48'), text(c, 'vì sao đô la lên', 540, 640, 60, '#A81E24'), text(c, 'khi thế giới bất ổn?', 540, 730, 56, '#A81E24', maxw=700)))
    ex(s, face='glad', pose='point_up')

@shot(12, sfx='thump@.15 rise@.6')
def _(s):
    s.cam(1.0, 1.08); room(s, 'wine'); cr = s.cr
    for x in (170, 910): flame(cr, x, 1000, 1.4, s.t+x)
    obj(s, lambda c: line_chart(c, 190, 420, 700, 420, [98.3, 95.6, 97.4, 100.2, 99, 101.5, 102.6, 104.9, 106.3], s.ramp(.2, .8), '#8FE8B0', lo=94, hi=108))
    head(s, '2026: chiến tranh, lạm phát, biến động', .05, 310, 40)
    red(s, 'chỉ số đô la +≈8%', .6, 940, 52)
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(13, sfx='rise@.1 fall@.5')
def _(s):
    cr = S(s, 'stage')
    a = s.ramp(.45, .85)
    obj(s, lambda c: (bar(c, 300, 920, 260, 420*s.ramp(0, .35), '#3A8AD0', 'đô la', 'đỉnh ≈2 năm'),
                      bar(c, 780, 920, 260, 420*(1-.33*a), '#FFCE3C', 'vàng', '−≈1/3' if a > .7 else '')))
    arrow(cr, (780, 340), (780, 340+150*a), '#FF6A5A', 28, a)
    head(s, 'còn vàng thì giảm từ đỉnh', .5, 280, 44, '#C8202C')
    linh(s, 540, F+140, 100, 'wow', 'shrug')

@shot(14, sfx='pop@.4')
def _(s):
    cr = S(s, 'plum')
    usd(s, 540, 640, 240)
    head(s, 'đô la không chỉ là một đồng tiền', .25, 330, 46, '#C8202C')
    ex(s, face='glad', pose='point_up')

def pipes(s, flow=1.):
    cr = s.cr
    tank(s, 540, 700, 360, 320, .75, 'ĐÔ LA')
    for k, (x, lab_) in enumerate(((150, 'doanh nghiệp'), (540, 'ngân hàng'), (930, 'chính phủ'))):
        pts = [(540+(k-1)*120, 700), (540+(k-1)*120, 770), (x, 770), (x, 850)]
        line(cr, pts, '#2A2430', 46); line(cr, pts, '#B8B8C8', 32)
        v = (s.t*flow+k*.3) % 1
        ell(cr, x, 780+v*70, 11, 15, '#6AC8F0', 3)
        obj(s, lambda c, x=x, k=k: (factory(c, x, 950, 180) if k == 0 else bank_box(c, x, 910, 190) if k == 1 else bank_box(c, x, 910, 190, 'CHÍNH PHỦ')))

@shot(15, sfx='pop@.3 ding@.6')
def _(s):
    cr = S(s, 'stage')
    pipes(s, .8)
    head(s, 'hệ thống ỐNG NƯỚC của tài chính', .05, 290, 46)
    ex(s, R=88, fy=F+150, pose='present')

@shot(16, sfx='thump@.2 rise@.5')
def _(s):
    cr = S(s, 'night', rgb=(1, .5, .4))
    tank(s, 540, 900, 420, 480, .7-.45*s.ramp(.1, .8), 'ĐÔ LA')
    for k, who in enumerate((MAN, WOMAN, BOSS, SON)):
        x = (130, 250, 830, 950)[k]
        act(s, who, x, 1000, 62, 'shock', 'cheer' if int(s.t*3+k) % 2 else 'give', seed=k)
    head(s, 'hoảng loạn: ai cũng cần nước', .1, 290, 46, '#C8202C')
    ex(s, R=88, fy=F+150, pose='point_up', face='serious')

# ---------------------------------------------------------------- two kinds of safety (17-26)
@shot(17, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: icon_shield(c, 540, 640, 380))
    head(s, '"AN TOÀN" nghĩa là gì?', .1, 310, 56, '#C8202C')
    ex(s, pose='point_up')

@shot(18, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 660, .2, lambda c: icon_shield(c, 290, 660, 260, '#C8922A'))
    put(s, 790, 660, .5, lambda c: icon_shield(c, 790, 660, 260, '#3A8AD0'))
    lab(s, 290, 920, 'nghĩa 1', .25, 44); lab(s, 790, 920, 'nghĩa 2', .55, 44)
    head(s, 'hai điều khác nhau', .1, 340, 52)
    ex(s, pose='present')

@shot(19, sfx='click@.4')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    obj(s, lambda c: (safe(c, 540, 930, 400, 0),))
    head(s, '1 · giữ giá trị trong DÀI HẠN', .15, 340, 50, '#8A5A08')
    linh(s, 180, F+100, 115, 'calm', 'point_r')

@shot(20, sfx='pop@.25 pop@.55 ding@.75')
def _(s):
    cr = S(s, 'past')
    for k, y_ in enumerate(('1996', '2006', '2026')):
        x = 220+k*320
        put(s, x, 600, .05+k*.22, lambda c, x=x, y_=y_: (calendar(c, x, 500, 220, 'NĂM', y_), gold_bar(c, x, 700, 150, ''), basket(c, x, 870, 210, 6)))
    head(s, '1 lượng vàng ≈ một giỏ hàng tương đối ổn định', .2, 290, 36)
    text(cr, '(hình minh họa)', 540, 1010, 32, '#FFFFFF')
    ex(s, R=88, fy=F+150, pose='present')

@shot(21, sfx='coins@.5')
def _(s):
    cr = S(s, 'night')
    for x in (170, 910): flame(cr, x, 960, 1.0, s.t+x)
    x = mix(300, 780, s.ramp(.25, .65))
    obj(s, lambda c: note(c, x, 620, 300, '#7FBF8A', 'TIỀN MẶT'))
    arrow(cr, (340, 800), (740, 800), '#FFD97A', 30, s.ramp(.25, .6))
    head(s, '2 · đổi ra tiền NGAY, giá chắc chắn', .05, 320, 44, '#2F6AA8')
    linh(s, 540, F+100, 118, 'worry', 'take')

@shot(22, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: clockface_spin(c, 290, 650, 170, s.t*4))
    put(s, 790, 650, .3, lambda c: note(c, 790, 650, 340, '#7FBF8A', '$'))
    red(s, 'an toàn = THANH KHOẢN', .25, 940, 56)
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(23, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine')
    put(s, 290, 640, 0, lambda c: icon_shield(c, 290, 640, 270, '#C8922A'))
    put(s, 790, 640, .1, lambda c: icon_shield(c, 790, 640, 270, '#3A8AD0'))
    text(cr, '≠', 540, 690, 180, '#FFD97A')
    red(s, 'không giống nhau', .45, 920, 56)
    ex(s, pose='shrug')

@shot(24, sfx='rise@.1 fall@.55')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: line_chart(c, 90, 400, 900, 500, [2, 2.6, 3.1, 3.6, 4.2, 4.9, 5.4, 3.2, 3.0, 4.0, 5.0, 6.2], s.ramp(.05, .95), '#FFD97A'))
    head(s, 'giữ giá 10 năm, vẫn rớt trong 10 ngày', .05, 310, 40)
    text(cr, 'cú hoảng loạn', 630, 850, 36, '#FF8A6A', a=1 if s.u > .6 else 0)
    linh(s, 540, F+130, 100, 'wow' if s.u > .6 else 'calm', 'hang', look=(0, -1))

@shot(25, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='KHO BẠC MỸ'); cr = s.cr
    put(s, 340, 780, .2, lambda c: coin(c, 340, 780, 140, '$'))
    put(s, 740, 760, .45, lambda c: doc(c, 740, 760, 300, 'TRÁI PHIẾU MỸ', ()))
    lab(s, 540, 1020, 'thường thắng ở nghĩa THỨ HAI', .65, 40, '#C8202C')
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(26, sfx='click@.4')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: (card(c, 540, 640, 640, 420), text(c, 'NHỚ KỸ', 540, 540, 70, '#A81E24'), text(c, 'an toàn DÀI HẠN', 540, 660, 46, '#2A2A48'), text(c, 'khác an toàn THANH KHOẢN', 540, 750, 42, '#2A2A48', maxw=580)))
    linh(s, 540, F+100, 118, 'glad', 'point_up')

# ---------------------------------------------------------------- the dollar system (27-43)
@shot(27, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: globe(c, 540, 660, 250, s.t))
    for k, (x, y) in enumerate(((230, 470), (860, 500), (240, 900), (860, 880))): usd(s, x, y, 70, .15+k*.15)
    head(s, 'đô la qua vài con số', .05, 300, 50)
    ex(s, R=88, fy=F+150, pose='present')

@shot(28, sfx='ding@.65')
def _(s):
    cr = S(s, 'green')
    pie(s, 540, 670, 260, .57*s.ramp(.25, .7))
    head(s, 'dự trữ ngoại hối toàn cầu (IMF)', .05, 310, 42)
    red(s, 'đô la ≈57%', .6, 1020, 56)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(29, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: safe(c, 540, 900, 420, 1))
    head(s, 'trong tổng dự trữ khoảng', .05, 300, 44)
    red(s, '≈13.000 tỷ đô la', .3, 1020, 56)
    ex(s, R=85, fy=F+150, pose='present')

@shot(30, sfx='click@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 640, .1, lambda c: coin(c, 290, 640, 160, '$'))
    sym = ('€', '¥', '£', '₫')[int(s.t*1.6) % 4]
    put(s, 790, 640, .3, lambda c: coin(c, 790, 640, 160, sym, '#C8D8F0'))
    arrow(cr, (470, 600), (610, 600), '#FFD97A', 20); arrow(cr, (610, 690), (470, 690), '#FFD97A', 20)
    head(s, 'giao dịch ngoại hối năm 2022 (BIS)', .05, 320, 42)
    red(s, 'đô la có mặt ở ≈88%', .6, 940, 52)
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(31, sfx='coins@.2 ding@.6')
def _(s):
    cr = S(s, 'night')
    for k in range(12):
        v = (s.t*.5+k/12) % 1; obj(s, lambda c, v=v, k=k: coin(c, mix(-60, 1140, v), 480+(k % 4)*90, 34, ('$', '€', '¥', '£')[k % 4]), .1)
    panel(s, 540, 880, 720, 260, 'mỗi NGÀY', '≈9.600 tỷ $', 100, .35)
    head(s, 'thị trường ngoại hối', .05, 320, 48)
    ex(s, R=85, fy=F+150, pose='present')

@shot(32, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.12); stage(s, 'wine'); cr = s.cr
    a = s.ramp(.3, .7)
    obj(s, lambda c: (box(c, 540-130-40*a, 960-300-100*a, 260+80*a, 300+100*a, '#54506A', 24, 10), text(c, 'NỢ', 540, 960-120-40*a, 100+20*a, '#FFFFFF')))
    head(s, 'con số quan trọng nhất: NỢ', .1, 320, 50, '#C8202C')
    ex(s, 170, F+140, 92, 'serious', 'point_r')

@shot(33, sfx='click@.3')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    obj(s, lambda c: doc(c, 540, 690, 470, 'BÁO CÁO BIS', ('tín dụng bằng đô la', 'cho bên vay ngoài nước Mỹ')))
    ex(s, 870, F+100, 112, 'calm', 'point_l')

@shot(34, sfx='pop@.2 pop@.4 ding@.7')
def _(s):
    cr = S(s, 'stage')
    for k, (t_, fn) in enumerate((('doanh nghiệp', lambda c, x: factory(c, x, 640, 240)), ('chính phủ', lambda c, x: bank_box(c, x, 580, 240, 'CHÍNH PHỦ')), ('quỹ tài chính', lambda c, x: safe(c, x, 650, 200)))):
        x = 200+k*340
        put(s, x, 580, .05+k*.15, lambda c, x=x, fn=fn: fn(c, x)); lab(s, x, 730, t_, .1+k*.15, 32)
    panel(s, 540, 890, 760, 240, 'ngoài nước Mỹ, nợ bằng đô la', '≈13.000 tỷ $', 92, .55)
    ex(s, R=80, fy=F+160, pose='point_up')

@shot(35, sfx='thump@.6')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (box(c, 330, 560, 420, 280, '#8A90A8', 20, 9), box(c, 420, 470, 240, 110, '#54506A', 14, 8), text(c, 'MÁY IN $', 540, 720, 56, '#1C2438')))
    cross_mark(cr, 790, 530, 90, s.at(.35))
    red(s, 'không in được đô la, phải KIẾM để trả', .6, 970, 40)
    linh(s, 240, F+110, 112, 'worry', 'shrug')

@shot(36, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); office(s); cr = s.cr
    linh(s, 540, F, 170, 'glad' if s.u > .5 else 'think', 'point_up' if s.u > .5 else 'think')
    head(s, 'câu trả lời, phần đầu', .2, 520, 50, '#1C7A44')
    check_mark(cr, 850, 680, 70, s.at(.55))

@shot(37, sfx='pop@.1 pop@.3 pop@.5 coins@.7')
def _(s):
    cr = S(s, 'green')
    for k, (nm, who) in enumerate((('Việt Nam', LINH), ('Hàn Quốc', MAN), ('Brazil', BOSS))):
        x = 200+k*340
        act(s, who, x, 970, 70, 'serious', 'give', seed=k, shadow=False)
        lab(s, x, 1030, nm, .05+k*.15, 36)
    put(s, 540, 390, .5, lambda c: calendar(c, 540, 390, 250, 'MỖI QUÝ', 'TRẢ'))
    for k in range(3):
        x = 200+k*340
        v = (s.u*1.4+k*.2) % 1; usd_y = mix(590, 530, v); obj(s, lambda c, x=x, v=v, usd_y=usd_y: coin(c, mix(x, 540, v), usd_y, 34, '$'), .1)
    head(s, 'vay đô la → trả lãi và gốc bằng đô la', .05, 260, 38)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(38, sfx='thump@.2')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    obj(s, lambda c: line_chart(c, 90, 330, 900, 320, [5, 3.6, 4.4, 2.2, 3.1, 1.6, 2.4], (s.t*.3) % 1, '#FF8A6A'), .2)
    obj(s, lambda c: (box(c, 390, 720, 300, 240, '#8A2A30', 22, 10), text(c, 'NỢ $', 540, 870, 80, '#FFFFFF')))
    red(s, 'khoản nợ không biến mất', .45, 1040, 42)
    linh(s, 170, F+120, 110, 'worry', 'cheek')

@shot(39, sfx='rise@.3')
def _(s):
    cr = S(s, 'wine')
    usd(s, 540, 560, 130)
    for k, who in enumerate((LINH, MAN, WOMAN, BOSS)):
        act(s, who, 160+k*253, 1040, 72, 'worry', 'cheer', seed=k)
    head(s, 'cần đô la, và cần NGAY', .2, 310, 52, '#C8202C')
    ex(s, R=80, fy=F+160, pose='point_up', face='serious')

@shot(40, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    for y in (480, 700):
        line(cr, [(100, y), (980, y)], '#2A2430', 60); line(cr, [(100, y), (980, y)], '#B8B8C8', 42)
    for x in (300, 780): line(cr, [(x, 480), (x, 940)], '#2A2430', 60); line(cr, [(x, 480), (x, 940)], '#B8B8C8', 42)
    for k in range(6): drops(s, 300 if k % 2 else 780, 500+k*60, 560+k*60, 1)
    tap(s, 540, 700); drops(s, 590, 790, 940)
    head(s, 'hãy hình dung hệ thống ỐNG NƯỚC', .05, 290, 46)
    linh(s, 540, F+100, 118, 'think', 'point_up')

@shot(41, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    pipes(s, 1.2)
    head(s, 'ai cũng cắm ống vào cùng một bể', .05, 290, 44)
    ex(s, R=88, fy=F+150, pose='present')

@shot(42, sfx='rise@.2')
def _(s):
    cr = S(s, 'green')
    tank(s, 540, 940, 460, 520, .9, 'ĐÔ LA')
    tap(s, 860, 760); drops(s, 908, 840, 1000, 5, speed=1.8)
    head(s, 'bể đầy → mọi thứ chảy trơn tru', .1, 290, 44, '#1C7A44')
    linh(s, 180, F+130, 105, 'happy', 'present')

@shot(43, sfx='thump@.3 rise@.6')
def _(s):
    cr = S(s, 'night', rgb=(1, .5, .4))
    a = s.ramp(.2, .7)
    tank(s, 360, 940, 360, 520, .75-.6*a, 'ĐÔ LA', '#4AA8E0')
    panel(s, 820, 560, 300, 340, 'giá nước', 'TĂNG' if a > .6 else '...', 80, .1, '#FF8A6A')
    arrow(cr, (1010, 660), (1010, 460), '#FF6A5A', 36, s.ramp(.55, .85))
    head(s, 'ai cũng rút cùng lúc → khan hiếm', .05, 270, 42, '#C8202C')
    for k, who in enumerate((MAN, BOSS)): act(s, who, 760+k*170, 1040, 58, 'shock', 'give', seed=k)
    ex(s, R=80, fy=F+160, pose='point_up', face='serious')

# ---------------------------------------------------------------- history (44-61)
@shot(44, sfx='pop@.3')
def _(s):
    cr = S(s, 'past')
    timeline(s, ('2008', '2020', '2026'), 640, .1)
    a = s.t*1.6
    for k in (0, math.pi):
        arrow(cr, (540+math.cos(a+k)*150, 920+math.sin(a+k)*60), (540+math.cos(a+k+1.2)*150, 920+math.sin(a+k+1.2)*60), '#FFD97A', 20)
    head(s, 'mô hình này lặp đi lặp lại', .05, 340, 48)
    ex(s, R=88, fy=F+150, pose='present')

@shot(45, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 620, .1, lambda c: calendar(c, 540, 620, 520, 'KHỦNG HOẢNG', '2008'))
    linh(s, 180, F+100, 115, 'wow', 'point_r')

@shot(46, sfx='thump@.2 fall@.55')
def _(s):
    s.cam(1.0, 1.08); street(s, night=True); cr = s.cr
    put(s, 300, 900, .05, lambda c: house(c, 300, 900, 300, False))
    put(s, 780, 760, .35, lambda c: bank_box(c, 780, 760, 320, 'NGÂN HÀNG MỸ'))
    cross_mark(cr, 300, 760, 100, s.at(.55)); cross_mark(cr, 780, 720, 100, s.at(.7))
    head(s, 'bắt nguồn từ CHÍNH nước Mỹ', .05, 340, 46, '#C8202C')
    ex(s, R=92, fy=F+145, pose='point_up', face='serious')

@shot(47, sfx='rise@.4')
def _(s):
    cr = S(s, 'stage')
    y = mix(720, 560, s.ramp(.45, .8))
    usd(s, 540, y, 200)
    head(s, 'đô la KHÔNG yếu đi', .25, 310, 56, '#C8202C')
    linh(s, 540, F+120, 108, 'wow', 'shock')

@shot(48, sfx='rise@.1 ding@.7')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: line_chart(c, 90, 410, 900, 500, [3, 2.9, 2.85, 3.0, 3.4, 4.1, 4.6, 4.4, 4.9], s.ramp(.05, .8), '#8FE8B0'))
    head(s, 'mà mạnh lên đáng kể (vẽ minh họa)', .05, 320, 42)
    linh(s, 540, F+130, 100, 'wow', 'point_up')

@shot(49, sfx='pop@.2 coins@.45 pop@.7')
def _(s):
    cr = S(s, 'wine')
    put(s, 230, 640, .1, lambda c: bank_box(c, 230, 640, 300, 'QUỸ, NGÂN HÀNG'))
    for k, fn in enumerate((lambda c, x, y: house(c, x, y, 110), lambda c, x, y: factory(c, x, y, 130), lambda c, x, y: gold_bar(c, x, y, 120, ''))):
        v = (s.u*1.2+k/3) % 1
        obj(s, lambda c, v=v, fn=fn: fn(c, mix(380, 700, v), 640-math.sin(v*math.pi)*180), .15)
    usd(s, 860, 650, 130, .3)
    head(s, 'BÁN tài sản để lấy đô la', .05, 300, 48, '#C8202C')
    lab(s, 540, 940, 'trả nợ, bổ sung vốn', .6, 44)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(50, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 290, 620, .1, lambda c: calendar(c, 290, 620, 380, 'THÁNG 3', '2020'))
    obj(s, lambda c: line_chart(c, 540, 430, 460, 420, [5, 5.1, 4.6, 3, 2.1, 1.4, 1.8], s.ramp(.2, .8), '#FF8A6A', panel=True))
    head(s, 'đại dịch: thị trường sụp đổ', .05, 310, 46, '#C8202C')
    linh(s, 540, F+120, 108, 'shock', 'cheek')

@shot(51, sfx='pop@.25 pop@.5 coins@.7')
def _(s):
    cr = S(s, 'wine')
    for k, (x, lab_, fn) in enumerate(((220, 'cổ phiếu', lambda c: doc(c, 220, 540, 190, 'CỔ PHIẾU', ())), (540, 'vàng', lambda c: gold_bar(c, 540, 540, 220, '')), (860, 'trái phiếu', lambda c: doc(c, 860, 540, 190, 'TRÁI PHIẾU', ())))):
        put(s, x, 540, .05+k*.2, fn); lab(s, x, 700, 'BÁN '+lab_, .15+k*.2, 34, '#C8202C')
    arrow(cr, (540, 750), (540, 840), '#FFD97A', 30, s.ramp(.55, .7))
    put(s, 540, 940, .7, lambda c: note(c, 540, 940, 340, '#7FBF8A', 'TIỀN MẶT'))
    head(s, 'bán gần như MỌI THỨ', 0, 300, 50)
    ex(s, R=75, fy=F+165, pose='present')

@shot(52, sfx='coins@.3 ding@.7')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 500, .05, lambda c: bank_box(c, 540, 500, 340, 'FED'))
    for k, nm in enumerate(('NHTW A', 'NHTW B', 'NHTW C')):
        x = 200+k*340
        put(s, x, 880, .2+k*.1, lambda c, x=x, nm=nm: bank_box(c, x, 880, 230, nm))
        line(cr, [(540, 610), (x, 740)], '#FFD97A', 10, s.ramp(.3, .5), [20, 14])
        v = (s.u*1.5+k*.3) % 1; obj(s, lambda c, v=v, x=x: coin(c, mix(540, x, v), mix(660, 760, v), 34, '$'), .1)
    head(s, 'đường HOÁN ĐỔI đô la', .1, 290, 46)
    ex(s, R=75, fy=F+165, pose='point_up')

@shot(53, sfx='pop@.45')
def _(s):
    cr = S(s, 'green')
    tank(s, 540, 940, 340, 420, .18, '')
    put(s, 540, 460, .3, lambda c: coin(c, 540, 460, 110, '$'))
    red(s, 'cả Fed cũng hiểu: thế giới đang KHÁT đô la', .45, 1030, 38)
    linh(s, 180, F+130, 105, 'wow', 'point_r')

@shot(54, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'night')
    a = s.ramp(.2, .7)
    put(s, 540, mix(520, 800, a), 0, lambda c: gold_bar(c, 540, mix(520, 800, a), 360, ''))
    arrow(cr, (840, 480), (840, 860), '#FF6A5A', 36, a)
    red(s, 'vàng: tuần tệ nhất từ 1983', .5, 970, 46)
    head(s, 'đúng tuần đó (3/2020)', .05, 310, 44)
    linh(s, 180, F+130, 105, 'shock', 'cheek')

@shot(55, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 850); stage(s, 'plum'); cr = s.cr
    put(s, 540, 660, .15, lambda c: calendar(c, 540, 660, 520, 'VÀ BÂY GIỜ', '2026'))
    ex(s, face='serious', pose='point_up')

@shot(56, sfx='thump@.15 rise@.4 ding@.8')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'wine'); cr = s.cr
    for k, (t_, a) in enumerate((('xung đột Trung Đông', .05), ('giá dầu tăng', .2), ('lo lạm phát', .35), ('Fed tăng lãi suất', .5))):
        lab(s, 330, 430+k*130, t_, a, 40, w=520)
    arrow(cr, (640, 620), (720, 620), '#FFD97A', 22, s.ramp(.55, .7))
    put(s, 860, 620, .65, lambda c: coin(c, 860, 620, 130, '$'))
    arrow(cr, (860, 440), (860, 340), '#8FE8B0', 30, s.ramp(.75, .9))
    ex(s, R=92, fy=F+145, pose='present')

@shot(57, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG THƯƠNG MẠI'); cr = s.cr
    panel(s, 540, 740, 660, 340, 'giá bán 1 đô la tăng', '+≈480 đ', 130, .35)
    linh(s, 180, F+100, 112, 'worry', 'point_r')

@shot(58, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: line_chart(c, 90, 420, 900, 440, [26.01, 26.02, 26.1, 26.22, 26.3, 26.42, 26.49], s.ramp(.1, .75), '#FFD97A', lo=25.9, hi=26.55))
    head(s, 'cuối 11 → đầu 12: +≈1,8% trong khoảng 1 tuần', .05, 320, 36)
    text(cr, '26.010', 220, 900, 40, '#FFFFFF'); text(cr, '26.490', 860, 900, 40, '#FFFFFF', a=1 if s.u > .7 else 0)
    linh(s, 540, F+130, 100, 'think', 'think')

@shot(59, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 640, .2, lambda c: (globe(c, 290, 640, 160, s.t), coin(c, 400, 750, 70, '$')))
    put(s, 790, 660, .5, lambda c: (calendar(c, 790, 640, 320, 'MÙA VỤ', 'cuối năm'),))
    lab(s, 290, 900, 'đô la mạnh toàn cầu', .3, 36); lab(s, 790, 900, 'cầu ngoại tệ theo mùa', .6, 36)
    head(s, 'hai nguyên nhân', .05, 320, 50)
    ex(s, R=88, fy=F+150, pose='present')

@shot(60, sfx='thump@.5')
def _(s):
    cr = S(s, 'night')
    flame(cr, 540, 900, 2.4, s.t)
    head(s, 'quy luật trong một cơn hoảng loạn', .1, 320, 46)
    act(s, MAN, 260, 1040, 80, 'shock', 'cheer'); act(s, WOMAN, 820, 1040, 80, 'shock', 'cheek', seed=1)
    ex(s, R=85, fy=F+150, pose='point_up', face='serious')

@shot(61, sfx='pop@.2 ding@.65')
def _(s):
    cr = S(s, 'green')
    card_txt(s, 540, 500, 760, 180, 'tài sản TỐT NHẤT', .05, '#54506A')
    cross_mark(cr, 900, 420, 80, s.at(.4))
    card_txt(s, 540, 800, 760, 200, 'thứ TRẢ ĐƯỢC NỢ NGAY', .55, '#1C7A44')
    check_mark(cr, 900, 700, 60, s.at(.75))
    linh(s, 540, F+120, 108, 'think', 'present')

# ---------------------------------------------------------------- treasuries and rates (62-75)
@shot(62, sfx='pop@.4')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 660, .05, lambda c: coin(c, 290, 660, 150, '$'))
    put(s, 790, 660, .45, lambda c: (box(c, 660, 540, 260, 250, '#8A90A8', 22, 9), ell(c, 790, 660, 40, 40, '#FFD97A', 8), box(c, 778, 680, 24, 60, '#2A1A10', 4, 0)))
    head(s, 'không chỉ là tiền trả nợ', .05, 340, 48)
    ex(s, pose='shrug')

@shot(63, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='KHO BẠC MỸ'); cr = s.cr
    put(s, 540, 750, .35, lambda c: doc(c, 540, 710, 420, 'TRÁI PHIẾU', ('chính phủ Mỹ',), 'AN TOÀN', s.ramp(.6, .7)))
    lab(s, 540, 230, 'chìa khóa vào thị trường lớn nhất', .6, 38)
    act(s, OFFICIAL, 890, F+100, 110, 'calm', 'point_l', yaw=-25)

@shot(64, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'plum')
    for k in range(3): panel(s, 220+k*320, 640, 270, 340, 'đặc điểm', str(k+1), 170, .2+k*.2)
    head(s, 'ba đặc điểm hiếm có', .05, 320, 52)
    ex(s, pose='point_up')

@shot(65, sfx='coins@.4')
def _(s):
    cr = S(s, 'stage')
    sea(cr, s.t, 760, amp=8)
    x = mix(-100, 700, s.ramp(.15, .8))
    obj(s, lambda c: (boat(c, x, 740, 300, False), coin(c, x, 640, 80, '$')))
    head(s, '1 · quy mô rất LỚN', .05, 300, 52, '#C8202C')
    lab(s, 540, 440, 'mua bán hàng chục tỷ $ mà giá ít xê dịch', .3, 34)
    ex(s, R=88, fy=F+150, pose='present')

@shot(66, sfx='click@.2 click@.45 click@.7')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='SÀN GIAO DỊCH'); cr = s.cr
    act(s, MAN, 270, F-60, 130, 'glad', 'give', yaw=30)
    act(s, WOMAN, 810, F-60, 130, 'glad', 'take', yaw=-30, seed=1)
    glass_counter(cr, 1270)
    for k in range(3):
        v = (s.u*2+k/3) % 1; obj(s, lambda c, v=v: note(c, mix(380, 700, v), 980-math.sin(v*math.pi)*170, 140, '#FBF7EA', 'TP'), .15)
    head(s, '2 · sôi động: luôn có mua, có bán', .05, 480, 44, '#C8202C')

@shot(67, sfx='ding@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ MỸ'); cr = s.cr
    put(s, 540, 760, .15, lambda c: calendar(c, 540, 760, 360, 'ĐÁO HẠN', 'TRẢ'))
    check_mark(cr, 800, 620, 80, s.at(.55))
    lab(s, 540, 1050, '3 · tin rằng sẽ trả đúng hạn', .2, 42, '#C8202C')
    act(s, OFFICIAL, 180, F+100, 110, 'calm', 'point_r')

@shot(68, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: (box(c, 330, 470, 420, 260, '#8A90A8', 20, 9), box(c, 420, 390, 240, 100, '#54506A', 14, 8), text(c, 'IN $', 540, 630, 90, '#1C2438')))
    for k in range(4):
        v = (s.t*.6+k/4) % 1; obj(s, lambda c, v=v: note(c, 540, mix(760, 960, v), 200, '#7FBF8A', '$'), .1)
    head(s, 'về nguyên tắc: tạo ra được đô la', .1, 290, 42)
    ex(s, 170, F+140, 92, 'calm', 'point_r')

@shot(69, sfx='rise@.3')
def _(s):
    cr = S(s, 'wine')
    a = s.ramp(.2, .7)
    put(s, 540, 640, 0, lambda c: (ell(c, 540, 640, 150+90*a, 170+100*a, '#E8503A', 9), text(c, 'GIÁ', 540, 670, 90, '#FFFFFF'), line(c, [(540, 810+100*a), (520, 920+80*a)], INK, 8)))
    red(s, 'nhưng có cái giá: LẠM PHÁT', .35, 1050, 40)
    linh(s, 180, F+130, 105, 'worry', 'think')

@shot(70, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    put(s, 780, 680, .2, lambda c: (safe(c, 780, 860, 300), doc(c, 780, 500, 190, 'TP MỸ', ())))
    act(s, BOSS, 300, F, 150, 'glad', 'point_r', yaw=20, say=True)
    head(s, 'cất tạm mà vẫn rút ngay → trái phiếu Mỹ', .1, 320, 36, '#C8202C')

@shot(71, sfx='coins@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 250, 640, .05, lambda c: coin(c, 250, 640, 140, '$'))
    arrow(cr, (420, 640), (600, 640), '#FFD97A', 30, s.ramp(.25, .55))
    put(s, 810, 640, .45, lambda c: doc(c, 810, 640, 320, 'TRÁI PHIẾU MỸ', ()))
    head(s, 'muốn mua, phải có ĐÔ LA', .1, 320, 50)
    linh(s, 540, F+100, 118, 'glad', 'explain')

@shot(72, sfx='rise@.2 ding@.65')
def _(s):
    cr = S(s, 'green')
    a = s.ramp(.2, .7)
    put(s, 540, mix(760, 520, a), 0, lambda c: coin(c, 540, mix(760, 520, a), 180, '$'))
    for x in (250, 830): arrow(cr, (x, 900), (x, 900-380*a), '#8FE8B0', 40, a)
    red(s, 'nhu cầu đẩy giá đô la LÊN', .45, 1010, 46)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(73, sfx='pop@.4')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 640, .3, lambda c: coin(c, 540, 640, 230, '%'))
    head(s, 'thêm một yếu tố năm 2026: LÃI SUẤT', .1, 320, 42, '#C8202C')
    ex(s, face='glad', pose='point_up')

@shot(74, sfx='rise@.3 coins@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='FED TĂNG LÃI SUẤT'); cr = s.cr
    a = s.ramp(.15, .55)
    put(s, 340, 800, 0, lambda c: bar(c, 340, 960, 220, 140+220*a, '#3FBF5A', ''))
    lab(s, 340, 1010, 'lãi trên đô la', .1, 34)
    put(s, 760, 800, .5, lambda c: basket(c, 760, 880, 320, 8, True))
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(75, sfx='click@.4')
def _(s):
    cr = S(s, 'stage')
    put(s, 0+540, 640, 0, lambda c: scale(c, .28*s.ramp(.1, .5), lambda c2, x, y: coin(c2, x, y-50, 60, '¥', '#C8D8F0'), lambda c2, x, y: coin(c2, x, y-50, 80, '$'), 540, 470, 290))
    head(s, 'lãi cao hơn → giữ đô hấp dẫn hơn', .05, 290, 42)
    lab(s, 540, 1050, 'dù thế giới yên hay bất ổn', .55, 38)
    linh(s, 160, F+150, 92, 'think', 'point_r')

# ---------------------------------------------------------------- the dollar smile (76-93)
@shot(76, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 620, .2, lambda c: calendar(c, 540, 620, 420, 'NHƯNG NĂM', '2025'))
    qmark(cr, 860, 460, 200, s.at(.4)); qmark(cr, 210, 760, 160, s.at(.6))
    linh(s, 540, F+100, 118, 'doubt', 'shrug')

@shot(77, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    s.cam(1.0, 1.08); room(s, 'wine'); cr = s.cr
    flame(cr, 540, 1000, 1.3, s.t)
    for k, (t_, a) in enumerate((('thuế quan', .15), ('căng thẳng thương mại', .4), ('rối loạn chính sách', .65))):
        card_txt(s, 540, 430+k*140, 720, 110, t_, a, '#8A2A30', size=48)
    head(s, '2025 cũng bất ổn', 0, 270, 46)
    ex(s, 170, F+140, 90, 'calm', 'point_up')

@shot(78, sfx='fall@.15 rise@.55')
def _(s):
    cr = S(s, 'stage')
    a, b = s.ramp(.1, .45), s.ramp(.5, .85)
    put(s, 290, 640, 0, lambda c: coin(c, 290, mix(520, 760, a), 150, '$'))
    put(s, 790, 640, 0, lambda c: gold_bar(c, 790, mix(780, 500, b), 320, ''))
    lab(s, 290, 960, 'đô la −≈9%', .25, 44, '#C8202C'); lab(s, 790, 960, 'vàng +hơn 60%', .65, 44, '#1C7A44')
    head(s, 'tệ nhất của đô từ 2017', .3, 310, 42)
    ex(s, R=82, fy=F+155, pose='point_up')

@shot(79, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    a = s.ramp(.25, .6)
    cr.save(); cr.translate(540, 660+a*60); cr.rotate(a*.12); obj(s, lambda c: (box(c, -380, -110, 760, 220, '#54506A', 24, 9), text(c, '"bất ổn thì đô la lên"', 0, 20, 58, '#FFFFFF', maxw=700))); cr.restore()
    line(cr, [(520, 560), (570, 660), (520, 700), (560, 790)], INK, 14, a)
    head(s, 'quy luật có sụp đổ?', .05, 340, 52, '#C8202C')
    linh(s, 540, F+100, 118, 'wow', 'cheek')

@shot(80)
def _(s):
    s.cam(1.15, 1.3, 540, 950); stage(s, 'plum'); cr = s.cr
    ex(s, 540, F, 175, 'glad', 'point_up')
    head(s, 'câu trả lời tinh tế hơn', .25, 500, 50)

def smile(s, k=1., hi=(False, False, False)):
    """the dollar smile: a U curve"""
    cr = s.cr
    obj(s, lambda c: box(c, 90, 360, 900, 560, '#16183A', 28, 9), .2)
    pts = [(160+i*38, 820-((i-10)/10)**2*340) for i in range(21)]
    n = max(2, int(21*clamp(k)))
    line(cr, pts[:n], INK, 26); line(cr, pts[:n], '#FFD97A', 16)
    for on, (x, y) in zip(hi, (pts[1], pts[10], pts[19])):
        if on: ell(cr, x, y, 30+math.sin(s.t*7)*5, 30+math.sin(s.t*7)*5, '#FF6A5A', 7)

@shot(81, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage')
    smile(s, s.ramp(.2, .75))
    head(s, '"NỤ CƯỜI CỦA ĐÔ LA"', .3, 290, 50, '#C8202C')
    ex(s, R=88, fy=F+150, pose='present', face='happy')

@shot(82, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    smile(s, s.ramp(.05, .7))
    head(s, 'một đường cong hình chữ U', .05, 290, 46)
    linh(s, 540, F+120, 108, 'think', 'point_up')

@shot(83, sfx='ding@.35 ding@.7')
def _(s):
    cr = S(s, 'green')
    smile(s, 1, (s.u > .3, False, s.u > .65))
    head(s, 'mạnh lên ở HAI ĐẦU', .05, 290, 48)
    lab(s, 270, 440, 'kinh tế Mỹ rất tốt', .3, 34); lab(s, 810, 440, 'khủng hoảng thế giới', .65, 34, '#C8202C')
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(84, sfx='click@.4')
def _(s):
    cr = S(s, 'green')
    smile(s, 1, (False, s.u > .2, False))
    head(s, 'ở giữa: kinh tế êm đềm', .05, 290, 46)
    lab(s, 540, 640, 'vốn đi tìm lợi suất khắp nơi', .45, 36)
    ex(s, R=88, fy=F+150, pose='present')

@shot(85, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    smile(s, 1, (False, True, False))
    head(s, 'hoặc chính MỸ gây bất ổn', .05, 290, 46, '#C8202C')
    lab(s, 540, 640, 'đô la có thể YẾU đi', .5, 46, '#C8202C')
    linh(s, 540, F+120, 108, 'worry', 'point_up')

@shot(86, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH SÁCH MỸ'); cr = s.cr
    put(s, 540, 760, .2, lambda c: warn(c, 540, 760, 320))
    lab(s, 540, 1040, '2025: cú sốc đến từ chính nước Mỹ', .5, 40, '#C8202C')
    ex(s, R=92, fy=F+145, pose='point_up', face='serious')

@shot(87, sfx='coins@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 300, 640, .1, lambda c: gold_bar(c, 300, 640, 340, ''))
    for k, (x, y, sym) in enumerate(((720, 520, '€'), (880, 700, '¥'), (690, 830, 'Fr'))):
        put(s, x, y, .3+k*.15, lambda c, x=x, y=y, sym=sym: coin(c, x, y, 85, sym, '#C8D8F0'))
    head(s, 'một số nhà đầu tư chuyển sang', .05, 310, 44)
    act(s, BOSS, 160, F+100, 105, 'glad', 'point_r'); ex(s, 920, F+120, 92, 'calm', 'point_l')

@shot(88, sfx='rise@.25 rise@.55')
def _(s):
    cr = S(s, 'green')
    a, b = s.ramp(.15, .45), s.ramp(.4, .7)
    usd(s, 540, 640, 150)
    arrow(cr, (110, 640), (110+260*a, 640), '#FF8A6A', 46, a); arrow(cr, (970, 640), (970-260*b, 640), '#FF8A6A', 46, b)
    lab(s, 240, 780, 'lãi Mỹ tăng', .2, 40); lab(s, 840, 780, 'thế giới căng thẳng', .45, 36)
    head(s, '2026: đẩy từ HAI phía', .05, 320, 50, '#C8202C')
    linh(s, 540, F+100, 118, 'wow', 'present')

@shot(89, sfx='thump@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 640, 0, lambda c: icon_shield(c, 540, 640, 360))
    qmark(cr, 850, 470, 190, s.at(.45))
    head(s, 'trú ẩn KHÔNG cố định', .1, 310, 52, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(90, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'stage')
    kind = int(s.t*1.4) % 3
    put(s, 290, 650, .05, lambda c: (flame(c, 290, 760, 1.2, s.t) if kind == 0 else oil(c, 290, 760, 190) if kind == 1 else warn(c, 290, 660, 260)))
    arrow(cr, (450, 650), (590, 650), '#FFD97A', 24, s.ramp(.3, .55))
    put(s, 790, 650, .5, lambda c: (coin(c, 790, 650, 150, '$') if kind != 2 else gold_bar(c, 790, 650, 300, '')))
    head(s, 'phụ thuộc LOẠI bất ổn (minh họa)', .05, 320, 42)
    linh(s, 540, F+100, 118, 'think', 'explain')

@shot(91, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'mỗi bất ổn, hãy hỏi:', .02, 310, 48)
    card_txt(s, 540, 540, 800, 180, 'cơn khát TIỀN MẶT?', .25, '#2F6AA8', size=60)
    text(cr, 'hay', 540, 700, 56, '#FFFFFF')
    card_txt(s, 540, 870, 800, 180, 'mất niềm tin vào MỘT hệ thống?', .6, '#8A2A30', size=44)
    ex(s, R=85, fy=F+150, pose='shrug')

@shot(92, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    usd(s, 290, 640, 150)
    put(s, 790, 640, .2, lambda c: (ell(c, 790, 640, 150, 150, '#E8503A', 9), text(c, '♥', 790, 700, 180, '#FFFFFF', font='Segoe UI Symbol')))
    cross_mark(cr, 790, 640, 130, s.at(.6))
    head(s, 'đô mạnh ≠ mọi người tin Mỹ hơn', .1, 320, 44, '#C8202C')
    linh(s, 540, F+100, 118, 'doubt', 'stop')

@shot(93, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    tank(s, 540, 940, 340, 420, .2, '')
    for k, who in enumerate((MAN, BOSS)): act(s, who, 170+k*740, 1000, 76, 'worry', 'give' if k == 0 else 'take', seed=k)
    usd(s, 540, 470, 100, .2)
    head(s, 'chỉ là họ đang CẦN đô la hơn', .1, 290, 46)
    ex(s, R=85, fy=F+150, pose='point_up')

import ep35b
