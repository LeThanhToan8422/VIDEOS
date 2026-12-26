"""ep31 'Vì sao người Việt thích giữ vàng': parts 1-4 here, parts 5-10 in ep31b."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500          # feet line of a standing actor


def lan(s, x=540, fy=F, R=170, face='calm', pose='hang', **kw): act(s, LAN, x, fy, R, face, pose, **kw)
def obj(s, fn, sh=.34): lit(s, fn, sh)


def the_box(s, open_, x=540, y=1150, w=520, items=True):
    obj(s, lambda cr: jewel_box(cr, x, y, w, open_, items))


def table_top(s, night=False, kind='home'):
    home(s, night=night)
    desk(s.cr, 1180, '#8A5A34')


# ---------------------------------------------------------------- part 1: bà Lan and her box
@shot(1, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); countryside(s, night=False)
    title(s.cr, 'THỊ XÃ Ở NAM ĐỊNH', 300, 62, k=s.at(.5))
    lan(s, 540, F+30, 185, 'glad', 'wave' if s.u < .45 else 'hang', walk=(1250, 0, .3))
    tag(s.cr, 540, 1530, 'BÀ LAN · 60 TUỔI', '#1C2438', 40, k=s.at(.3))

@shot(2)
def _(s):
    s.cam(1.45, 1.6, 540, 930); countryside(s)
    lan(s, 540, F, 185, 'happy', 'explain', say=True)
    tag(s.cr, 540, 590, 'nhân vật giả định', '#1C2438', 40, k=s.at(.1))

@shot(3, sfx='click@.15 click@.5')
def _(s):
    s.cam(1.0, 1.12, 640, 1000); op = s.ramp(.1, .35)
    home(s, op, blur=False); cr = s.cr
    scarves(cr, 830, 1012, 300, 4); box(cr, 760, 1012, 140, 62, '#A8342C', 10, 6, s.ramp(.5, .7))
    lan(s, 420, F, 180, 'calm', 'point_r', yaw=38, gest=s.ramp(.0, .25), look=(.9, 0))
    title(cr, 'trong tủ quần áo...', 280, 54, k=s.at(.05))

@shot(3, .6, 'ding@0')
def _(s):
    s.cam(1.0, 1.15, 540, 1000); stage(s, 'bedroom', spot=(540, 900), rgb=(1, .85, .55))
    cr = s.cr; lift = s.ramp(0, .7)
    obj(s, lambda c: jewel_box(c, 540, 1130, 420, 0, False))
    obj(s, lambda c: scarves(c, 540, 1100-lift*430, 520, 4))
    for k in range(3): sparkle(cr, 330+k*210, 1000+(k % 2)*180, 34*s.ramp(.5, .8)+.1, s.t)

@shot(4, sfx='ding@.05 pop@.3 pop@.5 pop@.7')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); table_top(s); cr = s.cr
    glow(cr, 540, 1000, 600, (1, .85, .5), .25)
    obj(s, lambda c: jewel_box(c, 540, 1190, 520, s.ramp(0, .12), False))
    obj(s, lambda c: [scaled(c, 230+k*130, 700, s.at(.18+k*.04), lambda c2, k=k: ring(c2, 230+k*130, 700, 55)) for k in range(3)])
    obj(s, lambda c: [scaled(c, 760, 690+k*120, s.at(.42+k*.08), lambda c2, k=k: necklace(c2, 760, 620+k*150, 260, 90)) for k in range(2)])
    obj(s, lambda c: scaled(c, 540, 960, s.at(.66), lambda c2: (cloth(c2, 540, 970, 420), [coin(c2, 440+k*100, 940-(k % 2)*20, 62, '999') for k in range(3)])))
    for k, (x, y, lab) in enumerate(((360, 540, 'nhẫn trơn'), (760, 540, 'dây chuyền'), (540, 1090, 'đồng vàng gói vải'))):
        tag(cr, x, y, lab, '#1C2438', 38, k=s.at((.22, .46, .7)[k]))

@shot(5, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); home(s); cr = s.cr
    lan(s, 300, F, 170, 'glad', 'hold', yaw=30, prop=lambda c: jewel_box(c, 300, chest(F, 170)+90, 190, 1))
    act(s, DAUGHTER, 790, F, 170, 'happy', 'chest', yaw=-25, seed=1.2)
    bubble(cr, 540, 420, 620, 300, (360, 640), s.at(.3), True)
    if s.u > .35:
        obj(s, lambda c: [ring(c, 450, 420, 70), ring(c, 560, 420, 70)])
        text(cr, 'đám cưới con gái', 660, 530, 40, '#A02838', anchor=.75)
        for k in range(3): sparkle(cr, 680+k*40, 350+k*45, 22, s.t)

@shot(6, sfx='pop@0')
def _(s):
    s.cam(1.0, 1.08); room(s, 'night'); cr = s.cr
    window(cr, 80, 260, 340, 400, True); box(cr, 420, 1010, 640, 240, '#4A5288', 60, 8); box(cr, 880, 940, 170, 130, '#8A90B8', 50, 8); soften(s, 3.5)
    act(s, OLDMAN, 760, 1330, 140, 'sad', 'chest', legs='sit', seed=2)
    box(cr, 420, 1190, 640, 190, '#5A64A0', 60, 8)
    lan(s, 250, F, 170, 'worry', 'give', yaw=50, gest=s.ramp(.1, .5), prop=lambda c: ring(c, 250+170*1.5, chest(F, 170)+60, 34))
    tag(cr, 540, 300, 'phòng khi ốm đau', '#8A2A30', 52, k=s.at(.1))

@shot(6, .5, 'click@.2 click@.4 click@.6 click@.8')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); countryside(s); cr = s.cr
    obj(s, lambda c: house(c, 330, F-80, 480, False, '#E8D0A8'))
    for k in range(5): line(cr, [(170+k*25, 1000+k*30), (210+k*25, 1040+k*22)], '#6A4A3A', 9)
    hammer = math.sin(s.t*9)
    act(s, SON, 820, F, 160, 'serious', ((-1.0, -.2+hammer*.5, 'fist', 200), None), yaw=-40)
    obj(s, lambda c: (line(c, [(660, chest(F, 160)-30+hammer*80), (600, chest(F, 160)-90+hammer*110)], '#6A4A2A', 22), box(c, 565, chest(F, 160)-130+hammer*110, 80, 56, '#8A8E9A', 10, 6)))
    tag(cr, 540, 320, 'vốn sửa nhà', '#2A5A3A', 56, k=s.at(.1))

@shot(7, sfx='pop@.3')
def _(s):
    s.cam(1.35, 1.5, 540, 850); classroom(s); cr = s.cr
    act(s, EXPERT, 800, F, 150, 'glad', 'point_l', yaw=-20, say=False, seed=1)
    for k, (v, c) in enumerate(((.4, '#F4BE2C'), (.33, '#4AA8E0'), (.27, '#7FCF8A'))):
        a0 = sum((.4, .33, .27)[:k])*TAU-1.57; cr.move_to(370, 540); cr.arc(370, 540, 190*s.at(.1, 2), a0, a0+v*TAU); cr.close_path(); col(cr, c); cr.fill_preserve(); col(cr, INK); cr.set_line_width(6); cr.stroke()
    text(cr, '"phân bổ danh mục đầu tư"', 540, 300, 50, '#F4F0E0', maxw=860)
    lan(s, 280, F+40, 170, 'doubt', 'think', yaw=18, look=(.6, -.8))
    qmark(cr, 420, 800, 140, s.at(.55))

@shot(8, sfx='rise@.05')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    price = int(round(mix(100, 134, s.ramp(.15, .8))))
    obj(s, lambda c: tv(c, 700, 640, 640, 'BẢN TIN: GIÁ VÀNG TĂNG', lambda c2: (line_chart(c2, 410, 460, 580, 250, [1, 1.4, 1.2, 2, 2.4, 2.2, 3, 3.6], s.ramp(.1, .8), panel=False))))
    lan(s, 250, F, 170, 'happy' if s.u > .55 else 'calm', 'heart', yaw=25, look=(.8, -.5))

@shot(8, .55, 'rise@.1 ding@.7')
def _(s):
    s.cam(1.0, 1.1, 540, 950); countryside(s); cr = s.cr
    obj(s, lambda c: well(c, 640, 1360, 440, mix(.25, .85, s.ramp(.05, .7)), s.t))
    lan(s, 250, F, 165, 'glad' if s.u > .5 else 'calm', 'think' if s.u < .5 else 'heart', yaw=40, look=(.9, .2))
    arrow(cr, (900, 1230), (900, 850), '#4AD0FF', 26, s.ramp(.2, .6))
    title(cr, 'như nước giếng đầy hơn', 330, 56, k=s.at(.1))

@shot(9, sfx='pop@.1 pop@.3 pop@.5')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    for k, (who, x) in enumerate(((MAN, 180), (WOMAN, 900), (OLDMAN, 360), (DAUGHTER, 720))):
        if s.u > k*.13: act(s, who, x, F-90, 118, 'calm', 'hold', seed=k, prop=lambda c, x=x: jewel_box(c, x, chest(F-90, 118)+60, 130, 0))
    lan(s, 540, F+60, 160, 'glad', 'hold', prop=lambda c: jewel_box(c, 540, chest(F+60, 160)+80, 180, 0))

@shot(10, sfx='pop@.1 pop@.35 pop@.6')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'plum'); cr = s.cr
    for j in range(5):
        for k in range(6):
            if j*6+k < s.u*44: obj(s, lambda c: house(c, 110+k*172+(j % 2)*40, 520+j*110, 120, True), .15) if False else house(cr, 110+k*172+(j % 2)*40, 430+j*105, 105, True)
    for k, (lab, fn) in enumerate((('chiếc hộp', lambda c: jewel_box(c, 220, 1240, 250, 1)), ('ngăn tủ', lambda c: (box(c, 420, 1120, 250, 180, '#7A4428', 12, 7), box(c, 440, 1090, 210, 90, '#8A5234', 8, 6), ring(c, 500, 1095, 28), ring(c, 570, 1095, 28), ell(c, 545, 1145, 24, 9, '#F4C24A', 4))), ('két nhỏ', lambda c: safe(c, 860, 1310, 240)))):
        a = .1+k*.28
        obj(s, lambda c, fn=fn, x=220+k*320: scaled(c, x, 1220, s.at(a), fn)); tag(cr, 220+k*320, 1420, lab, '#1C2438', 36, k=s.at(a+.05))
    title(cr, 'HÀNG TRIỆU GIA ĐÌNH', 250, 66, k=s.at(.05))

@shot(11, sfx='thump@.2')
def _(s):
    s.cam(1.0, 1.1, 540, 950); stage(s, 'wine', spot=(540, 700), rgb=(1, .8, .4)); cr = s.cr
    title(cr, 'VÌ SAO NGƯỜI VIỆT', 300, 68, k=s.at(.1)); title(cr, 'THÍCH GIỮ VÀNG?', 410, 80, k=s.at(.25))
    obj(s, lambda c: gold_bar(c, 540, 700, 380)); sparkle(cr, 760, 620, 50, s.t)
    act(s, EXPERT, 540, F+60, 160, 'think', 'think', look=(0, -1))
    qmark(cr, 220, 900, 180, s.at(.4)); qmark(cr, 870, 960, 140, s.at(.55))

@shot(12, sfx='pop@.05 pop@.35 pop@.65')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'stage'); cr = s.cr
    def hist(c): card(c, 230, 620, 300, 340); clock(c, 230, 580, 100, 8, 40); text(c, 'lịch sử', 230, 750, 46, '#2A2A48')
    def fam(c): card(c, 540, 850, 300, 340); house(c, 540, 870, 190); text(c, 'gia đình', 540, 980, 46, '#2A2A48')
    def gov(c): card(c, 850, 620, 300, 340); doc(c, 850, 590, 150, 'QUY ĐỊNH'); text(c, 'nhà nước', 850, 750, 46, '#2A2A48')
    for k, (fn, x, y) in enumerate(((hist, 230, 620), (fam, 540, 850), (gov, 850, 620))):
        obj(s, lambda c, fn=fn, x=x, y=y, k=k: scaled(c, x, y, s.at(.02+k*.3), fn))
    act(s, EXPERT, 540, F+80, 135, 'calm', 'explain' if s.u < .66 else 'present', say=True)
    title(cr, 'CÂU TRẢ LỜI NẰM Ở...', 280, 58)

@shot(13, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 900); stage(s, 'wine', spot=(540, 750), rgb=(1, .7, .3)); cr = s.cr
    obj(s, lambda c: gold_bar(c, 540, 750, 460))
    swing = math.sin(s.t*3)*.08*s.ramp(.2, .4)
    cr.save(); cr.translate(700, 830); cr.rotate(swing); line(cr, [(0, 0), (60, 150)], '#F4F0E0', 6)
    if s.u > .25: box(cr, -40, 140, 260, 160, '#FBF7EA', 18, 7); text(cr, 'CÁI GIÁ', 90, 215, 52, '#B81E2C'); text(cr, '?', 90, 280, 60, '#B81E2C')
    cr.restore()
    act(s, EXPERT, 250, F+40, 160, 'serious', 'point_r', yaw=20, say=True)

@shot(14, sfx='ding@.1')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'plum'); cr = s.cr
    title(cr, 'SERIES MỚI', 320, 56, k=s.at(0))
    for k, (lab, fn) in enumerate((('VÀNG', lambda c: gold_bar(c, 230, 720, 240)), ('USD', lambda c: note(c, 540, 720, 260, '#7FBF8A', '$')), ('TỶ GIÁ', lambda c: (arrow(c, (770, 690), (950, 690), '#4AD0FF', 20), arrow(c, (950, 760), (770, 760), '#FF9A4A', 20))))):
        obj(s, lambda c, fn=fn, x=230+k*310, k=k: scaled(c, x, 720, s.at(.15+k*.18), fn)); tag(cr, 230+k*310, 900, lab, '#C8202C', 48, k=s.at(.18+k*.18))
    tag(cr, 540, 1150, 'TẬP 1', '#1C2438', 90, k=s.at(.7))

@shot(15, sfx='click@.4')
def _(s):
    s.cam(1.05, 1.45, 540, 1150); table_top(s)
    glow(s.cr, 540, 1100, 500, (1, .85, .5), .3)
    lan(s, 540, F+120, 185, 'calm', 'hold', prop=lambda c: jewel_box(c, 540, chest(F+120, 185)+130, 300, s.ramp(.3, .7)))


# ---------------------------------------------------------------- part 2: gold in family life
@shot(16)
def _(s):
    s.cam(1.0, 1.1); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: line_chart(c, 190, 430, 700, 430, [1, 2, 1.6, 2.8, 2.5, 3.4], s.ramp(0, .5), '#7FE0A0'))
    cross_mark(cr, 540, 640, 150, s.at(.5))
    obj(s, lambda c: gold_bar(c, 540, 1040, 340))
    act(s, EXPERT, 540, F+90, 125, 'calm', 'stop', say=True)
    title(cr, 'không chỉ là đầu tư', 300, 62, k=s.at(.1))

@shot(17, sfx='ding@.1 ding@.45')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    for k, (lab, fn) in enumerate((('đám cưới', lambda c: (ring(c, 180, 640, 55), ring(c, 270, 640, 55))), ('sinh con', lambda c: (ell(c, 540, 650, 80, 95, '#F6CBA0', 6), box(c, 462, 660, 156, 110, '#F08C9A', 40, 6), ring(c, 540, 740, 30))), ('lúc ốm đau', lambda c: (box(c, 790, 570, 160, 150, '#FFF4EC', 24, 7), box(c, 850, 590, 40, 110, '#E8303A', 6, 0), box(c, 815, 625, 110, 40, '#E8303A', 6, 0))))):
        x = 230+k*310; obj(s, lambda c, fn=fn, k=k, x=x: scaled(c, x, 650, s.at(.08+k*.28), fn)); tag(cr, x, 860, lab, '#1C2438', 38, k=s.at(.1+k*.28))
    lan(s, 540, F+50, 160, 'glad', 'present', gest=s.ramp(0, .3))

@shot(18, sfx='ding@.1')
def _(s):
    s.cam(1.0, 1.12, 540, 950); room(s, 'shop'); cr = s.cr
    text(cr, '囍', 540, 520, 300, '#FFD97A', font='Microsoft YaHei')
    soften(s, 2.5); glow(cr, 540, 800, 700, (1, .85, .5), .2)
    act(s, DAUGHTER, 540, F, 172, 'happy', 'chest', prop=lambda c: necklace(c, 540, chest(F, 172)-70, 170, 80))
    act(s, LAN, 190, F, 160, 'glad', 'give', yaw=45, seed=1, prop=lambda c: necklace(c, 420, chest(F, 160)+20, 130, 55))
    act(s, WOMAN, 890, F, 160, 'glad', 'take', yaw=-45, seed=2, prop=lambda c: ring(c, 660, chest(F, 160)+20, 30))
    title(cr, 'VÀNG CƯỚI', 300, 70, k=s.at(.05))

@shot(18, .55, 'pop@.1 pop@.35 pop@.6')
def _(s):
    s.cam(1.5, 1.65, 540, 930); room(s, 'shop'); soften(s, 3); cr = s.cr
    act(s, DAUGHTER, 540, F, 175, 'happy', 'cheek', prop=lambda c: necklace(c, 540, chest(F, 175)-80, 180, 90))
    hx, hy = headxy(540, F, 175)
    if s.u > .6: obj(s, lambda c: [ring(c, hx+k*190, hy+60, 20) for k in (-1, 1)])
    for k, lab in enumerate(('nhẫn', 'dây chuyền', 'bông tai')):
        tag(cr, (330, 540, 750)[k], 560, lab, '#C8202C', 34, k=s.at(.08+k*.27))

@shot(19, sfx='ding@.1')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); home(s); cr = s.cr
    act(s, WOMAN, 700, F, 170, 'happy', 'hold', yaw=-20, prop=lambda c: (ell(c, 700, chest(F, 170)+30, 62, 66, '#F6CBA0', 6), box(c, 625, chest(F, 170)+70, 150, 130, '#8AC8E8', 55, 6), line(c, [(675, chest(F, 170)+22), (692, chest(F, 170)+22)], INK, 6), line(c, [(708, chest(F, 170)+22), (725, chest(F, 170)+22)], INK, 6)))
    lan(s, 280, F, 170, 'happy', 'give', yaw=45, seed=1, gest=s.ramp(.1, .5), prop=lambda c: ring(c, 530, chest(F, 170)+40, 42))
    tag(cr, 540, 330, 'quà mừng con trẻ chào đời', '#1C2438', 48, k=s.at(.15))

@shot(19, .5, 'pop@.2')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); home(s); cr = s.cr
    obj(s, lambda c: (box(c, 880, 1300, 180, 220, '#C85A6A', 24, 8), box(c, 930, 1265, 80, 46, '#8A3A4A', 14, 6)))
    act(s, DAUGHTER, 750, F, 172, 'happy', 'take', yaw=-30, prop=lambda c: jewel_box(c, 530, chest(F, 172)+70, 220, 1))
    lan(s, 300, F, 170, 'sad' if s.u > .5 else 'glad', 'give', yaw=40)
    tag(cr, 540, 340, 'của hồi môn', '#C8202C', 62, k=s.at(.1))

@shot(20, sfx='thump@.1')
def _(s):
    s.cam(1.0, 1.1, 540, 950); room(s, 'bank'); cr = s.cr
    box(cr, 320, 240, 440, 130, '#FFFFFF', 20, 8); box(cr, 515, 262, 50, 88, '#E8303A', 6, 0); box(cr, 496, 281, 88, 50, '#E8303A', 6, 0); soften(s, 2)
    act(s, CLERK, 830, F, 165, 'calm', 'take', yaw=-45, seed=2, prop=lambda c: (notes_stack(c, 630, chest(F, 165)+80, 5, 150)))
    lan(s, 290, F, 170, 'worry', 'give', yaw=40, gest=s.ramp(.15, .5), prop=lambda c: ring(c, 515, chest(F, 170)+40, 40))
    tag(cr, 540, 520, 'lúc cần tiền gấp', '#8A2A30', 52, k=s.at(.3))

@shot(21, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 900); goldshop(s)
    act(s, EXPERT, 280, F+40, 165, 'wow' if s.u > .5 else 'calm', 'think', yaw=25)
    act(s, LAN, 780, F+40, 165, 'glad', 'explain', yaw=-30, say=True, seed=1)
    bubble(s.cr, 540, 500, 560, 220, (700, 760), s.at(.35))
    if s.u > .4: text(s.cr, 'đo vàng theo', 540, 480, 46, '#2A2A48'); text(s.cr, 'CÂY · CHỈ', 540, 565, 72, '#B8782A')

@shot(22, sfx='thump@.3 ding@.55')
def _(s):
    s.cam(1.0, 1.1, 540, 800); stage(s, 'plum'); cr = s.cr
    tilt = .02*math.sin(s.t*5)*(1-s.ramp(.4, .7))
    obj(s, lambda c: scale(c, tilt, lambda c2, x, y: gold_bar(c2, x, y-22, 210), lambda c2, x, y: (box(c2, x-80, y-110, 160, 110, '#8A90A8', 14, 7), text(c2, '37,5 g', x, y-40, 42, '#FFFFFF')), 540, 640, 290), .3)
    tag(cr, 540, 390, '1 LƯỢNG (1 CÂY) = 37,5 g', '#C8202C', 54, k=s.at(.25))

@shot(23, sfx='click@.2 click@.26 click@.32 click@.38 click@.44 click@.5 click@.56 click@.62 click@.68 click@.74')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'stage'); cr = s.cr
    split = s.ramp(.08, .35)
    if split < 1: obj(s, lambda c: gold_bar(c, 540, 500, 420*(1-split*.4), '1 LƯỢNG'))
    obj(s, lambda c: [scaled(c, 540, 500, 1 if s.u > .2+k*.06 else 0, lambda c2: None) for k in range(1)])
    for k in range(10):
        if s.u > .18+k*.06: obj(s, lambda c, k=k: ring(c, 190+(k % 5)*175, 780+(k//5)*220, 62), .2); text(cr, f'{k+1} chỉ', 190+(k % 5)*175, 880+(k//5)*220, 34, '#E8EEFF')
    tag(cr, 540, 1270, '1 chỉ = 3,75 g', '#C8202C', 62, k=s.at(.75))

@shot(24, sfx='pop@.2 pop@.5')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='BẢNG GIÁ'); cr = s.cr
    obj(s, lambda c: card(c, 320, 660, 440, 420, '#1C2438'))
    text(cr, 'TRONG NƯỚC', 320, 530, 44, '#FFD97A'); text(cr, 'đồng / LƯỢNG', 320, 660, 54, '#FFFFFF', maxw=400); text(cr, 'đồng / CHỈ', 320, 760, 54, '#FFFFFF', maxw=400)
    obj(s, lambda c: scaled(c, 780, 660, s.at(.5), lambda c2: (card(c2, 780, 660, 380, 420, '#1C2438'), globe(c2, 780, 600, 90, s.t), text(c2, 'USD / ounce', 780, 780, 48, '#FFFFFF'))))
    act(s, CLERK, 540, F+60, 160, 'calm', 'point_l' if s.u < .5 else 'point_r', say=True)

@shot(25, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='GIÁ VÀNG MIẾNG SJC'); cr = s.cr
    obj(s, lambda c: card(c, 540, 680, 800, 480, '#1C2438'))
    text(cr, 'bán ra · cuối tháng 12/2026', 540, 510, 40, '#C8D8F0')
    text(cr, '≈134 triệu', 540, 660, 130, '#FFD97A'); text(cr, 'đồng / lượng', 540, 730, 42, '#FFFFFF')
    if s.u > .55: line(cr, [(200, 775), (880, 775)], '#FFFFFF', 3, .5); text(cr, '1 chỉ ≈ 13,4 triệu', 540, 860, 70, '#8FE8B0')
    act(s, CLERK, 270, F+60, 160, 'calm', 'point_up', say=True)
    lan(s, 780, F+60, 160, 'wow', 'hang', yaw=-25, look=(-.4, -.9))

@shot(26)
def _(s):
    s.cam(1.0, 1.15, 540, 1050); table_top(s); cr = s.cr
    obj(s, lambda c: [ring(c, 300+k*120, 1150, 55) for k in range(3)])
    obj(s, lambda c: [notes_stack(c, 730+k*110, 1180, int(4+k*3*s.ramp(.1, .7)), 120) for k in range(2)])
    lan(s, 540, F-300, 130, 'serious', 'chest', legs='sit', shadow=False) if False else act(s, MAN, 540, F+80, 150, 'think', 'think', look=(0, .6))
    tag(cr, 540, 430, 'vài chỉ = một khoản đáng kể', '#1C2438', 46, k=s.at(.1))

@shot(27, sfx='fall@.2')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: line_chart(c, 90, 430, 900, 560, [172, 190, 176, 165, 168, 150, 141, 134], s.ramp(.05, .65), '#FF8A6A', 120, 200))
    text(cr, 'SJC trong năm 2026', 540, 510, 40, '#C8D8F0')
    lan(s, 280, F+70, 155, 'worry' if s.u > .4 else 'calm', 'cheek' if s.u > .5 else 'hang', yaw=15, look=(.5, -.8))
    tag(cr, 740, 1180, 'phần sau sẽ nói', '#1C2438', 44, k=s.at(.65))

@shot(28, sfx='ding@.2 click@.6')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'bedroom', rgb=(1, .9, .6)); cr = s.cr
    holding(s, lambda c: (gold_bar(c, 540, 900, 560), [sparkle(c, 330+k*220, 800+(k % 2)*200, 40, s.t) for k in range(3)]), 540, 900, 430, 230, LAN)
    for k, lab in enumerate(('cầm được', 'nhìn thấy', 'cân được')):
        tag(cr, 210+k*330, 380, lab, '#C8202C', 42, k=s.at(.1+k*.28))

@shot(29, sfx='pop@.1 pop@.4')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'plum'); cr = s.cr
    def pw(c): card(c, 300, 640, 380, 250); text(c, 'mật khẩu', 300, 590, 46, '#2A2A48'); [ell(c, 180+k*60, 690, 18, 18, '#2A2A48', 0) for k in range(5)]
    def ap(c): card(c, 790, 640, 300, 320); box(c, 710, 520, 160, 160, '#4A7AE8', 36, 7); text(c, 'APP', 790, 620, 52, '#FFFFFF'); text(c, 'ứng dụng', 790, 750, 40, '#2A2A48')
    obj(s, lambda c: (pw(c), ap(c))); cross_mark(cr, 300, 640, 110, s.at(.2)); cross_mark(cr, 790, 640, 110, s.at(.55))
    lan(s, 540, F+40, 170, 'happy', 'hold_hi', prop=lambda c: gold_bar(c, 540, chest(F+40, 170)+40, 300))

@shot(30, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 950); past_market(s); cr = s.cr
    obj(s, lambda c: [note(c, 640+math.sin(s.t*2+k)*60, 560+k*110+s.u*200, 190*(1-.5*s.u), '#C8B890', '₫', math.sin(s.t*3+k)*.7) for k in range(5)])
    act(s, person(LAN, hair='#241C20', wrinkle=False), 330, F, 172, 'worry', 'hold', yaw=20, look=(.8, -.3), prop=lambda c: notes_stack(c, 340, chest(F, 172)+130, 5, 170, '#C8B890'))
    title(cr, 'khi tiền mất giá rất nhanh', 300, 56, k=s.at(.1))

@shot(31, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.3, 540, 700); stage(s, 'past'); cr = s.cr
    year = int(round(mix(2026, 1985, s.ramp(.25, .95))))
    obj(s, lambda c: clockface_spin(c, 540, 700, 280, -s.t*(1+4*s.ramp(.25, .9))))
    tag(cr, 540, 1120, str(year), '#1C2438', 100)
    title(cr, 'QUAY VỀ QUÁ KHỨ', 290, 66, k=s.at(.1))


# ---------------------------------------------------------------- part 3: the 1980s
def young_lan(): return person(LAN, hair='#241C20', wrinkle=False, top='#7A8A6A', bun=True)

@shot(32, sfx='shutter@.02')
def _(s):
    s.cam(1.0, 1.12, 540, 950); past_market(s); cr = s.cr
    act(s, young_lan(), 300, F, 165, 'calm', 'hold', walk=(-150, 0, .6), prop=lambda c: basket(c, mix(-150, 300, s.ramp(0, .6)), chest(F, 165)+110, 220))
    act(s, MAN, 800, F, 160, 'calm', 'hang', yaw=-30, seed=1)
    title(cr, 'GIỮA THẬP NIÊN 1980', 300, 68, k=s.at(.1))

@shot(33, sfx='pop@.2 rise@.45')
def _(s):
    s.cam(1.0, 1.08); past_market(s); cr = s.cr
    obj(s, lambda c: scaled(c, 260, 330, s.at(.02), lambda c2: calendar(c2, 260, 330, 260, 'ĐỔI TIỀN', '1985', '#7A5A2A')))
    price = s.ramp(.4, .9)
    for k, x in enumerate((650, 860)):
        arrow(cr, (x, 640), (x, 640-280-k*80), '#FF5A4A', 28, price)
    obj(s, lambda c: tag(c, 750, 720, 'GIÁ CẢ', '#C8202C', 52, k=s.at(.4)))
    act(s, young_lan(), 290, F+30, 165, 'shock' if s.u > .5 else 'calm', 'shock' if s.u > .55 else 'hang', yaw=10, look=(.8, -.8))
    act(s, CLERK, 790, F+30, 160, 'flat', 'present', yaw=-25, seed=1)

@shot(34, sfx='thump@.35 rise@.05')
def _(s):
    s.cam(1.0, 1.15, 540, 700); stage(s, 'wine', rgb=(1, .4, .3)); cr = s.cr
    n = int(round(775*s.ramp(.05, .55)))
    text(cr, 'LẠM PHÁT 1986', 540, 360, 60, '#FFE9A8'); text(cr, f'≈{n}%', 540, 640, 250, '#FF6A5A')
    text(cr, 'theo số liệu thường được trích dẫn', 540, 720, 36, '#C8D8F0')
    act(s, young_lan(), 540, F+80, 160, 'shock', 'cheek', look=(0, -1))

@shot(35, sfx='pop@.3 pop@.55')
def _(s):
    s.cam(1.0, 1.08); classroom(s); cr = s.cr
    bar(cr, 320, 800, 180, 420, '#F4BE2C', 'cách tính A', '≈775%', s.ramp(.1, .4), '#E8F4E8')
    bar(cr, 750, 800, 180, 318, '#4AA8E0', 'chỉ số bán lẻ', 'thấp hơn', s.ramp(.45, .75), '#E8F4E8')
    act(s, EXPERT, 540, F+80, 140, 'calm', 'point_l' if s.u < .5 else 'point_r', say=True)

@shot(36, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.2, 540, 1000); past_market(s); cr = s.cr
    for k in range(14):
        v = (s.t*.5+k*.173) % 1
        obj(s, lambda c, k=k, v=v: note(c, 90+(k*241) % 900, 300+v*900, 170, '#C8B890', '₫', s.t*3+k), .15)
    act(s, young_lan(), 540, F, 175, 'worry', 'cheek')
    title(cr, 'MỘT CƠN LẠM PHÁT KHỦNG KHIẾP', 300, 50, k=s.at(.1))

@shot(37, sfx='fall@.25')
def _(s):
    s.cam(1.0, 1.08); past_market(s); cr = s.cr
    k = s.ramp(.25, .85)
    obj(s, lambda c: calendar(c, 850, 370, 230, 'SAU', '1 năm' if s.u > .3 else '0', '#7A5A2A'))
    for j in range(12):
        if j < int(round(mix(12, 2, k))): obj(s, lambda c, j=j: (ell(c, 590+(j % 4)*120, 1000-(j//4)*120, 55, 46, '#F4F0E0', 6), ell(c, 590+(j % 4)*120, 975-(j//4)*120, 24, 14, '#D8D0B8', 4)), .15)
    act(s, young_lan(), 260, F, 170, 'sad' if k > .5 else 'calm', 'hold', yaw=25, look=(.9, 0), prop=lambda c: notes_stack(c, 290, chest(F, 170)+130, 5, 160, '#C8B890'))
    tag(cr, 440, 380, 'cùng số tiền → mua được ít hơn', '#8A2A30', 40, k=s.at(.4))

@shot(38, sfx='click@.6')
def _(s):
    s.cam(1.1, 1.3, 540, 1050); home(s, night=True); cr = s.cr
    act(s, young_lan(), 420, F, 180, 'sad', 'hold', yaw=20, look=(.6, .8), prop=lambda c: (notes_stack(c, mix(460, 620, s.ramp(.5, .9)), chest(F, 180)+110, 5, 180, '#C8B890')))
    obj(s, lambda c: (box(c, 660, 1180, 300, 190, '#8A5A34', 16, 8), box(c, 680, 1140, 260, 60, '#6A3A24', 10, 7)))
    tag(cr, 540, 620, 'bài học đau đớn', '#8A2A30', 50, k=s.at(.15))

@shot(39, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    race = s.ramp(.1, .8)
    bar(cr, 250, 800, 200, 400, '#4AA8E0', 'lãi tiết kiệm', '', race*.3)
    bar(cr, 830, 800, 200, 400, '#FF6A5A', 'giá cả tăng', '', race)
    arrow(cr, (540, 500), (540, 780), '#FFD97A', 20, s.ramp(.55, .85))
    act(s, young_lan(), 540, F+110, 135, 'worry', 'shrug', gest=s.ramp(.3, .6))
    title(cr, 'tài sản bốc hơi từng ngày', 300, 56, k=s.at(.5))
    for k in range(4):
        v = (s.t*.4+k/4) % 1; ell(cr, 200+k*40, 1150-v*300, 24+v*30, 18+v*22, '#D8D8E0', 0, .5*(1-v))

@shot(40, sfx='coins@.5')
def _(s):
    s.cam(1.0, 1.08); past_market(s); cr = s.cr
    swap = s.ramp(.1, .5)
    obj(s, lambda c: notes_stack(c, mix(400, 640, swap), 900, 5, 160, '#C8B890'), .2)
    arrow(cr, (420, 640), (680, 640), '#4AD0FF', 22, s.ramp(.1, .4))
    for k, (lab, fn) in enumerate((('hàng hóa', lambda c: basket(c, 200, 520, 200, 6)), ('vàng', lambda c: gold_bar(c, 540, 480, 220)), ('ngoại tệ', lambda c: note(c, 880, 480, 220, '#7FBF8A', '$')))):
        obj(s, lambda c, fn=fn, k=k: scaled(c, 200+k*340, 480, s.at(.4+k*.14), fn)); tag(cr, 200+k*340, 640+40, lab, '#1C2438', 38, k=s.at(.42+k*.14))
    act(s, young_lan(), 300, F+40, 160, 'serious', 'give', yaw=45, prop=lambda c: notes_stack(c, 545, chest(F+40, 160)+60, 4, 120, '#C8B890'))
    act(s, MAN, 780, F+40, 160, 'calm', 'take', yaw=-45, seed=1, prop=lambda c: ring(c, 570, chest(F+40, 160)+20, 30))

@shot(41, sfx='fall@.55 ding@.8')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    obj(s, lambda c: line_chart(c, 190, 340, 700, 460, [9, 10, 8.5, 6, 3.5, 2, 1.4, 1], s.ramp(.1, .8), '#8FE8B0'))
    title(cr, 'ĐỔI MỚI', 290, 66, k=s.at(.05)); text(cr, 'lạm phát hạ xuống', 540, 440, 40, '#FFFFFF')
    act(s, young_lan(), 380, F, 165, 'glad', 'hang', walk=(100, 0, .7))
    act(s, MAN, 720, F, 160, 'happy', 'wave', seed=1)

@shot(42, sfx='thump@.2')
def _(s):
    s.cam(1.5, 1.75, 540, 870); stage(s, 'past')
    act(s, young_lan(), 540, F, 180, 'serious', 'think', look=(-.3, -.4))
    bubble(s.cr, 760, 520, 280, 200, (640, 720), s.at(.1), True)
    if s.u > .2: note(s.cr, 760, 520, 190, '#C8B890', '₫', -.15)

@shot(43, sfx='ding@.55')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); home(s); cr = s.cr
    lan(s, 290, F, 172, 'glad', 'give', yaw=45, say=True, prop=lambda c: ring(c, 520, chest(F, 172)+30, 40))
    act(s, DAUGHTER, 760, F, 170, 'glad' if s.u > .5 else 'calm', 'take', yaw=-45, seed=1)
    bubble(cr, 540, 430, 700, 250, (390, 690), s.at(.45))
    if s.u > .5: text(cr, '"có vàng trong nhà', 540, 420, 56, '#7A2A22'); text(cr, 'thì không sợ"', 540, 500, 56, '#7A2A22')

@shot(44, sfx='pop@.35 pop@.65')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    bar(cr, 330, 900, 210, 430, '#FF8A4A', '2008', '2 con số', s.ramp(.3, .55))
    bar(cr, 750, 900, 210, 390, '#FF6A5A', '2011', '2 con số', s.ramp(.6, .85))
    title(cr, 'LẠM PHÁT TRỞ LẠI', 290, 64, k=s.at(.1))
    lan(s, 540, F+90, 150, 'worry' if s.u > .4 else 'calm', 'think', look=(0, -1))

@shot(45, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); street(s, night=True); cr = s.cr
    obj(s, lambda c: (house(c, 800, F-90, 330, True), gold_bar(c, 800, F-190, 110)))
    for k, who in enumerate((LAN, MAN, WOMAN)):
        act(s, who, 0, F+k*10, 140, 'calm', 'hold', walk=(-200-k*240, 0, 1.3), seed=k) if False else act(s, who, mix(-100-k*220, 620-k*200, s.ramp(0, .9)), F+k*14, 140, 'calm' if s.u < .7 else 'glad', 'hang', yaw=70 if s.u < .9 else 0, legs='walk' if s.u < .9 else 'stand', seed=k)
    title(cr, 'chỗ trú chân quen thuộc', 300, 58, k=s.at(.3))

@shot(46)
def _(s):
    s.cam(1.3, 1.45, 540, 900); home(s)
    lan(s, 540, F, 180, 'serious', 'stop', say=True, tilt=math.sin(s.t*4)*.05)
    tag(s.cr, 540, 540, 'không phải ngẫu nhiên', '#1C2438', 46, k=s.at(.25))

@shot(47, sfx='pop@.3 pop@.6')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    obj(s, lambda c: icon_shield(c, 540, 560, 360))
    obj(s, lambda c: gold_bar(c, 540, 690, 180))
    lan(s, 260, F, 168, 'serious', 'cross', yaw=15)
    act(s, DAUGHTER, 820, F, 165, 'serious', 'cross', yaw=-15, seed=1)
    tag(cr, 260, 1540-20, 'thế hệ 1', '#1C2438', 34, k=s.at(.3)); tag(cr, 820, 1520, 'thế hệ 2', '#1C2438', 34, k=s.at(.55))
    title(cr, 'PHẢN XẠ PHÒNG VỆ', 290, 64, k=s.at(.05))

@shot(48)
def _(s):
    s.cam(1.55, 1.7, 540, 850); stage(s, 'plum')
    act(s, EXPERT, 540, F, 175, 'think', 'think', say=True)
    qmark(s.cr, 760, 700, 140, s.at(.2))

@shot(49, sfx='ding@.3 ding@.45 ding@.6 ding@.75')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    obj(s, lambda c: (card(c, 540, 700, 760, 500), text(c, 'ƯU ĐIỂM THỰC TẾ', 540, 530, 56, '#2A2A48'), [(box(c, 230, 590+k*90, 620, 66, '#EDE8DA', 18, 4), check_mark(c, 280, 622+k*90, 30, s.at(.25+k*.15))) for k in range(4)]))
    act(s, CLERK, 540, F+80, 150, 'glad', 'present', say=True)


# ---------------------------------------------------------------- part 4: four practical strengths
def point_no(cr, n, label, k):
    tag(cr, 540, 290, f'{n}. {label}', '#C8202C', 54, k=k)

@shot(50, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    lan(s, 540, F, 170, 'glad', 'hold', walk=(150, 0, .8), prop=lambda c: ring(c, mix(150, 540, s.ramp(0, .8)), chest(F, 170)+90, 40))
    point_no(cr, 1, 'ĐÂU CŨNG BÁN ĐƯỢC', s.at(.1))

@shot(51, sfx='pop@.1 pop@.4 pop@.7')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'green'); cr = s.cr
    for k, (x, y, lab, big) in enumerate(((300, 680, 'thành phố lớn', 1), (780, 930, 'thị trấn nhỏ', 0))):
        if big: obj(s, lambda c: [box(c, 110+j*130, 420+(j % 2)*70, 110, 330-(j % 2)*70, '#8AA0C8', 8, 6) for j in range(3)])
        else: obj(s, lambda c: (house(c, 700, 920, 150), house(c, 890, 930, 130)))
        def shp(c, x=x, y=y): box(c, x-110, y-10, 220, 150, '#F4E0B8', 10, 7); box(c, x-125, y-60, 250, 66, '#A81E24', 10, 6); text(c, 'TIỆM VÀNG', x, y-14, 34, '#FFD97A'); gold_bar(c, x, y+70, 120, '')
        obj(s, lambda c, shp=shp, x=x, y=y, k=k: scaled(c, x, y, s.at(.1+k*.35), shp)); tag(cr, x, y+210, lab, '#1C2438', 36, k=s.at(.15+k*.35))
    point_no(cr, 1, 'CÓ TIỆM VÀNG KHẮP NƠI', 1)
    lan(s, 300, F+60, 130, 'happy', 'point_r', yaw=20)

@shot(52, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 950); goldshop(s, counter=False); cr = s.cr
    give = s.ramp(.05, .35); pay = s.ramp(.35, .7)
    lan(s, 250, F, 165, 'happy' if pay > .6 else 'calm', 'give' if pay < .5 else 'take', yaw=45)
    act(s, CLERK, 830, F, 165, 'glad', 'take' if pay < .5 else 'give', yaw=-45, seed=1)
    glass_counter(cr, 1180)
    obj(s, lambda c: ring(c, mix(420, 660, give), 1140, 44))
    if s.u > .35: obj(s, lambda c: notes_stack(c, mix(680, 420, pay), 1180, 6, 170))
    obj(s, lambda c: clockface_spin(c, 870, 520, 90, s.t))
    tag(cr, 420, 520, 'vài phút · nhận tiền ngay', '#2A5A3A', 44, k=s.at(.3))

@shot(52, .7)
def _(s):
    s.cam(1.0, 1.08); countryside(s); cr = s.cr
    obj(s, lambda c: house(c, 700, F-120, 440, False))
    obj(s, lambda c: (line(c, [(300, F-40), (300, 900)], '#6A4A2A', 22), box(c, 160, 760, 300, 170, '#FBF7EA', 16, 8), text(c, 'BÁN ĐẤT', 310, 865, 52, '#B81E2C')))
    obj(s, lambda c: calendar(c, 840, 420, 240, 'CHỜ', f'{int(mix(1, 6, s.u))}th'))
    act(s, MAN, 440, F+60, 150, 'sad', 'shrug')

@shot(53, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 750); classroom(s); cr = s.cr
    text(cr, 'đổi ra tiền nhanh, dễ', 540, 360, 44, '#C8E8D0')
    obj(s, lambda c: (gold_bar(c, 300, 570, 220), notes_stack(c, 800, 640, 6, 180)))
    arrow(cr, (440, 570), (660, 570), '#FFD97A', 26, s.ramp(.1, .4))
    tag(cr, 540, 770, 'TÍNH THANH KHOẢN', '#C8202C', 60, k=s.at(.35))
    act(s, EXPERT, 540, F+80, 155, 'glad', 'point_up', say=True)

@shot(54, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.1, 540, 900); stage(s, 'stage'); cr = s.cr
    point_no(cr, 2, 'KHÔNG DỰA VÀO LỜI HỨA', s.at(.1))
    obj(s, lambda c: gold_bar(c, 540, 620, 360))
    cr.new_sub_path(); cr.set_dash([22, 18]); cr.arc(540, 610, 280, 0, TAU*s.ramp(.2, .7)); col(cr, '#8AB8FF'); cr.set_line_width(9); cr.stroke(); cr.set_dash([])
    act(s, EXPERT, 540, F+40, 165, 'calm', 'explain', say=True)

def promise(s, who_set, who, label, obj_draw):
    who_set(s); cr = s.cr
    act(s, who, 760, F, 170, 'glad', 'heart', yaw=-25, say=True, seed=1)
    lan(s, 280, F, 170, 'doubt', 'hold', yaw=30, prop=lambda c: obj_draw(c, 290, chest(F, 170)+110))
    bubble(cr, 700, 560, 440, 190, (730, 760), s.at(.25))
    if s.u > .3: text(cr, '"tôi hứa trả"', 700, 578, 56, '#2A2A48')
    tag(cr, 540, 300, label, '#1C2438', 50, k=s.at(.1))

@shot(55)
def _(s):
    s.cam(1.0, 1.1, 540, 950)
    promise(s, bank, CLERK, 'tiền gửi = lời hứa của ngân hàng', lambda c, x, y: (box(c, x-110, y-70, 220, 140, '#3A72B0', 14, 7), text(c, 'SỔ TIẾT KIỆM', x, y+12, 30, '#FFFFFF', maxw=190)))

@shot(56)
def _(s):
    s.cam(1.0, 1.1, 540, 950)
    promise(s, lambda s: bank(s, sign='NHÀ NƯỚC'), OFFICIAL, 'tờ tiền = lời hứa của nhà nước', lambda c, x, y: note(c, x, y, 260, '#7FBF8A', '₫'))

@shot(57, sfx='ding@.2')
def _(s):
    s.cam(1.0, 1.25, 540, 850); stage(s, 'wine', spot=(540, 850), rgb=(1, .85, .4)); cr = s.cr
    holding(s, lambda c: (ring(c, 540, 850, 190), [sparkle(c, 330+k*200, 700+(k % 2)*260, 44, s.t) for k in range(3)]), 540, 900, 300, 300, LAN)
    tag(cr, 540, 420, 'chính nó là giá trị', '#C8202C', 58, k=s.at(.2))

@shot(58, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 950); past_market(s); cr = s.cr
    fade = s.ramp(.1, .8)
    obj(s, lambda c: note(c, 300, 620, 360*(1-.6*fade), '#C8B890', '₫', -.1*fade))
    obj(s, lambda c: ring(c, 790, 620, 110)); sparkle(cr, 880, 540, 40, s.t)
    lan(s, 540, F+40, 170, 'serious', 'point_r' if s.u > .5 else 'think', look=(.5 if s.u > .5 else -.5, -.8))
    title(cr, 'khác biệt rất lớn', 320, 58, k=s.at(.45))

@shot(59, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); table_top(s); cr = s.cr
    point_no(cr, 3, 'NHỎ GỌN, DỄ CẤT', s.at(.1))
    in_ = s.ramp(.3, .8)
    obj(s, lambda c: jewel_box(c, 540, 1200, 340, 1, False))
    lan(s, 540, F-20, 150, 'glad', 'hold_hi', shadow=False, prop=lambda c: gold_bar(c, 540, mix(chest(F-20, 150)+20, 1150, in_), 220, ''))

@shot(60, sfx='ding@.15')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'bedroom', rgb=(1, .9, .6)); cr = s.cr
    close = s.ramp(.25, .45)
    holding(s, lambda c: ([gold_bar(c, 540, 950-k*60, 330-close*90, '') for k in range(3)]), 540, 920, 330, 300, LAN)
    tag(cr, 540, 380, 'số tiền lớn trong lòng bàn tay', '#1C2438', 46, k=s.at(.05))

@shot(60, .55, 'pop@.3 pop@.5')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    lan(s, 540, F+30, 160, 'happy', 'present')
    for k, (who, x) in enumerate(((DAUGHTER, 180), (SON, 900))):
        act(s, who, x, F-20, 140, 'happy', 'give' if x > 540 else 'take', yaw=35 if x < 540 else -35, seed=k+1, prop=lambda c, x=x: ring(c, x+(230 if x < 540 else -230)*s.ramp(.1, .6)*0+(150 if x < 540 else -150), chest(F-20, 140)+20, 34))
    tag(cr, 540, 330, 'dễ chia cho con cháu', '#2A5A3A', 50, k=s.at(.1))

@shot(61, sfx='pop@.1')
def _(s):
    s.cam(1.0, 1.15, 540, 900); home(s); cr = s.cr
    point_no(cr, 4, 'AI CŨNG HIỂU', s.at(.1))
    act(s, EXPERT, 820, F, 165, 'wow', 'hang', yaw=-40, seed=1)
    lan(s, 320, F, 180, 'happy', 'give', yaw=30, prop=lambda c: gold_bar(c, 590, chest(F, 180)+40, 200))
    check_mark(cr, 820, 640, 70, s.at(.6))

@shot(62, sfx='shutter@.02 ding@.25')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'past', rgb=(1, .85, .45)); cr = s.cr
    obj(s, lambda c: (card(c, 540, 700, 780, 520, '#E8D8B0'), [coin(c, 270+k*180, 650+(k % 2)*40, 80, '', ('#C89A3A', '#D8AA40', '#F4BE2C', '#FFD046')[k]) for k in range(4)], arrow(c, (230, 830), (860, 830), '#7A4A22', 18, s.ramp(.1, .5))))
    text(cr, 'HÀNG NGHÌN NĂM', 540, 540, 60, '#5A3A1A'); text(cr, 'xưa', 250, 915, 38, '#5A3A1A'); text(cr, 'nay', 830, 915, 38, '#5A3A1A')
    act(s, EXPERT, 540, F+80, 145, 'calm', 'explain', say=True)

@shot(62, .55)
def _(s):
    s.cam(1.0, 1.12, 540, 1000); countryside(s); cr = s.cr
    lan(s, 540, F, 180, 'happy', 'hold_hi', prop=lambda c: gold_bar(c, 540, chest(F, 180)+40, 320))
    check_mark(cr, 800, 720, 80, s.at(.3))
    title(cr, 'hiểu và tin ngay', 330, 60, k=s.at(.25))

@shot(63, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 900); stage(s, 'wine'); cr = s.cr
    obj(s, lambda c: gold_bar(c, 540, 600, 420))
    crack = s.ramp(.25, .5)
    pts = [(540, 512), (505, 570), (575, 610), (525, 650), (560, 690)]
    if crack > 0: line(cr, pts[:2+int(crack*3)], INK, 12)
    act(s, EXPERT, 540, F+40, 165, 'serious', 'stop', say=True)
    tag(cr, 540, 300, 'vàng không hoàn hảo', '#1C2438', 56, k=s.at(.3))

@shot(64, sfx='coins@.3')
def _(s):
    s.cam(1.12, 1.0, 540, 800); stage(s, 'stage'); cr = s.cr
    for j in range(5):
        for k in range(6-j % 2):
            if j*6+k < s.u*40: obj(s, lambda c: gold_bar(c, 150+k*156+(j % 2)*78, 1000-j*70, 140, ''), 0)
    act(s, EXPERT, 540, F+80, 135, 'wow', 'shrug', gest=s.ramp(.5, .8), look=(0, -1))
    title(cr, 'NGƯỜI VIỆT GIỮ BAO NHIÊU VÀNG?', 330, 44, k=s.at(.45))

import ep31b   # parts 5-10
