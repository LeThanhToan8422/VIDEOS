"""ep37 'Vì sao một quốc gia không thể tùy ý in tiền để giàu lên?'. Lang Phuoc and ong Tam are fictional."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

TAM = person(OLDMAN, top='#3A6A8A', hair='#6A646A')
SELLER = person(WOMAN, top='#B8603A', hair='#2A1C1A')
VA = person(MAN, top='#5B8C5A')
VB = person(WOMAN, top='#4FA39A')

def tam(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, TAM, x, fy, R, face, pose, **kw)

def village(s): countryside(s)

def bread(cr, x, y, w):
    ell(cr, x, y, w/2, w*.3, '#E8A850', max(3, w*.05))
    for k in (-1, 0, 1): line(cr, [(x+k*w*.22-w*.07, y-w*.12), (x+k*w*.22+w*.07, y+w*.06)], '#FFE0A0', max(3, w*.06))

def loaves(s, x, y, n, w=66, cols=10, a=0.):
    """n little loaves (100 = the village's daily bake), top-left grid centred on x"""
    def d(cr):
        for k in range(n): bread(cr, x+(k % cols-(cols-1)/2)*w*1.08, y+(k//cols)*w*.68, w)
    obj(s, lambda cr: scaled(cr, x, y, s.at(a), d), .2)

def bills(s, x, y, n, w=150, a=0., label='đồng'):
    def d(cr):
        for k in range(n): note(cr, x+(k % 2)*14, y-k*w*.17, w, label=label, rot=math.sin(k*2.3)*.08)
    put(s, x, y, a, d, .25)

def stall(s, x=540, y=900):
    obj(s, lambda c: (poly(c, [(x-330, y-260), (x+330, y-260), (x+290, y-360), (x-290, y-360)], '#C8303A', 8), box(c, x-300, y-260, 24, 260, '#6A4222', 4, 6), box(c, x+276, y-260, 24, 260, '#6A4222', 4, 6), box(c, x-320, y-30, 640, 60, '#9A6A3A', 8, 7)))

def rain(s, n=14, label='$', top=330, bot=950, sp=.3):
    for k in range(n):
        v = (s.t*sp+k*.137) % 1
        obj(s, lambda c, v=v, k=k: note(c, 90+(k*233) % 900+math.sin(s.t+k)*30, mix(top, bot, v), 140, label=label, rot=math.sin(s.t*2+k)*.6), .1)

# ---------------------------------------------------------------- the village (1-21)
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); village(s)
    tam(s, 540, F+40, 170, 'glad', 'wave', walk=(-160, 0, .4))
    head(s, 'làng Phước · ông Tâm, trưởng làng', .3, 420, 46, '#C8202C')

@shot(2)
def _(s):
    s.cam(1.3, 1.42, 540, 930); village(s)
    tam(s, 540, F, 180, 'happy', 'explain')
    lab(s, 540, 610, 'làng và nhân vật giả định', .1, 40)

@shot(3, sfx='pop@.25 coins@.65')
def _(s):
    cr = S(s, 'green')
    loaves(s, 540, 400, 100, 72, 10, .1); head(s, '100 ổ bánh mì mỗi ngày', .1, 290, 44)
    bills(s, 300, 1000, 3, 190, .55); lab(s, 700, 970, '100 đồng tiền làng', .65, 46)

@shot(4, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 300, 640, .05, lambda c: bread(c, 300, 640, 320)); text(cr, '=', 570, 685, 140, '#FFD97A')
    put(s, 820, 640, .25, lambda c: note(c, 820, 640, 320, label='1 đồng'))
    head(s, 'mỗi ổ giá một đồng', .35, 340, 54)
    tam(s, 540, F+90, 115, 'happy', 'present')

@shot(5, sfx='fall@.5')
def _(s):
    s.cam(1.0, 1.1); village(s)
    act(s, VA, 260, F+30, 140, 'calm', 'hang'); tam(s, 540, F+30, 145, 'think', 'think'); act(s, VB, 830, F+30, 140, 'sad', 'hang')
    head(s, 'tạm ổn, nhưng nghèo', .3, 450, 52)

@shot(6, sfx='ding@.4')
def _(s):
    s.cam(1.1, 1.22, 540, 900); village(s); cr = s.cr
    tam(s, 540, F, 170, 'wow' if s.u > .35 else 'think', 'point_up' if s.u > .35 else 'think')
    bubble(cr, 540, 480, 800, 200, (540, 700), s.at(.4))
    if s.at(.4) > .9: text(cr, 'Dân mình nghèo', 540, 465, 56, '#1C2438'); text(cr, 'vì thiếu tiền!', 540, 540, 56, '#C8202C')

@shot(7, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    bills(s, 300, 860, 4, 280, .2); bills(s, 780, 860, 4, 280, .45)
    head(s, 'in thêm 100 đồng', .1, 310, 56, '#1C7A44'); lab(s, 540, 960, 'chia đều cho mọi người', .6, 44)
    tam(s, 540, F+160, 90, 'glad', 'present')

@shot(8, sfx='coins@.2 coins@.5 ding@.75')
def _(s):
    cr = S(s, 'stage'); rain(s, 16, 'đồng')
    red(s, 'ai cũng giàu gấp đôi!', .5, 300, 54)
    tam(s, 540, F, 165, 'happy', 'cheer')

@shot(9, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); village(s)
    for k, (who, x) in enumerate(((VA, 230), (TAM, 540), (VB, 850))):
        act(s, who, x, F+40, 138, 'happy', 'hold', seed=k)
        bills(s, x, F-180, 3, 150, .15+k*.1)
    head(s, 'sáng hôm sau: túi nặng gấp đôi', .2, 450, 44)

@shot(10, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.1); village(s); stall(s, 700, 1000)
    loaves(s, 700, 850, 18, 80, 6)
    for k, (who, x) in enumerate(((VA, 150), (VB, 330), (TAM, 500))):
        act(s, who, x, F+80, 110, 'glad', 'point_r', seed=k, walk=(x-500, 0, .5))
    head(s, 'ai cũng muốn mua nhiều bánh hơn', .25, 420, 44)

@shot(11, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    loaves(s, 540, 440, 100, 72, 10, 0)
    head(s, 'chợ vẫn chỉ có 100 ổ', .3, 300, 54, '#C8202C')
    act(s, SELLER, 540, F+160, 95, 'serious', 'stop')

@shot(12, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.1); village(s); cr = s.cr; stall(s, 320, 1000)
    loaves(s, 320, 860, 12, 90, 4)
    act(s, SELLER, 320, F+90, 125, 'think' if s.u < .5 else 'wow', 'think' if s.u < .5 else 'point_up')
    act(s, VA, 850, F+90, 120, 'happy', 'hold'); bills(s, 850, F-60, 2, 160, .15, '2 đồng')
    lab(s, 540, 450, 'mình đòi giá cao hơn được!', .55, 46, '#C8202C')

@shot(13, sfx='rise@.3 ding@.65')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 560, .05, lambda c: bread(c, 540, 560, 420))
    panel(s, 540, 850, 620, 260, 'giá một ổ', '2 đồng' if s.u > .5 else '1 đồng', 110, .15, '#FF8A6A' if s.u > .5 else '#FFD97A')
    head(s, 'đến chiều...', .05, 300, 52)

@shot(14, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.15, 540, 950); village(s); cr = s.cr
    tam(s, 540, F+40, 170, 'shock' if s.u > .5 else 'think', 'think')
    head(s, 'cuối ngày, dân làng nhận ra gì?', .15, 450, 46)

@shot(15, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 520, .1, lambda c: (calendar(c, 290, 520, 300, 'HÔM QUA', '100')))
    put(s, 790, 520, .45, lambda c: (calendar(c, 790, 520, 300, 'HÔM NAY', '100')))
    lab(s, 540, 740, 'ổ bánh mua được', .5, 44)
    put(s, 290, 900, .15, lambda c: note(c, 290, 900, 300, label='100 đ'))
    put(s, 790, 900, .5, lambda c: (note(c, 780, 920, 300, label='100 đ'), note(c, 800, 870, 300, label='100 đ')))
    head(s, 'gấp đôi tiền, vẫn đúng 100 ổ', .05, 290, 46)

@shot(16, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.1); village(s); cr = s.cr
    act(s, VA, 260, F+40, 140, 'sad', 'shrug'); tam(s, 540, F+40, 145, 'sad', 'hang'); act(s, VB, 830, F+40, 140, 'sad', 'shrug')
    red(s, 'không ai giàu lên cả', .3, 450, 56)

@shot(17, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 700); classroom(s); cr = s.cr
    text(cr, 'BÀI HỌC', 540, 360, 90, '#F4F4E8')
    put(s, 360, 600, .25, lambda c: bread(c, 360, 600, 260)); put(s, 740, 600, .4, lambda c: note(c, 740, 600, 300, label='tiền'))
    ex(s, pose='point_up', face='glad')

@shot(18, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 660, 0, lambda c: (note(c, 540, 700, 420), note(c, 520, 640, 420), note(c, 560, 580, 420, label='tiền in ra')))
    cross_mark(cr, 800, 480, 100, s.at(.45))
    head(s, 'của cải thật không nằm ở đây', .1, 310, 46)
    ex(s, pose='stop', face='serious')

THINGS = ('bánh mì', 'nhà cửa', 'điện', 'thuốc men', 'kiến thức', 'máy móc')

def thing(c, k, x, y):
    if k == 0: bread(c, x, y, 200)
    elif k == 1: house(c, x, y+80, 180)
    elif k == 2: poly(c, [(x+20, y-90), (x-60, y+10), (x-10, y+10), (x-30, y+90), (x+60, y-20), (x+8, y-20)], '#FFCE3C', 8)
    elif k == 3: box(c, x-80, y-80, 160, 160, '#F4F4F8', 30, 8); box(c, x-22, y-60, 44, 120, '#E8303A', 6, 0); box(c, x-60, y-22, 120, 44, '#E8303A', 6, 0)
    elif k == 4: box(c, x-95, y-70, 90, 140, '#3A8AD0', 8, 7); box(c, x+5, y-70, 90, 140, '#E8A23A', 8, 7)
    else: factory(c, x, y+90, 190)

@shot(19, sfx='pop@.1 pop@.25 pop@.4 pop@.55 pop@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'mà ở những thứ tiền mua được', .02, 270, 46, '#1C7A44')
    for k, t in enumerate(THINGS):
        x, y = 290+(k % 2)*500, 440+(k//2)*250
        put(s, x, y, .05+k*.1, lambda c, k=k, x=x, y=y: thing(c, k, x, y))
        lab(s, x, y+125, t, .1+k*.1, 34)

@shot(20, sfx='ding@.3 thump@.7')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 500, 700, 190, 'đúng đến mức nào?', .2, '#1C2438', '#FFD97A')
    card_txt(s, 540, 760, 700, 190, 'khi nào thất bại?', .6, '#8A2A30')
    ex(s, pose='present')

@shot(21, sfx='thump@.3 thump@.55')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    head(s, 'những ví dụ lịch sử đau đớn', .1, 290, 48, '#C8202C')
    for k, y_ in enumerate(('1923', '1946', '2008')):
        put(s, 230+k*310, 620, .25+k*.2, lambda c, k=k, y_=y_: calendar(c, 230+k*310, 620, 260, 'NĂM', y_))
    ex(s, pose='point_up', face='serious')

# ---------------------------------------------------------------- what money is (22-37)
@shot(22, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.1); classroom(s); cr = s.cr
    text(cr, 'TIỀN LÀ GÌ?', 540, 520, 110, '#F4F4E8')
    ex(s, R=130, fy=F+80, pose='point_up', face='think')

def ticket(cr, x, y, w, t='PHIẾU ĐÒI HÀNG'):
    box(cr, x-w/2, y-w*.25, w, w*.5, '#FFE9A8', 24, 9); text(cr, t, x, y+w*.04, w*.1, '#6A3A10', maxw=w*.85)
    for k in (-1, 1): ell(cr, x+k*w/2, y, w*.06, w*.06, '#6A5438', 7)

@shot(23, sfx='pop@.25')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 560, .1, lambda c: ticket(c, 540, 560, 800))
    lab(s, 540, 870, 'đòi hàng hóa, dịch vụ của xã hội', .5, 40)
    ex(s, pose='present')

@shot(24, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    act(s, VA, 250, 980, 110, 'happy', 'hold'); put(s, 250, 800, .15, lambda c: ticket(c, 250, 800, 240, 'PHIẾU'))
    put(s, 790, 520, .4, lambda c: bread(c, 790, 520, 250)); put(s, 790, 740, .55, lambda c: house(c, 790, 830, 200))
    arrow(cr, (400, 700), (620, 600), '#FFD97A', 26, s.ramp(.35, .6))
    head(s, 'quyền đòi một phần của xã hội', .05, 300, 44)
    ex(s, R=75, fy=F+180, pose='point_up')

def ratio(s, nb, ng, a=.2):
    """money tickets over goods: the balance behind every price"""
    for k in range(nb):
        x = 540+(k-(nb-1)/2)*220
        put(s, x, 450, a+k*.05, lambda c, x=x: ticket(c, x, 450, 200, 'PHIẾU'))
    obj(s, lambda c: line(c, [(130, 620), (950, 620)], '#FFD97A', 18))
    for k in range(ng):
        x = 540+(k-(ng-1)/2)*220
        put(s, x, 770, a+.2+k*.05, lambda c, x=x: bread(c, x, 770, 190))

@shot(25, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    ratio(s, 3, 3, .1)
    head(s, 'tổng số phiếu so với tổng số hàng', .4, 270, 42)
    ex(s, pose='present')

@shot(26, sfx='pop@.35 ding@.75')
def _(s):
    cr = S(s, 'green')
    n = 4 if s.u > .45 else 2
    ratio(s, n, n, 0)
    head(s, 'hàng ×2, phiếu ×2 → như cũ', .15, 270, 46, '#1C7A44')
    lab(s, 540, 940, '1 phiếu vẫn mua 1 ổ', .7, 44)
    ex(s, R=75, fy=F+180, pose='shrug', face='glad')

@shot(27, sfx='pop@.3 fall@.7')
def _(s):
    cr = S(s, 'wine')
    ratio(s, 4 if s.u > .45 else 2, 2, 0)
    head(s, 'hàng giữ nguyên, phiếu ×2', .15, 270, 46, '#C8202C')
    lab(s, 540, 940, '1 phiếu chỉ còn mua NỬA ổ', .65, 44, '#C8202C')
    ex(s, R=75, fy=F+180, pose='present', face='serious')

@shot(28, sfx='pop@.45 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'hai khái niệm', .05, 290, 52)
    panel(s, 290, 640, 440, 420, 'giá trị', 'DANH NGHĨA', 56, .4, '#FFD97A')
    panel(s, 790, 640, 440, 420, 'giá trị', 'THỰC', 90, .65, '#8FE8B0')
    ex(s, pose='point_up')

@shot(29, sfx='ding@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .1, lambda c: note(c, 540, 620, 720, label='100.000'))
    cross_mark(cr, 0, 0, 1, 0)
    head(s, 'DANH NGHĨA: con số in trên tờ tiền', .15, 300, 40)
    ex(s, pose='point_up')

@shot(30, sfx='pop@.35 pop@.55')
def _(s):
    cr = S(s, 'green')
    head(s, 'THỰC: mua được bao nhiêu thứ', .05, 290, 44, '#1C7A44')
    put(s, 260, 640, .1, lambda c: note(c, 260, 640, 340, label='100.000'))
    arrow(cr, (450, 640), (620, 640), '#FFD97A', 30, s.ramp(.25, .45))
    put(s, 800, 500, .4, lambda c: bread(c, 800, 500, 240)); put(s, 800, 680, .5, lambda c: bread(c, 800, 680, 240)); put(s, 800, 860, .6, lambda c: bread(c, 800, 860, 240))
    ex(s, x=300, R=85, fy=F+150, pose='present')

@shot(31, sfx='rise@.3 pop@.6')
def _(s):
    cr = S(s, 'stage')
    head(s, 'giàu lên = làm ra nhiều hơn', .02, 280, 48, '#1C7A44')
    for k, (i, t) in enumerate(((1, 'nhiều nhà'), (2, 'nhiều điện'), (0, 'nhiều hàng'))):
        x = 220+k*320
        put(s, x, 620, .25+k*.2, lambda c, x=x, i=i: thing(c, i, x, 620)); lab(s, x, 780, t, .3+k*.2, 38)
        arrow(cr, (x, 920), (x, 830), '#3FBF5A', 24, s.ramp(.3+k*.2, .5+k*.2))
    ex(s, pose='present', face='glad')

@shot(32, sfx='pop@.2 pop@.4 rise@.65')
def _(s):
    cr = S(s, 'green')
    put(s, 290, 520, .1, lambda c: thing(c, 3, 290, 520)); lab(s, 290, 660, 'nhiều thuốc', .15, 36)
    put(s, 790, 500, .3, lambda c: (box(c, 640, 400, 300, 200, '#1C2438', 16, 8), text(c, '</>', 790, 535, 100, '#8FE8B0'))); lab(s, 790, 660, 'nhiều phần mềm', .35, 36)
    put(s, 540, 860, .65, lambda c: clockface_spin(c, 540, 860, 100, s.t*3))
    lab(s, 540, 1020, 'hoặc cùng lượng, ít công sức hơn', .7, 36)
    head(s, 'và hơn thế nữa', .05, 290, 46)

@shot(33, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage')
    panel(s, 540, 620, 800, 340, 'gọi là', 'TĂNG NĂNG SUẤT', 76, .3, '#8FE8B0')
    arrow(cr, (900, 1000), (900, 800), '#3FBF5A', 30, s.ramp(.45, .7))
    ex(s, pose='point_up', face='glad')

@shot(34, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 640, 0, lambda c: (box(c, 300, 560, 480, 280, '#8A90A8', 20, 9), box(c, 400, 480, 280, 100, '#54506A', 14, 8), text(c, 'MÁY IN TIỀN', 540, 720, 52, '#1C2438')))
    cross_mark(cr, 830, 480, 100, s.at(.4))
    red(s, 'không làm tăng thứ nào trong đó', .55, 960, 44)
    ex(s, pose='shrug')

@shot(35, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    pie(s, 540, 650, 250, .5)
    head(s, 'chưa phải cả câu chuyện', .1, 300, 52)
    ex(s, pose='stop', face='think')

@shot(36, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage')
    bills(s, 340, 800, 4, 300, .1, 'tiền mới')
    panel(s, 780, 660, 340, 300, 'lạm phát', 'CHƯA', 90, .5, '#8FE8B0')
    head(s, 'đôi khi in thêm không tăng giá ngay', .05, 290, 40)
    ex(s, pose='shrug', face='think')

@shot(37, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 720, 360))
    head(s, 'hãy xem vì sao', .15, 300, 56)
    ex(s, pose='point_up', face='glad')

# ---------------------------------------------------------------- when printing makes sense (38-55)
@shot(38, sfx='ding@.4')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 620, .1, lambda c: bills(s, 540, 620, 0))
    put(s, 540, 640, .15, lambda c: (note(c, 540, 660, 480, label='tiền mới')))
    check_mark(cr, 820, 500, 100, s.at(.45))
    head(s, 'có lúc tạo thêm tiền là hợp lý', .05, 300, 46, '#1C7A44')
    ex(s, pose='present')

def drought(s):
    cr = s.cr
    grad(cr, -500, 1360, '#E8A858', '#F4DCA0'); floor(cr, 1360, '#B8925A', '#8A6A40', False)
    obj(s, lambda c: ell(c, 870, 260, 130, 130, '#FFD046', 8), .1)
    for k in range(6):
        x = 90+k*180; line(cr, [(x, 1420), (x+40, 1480), (x+10, 1560)], '#6A4A2A', 7)

@shot(39, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.1); drought(s); cr = s.cr
    act(s, VA, 220, F+40, 135, 'worry', 'chest'); act(s, VB, 540, F+40, 135, 'worry', 'hang'); tam(s, 850, F+40, 135, 'sad', 'think')
    head(s, 'năm hạn hán: sợ, giấu tiền', .2, 450, 48, '#C8202C')

@shot(40, sfx='fall@.5')
def _(s):
    s.cam(1.0, 1.1); drought(s); stall(s, 540, 950)
    loaves(s, 540, 780, 30, 70, 8)
    act(s, SELLER, 540, F+120, 110, 'sad', 'shrug')
    head(s, 'hàng có, thiếu người mua', .25, 340, 50)

@shot(41, sfx='coins@.25 ding@.7')
def _(s):
    s.cam(1.0, 1.08); village(s); cr = s.cr; rain(s, 10, 'đồng', 400, 900)
    act(s, VA, 260, F+40, 140, 'happy', 'cheer'); act(s, VB, 800, F+40, 140, 'glad', 'hold')
    head(s, 'thêm tiền → dân dám chi tiêu', .4, 450, 48, '#1C7A44')

@shot(42, sfx='coins@.3 ding@.6')
def _(s):
    s.cam(1.0, 1.1); village(s); stall(s, 320, 1000)
    loaves(s, 320, 860, 12, 90, 4)
    act(s, SELLER, 320, F+100, 120, 'happy', 'give')
    act(s, VA, 830, F+100, 120, 'happy', 'take')
    put(s, 600, 1150, .3, lambda c: coin(c, 600, 1150+math.sin(s.t*5)*14, 50, '₫'))
    head(s, 'cửa hàng bán được, kinh tế chạy lại', .2, 450, 42)

@shot(43, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    loaves(s, 540, 500, 40, 90, 8, .05)
    for k in range(5):
        v = (s.u*1.3+k/5) % 1; obj(s, lambda c, v=v: coin(c, mix(150, 930, v), 930-math.sin(v*math.pi)*70, 44, '₫'), .1)
    head(s, 'hàng có sẵn, tiền giúp lưu thông', .1, 300, 44)
    ex(s, pose='present')

@shot(44, sfx='pop@.35 pop@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG LỚN'); cr = s.cr
    put(s, 290, 700, .35, lambda c: calendar(c, 290, 700, 350, 'KHỦNG HOẢNG', '2008'))
    put(s, 790, 700, .65, lambda c: calendar(c, 790, 700, 350, 'ĐẠI DỊCH', '2020'))
    ex(s, pose='point_up')

@shot(45, sfx='coins@.25')
def _(s):
    cr = S(s, 'night')
    head(s, 'Nhật Bản: tạo tiền rất lớn, nhiều năm', .05, 290, 40)
    panel(s, 290, 650, 420, 380, 'lượng tiền', 'RẤT LỚN', 66, .15, '#FFD97A')
    panel(s, 790, 650, 420, 380, 'lạm phát', 'THẤP', 90, .55, '#8FE8B0')
    lab(s, 540, 930, 'trong phần lớn thời gian đó', .7, 38)
    ex(s, pose='present')

@shot(46, sfx='pop@.25 pop@.55')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    act(s, OLDMAN, 300, F+40, 140, 'calm', 'hang'); act(s, LAN, 780, F+40, 140, 'calm', 'hold')
    lab(s, 540, 420, 'cầu yếu', .15, 52, '#C8202C'); lab(s, 540, 560, 'dân số già', .5, 52, '#C8202C')

@shot(47, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, .1, lambda c: warn(c, 540, 660, 360))
    head(s, 'nhưng có hai điểm cần lưu ý', .15, 300, 46)
    ex(s, pose='stop', face='serious')

@shot(48, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    head(s, 'thứ nhất: rút bớt được tiền về', .1, 270, 44, '#C8202C')
    put(s, 800, 720, .2, lambda c: safe(c, 800, 870, 300, 1.))
    for k in range(4):
        v = (s.u*1.4+k/4) % 1; obj(s, lambda c, v=v, k=k: note(c, mix(120, 700, v), 700-math.sin(v*math.pi)*140, 130, rot=math.sin(k)*.4), .1)
    act(s, OFFICIAL, 250, F+110, 110, 'serious', 'take')

@shot(49, sfx='rise@.3')
def _(s):
    cr = S(s, 'green')
    a = s.ramp(.15, .6)
    panel(s, 290, 640, 420, 420, 'lãi suất', 'TĂNG', 100, .05, '#FF8A6A'); arrow(cr, (290, 740), (290, mix(740, 560, a)), k=a)
    panel(s, 790, 640, 420, 420, 'khi có', 'lạm phát', 76, .4, '#FFD97A'); put(s, 790, 640, .5, lambda c: warn(c, 790, 650, 150))
    ex(s, pose='point_up')

@shot(50, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine')
    head(s, 'thứ hai: không thành giàu có thực', .05, 290, 42, '#C8202C')
    bills(s, 260, 780, 4, 280, .1, 'tiền')
    cross_mark(cr, 540, 660, 80, s.at(.6))
    put(s, 820, 620, .4, lambda c: (house(c, 820, 700, 230), bread(c, 820, 800, 200)))
    ex(s, pose='shrug')

@shot(51, sfx='rise@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, '2021–2022', .05, 280, 56)
    panel(s, 290, 620, 420, 340, 'cầu', 'hồi phục nhanh', 50, .2, '#8FE8B0')
    panel(s, 790, 620, 420, 340, 'chuỗi cung ứng', 'TẮC', 100, .55, '#FF8A6A')
    obj(s, lambda c: (boat(c, mix(120, 520, s.ramp(0, .5)), 930, 280, False), box(c, 620, 870, 50, 120, '#E8303A', 8, 7)))
    ex(s, R=78, fy=F+175, pose='present', face='serious')

@shot(52, sfx='rise@.2 ding@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'Mỹ 2022: cao nhất 40 năm', .05, 270, 46)
    obj(s, lambda c: line_chart(c, 60, 340, 960, 620, [1.4, 1.7, 2.6, 5.4, 7.0, 8.5, 9.1], s.ramp(.1, .75), '#FF6A5A', 0, 10, [(6, '≈ 9%', -40)]), .25)
    ex(s, R=72, fy=F+190, pose='point_up', face='wow')

@shot(53, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 700, 0, lambda c: (sea(c, s.t, 820, amp=40), boat(c, mix(260, 800, s.ramp(.05, .95)), 800+math.sin(s.t*4)*20, 320)))
    head(s, 'giúp vượt qua cú sốc tạm thời', .2, 320, 48, '#1C7A44')
    ex(s, pose='present')

@shot(54, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 600, 700, 240, 'CỦA CẢI MỚI', .05, '#54506A', size=70); cross_mark(cr, 900, 470, 100, s.at(.35))
    red(s, 'nó không tạo ra của cải', .45, 920, 48)
    ex(s, pose='stop', face='serious')

@shot(55, sfx='rise@.35 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'sản xuất đã chạm trần', .05, 280, 48, '#C8202C')
    obj(s, lambda c: line(c, [(100, 500), (600, 500)], '#FF6A5A', 16, 1, [30, 20]))
    put(s, 330, 800, .05, lambda c: bar(c, 330, 950, 260, 450, '#3F8A5A', 'sản xuất'))
    put(s, 780, 800, .1, lambda c: bar(c, 780, 950, 260, 220+300*s.ramp(.4, .8), '#E8502A', 'giá'))
    lab(s, 350, 420, 'trần', .25, 36)
    ex(s, R=68, fy=F+195, pose='point_up')

# ---------------------------------------------------------------- inflation tax (56-69)
@shot(56, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    act(s, OFFICIAL, 540, F+20, 165, 'think', 'think')
    head(s, 'sao vẫn bị cám dỗ in tiền?', .25, 560, 50, '#C8202C')

@shot(57, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, .3, lambda c: (ell(c, 540, 640, 260, 260, '#54506A', 9), text(c, 'THUẾ', 540, 680, 130, '#8A86A8')))
    head(s, 'giống một loại thuế vô hình', .4, 300, 48)
    ex(s, pose='present', face='think')

def budget(s, spend=.0):
    put(s, 290, 700, 0, lambda c: bar(c, 290, 940, 300, 280, '#3F8A5A', 'thu thuế'))
    put(s, 790, 700, 0, lambda c: bar(c, 790, 940, 300, 280+240*spend, '#E8502A', 'cần chi'))

@shot(58, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage')
    budget(s, s.ramp(.15, .6))
    head(s, 'cần chi nhiều hơn số thuế thu được', .05, 280, 40)
    ex(s, R=72, fy=F+190, pose='point_up')

@shot(59, sfx='thump@.35 pop@.7')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 450, 700, 190, 'tăng thuế', .05, '#54506A', size=64); cross_mark(cr, 910, 380, 70, s.at(.35))
    lab(s, 540, 620, 'không được lòng dân', .4, 36)
    card_txt(s, 540, 780, 700, 190, 'đi vay', .65, '#54506A', size=64)
    act(s, OFFICIAL, 540, F+170, 90, 'worry', 'shrug')

@shot(60, sfx='click@.35 coins@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    lab(s, 540, 270, 'vay có giới hạn → tạo tiền mới', .3, 42, '#C8202C')
    put(s, 300, 700, .1, lambda c: (box(c, 140, 640, 320, 220, '#8A90A8', 20, 9), text(c, 'MÁY IN', 300, 770, 50, '#1C2438')))
    for k in range(4):
        v = (s.u*1.6+k/4) % 1
        if s.u > .4: obj(s, lambda c, v=v: note(c, mix(420, 800, v), 650-math.sin(v*math.pi)*120, 130), .1)
    act(s, OFFICIAL, 850, F+90, 120, 'calm', 'take', yaw=-20)

@shot(61, sfx='coins@.2 rise@.5')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr; rain(s, 12, '', 300, 1000)
    a = s.ramp(.45, .8)
    panel(s, 540, 640, 560, 300, 'giá cả', 'TĂNG', 120, .4, '#FF8A6A')
    arrow(cr, (900, 800), (900, mix(800, 460, a)), k=a)
    ex(s, pose='point_up')

@shot(62, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 720, 360))
    head(s, 'ai là người trả giá?', .15, 300, 56, '#C8202C')
    ex(s, pose='think', face='serious')

PAYERS = ((VA, 'lương cố định'), (VB, 'tiết kiệm'), (LAN, 'hưu trí'))

def payers(s, face='worry', fy=900, a=.05):
    for k, (who, t) in enumerate(PAYERS):
        x = 200+k*340
        act(s, who, x, fy, 90, face, 'hold', seed=k, shadow=False); lab(s, x, fy+65, t, a+k*.2, 34)

@shot(63, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'những người giữ tiền', .02, 300, 52, '#C8202C')
    payers(s, 'worry', 900, .2)
    ex(s, R=75, fy=F+185, pose='present', face='serious')

@shot(64, sfx='fall@.3')
def _(s):
    cr = S(s, 'night')
    v = s.ramp(.1, .8)
    put(s, 540, 500, 0, lambda c: note(c, 540, 500, mix(620, 300, v), label='tiền của họ'))
    payers(s, 'sad', 960, 0)
    head(s, 'bị bào mòn, không ai hỏi ý', .2, 270, 46)

@shot(65, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine')
    panel(s, 540, 620, 820, 340, 'lạm phát còn gọi là', 'THUẾ LẠM PHÁT', 80, .35, '#FF8A6A')
    ex(s, pose='point_up', face='serious')

@shot(66, sfx='thump@.45')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    head(s, 'đánh nặng nhất vào người nghèo', .2, 320, 46, '#C8202C')
    act(s, LAN, 320, F+40, 150, 'sad', 'hold')
    bills(s, 320, F-180, 2, 170, .4, 'lương')
    act(s, DAUGHTER, 800, F+40, 115, 'worry', 'hang')

@shot(67, sfx='pop@.3 pop@.45 pop@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'họ không có thứ tăng giá theo', .02, 290, 44)
    put(s, 230, 620, .15, lambda c: (box(c, 90, 620, 280, 120, '#8A6A3A', 20, 8), text(c, 'ĐẤT', 230, 700, 60, '#FFF4DC')))
    put(s, 540, 620, .35, lambda c: doc(c, 540, 620, 230, 'CỔ PHIẾU'))
    put(s, 850, 620, .5, lambda c: gold_bar(c, 850, 660, 260))
    for k in range(3): arrow(cr, (230+k*310, 880), (230+k*310, 780), '#3FBF5A', 24, s.ramp(.4+k*.1, .65+k*.1))
    ex(s, pose='shrug')

@shot(68, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    for k in range(5):
        put(s, 540, 940-k*60, .15+k*.1, lambda c, k=k: note(c, 540, 940-k*60, 320, label='thuế lạm phát' if k == 4 else ''))
    act(s, OFFICIAL, 880, F+90, 120, 'happy', 'point_l', yaw=-20)
    head(s, 'kiếm được một khoản nhất định', .2, 270, 44)

@shot(69, sfx='rise@.2 thump@.75')
def _(s):
    cr = S(s, 'night')
    head(s, 'đến một ngưỡng, dân phản ứng', .05, 270, 44, '#C8202C')
    price(s, [1, 3, 5, 7, 8, 7, 4, 1.5], s.ramp(.1, .85))
    lab(s, 540, 1010, 'khoản thu từ lạm phát (minh họa)', .3, 34)
    ex(s, R=68, fy=F+195, pose='present')

def price(s, vals, k, marks=(), y=340, h=620, c='#FFD97A', lo=None, hi=None):
    obj(s, lambda cr: line_chart(cr, 60, y, 960, h, vals, k, c, lo, hi, marks), .25)

import ep37b  # noqa: E402,F401
