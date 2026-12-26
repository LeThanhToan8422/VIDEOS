"""ep33 'Vì sao giá vàng trong nước có thể khác giá thế giới?' (beats 1-72; 73-146 in ep33b).
Layout rule: information above y=1000, narrator small at the bottom. Quân is a fictional character."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500
MOM = person(LAN, top='#7A4A6A')
FRIEND = person(WOMAN, top='#C8707A')

def obj(s, fn, sh=.34): lit(s, fn, sh)
def quan(s, x=540, fy=F, R=165, face='calm', pose='hang', **kw): act(s, QUAN, x, fy, R, face, pose, **kw)
def ex(s, x=540, fy=F+100, R=122, face='calm', pose='explain', **kw): kw.setdefault('say', True); act(s, EXPERT, x, fy, R, face, pose, **kw)
def S(s, kind='stage', z=(1.0, 1.1), f=(540, 960), **kw): s.cam(z[0], z[1], *f); stage(s, kind, **kw); return s.cr
def head_tag(cr, s_, k, c='#1C2438', y=290, size=48): tag(cr, 540, y, s_, c, size, k=k)

def panel(s, x, y, w, h, head, big, c='#1C2438', bc='#FFD97A', size=96, k=1.):
    """a dark number card"""
    def d(cr):
        box(cr, x-w/2, y-h/2, w, h, c, 28, 8)
        text(cr, head, x, y-h/2+58, 40, '#C8D8F0', maxw=w-40)
        text(cr, big, x, y+h/2-44, size, bc, maxw=w-40)
    obj(s, lambda cr: scaled(cr, x, y, k, d))

def sjc(cr, x, y, w=300): gold_bar(cr, x, y, w, 'SJC')

def price_phone(s, x, y, head, big, small='', w=520, h=640, k=1.):
    def scr(cr, sx, sy, sw, sh):
        box(cr, sx, sy, sw, 90, '#A81E24', 0, 0); text(cr, head, x, sy+62, 36, '#FFD97A', maxw=sw-24)
        text(cr, big, x, sy+sh*.52, 92, '#1C2438', maxw=sw-30)
        if small: text(cr, small, x, sy+sh*.68, 36, '#54506A', maxw=sw-30)
        for j in range(3): box(cr, sx+30, sy+sh*.76+j*34, sw-60-j*60, 16, '#C8CCD8', 8, 0)
    obj(s, lambda cr: scaled(cr, x, y, k, lambda c: phone(c, x, y, w, h, scr)))

def bridge(s, flow=1., wide=False, t_k=1.):
    """narrow bridge: people queue to cross, a toll sign = the premium"""
    cr = s.cr
    sea(cr, s.t, 880, amp=16)
    wd = 200 if wide else 90
    obj(s, lambda c: (box(c, -40, 760, 280, 500, '#6A5438', 10, 7), box(c, 840, 760, 300, 500, '#6A5438', 10, 7),
                      box(c, 220, 790-wd/2, 640, wd, '#B8803E', 10, 8)), .25)
    for k in range(5 if wide else 7):
        v = (s.t*(.12 if wide else .04)*flow+k/(5 if wide else 7)) % 1
        x = mix(-20, 1100, v) if wide else (mix(-20, 320, v*2) if v < .5 else mix(320, 1100, (v-.5)*2))
        act(s, (MAN, WOMAN, SON)[k % 3], x, 780+(18 if wide and k % 2 else 0), 34, 'worry' if not wide else 'glad', legs='walk', yaw=75, seed=k*.7, shadow=False)

W26 = [4300, 4900, 5600, 5100, 4700, 4400, 4500, 4100, 3900, 3600]

# ---------------------------------------------------------------- part 1: the question
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); street(s); cr = s.cr
    quan(s, 540, F+40, 180, 'glad', 'wave' if s.u > .45 else 'hang', walk=(-160, 0, .35))
    tag(cr, 540, 400, 'anh Quân, 30 tuổi', '#1C2438', 56, k=s.at(.3))
    tag(cr, 540, 540, 'kế toán · Hà Nội · sắp cưới', '#C8202C', 40, k=s.at(.6))

@shot(2)
def _(s):
    s.cam(1.3, 1.42, 540, 930); office(s); cr = s.cr
    quan(s, 540, F, 180, 'happy', 'explain')
    tag(cr, 540, 560, 'nhân vật giả định', '#1C2438', 42, k=s.at(.1))

@shot(3, sfx='pop@.1 click@.8')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    act(s, MOM, 760, F+40, 150, 'serious', 'point_up', yaw=-30, say=s.u < .55)
    quan(s, 300, F+40, 155, 'calm' if s.u < .6 else 'think', 'hang' if s.u < .7 else 'phone', yaw=30,
         prop=(lambda c: phone_back(c, 300, chest(F+40, 155)+70, 110, 180)) if s.u >= .7 else None)
    bubble(cr, 540, 500, 800, 230, (720, 790), s.at(.08))
    if s.at(.08) > .8:
        text(cr, '"Nhà mình phải có', 540, 480, 52, '#2A2A48'); text(cr, 'một lượng vàng cho đám cưới."', 540, 560, 48, '#A81E24', maxw=740)

@shot(4, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.12, 540, 700); home(s, night=True)
    price_phone(s, 540, 650, 'VÀNG MIẾNG SJC · bán ra', '≈134', 'triệu đồng / lượng', 600, 720)
    big_hand(s.cr, (330, 1060), -1.0, QUAN['skin'], 'grip', 1, k=1.6)
    quan(s, 860, F+130, 100, 'think', 'hang', look=(-.6, -.6))

@shot(5, sfx='click@.2 ding@.6')
def _(s):
    cr = S(s, 'night')
    price_phone(s, 290, 640, 'SJC trong nước', '≈134', 'triệu / lượng', 420, 560)
    price_phone(s, 790, 640, 'vàng THẾ GIỚI', '≈3.600', 'đô la / ounce', 420, 560, s.at(.45))
    quan(s, 540, F+120, 115, 'think', 'phone', prop=lambda c: phone_back(c, 540, chest(F+120, 115)+55, 80, 130))

@shot(6, sfx='scratch@.1 scratch@.5')
def _(s):
    s.cam(1.0, 1.08); home(s, night=True); cr = s.cr
    obj(s, lambda c: card(c, 540, 600, 800, 560))
    for k, (ln, at) in enumerate((('ounce → lượng', .05), ('đô la → đồng', .3), ('rồi trừ đi...', .6))):
        if s.u > at: text(cr, ln, 540, 470+k*140, 66, '#2A2A48')
    quan(s, 540, F+120, 118, 'think', 'think', look=(0, -1))

@shot(7, sfx='thump@.25')
def _(s):
    s.cam(1.25, 1.55, 540, 900); home(s, night=True); cr = s.cr
    quan(s, 540, F, 190, 'shock' if s.u > .25 else 'think', 'cheek' if s.u > .25 else 'think')
    qmark(cr, 850, 620, 200, s.at(.4))

@shot(8, sfx='ding@.5')
def _(s):
    cr = S(s, 'stage')
    panel(s, 540, 620, 760, 380, 'vàng thế giới quy đổi', '113 – 118', size=150, k=s.at(.1))
    text(cr, 'triệu đồng một lượng', 540, 900, 46, '#FFFFFF', a=1 if s.u > .45 else 0)
    quan(s, 540, F+110, 118, 'wow', 'hang', look=(0, -1))

@shot(9, sfx='rise@.1 pop@.55 ding@.75')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    base = 1000
    obj(s, lambda c: (bar(c, 300, base, 250, 560, '#C8922A', 'trong nước', '≈134', s.ramp(.05, .4)),
                      bar(c, 780, base, 250, 560*.86, '#3A8AD0', 'thế giới quy đổi', '113–118', s.ramp(.2, .55))))
    line(cr, [(420, base-560), (900, base-560)], '#FFFFFF', 6, s.ramp(.5, .6), [18, 14])
    tag(cr, 620, 330, 'chênh ≈16 đến hơn 20 triệu', '#C8202C', 46, k=s.at(.65))
    quan(s, 540, F+130, 105, 'worry', 'shrug', say=False)

@shot(10, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (sjc(c, 290, 660, 330), gold_bar(c, 790, 660, 330, '999,9')))
    text(cr, '=', 540, 700, 140, '#FFD97A')
    tag(cr, 290, 850, 'trong nước', '#1C2438', 38, k=s.at(.1)); tag(cr, 790, 850, 'thế giới', '#1C2438', 38, k=s.at(.25))
    head_tag(cr, 'cùng kim loại, cùng độ tinh khiết', s.at(.45), y=420, size=44)
    quan(s, 540, F+120, 115, 'think', 'present')

@shot(11, sfx='thump@.2')
def _(s):
    cr = S(s, 'plum', (1.0, 1.15), (540, 900))
    obj(s, lambda c: (sjc(c, 290, 720, 300), gold_bar(c, 790, 720, 300, '999,9')))
    tag(cr, 290, 560, '134', '#C8202C', 80, k=s.at(.05)); tag(cr, 790, 560, '113–118', '#2F6AA8', 64, k=s.at(.15))
    qmark(cr, 540, 500, 240, s.at(.4))
    quan(s, 540, F+60, 135, 'doubt', 'shrug')

@shot(12, sfx='pop@.3 coins@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 850); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: silhouette(c, 790, 1060), .2)
    for k in range(6):
        v = (s.u*1.5+k/6) % 1
        coin(cr, mix(230, 760, v), 760-math.sin(v*math.pi)*240, 40, '₫')
    quan(s, 230, F-60, 140, 'worry', 'give', yaw=30)
    head_tag(cr, 'ai hưởng khoản chênh?', s.at(.15), '#8A2A30', 290)

@shot(13, sfx='fall@.3 thump@.8')
def _(s):
    cr = S(s, 'wine')
    d = s.ramp(.3, .8)
    obj(s, lambda c: (bar(c, 540, 1000, 300, 340, '#3A8AD0', 'vàng thế giới'), box(c, 390, 1000-340-190*(1-d), 300, max(2, 190*(1-d)), '#E8502A', 10, 6)))
    text(cr, 'khoản chênh', 540, 1000-440-190*(1-d)+40, 44, '#FFB0A0')
    arrow(cr, (800, 480), (800, 700), '#FF6A5A', 30, d)
    head_tag(cr, 'nếu một ngày nó biến mất?', s.at(.05), y=300)
    quan(s, 180, F+100, 115, 'shock' if s.u > .55 else 'worry', 'cheek')

@shot(14, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (sjc(c, 540, 680, 480),))
    qmark(cr, 850, 530, 220, s.at(.25)); qmark(cr, 230, 560, 160, s.at(.45))
    head_tag(cr, 'thị trường vàng Việt Nam', s.at(.1), '#C8202C', 340)
    ex(s, face='glad', pose='present')

@shot(15, sfx='pop@.2 pop@.45 pop@.75')
def _(s):
    cr = S(s, 'green')
    head_tag(cr, 'đi từng bước', s.at(0), y=260)
    for k, (lab, at) in enumerate((('1 · tính chênh cho đúng', .1), ('2 · vì sao có chênh', .45))):
        tag(cr, 540, 450+k*190, lab, '#24443A' if k else '#C8202C', 50, k=s.at(at), w=820)
    ex(s, pose='point_up')

@shot(16, sfx='pop@.1 pop@.45')
def _(s):
    cr = S(s, 'green')
    for k, (lab, at) in enumerate((('1 · tính chênh cho đúng', 0), ('2 · vì sao có chênh', 0), ('3 · nhà nước đã làm gì', .05), ('4 · người mua như anh Quân', .4))):
        tag(cr, 540, 330+k*170, lab, '#C8202C' if k == (3 if s.u > .4 else 2) else '#24443A', 46, k=s.at(at), w=820)
    quan(s, 300, F+110, 115, 'glad', 'point_up')
    ex(s, 790, pose='point_l')

# ---------------------------------------------------------------- part 2: compare correctly
@shot(17, sfx='click@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: scale(c, math.sin(s.t*2)*.08*(1-s.ramp(.4, .9)), lambda c2, x, y: gold_bar(c2, x, y, 180, 'SJC'), lambda c2, x, y: coin(c2, x, y-40, 70, '$'), 540, 500, 290))
    head_tag(cr, 'so sánh đúng trước đã', s.at(.1), y=300)
    ex(s, 940, F+130, 100, 'serious', 'point_l')

@shot(18, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine', (1.0, 1.15), (540, 900))
    obj(s, lambda c: card(c, 540, 600, 760, 420))
    text(cr, '1 lượng − 1 ounce = ?', 540, 520, 70, '#2A2A48', maxw=690)
    cross_mark(cr, 540, 690, 100, s.at(.4))
    head_tag(cr, 'chỗ nhiều người tính sai', s.at(.1), '#C8202C', 300)
    quan(s, 540, F+100, 125, 'worry', 'think')

@shot(19, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (globe(c, 540, 500, 180, s.t), coin(c, 540, 830, 100, '$')))
    tag(cr, 540, 960, '1 ounce troy ≈ 31,1 gam', '#C8202C', 54, k=s.at(.55))
    ex(s, R=105, fy=F+130, pose='point_up')

@shot(20, sfx='ding@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (sjc(c, 540, 640, 460),))
    tag(cr, 540, 420, 'Ở Việt Nam: tính theo LƯỢNG', '#1C2438', 46, k=s.at(.05))
    tag(cr, 540, 900, '1 lượng = 37,5 gam', '#C8202C', 62, k=s.at(.5))
    ex(s, pose='point_up')

@shot(21, sfx='pop@.2 pop@.55 ding@.7')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (scaled(c, 280, 660, s.at(.05), lambda c2: gold_bar(c2, 280, 660, 320, '37,5 g')),
                      coin(c, 700, 660, 100, '31,1'), coin(c, 930, 660, 45, '+')))
    text(cr, '=', 500, 690, 100, '#FFD97A')
    head_tag(cr, '37,5 ÷ 31,1 ≈ 1,2', s.at(.35), '#1C2438', 380, 68)
    tag(cr, 540, 920, '1 lượng ≈ 1,2 ounce', '#C8202C', 62, k=s.at(.65))
    ex(s, face='glad', pose='present')

@shot(22, sfx='click@.2 click@.45 ding@.7')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: card(c, 540, 620, 860, 560, '#24443A'))
    for k, (ln, at, c) in enumerate((('giá thế giới: 3.600 $/ounce', .05, '#FFFFFF'), ('× 1,2 ounce', .3, '#FFFFFF'), ('≈ 4.340 $ một lượng', .65, '#FFD97A'))):
        if s.u > at: text(cr, ln, 540, 470+k*160, 60 if k < 2 else 74, c, maxw=800)
    ex(s, pose='point_up')

@shot(23, sfx='click@.2 ding@.65')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: card(c, 540, 620, 860, 560, '#24443A'))
    for k, (ln, at, c) in enumerate((('4.340 $', 0, '#FFFFFF'), ('× 26.000 đồng (ví dụ)', .2, '#FFFFFF'), ('≈ 113 triệu đồng', .65, '#FFD97A'))):
        if s.u > at: text(cr, ln, 540, 470+k*160, 60 if k < 2 else 80, c, maxw=800)
    quan(s, 540, F+110, 115, 'wow' if s.u > .65 else 'think', 'think')

@shot(24, sfx='pop@.3')
def _(s):
    cr = S(s, 'wine')
    head_tag(cr, 'chọn tỷ giá nào?', s.at(.1), y=330, size=64)
    for k, lab in enumerate(('tỷ giá A', 'tỷ giá B')):
        panel(s, 290+k*500, 640, 420, 300, lab, ('?', '?')[k], size=150, k=s.at(.2+k*.2))
    quan(s, 540, F+80, 130, 'doubt', 'shrug')

@shot(25, sfx='pop@.2 pop@.45')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (bank(c) if False else None))
    panel(s, 290, 540, 440, 330, 'tỷ giá ngân hàng', '?', size=130, k=s.at(.1))
    panel(s, 790, 540, 440, 330, 'tỷ giá tự do', '?', size=130, k=s.at(.4))
    for k, v in enumerate(('số này', 'số khác')): tag(cr, 290+k*500, 860, '→ '+v, '#C8202C', 48, k=s.at(.65+k*.1))
    ex(s, pose='present')

@shot(26, sfx='pop@.15 pop@.5')
def _(s):
    s.cam(1.0, 1.08); home(s, night=True); cr = s.cr
    obj(s, lambda c: (doc(c, 290, 660, 400, 'BÁO A', ('chênh ≈16 triệu',)), doc(c, 790, 660, 400, 'BÁO B', ('chênh hơn 20 triệu',))))
    quan(s, 540, F+110, 118, 'think', 'shrug', look=(math.sin(s.t*2), -.6))

@shot(27, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: calendar(c, 260, 520, 340, 'THÁNG', '12/2026'))
    obj(s, lambda c: (line(c, [(470, 700), (1000, 700)], '#FFFFFF', 10),))
    for x, lab in ((540, '16'), (920, '21')):
        ell(cr, x, 700, 26, 26, '#FFD97A', 6); text(cr, lab, x, 790, 54, '#FFFFFF')
    ell(cr, 730+math.sin(s.t*2.4)*190, 700, 34, 34, '#E8303A', 7)
    text(cr, 'chênh (triệu/lượng)', 740, 620, 40, '#C8D8F0')
    ex(s, pose='point_up')

@shot(28, sfx='pop@.5')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (doc(c, 540, 660, 480, 'KHOẢN CHÊNH', ('đang tính',), 'CHƯA THUẾ, PHÍ', s.ramp(.45, .6)),))
    head_tag(cr, 'còn một điều cần để ý', s.at(.05), y=280)
    ex(s, face='serious', pose='stop')

@shot(29, sfx='rise@.1 fall@.4 rise@.7')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: line_chart(c, 90, 390, 900, 470, [3, 3.6, 3.1, 4, 3.3, 3.9, 2.8, 3.5, 3.2], s.u, '#8FE8B0'))
    panel(s, 540, 970, 520, 170, 'khoản chênh', f'≈{16+int(s.t*5) % 6} triệu', size=66)
    head_tag(cr, 'giá thế giới đổi từng giây (minh họa)', s.at(.05), y=290, size=42)
    quan(s, 540, F+150, 100, 'wow', 'hang', look=(0, -1))

@shot(30, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: (bar(c, 300, 1000, 250, 560, '#C8922A', 'trong nước'), bar(c, 780, 1000, 250, 470, '#3A8AD0', 'thế giới quy đổi')))
    arrow(cr, (540, 440), (540, 530), '#FF6A5A', 24, s.ramp(.3, .5))
    tag(cr, 540, 330, 'cao hơn một khoản đáng kể', '#C8202C', 48, k=s.at(.55))
    ex(s, R=100, fy=F+130, pose='point_up')

@shot(31, sfx='pop@.3')
def _(s):
    cr = S(s, 'past')
    for k, y_ in enumerate(('2012', '2025', '2026')):
        obj(s, lambda c, k=k, y_=y_: scaled(c, 220+k*320, 640, s.at(.1+k*.2), lambda c2: calendar(c2, 220+k*320, 640, 270, 'NĂM', y_)))
    head_tag(cr, 'không phải chuyện mới', s.at(.05), y=380)
    ex(s, face='flat', pose='present')

# ---------------------------------------------------------------- part 3: supply
@shot(32, sfx='pop@.45')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: well(c, 540, 1000, 460, .25+.1*math.sin(s.t), s.t))
    tag(cr, 540, 380, 'bắt đầu từ NGUỒN CUNG', '#C8202C', 56, k=s.at(.4))
    ex(s, 200, F+110, 110, 'calm', 'point_r')

@shot(33, sfx='thump@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 750, 470, 'NGHỊ ĐỊNH 24', ('năm 2012', 'quản lý hoạt động', 'kinh doanh vàng'), 'BAN HÀNH', s.ramp(.55, .65)))
    act(s, OFFICIAL, 880, F+100, 120, 'serious', 'point_l', yaw=-25)

@shot(34, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 850); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: (factory(c, 540, 900, 520),))
    smoke(cr, 668, 410, s.t)
    obj(s, lambda c: (lock(c, 540, 860, 190),), .3)
    tag(cr, 540, 290, 'Nhà nước độc quyền SẢN XUẤT vàng miếng', '#C8202C', 42, k=s.at(.5))
    act(s, OFFICIAL, 180, F+110, 115, 'serious', 'cross')

@shot(35, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    sea(cr, s.t, 820, amp=20)
    obj(s, lambda c: (boat(c, 330+math.sin(s.t)*20, 790, 340, False), gold_bar(c, 330+math.sin(s.t)*20, 700, 180, ''), box(c, 720, 420, 60, 560, '#8A90A8', 10, 7)))
    for k in range(3): obj(s, lambda c, k=k: box(c, 620, 500+k*130, 260, 50, '#E8303A' if k % 2 == 0 else '#FFF4EC', 10, 7), .15)
    head_tag(cr, 'độc quyền XUẤT, NHẬP vàng nguyên liệu', s.at(.2), '#C8202C', 310, 42)
    act(s, OFFICIAL, 850, F+100, 118, 'serious', 'stop', yaw=-20)

@shot(36, sfx='ding@.4 pop@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    obj(s, lambda c: (scaled(c, 540, 800, s.at(.4), lambda c2: sjc(c2, 540, 800, 520)),))
    tag(cr, 540, 1020, 'vàng miếng chủ yếu mang thương hiệu SJC', '#1C2438', 40, k=s.at(.65))
    act(s, OFFICIAL, 540, F+130, 108, 'calm', 'present')

@shot(37, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    act(s, OFFICIAL, 300, F, 165, 'serious', 'explain', yaw=20)
    quan(s, 800, F, 160, 'think', 'think', yaw=-25, seed=1)
    bubble(cr, 540, 560, 720, 200, (370, 800), s.at(.15))
    if s.at(.15) > .8: text(cr, 'mục tiêu: có lý do kinh tế', 540, 578, 50, '#2A2A48', maxw=660)
    tag(cr, 540, 330, 'theo cách giải thích của nhà quản lý', '#1C2438', 40, k=s.at(.05))

@shot(38, sfx='coins@.2 pop@.6')
def _(s):
    past_market(s); s.cam(1.0, 1.06); cr = s.cr
    act(s, OLDMAN, 280, F+40, 150, 'glad', 'give', yaw=35)
    act(s, WOMAN, 800, F+40, 150, 'calm', 'take', yaw=-35, seed=1)
    obj(s, lambda c: ring(c, mix(430, 650, s.ramp(.15, .55)), 1010, 55))
    head_tag(cr, 'trước đó: dùng vàng như tiền', s.at(.05), y=290)
    tag(cr, 540, 560, 'căn nhà: 30 cây vàng (minh họa)', '#8A5A08', 44, k=s.at(.55))

@shot(39, sfx='fall@.35')
def _(s):
    cr = S(s, 'past')
    tag(cr, 540, 290, '"VÀNG HÓA"', '#C8202C', 90, k=s.at(.05))
    obj(s, lambda c: scale(c, -.3*s.ramp(.25, .7), lambda c2, x, y: gold_bar(c2, x, y, 200, ''), lambda c2, x, y: note(c2, x, y-20, 210, '#7FBF8A', 'VND'), 540, 520, 290))
    ex(s, 940, F+130, 100, 'serious', 'point_l')

@shot(40, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: (house(c, 190, 800, 260), globe(c, 870, 620, 170, s.t)))
    for k in range(5):
        v = (s.u*1.4+k/5) % 1
        note(cr, mix(280, 800, v), 560-math.sin(v*math.pi)*200, 130, label='$', rot=v-.5)
    for k in range(3):
        v = (s.u*1.2+k/3) % 1
        gold_bar(cr, mix(800, 280, v), 840+math.sin(v*math.pi)*90, 110, '')
    head_tag(cr, 'nhập vàng ồ ạt → ngoại tệ chảy ra', s.at(.2), y=290, size=42)
    ex(s, face='worry', pose='present')

@shot(41, sfx='pop@.2 pop@.45')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    act(s, OFFICIAL, 540, F, 165, 'serious', ((-1.2, .1, 'grip', 195), (1.2, .1, 'grip', -15)))
    tag(cr, 250, 620, 'vàng hóa', '#8A5A08', 50, k=s.at(.2)); tag(cr, 830, 620, 'tỷ giá', '#2F6AA8', 50, k=s.at(.45))
    head_tag(cr, 'nhà nước muốn kiểm soát cả hai', s.at(.05), y=330, size=44)

@shot(42, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (box(c, 420, 420, 240, 130, '#8A90A8', 16, 8), box(c, 500, 540, 80, 130, '#8A90A8', 6, 7)))
    for k in range(3):
        v = (s.t*.35+k/3) % 1; gold_bar(cr, 540, mix(690, 930, v), 90, '')
    obj(s, lambda c: basket(c, 540, 1000, 340, 0))
    head_tag(cr, 'siết nguồn cung → có hệ quả', s.at(.2), y=300)
    ex(s, 190, F+110, 108, 'serious', 'point_up')

@shot(43, sfx='click@.4')
def _(s):
    cr = S(s, 'stage')
    goldshop(s, sign='QUẦY VÀNG MIẾNG')
    obj(s, lambda c: card(c, 540, 720, 640, 360, '#1C2438'))
    sjc(cr, 540, 690, 240); text(cr, 'hàng mới: có hạn', 540, 850, 54, '#FFB0A0')
    tag(cr, 540, 480, 'đưa ra thị trường bị giới hạn', '#C8202C', 42, k=s.at(.2))
    act(s, CLERK, 540, F+100, 125, 'flat', 'shrug')

@shot(44, sfx='rise@.35 ding@.75')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='TIỆM VÀNG'); cr = s.cr
    glass_counter(cr, 1230)
    for k, who in enumerate((MAN, WOMAN, SON, DAUGHTER)):
        act(s, who, 160+k*250, 1260, 80, 'worry', 'cheer' if s.u > .3 and k % 2 else 'hang', seed=k)
    arrow(cr, (900, 800), (900, 420), '#FF6A5A', 36, s.ramp(.35, .75))
    tag(cr, 440, 520, 'cung ít, cầu cao → giá bị đẩy lên', '#C8202C', 40, k=s.at(.5))

@shot(45, sfx='pop@.3 coins@.7')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'stage'); cr = s.cr
    bridge(s)
    tag(cr, 540, 330, 'cầu hẹp: chỉ MỘT làn xe', '#1C2438', 52, k=s.at(.05))
    tag(cr, 540, 560, 'PHÍ CHỜ ĐỢI = khoản chênh', '#C8202C', 46, k=s.at(.65))
    ex(s, 540, F+140, 100, 'calm', 'point_up')

@shot(46, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    obj(s, lambda c: doc(c, 540, 700, 480, 'HỘI ĐỒNG VÀNG THẾ GIỚI', ('báo cáo nhu cầu vàng', 'mục: Việt Nam')))
    ex(s, 850, F+100, 118, 'calm', 'point_l')

@shot(47, sfx='rise@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: calendar(c, 220, 500, 300, 'NĂM', '2025'))
    panel(s, 700, 500, 600, 300, 'chênh có lúc vượt', '550 $', size=150, k=s.at(.5))
    text(cr, 'mỗi ounce', 700, 710, 42, '#FFFFFF', a=1 if s.u > .6 else 0)
    obj(s, lambda c: (sjc(c, 540, 900, 260),))
    tag(cr, 540, 1020, 'thiếu hụt vàng miếng SJC', '#C8202C', 44, k=s.at(.2))
    ex(s, R=100, fy=F+140, pose='point_up')

@shot(48, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.1); goldshop(s, sign='TIỆM VÀNG'); cr = s.cr
    head_tag(cr, 'giá cao kìm hãm người mua', s.at(.1), '#C8202C', 480)
    quan(s, mix(540, 330, s.ramp(.3, .8)), F, 160, 'sad', 'cross', yaw=mix(0, -35, s.ramp(.3, .8)))
    panel(s, 800, 760, 360, 230, 'một lượng', '≈134 tr', size=70)

@shot(49)
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 340, 660, 360, 460, '#1C2438'), factory(c, 340, 740, 250)))
    obj(s, lambda c: card(c, 740, 660, 360, 460, '#54506A'))
    text(cr, 'NGUỒN CUNG', 340, 520, 40, '#FFD97A'); qmark(cr, 740, 750, 260, s.at(.35))
    head_tag(cr, 'mới là một nửa câu chuyện', s.at(.1), y=320)
    ex(s, pose='present')

@shot(50, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 340, 660, 360, 460, '#1C2438'), factory(c, 340, 740, 250), card(c, 740, 660, 360, 460, '#8A2A30')))
    text(cr, 'NGUỒN CUNG', 340, 520, 40, '#FFD97A'); text(cr, 'NGƯỜI MUA', 740, 520, 44, '#FFFFFF')
    act(s, QUAN, 740, 860, 62, 'happy', 'wave', shadow=False)
    ex(s, pose='point_r')

# ---------------------------------------------------------------- part 4: the buyer
@shot(51, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); goldshop(s); cr = s.cr
    quan(s, 540, F-40, 165, 'think', 'think', walk=(-160, 0, .4))
    glass_counter(cr, 1270)
    head_tag(cr, 'nhìn vào người mua', s.at(.15), y=480)

@shot(52, sfx='pop@.35')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    act(s, CLERK, 800, F-60, 135, 'glad', 'give', yaw=-30)
    quan(s, 270, F-60, 145, 'doubt', 'stop', yaw=30)
    glass_counter(cr, 1270)
    obj(s, lambda c: gold_bar(c, 570, 1225, 210, '???'))
    qmark(cr, 560, 640, 220, s.at(.45))

@shot(53, sfx='click@.3 click@.55 click@.75')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'wine'); cr = s.cr
    for k, lab in enumerate(('tiệm ở Hà Nội', 'tiệm ở Đà Nẵng', 'tiệm ở Cà Mau')):
        x = 200+k*340
        obj(s, lambda c, x=x: (box(c, x-140, 420, 280, 300, '#A81E24', 18, 7), poly(c, [(x-160, 430), (x, 330), (x+160, 430)], '#C8922A', 7)))
        sjc(cr, x, 580, 170); tag(cr, x, 760, lab, '#1C2438', 28, k=s.at(.05+k*.15))
        check_mark(cr, x, 660, 46, s.at(.35+k*.18))
    head_tag(cr, 'bán lại: không cân, không thử', s.at(.55), '#1C2438', 940, 42)
    quan(s, 540, F+140, 100, 'happy', 'present')

@shot(54, sfx='ding@.5')
def _(s):
    cr = S(s, 'past')
    for k, y_ in enumerate(('1990s', '2000s', '2010s', '2020s')):
        obj(s, lambda c, k=k: scaled(c, 180+k*240, 800, s.at(.05+k*.18), lambda c2: sjc(c2, 180+k*240, 800, 200)))
        tag(cr, 180+k*240, 920, y_, '#1C2438', 34, k=s.at(.1+k*.18))
    head_tag(cr, 'xây vị trí qua nhiều thập kỷ', s.at(.1), y=420)
    ex(s, face='glad', pose='present')

@shot(55, sfx='thump@.55')
def _(s):
    cr = S(s, 'stage', (1.0, 1.15), (540, 750), rgb=(1, .8, .4))
    obj(s, lambda c: (poly(c, [(330, 1000), (750, 1000), (660, 800), (420, 800)], '#8A6AA8', 8), sjc(c, 540, 700, 440)))
    for k, (x, y) in enumerate(((280, 560), (800, 560), (540, 480))): sparkle(cr, x, y, 55, s.t+k)
    tag(cr, 540, 1040, 'gần như là tiêu chuẩn', '#C8202C', 54, k=s.at(.5))
    ex(s, R=95, fy=F+140, pose='point_up')

@shot(56, sfx='coins@.3 ding@.65')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    act(s, CLERK, 800, F-60, 135, 'happy', 'take', yaw=-30)
    quan(s, 280, F-60, 145, 'happy', 'give', yaw=30)
    glass_counter(cr, 1270)
    for k in range(3):
        v = (s.u*1.3+k/3) % 1; coin(cr, mix(420, 700, v), 1000-math.sin(v*math.pi)*130, 36, '₫')
    tag(cr, 540, 500, 'yên tâm + dễ bán lại', '#1C2438', 50, k=s.at(.3))
    tag(cr, 540, 660, 'THANH KHOẢN', '#C8202C', 60, k=s.at(.65))

@shot(57)
def _(s):
    s.cam(1.0, 1.1); goldshop(s, sign='TIỆM TRANG SỨC'); cr = s.cr
    obj(s, lambda c: necklace(c, 540, 420, 420))
    act(s, FRIEND, 540, F, 155, 'wow', 'heart')

@shot(58, sfx='pop@.3 pop@.55 ding@.75')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: (necklace(c, 290, 530, 340), necklace(c, 790, 530, 340)))
    text(cr, 'không tên', 290, 440, 46, '#C8D8F0'); text(cr, 'HIỆU QUEN', 790, 440, 52, '#FFD97A')
    tag(cr, 290, 880, 'giá 10', '#2F6AA8', 56, k=s.at(.3)); tag(cr, 790, 880, 'giá 12', '#C8202C', 56, k=s.at(.55))
    text(cr, '(ví dụ minh họa)', 540, 990, 34, '#FFFFFF')
    act(s, FRIEND, 540, F+110, 115, 'happy', 'point_r')

@shot(59, sfx='ding@.4')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: (ring(c, 540, 700, 170),))
    for k in range(3): sparkle(cr, 370+k*170, 560+(k % 2)*260, 40, s.t+k)
    tag(cr, 540, 400, 'vàng nhẫn tròn trơn', '#C8202C', 56, k=s.at(.15))
    tag(cr, 540, 960, 'thương hiệu khác', '#1C2438', 44, k=s.at(.5))
    ex(s, pose='point_up')

@shot(60, sfx='pop@.2 fall@.6')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (ring(c, 290, 700, 120), sjc(c, 790, 700, 320)))
    tag(cr, 290, 500, '99,99%', '#1C2438', 54, k=s.at(.1)); tag(cr, 790, 500, '99,99%', '#1C2438', 54, k=s.at(.2))
    tag(cr, 290, 920, 'thấp hơn một chút', '#2F6AA8', 40, k=s.at(.6)); tag(cr, 790, 920, 'cao hơn', '#C8202C', 44, k=s.at(.7))
    quan(s, 540, F+120, 110, 'think', 'present')

@shot(61, sfx='rise@.2 fall@.55')
def _(s):
    cr = S(s, 'stage')
    gap = 160+90*math.sin(s.u*7)
    obj(s, lambda c: (sjc(c, 540, 470, 300), ring(c, 540, 700+gap*.7, 90)))
    arrow(cr, (800, 500), (800, 700+gap*.7), '#FF6A5A', 24); arrow(cr, (800, 700+gap*.7), (800, 500), '#FF6A5A', 24)
    head_tag(cr, 'khoảng cách đổi theo độ khan hiếm', s.at(.1), y=290, size=42)
    ex(s, 220, F+110, 108, 'calm', 'point_r')

@shot(62, sfx='thump@.3 ding@.7')
def _(s):
    s.cam(1.0, 1.15, 540, 800); stage(s, 'night'); cr = s.cr
    for k, lab in enumerate(('nguồn cung', 'người mua', '?')):
        show = lab if (k < 2 or s.u < .7) else 'TỶ GIÁ'
        tag(cr, 540, 420+k*200, f'{k+1} · {show}', '#C8202C' if k == 2 else '#1C2438', 60, k=s.at(.05+k*.2), w=640)
    ex(s, face='glad', pose='point_up')

# ---------------------------------------------------------------- part 5: exchange rate
@shot(63, sfx='pop@.2')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (globe(c, 540, 660, 250, s.t), coin(c, 800, 850, 110, '$')))
    head_tag(cr, 'vàng thế giới định giá bằng ĐÔ LA', s.at(.1), y=300, size=42)
    ex(s, R=108, fy=F+130, pose='point_up')

@shot(64, sfx='click@.35 ding@.6')
def _(s):
    cr = S(s, 'green')
    panel(s, 540, 450, 560, 230, 'giá vàng (đô la)', '$', size=100)
    text(cr, '×', 540, 660, 130, '#FFD97A', a=1 if s.u > .25 else 0)
    panel(s, 540, 800, 560, 230, 'tỷ giá (đồng / đô la)', '₫/$', size=90, k=s.at(.35))
    tag(cr, 540, 1020, '= giá quy đổi bằng đồng', '#C8202C', 46, k=s.at(.65))
    quan(s, 150, F+140, 95, 'think', 'point_r')

@shot(65, sfx='fall@.3 rise@.6')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: (line(c, [(100, 560), (430, 560)], '#3A8AD0', 18), coin(c, 265, 460, 60, '$')))
    text(cr, 'vàng TG đứng yên', 265, 640, 36, '#C8D8F0')
    obj(s, lambda c: note(c, 770, mix(430, 620, s.ramp(.25, .55)), 260, '#7FBF8A', 'VND'))
    text(cr, 'đồng yếu đi', 770, 720, 40, '#C8D8F0')
    obj(s, lambda c: bar(c, 540, 1040, 220, 280*s.ramp(.55, .85)+2, '#C8922A'))
    tag(cr, 540, 300, 'giá vàng tính bằng ĐỒNG tăng', '#C8202C', 46, k=s.at(.65))
    ex(s, 180, F+130, 100, 'serious', 'point_r')

@shot(66, sfx='rise@.3 ding@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    obj(s, lambda c: line_chart(c, 120, 540, 840, 480, [25.19, 25.22, 25.3, 25.34, 25.45, 25.5, 25.58, 25.65, 25.72], s.ramp(.1, .7), '#FFD97A', lo=25.0, hi=25.9))
    tag(cr, 540, 620, 'tỷ giá trung tâm 2026: +hơn 2%', '#C8202C', 42, k=s.at(.55))
    act(s, OFFICIAL, 540, F+130, 105, 'calm', 'point_up')

@shot(67, sfx='ding@.4 thump@.5')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: calendar(c, 540, 500, 330, 'THÁNG 12/2026', 'giữa'))
    panel(s, 540, 850, 700, 280, 'kỷ lục · đồng / đô la', '≈25.700', size=120, k=s.at(.45))
    quan(s, 150, F+140, 95, 'wow', 'hang', look=(.8, -.8))
    ex(s, 930, F+140, 95, 'serious', 'point_l')

@shot(68, sfx='rise@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (bar(c, 300, 1000, 260, 440, '#3A8AD0', 'trung tâm', '≈25.700'),
                      bar(c, 760, 1000, 260, 540, '#C8922A', 'ngân hàng, tự do', 'hơn 26.000', s.ramp(.2, .6))))
    head_tag(cr, 'ngoài quầy còn cao hơn', s.at(.05), y=290)
    ex(s, R=90, fy=F+140, pose='point_up')

@shot(69, sfx='fall@.2 fall@.45')
def _(s):
    cr = S(s, 'stage')
    a, b = s.ramp(.15, .6), s.ramp(.15, .6)*.55
    obj(s, lambda c: (bar(c, 300, 1000, 250, 520*(1-.35*a), '#3A8AD0', 'thế giới ($)'), bar(c, 760, 1000, 250, 520*(1-.35*b), '#C8922A', 'trong nước (₫)')))
    arrow(cr, (300, 330), (300, 330+180*a), '#FF6A5A', 28, a); arrow(cr, (760, 330), (760, 330+100*a), '#FF6A5A', 28, a)
    head_tag(cr, 'trong nước có thể giảm ÍT hơn', s.at(.5), '#C8202C', 270, 44)
    quan(s, 540, F+140, 100, 'think', 'think')

@shot(70, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    obj(s, lambda c: (note(c, 540, 560, 420, '#7FBF8A', 'VND', math.sin(s.t*2)*.05),))
    arrow(cr, (830, 480), (830, 700), '#FF6A5A', 30, s.ramp(.35, .65))
    tag(cr, 540, 390, 'đồng yếu đi một chút', '#1C2438', 44, k=s.at(.3))
    quan(s, 540, F+40, 150, 'worry', 'hold', prop=lambda c: gold_bar(c, 540, chest(F+40, 150)+90, 180, ''))

@shot(71, sfx='pop@.3 ding@.6')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: (box(c, 120, 420, 840, 560, '#1E4A44', 40, 9), text(c, 'BÀN CỜ TỶ GIÁ', 540, 510, 58, '#FFD97A')))
    for k in range(3):
        x = 280+k*260; obj(s, lambda c, x=x, k=k: (coin(c, x, 700+math.sin(s.t*2+k)*40, 70, ('$', '₫', '$')[k]),), .3)
    sjc(cr, 540, 880, 220)
    quan(s, 540, F+90, 125, 'wow', 'present')

@shot(72)
def _(s):
    cr = S(s, 'stage')
    for k in range(3):
        obj(s, lambda c, k=k: scaled(c, 220+k*320, 680, s.at(.05+k*.2), lambda c2: tv(c2, 220+k*320, 680, 290, f'tập sau {k+1}')))
    head_tag(cr, 'sẽ nói kỹ hơn ở các tập sau', s.at(.3), y=420, size=44)
    ex(s, face='happy', pose='wave')

import ep33b
