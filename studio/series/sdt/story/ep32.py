"""ep32 'Ai quyết định giá vàng thế giới?'. Layout rule: information above y=1000, narrator small at the bottom."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500
HANH = person(WOMAN, top='#B8383A', hair='#2A1C1E', blush=True)
TRADER = person(SON, top='#3E5A8A')

def obj(s, fn, sh=.34): lit(s, fn, sh)
def hanh(s, x=540, fy=F, R=170, face='calm', pose='hang', **kw): act(s, HANH, x, fy, R, face, pose, **kw)
def ex(s, x=540, fy=F+100, R=122, face='calm', pose='explain', **kw): kw.setdefault('say', True); act(s, EXPERT, x, fy, R, face, pose, **kw)
def S(s, kind='stage', z=(1.0, 1.1), f=(540, 960), **kw): s.cam(z[0], z[1], *f); stage(s, kind, **kw); return s.cr
def head_tag(cr, s_, k, c='#C8202C', y=290, size=50): tag(cr, 540, y, s_, c, size, k=k)

def board(s, move=0., y=330, rows=(('', 'MUA', 'BÁN'), ('vàng miếng', 1, 2), ('vàng nhẫn', 3, 4))):
    """Hanh's electronic price board; red digits flicker as dot-matrix blocks (no real prices shown)"""
    cr = s.cr
    obj(s, lambda c: box(c, 90, y, 900, 370, '#141020', 24, 10))
    text(cr, 'GIÁ VÀNG HÔM NAY', 540, y+70, 50, '#FFD97A')
    for i, (lab, a, b) in enumerate(rows):
        yy = y+145+i*95
        text(cr, lab, 130, yy, 44, '#E8EEFF', anchor=0)
        for x, v in ((600, a), (850, b)):
            if i == 0: text(cr, v, x, yy, 46, '#8FE8B0'); continue
            for d in range(6):
                on = int(s.t*(1+move*7)+v*5+d*3) % 5 if move else 1
                box(cr, x-105+d*36+(12 if d > 2 else 0), yy-36, 26, 42, '#FF5A4A', 6, 0, .45+.13*on)

def shop(s, counter=True):
    goldshop(s, sign='TIỆM VÀNG HẠNH')
    if counter: glass_counter(s.cr, 1200)

def bank_box(cr, x, y, w=250, label='NGÂN HÀNG'):
    poly(cr, [(x-w/2, y-w*.28), (x, y-w*.55), (x+w/2, y-w*.28)], '#D8D4E0', 7)
    for k in range(4): box(cr, x-w*.4+k*w*.245, y-w*.27, w*.09, w*.45, '#E8E4EE', 6, 5)
    box(cr, x-w/2, y+w*.18, w, w*.16, '#C8C4D0', 6, 6); text(cr, label, x, y+w*.3, w*.1, '#2A2A48', maxw=w-16)

def trend(s, vals, k, y=420, h=520, c='#FFD97A', lo=None, hi=None, marks=()):
    obj(s, lambda cr: line_chart(cr, 90, y, 900, h, vals, k, c, lo, hi, marks))

W26 = [4300, 4900, 5600, 5100, 4700, 4400, 4500, 4100, 3900, 3600]

# ---------------------------------------------------------------- part 1
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); street(s); cr = s.cr
    obj(s, lambda c: (box(c, 140, 700, 800, 130, '#A81E24', 20, 9), text(c, 'TIỆM VÀNG HẠNH', 540, 792, 72, '#FFD97A')))
    hanh(s, 540, F+40, 185, 'glad', 'wave' if s.u > .4 else 'hang', walk=(1250, 0, .35))
    tag(cr, 540, 420, 'HÀ NỘI', '#1C2438', 60, k=s.at(.5))

@shot(2)
def _(s):
    s.cam(1.45, 1.58, 540, 930); shop(s, False)
    hanh(s, 540, F, 185, 'happy', 'explain', say=True)
    tag(s.cr, 540, 590, 'nhân vật giả định', '#1C2438', 40, k=s.at(.1))

@shot(3, sfx='click@.45 ding@.55')
def _(s):
    s.cam(1.0, 1.08); shop(s, False); cr = s.cr
    on = s.u > .5
    if on: board(s, 0, 420)
    else: obj(s, lambda c: box(c, 90, 420, 900, 370, '#141020', 24, 10))
    hanh(s, 230, F+60, 150, 'calm' if not on else 'glad', 'point_up', yaw=25, walk=(-150, 0, .35))
    title(cr, 'mỗi sáng...', 300, 56, k=s.at(.02))

@shot(4, sfx='click@.2 click@.4 click@.6 click@.8')
def _(s):
    s.cam(1.0, 1.25, 540, 660); shop(s, False); cr = s.cr
    board(s, .4, 420)
    for k, lab in enumerate(('mua vào', 'bán ra', 'vàng miếng', 'vàng nhẫn')):
        tag(cr, 180+k*240, 1000, lab, '#C8202C' if int(s.u*4) == k else '#1C2438', 32, k=s.at(.05+k*.2))

@shot(5, sfx='pop@.55')
def _(s):
    s.cam(1.0, 1.08); shop(s, False); cr = s.cr
    board(s, .4, 310)
    act(s, MAN, 330, F+60, 132, 'wow' if s.u < .5 else 'calm', 'hang' if s.u < .5 else 'point_up', walk=(-160, 0, .3), say=True)
    hanh(s, 790, F+60, 132, 'calm', 'hang', yaw=-30)
    bubble(cr, 560, 810, 760, 150, (370, 960), s.at(.5))
    if s.u > .55: text(cr, '"Hôm nay lên hay xuống hả chị?"', 560, 828, 46, '#2A2A48', maxw=700)

@shot(6, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 900); shop(s)
    hanh(s, 700, F, 175, 'happy', 'point_up', yaw=-20, say=True)
    act(s, MAN, 270, F, 165, 'glad', 'hang', yaw=35, seed=1)
    check_mark(s.cr, 700, 570, 100, s.at(.35))

@shot(7, sfx='rise@.05 fall@.3 rise@.45 pop@.7')
def _(s):
    s.cam(1.0, 1.08); shop(s, False); cr = s.cr
    board(s, 1.4, 340)
    hanh(s, 540, F+60, 165, 'worry' if s.u < .65 else 'flat', 'cheek' if s.u < .65 else 'shrug', look=(0, -1) if s.u < .65 else (0, 0), say=s.u > .65)
    tag(cr, 540, 290, f'buổi sáng: đổi giá lần {min(3, 1+int(s.u*4))}', '#1C2438', 44)
    bubble(cr, 790, 800, 440, 140, (640, 920), s.at(.68))
    if s.u > .72: text(cr, '"Thế giới nó thế."', 790, 816, 44, '#2A2A48')

@shot(8, sfx='thump@.2')
def _(s):
    s.cam(1.0, 1.2, 540, 750); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: globe(c, 540, 700, 280, s.t*3))
    qmark(cr, 540, 800, 320, s.at(.25))
    head_tag(cr, '"thế giới" là ai?', s.at(.1), '#1C2438', 330, 70)
    hanh(s, 540, F+100, 120, 'think', 'think', look=(0, -1))

@shot(9, sfx='pop@.1 pop@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    obj(s, lambda c: (window(c, 110, 360, 860, 420, True),), .2); soften(s, 3)
    act(s, BOSS, 540, F, 165, 'serious', 'cross', legs='sit')
    desk(cr, 1310, '#3A2418')
    head_tag(cr, 'một ông chủ trong phòng kín?', s.at(.1), '#1C2438', 270, 46)
    for k, lab in enumerate(('London?', 'New York?')): tag(cr, 300+k*480, 440, lab, '#8A2A30', 48, k=s.at(.45+k*.2))

@shot(10, sfx='click@.55 thump@.6')
def _(s):
    s.cam(1.0, 1.15, 540, 1050); room(s, 'night'); cr = s.cr
    obj(s, lambda c: (box(c, 140, 330, 800, 480, '#17141C', 24, 9), line_chart(c, 170, 360, 740, 420, [2, 2.6, 2.2, 3.1, 2.8, 3.6, 3.3], (s.t*.3) % 1, '#8FE8B0', panel=False), globe(c, 830, 450, 60, s.t)), .2)
    press = s.ramp(.45, .6)
    act(s, BOSS, 250, F+60, 160, 'serious', ((0, .5, 'relax', 90), (1.3, .35+press*.3, 'point', 30)), yaw=30)
    obj(s, lambda c: (ell(c, 640, 1150+press*14, 120, 60-press*16, '#E8303A', 8), box(c, 500, 1190, 280, 70, '#3A3E52', 14, 7)))
    head_tag(cr, 'bấm nút đặt giá?', s.at(.1), '#1C2438', 250)
    cross_mark(cr, 640, 1140, 110, s.at(.82))

@shot(11, sfx='pop@.1 pop@.3')
def _(s):
    cr = S(s, 'plum')
    for k, (x, y) in enumerate(((220, 600), (540, 800), (860, 600))):
        obj(s, lambda c, x=x, y=y, k=k: scaled(c, x, y, s.at(.05+k*.12), lambda c2: bank_box(c2, x, y)))
    for a, b in (((300, 640), (470, 760)), ((610, 760), (790, 640)), ((360, 550), (720, 550))):
        line(cr, [a, b], '#FFD97A', 10, s.ramp(.45, .7), [20, 16])
    head_tag(cr, 'các ngân hàng lớn thỏa thuận?', s.at(.1), '#1C2438', size=46)
    qmark(cr, 540, 600, 180, s.at(.7))
    hanh(s, 540, F+120, 115, 'doubt', 'think')

@shot(12, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 850); stage(s, 'night', spot=(540, 450), rgb=(1, .75, .35)); cr = s.cr
    obj(s, lambda c: (silhouette(c, 220, 1180), silhouette(c, 540, 1080, 1.12), silhouette(c, 860, 1180)), .2)
    for x in (540,):
        for k in (-1, 1): ell(cr, x+k*40, 500, 13, 8, '#FFE27A', 0)
    head_tag(cr, 'một nhóm quyền lực giấu mặt?', s.at(.15), '#1C2438', 280, 46)
    act(s, MAN, 540, F+100, 125, 'worry', 'hang', look=(0, -1))

@shot(13, sfx='pop@.3')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: calendar(c, 540, 620, 460, 'NĂM NAY', '2026'))
    qmark(cr, 850, 470, 200, s.at(.4)); qmark(cr, 220, 700, 150, s.at(.55))
    ex(s, pose='present')

@shot(14, sfx='rise@.1 ding@.6')
def _(s):
    cr = S(s, 'stage')
    trend(s, W26, s.ramp(.05, .55)*2/9, c='#FFD97A', lo=3000, hi=6000, marks=((2, 'kỷ lục ≈5.600 $', -90),))
    head_tag(cr, 'cuối tháng 1/2026', s.at(.05), '#1C2438')
    ex(s, face='wow', pose='point_up')

@shot(15, sfx='fall@.1 thump@.7')
def _(s):
    cr = S(s, 'wine')
    trend(s, W26, (2+7*s.ramp(.05, .7))/9, c='#FF8A6A', lo=3000, hi=6000, marks=((2, '≈5.600 $', -90), (9, '≈3.600 $', 80)))
    head_tag(cr, 'cuối tháng 12', s.at(.05), '#1C2438')
    ex(s, face='flat', pose='point_r')

@shot(16, sfx='fall@.15 pop@.7')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    drop = s.ramp(.1, .45)
    obj(s, lambda c: gold_bar(c, 430, mix(420, 780, drop), 360))
    arrow(cr, (690, 420), (690, 860), '#FF6A5A', 36, drop)
    text(cr, 'gần −1/3', 840, 660, 50, '#FF8A6A', a=1 if drop > .7 else 0)
    obj(s, lambda c: silhouette(c, mix(1300, 900, s.ramp(.6, .85)), 1240, .9), .2)
    qmark(cr, 870, 560, 170, s.at(.8))
    head_tag(cr, 'ai, hay cái gì, đứng sau?', s.at(.55), '#1C2438', 280)
    hanh(s, 280, F+90, 130, 'worry', 'cheek', yaw=15, look=(.6, -.8))

@shot(17)
def _(s):
    s.cam(1.2, 1.35, 540, 950); stage(s, 'plum')
    ex(s, 540, F, 185, 'glad', 'point_up')
    head_tag(s.cr, 'đi tìm câu trả lời', s.at(.2), '#1C2438', 470)

@shot(18, sfx='pop@.45')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 540, 620, 640, 460), text(c, 'CÂU TRẢ LỜI', 540, 470, 56, '#2A2A48'), line(c, [(330, 660), (750, 660)], '#B8B4A8', 10), text(c, 'tên: ?', 540, 640, 60, '#54506A')))
    cross_mark(cr, 540, 640, 140, s.at(.5))
    ex(s, face='serious', pose='stop')

# ---------------------------------------------------------------- part 2: how the benchmark works
@shot(19, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (card(c, 540, 600, 640, 300, '#1C2438'), text(c, 'GIÁ VÀNG', 540, 640, 100, '#FFD97A')))
    cross_mark(cr, 540, 600, 140, s.at(.55))
    head_tag(cr, 'không có MỘT giá duy nhất', s.at(.6), y=900)
    ex(s, face='glad', pose='shrug')

@shot(20, sfx='pop@.2 pop@.6 coins@.7')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (bank_box(c, 270, 560, 320), bank_box(c, 810, 560, 320)))
    for k in range(4):
        v = (s.u*1.6+k*.25) % 1; gold_bar(cr, mix(330, 750, v), 800+math.sin(v*math.pi)*60, 100, '')
        coin(cr, mix(750, 330, v), 380-math.sin(v*math.pi)*60, 34, '$')
    head_tag(cr, 'ngân hàng ↔ ngân hàng', s.at(.3), '#1C2438')
    act(s, TRADER, 540, F+120, 115, 'calm', 'phone', prop=lambda c: phone_back(c, 540, chest(F+120, 115)+55, 80, 130))

@shot(21, sfx='pop@.05 pop@.4 pop@.7')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'plum'); cr = s.cr
    def a(c): box(c, 100, 400, 400, 330, '#1C2438', 20, 8); line_chart(c, 120, 420, 360, 290, [1, 2, 1.5, 2.6, 2.2, 3], (s.t*.3) % 1, '#8FE8B0', panel=False)
    def b(c): box(c, 580, 400, 400, 330, '#FBF7EA', 20, 8); basket(c, 780, 610, 260, 7, True)
    def d(c): box(c, 340, 820, 400, 300, '#A81E24', 20, 8); gold_bar(c, 450, 990, 150, ''); ring(c, 640, 990, 60)
    for k, (fn, x, y, lab, ly) in enumerate(((a, 300, 560, 'sàn hợp đồng tương lai', 770), (b, 780, 560, 'quỹ đầu tư', 770), (d, 540, 970, 'tiệm vàng', 1170))):
        obj(s, lambda c, fn=fn, x=x, y=y, k=k: scaled(c, x, y, s.at(.03+k*.32), fn)); tag(cr, x, ly, lab, '#1C2438', 34, k=s.at(.08+k*.32))
    hanh(s, 900, F+100, 115, 'glad', 'point_l', yaw=-25)

@shot(22, sfx='click@.2 click@.4 click@.6 click@.8')
def _(s):
    cr = S(s, 'stage')
    for k, (x, y) in enumerate(((290, 480), (790, 480), (290, 800), (790, 800))):
        obj(s, lambda c, x=x, y=y: card(c, x, y, 400, 250, '#1C2438'), .2)
        text(cr, ('sàn A', 'ngân hàng B', 'quỹ C', 'tiệm D')[k], x, y-55, 40, '#C8D8F0')
        text(cr, f'3.60{int(s.t*3+k*3) % 10},{int(s.t*7+k*7) % 10}', x, y+50, 80, '#FFD97A')
    head_tag(cr, 'mỗi nơi lệch nhau một chút (minh họa)', s.at(.05), '#1C2438', 270, 40)
    ex(s, face='calm', pose='present')

@shot(23, sfx='pop@.3 ding@.75')
def _(s):
    cr = S(s, 'green')
    pull = s.ramp(.1, .75)
    for k, (dx, dy) in enumerate(((-320, -220), (320, -220), (-320, 220), (320, 220))):
        x, y = 540+dx*(1-pull*.72), 640+dy*(1-pull*.72)
        line(cr, [(540, 640), (x, y)], '#FFD97A', 8, .7, [18, 14])
        obj(s, lambda c, x=x, y=y: coin(c, x, y, 70, '$'), .2)
    obj(s, lambda c: coin(c, 540, 640, 110, '≈'))
    act(s, TRADER, 540, F+100, 125, 'glad', ((-1.3, -.2, 'grip', 200), (1.3, -.2, 'grip', -20)))
    head_tag(cr, 'người ăn chênh lệch kéo giá lại gần', s.at(.4), '#1C2438', 260, 42)

@shot(24, sfx='thump@.2 pop@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (box(c, 525, 330, 30, 560, '#D8C08A', 8, 7), poly(c, [(555, 340), (840, 380), (555, 450)], '#C8202C', 8), ell(c, 540, 900, 150, 40, '#8A90A8', 8)))
    text(cr, 'MỐC', 660, 412, 56, '#FFFFFF')
    for k, lab in enumerate(('hợp đồng', 'quỹ đầu tư', 'tài sản ngân hàng')):
        tag(cr, 230+k*310, 1030, lab, '#1C2438', 34, k=s.at(.4+k*.18))
    head_tag(cr, 'vẫn cần một con số chuẩn', s.at(.05))
    ex(s, R=105, fy=F+120, pose='point_up')

@shot(25, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='HIỆP HỘI VÀNG BẠC LONDON'); cr = s.cr
    obj(s, lambda c: (card(c, 540, 700, 700, 360, '#1C2438'), text(c, 'LBMA', 540, 660, 130, '#FFD97A'), text(c, 'GIÁ VÀNG LBMA', 540, 790, 58, '#FFFFFF'), gold_bar(c, 540, 570, 110, '')), .3)
    ex(s, pose='point_up', face='glad')

@shot(26)
def _(s):
    s.cam(1.2, 1.35, 540, 900); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: lock(c, 540, 720, 220, s.u > .5))
    head_tag(cr, 'cách xác định khá đặc biệt', s.at(.1), '#1C2438', 450, 44)
    ex(s, face='glad', pose='point_up')

@shot(27, sfx='ding@.45 ding@.7')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    for k, (x, h_, m, lab) in enumerate(((290, 10, 30, '10:30 sáng'), (790, 3, 0, '3:00 chiều'))):
        obj(s, lambda c, x=x, h_=h_, m=m, k=k: scaled(c, x, 600, s.at(.35+k*.2), lambda c2: clock(c2, x, 600, 200, h_+m/60, m)))
        tag(cr, x, 900, lab, '#C8202C', 46, k=s.at(.4+k*.2))
    head_tag(cr, '2 phiên đấu giá điện tử mỗi ngày · giờ London', s.at(.05), '#1C2438', 270, 38)
    ex(s, pose='present')

@shot(28, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (box(c, 180, 420, 720, 440, '#17141C', 24, 9), box(c, 210, 450, 660, 380, '#22407A', 10, 0), text(c, 'ICE Benchmark', 540, 610, 76, '#FFFFFF'), text(c, 'Administration', 540, 710, 76, '#FFFFFF'), box(c, 500, 860, 80, 70, '#3A3E52', 8, 7), box(c, 380, 925, 320, 36, '#3A3E52', 12, 7)))
    head_tag(cr, 'đơn vị điều hành', s.at(.1), '#1C2438')
    ex(s, pose='point_up')

@shot(29, sfx='pop@.3 pop@.55')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    for k, x in enumerate((200, 540, 880)):
        act(s, (BOSS, CLERK, WOMAN)[k], x, F-40, 130, 'serious' if k == 0 else 'calm', 'point_up' if int(s.u*6) % 3 == k else 'hang', seed=k)
    desk(cr, 1310, '#5A3A24')
    for k, (lab, c_) in enumerate((('LỆNH MUA', '#2A7A4A'), ('LỆNH BÁN', '#B83030'))):
        tag(cr, 300+k*480, 500, lab, c_, 60, k=s.at(.3+k*.2))
    head_tag(cr, 'ngân hàng được công nhận', s.at(.05), '#1C2438', 300, 46)
    tag(cr, 540, 660, 'của chính họ + của khách hàng', '#1C2438', 40, k=s.at(.7))

def auction(s, k_rounds, done=False):
    cr = s.cr
    obj(s, lambda c: card(c, 540, 660, 900, 640, '#1C2438'), .2)
    buy = 800 if done else 500+300*ease(k_rounds); sell = 800 if done else 1100-300*ease(k_rounds)
    bar(cr, 330, 860, 220, 380*buy/1100, '#3FBF7A', 'muốn MUA', '', 1)
    bar(cr, 750, 860, 220, 380*sell/1100, '#E8504A', 'muốn BÁN', '', 1)

@shot(30, sfx='click@.2 click@.4 click@.6 click@.8 ding@.92')
def _(s):
    s.cam(1.0, 1.08, 540, 750); stage(s, 'stage'); cr = s.cr
    r = min(4, int(s.u*5))
    auction(s, (r+ease((s.u*5) % 1))/5, s.u > .9)
    head_tag(cr, f'vòng {r+1} · mỗi vòng ≈30 giây (minh họa)', 1, '#1C2438', 280, 40)
    check_mark(cr, 540, 600, 90, s.at(.9))
    ex(s, pose='point_up')

@shot(31, sfx='thump@.2 ding@.4')
def _(s):
    s.cam(1.0, 1.15, 540, 700); stage(s, 'wine', rgb=(1, .85, .4)); cr = s.cr
    auction(s, 1, True)
    tag(cr, 540, 440, 'GIÁ CHUẨN · đô la Mỹ', '#C8202C', 56, k=s.at(.25))
    ex(s, face='glad', pose='point_up')

@shot(32, sfx='thump@.6')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: bank_box(c, 300, 620, 340))
    obj(s, lambda c: (card(c, 800, 600, 300, 260), text(c, 'CHỌN GIÁ', 800, 590, 46, '#2A2A48'), text(c, '▼', 800, 690, 70, '#2A2A48')))
    cross_mark(cr, 800, 600, 130, s.at(.6))
    head_tag(cr, 'ngân hàng không "chọn" giá', s.at(.3), '#1C2438')
    ex(s, face='serious', pose='stop')

@shot(33, sfx='coins@.15 ding@.75')
def _(s):
    s.cam(1.0, 1.08); room(s, 'bank'); soften(s, 2); cr = s.cr
    meet = s.ramp(.25, .75)
    act(s, BOSS, mix(130, 300, meet), F, 160, 'calm', 'give', yaw=45, prop=lambda c: notes_stack(c, mix(130, 300, meet)+220, chest(F, 160)+80, 5, 140))
    act(s, CLERK, mix(950, 780, meet), F, 160, 'calm', 'give', yaw=-45, seed=1, prop=lambda c: gold_bar(c, mix(950, 780, meet)-220, chest(F, 160)+40, 130, ''))
    head_tag(cr, 'lệnh thật, tiền thật', s.at(.05), '#2A5A3A')
    tag(cr, 540, 520, 'mức giá cả hai cùng chấp nhận', '#1C2438', 42, k=s.at(.65))

@shot(34, sfx='thump@.45')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 300, 620, 400, 340), text(c, 'KẾT QUẢ', 300, 640, 66, '#2A7A4A')))
    obj(s, lambda c: (card(c, 790, 620, 400, 340), text(c, 'MỆNH LỆNH', 790, 640, 56, '#8A2A30')))
    check_mark(cr, 300, 860, 80, s.at(.1)); cross_mark(cr, 790, 620, 130, s.at(.5))
    ex(s, face='glad', pose='point_l')

@shot(35, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 800); stage(s, 'night', rgb=(.8, .6, .4)); cr = s.cr
    obj(s, lambda c: (card(c, 540, 650, 640, 440, '#2A2438'), lock(c, 540, 700, 200)), .2)
    veil = s.ramp(.2, .7)
    cr.rectangle(220, 430, 640*veil, 440); col(cr, '#06040C', .75); cr.fill()
    head_tag(cr, 'không phải lúc nào cũng minh bạch', s.at(.2), '#8A2A30', 280, 42)
    ex(s, face='serious', pose='think')

# ---------------------------------------------------------------- part 3: the old fix and Barclays
def oldcall(s, y=F, faces=('calm', 'calm', 'calm')):
    for k, x in enumerate((180, 540, 900)):
        act(s, (BOSS, EXPERT, OFFICIAL)[k], x, y, 130, faces[k], ((-.35, -.75, 'grip', -100), None) if k != 1 else (None, (.35, -.75, 'grip', -80)), seed=k, say=int(s.t*.9) % 3 == k)
        hx, hy = headxy(x, y, 130); sg = -1 if k != 1 else 1
        obj(s, lambda c, hx=hx, hy=hy, sg=sg: (box(c, hx+sg*105-22, hy-60, 44, 140, '#1A1620', 22, 6),), .2)

@shot(36, sfx='shutter@.05')
def _(s):
    s.cam(1.0, 1.1, 540, 900); room(s, 'past'); cr = s.cr
    obj(s, lambda c: (window(c, 110, 320, 420, 420), calendar(c, 790, 520, 300, 'LONDON', 'xưa', '#5A4A2A'))); soften(s, 2.5)
    head_tag(cr, 'trước khi có đấu giá điện tử', s.at(.1), '#1C2438', 250, 46)
    act(s, BOSS, 540, F, 170, 'serious', (None, (.35, -.75, 'grip', -80)), say=True)

@shot(37, sfx='ding@.05 ding@.1 pop@.75')
def _(s):
    s.cam(1.0, 1.08); room(s, 'past'); cr = s.cr
    oldcall(s)
    ring_ = s.ramp(.1, .4)
    line(cr, [(240, 800), (380, 660), (540, 790)], '#FFD97A', 9, ring_, [16, 14]); line(cr, [(540, 790), (700, 660), (840, 800)], '#FFD97A', 9, ring_, [16, 14])
    head_tag(cr, 'một cuộc gọi, 2 lần mỗi ngày', s.at(.2), '#1C2438')
    tag(cr, 540, 510, 'gọi là "fix"', '#C8202C', 64, k=s.at(.75))

@shot(38, sfx='click@.2 click@.5 click@.8')
def _(s):
    cr = S(s, 'past')
    obj(s, lambda c: clockface_spin(c, 540, 650, 240, s.t*2))
    head_tag(cr, 'kéo dài gần một thế kỷ', s.at(.1), '#1C2438')
    ex(s, pose='present')

@shot(39, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CƠ QUAN QUẢN LÝ TÀI CHÍNH ANH'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 750, 520, 'BARCLAYS · 2014', ('QUYẾT ĐỊNH PHẠT', 'hơn 26 triệu bảng Anh'), 'PHẠT', s.ramp(.45, .65)))
    act(s, OFFICIAL, 190, F+100, 120, 'serious', 'point_r', yaw=20)

@shot(40, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: bank_box(c, 540, 560, 420, 'BARCLAYS'))
    for k, (lab, y) in enumerate((('không quản lý tốt xung đột lợi ích', 830), ('kiểm soát nội bộ yếu', 960))):
        tag(cr, 540, y, lab, '#1C2438', 42, k=s.at(.25+k*.3))
    head_tag(cr, 'lý do bị phạt', s.at(.05))
    ex(s, face='serious', pose='point_up', R=105, fy=F+120)

@shot(41, sfx='click@.35 fall@.5 shutter@.8')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    k = s.ramp(.3, .75)
    obj(s, lambda c: (card(c, 540, 620, 880, 520, '#1C2438'), line_chart(c, 130, 460, 820, 360, [3, 3.2, 3.1, 3.0, 2.6, 2.2, 2.0], k, '#FF8A6A', 1.5, 3.6, panel=False)), .2)
    line(cr, [(150, 660), (930, 660)], '#FFD97A', 7, 1, [22, 16]); text(cr, 'mức then chốt', 800, 640, 32, '#FFE9A8')
    text(cr, 'phiên chốt giá 28/6/2012 (minh họa)', 540, 420, 36, '#C8D8F0')
    act(s, TRADER, 540, F+90, 130, 'serious', 'phone', prop=lambda c: phone_back(c, 540, chest(F+90, 130)+60, 90, 150))
    tag(cr, 540, 925, 'đặt lệnh để giá chốt dễ xuống thấp hơn', '#8A2A30', 36, k=s.at(.4), w=840)

@shot(42, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='BARCLAYS'); cr = s.cr
    keep = s.ramp(.3, .7)
    act(s, BOSS, 280, F, 160, 'glad', 'hold', yaw=20, prop=lambda c: notes_stack(c, mix(540, 290, keep), chest(F, 160)+100, 7, 170))
    act(s, MAN, 800, F, 160, 'calm' if keep < .6 else 'sad', 'take' if keep < .6 else 'shrug', yaw=-30 if keep < .6 else 0, seed=1)
    head_tag(cr, 'ngân hàng tránh được khoản chi trả', s.at(.2), '#8A2A30', 520, 42)

@shot(43, sfx='thump@.3 click@.7')
def _(s):
    cr = S(s, 'wine')
    act(s, TRADER, 540, F, 170, 'sad', 'chest', tilt=.08)
    tag(cr, 540, 420, 'bị phạt riêng', '#8A2A30', 56, k=s.at(.2))
    tag(cr, 540, 580, 'cấm hoạt động trong lĩnh vực được quản lý', '#1C2438', 36, k=s.at(.6), w=860)
    obj(s, lambda c: scaled(c, 830, 880, s.at(.65), lambda c2: lock(c2, 830, 900, 170)))

@shot(44, sfx='shutter@.2 shutter@.5')
def _(s):
    s.cam(1.0, 1.08); room(s, 'stage'); cr = s.cr
    obj(s, lambda c: (card(c, 540, 640, 820, 560, '#EDE8DA'), text(c, 'BÁO CHÍ', 540, 480, 70, '#1A1A24'), line(c, [(180, 520), (900, 520)], '#1A1A24', 7), text(c, 'Ngân hàng đầu tiên bị phạt', 540, 620, 52, '#1A1A24', maxw=740), text(c, 'vì cố thao túng phiên chốt vàng', 540, 690, 46, '#1A1A24', maxw=740), [line(c, [(200, 760+k*50), (880-(k % 2)*120, 760+k*50)], '#B8B4A8', 12) for k in range(3)]))
    tag(cr, 540, 290, 'theo giới truyền thông khi đó', '#1C2438', 40, k=s.at(.05))
    ex(s, R=110, fy=F+120, pose='point_up')

@shot(45)
def _(s):
    s.cam(1.0, 1.1); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: scale(c, 0, lambda c2, x, y: text(c2, 'bài học', x, y-10, 56, '#FFD97A'), lambda c2, x, y: text(c2, 'tỷ lệ', x, y-10, 56, '#FFD97A'), 540, 450, 280))
    head_tag(cr, 'đáng nhớ, nhưng đừng phóng đại', s.at(.3), '#1C2438', 280, 42)
    ex(s, face='serious', pose='stop', R=105, fy=F+130)

@shot(46, sfx='click@.2 pop@.6')
def _(s):
    s.cam(1.0, 1.15, 540, 850); room(s, 'past'); cr = s.cr
    obj(s, lambda c: box(c, 150, 350, 780, 600, '#3A2A1A', 30, 10))
    for k, x in enumerate((340, 540, 740)): act(s, (BOSS, EXPERT, OFFICIAL)[k], x, 900, 90, 'doubt', 'cross', seed=k, shadow=False)
    obj(s, lambda c: lock(c, 540, 1010, 130, s.u > .6))
    head_tag(cr, 'khép kín, ít người → dễ lạm dụng', s.at(.25), '#8A2A30', 260, 44)
    ex(s, R=100, fy=F+130, pose='point_up')

@shot(47, sfx='thump@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: globe(c, 540, 620, 260, s.t))
    obj(s, lambda c: (silhouette(c, 180, 1000, .7),), .2)
    line(cr, [(240, 720), (380, 640)], '#FFD97A', 10, 1, [16, 14])
    cross_mark(cr, 310, 680, 80, s.at(.5))
    head_tag(cr, 'KHÔNG chứng minh ai đó điều khiển giá', s.at(.2), '#1C2438', 270, 42)
    ex(s, face='serious', pose='stop')

@shot(48, sfx='thump@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: globe(c, 640, 620, 320, s.t*.5))
    push = math.sin(s.t*4)*10
    act(s, BOSS, 190+push, 960, 100, 'worry', ((1.0, -.2, 'open', -20), (1.3, .1, 'open', -10)), yaw=35)
    head_tag(cr, 'một ngân hàng đơn lẻ khó đẩy đi xa lâu', s.at(.1), '#1C2438', 260, 40)
    ex(s, pose='point_up')

@shot(49, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    for k in range(5):
        if s.u > k*.08: act(s, (BOSS, CLERK, WOMAN, TRADER, MAN)[k], 140+k*200, 1180+(k % 2)*40, 92, 'glad', 'point_up' if (int(s.t*2)+k) % 5 == 0 else 'hang', seed=k)
    for k, lab in enumerate(('đấu giá điện tử', 'nhiều bên tham gia', 'quy tắc công khai')):
        tag(cr, 540, 330+k*140, lab, '#2A5A3A', 48, k=s.at(.2+k*.22))

@shot(50, sfx='rise@.2 fall@.6')
def _(s):
    cr = S(s, 'plum')
    up = s.u < .65
    obj(s, lambda c: gold_bar(c, 540, 640-math.sin(s.u*7)*120, 400))
    arrow(cr, (180, 820), (180, 420), '#8FE8B0', 36, s.ramp(.1, .4)); arrow(cr, (900, 420), (900, 820), '#FF6A5A', 36, s.ramp(.4, .7))
    qmark(cr, 540, 470, 220, s.at(.6))
    head_tag(cr, 'vậy cái gì làm giá lên, xuống?', s.at(.3), '#1C2438', 260, 44)
    hanh(s, 540, F+100, 120, 'think', 'think', look=(0, -1))

@shot(51, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 900); countryside(s); cr = s.cr
    obj(s, lambda c: (poly(c, [(160, 1000), (540, 520), (920, 1000)], '#8A7A6A', 9), poly(c, [(440, 1000), (540, 760), (640, 1000)], '#2A2028', 8), [gold_bar(c, 260+k*80, 1030, 70, '') for k in range(3)]))
    head_tag(cr, 'bắt đầu từ NGUỒN CUNG', s.at(.1), y=340)
    ex(s, face='glad', pose='point_up')

# ---------------------------------------------------------------- part 4: supply
def mine(s, fy=F):
    cr = s.cr
    countryside(s, blur=False)
    obj(s, lambda c: (poly(c, [(0, 1100), (400, 500), (900, 1100)], '#8A7A6A', 9), poly(c, [(300, 1100), (420, 820), (560, 1100)], '#2A2028', 8)), .2)
    soften(s, 2.5)

def miner(s, x, fy, R, pose=None, seed=0.):
    h = math.sin(s.t*7+seed)
    act(s, person(OLDMAN, hair='#2A2428', wrinkle=False, top='#C8822A'), x, fy, R, 'serious', pose or ((-.9, -.2+h*.5, 'fist', 200), (-.2, .2+h*.4, 'fist', 180)), seed=seed, yaw=-30)
    hx, hy = headxy(x, fy, R)
    obj(s, lambda c: (ell(c, hx, hy-R*.95, R*1.0, R*.5, '#F4C83A', 6), box(c, hx-R*1.15, hy-R*.82, R*2.3, R*.2, '#F4C83A', 8, 5), ell(c, hx, hy-R*1.05, R*.22, R*.22, '#FFF4C0', 5)), .2)

@shot(52, sfx='click@.2 click@.5 click@.8')
def _(s):
    s.cam(1.0, 1.1); mine(s); cr = s.cr
    miner(s, 700, F, 155)
    head_tag(cr, 'nguồn cung thay đổi RẤT CHẬM', s.at(.1), y=320)
    obj(s, lambda c: clockface_spin(c, 230, 620, 120, s.t*.2))

@shot(53, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); mine(s); cr = s.cr
    n = int(round(3672*s.ramp(.25, .75)))
    obj(s, lambda c: card(c, 540, 520, 760, 380, '#1C2438'))
    text(cr, 'khai thác mỏ · 2025', 540, 420, 44, '#C8D8F0'); text(cr, f'≈{n:,} tấn'.replace(',', '.'), 540, 580, 120, '#FFD97A'); text(cr, 'Hội đồng Vàng Thế giới', 540, 660, 32, '#C8D8F0')
    miner(s, 800, F+80, 130)
    obj(s, lambda c: [gold_bar(c, 200+(k % 4)*100, 1180-(k//4)*50, 90, '') for k in range(int(s.u*12))])

@shot(54, sfx='rise@.4')
def _(s):
    cr = S(s, 'stage')
    bar(cr, 330, 960, 230, 460, '#8A7A5A', '2024', '', 1)
    bar(cr, 750, 960, 230, 466, '#F4BE2C', '2025 · kỷ lục', '', s.ramp(.1, .5))
    tag(cr, 540, 370, 'chỉ hơn năm trước ≈1%', '#C8202C', 52, k=s.at(.55))
    ex(s, R=100, fy=F+130, pose='shrug', face='flat')

@shot(55, sfx='ding@.6')
def _(s):
    s.cam(1.0, 1.1, 540, 900); goldshop(s, sign='THU MUA VÀNG CŨ'); cr = s.cr
    glass_counter(cr, 1210) if False else None
    obj(s, lambda c: (necklace(c, mix(300, 540, s.ramp(.1, .4)), 540, 300, 130), ring(c, mix(800, 540, s.ramp(.1, .4)), 620, 60)), .2)
    k = s.ramp(.4, .7)
    arrow(cr, (540, 730), (540, 810), '#FFD97A', 22, k)
    if k > .5: obj(s, lambda c: gold_bar(c, 540, 880, 260))
    head_tag(cr, 'vàng tái chế ≈1.404 tấn · cao nhất từ 2012', s.at(.5), '#1C2438', 260, 38)
    act(s, WOMAN, 260, F+100, 125, 'glad', 'give', yaw=40); act(s, CLERK, 820, F+100, 125, 'calm', 'take', yaw=-40, seed=1)

@shot(56, sfx='rise@.2 thump@.8')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine', rgb=(1, .85, .4)); cr = s.cr
    for j in range(9):
        for k in range(10-j):
            if (j*9+k) < s.u*80: gold_bar(cr, 110+k*96+j*48, 1000-j*52, 90, '')
    n = int(round(219900*s.ramp(.2, .7)/100))*100
    text(cr, f'≈{n:,} tấn'.replace(',', '.'), 540, 400, 110, '#FFD97A')
    text(cr, 'tổng vàng từng khai thác còn tồn tại (ước tính, cuối 2025)', 540, 470, 32, '#FFFFFF', maxw=960)
    ex(s, face='wow', pose='present', R=105, fy=F+130)

@shot(57, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    def pie(r, a0, a1, c_): cr.move_to(540, 660); cr.arc(540, 660, r, a0, a1); cr.close_path(); col(cr, c_); cr.fill_preserve(); col(cr, INK); cr.set_line_width(7); cr.stroke()
    pie(280, 0, TAU*s.ramp(0, .3), '#C8922A')
    k = s.ramp(.35, .6)
    if k > .01: pie(310, -1.57, -1.57+TAU*.018*k, '#FF6A5A')
    text(cr, 'đã có', 540, 700, 56, '#FFFFFF')
    tag(cr, 540, 290, 'mỗi năm thêm chưa tới 2%', '#C8202C', 52, k=s.at(.5))
    ex(s, pose='point_up', R=105, fy=F+130)

@shot(58)
def _(s):
    s.cam(1.2, 1.3, 540, 950); stage(s, 'plum')
    for k, x in enumerate((330, 750)): tag(s.cr, x, 620, str(k+1), '#C8202C', 130, k=s.at(.15+k*.25))
    ex(s, 540, F+40, 160, pose='present')

@shot(59, sfx='rise@.15 thump@.65')
def _(s):
    s.cam(1.0, 1.08); mine(s); cr = s.cr
    obj(s, lambda c: line_chart(c, 90, 320, 560, 380, [1, 1.4, 2.2, 3, 4], s.ramp(.05, .4), '#8FE8B0'))
    text(cr, 'giá tăng', 370, 390, 38, '#FFFFFF')
    obj(s, lambda c: tag(c, 850, 520, 'bơm thêm ngay?', '#1C2438', 34, k=s.at(.45)))
    cross_mark(cr, 850, 520, 90, s.at(.68))
    miner(s, 540, F, 155, ((-1.1, .3, 'open', 200), (1.1, .3, 'open', -20)))

@shot(60, sfx='click@.2 click@.35 click@.5 click@.65 click@.8')
def _(s):
    s.cam(1.0, 1.1); mine(s); cr = s.cr
    obj(s, lambda c: calendar(c, 540, 540, 420, 'MỞ MỎ MỚI: NĂM', str(1+int(s.u*9))))
    miner(s, 800, F+60, 135)
    tag(cr, 540, 290, 'mất nhiều năm', '#8A2A30', 60, k=s.at(.4))

@shot(61, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: [gold_bar(c, 100+(k % 5)*130+(k//5)*20, 900-(k//5)*60, 120, '') for k in range(30)])
    obj(s, lambda c: gold_bar(c, 890, 900, 130, 'mới'))
    head_tag(cr, 'kho đang có >> lượng mới mỗi năm', s.at(.1), '#1C2438', 320, 44)
    ex(s, pose='point_r')

@shot(62, sfx='pop@.25 pop@.45 pop@.65')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    for k, (who, x, pose, f) in enumerate(((LAN, 190, 'hold', 'calm'), (MAN, 540, 'give', 'calm'), (WOMAN, 890, 'cheer', 'happy'))):
        act(s, who, x, F+20, 140, f, pose, seed=k, prop=(lambda c, x=x: gold_bar(c, x+(0 if x < 300 else 190), chest(F+20, 140)+60, 110, '')) if k < 2 else None)
    for k, (lab, c_) in enumerate((('GIỮ', '#1C2438'), ('BÁN', '#B83030'), ('MUA THÊM', '#2A7A4A'))):
        tag(cr, 190+k*350, 620, lab, c_, 48, k=s.at(.35+k*.18))
    head_tag(cr, 'giá phụ thuộc người đang cầm vàng', s.at(.05), '#1C2438', 290, 44)

@shot(63, sfx='pop@.1 pop@.35 thump@.7')
def _(s):
    cr = S(s, 'green')
    def veg(c): basket(c, 270, 660, 320, 0); [ell(c, 180+k*60, 570-(k % 2)*30, 46, 40, ('#4F9458', '#E8503A', '#F4A83A')[k % 3], 5) for k in range(4)]
    def oil(c): box(c, 700, 450, 220, 300, '#3A4658', 40, 8); [line(c, [(705, 520+k*80), (915, 520+k*80)], '#232C3A', 10) for k in range(3)]
    obj(s, lambda c: (scaled(c, 270, 620, s.at(.05), veg), scaled(c, 810, 600, s.at(.25), oil)))
    tag(cr, 270, 860, 'rau', '#1C2438', 40, k=s.at(.1)); tag(cr, 810, 860, 'dầu', '#1C2438', 40, k=s.at(.3))
    cross_mark(cr, 540, 620, 100, s.at(.6))
    head_tag(cr, 'vàng không giống: cung phản ứng chậm', s.at(.5), '#1C2438', 300, 42)
    ex(s, pose='stop')

@shot(64, sfx='pop@.3 pop@.55 pop@.8')
def _(s):
    cr = S(s, 'stage')
    head_tag(cr, 'sức mạnh nằm ở phía CẦU', s.at(.05))
    obj(s, lambda c: gold_bar(c, 540, 850, 300))
    for k, (lab, y) in enumerate((('ai muốn mua?', 440), ('vì lý do gì?', 570), ('trả bao nhiêu?', 700))):
        tag(cr, 540, y, lab, '#2A5A8A', 50, k=s.at(.35+k*.2))
    ex(s, pose='present')

# ---------------------------------------------------------------- part 5: the four buyers
def group_tag(cr, n, label, k, y=280): tag(cr, 540, y, f'{n}. {label}', '#C8202C', 52, k=k)

@shot(65, sfx='rise@.2 thump@.65')
def _(s):
    s.cam(1.0, 1.15, 540, 700); stage(s, 'wine', rgb=(1, .85, .4)); cr = s.cr
    n = int(round(5002*s.ramp(.1, .6)))
    text(cr, 'TỔNG NHU CẦU VÀNG 2025', 540, 440, 56, '#FFE9A8'); text(cr, f'≈{n:,} tấn'.replace(',', '.'), 540, 640, 150, '#FFD97A')
    text(cr, 'kỷ lục · Hội đồng Vàng Thế giới', 540, 730, 36, '#FFFFFF')
    ex(s, face='wow', pose='present')

GROUPS = (('trang sức', WOMAN), ('nhà đầu tư', SON), ('ngân hàng trung ương', OFFICIAL), ('công nghệ', MAN))

@shot(66, sfx='pop@.2 pop@.4 pop@.6 pop@.8')
def _(s):
    cr = S(s, 'plum')
    head_tag(cr, 'BỐN NHÓM MUA', s.at(.02), '#1C2438')
    for k, (lab, who) in enumerate(GROUPS):
        x, y = 290+(k % 2)*500, 900+(k//2)*520
        if s.u > .12+k*.18:
            act(s, who, x, y, 105, 'glad', 'wave', seed=k); tag(cr, x, y+50, lab, '#C8202C', 32, k=s.at(.14+k*.18))

@shot(67, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); goldshop(s); cr = s.cr
    act(s, WOMAN, 540, F, 180, 'happy', 'cheek', prop=lambda c: necklace(c, 540, chest(F, 180)-70, 180, 90))
    group_tag(cr, 1, 'người mua trang sức', s.at(.1))
    for k in range(3): sparkle(cr, 300+k*240, 700+(k % 2)*130, 36, s.t)

@shot(68, sfx='pop@.45 pop@.65')
def _(s):
    s.cam(1.0, 1.08); room(s, 'shop'); soften(s, 3); cr = s.cr
    bar(cr, 540, 760, 260, 380*(s.ramp(.05, .4)), '#F4BE2C', 'phần lớn nhu cầu, nhiều thập kỷ', '', 1)
    act(s, person(WOMAN, top='#D87A2A'), 240, F+60, 140, 'happy', 'heart', prop=lambda c: necklace(c, 240, chest(F+60, 140)-55, 130, 65))
    act(s, person(MAN, top='#B8303A'), 840, F+60, 140, 'glad', 'hold', prop=lambda c: ring(c, 840, chest(F+60, 140)+85, 40), seed=1)
    tag(cr, 240, 1560, 'Ấn Độ', '#1C2438', 38, k=s.at(.5)); tag(cr, 840, 1560, 'Trung Quốc', '#1C2438', 38, k=s.at(.65))
    group_tag(cr, 1, 'trang sức', 1)

@shot(69, sfx='rise@.1 fall@.55')
def _(s):
    s.cam(1.0, 1.1, 540, 900); goldshop(s, counter=False); cr = s.cr
    obj(s, lambda c: card(c, 540, 560, 760, 300, '#1C2438'))
    arrow(cr, (340, 660), (340, 450), '#8FE8B0', 36, s.ramp(.05, .35)); text(cr, 'giá', 440, 580, 56, '#FFFFFF')
    arrow(cr, (740, 450), (740, 660), '#FF6A5A', 36, s.ramp(.45, .75)); text(cr, 'lượng mua', 610, 580, 40, '#FFFFFF')
    act(s, WOMAN, 540, F+60, 160, 'worry' if s.u > .45 else 'calm', 'stop' if s.u > .5 else 'hang')
    tag(cr, 540, 290, 'giá quá cao → mua ít đi', '#8A2A30', 48, k=s.at(.3))

@shot(70, sfx='fall@.3 thump@.7')
def _(s):
    cr = S(s, 'wine')
    bar(cr, 320, 980, 230, 520, '#F4BE2C', '2024', '', 1)
    bar(cr, 760, 980, 230, mix(520, 426, s.ramp(.25, .6)), '#FF8A4A', '2025', '≈1.542 tấn', 1)
    head_tag(cr, 'trang sức: thấp nhất 5 năm', s.at(.05), '#1C2438')
    tag(cr, 760, 1120, '−18%', '#C8202C', 60, k=s.at(.65))
    ex(s, R=100, fy=F+140, pose='point_r', face='flat')

@shot(71, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: necklace(c, 540, 390, 360, 150))
    bar(cr, 320, 1020, 210, 200, '#8AB86A', 'khối lượng', '↓', 1)
    bar(cr, 760, 1020, 210, 400, '#F4BE2C', 'tổng giá trị', 'kỷ lục', s.ramp(.25, .7))
    head_tag(cr, 'tiền chi vẫn cao nhất', s.at(.55), y=260)
    ex(s, R=100, fy=F+140, face='wow', pose='shrug')

@shot(72, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.12, 540, 1000); office(s); cr = s.cr
    obj(s, lambda c: line_chart(c, 120, 330, 840, 420, [2, 2.4, 2.2, 3, 3.4, 4], (s.u*1.4) % 1 if s.u < .7 else 1, '#8FE8B0'))
    act(s, SON, 540, F, 170, 'glad', 'phone', prop=lambda c: phone_back(c, 540, chest(F, 170)+90, 120, 200))
    group_tag(cr, 2, 'nhà đầu tư', s.at(.1), 270)

@shot(73, sfx='rise@.2 ding@.7')
def _(s):
    s.cam(1.0, 1.15, 540, 700); stage(s, 'stage'); cr = s.cr
    n = int(round(2175*s.ramp(.1, .6)))
    text(cr, 'nhu cầu đầu tư 2025', 540, 470, 52, '#C8D8F0'); text(cr, f'≈{n:,} tấn'.replace(',', '.'), 540, 670, 150, '#FFD97A')
    tag(cr, 540, 800, 'cũng là kỷ lục', '#C8202C', 48, k=s.at(.65))
    ex(s, face='glad', pose='point_up')

@shot(74, sfx='coins@.25')
def _(s):
    s.cam(1.0, 1.08); room(s, 'bank'); soften(s, 2); cr = s.cr
    obj(s, lambda c: safe(c, 540, 1010, 460, 1))
    for k in range(5):
        v = (s.u*1.6+k*.2) % 1; obj(s, lambda c, v=v, k=k: gold_bar(c, mix(-80, 420, v), 480+v*v*300, 120, ''), .2)
    tag(cr, 540, 290, 'quỹ ETF vàng: thêm ≈801 tấn', '#C8202C', 48, k=s.at(.3))
    ex(s, R=100, fy=F+140, pose='point_up')

@shot(75, sfx='coins@.2')
def _(s):
    s.cam(1.0, 1.1); goldshop(s, counter=False); cr = s.cr
    for k, (who, x) in enumerate(((LAN, 190), (MAN, 540), (WOMAN, 890))):
        act(s, who, x, F+20, 145, 'glad', 'hold_hi', seed=k, prop=lambda c, x=x, k=k: (gold_bar(c, x, chest(F+20, 145)+30, 180, '') if k != 1 else [coin(c, x-70+j*70, chest(F+20, 145)+30, 40, '') for j in range(3)]))
    tag(cr, 540, 290, 'vàng thỏi, vàng xu: cao nhất 12 năm', '#C8202C', 44, k=s.at(.3))

@shot(76, sfx='click@.3 ding@.7')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: safe(c, 760, 920, 380, 1))
    obj(s, lambda c: doc(c, mix(200, 300, s.ramp(0, .2)), 620, 320, 'CHỨNG CHỈ ETF'))
    line(cr, [(480, 620), (570, 650)], '#FFD97A', 14, s.ramp(.3, .5), [20, 14])
    tag(cr, 540, 290, 'sở hữu vàng thật cất trong kho', '#1C2438', 44, k=s.at(.3))
    act(s, SON, 300, F+100, 122, 'happy', 'present', look=(0, -1))

@shot(77, sfx='thump@.2')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    act(s, OFFICIAL, 540, F, 180, 'serious', 'hold_hi', prop=lambda c: gold_bar(c, 540, chest(F, 180)+40, 300))
    group_tag(cr, 3, 'ngân hàng trung ương', s.at(.1), 620)

@shot(78, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    n = int(round(863*s.ramp(.1, .6)))
    obj(s, lambda c: card(c, 540, 650, 720, 340, '#1C2438'))
    text(cr, 'mua ròng năm 2025', 540, 570, 44, '#C8D8F0'); text(cr, f'≈{n} tấn', 540, 740, 130, '#FFD97A')
    act(s, OFFICIAL, 540, F+100, 122, 'glad', 'present')

@shot(79, sfx='pop@.4')
def _(s):
    cr = S(s, 'plum')
    for k, (lab, h, c_) in enumerate((('2022', 520, '#8A90A8'), ('2023', 505, '#8A90A8'), ('2024', 510, '#8A90A8'), ('2025', 415, '#F4BE2C'))):
        bar(cr, 165+k*250, 940, 170, h*s.ramp(.02+k*.08, .3+k*.08), c_, lab, '', 1)
    line(cr, [(60, 455), (1020, 455)], '#FF8A6A', 7, 1, [22, 16]); text(cr, '1.000 tấn', 930, 430, 34, '#FF8A6A')
    tag(cr, 540, 290, 'thấp hơn 3 năm trước, vẫn rất lớn', '#1C2438', 44, k=s.at(.3))
    tag(cr, 540, 1090, 'cao hơn hẳn trước 2022', '#2A5A3A', 40, k=s.at(.7))
    ex(s, R=95, fy=F+140)

@shot(80, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG BA LAN'); cr = s.cr
    act(s, BOSS, 540, F, 175, 'glad', 'hold_hi', prop=lambda c: gold_bar(c, 540, chest(F, 175)+40, 300))
    tag(cr, 540, 560, 'mua nhiều nhất: ≈102 tấn', '#C8202C', 54, k=s.at(.3))

@shot(81, sfx='click@.2 click@.5 ding@.7')
def _(s):
    s.cam(1.0, 1.1); room(s, 'green'); cr = s.cr
    obj(s, lambda c: (box(c, 240, 420, 600, 500, '#1E6A44', 30, 9), box(c, 420, 560, 240, 220, '#232030', 16, 8), [line(c, [(240, 480+k*90), (420, 600+k*35)], '#F4BE2C', 10) for k in range(5)], [line(c, [(660, 600+k*35), (840, 480+k*90)], '#F4BE2C', 10) for k in range(5)], text(c, 'CHIP', 540, 695, 60, '#FFFFFF')))
    for k in range(2): sparkle(cr, 330+k*420, 500+k*330, 40, s.t)
    group_tag(cr, 4, 'công nghệ: ≈323 tấn, ổn định', s.at(.15))
    act(s, MAN, 540, F+100, 122, 'calm', 'point_up')

@shot(82, sfx='thump@.3 thump@.6')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    sway = math.sin(s.t*2.4)*70
    obj(s, lambda c: gold_bar(c, 540+sway, 860, 280, 'GIÁ'))
    for k, (lab, who) in enumerate(GROUPS):
        x, y = (170, 700) if k == 0 else (910, 700) if k == 1 else (170, 1420) if k == 2 else (910, 1420)
        line(cr, [(x, y-260), (540+sway, 860)], '#D8B070', 12, s.ramp(.1, .4))
        act(s, who, x, y, 82, 'serious', 'hold', yaw=25 if x < 540 else -25, seed=k)
        tag(cr, x, y+45, lab if k != 2 else 'NH trung ương', '#1C2438', 28)
    head_tag(cr, 'cuộc giằng co giữa 4 nhóm', s.at(.2), y=280)

@shot(83, sfx='rise@.3 fall@.7')
def _(s):
    cr = S(s, 'stage')
    trend(s, [2, 2.2, 2.1, 3.4, 3.6, 2.2], s.ramp(.1, .85), y=380, h=500, c='#FFD97A')
    head_tag(cr, 'nhà đầu tư đổi hướng giá nhanh nhất', s.at(.1), '#1C2438', 270, 42)
    tag(cr, 540, 960, 'khối lượng lớn, chỉ vài ngày', '#C8202C', 42, k=s.at(.55))
    act(s, SON, 540, F+120, 112, 'glad' if s.u < .7 else 'worry', 'phone', prop=lambda c: phone_back(c, 540, chest(F+120, 112)+55, 80, 135))

# ---------------------------------------------------------------- part 6: central banks
@shot(84)
def _(s):
    s.cam(1.2, 1.35, 540, 950); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG')
    act(s, OFFICIAL, 540, F, 185, 'glad', 'stop', say=False)
    tag(s.cr, 540, 560, 'khác hẳn những người mua còn lại', '#1C2438', 40, k=s.at(.3))

@shot(85, sfx='thump@.6')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: (gold_bar(c, 260, 640, 260), arrow(c, (430, 640), (640, 640), '#FFD97A', 24), notes_stack(c, 820, 700, 6, 200)))
    cross_mark(cr, 540, 640, 130, s.at(.45))
    head_tag(cr, 'không mua để bán lại kiếm lời', s.at(.3), '#1C2438', size=44)
    act(s, OFFICIAL, 540, F+100, 122, 'serious', 'stop')

@shot(86, sfx='thump@.2 ding@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'bank'); cr = s.cr
    obj(s, lambda c: safe(c, 540, 1000, 500, 1))
    tag(cr, 540, 300, 'DỰ TRỮ QUỐC GIA', '#C8202C', 62, k=s.at(.15))
    tag(cr, 540, 440, 'không dựa vào lời hứa chính phủ nào', '#1C2438', 40, k=s.at(.55))
    act(s, OFFICIAL, 190, F+120, 115, 'glad', 'point_r', yaw=25)

@shot(87, sfx='pop@.45')
def _(s):
    cr = S(s, 'stage')
    def pie(r, a0, a1, c_): cr.move_to(540, 660); cr.arc(540, 660, r, a0, a1); cr.close_path(); col(cr, c_); cr.fill_preserve(); col(cr, INK); cr.set_line_width(7); cr.stroke()
    pie(270, 0, TAU, '#4A6AB0')
    k = s.ramp(.3, .65)
    if k > .01: pie(300, -1.57, -1.57+TAU*.18*k, '#F4BE2C')
    tag(cr, 540, 290, 'NHTW nắm ≈18% vàng trên mặt đất', '#C8202C', 46, k=s.at(.4))
    ex(s, pose='point_up', R=105, fy=F+130)

@shot(88, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: calendar(c, 540, 660, 440, 'TỪ KHOẢNG', '2022'))
    qmark(cr, 850, 530, 220, s.at(.35))
    head_tag(cr, 'vì sao mua nhiều hơn?', s.at(.05), '#1C2438')
    ex(s, pose='think', face='think')

@shot(89, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); room(s, 'night'); cr = s.cr
    obj(s, lambda c: (card(c, 540, 650, 760, 480, '#2A3450'), notes_stack(c, 340, 800, 6, 200), notes_stack(c, 740, 800, 6, 200), text(c, 'tài sản ngoại tệ của Nga', 540, 500, 46, '#FFFFFF')))
    drop = s.ramp(.45, .65)
    obj(s, lambda c: lock(c, 540, mix(100, 780, drop), 240))
    tag(cr, 540, 290, 'bị phong tỏa (sau xung đột Ukraine)', '#8A2A30', 42, k=s.at(.55))
    ex(s, face='serious', pose='point_up', R=105, fy=F+130)

@shot(90, sfx='click@.6')
def _(s):
    cr = S(s, 'stage')
    frost = s.ramp(.45, .8)
    obj(s, lambda c: notes_stack(c, 540, 900, 9, 360))
    if frost > .01:
        box(cr, 330, 660, 420, 260, '#BFE8FF', 30, 0, .62*frost)
        for k in range(5): sparkle(cr, 360+k*90, 700+(k % 2)*150, 30*frost, s.t, '#FFFFFF')
    tag(cr, 540, 290, 'dự trữ ngoại tệ CÓ THỂ bị đóng băng', '#2A5A8A', 42, k=s.at(.4))
    act(s, OFFICIAL, 540, F+100, 122, 'worry', 'cheek', look=(0, -1))

@shot(91, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 900); room(s, 'bank'); cr = s.cr
    obj(s, lambda c: safe(c, 540, 1010, 480, 1))
    check_mark(cr, 800, 520, 100, s.at(.25))
    tag(cr, 540, 300, 'vàng cất trong nước thì không', '#2A5A3A', 46, k=s.at(.1))
    act(s, OFFICIAL, 190, F+120, 115, 'happy', 'point_r', yaw=25)

@shot(92, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    cr = S(s, 'green')
    spread = s.ramp(.2, .7)
    obj(s, lambda c: note(c, 540-260*spread, 640, 320, '#7FBF8A', '$'))
    obj(s, lambda c: scaled(c, 540, 640, s.at(.35), lambda c2: gold_bar(c2, 540, 660, 260)))
    obj(s, lambda c: scaled(c, 820, 640, s.at(.5), lambda c2: note(c2, 820, 640, 250, '#C8A8E8', '€')))
    head_tag(cr, 'đa dạng hóa khỏi đô la', s.at(.1), '#1C2438')
    act(s, OFFICIAL, 540, F+100, 122, 'glad', 'present')

@shot(93, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    obj(s, lambda c: clockface_spin(c, 800, 620, 130, s.t*.5))
    act(s, OFFICIAL, 430, F, 180, 'closed', 'cross')
    tag(cr, 430, 560, 'người mua kiên nhẫn', '#2A5A3A', 46, k=s.at(.4))

@shot(94, sfx='rise@.1 fall@.5')
def _(s):
    cr = S(s, 'stage')
    trend(s, [2, 3.4, 2.2, 3.8, 2.6, 3], (s.u*1.1), y=340, h=480, c='#FFD97A')
    act(s, SON, 280+s.u*520, F, 130, 'shock', 'cheer', legs='walk', yaw=70)
    act(s, OFFICIAL, 210, F, 140, 'closed', 'cross', seed=1)
    tag(cr, 540, 1450, 'không hoảng hốt chạy theo giá', '#1C2438', 42, k=s.at(.2))

@shot(95, sfx='thump@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: gold_bar(c, 540, 600, 420, 'GIÁ'))
    for k, x in enumerate((270, 540, 810)):
        act(s, (OFFICIAL, BOSS, EXPERT)[k], x, 1330, 110, 'serious', 'cheer', gest=s.ramp(.05+k*.1, .35+k*.1), seed=k)
    head_tag(cr, 'tạo một LỰC ĐỠ cho giá', s.at(.3), y=290)

@shot(96, sfx='fall@.35 thump@.6')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    fall = s.ramp(.35, .75)
    obj(s, lambda c: gold_bar(c, 540, 480+fall*420, 440, 'GIÁ'))
    for k, x in enumerate((300, 780)):
        act(s, (OFFICIAL, BOSS)[k], x, 1480, 115, 'worry' if fall > .4 else 'serious', 'cheer', yaw=20-k*40, seed=k)
    arrow(cr, (540, 300), (540, 420+fall*300), '#FF6A5A', 40, s.ramp(.2, .5))
    tag(cr, 540, 250, 'không đủ chặn đợt giảm lớn', '#8A2A30', 42, k=s.at(.6))

# ---------------------------------------------------------------- part 7: rates and the dollar
@shot(97, sfx='pop@.2')
def _(s):
    s.cam(1.0, 1.12, 540, 1000); office(s); cr = s.cr
    act(s, SON, 540, F, 170, 'think', 'think', look=(.5, -.8))
    tag(cr, 300, 560, 'MUA?', '#2A7A4A', 70, k=s.at(.25)); tag(cr, 800, 560, 'BÁN?', '#B83030', 70, k=s.at(.45))
    head_tag(cr, 'điều gì khiến họ quyết định?', s.at(.05), '#1C2438', 320, 46)

@shot(98, sfx='pop@.35 pop@.65')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (scaled(c, 300, 650, s.at(.3), lambda c2: (card(c2, 300, 650, 400, 420), text(c2, '%', 300, 690, 180, '#2A5A8A'), text(c2, 'lãi suất thực', 300, 800, 44, '#2A2A48'))), scaled(c, 780, 650, s.at(.6), lambda c2: (card(c2, 780, 650, 400, 420), note(c2, 780, 620, 300, '#7FBF8A', '$'), text(c2, 'đồng đô la', 780, 800, 44, '#2A2A48')))))
    head_tag(cr, 'hai yếu tố được nhắc nhiều nhất', s.at(.05), '#1C2438', 320, 44)
    ex(s, pose='present')

@shot(99)
def _(s):
    s.cam(1.0, 1.1); classroom(s); cr = s.cr
    text(cr, 'LÃI SUẤT THỰC', 540, 560, 96, '#F4F0E0', maxw=860, a=s.ramp(0, .4))
    text(cr, '1.', 540, 390, 80, '#FFD97A')
    ex(s, R=150, fy=F+80, pose='point_up', face='glad')

@shot(100, sfx='scratch@.05 scratch@.35 ding@.75')
def _(s):
    s.cam(1.0, 1.08); classroom(s); cr = s.cr
    for k, (t_, y, c_) in enumerate((('lãi suất', 400, '#F4F0E0'), ('−  lạm phát', 540, '#FF9A8A'), ('=  lãi suất THỰC', 750, '#FFD97A'))):
        v = clamp((s.u-.02-k*.3)/.2)
        if v <= 0: continue
        cr.save(); cr.rectangle(100, y-80, 880*v, 120); cr.clip(); text(cr, t_, 540, y, 80, c_, maxw=840); cr.restore()
    if s.u > .6: line(cr, [(250, 630), (830, 630)], '#F4F0E0', 9)
    ex(s, R=135, fy=F+100, pose='point_up')

@shot(101, sfx='pop@.2')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: gold_bar(c, 540, 620, 420))
    for k, (lab, x) in enumerate((('lãi', 280), ('cổ tức', 800))):
        tag(cr, x, 870, lab, '#1C2438', 52, k=s.at(.2+k*.15)); cross_mark(cr, x, 870, 80, s.at(.5+k*.15))
    head_tag(cr, 'vàng không trả gì cả', s.at(.1), '#1C2438')
    ex(s, pose='shrug', face='flat')

@shot(102, sfx='coins@.35')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='KHO BẠC HOA KỲ'); cr = s.cr
    obj(s, lambda c: doc(c, 700, 720, 380, 'TRÁI PHIẾU MỸ'))
    for k in range(5):
        v = (s.u*1.4+k*.2) % 1; coin(cr, mix(640, 330, v), 700+v*v*360-math.sin(v*3.14)*150, 46, '$')
    act(s, SON, 260, F+30, 160, 'happy', 'take', yaw=30)
    tag(cr, 540, 300, 'lãi thực cao + an toàn', '#2A5A3A', 52, k=s.at(.35))

@shot(103, sfx='fall@.5')
def _(s):
    cr = S(s, 'wine')
    k = s.ramp(.1, .5)
    obj(s, lambda c: scale(c, .2*k, lambda c2, x, y: (gold_bar(c2, x, y-22, 200), text(c2, '0 lãi', x, y+80, 46, '#FFD97A')), lambda c2, x, y: (doc(c2, x, y-100, 130, 'TP'), text(c2, '+ lãi', x, y+80, 46, '#8FE8B0')), 540, 520, 290))
    head_tag(cr, 'giữ vàng "đắt" hơn: mất khoản lãi', s.at(.25), '#8A2A30', 270, 42)
    ex(s, pose='shrug', R=100, fy=F+140)

@shot(104, sfx='rise@.55 ding@.75')
def _(s):
    cr = S(s, 'green')
    drop = s.ramp(.1, .45)
    bar(cr, 280, 960, 220, mix(420, 40, drop), '#4AA8E0', 'lãi suất thực', 'thấp / âm' if drop > .7 else '', 1)
    rise = s.ramp(.55, .85)
    obj(s, lambda c: gold_bar(c, 760, 850-rise*300, 300)); arrow(cr, (940, 900), (940, 480), '#8FE8B0', 30, rise)
    head_tag(cr, 'giữ vàng gần như không tốn thêm', s.at(.45), '#1C2438', 300, 42)
    ex(s, face='glad', pose='point_r', R=100, fy=F+140)

def two_lines(s, k, loose=0.):
    cr = s.cr
    obj(s, lambda c: card(c, 540, 650, 920, 620, '#16183A'), .2)
    n = 24
    a = [(130+i*35, 640+math.sin(i*.55)*170) for i in range(n)]
    b = [(130+i*35, 640-math.sin(i*.55)*170*(1-max(0, i-16)/8*loose*1.8) - max(0, i-16)*16*loose) for i in range(n)]
    m = max(2, int(n*clamp(k)))
    line(cr, a[:m], '#4AA8E0', 12); line(cr, b[:m], '#F4BE2C', 12)
    text(cr, 'lãi suất thực', 300, 910, 40, '#4AA8E0'); text(cr, 'giá vàng', 790, 910, 40, '#F4BE2C')

@shot(105, sfx='rise@.2')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'stage'); cr = s.cr
    two_lines(s, s.ramp(.05, .85)*.66)
    head_tag(cr, 'cuối 1990s → 2021: ngược chiều khá đều', s.at(.05), '#1C2438', 270, 40)
    ex(s, pose='point_up', R=100, fy=F+140)

@shot(106, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.1, 700, 700); stage(s, 'wine'); cr = s.cr
    two_lines(s, .66+.34*s.ramp(.1, .7), 1)
    head_tag(cr, 'từ 2022: mối quan hệ lỏng ra', s.at(.2), y=270, size=46)
    ex(s, face='wow', pose='shrug', R=100, fy=F+140)

@shot(107, sfx='rise@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: gold_bar(c, 540, 700-s.ramp(.05, .5)*200, 320))
    arrow(cr, (840, 780), (840, 420), '#8FE8B0', 36, s.ramp(.1, .4))
    head_tag(cr, 'lãi thực tăng, vàng vẫn tăng', s.at(.05), '#1C2438')
    act(s, OFFICIAL, 250, 1430, 115, 'glad', 'hold', prop=lambda c: gold_bar(c, 250, chest(1430, 115)+50, 130, ''))
    obj(s, lambda c: scaled(c, 800, 1120, s.at(.65), lambda c2: (globe(c2, 800, 1120, 150, s.t), flame(c2, 800, 1190, .8, s.t))), .2)
    tag(cr, 250, 1500, 'NHTW mua mạnh', '#2A5A3A', 34, k=s.at(.45)); tag(cr, 800, 1340, 'lo ngại địa chính trị', '#8A2A30', 34, k=s.at(.7))

@shot(108)
def _(s):
    s.cam(1.0, 1.1); stage(s, 'green'); cr = s.cr
    text(cr, '2.', 540, 380, 80, '#FFD97A')
    obj(s, lambda c: note(c, 540, 680, 640*s.at(.1) if s.at(.1) > .05 else 30, '#7FBF8A', '$'))
    head_tag(cr, 'ĐỒNG ĐÔ LA', s.at(.3), y=990)
    ex(s, pose='point_up', face='glad')

@shot(109, sfx='rise@.3 fall@.7')
def _(s):
    cr = S(s, 'stage')
    k = s.ramp(.2, .6)
    obj(s, lambda c: note(c, 250, 800-k*330, 300, '#7FBF8A', '$')); arrow(cr, (250, 900), (250, 920-k*200), '#8FE8B0', 22, k)
    obj(s, lambda c: gold_bar(c, 780, 500, 260, 'giá bằng $'))
    act(s, person(MAN, top='#6A5AA8'), 700, F, 150, 'worry' if s.u > .55 else 'calm', 'hold' if s.u < .6 else 'stop', yaw=-25, prop=(lambda c: notes_stack(c, 650, chest(F, 150)+90, 5, 140, '#C8A8E8')) if s.u < .6 else None)
    head_tag(cr, 'đô mạnh → người dùng tiền khác trả nhiều hơn', s.at(.3), '#1C2438', 290, 38)
    tag(cr, 540, 1450, 'nhu cầu có xu hướng giảm', '#8A2A30', 40, k=s.at(.72))

@shot(110, sfx='fall@.2 rise@.55')
def _(s):
    cr = S(s, 'green')
    k = s.ramp(.1, .6)
    obj(s, lambda c: note(c, 270, 500+k*300, 320, '#7FBF8A', '$')); arrow(cr, (270, 420), (270, 500+k*200), '#FF6A5A', 24, k)
    obj(s, lambda c: gold_bar(c, 790, 820-k*320, 300)); arrow(cr, (970, 900), (970, 480), '#8FE8B0', 24, k)
    head_tag(cr, 'đô yếu → ngược lại', s.at(.2), '#1C2438')
    ex(s, face='glad', pose='present')

@shot(111, sfx='fall@.1 rise@.4 ding@.75')
def _(s):
    cr = S(s, 'stage')
    bar(cr, 290, 960, 230, 200, '#7FBF8A', 'chỉ số đô la', '≈ −9%', s.ramp(.05, .3))
    bar(cr, 780, 960, 230, 520, '#F4BE2C', 'vàng', '+60–70%', s.ramp(.35, .7))
    head_tag(cr, 'NĂM 2025', s.at(.02), '#1C2438', 280, 64)
    tag(cr, 540, 1120, 'năm tốt nhất của vàng từ 1979', '#C8202C', 40, k=s.at(.75))
    ex(s, face='wow', pose='present', R=92, fy=F+150)

@shot(112, sfx='thump@.55 rise@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CỤC DỰ TRỮ LIÊN BANG MỸ'); cr = s.cr
    act(s, BOSS, 320, F, 170, 'serious', 'point_up', say=True)
    obj(s, lambda c: tag(c, 760, 760, 'LÃI SUẤT', '#2A5A8A', 56, k=s.at(.5)))
    arrow(cr, (760, 1060), (760, 850), '#8FE8B0', 34, s.ramp(.6, .8))
    tag(cr, 540, 560, '2026 · theo CNBC và nhiều hãng tin', '#1C2438', 38, k=s.at(.1))
    tag(cr, 760, 660, 'chống lạm phát', '#8A2A30', 34, k=s.at(.72))

@shot(113, sfx='fall@.55 thump@.8')
def _(s):
    cr = S(s, 'wine')
    for k, (lab, x, up) in enumerate((('lợi suất TP', 200, True), ('đô la', 500, True), ('vàng', 840, False))):
        v = s.ramp(.05+k*.25, .3+k*.25)
        arrow(cr, (x, 850 if up else 460), (x, 460 if up else 850), '#8FE8B0' if up else '#FF6A5A', 46, v)
        tag(cr, x, 950, lab, '#1C2438', 40, k=s.at(.05+k*.25))
    ex(s, face='flat', pose='shrug')

@shot(114, sfx='fall@.25')
def _(s):
    cr = S(s, 'wine')
    trend(s, [100, 112, 128, 108, 100, 96, 92, 88, 84], s.ramp(.05, .7), y=420, h=500, c='#FF8A6A', lo=75, hi=135)
    head_tag(cr, '21/12/2026: mất hơn 15% từ đầu năm', s.at(.2), '#8A2A30', 280, 44)
    tag(cr, 540, 1010, 'trên đà năm tệ nhất từ 2013', '#1C2438', 40, k=s.at(.65))
    hanh(s, 540, F+140, 100, 'worry', 'cheek', look=(0, -1))

@shot(115)
def _(s):
    s.cam(1.1, 1.2, 540, 900); classroom(s); cr = s.cr
    text(cr, 'giải thích phổ biến', 540, 420, 62, '#F4F0E0'); text(cr, '≠ quy luật chắc chắn', 540, 560, 66, '#FFD97A', maxw=860)
    ex(s, R=150, fy=F+80, pose='stop', face='serious')

@shot(116, sfx='thump@.2 pop@.6')
def _(s):
    s.cam(1.0, 1.15, 540, 900); stage(s, 'night', rgb=(1, .5, .5)); cr = s.cr
    obj(s, lambda c: (ell(c, 430, 640, 170, 160, '#F08CA0', 9), ell(c, 610, 600, 160, 150, '#F08CA0', 9), ell(c, 540, 740, 150, 100, '#E87890', 9)))
    for k in range(3): flame(cr, 420+k*120, 540, .45, s.t+k)
    head_tag(cr, 'còn một nhân tố nữa: TÂM LÝ', s.at(.25), y=300, size=46)
    ex(s, pose='point_up', face='serious')

# ---------------------------------------------------------------- part 8: psychology and leverage
@shot(117, sfx='rise@.1 pop@.55')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    obj(s, lambda c: line_chart(c, 90, 320, 900, 460, [1, 1.3, 1.9, 2.8, 4, 5.4], s.ramp(0, .6), '#8FE8B0'))
    for k, who in enumerate((SON, WOMAN, MAN)):
        x = mix(-150-k*200, 800-k*270, s.ramp(.1, .75))
        act(s, who, x, F+k*30, 135, 'shock', 'cheer', legs='walk' if s.u < .75 else 'stand', yaw=60 if s.u < .75 else 0, seed=k)
    tag(cr, 540, 1440, 'mua vì SỢ BỎ LỠ', '#C8202C', 56, k=s.at(.4))

@shot(118, sfx='coins@.2 pop@.7')
def _(s):
    cr = S(s, 'plum')
    k = s.ramp(.45, .75)
    obj(s, lambda c: box(c, 290, 420, 500, 480, '#4A5278', 24, 8))
    text(cr, 'giá trị giao dịch', 540, 500, 42, '#FFFFFF')
    obj(s, lambda c: box(c, 290, 900-110*k-10, 500, 110*k+10, '#F4BE2C', 16, 8))
    if k > .7: text(cr, 'tiền bỏ ra', 540, 860, 40, '#3A2408')
    head_tag(cr, 'tiền đi vay, đòn bẩy', s.at(.1), '#8A2A30')
    act(s, SON, 200, F+100, 122, 'glad', 'point_r', yaw=20)
    ex(s, 870, F+100, 105, pose='point_l')

@shot(119, sfx='fall@.1 thump@.45 click@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    obj(s, lambda c: line_chart(c, 120, 320, 840, 420, [4, 4.2, 3.4, 2.4, 1.6], s.ramp(0, .45), '#FF8A6A'))
    act(s, SON, 540, F, 165, 'shock', 'cheek', say=False)
    tag(cr, 540, 1440, 'THIẾU BẢO CHỨNG → BUỘC BÁN', '#E8303A', 48, k=s.at(.4)*(1+.06*math.sin(s.t*12)))

@shot(120, sfx='click@.2 click@.4 click@.6 thump@.8')
def _(s):
    cr = S(s, 'wine')
    for k in range(6):
        fall = ease(clamp((s.u*8-k)/1.2))
        x = 130+k*165
        cr.save(); cr.translate(x+40, 960); cr.rotate(fall*1.15 if k < 5 else fall*1.4); box(cr, -80, -330, 80, 330, '#F4F0E6', 12, 8); text(cr, 'BÁN', -40, -150, 32, '#B83030'); cr.restore()
    arrow(cr, (150, 420), (930, 520), '#FF6A5A', 30, s.ramp(.1, .8))
    head_tag(cr, 'bán → giá xuống → người khác bán tiếp', s.at(.2), '#1C2438', 280, 40)
    ex(s, face='serious', pose='point_up')

@shot(121, sfx='fall@.3')
def _(s):
    cr = S(s, 'stage')
    k = s.ramp(.25, .8)
    obj(s, lambda c: card(c, 540, 640, 900, 580, '#16183A'), .2)
    line(cr, [(140, 480), (480, 500), (mix(480, 940, k), 500+110*k)], '#8AB8FF', 12, 1, [24, 16])
    line(cr, [(140, 480), (480, 500), (mix(480, 640, k), mix(500, 820, k)), (mix(480, 940, k), mix(500, 850, k))], '#FF6A5A', 14)
    text(cr, 'yếu tố cơ bản', 800, 450, 36, '#8AB8FF'); text(cr, 'thực tế (minh họa)', 400, 850, 36, '#FF8A6A')
    head_tag(cr, 'đợt giảm cuối tháng 1: rơi nhanh hơn', s.at(.05), '#1C2438', 270, 40)
    tag(cr, 540, 1010, 'theo một số phân tích', '#4A5A8A', 38, k=s.at(.4))
    ex(s, R=95, fy=F+150)

@shot(122, sfx='pop@.3')
def _(s):
    s.cam(1.3, 1.45, 540, 900); stage(s, 'plum')
    ex(s, 540, F, 180, 'think', 'think')
    qmark(s.cr, 790, 720, 180, s.at(.25)); tag(s.cr, 540, 520, 'một nghịch lý', '#C8202C', 52, k=s.at(.1))

@shot(123, sfx='thump@.3 fall@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    for k in range(3): flame(cr, 140+k*400, 1360, .7, s.t+k*2) if s.u > .6 else None
    obj(s, lambda c: icon_shield(c, 540, 560, 420))
    obj(s, lambda c: gold_bar(c, 540, 700, 220))
    head_tag(cr, 'nơi trú ẩn... nhưng khi hoảng loạn?', s.at(.3), '#1C2438', 260, 42)
    act(s, MAN, 540, F+100, 122, 'glad' if s.u < .6 else 'shock', 'present' if s.u < .6 else 'cheek')

@shot(124, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.1, 540, 950); goldshop(s, sign='CẦN TIỀN MẶT'); cr = s.cr
    swap = s.ramp(.35, .75)
    act(s, MAN, 280, F, 170, 'worry', 'give', yaw=40)
    act(s, CLERK, 820, F, 170, 'calm', 'take', yaw=-40, seed=1)
    obj(s, lambda c: gold_bar(c, mix(450, 650, swap), chest(F, 170)+30, 170, ''))
    obj(s, lambda c: notes_stack(c, mix(660, 440, swap), chest(F, 170)+180, 5, 150))
    tag(cr, 540, 560, 'bán thứ dễ bán nhất', '#8A2A30', 52, k=s.at(.5))

@shot(125, sfx='fall@.35 thump@.7')
def _(s):
    cr = S(s, 'night')
    trend(s, [3.6, 3.7, 3.0, 2.2, 1.9], s.ramp(.3, .85), y=420, h=420, c='#FFD97A', lo=1, hi=4)
    pts = [(150+i*195, 600+v*80) for i, v in enumerate((0, -.2, .9, 2.0, 2.4))]
    if s.u > .4: line(cr, pts[:max(2, int(5*s.ramp(.4, .9)))], '#FF6A5A', 10)
    text(cr, 'vàng', 260, 500, 40, '#FFD97A'); text(cr, 'chứng khoán', 780, 790, 40, '#FF8A6A')
    tag(cr, 540, 290, 'tháng 3/2020 · đại dịch', '#8A2A30', 48, k=s.at(.05))
    act(s, SON, 540, F+100, 122, 'shock', 'cheek')

@shot(126, sfx='rise@.6')
def _(s):
    cr = S(s, 'stage')
    trend(s, [3.4, 3.5, 2.0, 2.4, 3.2, 3.9], s.ramp(.05, .9), y=400, h=520, c='#FFD97A', marks=((2, 'tuần tệ nhất từ 1983', 80),))
    head_tag(cr, 'rồi hồi phục', s.at(.65), '#2A5A3A')
    ex(s, face='glad' if s.u > .65 else 'worry', pose='point_up')

@shot(127, sfx='pop@.2')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: (gold_bar(c, 540, 460, 300, 'GIÁ'), card(c, 300, 780, 380, 200), card(c, 780, 780, 380, 200), text(c, 'CUNG', 300, 810, 80, '#2A5A8A'), text(c, 'CẦU THỰC', 780, 805, 62, '#2A5A8A')))
    line(cr, [(300, 680), (480, 550)], '#FFD97A', 10, s.ramp(.1, .4)); line(cr, [(780, 680), (600, 550)], '#FFD97A', 10, s.ramp(.1, .4))
    head_tag(cr, 'không chỉ có vậy', s.at(.45), '#1C2438', 260)
    ex(s, pose='stop', face='serious')

@shot(128, sfx='pop@.3 pop@.55 pop@.8')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: gold_bar(c, 540, 700, 280, 'GIÁ'))
    for k, (lab, x, y) in enumerate((('kỳ vọng', 260, 450), ('nỗi sợ', 820, 450), ('dòng tiền ngắn hạn', 540, 950))):
        tag(cr, x, y, lab, ('#2A5A8A', '#8A2A30', '#8A5A2A')[k], 50, k=s.at(.25+k*.22))
        line(cr, [(x, y+(30 if y < 600 else -60)), (540+(x-540)*.35, 700)], '#FFD97A', 8, s.ramp(.3+k*.22, .45+k*.22), [16, 12])
    ex(s, pose='present')

@shot(129, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.12, 540, 850); stage(s, 'night', rgb=(.8, .6, 1)); cr = s.cr
    obj(s, lambda c: (ell(c, 540, 660, 250, 250, '#8A7AE8', 9), ell(c, 470, 580, 70, 50, '#E8E4FF', 0, .7), box(c, 380, 900, 320, 90, '#5A3420', 24, 8)))
    text(cr, '?', 540, 740, 240, '#FFFFFF', a=.75+.25*math.sin(s.t*4))
    head_tag(cr, 'không ai dự đoán chính xác được', s.at(.25), '#1C2438', 320, 44)
    ex(s, pose='shrug', face='flat')

# ---------------------------------------------------------------- part 9: back to the shop
@shot(130, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 950); street(s); cr = s.cr
    obj(s, lambda c: (box(c, 140, 700, 800, 130, '#A81E24', 20, 9), text(c, 'TIỆM VÀNG HẠNH', 540, 792, 72, '#FFD97A')))
    hanh(s, 540, F+40, 185, 'happy', 'wave')

@shot(131, sfx='pop@.25')
def _(s):
    s.cam(1.0, 1.08); shop(s, False); cr = s.cr
    board(s, .4, 310)
    act(s, MAN, 300, F+60, 132, 'calm', 'point_up', say=s.u < .5)
    hanh(s, 790, F+60, 132, 'glad', 'heart', yaw=-30, say=s.u > .55)
    bubble(cr, 520, 810, 700, 150, (340, 960), s.at(.15))
    if s.u > .2: text(cr, '"Hôm nay vàng lên hay xuống, chị?"', 520, 828, 42, '#2A2A48', maxw=640)

def answer(s, n):
    """Hanh explains; the factors pile up above her"""
    cr = s.cr; shop(s, False)
    items = (lambda c, x, y: globe(c, x, y, 100, s.t), lambda c, x, y: bank_box(c, x, y, 220, 'NHTW'), lambda c, x, y: basket(c, x, y+20, 220, 6, True),
             lambda c, x, y: necklace(c, x, y-60, 200, 100), lambda c, x, y: phone(c, x, y, 120, 200, lambda c2, a, b, w, h: line_chart(c2, a, b, w, h, [1, 2, 1.5, 3], 1, '#2A7A4A', panel=False)))
    labels = ('khắp thế giới', 'ngân hàng trung ương', 'quỹ đầu tư', 'người mua trang sức', 'giao dịch ngắn hạn')
    pos = ((540, 420), (230, 640), (850, 640), (230, 900), (850, 900))
    for k in n:
        x, y = pos[k]; a = .05+(k-n[0])*.2
        obj(s, lambda c, k=k, x=x, y=y, a=a: scaled(c, x, y, s.at(a), lambda c2: items[k](c2, x, y))); tag(cr, x, y+130, labels[k], '#1C2438', 30, k=s.at(a+.05))

@shot(132, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.08, 540, 750); answer(s, (0,)); cr = s.cr
    hanh(s, 540, F+40, 165, 'glad', 'present', say=True)
    tag(cr, 540, 720, 'hàng nghìn quyết định mua bán', '#C8202C', 46, k=s.at(.4))

@shot(133, sfx='pop@.05 pop@.25 pop@.45 pop@.65')
def _(s):
    s.cam(1.0, 1.06); answer(s, (1, 2, 3, 4))
    hanh(s, 540, F+100, 125, 'glad', 'explain', say=True)

@shot(134, sfx='thump@.25 thump@.45 thump@.65')
def _(s):
    cr = S(s, 'wine')
    for k, (lab, x) in enumerate((('một người', 200), ('một nhóm', 540), ('một ngân hàng', 880))):
        obj(s, lambda c, k=k, x=x: (silhouette(c, x, 850, .65) if k == 0 else [silhouette(c, x+j*75, 850, .45) for j in (-1, 0, 1)] if k == 1 else bank_box(c, x, 700, 260)), .2)
        tag(cr, x, 950, lab, '#1C2438', 36, k=s.at(.05+k*.15)); cross_mark(cr, x, 680, 110, s.at(.3+k*.18))
    head_tag(cr, 'không ai tự quyết định giá vàng', s.at(.1), y=290, size=46)
    hanh(s, 540, F+120, 115, 'serious', 'stop', say=True)

@shot(135, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (bank_box(c, 540, 600, 420), clock(c, 540, 870, 100, 10.5, 30)))
    head_tag(cr, 'có ngân hàng điều hành đấu giá', s.at(.05), '#1C2438', 300, 44)
    ex(s, pose='point_up')

@shot(136, sfx='coins@.25 fall@.7')
def _(s):
    cr = S(s, 'plum')
    act(s, OFFICIAL, 250, 1000, 115, 'calm', 'hold', prop=lambda c: gold_bar(c, 250, chest(1000, 115)+50, 130, ''))
    tag(cr, 250, 470, 'NHTW mua đều', '#2A5A3A', 36, k=s.at(.05))
    obj(s, lambda c: line_chart(c, 520, 560, 500, 380, [2, 2.2, 3.4, 1.8, 2.6], s.ramp(.45, .9), '#FF8A6A'))
    tag(cr, 770, 470, 'quỹ lớn: chao đảo vài ngày', '#8A2A30', 34, k=s.at(.5))
    ex(s, pose='present')

@shot(137, sfx='thump@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: globe(c, 540, 640, 330, s.t*.7))
    for k, (who, x, y) in enumerate(((BOSS, 180, 450), (OFFICIAL, 920, 500), (SON, 540, 1300))):
        act(s, who, x, y, 70, 'worry', 'hang', seed=k, shadow=False)
    head_tag(cr, 'không bên nào đủ lớn để thay cả thị trường', s.at(.2), '#1C2438', 1120, 38)

def take(cr, k_on, ks):
    for j, lab in enumerate(('1. Giá chuẩn là kết quả đấu giá', '2. Cung khó tăng nhanh → nhìn phía cầu', '3. Lãi suất, đô la, NHTW, tâm lý', '4. Không ai biết chắc giá đi đâu')):
        if j < k_on:
            def row(c, j=j, lab=lab): box(c, 60, 250+j*160, 960, 128, '#FBF7EA', 26, 7); text(c, lab, 540, 332+j*160, 44, '#1C2A68', maxw=890)
            scaled(cr, 540, 314+j*160, ks.get(j, 1), row)

@shot(138, sfx='pop@.3 pop@.45 pop@.6 pop@.75')
def _(s):
    cr = S(s, 'stage')
    head_tag(cr, 'BỐN ĐIỀU MANG THEO', s.at(.05), '#1C2438', 280, 56)
    for k in range(4): tag(cr, 210+k*220, 660, str(k+1), '#C8202C', 90, k=s.at(.3+k*.15))
    ex(s, R=150, fy=F+60, pose='present', face='glad')

@shot(139, sfx='pop@.1 ding@.6')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'stage'); cr = s.cr
    take(cr, 1, {0: s.at(.05)})
    auction(s, s.ramp(.2, .8), s.u > .8) if False else None
    obj(s, lambda c: (bank_box(c, 310, 700, 320), bank_box(c, 770, 700, 320)))
    check_mark(cr, 540, 690, 90, s.at(.5))
    ex(s, pose='point_up', R=110, fy=F+100)

@shot(140, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'green'); cr = s.cr
    take(cr, 2, {1: s.at(.05)})
    obj(s, lambda c: (poly(c, [(120, 950), (300, 650), (480, 950)], '#8A7A6A', 9), gold_bar(c, 300, 980, 110, '')))
    for k, who in enumerate((WOMAN, SON, OFFICIAL)): act(s, who, 620+k*170, 1040, 68, 'glad', 'wave', seed=k)
    ex(s, pose='point_r', R=105, fy=F+110)

@shot(141, sfx='pop@.05 pop@.35 pop@.55 pop@.75')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'plum'); cr = s.cr
    take(cr, 3, {2: s.at(.05)})
    for k, (lab, x) in enumerate((('%', 180), ('$', 420), ('NHTW', 660), ('tâm lý', 900))):
        obj(s, lambda c, x=x, lab=lab, k=k: scaled(c, x, 900, s.at(.2+k*.18), lambda c2: (ell(c2, x, 900, 105, 105, '#1C2438', 8), text(c2, lab, x, 925, 66 if k < 2 else 42, '#FFD97A'))))
    ex(s, pose='present', R=110, fy=F+100)

@shot(142, sfx='thump@.45')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'wine'); cr = s.cr
    take(cr, 3, {})
    pts = [(180, 900), (420, 900), (660, 900), (900, 900)]
    for k in range(3):
        a, b = pts[k], pts[k+1]; brk = s.u > .2+k*.15
        line(cr, [a, (mix(a[0], b[0], .35 if brk else 1), a[1]-(40 if brk else 0))], '#FFD97A', 10);
        if brk: line(cr, [(mix(a[0], b[0], .65), b[1]+40), b], '#FFD97A', 10)
    for x, y in pts: ell(cr, x, y, 60, 60, '#1C2438', 8)
    tag(cr, 540, 1080, 'mối quan hệ không cố định', '#8A2A30', 46, k=s.at(.5))
    ex(s, pose='shrug', face='flat', R=100, fy=F+140)

@shot(143, sfx='pop@.1 thump@.6')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'stage'); cr = s.cr
    take(cr, 4, {3: s.at(.05)})
    act(s, SON, 540, F+120, 112, 'glad' if s.u < .55 else 'calm', 'point_up' if s.u < .55 else 'shrug', say=True)
    bubble(cr, 540, 960, 520, 150, (540, 1060), s.at(.3))
    if s.u > .32: text(cr, '"Tôi biết chắc!"', 540, 980, 46, '#2A2A48')
    cross_mark(cr, 540, 960, 90, s.at(.6))

@shot(144)
def _(s):
    s.cam(1.3, 1.4, 540, 950); stage(s, 'plum'); cr = s.cr
    ex(s, 540, F, 180, 'serious', 'stop')
    tag(cr, 540, 500, 'KHÔNG phải lời khuyên đầu tư', '#8A2A30', 46, k=s.at(.05))

@shot(145, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.15, 540, 950); shop(s)
    hanh(s, 700, F, 175, 'think', 'think', yaw=-15)
    act(s, LAN, 270, F, 165, 'worry', 'point_r', yaw=35, seed=1, say=True)
    qmark(s.cr, 450, 640, 200, s.at(.4))
    head_tag(s.cr, 'câu hỏi chị Hạnh thường gặp', s.at(.1), '#1C2438', 300, 44)

@shot(146, sfx='pop@.2 pop@.6')
def _(s):
    s.cam(1.0, 1.06); shop(s, False); cr = s.cr
    bar(cr, 320, 1000, 250, 560, '#C8922A', 'giá trên tường (đồng)', '', s.ramp(.05, .35))
    bar(cr, 760, 1000, 250, 480, '#3A72B0', 'thế giới quy đổi', '', s.ramp(.35, .65))
    head_tag(cr, 'sao lại cao hơn?', s.at(.65), y=290)
    hanh(s, 540, F+140, 100, 'think', 'think', look=(0, -1))

@shot(147, sfx='thump@.3 thump@.65')
def _(s):
    s.cam(1.0, 1.15, 640, 600); stage(s, 'wine'); cr = s.cr
    bar(cr, 320, 1000, 250, 560, '#C8922A', 'trong nước', '', 1)
    bar(cr, 760, 1000, 250, 470, '#3A72B0', 'thế giới quy đổi', '', 1)
    cr.rectangle(635, 440, 250, 90); cr.set_source_rgba(1, .25, .3, .35+.25*math.sin(s.t*8)); cr.fill_preserve(); cr.set_source_rgb(1, .45, .4); cr.set_dash([18, 12]); cr.set_line_width(8); cr.stroke(); cr.set_dash([])
    tag(cr, 540, 300, 'mười mấy, có lúc >20 triệu/lượng', '#C8202C', 46, k=s.at(.3))
    hanh(s, 540, F+140, 100, 'wow', 'cheek', look=(0, -1))

@shot(148, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 850); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: (box(c, 390, 560, 300, 200, '#C8202C', 24, 8), text(c, '+ ?', 540, 700, 120, '#FFFFFF')))
    obj(s, lambda c: silhouette(c, mix(1300, 850, s.ramp(.1, .5)), 1150, .9), .2)
    head_tag(cr, 'ai đã cộng thêm khoản ấy?', s.at(.25), '#1C2438', 320)
    hanh(s, 260, F+90, 130, 'doubt', 'think', yaw=15)

@shot(149, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: (box(c, 100, 320, 880, 660, '#1C2438', 40, 9), gold_bar(c, 330, 620, 300, 'trong nước'), globe(c, 750, 600, 140, s.t), text(c, '≠', 540, 650, 130, '#FF8A6A')))
    text(cr, 'TẬP TIẾP THEO', 540, 400, 44, '#FFD97A')
    text(cr, 'Vì sao giá vàng trong nước', 540, 860, 56, '#FFFFFF', maxw=820); text(cr, 'khác giá vàng thế giới?', 540, 935, 56, '#FFFFFF', maxw=820)
    ex(s, pose='point_up', face='glad', R=110, fy=F+110)

outro(shot, 150, EXPERT, HANH)
