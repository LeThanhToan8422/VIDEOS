"""ep34 'Nếu USD mất giá mạnh...'. Chị Mai runs a small garment workshop (fictional).
Layout rule: information above y=1000, narrator small at the bottom."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500
MAI = person(WOMAN, top='#3E7A9A', hair='#2A1C1E', blush=True)
SEW1 = person(WOMAN, top='#C8705A')
SEW2 = person(MAN, top='#6A6AA8')

def obj(s, fn, sh=.34): lit(s, fn, sh)
def mai(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, MAI, x, fy, R, face, pose, **kw)
def ex(s, x=540, fy=F+100, R=118, face='calm', pose='explain', **kw): kw.setdefault('say', True); act(s, EXPERT, x, fy, R, face, pose, **kw)
def S(s, kind='stage', z=(1.0, 1.1), f=(540, 960), **kw): s.cam(z[0], z[1], *f); stage(s, kind, **kw); return s.cr
def head(s, s_, a=.05, y=290, size=46, c='#1C2438'): tag(s.cr, 540, y, s_, c, size, k=s.at(a))
def lab(s, x, y, s_, a=.2, size=38, c='#1C2438', w=None): tag(s.cr, x, y, s_, c, size, k=s.at(a), w=w)
def red(s, s_, a=.4, y=960, size=46): tag(s.cr, 540, y, s_, '#C8202C', size, k=s.at(a))

def panel(s, x, y, w, h, top, big, size=96, a=0., bc='#FFD97A'):
    def d(cr):
        box(cr, x-w/2, y-h/2, w, h, '#1C2438', 28, 8)
        text(cr, top, x, y-h/2+58, 40, '#C8D8F0', maxw=w-40); text(cr, big, x, y+h/2-44, size, bc, maxw=w-40)
    obj(s, lambda cr: scaled(cr, x, y, s.at(a), d))

def usd(s, x, y, r, a=0., c='#FFCE3C'): obj(s, lambda cr: scaled(cr, x, y, s.at(a), lambda c2: coin(c2, x, y, r, '$', c)))
def vnd(s, x, y, r, a=0.): obj(s, lambda cr: scaled(cr, x, y, s.at(a), lambda c2: coin(c2, x, y, r, '₫', '#F4A23C')))

def sewing(cr, x, y, k, t):
    """sewing machine on its table; needle moves"""
    box(cr, x-150*k, y, 300*k, 34*k, '#8A5A3A', 6, 6)
    for d in (-120, 100): box(cr, x+d*k, y+30*k, 20*k, 130*k, '#5A3420', 3, 5)
    box(cr, x-90*k, y-50*k, 200*k, 50*k, '#D8DCE8', 14, 6); box(cr, x+60*k, y-140*k, 60*k, 100*k, '#D8DCE8', 14, 6)
    box(cr, x-100*k, y-160*k, 220*k, 52*k, '#D8DCE8', 18, 6)
    line(cr, [(x-72*k, y-112*k), (x-72*k, y-66*k+math.sin(t*22)*14*k)], INK, 7*k)

def jacket(cr, x, y, w, c='#C8503A'):
    poly(cr, [(x-w*.22, y-w*.5), (x+w*.22, y-w*.5), (x+w*.5, y-w*.3), (x+w*.44, y+w*.22), (x+w*.28, y+w*.2), (x+w*.28, y+w*.5), (x-w*.28, y+w*.5), (x-w*.28, y+w*.2), (x-w*.44, y+w*.22), (x-w*.5, y-w*.3)], c, 7)
    line(cr, [(x, y-w*.42), (x, y+w*.48)], '#2A1A1A', 6); poly(cr, [(x-w*.2, y-w*.5), (x, y-w*.3), (x+w*.2, y-w*.5)], '#8A2A20', 5)

def container(cr, x, y, w, c='#2F6AA8', label=''):
    box(cr, x-w/2, y-w*.42, w, w*.42, c, 8, 7)
    for k in range(1, 9): line(cr, [(x-w/2+k*w/9, y-w*.38), (x-w/2+k*w/9, y-w*.04)], '#1C2438', 5, .45)
    if label: text(cr, label, x, y-w*.16, w*.13, '#FFFFFF', maxw=w-20)

def roll(cr, x, y, w, c='#6AA8C8'):
    box(cr, x-w/2, y-w*.25, w, w*.5, c, 26, 6); ell(cr, x+w/2-14, y, w*.11, w*.25, '#FFF4EC', 6); ell(cr, x+w/2-14, y, w*.04, w*.09, c, 4)

def workshop(s, people=True, blur=True, night=False):
    cr = s.cr; room(s, 'night' if night else 'office'); window(cr, 90, 270, 380, 400, night); shelf(cr, 640, 560, 380, 2)
    for k in range(5): roll(cr, 700+k % 3*110, 530-(k//3)*90, 110, ('#6AA8C8', '#C86A5A', '#E0B060')[k % 3])
    if blur: soften(s, 3)
    if people:
        for i, (who, x) in enumerate(((SEW1, 170), (SEW2, 910))):
            act(s, who, x, 1190, 62, 'calm', 'hold', seed=i*.6, shadow=False)
            obj(s, lambda c, x=x: sewing(c, x, 1140, .8, s.t+x), .2)

def warn(cr, x, y, w):
    poly(cr, [(x, y-w*.6), (x+w*.6, y+w*.45), (x-w*.6, y+w*.45)], '#FFCE3C', 9); text(cr, '!', x, y+w*.32, w*.7, '#8A1A10')

def dxy_line(s, vals, k, y=420, h=460, c='#FFD97A', lo=90, hi=112):
    obj(s, lambda cr: line_chart(cr, 90, y, 900, h, vals, k, c, lo, hi))

D25 = [108.5, 107.8, 104.2, 99.5, 99.8, 97.3, 98.6, 97.9, 97.6, 98.9, 99.6, 98.3]
D26 = [98.3, 95.6, 97.4, 100.2, 99.0, 100.8, 101.5, 100.9, 102.6, 103.4, 104.9, 106.3]

# ---------------------------------------------------------------- 1-16: chị Mai
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); workshop(s)
    mai(s, 540, F+40, 170, 'glad', 'wave' if s.u > .45 else 'hang', walk=(1250, 0, .35))
    head(s, 'XƯỞNG MAY CHỊ MAI', .25, 380, 56, '#C8202C'); lab(s, 540, 500, 'Bình Dương', .55, 44)

@shot(2)
def _(s):
    s.cam(1.35, 1.48, 540, 930); workshop(s, False)
    mai(s, 540, F, 180, 'happy', 'explain')
    lab(s, 540, 620, 'nhân vật giả định', .1)

@shot(3, sfx='pop@.2 pop@.55 click@.8')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    obj(s, lambda c: (scaled(c, 230, 600, s.at(.05), lambda c2: card(c2, 230, 600, 340, 380)), jacket(c, 230, 610, 250)))
    lab(s, 230, 870, 'áo khoác', .2)
    x = mix(760, 830, s.u) if s.u < .75 else mix(830, 1500, s.ramp(.75, 1))
    obj(s, lambda c: container(c, x, 900, 420, '#2F6AA8', 'ĐI MỸ'))
    lab(s, 760, 520, 'đơn từ nhãn hàng Mỹ', .45, 36)
    mai(s, 430, F+80, 135, 'glad', 'point_r')

@shot(4, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    for k in range(5):
        v = (s.u*1.2+k/5) % 1; obj(s, lambda c, v=v: note(c, mix(1150, 560, v), 700-math.sin(v*math.pi)*260, 220, '#7FBF8A', '$', v-.5), .2)
    head(s, 'khách trả bằng ĐÔ LA', .15, 320, 56)
    mai(s, 360, F+60, 150, 'happy', 'take', yaw=25)

@shot(5, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'wine')
    for k, (t_, a) in enumerate((('lương công nhân', .25), ('tiền điện', .45), ('thuê xưởng', .65))):
        x = 220+k*320
        def d(c, x=x, k=k):
            card(c, x, 640, 290, 330)
            if k == 0:
                for dx in (-60, 60): ell(c, x+dx, 590, 40, 40, '#F6CBA4'); box(c, x+dx-48, 632, 96, 100, '#C8705A' if dx < 0 else '#6A6AA8', 30, 6)
            elif k == 1: poly(c, [(x+20, 510), (x-50, 650), (x-5, 650), (x-30, 750), (x+60, 600), (x+10, 600)], '#FFCE3C', 7)
            else: house(c, x, 720, 170)
        obj(s, lambda c, d=d, x=x, a=a: scaled(c, x, 640, s.at(a), d))
        lab(s, x, 850, t_, a, 32); vnd(s, x, 930, 42, a+.08)
    head(s, 'chi phí tính bằng ĐỒNG', .1, 340, 56, '#C8202C')
    ex(s, R=90, fy=F+140, pose='present')

@shot(6, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.08); workshop(s, False)
    for k in range(4): obj(s, lambda c, k=k: roll(c, 720+(k % 2)*180, 900-(k//2)*120, 190, '#6AA8C8' if k % 2 else '#C86A5A'))
    mai(s, 280, F, 150, 'think', 'point_r', yaw=20)
    lab(s, 540, 420, 'vải NHẬP từ nước ngoài', .1, 48); usd(s, 800, 620, 80, .5)

@shot(7, sfx='click@.3 thump@.7')
def _(s):
    s.cam(1.0, 1.1); workshop(s, False); cr = s.cr
    obj(s, lambda c: sewing(c, 750, 900, 1.6, s.t))
    mai(s, 270, F, 150, 'worry' if s.u > .6 else 'calm', 'think', yaw=25)
    lab(s, 750, 540, 'máy mới (mua năm ngoái)', .1, 36); tag(cr, 750, 420, 'TRẢ GÓP bằng ngoại tệ', '#C8202C', 40, k=s.at(.55))

@shot(8, sfx='ding@.2 fall@.6')
def _(s):
    s.cam(1.0, 1.1, 540, 850); office(s); cr = s.cr
    def scr(c, sx, sy, sw, sh):
        box(c, sx, sy, sw, 90, '#22407A', 0, 0); text(c, 'TIN SÁNG', 540, sy+64, 44, '#FFFFFF')
        text(c, 'Đô la mất giá mạnh', 540, sy+180, 46, '#A81E24', maxw=sw-40); line_chart(c, sx+20, sy+220, sw-40, sh-260, [6, 5.4, 5.6, 4.2, 3.6, 2.4, 1.8], s.ramp(.3, .8), '#E8502A', panel=False)
    obj(s, lambda c: phone(c, 540, 660, 560, 640, scr))
    mai(s, 540, F+150, 110, 'wow', 'phone', look=(0, -1))

@shot(9, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'plum')
    lab(s, 290, 520, 'TỐT?', .25, 90, '#1C7A44', 360); lab(s, 790, 520, 'XẤU?', .55, 90, '#C8202C', 360)
    obj(s, lambda c: (jacket(c, 290, 780, 220, '#3E9A6A'), sewing(c, 790, 780, 1.0, 0)))
    mai(s, 540, F+80, 135, 'think', 'shrug', look=(math.sin(s.t*3), -.6))

@shot(10, sfx='rise@.1 fall@.55')
def _(s):
    cr = S(s, 'stage')
    n = int(4+2*math.sin(s.u*5.5))
    for i in range(max(1, n)): obj(s, lambda c, i=i: container(c, 540, 1000-i*125, 280, ('#2F6AA8', '#C8503A', '#3F8A5A')[i % 3], 'ĐƠN HÀNG'), .2)
    qmark(cr, 850, 560, 220, s.at(.3))
    head(s, 'đơn hàng nhiều lên hay ít đi?', .05)
    mai(s, 170, F+90, 120, 'think', 'think')

@shot(11, sfx='click@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: scale(c, math.sin(s.t*2.2)*.14, lambda c2, x, y: (box(c2, x-70, y-110, 140, 110, '#8A90A8', 14, 7), text(c2, 'NỢ', x, y-36, 54, '#FFFFFF')), lambda c2, x, y: coin(c2, x, y-40, 70, '?'), 540, 460, 290))
    head(s, 'khoản vay nhẹ hơn hay nặng hơn?', .05, 300, 42)
    mai(s, 540, F+110, 112, 'worry', 'present')

@shot(12, sfx='ding@.3 pop@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'còn tùy...', .05, 300, 60, '#C8202C')
    lab(s, 540, 520, 'đô la mất giá SO VỚI CÁI GÌ?', .25, 44)
    lab(s, 540, 700, 'chị Mai đứng ở ĐÂU trong chuỗi?', .6, 42)
    usd(s, 220, 880, 80, .2); qmark(cr, 540, 960, 190, s.at(.3)); obj(s, lambda c: jacket(c, 850, 880, 170))
    ex(s, R=90, fy=F+145, pose='point_up', face='glad')

@shot(13, sfx='pop@.2')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 540, 620, 700, 500), text(c, 'câu hỏi tưởng đơn giản', 540, 470, 48, '#2A2A48', maxw=640)))
    qmark(cr, 540, 760, 260, s.at(.35), '#C8202C')
    ex(s, face='glad', pose='point_up')

@shot(14, sfx='thump@.2')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (globe(c, 700, 680, 200, s.t),))
    d = s.ramp(.15, .5)
    cr.save(); cr.translate(290, 540+d*220); cr.rotate(d*.7); obj(s, lambda c: coin(c, 0, 0, 140, '$')); cr.restore()
    head(s, 'đô la mất giá mạnh → Việt Nam?', .05, 300, 44, '#C8202C')
    mai(s, 540, F+100, 118, 'wow', 'cheek')

@shot(15, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: tv(c, 540, 620, 760, 'CHUYỆN CÓ THẬT', lambda c2: line_chart(c2, 180, 410, 720, 320, [3, 2.6, 2.2, 2.4, 2.9, 3.6, 4], s.ramp(.1, .9), '#FFD97A', panel=False)))
    head(s, 'không cần chỉ tưởng tượng', .05)
    ex(s, pose='point_up')

@shot(16, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'past')
    for k, y_ in enumerate(('2025', '2026')):
        obj(s, lambda c, k=k, y_=y_: scaled(c, 300+k*480, 620, s.at(.1+k*.3), lambda c2: calendar(c2, 300+k*480, 620, 380, 'NĂM', y_)))
    arrow(cr, (300, 920), (780, 920), '#FFD97A', 24, s.ramp(.4, .8))
    head(s, 'một thí nghiệm có thật', .05, 310, 56, '#C8202C')
    ex(s, face='glad', pose='present')

# ---------------------------------------------------------------- 17-31: DXY
def basket_coins(s, n, a0=0.):
    items = (('€', 'euro'), ('¥', 'yên'), ('£', 'bảng'), ('C$', 'đô Canada'), ('kr', 'krona'), ('Fr', 'franc'))
    obj(s, lambda c: poly(c, [(110, 760), (970, 760), (880, 990), (200, 990)], '#B8803E', 9))
    for i in range(n):
        x = 190+i*140; y = 690-(i % 2)*40
        obj(s, lambda c, x=x, y=y, i=i: scaled(c, x, y, s.at(a0+i*.1), lambda c2: coin(c2, x, y, 68, items[i][0], '#C8D8F0')), .2)
        tag(s.cr, x, 840+(i % 2)*70, items[i][1], '#1C2438', 28, k=s.at(a0+i*.1+.05))

@shot(17, sfx='ding@.55')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: doc(c, 540, 640, 440, 'BÁO', ('"Đô la mất giá"',)))
    tag(cr, 540, 950, '= chỉ số DXY', '#C8202C', 62, k=s.at(.65))
    ex(s, R=95, fy=F+145, pose='point_up')

@shot(18, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    basket_coins(s, 0); usd(s, 540, 480, 150)
    head(s, 'DXY: đô la so với một RỔ tiền lớn', .05, 260, 44)
    ex(s, R=90, fy=F+150, pose='point_up')

@shot(19, sfx='pop@.05 pop@.2 pop@.35 pop@.5 pop@.65 pop@.8')
def _(s):
    cr = S(s, 'stage')
    basket_coins(s, 6, .02); usd(s, 540, 440, 100)
    head(s, 'rổ của DXY', 0, 260, 46)
    ex(s, R=90, fy=F+150, pose='present')

@shot(20, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine')
    usd(s, 290, 640, 150); vnd(s, 790, 640, 150, .15)
    cross_mark(cr, 540, 640, 90, s.at(.5))
    red(s, 'DXY KHÔNG đo đô la với đồng Việt Nam', .6, 900, 38)
    mai(s, 540, F+110, 112, 'wow', 'stop')

@shot(21, sfx='pop@.2 pop@.4')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 620, 420, 380, 'đô la vs rổ lớn', 'DXY', 110, .1)
    panel(s, 790, 620, 420, 380, 'đô la vs đồng', 'USD/VND', 80, .35)
    text(cr, '≠', 540, 660, 140, '#FFD97A')
    head(s, 'hai chuyện rất khác nhau', .5, 320, 50, '#C8202C')
    ex(s, pose='shrug')

@shot(22, sfx='fall@.2 thump@.75')
def _(s):
    cr = S(s, 'night')
    dxy_line(s, D25, s.ramp(.05, .65), c='#FF8A6A')
    head(s, 'DXY năm 2025 (vẽ minh họa)', .02, 320, 40)
    red(s, 'giảm khoảng 9% · mạnh nhất từ 2017', .55, 960, 40)
    ex(s, pose='point_up', face='serious')

@shot(23, sfx='fall@.2')
def _(s):
    cr = S(s, 'wine')
    dxy_line(s, D25[:7], s.ramp(.05, .6), c='#FF8A6A')
    head(s, 'NỬA ĐẦU 2025', .05, 320, 50)
    red(s, 'hàng tệ nhất trong hơn 50 năm', .5, 960, 44)
    mai(s, 540, F+100, 118, 'wow', 'cheek', look=(0, -1))

@shot(24, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NƯỚC MỸ'); cr = s.cr
    obj(s, lambda c: (container(c, 540, 850, 520, '#8A2A30', 'THUẾ QUAN'),))
    cr.save(); cr.translate(540, 560); cr.rotate(-.3+.3*s.ramp(.4, .55)); obj(s, lambda c: (box(c, -90, -70+120*s.ramp(.4, .55), 180, 80, '#5A3420', 14, 7), box(c, -20, -170+120*s.ramp(.4, .55), 40, 110, '#8A5A3A', 8, 6))); cr.restore()
    head(s, 'lý do 1: chính sách thuế quan', .05, 270, 40)
    ex(s, pose='point_up')

@shot(25, sfx='fall@.15 pop@.65')
def _(s):
    cr = S(s, 'plum')
    panel(s, 290, 610, 420, 380, 'lãi suất Fed', '↓ ?', 130, .05)
    panel(s, 790, 610, 420, 380, 'chính sách Mỹ', 'lo ngại', 90, .55)
    head(s, 'thêm hai lý do', 0, 320, 48)
    ex(s, face='doubt', pose='shrug')

@shot(26, sfx='rise@.35')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: calendar(c, 540, 520, 340, 'NĂM', '2026'))
    a = math.pi*s.ramp(.3, .75)
    cr.save(); cr.translate(540, 880); cr.rotate(math.pi-a); arrow(cr, (-160, 0), (160, 0), '#FFD97A', 40); cr.restore()
    red(s, 'câu chuyện ĐẢO CHIỀU', .55, 1040, 46)
    mai(s, 170, F+100, 112, 'wow', 'hang', look=(.6, -.7))

@shot(27, sfx='rise@.15 ding@.7')
def _(s):
    cr = S(s, 'green')
    dxy_line(s, D26, s.ramp(.05, .7), c='#8FE8B0')
    head(s, 'Fed tăng lãi suất · 2026 (minh họa)', .02, 320, 40)
    red(s, 'DXY +≈8% · cao nhất ≈21 tháng', .55, 960, 44)
    ex(s, pose='point_up', face='glad')

@shot(28, sfx='ding@.4')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: line_chart(c, 90, 420, 900, 440, [25.19, 25.22, 25.26, 25.31, 25.4, 25.47, 25.55, 25.64, 25.72], s.u, '#FFD97A', lo=23, hi=28))
    head(s, 'đô la so với ĐỒNG: nhích rất ít', .05, 320, 44)
    mai(s, 540, F+100, 118, 'happy', 'point_up', say=False)

@shot(29, sfx='click@.4 ding@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    panel(s, 540, 740, 640, 340, 'tỷ giá trung tâm 2026', '+≈2%', 150, .25)
    act(s, OFFICIAL, 540, F+130, 108, 'calm', 'present', say=True)

@shot(30, sfx='pop@.2 pop@.45')
def _(s):
    cr = S(s, 'stage')
    base = 960
    obj(s, lambda c: (bar(c, 320, base, 260, 540, '#3A8AD0', 'DXY', '+≈8%', s.ramp(.05, .3)), bar(c, 760, base, 260, 135, '#C8922A', 'đô la / đồng', '+≈2%', s.ramp(.2, .45))))
    head(s, 'hai con số, một câu chuyện', .5, 280, 46, '#C8202C')
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(31, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    x = 540+math.sin(s.t*2)*40
    usd(s, 250, 620, 130); vnd(s, 830+math.sin(s.t*2-1.2)*18, 640, 130)
    line(cr, [(390, 620), (690, 640)], '#FFD97A', 14, 1, [30, 24])
    red(s, 'không đi theo đô la một cách máy móc', .35, 880, 40)
    mai(s, 540, F+110, 115, 'calm', 'explain')

# ---------------------------------------------------------------- 32-45: the managed rate
def band(s, k=1., dot=None, nums=False):
    """the trading corridor around the central rate"""
    cr = s.cr
    obj(s, lambda c: card(c, 540, 650, 900, 520, '#16183A'), .2)
    hi, mid, lo = 500, 650, 800
    cr.rectangle(130, mid-(mid-hi)*k, 820, (lo-hi)*k); col(cr, '#3FBF5A', .22); cr.fill()
    for y, c_ in ((hi, '#FF6A5A'), (lo, '#FF6A5A')): line(cr, [(130, mid+(y-mid)*k), (950, mid+(y-mid)*k)], c_, 10)
    line(cr, [(130, mid), (950, mid)], '#FFD97A', 10, 1, [26, 18])
    if nums:
        text(cr, 'trần ≈27.000', 300, hi-22, 40, '#FFB0A0'); text(cr, 'sàn ≈24.400', 300, lo+56, 40, '#FFB0A0'); text(cr, 'trung tâm 25.719', 330, mid-22, 40, '#FFD97A')
    if dot is not None:
        y = dot; ell(cr, 750, y, 30, 30, '#FFFFFF', 7)

@shot(32, sfx='pop@.4')
def _(s):
    cr = S(s, 'stage')
    sea(cr, s.t, 830, amp=42)
    obj(s, lambda c: (boat(c, 270, 800+math.sin(s.t*3)*45, 260), coin(c, 270, 610+math.sin(s.t*3)*45, 60, '€')))
    obj(s, lambda c: (box(c, 690, 720, 260, 200, '#8A90A8', 14, 8), coin(c, 820, 640, 70, '₫'), line(c, [(820, 710), (820, 725)], INK, 12)))
    head(s, 'Việt Nam KHÔNG thả nổi hoàn toàn', .1, 320, 42, '#C8202C')
    lab(s, 270, 420, 'euro, đô Úc: nổi theo sóng', .3, 32)
    ex(s, R=90, fy=F+145, pose='point_up')

@shot(33, sfx='click@.5 ding@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    obj(s, lambda c: (box(c, 190, 560, 700, 340, '#141020', 24, 10), text(c, 'TỶ GIÁ TRUNG TÂM', 540, 650, 52, '#FFD97A'), text(c, 'công bố mỗi ngày', 540, 730, 40, '#C8D8F0'), text(c, '25.7··', 540, 850, 100, '#FFFFFF')))
    act(s, OFFICIAL, 540, F+130, 108, 'calm', 'point_up', say=True)

@shot(34, sfx='thump@.3 thump@.55')
def _(s):
    cr = S(s, 'night')
    band(s, s.ramp(.1, .6))
    head(s, 'biên độ cộng trừ 5%', .2, 300, 52, '#C8202C')
    tag(cr, 790, 470, '+5%', '#8A2A30', 40, k=s.at(.4)); tag(cr, 790, 870, '−5%', '#8A2A30', 40, k=s.at(.55))
    ex(s, R=92, fy=F+145, pose='present')

@shot(35, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: calendar(c, 290, 640, 360, 'THÁNG 12/2026', '23'))
    panel(s, 760, 640, 440, 360, 'trung tâm (đồng)', '25.719', 120, .45)
    act(s, OFFICIAL, 540, F+100, 118, 'calm', 'explain', say=True)

@shot(36, sfx='pop@.35 pop@.65')
def _(s):
    cr = S(s, 'night')
    band(s, 1., nums=True)
    head(s, 'được mua bán trong khoảng này', .05, 300, 46)
    mai(s, 540, F+100, 115, 'calm', 'point_up', look=(0, -1))

@shot(37, sfx='pop@.3')
def _(s):
    cr = S(s, 'night')
    band(s, 1., dot=648+math.sin(s.t*3)*14, nums=True)
    head(s, 'giá thực tế nằm gọn bên trong', .05, 300, 46)
    tag(cr, 750, 730, 'giá ngân hàng', '#1C7A44', 34, k=s.at(.3))
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(38, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: basket(c, 540, 850, 700, 0))
    for i, sym in enumerate(('$', '€', '¥', '£', 'Fr')):
        x = 280+i*130; usd_ = sym
        obj(s, lambda c, x=x, i=i, sym=sym: scaled(c, x, 700-(i % 2)*60, s.at(.2+i*.1), lambda c2: coin(c2, x, 700-(i % 2)*60, 66, sym, '#C8D8F0')), .2)
    head(s, 'tham chiếu cả một rổ tiền tệ', .05)
    ex(s, R=92, fy=F+145, pose='present')

@shot(39, sfx='rise@.1 fall@.5')
def _(s):
    cr = S(s, 'stage')
    big = [3+math.sin(i*1.3)*1.6 for i in range(12)]; small = [3+math.sin(i*1.3)*.35 for i in range(12)]
    obj(s, lambda c: line_chart(c, 90, 370, 900, 280, big, s.ramp(.05, .7), '#FF8A6A', lo=1, hi=5))
    obj(s, lambda c: line_chart(c, 90, 690, 900, 280, small, s.ramp(.2, .85), '#8FE8B0', lo=1, hi=5))
    text(cr, 'đồng tiền thả nổi', 540, 430, 38, '#FFFFFF'); text(cr, 'đồng Việt Nam', 540, 750, 38, '#FFFFFF')
    head(s, 'đô la biến động mạnh (minh họa)', .02, 260, 40)
    mai(s, 540, F+130, 100, 'happy', 'present')

@shot(40, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'plum')
    x, y = 540, 640; k = abs(math.cos(s.t*2.4))
    cr.save(); cr.translate(x, y); cr.scale(max(.08, k), 1); obj(s, lambda c: coin(c, 0, 0, 240, '+' if math.cos(s.t*2.4) > 0 else '−')); cr.restore()
    head(s, 'hệ quả có HAI MẶT', .1, 320, 56, '#C8202C')
    ex(s, face='glad', pose='present')

@shot(41, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    obj(s, lambda c: calendar(c, 540, 620, 320, 'KẾ HOẠCH', '12T'))
    mai(s, 250, F, 145, 'happy', 'point_r', yaw=20)
    act(s, OLDMAN, 830, F, 145, 'happy', 'heart', yaw=-20, seed=1)
    head(s, 'mặt tốt: ít cú sốc, dễ lập kế hoạch', .1, 320, 42, '#1C7A44')

@shot(42, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine')
    sq = s.ramp(.2, .6)
    obj(s, lambda c: (ell(c, 540, 700, 130+sq*40, 130-sq*50, '#F4A23C', 9), text(c, '₫', 540, 730, 100, '#8A5A08')))
    cr.save(); cr.translate(540, mix(330, 520, sq)); obj(s, lambda c: (box(c, -170, -60, 340, 110, '#54506A', 14, 8), text(c, 'CÚ SỐC', 0, 14, 54, '#FFFFFF'))); cr.restore()
    head(s, 'mặt trái: đồng không tự hấp thụ cú sốc', .5, 940, 38, '#C8202C')
    mai(s, 540, F+110, 112, 'worry', 'think')

@shot(43, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    line(cr, [(540, 380), (540, 520)], '#FFD97A', 20)
    for k, (t_, fn) in enumerate((('dự trữ ngoại hối', lambda c, x: safe(c, x, 800, 230, 1)), ('lãi suất', lambda c, x: coin(c, x, 690, 100, '%')), ('thương mại', lambda c, x: container(c, x, 760, 260)))):
        x = 200+k*340
        arrow(cr, (540, 500), (x, 570), '#FFD97A', 14, s.ramp(.15+k*.2, .35+k*.2))
        obj(s, lambda c, x=x, fn=fn, k=k: scaled(c, x, 690, s.at(.25+k*.2), lambda c2: fn(c2, x)))
        lab(s, x, 870, t_, .3+k*.2, 30)
    head(s, 'áp lực dồn sang kênh khác', .02, 320, 46)
    ex(s, R=92, fy=F+145, pose='present')

@shot(44, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.15, 540, 1000); stage(s, 'plum'); cr = s.cr
    for k in range(4):
        y = 420+k*130; on = int(s.u*6) % 4 == k
        obj(s, lambda c, y=y, k=k, on=on: (box(c, 250, y, 580, 100, '#C8202C' if on else '#1C2438', 40, 7), text(c, f'kênh {k+1}', 540, y+68, 52, '#FFFFFF')), .2)
    head(s, 'đi qua từng kênh', .05, 300, 48)
    ex(s, R=95, fy=F+145, pose='point_up', face='glad')

@shot(45, sfx='pop@.3 ding@.6')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    x = mix(-300, 700, s.ramp(.05, .5)); obj(s, lambda c: container(c, x, 900, 520, '#C8503A', 'XUẤT KHẨU'))
    head(s, 'kênh 1: XUẤT KHẨU', .1, 420, 60, '#C8202C')
    mai(s, 800, F+60, 140, 'glad', 'point_l', yaw=-20)

# ---------------------------------------------------------------- 46-69: exports
@shot(46, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (globe(c, 540, 650, 260, s.t),))
    tag(cr, 540, 960, 'Mỹ: thị trường xuất khẩu LỚN NHẤT', '#C8202C', 42, k=s.at(.3))
    ex(s, R=90, fy=F+145, pose='point_up')

@shot(47, sfx='rise@.2 ding@.75')
def _(s):
    cr = S(s, 'green')
    for i, h in enumerate((200, 250, 290, 360, 470)):
        obj(s, lambda c, i=i, h=h: bar(c, 180+i*180, 940, 130, h, '#FFCE3C' if i == 4 else '#8A90A8', str(2021+i), '', s.ramp(.05+i*.1, .25+i*.1)), .2)
    tag(cr, 540, 330, '2025: xuất sang Mỹ KỶ LỤC', '#C8202C', 46, k=s.at(.65))
    text(cr, '(cột vẽ minh họa)', 540, 1060, 32, '#FFFFFF')
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(48, sfx='coins@.3 pop@.65')
def _(s):
    cr = S(s, 'stage')
    panel(s, 540, 450, 640, 280, 'ước tính, năm 2025', '≈150 tỷ $', 110, .05)
    cx, cy = 540, 820; f = s.ramp(.4, .75)
    obj(s, lambda c: ell(c, cx, cy, 190, 190, '#8A90A8', 8))
    cr.new_sub_path(); cr.move_to(cx, cy); cr.arc(cx, cy, 190, -math.pi/2, -math.pi/2+math.tau*f/3); cr.close_path(); col(cr, '#FFCE3C'); cr.fill_preserve(); col(cr, INK); cr.set_line_width(7); cr.stroke()
    lab(s, 860, 700, '≈1/3 tổng xuất khẩu', .65, 34, '#C8202C')
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(49, sfx='ding@.5')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: scale(c, .3*s.ramp(.1, .5), lambda c2, x, y: container(c2, x, y, 150, '#8A2A30', 'MUA'), lambda c2, x, y: [container(c2, x, y-i*66, 160, '#C8503A', 'BÁN') for i in range(3)], 540, 450, 290))
    head(s, '11 tháng 2025 (Bloomberg)', .05, 280, 40)
    red(s, 'thặng dư với Mỹ ≈120 tỷ đô la', .45, 1060, 44)
    mai(s, 160, F+160, 95, 'wow', 'point_up')

@shot(50, sfx='pop@.3')
def _(s):
    cr = S(s, 'past')
    obj(s, lambda c: (jacket(c, 290, 680, 280), card(c, 790, 680, 340, 300, '#16183A')))
    text(cr, 'CHIP', 790, 710, 80, '#8FE8B0')
    for k in range(5):
        for y in (515, 845): line(cr, [(660+k*65, y), (660+k*65, y+(-30 if y < 700 else 30))], '#FFD97A', 12)
    arrow(cr, (470, 680), (590, 680), '#FFD97A', 22, s.ramp(.3, .6))
    head(s, 'cơ cấu đã khác xưa', .05, 320, 50)
    ex(s, pose='present')

@shot(51, sfx='click@.3')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    obj(s, lambda c: doc(c, 540, 700, 470, 'SỐ LIỆU BEA (Mỹ)', ('hàng hóa nhập từ Việt Nam', 'theo nhóm sản phẩm')))
    ex(s, 870, F+100, 115, 'calm', 'point_l')

@shot(52, sfx='ding@.6')
def _(s):
    cr = S(s, 'night')
    cx, cy = 540, 660; f = s.ramp(.2, .7)*.47
    obj(s, lambda c: ell(c, cx, cy, 260, 260, '#8A90A8', 9))
    cr.new_sub_path(); cr.move_to(cx, cy); cr.arc(cx, cy, 260, -math.pi/2, -math.pi/2+math.tau*f); cr.close_path(); col(cr, '#3FBF5A'); cr.fill_preserve(); col(cr, INK); cr.set_line_width(8); cr.stroke()
    head(s, 'máy tính, điện tử, công nghệ cao', .05, 310, 42)
    red(s, 'gần MỘT NỬA (2025)', .55, 1010, 48)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(53, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    s.cam(1.0, 1.1); workshop(s, False); cr = s.cr
    obj(s, lambda c: (scaled(c, 220, 640, s.at(.05), lambda c2: jacket(c2, 220, 640, 220)),
                      scaled(c, 540, 660, s.at(.2), lambda c2: poly(c2, [(420, 700), (430, 600), (530, 600), (580, 650), (670, 670), (670, 720), (420, 720)], '#E0B060', 8)),
                      scaled(c, 870, 640, s.at(.35), lambda c2: (box(c2, 790, 590, 170, 40, '#8A5A3A', 6, 6), box(c2, 790, 500, 30, 220, '#8A5A3A', 6, 6), box(c2, 930, 620, 30, 100, '#8A5A3A', 6, 6)))))
    for x, t_ in ((220, 'dệt may'), (540, 'giày dép'), (870, 'đồ gỗ')): lab(s, x, 830, t_, .1, 34)
    head(s, 'vẫn quan trọng, nhưng không phải tất cả', .55, 340, 40)
    mai(s, 540, F+110, 112, 'happy', 'present')

@shot(54, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    usd(s, 540, 650+math.sin(s.t*2)*30, 190); arrow(cr, (800, 500), (800, 800), '#FF6A5A', 32, s.ramp(.1, .4))
    qmark(cr, 260, 640, 240, s.at(.4))
    head(s, 'đô la yếu đi thì sao?', .02, 300, 54, '#C8202C')
    mai(s, 540, F+100, 118, 'think', 'think', look=(0, -1))

@shot(55, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'green')
    for k in range(2):
        y = 640-k*180
        obj(s, lambda c, y=y, k=k: scaled(c, 540, y+80, s.at(.15+k*.3), lambda c2: (box(c2, 240, y, 600, 160, ('#3A8AD0', '#C8922A')[k], 30, 8), text(c2, f'lớp {k+1}', 540, y+108, 72, '#FFFFFF'))))
    head(s, 'hãy xem hai lớp', 0, 320, 50)
    ex(s, face='glad', pose='point_up')

@shot(56, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='KỆ HÀNG QUỐC TẾ'); cr = s.cr
    for k, (p, c_) in enumerate((('10 $', '#C8503A'), ('10 $', '#3F8A5A'), ('12 $', '#8A6AA8'))):
        x = 220+k*320; obj(s, lambda c, x=x, c_=c_: (card(c, x, 660, 280, 340), jacket(c, x, 640, 200, c_))); lab(s, x, 870, p, .2+k*.12, 44, '#C8202C' if k < 2 else '#2F6AA8')
    head(s, 'lớp 1: cạnh tranh về GIÁ', .05, 440, 46)
    mai(s, 540, F+110, 112, 'think', 'think')

def neighbours(s, third=False):
    usd(s, 540, 560, 120)
    vnd(s, 250, 760, 100, .1)
    obj(s, lambda c: coin(c, 830, 760, 100, 'X$', '#C8D8F0'))
    line(s.cr, [(330, 700), (450, 620)], '#FFD97A', 16); line(s.cr, [(750, 700), (630, 620)], '#FFD97A', 16)

@shot(57, sfx='click@.4')
def _(s):
    cr = S(s, 'wine')
    neighbours(s)
    lab(s, 250, 920, 'đồng Việt Nam', .2); lab(s, 830, 920, 'nước cũng neo đô', .5, 34)
    head(s, 'đồng vẫn gần như NEO đô la', .05, 310, 46)
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(58, sfx='ding@.4')
def _(s):
    cr = S(s, 'wine')
    d = math.sin(s.t*2)*10+90*s.ramp(.05, .5)
    obj(s, lambda c: (coin(c, 540, 500+d, 110, '$'), coin(c, 290, 660+d, 100, '₫', '#F4A23C'), coin(c, 790, 660+d, 100, 'X$', '#C8D8F0')))
    line(cr, [(370, 610+d), (450, 540+d)], '#FFD97A', 16); line(cr, [(710, 610+d), (630, 540+d)], '#FFD97A', 16)
    head(s, 'cùng xuống → giá so với nhau không đổi', .35, 310, 38)
    mai(s, 540, F+110, 112, 'calm', 'shrug')

@shot(59, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    a = s.ramp(.1, .6)
    panel(s, 290, 540, 420, 260, 'khu vực euro', '€ ↑', 100, .05)
    panel(s, 790, 540, 420, 260, 'đồng Việt Nam', '₫ ↓', 100, .2)
    obj(s, lambda c: jacket(c, 540, 830, 240))
    red(s, 'hàng Việt RẺ TƯƠNG ĐỐI', .65, 1030, 46)
    ex(s, R=85, fy=F+150, pose='present')

@shot(60, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    x = mix(150, 800, s.ramp(.05, .7)); obj(s, lambda c: container(c, x, 900, 340, '#C8503A', 'ĐI CHÂU ÂU'))
    head(s, 'có thể có lợi cho xuất sang châu Âu', .15, 420, 40, '#1C7A44')
    mai(s, 250, F+60, 140, 'happy', 'cheer' if s.u > .6 else 'point_r')

@shot(61, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='BÀN ĐÀM PHÁN'); cr = s.cr
    act(s, OFFICIAL, 270, F-80, 135, 'serious', 'explain', yaw=25, say=True)
    act(s, BOSS, 810, F-80, 135, 'serious', 'cross', yaw=-25, seed=1)
    desk(cr, 1200, '#3A2418')
    head(s, 'lớp 2: thái độ CHÍNH TRỊ', .1, 600, 48, '#C8202C')

@shot(62, sfx='rise@.2')
def _(s):
    cr = S(s, 'wine')
    for i in range(int(1+7*s.ramp(.1, .8))): obj(s, lambda c, i=i: container(c, 540, 1040-i*84, 200, '#C8503A' if i % 2 else '#D8884A'), .15)
    head(s, 'thặng dư rất lớn với Mỹ', .05, 300, 50)
    mai(s, 190, F+100, 112, 'wow', 'point_up', look=(.5, -.8))
    ex(s, 900, F+110, 100, 'serious', 'point_l')

@shot(63, sfx='thump@.3 thump@.6')
def _(s):
    cr = S(s, 'night', rgb=(1, .5, .4))
    obj(s, lambda c: (ell(c, 540, 660, 260, 260, '#FFF4EC', 10), ell(c, 540, 660, 180, 180, '#E8303A', 8), ell(c, 540, 660, 95, 95, '#FFF4EC', 8), ell(c, 540, 660, 40, 40, '#E8303A', 6)))
    arrow(cr, (1000, 300), (560, 645), '#FFD97A', 22, s.ramp(.15, .45))
    lab(s, 290, 970, 'biện pháp thương mại', .4, 34); lab(s, 790, 970, 'đàm phán tỷ giá', .65, 34)
    head(s, 'dễ trở thành mục tiêu', .05, 300, 50, '#C8202C')
    mai(s, 540, F+120, 105, 'worry', 'cheek')

@shot(64, sfx='click@.5')
def _(s):
    cr = S(s, 'plum')
    k = math.sin(s.t*2.5)
    usd(s, 290, 640-k*90, 110); obj(s, lambda c: (container(c, 790, 720, 340, '#C8503A', 'THẶNG DƯ'), warn(c, 790, 470, 130)))
    lab(s, 290, 920, 'mạnh hay yếu cũng vậy', .1, 34); lab(s, 790, 920, 'rủi ro chính sách còn đó', .55, 34, '#C8202C')
    ex(s, R=92, fy=F+145, pose='shrug')

@shot(65, sfx='rise@.4')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: calendar(c, 260, 600, 320, 'NĂM', '2026'))
    usd(s, 750, mix(850, 500, s.ramp(.2, .7)), 130); arrow(cr, (930, 850), (930, 480), '#8FE8B0', 34, s.ramp(.3, .7))
    red(s, 'đô la MẠNH LÊN ≈8%', .55, 970, 48)
    mai(s, 540, F+120, 108, 'wow', 'hang')

@shot(66, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (bar(c, 320, 960, 260, 520, '#3A8AD0', 'đô la (DXY)', '+≈8%'), bar(c, 760, 960, 260, 130, '#C8922A', 'đô la / đồng', '≈2%', s.ramp(.2, .5))))
    head(s, 'đồng chỉ yếu đi ≈2% so với đô', .05, 280, 44)
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(67, sfx='click@.2 click@.4 ding@.7')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: card(c, 540, 640, 860, 560, '#24443A'))
    for k, (ln, at, c_, sz) in enumerate((('đô la: +≈8% so với rổ', .05, '#FFFFFF', 58), ('đồng: −≈2% so với đô', .3, '#FFFFFF', 58), ('đồng so với rổ: +≈6%', .6, '#FFD97A', 70))):
        if s.u > at: text(cr, ln, 540, 490+k*160, sz, c_, maxw=800)
    mai(s, 540, F+120, 105, 'think' if s.u < .6 else 'wow', 'think')

@shot(68)
def _(s):
    s.cam(1.0, 1.1); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 660, 480, 'PHÉP TÍNH', ('đồng mạnh lên ≈6%', 'so với rổ DXY'), 'ƯỚC LƯỢNG', s.ramp(.2, .35)))
    head(s, 'không phải số liệu chính thức', .4, 1010, 42, '#C8202C')
    ex(s, R=85, fy=F+150, pose='stop', face='serious')

@shot(69, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage')
    a = s.ramp(.25, .7)
    obj(s, lambda c: (card(c, 540, 660, 420, 440), jacket(c, 540, 660, 300)))
    tag(cr, 540, 940, f'giá: {10+a*.6:.1f} (minh họa)'.replace('.', ','), '#C8202C', 48)
    arrow(cr, (860, 800), (860, 520), '#FF6A5A', 30, a)
    head(s, 'hàng Việt có thể đắt hơn một chút', .05, 310, 42)
    mai(s, 180, F+100, 115, 'worry', 'think')

import ep34b
