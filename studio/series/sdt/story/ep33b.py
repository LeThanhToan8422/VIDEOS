"""ep33 beats 73-146."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *
from ep33 import F, MOM, FRIEND, obj, quan, ex, S, head_tag, panel, sjc, price_phone, bridge

def paddle(cr, x, y, n):
    line(cr, [(x, y), (x, y+90)], '#8A5A3A', 14); ell(cr, x, y-20, 52, 52, '#FFF4EC', 7); text(cr, str(n), x, y-2, 48, '#C8202C')

def hall(s, sign='PHIÊN ĐẤU THẦU VÀNG MIẾNG'):
    bank(s, sign=sign)

# ---------------------------------------------------------------- part 6: what the state did
@shot(73, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 850); bank(s, sign='NHÀ NƯỚC'); cr = s.cr
    obj(s, lambda c: (sjc(c, 300, 760, 250), ring(c, 800, 760, 90)))
    a = s.ramp(.3, .8)
    arrow(cr, (150, 900), (150+240*a, 900), '#FF6A5A', 26); arrow(cr, (930, 900), (930-240*a, 900), '#FF6A5A', 26)
    head_tag(cr, 'thu hẹp khoảng cách: đã làm gì?', s.at(.1), y=560, size=44)
    ex(s, pose='present')

@shot(74, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.1); hall(s, 'NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F, 170, 'serious', 'stop' if s.u > .35 else 'hang', walk=(-160, 0, .3))
    tag(cr, 540, 640, 'nhiều lần CAN THIỆP', '#C8202C', 56, k=s.at(.45))

@shot(75, sfx='thump@.3 click@.6 click@.8')
def _(s):
    s.cam(1.0, 1.08); hall(s); cr = s.cr
    obj(s, lambda c: (calendar(c, 230, 700, 260, 'NĂM', '2013'), sjc(c, 700, 640, 260)))
    act(s, OFFICIAL, 700, 1150, 80, 'calm', 'point_up', say=True)
    for k, who in enumerate((MAN, WOMAN, BOSS)):
        x = 230+k*310; act(s, who, x, F+120, 90, 'serious', 'point_up' if int(s.u*9) % 3 == k else 'hang', yaw=180, seed=k)

@shot(76, sfx='coins@.4 ding@.75')
def _(s):
    cr = S(s, 'past')
    panel(s, 290, 500, 420, 300, 'số phiên', str(int(76*s.ramp(.1, .5))), size=170)
    panel(s, 790, 500, 420, 300, 'trúng thầu (lượng)', 'hơn 1,8 tr', size=84, k=s.at(.55))
    n = int(5*s.ramp(.2, .9))
    for i in range(n*5): gold_bar(cr, 250+(i % 5)*145, 1010-(i//5)*56, 130, '')
    text(cr, 'theo số liệu báo chí tổng hợp', 540, 720, 34, '#FFF4DC')
    ex(s, R=90, fy=F+140, pose='point_up')

@shot(77, sfx='pop@.3 fall@.6')
def _(s):
    cr = S(s, 'green')
    d = s.ramp(.45, .9)
    obj(s, lambda c: well(c, 290, 960, 320, .2+.6*s.ramp(.1, .5), s.t))
    for k in range(4):
        v = (s.t*.5+k/4) % 1; gold_bar(cr, 290, mix(360, 600, v), 80, '')
    obj(s, lambda c: (bar(c, 760, 960, 220, 520-180*d, '#C8922A', 'giá trong nước'),))
    line(cr, [(620, 960-300), (920, 960-300)], '#8FD0FF', 8, 1, [20, 14])
    text(cr, 'giá thế giới', 770, 960-260, 34, '#FFFFFF')
    head_tag(cr, 'bơm thêm cung → kéo giá về gần', s.at(.1), y=290, size=44)
    ex(s, 540, F+140, 100, 'calm', 'present')

@shot(78, sfx='rise@.2 ding@.65')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: calendar(c, 540, 640, 480, 'THÁNG 4 · 2024', '23'))
    obj(s, lambda c: clockface_spin(c, 870, 390, 90, s.t))
    tag(cr, 540, 990, 'tổ chức lại sau hơn một thập kỷ', '#C8202C', 44, k=s.at(.55))
    ex(s, R=95, fy=F+140, pose='point_up')

@shot(79, sfx='thump@.2 ding@.6')
def _(s):
    s.cam(1.0, 1.06); hall(s); cr = s.cr
    panel(s, 290, 720, 430, 300, 'chào bán (lượng)', '16.800', size=110, k=s.at(.15))
    panel(s, 790, 720, 430, 300, 'giá tham chiếu', '80,7', size=120, k=s.at(.55))
    text(cr, 'triệu / lượng', 790, 930, 38, '#1C2438', a=1 if s.u > .6 else 0)
    act(s, OFFICIAL, 540, F+100, 125, 'calm', 'present', say=True)

@shot(80, sfx='fall@.3 thump@.65')
def _(s):
    cr = S(s, 'wine')
    for i in range(84):
        x, y = 170+(i % 12)*68, 520+(i//12)*62
        gold_bar(cr, x, y, 60, '') if i < 17 and s.u > .2 else box(cr, x-30, y-13, 60, 26, '#54506A', 4, 3)
    tag(cr, 540, 350, 'chỉ 3.400 / 16.800 lượng được mua', '#C8202C', 44, k=s.at(.25))
    act(s, OFFICIAL, 540, F+120, 115, 'worry', 'shrug')

@shot(81, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    obj(s, lambda c: [gold_bar(c, 700+(i % 4)*80-20, 900-(i//4)*44, 76, '') for i in range(20)])
    act(s, BOSS, 290, F, 165, 'worry', 'cheek' if s.u > .5 else 'think', yaw=25)
    tag(cr, 540, 400, 'mua tối thiểu 1.400 lượng', '#C8202C', 52, k=s.at(.1))
    tag(cr, 540, 560, '≈ hơn 100 tỷ đồng', '#1C2438', 44, k=s.at(.45))

@shot(82, sfx='click@.35 click@.6')
def _(s):
    s.cam(1.0, 1.08); hall(s, 'NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F+40, 150, 'serious', 'explain', say=True)
    desk(cr, 1330)
    for k, (lab, at) in enumerate((('tăng cung', .2), ('bình ổn giá', .5), ('bù lỗ cho ai', .65))):
        tag(cr, 470, 560+k*130, lab, '#1C2438', 46, k=s.at(at), w=480)
        if k == 0: check_mark(cr, 800, 560, 46, s.at(.3))
        else: cross_mark(cr, 800, 560+k*130, 40, s.at(at+.12))

@shot(83, sfx='rise@.1 ding@.55')
def _(s):
    s.cam(1.0, 1.15, 540, 800); stage(s, 'stage', rgb=(1, .8, .45)); cr = s.cr
    obj(s, lambda c: calendar(c, 540, 650, 520, 'BƯỚC NGOẶT', '2025'))
    for k, (x, y) in enumerate(((220, 420), (860, 430), (200, 850), (880, 830))): sparkle(cr, x, y, 50, s.t+k)
    ex(s, face='wow', pose='point_up')

@shot(84, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 760, 480, 'NGHỊ ĐỊNH 232', ('ngày 26/8/2025', 'sửa đổi, bổ sung', 'Nghị định 24'), 'BAN HÀNH', s.ramp(.5, .6)))
    act(s, OFFICIAL, 890, F+110, 115, 'calm', 'point_l', yaw=-25)

@shot(85, sfx='click@.35 click@.7')
def _(s):
    cr = S(s, 'green')
    for k, lab in enumerate(('độc quyền sản xuất vàng miếng', 'độc quyền nhập vàng nguyên liệu')):
        y = 560+k*330; op = s.u > .35+k*.35
        obj(s, lambda c, y=y, op=op: lock(c, 540, y, 170, op))
        tag(cr, 540, y+160, ('BÃI BỎ ' if op else '')+lab, '#C8202C' if op else '#1C2438', 40, k=s.at(.05))
    act(s, OFFICIAL, 160, F+130, 100, 'happy', 'present')

@shot(86, sfx='pop@.3 pop@.55 ding@.75')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (scaled(c, 280, 600, s.at(.25), lambda c2: factory(c2, 280, 700, 330)),
                      scaled(c, 800, 600, s.at(.45), lambda c2: (poly(c2, [(640, 540), (800, 450), (960, 540)], '#D8D4E0', 7), box(c2, 650, 540, 300, 190, '#C8C4D0', 8, 7)))))
    text(cr, 'doanh nghiệp', 280, 790, 40, '#FFFFFF', a=1 if s.u > .3 else 0); text(cr, 'ngân hàng', 800, 790, 40, '#FFFFFF', a=1 if s.u > .5 else 0)
    obj(s, lambda c: scaled(c, 540, 920, s.at(.7), lambda c2: doc(c2, 540, 920, 210, 'GIẤY PHÉP', (), 'ĐỦ ĐK', 1.)))
    head_tag(cr, 'cơ chế CẤP PHÉP sản xuất vàng miếng', s.at(.05), '#C8202C', 300, 40)
    act(s, OFFICIAL, 160, F+130, 100, 'calm', 'point_up')

@shot(87, sfx='click@.4')
def _(s):
    cr = S(s, 'wine')
    sea(cr, s.t, 860, amp=18)
    x = mix(-100, 430, s.ramp(.1, .6))
    obj(s, lambda c: (boat(c, x, 830, 300, False), gold_bar(c, x, 750, 160, ''), box(c, 700, 500, 50, 500, '#8A90A8', 10, 7)))
    cr.save(); cr.translate(725, 560); cr.rotate(-1.1*s.ramp(.55, .8)); box(cr, -330, -24, 330, 48, '#E8303A', 10, 7); cr.restore()
    head_tag(cr, 'giấy phép + hạn mức hằng năm', s.at(.15), y=330)
    act(s, OFFICIAL, 880, F+100, 118, 'calm', 'point_l', yaw=-20)

@shot(88, sfx='pop@.3 pop@.65')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    obj(s, lambda c: (box(c, 100, 420, 880, 500, '#FBF7EA', 24, 9), gold_bar(c, 330, 640, 300, '≥99,5%')))
    text(cr, 'vàng nguyên liệu nhập khẩu', 540, 500, 48, '#1C2438')
    text(cr, 'hàm lượng từ 99,5%', 720, 650, 44, '#A81E24', maxw=420)
    text(cr, 'chỉ dùng cho một số mục đích', 540, 850, 46, '#1C2438', a=1 if s.u > .55 else 0)
    ex(s, face='serious', pose='point_up')

@shot(89, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.12, 540, 850); bank(s, sign='LUẬT CHƠI MỚI'); cr = s.cr
    obj(s, lambda c: (doc(c, 370, 780, 300, 'NĐ 24', ('cũ',)), doc(c, 730, 780, 340, 'NĐ 232', ('mới',))))
    arrow(cr, (490, 780), (580, 780), '#FF6A5A', 24, s.ramp(.2, .5))
    ex(s, pose='present', face='glad')

@shot(90, sfx='thump@.6')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    obj(s, lambda c: (window(c, 110, 380, 380, 440, True), calendar(c, 770, 600, 330, 'QUA', '1 đêm')), .2)
    cross_mark(cr, 770, 600, 170, s.at(.6))
    tag(cr, 540, 960, 'thị trường không đổi trong một đêm', '#C8202C', 40, k=s.at(.4))
    ex(s, face='flat', pose='stop')

@shot(91, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'stage')
    for k, (lab, fn) in enumerate((('cấp phép', lambda c, x: doc(c, x, 620, 210, 'PHÉP')), ('nhập vàng', lambda c, x: boat(c, x, 660, 250)), ('sản xuất', lambda c, x: factory(c, x, 690, 260)))):
        x = 200+k*340
        obj(s, lambda c, x=x, fn=fn, k=k: scaled(c, x, 620, s.at(.05+k*.28), lambda c2: fn(c2, x)))
        tag(cr, x, 830, lab, '#1C2438', 36, k=s.at(.1+k*.28))
        if k < 2: arrow(cr, (x+140, 620), (x+200, 620), '#FFD97A', 16, s.ramp(.2+k*.28, .35+k*.28))
    head_tag(cr, 'đều cần thời gian', s.at(.55), y=330)
    obj(s, lambda c: clockface_spin(c, 540, 990, 90, s.t))
    ex(s, R=90, fy=F+140, pose='point_up')

@shot(92, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (calendar(c, 540, 470, 300, 'THÁNG', '12/2026'), bar(c, 250, 1040, 200, 330, '#C8922A', 'SJC'), bar(c, 830, 1040, 200, 270, '#3A8AD0', 'thế giới')))
    tag(cr, 540, 760, 'vẫn còn', '#C8202C', 60, k=s.at(.4))
    tag(cr, 540, 900, '≈16 đến hơn 20 triệu', '#1C2438', 36, k=s.at(.65), w=380)
    ex(s, R=85, fy=F+145, pose='shrug')

@shot(93)
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (clockface_spin(c, 540, 640, 260, s.t),))
    qmark(cr, 870, 450, 220, s.at(.25)); qmark(cr, 190, 880, 160, s.at(.5))
    head_tag(cr, 'khi nào thu hẹp? không ai biết', s.at(.1), y=290, size=44)
    quan(s, 540, F+90, 125, 'think', 'shrug')

@shot(94, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'stage')
    tag(cr, 540, 440, 'điều gì làm nó ĐỔI?', '#C8202C', 58, k=s.at(.1))
    for k, lab in enumerate(('nguồn cung', 'người mua', 'tỷ giá')): tag(cr, 210+k*330, 640, lab, '#1C2438', 36, k=s.at(.2+k*.1))
    tag(cr, 540, 850, 'và ảnh hưởng đến AI?', '#8A5A08', 54, k=s.at(.65))
    quan(s, 300, F+110, 115, 'worry', 'think'); ex(s, 790, pose='point_l')

# ---------------------------------------------------------------- part 7: the premium is a risk
@shot(95, sfx='thump@.6')
def _(s):
    s.cam(1.0, 1.15, 540, 900); home(s); cr = s.cr
    open_ = s.ramp(.45, .7)
    obj(s, lambda c: (box(c, 390, 560, 300, 260, '#C8303A', 20, 8), box(c, 375, 530-150*open_, 330, 70, '#A81E24', 14, 8), box(c, 520, 560, 40, 260, '#FFD97A', 4, 5)))
    if open_ > .5: icon = text(cr, '⚠', 540, 520, 150, '#FFD97A', font='Segoe UI Symbol')
    tag(cr, 540, 960, 'không phải QUÀ, mà là RỦI RO', '#C8202C', 46, k=s.at(.55))
    quan(s, 180, F+100, 120, 'happy' if s.u < .5 else 'worry', 'hang', yaw=25)

@shot(96, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'green')
    for k in range(2): panel(s, 290+k*500, 640, 430, 420, 'kịch bản', str(k+1), size=200, k=s.at(.2+k*.25))
    head_tag(cr, 'hãy hình dung', s.at(.05), y=320)
    ex(s, pose='present', face='glad')

def stack(s, x, gold, prem, label='', base=1000, u=5.2):
    """a price column: world-equivalent (blue) + local premium (red)"""
    cr = s.cr
    obj(s, lambda c: (box(c, x-120, base-gold*u, 240, gold*u, '#3A8AD0', 10, 7), box(c, x-120, base-(gold+prem)*u, 240, max(2, prem*u), '#E8502A', 10, 7)), .25)
    text(cr, str(round(gold)), x, base-gold*u/2+18, 56, '#FFFFFF')
    if prem > 4: text(cr, str(round(prem)), x, base-gold*u-prem*u/2+18, 52, '#FFFFFF')
    text(cr, str(round(gold+prem)), x, base-(gold+prem)*u-24, 66, '#FFD97A')
    if label: text(cr, label, x, base+54, 36, '#E8EEFF', maxw=300)

@shot(97, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'stage')
    stack(s, 540, 100*s.ramp(.1, .45), 20*s.ramp(.55, .8))
    tag(cr, 230, 700, 'thế giới quy đổi: 100', '#2F6AA8', 36, k=s.at(.3), w=360)
    tag(cr, 850, 450, 'trong nước: 120', '#C8202C', 38, k=s.at(.7), w=360)
    text(cr, '(số ví dụ)', 540, 280, 40, '#FFFFFF')
    quan(s, 160, F+130, 100, 'calm', 'point_r')

@shot(98, sfx='click@.35 click@.65')
def _(s):
    cr = S(s, 'stage')
    stack(s, 540, 100, 20)
    arrow(cr, (260, 750), (400, 750), '#8FD0FF', 22, s.ramp(.15, .35)); arrow(cr, (830, 430), (680, 430), '#FF6A5A', 22, s.ramp(.55, .75))
    tag(cr, 180, 750, 'giá "thực"', '#2F6AA8', 36, k=s.at(.15), w=260)
    tag(cr, 870, 430, 'do cung hạn chế', '#C8202C', 34, k=s.at(.55), w=320)
    ex(s, R=95, fy=F+145, pose='point_up')

@shot(99, sfx='fall@.55')
def _(s):
    cr = S(s, 'wine')
    d = s.ramp(.55, .9)
    stack(s, 540, 100, 20-10*d, 'kịch bản 1')
    head_tag(cr, 'thế giới đứng yên · cung dồi dào hơn', s.at(.1), y=270, size=40)
    tag(cr, 870, 450, f'chênh 20 → {round(20-10*d)}', '#C8202C', 42, k=s.at(.55), w=320)
    for k in range(int(4*s.ramp(.3, .8))): gold_bar(cr, 160, 900-k*80, 140, '')
    ex(s, 190, F+130, 100, 'calm', 'point_r')

@shot(100, sfx='ding@.3')
def _(s):
    cr = S(s, 'wine')
    stack(s, 290, 100, 20, 'lúc mua', u=4.6); stack(s, 790, 100, 10, 'bây giờ', u=4.6)
    arrow(cr, (440, 400), (660, 450), '#FF6A5A', 22, s.ramp(.2, .5))
    tag(cr, 540, 270, 'giá trong nước còn 110', '#C8202C', 46, k=s.at(.3))
    quan(s, 540, F+140, 95, 'worry', 'hang', look=(0, -1))

@shot(101, sfx='thump@.2 fall@.25')
def _(s):
    s.cam(1.0, 1.15, 540, 1000); home(s, night=True); cr = s.cr
    tag(cr, 540, 430, 'anh Quân LỖ 10', '#C8202C', 84, k=s.at(.1))
    tag(cr, 540, 600, 'dù giá thế giới đứng yên', '#2F6AA8', 46, k=s.at(.5))
    quan(s, 540, F, 165, 'shock' if s.u < .5 else 'sad', 'cheek')

@shot(102, sfx='rise@.15 rise@.45 coins@.7')
def _(s):
    cr = S(s, 'green')
    a, b = s.ramp(.1, .4), s.ramp(.4, .7)
    stack(s, 290, 100, 20, 'lúc mua', u=4.6); stack(s, 790, 100+15*a, 20+10*b, 'kịch bản 2', u=4.6)
    tag(cr, 540, 290, 'thế giới tăng, chênh cũng tăng: lãi cả hai', '#1C7A44', 38, k=s.at(.5))
    quan(s, 540, F+140, 95, 'happy', 'cheer' if s.u > .7 else 'hang')

@shot(103)
def _(s):
    s.cam(1.0, 1.1); goldshop(s); cr = s.cr
    act(s, CLERK, 790, F-60, 135, 'glad', 'give', yaw=-30)
    quan(s, 290, F-60, 145, 'think', 'give', yaw=30)
    glass_counter(cr, 1270)
    obj(s, lambda c: sjc(c, 540, 1225, 210))
    tag(cr, 540, 500, 'mua vàng miếng khi chênh đang cao', '#C8202C', 42, k=s.at(.3))

@shot(104, sfx='coins@.3 thump@.6')
def _(s):
    cr = S(s, 'plum')
    for k, lab in enumerate(('giá vàng thế giới', 'độ lớn khoản chênh')):
        x = 290+k*500
        obj(s, lambda c, x=x, k=k: (ell(c, x, 640, 200, 200, '#2F6AA8' if not k else '#C8502A', 9),))
        qmark(cr, x, 710, 200, s.at(.25+k*.25))
        tag(cr, x, 900, lab, '#1C2438', 34, k=s.at(.2+k*.25), w=420)
    tag(cr, 540, 320, 'đặt cược HAI thứ cùng lúc', '#C8202C', 52, k=s.at(.05))
    quan(s, 540, F+110, 115, 'worry', 'present')

@shot(105, sfx='pop@.3 pop@.7')
def _(s):
    cr = S(s, 'stage')
    for i, who in enumerate((MAN, WOMAN, SON, DAUGHTER)):
        act(s, who, 160+i*253, F-20, 90, 'happy', 'point_up' if i % 2 else 'hang', seed=i)
    bubble(cr, 540, 560, 660, 260, (420, 900), s.at(.15), think=True)
    if s.at(.15) > .8:
        obj(s, lambda c: globe(c, 420, 560, 80, s.t)); text(cr, '↑ ?', 620, 590, 90, '#A81E24', font='Segoe UI Symbol')
    tag(cr, 540, 300, 'đa số chỉ nghĩ đến thứ NHẤT', '#1C2438', 46, k=s.at(.05))

@shot(106, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.15, 540, 900); goldshop(s); cr = s.cr
    obj(s, lambda c: (box(c, 150, 450, 780, 430, '#141020', 24, 10),))
    text(cr, 'MUA VÀO', 340, 560, 52, '#8FE8B0'); text(cr, 'BÁN RA', 740, 560, 52, '#FF8A6A')
    for x in (340, 740): text(cr, '● ● ●', x, 720, 70, '#FFD97A', font='Segoe UI Symbol')
    tag(cr, 540, 960, 'chênh mua – bán tại tiệm', '#C8202C', 48, k=s.at(.45))
    act(s, CLERK, 540, F+120, 112, 'calm', 'point_up')

@shot(107, sfx='click@.35 ding@.65')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    obj(s, lambda c: box(c, 80, 420, 920, 500, '#141020', 24, 10))
    text(cr, 'VÀNG MIẾNG SJC · sáng 23/12', 540, 510, 48, '#FFD97A', maxw=840)
    text(cr, 'MUA VÀO', 310, 620, 46, '#8FE8B0'); text(cr, 'BÁN RA', 770, 620, 46, '#FF8A6A')
    if s.u > .35: text(cr, '130,5', 310, 770, 130, '#FFFFFF')
    if s.u > .65: text(cr, '134,5', 770, 770, 130, '#FFFFFF')
    text(cr, 'triệu đồng / lượng', 540, 870, 38, '#C8D8F0')
    act(s, CLERK, 540, F+120, 112, 'calm', 'present')

@shot(108, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (bar(c, 300, 1000, 260, 480, '#3A8AD0', 'mua vào', '130,5'), bar(c, 780, 1000, 260, 570, '#C8922A', 'bán ra', '134,5')))
    line(cr, [(420, 430), (900, 430)], '#FFFFFF', 6, 1, [18, 14]); arrow(cr, (540, 430), (540, 520), '#FF6A5A', 20, s.ramp(.2, .45))
    tag(cr, 540, 280, 'chênh 4 triệu đồng / lượng', '#C8202C', 50, k=s.at(.4))
    ex(s, R=90, fy=F+145, pose='point_up')

@shot(109, sfx='click@.3 fall@.55')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    back = s.u > .4
    act(s, CLERK, 800, F-60, 135, 'flat', 'give' if back else 'take', yaw=-30)
    quan(s, 280, F-60, 145, 'shock' if s.u > .6 else 'calm', 'take' if back else 'give', yaw=30)
    glass_counter(cr, 1270)
    obj(s, lambda c: sjc(c, mix(420, 700, s.ramp(.05, .35)) if not back else 540, 1220, 190))
    tag(cr, 540, 420, 'mua rồi bán lại NGAY', '#1C2438', 46, k=s.at(.05))
    tag(cr, 540, 600, 'mất ≈3% (khoảng 4 triệu)', '#C8202C', 52, k=s.at(.55))

@shot(110, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (calendar(c, 290, 620, 360, 'GIỮ', 'vài ngày'), bar(c, 780, 920, 260, 420, '#E8502A')))
    text(cr, 'phí / biến động', 780, 990, 38, '#FFFFFF'); text(cr, 'LỚN', 780, 470, 60, '#FFB0A0')
    tag(cr, 540, 290, 'giữ càng ngắn, phí càng đáng kể', '#C8202C', 44, k=s.at(.3))
    quan(s, 540, F+130, 105, 'worry', 'point_r')

@shot(111, sfx='rise@.2 ding@.6')
def _(s):
    cr = S(s, 'green')
    d = s.ramp(.2, .7)
    obj(s, lambda c: (calendar(c, 290, 620, 360, 'GIỮ', 'nhiều năm'), bar(c, 780, 920, 260, 420-330*d, '#E8502A')))
    text(cr, 'phí / biến động', 780, 990, 38, '#FFFFFF')
    obj(s, lambda c: line_chart(c, 590, 300, 390, 300, [2, 2.6, 2.2, 3, 2.8, 3.8, 3.4, 4.4], s.ramp(.05, .9), '#8FE8B0', panel=False))
    tag(cr, 290, 290, 'giữ dài: phí nhỏ lại', '#1C7A44', 40, k=s.at(.4), w=440)
    quan(s, 540, F+130, 105, 'glad', 'hang')

# ---------------------------------------------------------------- part 8: two views
def view_a(s): act(s, OFFICIAL, 240, F, 135, 'serious', 'explain', yaw=25, say=True)
def view_b(s, say=True): act(s, BOSS, 840, F, 135, 'serious', 'explain', yaw=-25, say=say, seed=1)

@shot(112, sfx='pop@.2 pop@.5')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    act(s, OFFICIAL, 250, F, 145, 'calm', 'present', yaw=25)
    act(s, FRIEND, 830, F, 145, 'calm', 'present', yaw=-25, seed=1)
    obj(s, lambda c: scale(c, math.sin(s.t*1.6)*.07, lambda c2, x, y: text(c2, '1', x, y, 80, '#FFD97A'), lambda c2, x, y: text(c2, '2', x, y, 80, '#FFD97A'), 540, 420, 200))
    head_tag(cr, 'hai quan điểm đều có lý', s.at(.1), y=280)

@shot(113, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'green'); cr = s.cr
    obj(s, lambda c: (box(c, 390, 560, 30, 380, '#8A5A3A', 6, 7), box(c, 660, 560, 30, 380, '#8A5A3A', 6, 7)))
    o = s.ramp(.3, .75)
    for k, x in ((-1, 420), (1, 660)):
        cr.save(); cr.translate(x, 750); cr.scale(1-.75*o, 1); box(cr, 0 if k < 0 else -120, -170, 120, 340, '#C8922A', 10, 7); cr.restore()
    head_tag(cr, 'phía 1: mở thị trường rộng hơn', s.at(.1), y=360)
    act(s, FRIEND, 200, F, 135, 'glad', 'point_r', say=True)

@shot(114, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); room(s, 'night'); cr = s.cr
    obj(s, lambda c: box(c, 500, 420, 60, 760, '#54506A', 10, 8), .2)
    x = mix(150, 900, s.ramp(.2, .9))
    obj(s, lambda c: thief(c, x, 1180, .75), .2)
    head_tag(cr, 'chênh cao → động cơ BUÔN LẬU', s.at(.3), '#C8202C', 300, 44)
    text(cr, 'quan điểm thường gặp', 540, 400, 34, '#C8D8F0')
    ex(s, 870, F+130, 100, 'worry', 'point_l')

@shot(115, sfx='coins@.4')
def _(s):
    s.cam(1.0, 1.1); goldshop(s); cr = s.cr
    obj(s, lambda c: card(c, 540, 600, 620, 320, '#54506A'))
    text(cr, 'phần chênh không minh bạch', 540, 540, 40, '#FFFFFF', maxw=580); qmark(cr, 540, 720, 170, s.at(.2))
    quan(s, 280, F-60, 145, 'sad', 'give', yaw=30)
    glass_counter(cr, 1270)
    for k in range(4):
        v = (s.u*1.2+k/4) % 1; coin(cr, mix(420, 760, v), 960-math.sin(v*math.pi)*100, 36, '₫')
    tag(cr, 790, 1010, 'người dân trả thêm', '#C8202C', 36, k=s.at(.5), w=390)

@shot(116, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'stage'); cr = s.cr
    bridge(s, 1.4, True)
    tag(cr, 540, 350, 'nhập và sản xuất tự do hơn', '#1C7A44', 46, k=s.at(.05))
    tag(cr, 540, 530, 'giá hợp lý hơn, bớt méo mó', '#1C2438', 44, k=s.at(.55))
    act(s, FRIEND, 540, F+140, 100, 'happy', 'present', say=True)

@shot(117, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='CHÍNH SÁCH'); cr = s.cr
    obj(s, lambda c: doc(c, 420, 760, 400, 'NGHỊ ĐỊNH 232', ('cấp phép', 'mở dần'), 'HƯỚNG NÀY', s.ramp(.4, .5)))
    arrow(cr, (660, 760), (900, 760), '#3FBF5A', 40, s.ramp(.15, .45))
    ex(s, pose='point_r')

@shot(118, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    act(s, BOSS, 540, F, 165, 'serious', 'stop', say=True)
    head_tag(cr, 'phía 2: cần THẬN TRỌNG', s.at(.1), '#C8202C', 420, 56)

@shot(119, sfx='pop@.2')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    for k, who in enumerate((OLDMAN, WOMAN, MAN)):
        x = 190+k*350
        act(s, who, x, F, 110, 'happy', 'hold', seed=k, prop=lambda c, x=x: ring(c, x, chest(F, 110)+66, 38))
    head_tag(cr, 'hàng triệu người muốn giữ vàng', s.at(.1), y=420, size=44)
    for k in range(5): sparkle(cr, 130+k*210, 640+(k % 2)*130, 36, s.t+k)

@shot(120, sfx='fall@.35 thump@.7')
def _(s):
    cr = S(s, 'wine')
    lv = .85-.65*s.ramp(.2, .85)
    obj(s, lambda c: well(c, 540, 990, 420, lv, s.t))
    for k in range(4):
        v = (s.u*1.3+k/4) % 1; note(cr, 760+v*260, 780-math.sin(v*math.pi)*220, 120, label='$', rot=v)
    tag(cr, 540, 440, 'dự trữ ngoại hối', '#2F6AA8', 44, k=s.at(.4))
    head_tag(cr, 'nhập ồ ạt → áp lực tỷ giá', s.at(.1), y=290)
    act(s, BOSS, 160, F+130, 100, 'worry', 'point_r')

@shot(121, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: (safe(c, 250, 800, 330, 1), factory(c, 830, 800, 300)))
    for k in range(5):
        v = (s.u*1.3+k/5) % 1; coin(cr, mix(540, 270, v), 440+v*180, 36, '₫')
    text(cr, 'tiết kiệm → vàng', 250, 890, 40, '#FFD97A'); text(cr, 'sản xuất thiếu vốn', 830, 890, 40, '#C8D8F0')
    head_tag(cr, 'tiền nằm yên trong vàng', s.at(.15), y=300)
    act(s, BOSS, 540, F+100, 120, 'serious', 'shrug', say=True)

@shot(122, sfx='click@.4 click@.7')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'green'); cr = s.cr
    obj(s, lambda c: (box(c, 390, 530, 300, 130, '#8A90A8', 20, 8), box(c, 500, 650, 80, 90, '#8A90A8', 6, 7)))
    ang = s.ramp(.2, .7)*1.2
    cr.save(); cr.translate(540, 520); cr.rotate(ang); box(cr, -110, -24, 220, 48, '#E8303A', 20, 7); cr.restore()
    for k in range(int(1+s.ramp(.4, .8)*3)):
        v = (s.t*.4+k/4) % 1; gold_bar(cr, 540, mix(760, 980, v), 80, '')
    head_tag(cr, 'cấp phép + hạn mức: dung hòa', s.at(.1), y=300)
    tag(cr, 540, 1050, 'mở dần nhưng vẫn kiểm soát', '#1C2438', 38, k=s.at(.6))
    act(s, OFFICIAL, 190, F+120, 108, 'calm', 'point_r')

@shot(123, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    obj(s, lambda c: scale(c, math.sin(s.t*2)*.05, lambda c2, x, y: check_mark(c2, x, y-30, 40), lambda c2, x, y: check_mark(c2, x, y-30, 40), 540, 460, 280))
    act(s, FRIEND, 200, F+100, 115, 'calm', 'shrug')
    act(s, BOSS, 880, F+100, 115, 'calm', 'shrug', seed=1)
    tag(cr, 540, 300, 'không bên nào đúng hay sai tuyệt đối', '#1C2438', 40, k=s.at(.1))

@shot(124, sfx='click@.5')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: scale(c, math.sin(s.t*1.8)*.16, lambda c2, x, y: factory(c2, x, y, 170), lambda c2, x, y: icon_shield(c2, x, y-70, 130), 540, 450, 300))
    tag(cr, 260, 990, 'thị trường hiệu quả', '#1C7A44', 36, k=s.at(.3), w=400); tag(cr, 820, 990, 'ổn định vĩ mô', '#2F6AA8', 36, k=s.at(.6), w=400)
    head_tag(cr, 'một sự ĐÁNH ĐỔI', s.at(.05), '#C8202C', 290, 56)
    ex(s, R=90, fy=F+145, pose='present')

@shot(125, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage', (1.0, 1.15), (540, 1000))
    line(cr, [(140, 780), (940, 780)], '#FFFFFF', 16)
    text(cr, 'hiệu quả', 180, 870, 40, '#8FE8B0'); text(cr, 'ổn định', 900, 870, 40, '#8FD0FF')
    x = 540+math.sin(s.t*1.5)*220*(1-s.ramp(.4, .9))
    poly(cr, [(x, 760), (x-40, 680), (x+40, 680)], '#E8303A', 7)
    text(cr, 'bạn ở đâu?', x, 650, 48, '#FFD97A')
    head_tag(cr, 'mỗi người mua hiểu mình đang ở đâu', s.at(.1), y=360, size=40)
    quan(s, 540, F+90, 125, 'think', 'think')

# ---------------------------------------------------------------- part 9: back to Quân
@shot(126, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); home(s); cr = s.cr
    act(s, MOM, 790, F, 145, 'glad', 'hang', yaw=-25)
    quan(s, 390, F, 165, 'glad', 'wave', walk=(-160, 0, .45))

@shot(127)
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (ell(c, 540, 640, 230, 230, '#6A4AA8', 9), box(c, 390, 850, 300, 70, '#3A2A24', 16, 8), ell(c, 470, 560, 50, 34, '#C8B0E8', 0)))
    cross_mark(cr, 540, 640, 190, s.at(.45))
    head_tag(cr, 'không cần đoán chính sách', s.at(.1), y=320)
    quan(s, 540, F+90, 125, 'happy', 'stop')

@shot(128, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    for k in range(3): panel(s, 220+k*320, 660, 270, 340, 'điều', str(k+1), size=170, k=s.at(.25+k*.2))
    head_tag(cr, 'chỉ cần hiểu BA điều', s.at(.05), '#C8202C', 330, 56)
    quan(s, 540, F+100, 120, 'glad', 'point_up')

@shot(129, sfx='pop@.25 pop@.5 pop@.75')
def _(s):
    cr = S(s, 'green')
    head_tag(cr, '1 · giá vàng miếng trong nước =', s.at(.02), y=270, size=44)
    for k, (lab, c, h, at) in enumerate((('chi phí mua bán', '#8A6AA8', 130, .7), ('chênh trong nước', '#E8502A', 180, .45), ('giá vàng thế giới', '#3A8AD0', 320, .2))):
        y = (370, 500, 680)[k]
        obj(s, lambda cr_, y=y, c=c, h=h, lab=lab, at=at: scaled(cr_, 540, y+h/2, s.at(at), lambda c2: (box(c2, 260, y, 560, h-8, c, 18, 7), text(c2, lab, 540, y+h/2+12, 48, '#FFFFFF', maxw=520))), .2)
    ex(s, 160, F+140, 95, 'calm', 'point_up')

@shot(130, sfx='click@.2 click@.5 click@.8')
def _(s):
    cr = S(s, 'night')
    for k, (lab, c) in enumerate((('thế giới', '#3A8AD0'), ('khoản chênh', '#E8502A'), ('phí', '#8A6AA8'))):
        y = 380+k*220
        obj(s, lambda cr_, y=y, c=c, k=k: (box(cr_, 90, y, 900, 180, '#16183A', 20, 7), line(cr_, [(360+i*60, y+90+math.sin(i*(1.1+k*.7)+s.t*(2+k))*55) for i in range(11)], c, 12)), .2)
        text(cr, lab, 220, y+108, 40, '#FFFFFF', maxw=240)
    ex(s, R=92, fy=F+145, pose='present')

@shot(131, sfx='fall@.3 thump@.65')
def _(s):
    cr = S(s, 'wine')
    d = s.ramp(.2, .45)
    obj(s, lambda c: (box(c, 390, 1000-500, 300, 500, '#3A8AD0', 10, 7), box(c, 390, 500-220*(1-d), 300, max(2, 220*(1-d)), '#E8502A', 10, 7)))
    text(cr, 'thế giới: không đổi', 540, 780, 34, '#FFFFFF', maxw=280)
    head_tag(cr, '2 · khoản chênh có thể co NHANH', s.at(.05), y=260, size=42)
    quan(s, 180, F+120, 108, 'sad' if s.u > .55 else 'calm', 'cheek' if s.u > .55 else 'hang')
    tag(cr, 800, 1090, 'mua lúc chênh cao: thiệt', '#C8202C', 32, k=s.at(.65), w=400)

@shot(132, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.12, 540, 850); home(s); cr = s.cr
    obj(s, lambda c: jewel_box(c, 540, 820, 420, s.ramp(.25, .55)))
    head_tag(cr, '3 · nếu là VÀNG CƯỚI', s.at(.05), '#C8202C', 330, 58)
    tag(cr, 540, 1000, 'để trao trong một ngày cụ thể', '#1C2438', 40, k=s.at(.6))
    quan(s, 320, F+110, 115, 'happy', 'heart')
    act(s, FRIEND, 760, F+110, 115, 'happy', 'heart', seed=1)

@shot(133, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    for k in range(7): sparkle(cr, 140+k*135, 400+(k % 3)*110, 34, s.t+k, '#FFD0E0')
    obj(s, lambda c: (ring(c, 470, 640, 90), ring(c, 610, 640, 90)))
    quan(s, 320, F, 150, 'happy', 'hold_hi', yaw=25)
    act(s, FRIEND, 760, F, 150, 'happy', 'heart', yaw=-25, seed=1)
    tag(cr, 540, 300, 'đừng quá lo lên xuống ngắn hạn', '#1C2438', 42, k=s.at(.2))

@shot(134, sfx='rise@.2 fall@.5')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: line_chart(c, 90, 380, 900, 270, [3, 4, 3.4, 4.6, 3.2, 4.1, 3], s.ramp(.05, .9), '#8FD0FF'))
    obj(s, lambda c: line_chart(c, 90, 690, 900, 270, [2, 1.6, 2.4, 1.3, 2.1, 1.1, 1.7], s.ramp(.25, 1), '#FF8A6A'))
    text(cr, 'rủi ro giá thế giới', 540, 440, 38, '#FFFFFF'); text(cr, 'rủi ro chênh lệch', 540, 750, 38, '#FFFFFF')
    head_tag(cr, 'nếu là ĐẦU TƯ: chịu được cả hai?', s.at(.3), '#C8202C', 270, 42)
    quan(s, 540, F+140, 100, 'think', 'think')

@shot(135, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    tag(cr, 340, 560, 'MUA', '#1C7A44', 90, k=s.at(.05), w=360); tag(cr, 740, 560, 'BÁN', '#2F6AA8', 90, k=s.at(.15), w=360)
    cross_mark(cr, 540, 560, 160, s.at(.45))
    head_tag(cr, 'không phải lời khuyên mua hay bán', s.at(.5), '#C8202C', 850, 42)
    ex(s, face='serious', pose='stop')

@shot(136)
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (sjc(c, 540, 700, 380),))
    for k, (x, y) in enumerate(((230, 500), (850, 520), (540, 430))): qmark(cr, x, y, 180, s.at(.15+k*.2))
    head_tag(cr, 'không ai biết chắc', s.at(.05), y=280)
    quan(s, 540, F+90, 125, 'calm', 'shrug')

@shot(137, sfx='pop@.45')
def _(s):
    cr = S(s, 'stage')
    piece = s.ramp(.35, .75)
    obj(s, lambda c: (box(c, 230, 500, 310, 340, '#C8922A', 14, 8), box(c, mix(900, 540, piece), 500, 310, 340, '#3A8AD0', 14, 8)))
    text(cr, 'VÀNG', 385, 690, 60, '#FFFFFF'); text(cr, 'TỶ GIÁ?', mix(1055, 695, piece), 690, 54, '#FFFFFF')
    head_tag(cr, 'còn một mảnh ghép khác', s.at(.1), y=320)
    ex(s, pose='point_up', face='glad')

@shot(138, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: (globe(c, 330, 620, 200, s.t), coin(c, 760, 620, 180, '$')))
    arrow(cr, (520, 620), (590, 620), '#FFD97A', 20)
    head_tag(cr, 'vàng thế giới tính bằng đô la', s.at(.1), y=320)
    ex(s, pose='point_up')

@shot(139, sfx='rise@.1 fall@.5')
def _(s):
    cr = S(s, 'wine')
    y = 640-math.sin(s.u*math.pi*2)*180
    obj(s, lambda c: (line(c, [(150, 640), (930, 640)], '#FFFFFF', 4, .4, [18, 14]), coin(c, 540, y, 170, '$')))
    arrow(cr, (830, y+110), (830, y-110) if s.u < .5 else (830, y+260), '#8FE8B0' if s.u < .5 else '#FF6A5A', 30)
    head_tag(cr, 'đô la có thể tăng, giảm mạnh', s.at(.1), y=260)
    quan(s, 180, F+120, 108, 'wow', 'hang', look=(.6, -.8))

@shot(140, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'stage'); cr = s.cr
    for k, (fn, x, y, lab) in enumerate(((lambda c: factory(c, 280, 560, 290), 280, 500, 'xuất khẩu'), (lambda c: house(c, 800, 580, 250), 800, 500, 'nhà cửa, vay vốn'),
                                         (lambda c: boat(c, 280, 930, 270), 280, 900, 'nhập khẩu'), (lambda c: basket(c, 800, 900, 300, 7), 800, 900, 'giá cả'))):
        obj(s, lambda c, fn=fn, x=x, y=y, k=k: scaled(c, x, y, s.at(.15+k*.15), fn))
        tag(cr, x, (640, 640, 1020, 1020)[k], lab, '#1C2438', 34, k=s.at(.2+k*.15))
    head_tag(cr, 'kinh tế mở: chạm nhiều thứ ngoài vàng', s.at(.05), y=270, size=40)
    ex(s, R=90, fy=F+145, pose='present')

@shot(141, sfx='thump@.3 fall@.4')
def _(s):
    s.cam(1.0, 1.15, 540, 850); stage(s, 'night'); cr = s.cr
    d = s.ramp(.2, .7)
    cr.save(); cr.translate(540, 560+d*220); cr.rotate(d*.9); obj(s, lambda c: coin(c, 0, 0, 190, '$')); cr.restore()
    qmark(cr, 850, 500, 220, s.at(.6))
    head_tag(cr, 'đô la mất giá mạnh thì sao?', s.at(.1), '#C8202C', 290)
    quan(s, 540, F+100, 120, 'shock', 'cheek')

@shot(142, sfx='ding@.2')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: tv(c, 540, 620, 760, 'TẬP TIẾP THEO', lambda c2: (coin(c2, 540, 590, 130, '$'), arrow(c2, (740, 500), (740, 700), '#FF6A5A', 30))))
    quan(s, 280, F+80, 130, 'happy', 'wave'); ex(s, 790, F+80, 130, 'happy', 'point_l')

outro(shot, 143, EXPERT, QUAN)
