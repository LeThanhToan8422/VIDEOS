"""ep31 parts 5-10."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500
def lan(s, x=540, fy=F, R=170, face='calm', pose='hang', **kw): act(s, LAN, x, fy, R, face, pose, **kw)
def ex(s, x=540, fy=F+80, R=145, face='calm', pose='explain', **kw): kw.setdefault('say', True); act(s, EXPERT, x, fy, R, face, pose, **kw)
def obj(s, fn, sh=.34): lit(s, fn, sh)
def S(s, kind='stage', z=(1.0, 1.1), f=(540, 960), **kw): s.cam(z[0], z[1], *f); stage(s, kind, **kw); return s.cr

def head_tag(cr, s_, k, c='#C8202C', y=290, size=52): tag(cr, 540, y, s_, c, size, k=k)


# ---------------------------------------------------------------- part 5: how much gold
@shot(65, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    ex(s, face='flat', pose='shrug', say=True)
    qmark(cr, 540, 640, 340, s.at(.1))
    head_tag(cr, 'không ai biết chính xác', s.at(.35), '#1C2438')

@shot(66, sfx='click@.1 click@.4 click@.7')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    obj(s, lambda c: wardrobe(c, 70, 420, 330, 760, s.ramp(.05, .3)))
    obj(s, lambda c: safe(c, 860, 1220, 300, s.ramp(.35, .6)))
    obj(s, lambda c: jewel_box(c, 540, 700, 280, s.ramp(.65, .9)))
    lan(s, 520, F+30, 165, 'happy', 'present')
    head_tag(cr, 'vàng nằm trong tủ, trong két, trong hộp', s.at(.1), '#1C2438', size=42)

@shot(67, sfx='pop@.2')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (card(c, 540, 620, 560, 420), text(c, 'SỔ KIỂM ĐẾM', 540, 480, 52, '#2A2A48'), [line(c, [(330, 560+k*70), (750, 560+k*70)], '#B8B4A8', 9) for k in range(4)]))
    cross_mark(cr, 540, 640, 140, s.at(.3))
    act(s, OFFICIAL, 540, F+80, 145, 'flat', 'shrug')

@shot(68, sfx='pop@.1 pop@.35 pop@.6')
def _(s):
    cr = S(s, 'wine')
    for k, (v, x, y) in enumerate((('300 tấn?', 270, 480), ('500 tấn?', 800, 620), ('2.000 tấn?', 470, 820))):
        tag(cr, x, y, v, ('#2A5A8A', '#8A5A2A', '#8A2A30')[k], 66, k=s.at(.08+k*.25))
    ex(s, pose='present', face='doubt')
    head_tag(cr, 'mọi con số đều là ƯỚC TÍNH', s.at(.05), '#1C2438')

@shot(69, sfx='coins@.2 coins@.6')
def _(s):
    s.cam(1.0, 1.06); room(s, 'bedroom'); cr = s.cr
    obj(s, lambda c: sea(c, s.t*.4, 1050, amp=10))
    sx = mix(-100, 330, s.ramp(0, .4))
    obj(s, lambda c: (boat(c, sx, 1030, 300, False), [gold_bar(c, sx-60+k*60, 965, 90, '') for k in range(3)]))
    ox = mix(720, 1150, s.ramp(.55, 1))
    if s.u > .5: obj(s, lambda c: (boat(c, ox, 1120, 220, False), gold_bar(c, ox, 1070, 80, '')))
    head_tag(cr, 'CÁCH 1: vàng nhập − vàng ra', s.at(.05), '#1C2438')
    text(cr, 'cộng lượng nhập qua nhiều năm', 540, 450, 44, '#10283A')
    if s.u > .55: text(cr, 'trừ phần ước đoán đã ra ngoài', 540, 530, 44, '#8A2A30')
    ex(s, 800, F+150, 120, pose='point_l', yaw=-20)

@shot(70, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage', (1.0, 1.18), (540, 750))
    obj(s, lambda c: scale(c, 0, lambda c2, x, y: [gold_bar(c2, x, y-22-k*48, 200, '') for k in range(3)], lambda c2, x, y: [gold_bar(c2, x, y-22-k*48, 200, '') for k in range(4)], 540, 700, 290))
    head_tag(cr, 'ước tính ≈ 400–500 tấn', s.at(.2), size=62, y=420)

@shot(71, sfx='pop@.2')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='HIỆP HỘI KINH DOANH VÀNG'); cr = s.cr
    act(s, EXPERT, 300, F, 160, 'calm', 'explain', say=True, yaw=15)
    act(s, BOSS, 790, F, 160, 'serious', 'think', yaw=-15, seed=1)
    bubble(cr, 540, 560, 620, 240, (370, 750), s.at(.3))
    if s.u > .35: text(cr, '≈ 300–500 tấn', 540, 560, 72, '#8A2A30'); text(cr, 'ước tính', 540, 635, 36, '#2A2A48')

@shot(72, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 800); classroom(s); cr = s.cr
    text(cr, 'CÁCH 2: so với khu vực', 540, 330, 56, '#F4F0E0')
    obj(s, lambda c: globe(c, 540, 590, 200, s.t))
    for k, (x, lab) in enumerate(((180, 'Thái Lan'), (900, 'Việt Nam'))):
        tag(cr, x, 590, lab, '#1C2438', 36, k=s.at(.25+k*.2))
    ex(s, pose='point_up', R=140)

@shot(73, sfx='thump@.45 rise@.1')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 680, 620, 'THỜI BÁO KINH TẾ SÀI GÒN', (), '', 0))
    n = int(round(2000*s.ramp(.4, .75)/50))*50
    text(cr, f'≈{n:,}'.replace(',', '.') + ' tấn', 540, 700, 110, '#B81E2C', maxw=520)
    text(cr, 'ước tính theo so sánh khu vực', 540, 790, 34, '#2A2A48')
    lan(s, 200, F+90, 140, 'shock' if s.u > .55 else 'calm', 'cheek' if s.u > .55 else 'hang', yaw=20, look=(.6, -.8))

@shot(74, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    bar(cr, 300, 1000, 210, 140, '#4AA8E0', 'cách 1', '≈400–500', s.ramp(.05, .3))
    bar(cr, 780, 1000, 210, 580, '#FF6A5A', 'cách 2', '≈2.000', s.ramp(.2, .55))
    head_tag(cr, 'CÁCH NHAU HƠN 4 LẦN', s.at(.45), size=56)
    ex(s, R=125, F_=None) if False else ex(s, 540, F+80, 125, 'wow', 'shrug')

@shot(75, sfx='pop@.45')
def _(s):
    s.cam(1.25, 1.4, 540, 900); stage(s, 'plum'); cr = s.cr
    ex(s, 540, F, 175, 'serious', 'stop' if s.u > .5 else 'shrug')
    bubble(cr, 800, 700, 300, 200, (700, 840), s.at(.4))
    if s.u > .45: text(cr, '"chắc chắn', 800, 685, 40, '#2A2A48'); text(cr, 'X tấn!"', 800, 740, 40, '#2A2A48')
    cross_mark(cr, 800, 700, 80, s.at(.65))
    head_tag(cr, 'thật sự không biết', s.at(.1), '#1C2438', 440)

@shot(76, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 800); office(s); cr = s.cr
    obj(s, lambda c: (card(c, 540, 680, 760, 460), text(c, 'dòng mua vàng hằng năm', 540, 520, 46, '#2A2A48'), line_chart(c, 210, 560, 660, 300, [3, 3.4, 2.8, 3.1, 2.5, 2.2], s.ramp(.2, .8), '#F4BE2C', panel=False)))
    ex(s, pose='point_up')

@shot(77, sfx='fall@.55')
def _(s):
    s.cam(1.0, 1.08); room(s, 'stage'); cr = s.cr
    obj(s, lambda c: globe(c, 540, 500, 170, s.t))
    tag(cr, 540, 760, 'HỘI ĐỒNG VÀNG THẾ GIỚI (WGC)', '#2A5A8A', 40, k=s.at(.1))
    tag(cr, 540, 900, 'vàng miếng + xu · Việt Nam 2025', '#1C2438', 40, k=s.at(.3))
    arrow(cr, (960, 420), (960, 700), '#FF6A5A', 30, s.ramp(.55, .85))
    ex(s, 210, F+110, 105, pose='point_r')

@shot(78, sfx='pop@.1 pop@.55')
def _(s):
    cr = S(s, 'stage')
    bar(cr, 320, 1020, 220, 480, '#F4BE2C', 'quý 1/2025', '≈12 tấn', s.ramp(.05, .3))
    bar(cr, 760, 1020, 220, 280, '#F4BE2C', 'quý 4/2025', '≈7 tấn', s.ramp(.55, .8))
    tag(cr, 320, 1160, '−15% so cùng kỳ', '#C8202C', 38, k=s.at(.3))
    head_tag(cr, 'nhu cầu vàng miếng, xu', s.at(.02), '#1C2438')
    lan(s, 560, F+170, 100, 'think', 'think') if False else None

@shot(79, sfx='rise@.2 fall@.55')
def _(s):
    cr = S(s, 'plum')
    for x, lab, col_, up, a in ((300, 'THÁI LAN', '#8FE8B0', True, .15), (780, 'VIỆT NAM', '#FF6A5A', False, .5)):
        obj(s, lambda c, x=x: card(c, x, 640, 380, 440, '#1C2438'))
        text(cr, lab, x, 500, 52, '#FFFFFF')
        arrow(cr, (x, 800 if up else 570), (x, 570 if up else 800), col_, 40, s.ramp(a, a+.25))
    head_tag(cr, 'Đông Nam Á, năm 2025', s.at(.02), '#1C2438')
    tag(cr, 780, 930, 'nước duy nhất giảm', '#C8202C', 36, k=s.at(.72))
    ex(s, R=110, fy=F+100, pose='present')

@shot(80, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.12, 540, 900); goldshop(s); cr = s.cr
    obj(s, lambda c: line_chart(c, 110, 430, 860, 400, [1, 1.5, 1.9, 2.6, 3.4, 4.4], s.ramp(0, .4), '#8FE8B0'))
    text(cr, 'giá lên cao nhất', 540, 500, 40, '#FFFFFF')
    lan(s, 540, F+60, 160, 'think', 'think', look=(0, -1))
    qmark(cr, 800, 1020, 170, s.at(.5))
    head_tag(cr, 'sao người mua lại ít đi?', s.at(.3), y=1130, size=44)

@shot(81, sfx='click@.5 ding@.55')
def _(s):
    cr = S(s, 'wine', (1.0, 1.15), (540, 800))
    obj(s, lambda c: (card(c, 540, 720, 640, 560, '#1C2438'), lock(c, 540, 780, 240, s.u > .55)))
    text(cr, 'THỊ TRƯỜNG VÀNG VIỆT NAM', 540, 520, 40, '#FFD97A', maxw=580)
    ex(s, R=135, pose='point_up', face='glad')

# ---------------------------------------------------------------- part 6: the premium
@shot(82)
def _(s):
    s.cam(1.0, 1.1); goldshop(s, counter=False); cr = s.cr
    lan(s, 300, F, 170, 'calm', 'give', yaw=45)
    act(s, CLERK, 800, F, 170, 'glad', 'take', yaw=-45, seed=1)
    glass_counter(cr, 1190)
    obj(s, lambda c: gold_bar(c, mix(470, 570, s.ramp(.2, .7)), 1150, 180))
    head_tag(cr, 'người mua vàng miếng cần biết', s.at(.1), '#1C2438', 520, 44)

@shot(83, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: globe(c, 540, 580, 220, s.t))
    tag(cr, 540, 900, 'GIÁ THẾ GIỚI', '#2A5A8A', 56, k=s.at(.1))
    tag(cr, 540, 1060, 'đô la Mỹ / 1 ounce', '#1C2438', 48, k=s.at(.5))
    ex(s, 180, F+80, 110, pose='point_r', yaw=20)

@shot(84, sfx='scratch@.05 scratch@.25 scratch@.45 ding@.7')
def _(s):
    s.cam(1.0, 1.08, 540, 800); room(s, 'home'); cr = s.cr
    obj(s, lambda c: (box(c, 110, 260, 860, 900, '#FBF7EA', 20, 9), [line(c, [(150, 380+k*95), (930, 380+k*95)], '#8AB0D0', 3, .8) for k in range(8)]))
    pen = (860, 1100)
    for k, (str_, y, c_) in enumerate((('giá $ / ounce', 450, '#1C2A68'), ('đổi đơn vị ra LƯỢNG', 620, '#1C2A68'), ('đổi tỷ giá ra ĐỒNG', 790, '#1C2A68'), ('≈ 113–118 triệu / lượng', 1010, '#C8202C'))):
        v = clamp((s.u-.02-k*.22)/.18)
        if v <= 0: continue
        cr.save(); cr.rectangle(120, y-90, 850*v, 130); cr.clip(); text(cr, str_, 540, y, 66, c_, maxw=800); cr.restore()
        if v < 1: pen = (200+680*v, y+22+math.sin(s.t*30)*10)
    text(cr, 'vàng thế giới quy đổi · 12/2026', 540, 1100, 36, '#54506A')
    d = (math.cos(.8), math.sin(.8))
    line(cr, [(pen[0]+d[0]*50, pen[1]+d[1]*50), (pen[0]+d[0]*330, pen[1]+d[1]*330)], '#2A1A10', 52)
    line(cr, [(pen[0]+d[0]*50, pen[1]+d[1]*50), (pen[0]+d[0]*330, pen[1]+d[1]*330)], '#F4B83D', 38)
    poly(cr, [(pen[0]+d[0]*52-d[1]*24, pen[1]+d[1]*52+d[0]*24), (pen[0]+d[0]*52+d[1]*24, pen[1]+d[1]*52-d[0]*24), pen], '#F2C69B')
    grip = (pen[0]+d[0]*120, pen[1]+d[1]*120); a = math.pi+.55; sc = 2.0; uu = 215*.0092*sc
    wr = (grip[0]-math.cos(a)*42*uu, grip[1]-math.sin(a)*42*uu)
    blob(cr, [(wr, (wr[0]+420, wr[1]+250), 60, 92)], EXPERT['top'], 8); big_hand(cr, wr, a, EXPERT['skin'], 'pinch', 1, 'all', sc)

@shot(85, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='GIÁ VÀNG MIẾNG SJC'); cr = s.cr
    obj(s, lambda c: card(c, 540, 680, 800, 440, '#1C2438'))
    text(cr, 'bán ra · cuối tháng 12/2026', 540, 530, 40, '#C8D8F0'); text(cr, '≈134 triệu', 540, 720, 140, '#FFD97A'); text(cr, 'đồng / lượng', 540, 800, 42, '#FFFFFF')
    act(s, CLERK, 540, F+80, 150, 'calm', 'point_up', say=True)

@shot(86, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    bar(cr, 320, 920, 240, 500, '#C8922A', 'TRONG NƯỚC', '≈134', 1)
    bar(cr, 760, 920, 240, 437, '#3A72B0', 'THẾ GIỚI QUY ĐỔI', '≈113–118', 1)
    k = s.ramp(.1, .4)
    if k > .02:
        cr.rectangle(640, 420, 240, 63*k); cr.set_source_rgba(1, .25, .3, .35+.25*math.sin(s.t*8)); cr.fill_preserve(); cr.set_source_rgb(1, .45, .4); cr.set_dash([18, 12]); cr.set_line_width(8); cr.stroke(); cr.set_dash([])
    head_tag(cr, 'chênh: mười mấy → hơn 20 triệu', s.at(.3), size=48)
    lan(s, 540, F+90, 115, 'shock', 'cheek', look=(0, -1))

@shot(87, sfx='pop@.1')
def _(s):
    s.cam(1.45, 1.6, 540, 870); stage(s, 'plum')
    lan(s, 540, F, 180, 'think', 'think', say=False)
    qmark(s.cr, 780, 720, 190, s.at(.1))
    tag(s.cr, 540, 530, 'vì sao chênh?', '#C8202C', 54, k=s.at(.2))

@shot(88, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.1, 540, 800); bank(s, sign='NHÀ NƯỚC'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 760, 520, 'NGHỊ ĐỊNH 24/2012', ('Nhà nước độc quyền:', 'sản xuất vàng miếng', 'nhập vàng nguyên liệu'), 'ĐỘC QUYỀN', s.ramp(.55, .7)))
    act(s, OFFICIAL, 200, F+80, 140, 'serious', 'point_r', yaw=20)

@shot(88, .55, 'click@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: factory(c, 420, 900, 420)); smoke(cr, 520, 500, s.t)
    obj(s, lambda c: (boat(c, 800, 1060, 280, False), gold_bar(c, 800, 985, 120, '')))
    obj(s, lambda c: (lock(c, 420, 780, 150), lock(c, 800, 900, 120)))
    head_tag(cr, 'hơn 10 năm: chỉ một đầu mối', s.at(.05), '#1C2438')
    act(s, OFFICIAL, 200, F+100, 120, 'flat', 'stop')

@shot(89, sfx='click@.2 fall@.4')
def _(s):
    cr = S(s, 'wine')
    flow = 1-s.ramp(.1, .6)*.82
    obj(s, lambda c: (box(c, 390, 330, 300, 170, '#8A90A8', 20, 8), box(c, 500, 500, 80, 170, '#8A90A8', 6, 8), box(c, 470, 565, 140, 44, '#C8202C', 14, 6)))
    text(cr, 'NGUỒN CUNG', 540, 432, 44, '#FFFFFF')
    for k in range(10):
        v = (s.t*.55+k/10) % 1
        if (k/10) < flow: gold_bar(cr, 540, 690+v*330, 66, '')
    obj(s, lambda c: basket(c, 540, 1120, 320, int(2+3*s.u), True))
    ex(s, 220, F+80, 125, 'serious', 'point_r', yaw=20)
    head_tag(cr, 'vàng miếng bị giới hạn', s.at(.3), y=260, size=44)

@shot(90, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.06); goldshop(s, counter=False); cr = s.cr
    for k, (who, x) in enumerate(((MAN, 130), (WOMAN, 320), (LAN, 540), (OLDMAN, 760), (SON, 950))):
        if s.u > k*.09: act(s, who, x, F+(k % 2)*30, 112, 'glad' if k % 2 else 'calm', 'wave' if k % 2 == 0 else 'hold', seed=k, prop=(None if k % 2 == 0 else (lambda c, x=x: notes_stack(c, x, chest(F+30, 112)+70, 3, 90))))
    obj(s, lambda c: gold_bar(c, 540, 900, 150))
    arrow(cr, (860, 800), (860, 480), '#FF6A5A', 34, s.ramp(.45, .8))
    tag(cr, 440, 560, 'cầu cao, cung không tăng → giá bị đẩy lên', '#C8202C', 38, k=s.at(.35), w=760)

@shot(91, sfx='shutter@.02 thump@.55 ding@.7')
def _(s):
    s.cam(1.0, 1.1, 540, 800); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 760, 520, 'NGHỊ ĐỊNH 232', ('tháng 8/2025', 'bỏ độc quyền', 'chuyển sang cấp phép'), 'CẤP PHÉP', s.ramp(.55, .7)))
    obj(s, lambda c: lock(c, 880, 620, 140, s.u > .6))
    act(s, OFFICIAL, 190, F+80, 140, 'glad', 'point_r', yaw=20)

@shot(92, sfx='click@.2 click@.5 click@.8')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: clockface_spin(c, 540, 500, 160, s.t))
    bar(cr, 320, 960, 200, 300, '#C8922A', 'TRONG NƯỚC', '', 1)
    bar(cr, 760, 960, 200, 265+18*s.ramp(.2, .8), '#3A72B0', 'THẾ GIỚI', '', 1)
    head_tag(cr, 'khoảng cách vẫn còn', s.at(.4), y=250, size=48)
    lan(s, 540, F+90, 105, 'flat', 'hang', look=(0, -1))

@shot(93)
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: (card(c, 540, 680, 620, 420, '#1C2438'), text(c, 'TẬP RIÊNG', 540, 650, 90, '#FFD97A'), text(c, 'thị trường vàng Việt Nam', 540, 750, 42, '#FFFFFF', maxw=560)))
    ex(s, pose='wave', face='glad')

@shot(94, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); room(s, 'shop'); soften(s, 3); cr = s.cr
    split = s.ramp(.35, .7)
    obj(s, lambda c: gold_bar(c, 540-90*split, 620, 420, 'VÀNG'))
    if split > .05:
        obj(s, lambda c: box(c, 540-90*split+230+90*split, 545, 170*split, 150, '#C8202C', 20, 7))
        tag(cr, 760, 820, 'phần chênh', '#C8202C', 42, k=s.at(.6))
    lan(s, 280, F+40, 165, 'worry' if s.u > .5 else 'calm', 'give', yaw=30, prop=lambda c: notes_stack(c, 530, chest(F+40, 165)+90, 6, 180))
    act(s, CLERK, 820, F+40, 160, 'glad', 'take', yaw=-45, seed=1)
    head_tag(cr, 'trả cho VÀNG + CHÊNH LỆCH', s.at(.45), '#1C2438', 330, 48)

@shot(95, sfx='fall@.35 thump@.75')
def _(s):
    s.cam(1.0, 1.1, 540, 900); room(s, 'wine'); cr = s.cr
    drop = s.ramp(.25, .7)
    line(cr, [(120, 430), (960, 430)], '#FFD97A', 7, .6); text(cr, 'giá lúc mua (chênh cao)', 380, 405, 34, '#FFE9A8')
    y = mix(430, 640, drop)
    arrow(cr, (870, 450), (870, y+20), '#FF6A5A', 26, drop)
    tag(cr, 540, y, 'giá trong nước', '#8A2A30', 46)
    line(cr, [(120, 760), (960, 760)], '#4AA8E0', 9, dash=[30, 18]); text(cr, 'giá thế giới: không đổi', 540, 820, 38, '#BFE4FF')
    lan(s, 540, F+70, 130, 'shock' if drop > .5 else 'worry', 'carry', look=(0, -.8), prop=lambda c: gold_bar(c, 540, chest(F+70, 130)+68, 240))
    head_tag(cr, 'NẾU PHẦN CHÊNH THU HẸP...', s.at(.05), size=46, y=260)

# ---------------------------------------------------------------- part 7: the downsides
def down_no(cr, n, label, k): tag(cr, 540, 290, f'Mặt trái {n}: {label}', '#8A2A30', 48, k=k)

@shot(96, sfx='ding@.6')
def _(s):
    s.cam(1.2, 1.35, 540, 900); goldshop(s, counter=False)
    lan(s, 540, F, 180, 'happy', 'cheer' if s.u > .4 else 'hold_hi', prop=None)
    for k in range(5): sparkle(s.cr, 180+k*180, 560+(k % 2)*180, 46*s.at(k*.1), s.t)
    tag(s.cr, 540, 450, 'lựa chọn không thể sai?', '#C8922A', 48, k=s.at(.45))

@shot(97, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine', (1.0, 1.12), (540, 900))
    turn = s.ramp(.15, .55)
    cr.save(); cr.translate(540, 620); cr.scale(max(.04, abs(math.cos(turn*math.pi))), 1); cr.translate(-540, -620)
    if turn < .5: obj(s, lambda c: gold_bar(c, 540, 620, 420))
    else: obj(s, lambda c: (gold_bar(c, 540, 620, 420, ''), text(c, 'MẶT TRÁI', 540, 650, 72, '#8A2A30')))
    cr.restore()
    ex(s, pose='stop', face='serious')

@shot(98, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); table_ = home(s); cr = s.cr
    down_no(cr, 1, 'không sinh thu nhập', s.at(.1))
    obj(s, lambda c: jewel_box(c, 720, 900, 320, 1))
    lan(s, 300, F, 175, 'flat', 'point_r', yaw=25, look=(.9, 0))
    tag(cr, 720, 650, '0 đồng / tháng', '#1C2438', 46, k=s.at(.5))

@shot(99, sfx='coins@.35')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    obj(s, lambda c: house(c, 720, F-200, 420, True))
    act(s, MAN, 560, F+40, 140, 'glad', 'give', yaw=-30)
    act(s, WOMAN, 230, F+40, 140, 'happy', 'take', yaw=35, seed=1, prop=lambda c: notes_stack(c, mix(470, 390, s.ramp(.2, .7)), chest(F+40, 140)+60, 4, 130))
    tag(cr, 540, 380, 'nhà cho thuê → tiền thuê', '#2A5A3A', 52, k=s.at(.1))

@shot(100, sfx='coins@.35')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: doc(c, 380, 700, 420, 'CỔ PHIẾU'))
    for k in range(5):
        v = (s.u*1.4+k*.2) % 1; obj(s, lambda c, v=v, k=k: coin(c, mix(520, 800, v), 600+v*v*420-math.sin(v*3.14)*160, 50, '₫'), .2)
    ex(s, 800, F+60, 135, 'glad', 'point_l', yaw=-20)
    head_tag(cr, 'cổ phiếu → cổ tức', s.at(.1), '#2A5A3A')

@shot(101, sfx='rise@.2')
def _(s):
    s.cam(1.0, 1.1); bank(s); cr = s.cr
    n = int(2+7*s.ramp(.15, .85))
    obj(s, lambda c: notes_stack(c, 540, 1000, n, 240))
    tag(cr, 540, 1000-n*24-70, '+ lãi', '#2A5A3A', 56, k=s.at(.4))
    act(s, CLERK, 830, F+40, 145, 'glad', 'point_l', yaw=-25)
    head_tag(cr, 'tiền gửi → có lãi', s.at(.1), '#2A5A3A', 520)

@shot(102, sfx='click@.2 click@.45 click@.7')
def _(s):
    cr = S(s, 'plum')
    year = int(mix(1, 20, s.ramp(.1, .85)))
    obj(s, lambda c: jewel_box(c, 540, 900, 480, 1, False))
    obj(s, lambda c: [ring(c, 450+k*180, 690, 60) for k in range(2)])
    obj(s, lambda c: calendar(c, 270, 400, 250, 'NĂM THỨ', str(year), '#5A4A8A'))
    tag(cr, 740, 400, 'vẫn bấy nhiêu gam', '#C8202C', 44, k=s.at(.35))
    lan(s, 540, F+120, 125, 'flat', 'chest', look=(0, -.8))

@shot(103, sfx='rise@.3 coins@.7')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: line_chart(c, 110, 380, 860, 560, [1, 1.3, 1.1, 1.6, 2.0, 2.6], s.ramp(.05, .6), '#8FE8B0', marks=((0, 'MUA', 90), (5, 'BÁN', 110))))
    ex(s, R=135, pose='point_up', face='calm')
    head_tag(cr, 'lãi chỉ có khi giá tăng lúc bán', s.at(.35), '#1C2438', 250, 46)

@shot(104, sfx='fall@.55')
def _(s):
    cr = S(s, 'wine')
    down_no(cr, 2, 'giá không chỉ đi lên', s.at(.05))
    obj(s, lambda c: line_chart(c, 110, 420, 860, 560, [2, 2.8, 3.6, 4.4, 3.6, 2.9, 2.5], s.ramp(.1, .85), '#FF8A6A'))
    text(cr, '2026', 540, 500, 56, '#FFE9A8')
    lan(s, 540, F+90, 135, 'worry' if s.u > .55 else 'glad', 'cheek' if s.u > .6 else 'hang', look=(0, -1))

W26 = [4300, 4900, 5600, 5100, 4700, 4400, 4500, 4100, 3900, 3600]

@shot(105, sfx='rise@.1 ding@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: line_chart(c, 90, 400, 900, 640, W26, s.ramp(.05, .55)*2/9, '#FFD97A', 3000, 6000, marks=((2, 'kỷ lục ≈5.600 $', -90),)))
    head_tag(cr, 'THẾ GIỚI · cuối tháng 1/2026', s.at(.05), '#1C2438')
    obj(s, lambda c: globe(c, 860, 1200, 100, s.t)); ex(s, 330, F+80, 130, 'wow', 'point_up')

@shot(106, sfx='fall@.2 thump@.75')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: line_chart(c, 90, 400, 900, 640, W26, (2+7*s.ramp(.05, .7))/9, '#FF8A6A', 3000, 6000, marks=((2, '≈5.600 $', -90), (9, '≈3.600 $', 80))))
    head_tag(cr, 'thấp hơn đỉnh gần 1/3', s.at(.65), size=56)
    lan(s, 540, F+90, 135, 'sad', 'chest', look=(0, -1))

@shot(107, sfx='fall@.45')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='VÀNG MIẾNG SJC'); cr = s.cr
    n = int(round(mix(190, 134, s.ramp(.4, .75))))
    obj(s, lambda c: card(c, 540, 680, 800, 440, '#1C2438'))
    text(cr, 'đầu năm ≈190' if s.u < .5 else 'nay còn', 540, 540, 44, '#C8D8F0'); text(cr, f'≈{n} triệu', 540, 730, 140, '#FFD97A' if s.u < .5 else '#FF8A6A'); text(cr, 'đồng / lượng', 540, 810, 42, '#FFFFFF')
    lan(s, 280, F+60, 160, 'worry' if s.u > .6 else 'calm', 'cheek' if s.u > .65 else 'hang', yaw=20, look=(.5, -.9))
    act(s, CLERK, 810, F+60, 155, 'flat', 'point_up', seed=1)

@shot(108, sfx='pop@.2 pop@.5 rise@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CỤC DỰ TRỮ LIÊN BANG MỸ'); cr = s.cr
    act(s, BOSS, 300, F, 165, 'serious', 'point_up', say=True, yaw=10)
    obj(s, lambda c: tag(c, 760, 700, 'LÃI SUẤT', '#2A5A8A', 56, k=s.at(.2)))
    arrow(cr, (760, 1020), (760, 780), '#8FE8B0', 34, s.ramp(.25, .5))
    obj(s, lambda c: note(c, 540, 1120, 300, '#7FBF8A', '$ mạnh lên', -.08), .3) if s.u > .55 else None
    tag(cr, 540, 560, 'theo các báo quốc tế', '#1C2438', 38, k=s.at(.05))

@shot(109, sfx='fall@.45')
def _(s):
    cr = S(s, 'plum')
    k = s.ramp(.3, .7)
    obj(s, lambda c: scale(c, .2*k, lambda c2, x, y: (gold_bar(c2, x, y-22, 210), text(c2, '0 lãi', x, y+80, 46, '#FFD97A')), lambda c2, x, y: (notes_stack(c2, x, y, 4, 190), text(c2, 'có lãi ↑', x, y+80, 46, '#8FE8B0')), 540, 560, 290))
    ex(s, 540, F+100, 110, 'think', 'shrug')
    head_tag(cr, 'lãi suất lên → giữ vàng kém hấp dẫn', s.at(.2), '#1C2438', 270, 42)

@shot(110, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: calendar(c, 290, 640, 340, 'NĂM', '2013'))
    obj(s, lambda c: scaled(c, 790, 640, s.at(.3), lambda c2: calendar(c2, 790, 640, 340, 'NĂM', '2026')))
    for x in (290, 790): arrow(cr, (x, 870), (x, 1050), '#FF6A5A', 34, s.ramp(.45, .75))
    head_tag(cr, 'một trong những năm xấu nhất', s.at(.1), size=48)
    lan(s, 540, F+110, 110, 'sad', 'hang')

@shot(111, sfx='fall@.35')
def _(s):
    cr = S(s, 'past')
    obj(s, lambda c: line_chart(c, 90, 430, 900, 600, [1420, 1900, 1650, 1300, 1180, 1060], s.ramp(.05, .75), '#FF8A6A', 800, 2100, marks=((1, 'đỉnh 2011', -80), (5, 'gần −50%', 80))))
    head_tag(cr, 'không phải lần đầu', s.at(.05), '#1C2438')
    ex(s, R=130, pose='point_up')

@shot(112, sfx='click@.1 click@.35 click@.6 click@.85')
def _(s):
    s.cam(1.0, 1.1, 540, 1000); home(s, night=True); cr = s.cr
    obj(s, lambda c: clockface_spin(c, 780, 600, 150, s.t*3))
    obj(s, lambda c: calendar(c, 290, 560, 260, 'CHỜ NĂM', str(int(mix(1, 9, s.u)))))
    act(s, MAN, 540, F+30, 160, 'sad', 'hold', look=(0, .5), prop=lambda c: ring(c, 540, chest(F+30, 160)+110, 50))
    tag(cr, 540, 340, 'mua ở đỉnh → chờ rất lâu mới hòa vốn', '#8A2A30', 38, k=s.at(.3), w=840)

@shot(113, sfx='pop@.2')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    down_no(cr, 3, 'giá mua ≠ giá bán', s.at(.1))
    obj(s, lambda c: (card(c, 340, 700, 360, 300, '#1C2438'), card(c, 750, 700, 360, 300, '#1C2438')))
    text(cr, 'bạn MUA', 340, 660, 52, '#FF8A6A'); text(cr, 'cao hơn', 340, 750, 44, '#FFFFFF'); text(cr, 'bạn BÁN', 750, 660, 52, '#8FE8B0'); text(cr, 'thấp hơn', 750, 750, 44, '#FFFFFF')
    act(s, CLERK, 540, F+80, 150, 'calm', 'present', say=True)

@shot(114, sfx='coins@.15 coins@.6')
def _(s):
    s.cam(1.0, 1.1, 540, 950); goldshop(s, counter=False); cr = s.cr
    back = s.u > .5
    lan(s, 260, F, 170, 'worry' if back else 'calm', 'give', yaw=45)
    act(s, CLERK, 820, F, 170, 'glad', 'take', yaw=-45, seed=1)
    glass_counter(cr, 1190)
    obj(s, lambda c: notes_stack(c, mix(680, 420, s.ramp(.55, .85)) if back else mix(420, 680, s.ramp(.1, .4)), 1180, 5 if back else 8, 170))
    obj(s, lambda c: ring(c, mix(420, 660, s.ramp(.55, .85)) if back else mix(660, 420, s.ramp(.1, .4)), 940, 44))
    tag(cr, 540, 500, 'tiệm mua lại: thấp hơn' if back else 'bạn mua vào: cao hơn', '#2A5A3A' if back else '#C8202C', 48)

@shot(115, sfx='pop@.1 pop@.55 click@.7')
def _(s):
    s.cam(1.0, 1.08); room(s, 'shop'); soften(s, 3); cr = s.cr
    obj(s, lambda c: ring(c, 280, 620, 110)); obj(s, lambda c: necklace(c, 760, 520, 360, 170))
    tag(cr, 280, 850, 'chi phí giữ ngắn hạn', '#8A2A30', 36, k=s.at(.05))
    tag(cr, 760, 850, '+ TIỀN CÔNG', '#C8202C', 52, k=s.at(.55))
    hammer = math.sin(s.t*9)
    act(s, CLERK, 640, F+80, 140, 'serious', ((-.9, -.1+hammer*.35, 'fist', 200), (-.2, .6, 'grip', 160)), yaw=-15, prop=lambda c: ring(c, 500, chest(F+80, 140)+90, 36))
    lan(s, 230, F+80, 135, 'think', 'think', yaw=25, seed=2)

@shot(116, sfx='thump@.3')
def _(s):
    s.cam(1.2, 1.4, 540, 900); home(s, night=True); cr = s.cr
    down_no(cr, 4, 'rủi ro cất giữ', s.at(.1)) if False else None
    tag(cr, 540, 450, 'Mặt trái 4: rủi ro cất giữ', '#8A2A30', 46, k=s.at(.1))
    lan(s, 540, F, 180, 'worry', 'hold', prop=lambda c: jewel_box(c, 540, chest(F, 180)+100, 270, 0))

@shot(117, sfx='thump@.05 rise@.4 pop@.7')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'night'); cr = s.cr
    if s.u < .38:
        obj(s, lambda c: jewel_box(c, 540, 1100, 360, 1)); obj(s, lambda c: thief(c, mix(1250, 760, s.ramp(0, .25)), 1400, 1.1))
        tag(cr, 540, 360, 'bị mất cắp', '#8A2A30', 64, k=s.at(.05))
    elif s.u < .68:
        obj(s, lambda c: (wardrobe(c, 330, 480, 420, 880, 0),), .2)
        for k in range(3): flame(cr, 390+k*150, 1360, 1.6+(k % 2)*.5, s.t+k)
        tag(cr, 540, 360, 'bị cháy', '#C8502A', 64)
    else:
        obj(s, lambda c: jewel_box(c, 540, 1100, 360, 0))
        for k in range(3): qmark(cr, 300+k*240, 700+(k % 2)*90, 180, s.at(.7+k*.05))
        tag(cr, 540, 360, 'hoặc bị quên', '#1C2438', 64)

@shot(118, sfx='pop@.2')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: factory(c, 330, 950, 420)); smoke(cr, 430, 560, s.t)
    obj(s, lambda c: (house(c, 700, 950, 160), house(c, 900, 950, 190)))
    head_tag(cr, 'mặt trái với nền kinh tế', s.at(.1), '#8A2A30')
    ex(s, R=135, pose='present', face='serious')

@shot(119, sfx='click@.4 fall@.6')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: wardrobe(c, 60, 400, 290, 640, 1)); obj(s, lambda c: [gold_bar(c, 205, 600+k*190, 170, '') for k in range(3)])
    obj(s, lambda c: (poly(c, [(400, 520), (540, 420), (680, 520)], '#D8D4E0'), [box(c, 420+k*95, 525, 45, 230, '#D8D4E0', 8, 5) for k in range(3)], box(c, 400, 755, 280, 40, '#C8C4D0', 4, 5)))
    text(cr, 'ngân hàng', 540, 850, 36, '#FFFFFF')
    obj(s, lambda c: factory(c, 870, 790, 270)); text(cr, 'doanh nghiệp', 870, 850, 36, '#FFFFFF')
    arrow(cr, (690, 660), (760, 660), '#8FE8B0', 18, s.ramp(.2, .4))
    arrow(cr, (340, 660), (400, 660), '#8FE8B0', 18, 1); cross_mark(cr, 375, 660, 55, s.at(.5))
    ex(s, R=130, face='serious', pose='point_l')
    head_tag(cr, 'tiết kiệm nằm yên trong tủ', s.at(.6), '#1C2438', 260, 44)

@shot(120, sfx='pop@.2 pop@.7')
def _(s):
    s.cam(1.0, 1.08); room(s, 'bedroom'); cr = s.cr
    obj(s, lambda c: sea(c, s.t*.4, 1080, amp=10)); obj(s, lambda c: (boat(c, mix(1100, 600, s.ramp(0, .7)), 1060, 340, False), [gold_bar(c, mix(1100, 600, s.ramp(0, .7))-60+k*60, 980, 90, '') for k in range(3)]))
    for k in range(3): obj(s, lambda c, k=k: note(c, mix(420, 940, (s.u*1.3+k*.33) % 1), 700+k*40, 150, '#7FBF8A', '$'), .15)
    tag(cr, 540, 360, 'nhập vàng tốn ngoại tệ?', '#1C2438', 48, k=s.at(.1))
    tag(cr, 540, 500, 'còn tranh luận', '#C8922A', 44, k=s.at(.65))
    act(s, EXPERT, 180, F+160, 115, 'doubt', 'shrug')

@shot(121, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.1, 540, 900); bank(s, sign='BÀN CHÍNH SÁCH'); cr = s.cr
    act(s, OFFICIAL, 220, F, 150, 'serious', 'explain', say=True, yaw=30)
    act(s, BOSS, 860, F, 150, 'think', 'think', yaw=-30, seed=1)
    act(s, WOMAN, 540, F-40, 140, 'calm', 'hang', seed=2)
    bubble(cr, 540, 600, 620, 260, (320, 780), s.at(.3))
    if s.u > .35: text(cr, 'huy động vàng', 540, 590, 58, '#8A2A30'); text(cr, 'trong dân?', 540, 665, 58, '#8A2A30')

@shot(122)
def _(s):
    s.cam(1.4, 1.5, 540, 870); home(s)
    lan(s, 540, F, 180, 'glad', 'stop', say=False)
    tag(s.cr, 540, 520, 'vàng không hề xấu', '#2A5A3A', 50, k=s.at(.2))

@shot(123, sfx='pop@.1 pop@.4 pop@.7')
def _(s):
    cr = S(s, 'stage')
    def hammer(c): line(c, [(230, 760), (330, 560)], '#8A5A34', 30); box(c, 270, 500, 180, 90, '#8A8E9A', 16, 7)
    def saw(c): poly(c, [(660, 600), (900, 560), (900, 660), (660, 640)], '#C8CCD8'); box(c, 880, 540, 90, 140, '#8A5A34', 30, 7)
    obj(s, lambda c: (scaled(c, 330, 630, s.at(.05), hammer), scaled(c, 540, 850, s.at(.2), lambda c2: gold_bar(c2, 540, 850, 300)), scaled(c, 800, 600, s.at(.35), saw)))
    check_mark(cr, 380, 1020, 70, s.at(.55)); text(cr, 'mạnh', 380, 1140, 44, '#8FE8B0', a=1 if s.u > .55 else 0)
    cross_mark(cr, 700, 1020, 65, s.at(.7)); text(cr, 'yếu', 700, 1140, 44, '#FF8A6A', a=1 if s.u > .7 else 0)
    head_tag(cr, 'vàng là một công cụ', s.at(.1), '#1C2438')
    ex(s, 540, F+170, 90, pose='present')

# ---------------------------------------------------------------- part 8: when does it make sense
@shot(124, sfx='pop@.3')
def _(s):
    s.cam(1.3, 1.45, 540, 900); stage(s, 'plum')
    lan(s, 540, F, 180, 'think', 'think')
    qmark(s.cr, 790, 730, 180, s.at(.2)); tag(s.cr, 540, 520, 'khi nào nên giữ?', '#1C2438', 52, k=s.at(.1))

@shot(125, sfx='pop@.2 pop@.6')
def _(s):
    s.cam(1.0, 1.08); room(s, 'bedroom'); cr = s.cr
    bob = math.sin(s.t*2.4)*22
    obj(s, lambda c: boat(c, 790, 1060-bob, 320, True))
    act(s, LAN, 300, 1270+bob, 135, 'glad', 'hold_hi', prop=lambda c: buoy(c, 300, chest(1270+bob, 135)+120, 170))
    obj(s, lambda c: sea(c, s.t, 1140))
    tag(cr, 300, 620, 'CHIẾC PHAO', '#2A5A3A', 52, k=s.at(.2)); check_mark(cr, 300, 500, 70, s.at(.35))
    tag(cr, 790, 620, 'con thuyền', '#8A2A30', 46, k=s.at(.55)); cross_mark(cr, 790, 500, 60, s.at(.7))

@shot(126, sfx='thump@.25 thump@.5 thump@.75')
def _(s):
    cr = S(s, 'wine')
    for k, (lab, fn) in enumerate((('lạm phát cao', lambda c: (arrow(c, (180, 700), (240, 520), '#FF6A5A', 30), note(c, 210, 730, 170, '#C8B890', '₫'))), ('mất giá tiền', lambda c: (note(c, 540, 620, 230, '#C8B890', '₫'), arrow(c, (540, 690), (540, 830), '#FF6A5A', 26))), ('bất ổn lớn', lambda c: (poly(c, [(890, 500), (810, 660), (880, 650), (830, 790), (970, 600), (895, 610), (950, 500)], '#FFD046'),)))):
        x = 210+k*330; obj(s, lambda c, fn=fn, x=x, k=k: scaled(c, x, 660, s.at(.15+k*.25), fn)); tag(cr, x, 900, lab, '#1C2438', 36, k=s.at(.18+k*.25))
    lan(s, 540, F+100, 130, 'serious', 'hold_hi', prop=lambda c: buoy(c, 540, chest(F+100, 130)+90, 150))
    head_tag(cr, 'một PHẦN tài sản để phòng thân', s.at(.02), y=330, size=44)

@shot(127, sfx='coins@.2 thump@.6')
def _(s):
    s.cam(1.0, 1.1, 540, 950); home(s); cr = s.cr
    push = s.ramp(.05, .45)
    desk(cr, 1220, '#3A6A4A')
    for k in range(5): obj(s, lambda c, k=k: notes_stack(c, mix(300, 640, push)+k*50-100, 1230+(k % 2)*30, 4+k % 3, 120), .15)
    act(s, MAN, 280, F+60, 150, 'glad' if s.u < .6 else 'worry', 'explain', yaw=30)
    obj(s, lambda c: gold_bar(c, 790, 700, 280)); arrow(cr, (660, 620), (920, 440), '#8FE8B0', 26, s.ramp(.2, .5)); qmark(cr, 930, 560, 120, s.at(.5))
    cross_mark(cr, 540, 820, 150, s.at(.6))
    head_tag(cr, 'đừng đặt cược tất cả', s.at(.55), y=300)

@shot(128, sfx='pop@.45 ding@.75')
def _(s):
    cr = S(s, 'stage')
    def pie(r, a0, a1, c_): cr.move_to(540, 640); cr.arc(540, 640, r, a0, a1); cr.close_path(); col(cr, c_); cr.fill_preserve(); col(cr, INK); cr.set_line_width(7); cr.stroke()
    pie(270, 0, TAU*s.ramp(0, .25), '#4A6AB0')
    part = s.ramp(.45, .7)
    if part > .01: pie(300, -1.57, -1.57+TAU*.1*part, '#F4BE2C')
    tag(cr, 540, 1010, 'vàng ≈ 5–10% danh mục', '#C8202C', 54, k=s.at(.6))
    head_tag(cr, 'một số chuyên gia khuyến nghị', s.at(.05), '#1C2438', 260, 44)
    ex(s, R=115, fy=F+100, pose='point_up')

@shot(129, sfx='pop@.3 pop@.45 pop@.6')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    spread = s.ramp(.35, .75)
    for k in range(3):
        x = 540+(k-1)*330*spread
        obj(s, lambda c, x=x, k=k: basket(c, x, 1100, 260, int(mix(6 if k == 1 else 0, 2, spread)), False), .2)
    act(s, DAUGHTER, 540, F+90, 130, 'glad', 'present', look=(0, -.5))
    tag(cr, 540, 420, 'không phải quy tắc cứng', '#1C2438', 44, k=s.at(.02))
    tag(cr, 540, 600, 'ĐA DẠNG HÓA', '#2A5A3A', 70, k=s.at(.45))

@shot(130, sfx='rise@.2 pop@.7')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: line_chart(c, 90, 380, 900, 520, [2, 2.8, 1.8, 3, 2.2, 3.4, 2.9, 3.8], s.ramp(0, .6), '#8FE8B0'))
    text(cr, 'dài hạn, không lướt sóng', 540, 460, 42, '#FFFFFF')
    act(s, SON, 540, F+110, 112, 'wow' if s.u > .65 else 'calm', 'phone', prop=lambda c: phone_back(c, 540, chest(F+110, 112)+56, 80, 136))
    tag(cr, 540, 975, 'coi chừng tâm lý SỢ BỎ LỠ', '#C8202C', 48, k=s.at(.7))

@shot(131, sfx='rise@.1 fall@.65')
def _(s):
    s.cam(1.0, 1.08); room(s, 'office'); cr = s.cr
    obj(s, lambda c: line_chart(c, 90, 330, 900, 560, [1, 1.6, 2.4, 3.3, 4.4, 3.5, 2.8], s.ramp(.0, .9), '#FFD97A', marks=((4, 'vội vào', -80),)))
    act(s, SON, mix(-100, 420, s.ramp(.1, .55)), F, 160, 'shock' if s.u > .75 else 'glad', 'cheek' if s.u > .75 else 'cheer', legs='walk' if s.u < .55 else 'stand', yaw=60 if s.u < .55 else 0)
    act(s, MAN, 830, F, 150, 'happy', 'cheer', yaw=-20, seed=1) if s.u < .6 else act(s, MAN, 830, F, 150, 'worry', 'shrug', seed=1)
    tag(cr, 540, 1440, 'vào đúng lúc muộn', '#8A2A30', 48, k=s.at(.7))

@shot(132, sfx='fall@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); goldshop(s, counter=False); cr = s.cr
    lan(s, mix(560, 260, s.ramp(.25, .75)), F, 170, 'doubt', 'stop' if s.u > .25 else 'hang', yaw=-mix(0, 50, s.ramp(.25, .4)) if s.u < .75 else 0)
    act(s, CLERK, 850, F, 160, 'flat', 'present', yaw=-35, seed=1)
    tag(cr, 540, 520, '2025: một phần người mua chùn lại', '#1C2438', 44, k=s.at(.1))
    tag(cr, 820, 700, 'GIÁ CAO', '#C8202C', 50, k=s.at(.35))

@shot(133, sfx='ding@.5')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: line_chart(c, 110, 400, 860, 460, [3, 4.4, 3.8, 3.2, 2.6, 2.3], s.ramp(0, .5), '#FF8A6A'))
    text(cr, '2026', 540, 480, 48, '#FFE9A8')
    lan(s, 540, F+40, 160, 'glad', 'hold', prop=lambda c: notes_stack(c, 540, chest(F+40, 160)+130, 6, 190))
    check_mark(cr, 820, 1020, 80, s.at(.55)); tag(cr, 540, 1440, 'có thể là tỉnh táo', '#2A5A3A', 44, k=s.at(.5))

@shot(134)
def _(s):
    s.cam(1.2, 1.3, 540, 950); stage(s, 'plum'); cr = s.cr
    ex(s, 540, F, 175, 'serious', 'stop' if s.u < .5 else 'shrug')
    tag(cr, 540, 420, 'KHÔNG phải lời khuyên đầu tư', '#8A2A30', 48, k=s.at(.05))
    qmark(cr, 830, 720, 180, s.at(.55))

def four(s, on, k_new):
    """the running checklist of the four questions"""
    cr = s.cr
    for j, lab in enumerate(('1. Giữ vàng để làm gì?', '2. Trong bao lâu?', '3. Chiếm bao nhiêu tài sản?', '4. Giá giảm 1/3, chịu được không?')):
        if j < on:
            k = k_new.get(j, 1)
            def row(c, j=j, lab=lab): box(c, 90, 250+j*150, 900, 120, '#FBF7EA', 26, 7); text(c, lab, 540, 328+j*150, 50, '#1C2A68', maxw=830)
            scaled(cr, 540, 310+j*150, k, row)

@shot(135, sfx='pop@.45 pop@.8')
def _(s):
    s.cam(1.0, 1.06); home(s); cr = s.cr
    four(s, 2 if s.u > .8 else 1 if s.u > .45 else 0, {0: s.at(.45), 1: s.at(.8)})
    act(s, LAN, 300, F+40, 150, 'think', 'think', yaw=20)
    act(s, DAUGHTER, 780, F+40, 150, 'glad', 'explain', yaw=-20, seed=1, say=True)

@shot(136, sfx='pop@.02 pop@.45')
def _(s):
    s.cam(1.0, 1.06); home(s); cr = s.cr
    four(s, 4 if s.u > .45 else 3, {2: s.at(.02), 3: s.at(.45)})
    act(s, LAN, 300, F+40, 150, 'worry' if s.u > .6 else 'think', 'cheek' if s.u > .7 else 'think', yaw=20)
    act(s, DAUGHTER, 780, F+40, 150, 'serious', 'point_up', seed=1)

# ---------------------------------------------------------------- part 9: back to Lan
@shot(137)
def _(s):
    s.cam(1.0, 1.15, 540, 950); countryside(s)
    lan(s, 540, F, 180, 'glad', 'wave', walk=(-100, 0, .6))

@shot(138, sfx='fall@.45')
def _(s):
    s.cam(1.0, 1.1, 540, 900); home(s); cr = s.cr
    obj(s, lambda c: tv(c, 700, 640, 640, 'BẢN TIN: GIÁ VÀNG GIẢM', lambda c2: line_chart(c2, 410, 460, 580, 250, [3.8, 3.4, 3.5, 2.8, 2.5, 1.9, 1.5], s.ramp(.1, .8), '#FF8A6A', panel=False)))
    lan(s, 260, F, 170, 'worry' if s.u > .5 else 'calm', 'chest', yaw=25, look=(.8, -.5))
    tag(cr, 540, 300, 'năm nay', '#1C2438', 46, k=s.at(.05))

@shot(139, sfx='click@.5')
def _(s):
    s.cam(1.3, 1.45, 540, 950); home(s)
    shut = s.ramp(.25, .55)
    lan(s, 540, F, 180, 'glad', 'hold', prop=lambda c: jewel_box(c, 540, chest(F, 180)+110, 290, 1-shut, shut < .5))
    tag(s.cr, 540, 530, 'bà không bán', '#2A5A3A', 56, k=s.at(.05))

@shot(140, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1, 540, 950); home(s); cr = s.cr
    lan(s, 300, F, 170, 'happy', 'hold', yaw=25, prop=lambda c: jewel_box(c, 310, chest(F, 170)+90, 200, 1))
    act(s, DAUGHTER, 790, F, 170, 'happy', 'heart', yaw=-20, seed=1)
    bubble(cr, 560, 450, 520, 280, (700, 690), s.at(.25), True)
    if s.u > .3: obj(s, lambda c: (ring(c, 510, 420, 70), ring(c, 620, 420, 70)), .1); text(cr, 'giữ cho đám cưới', 560, 540, 40, '#8A2A30')

@shot(141, sfx='pop@.4')
def _(s):
    cr = S(s, 'plum')
    obj(s, lambda c: line_chart(c, 110, 300, 860, 420, [2, 3, 2.3, 3.2, 1.9, 2.4], s.ramp(0, .5), '#FFD97A'))
    lan(s, 300, F+30, 160, 'glad', 'hold', yaw=15, prop=lambda c: jewel_box(c, 305, chest(F+30, 160)+90, 180, 1))
    act(s, SON, 790, F+30, 160, 'worry', 'phone', yaw=-15, seed=1, prop=lambda c: phone_back(c, 780, chest(F+30, 160)+80, 110, 190))
    tag(cr, 300, 1440, 'giữ lâu: ít lo', '#2A5A3A', 40, k=s.at(.3)); tag(cr, 790, 1440, 'chờ lãi: lo nhiều', '#8A2A30', 40, k=s.at(.6))

@shot(142, sfx='pop@.3 pop@.6')
def _(s):
    s.cam(1.0, 1.1, 540, 900); home(s); cr = s.cr
    lan(s, 540, F+40, 170, 'flat', 'shrug', gest=s.ramp(.05, .3))
    for k, (lab, x) in enumerate((('lãi suất thực?', 250), ('tỷ giá?', 830))):
        tag(cr, x, 620-k*120, lab, '#4A5A8A', 46, k=s.at(.25+k*.3)); qmark(cr, x, 500-k*120, 110, s.at(.3+k*.3))

@shot(143, sfx='fall@.35 ding@.7')
def _(s):
    cr = S(s, 'past', (1.0, 1.12), (540, 900))
    fade = s.ramp(.25, .65)
    obj(s, lambda c: note(c, 290, 560, 380*(1-.55*fade), '#C8B890', '₫', .2*fade))
    obj(s, lambda c: gold_bar(c, 790, 560, 360)); sparkle(cr, 930, 470, 50*s.ramp(.6, .8)+.1, s.t)
    text(cr, 'tiền có thể mất giá', 290, 370, 40, '#3A2410'); text(cr, 'vàng thì còn đó', 790, 370, 40, '#3A2410', a=1 if s.u > .6 else 0)
    lan(s, 540, F+40, 160, 'serious', 'hold', prop=lambda c: jewel_box(c, 540, chest(F+40, 160)+90, 200, 1))

@shot(144, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); past_market(s); cr = s.cr
    act(s, person(LAN, hair='#241C20', wrinkle=False, top='#7A8A6A'), 290, F, 160, 'serious', 'hold', yaw=20, prop=lambda c: ring(c, 300, chest(F, 160)+100, 40))
    lan(s, 780, F, 165, 'glad', 'heart', yaw=-20, seed=1)
    arrow(cr, (430, 780), (650, 780), '#FFD97A', 22, s.ramp(.1, .4)); check_mark(cr, 540, 560, 90, s.at(.5))
    tag(cr, 540, 330, 'không phải niềm tin sai', '#2A5A3A', 48, k=s.at(.35))

@shot(145, sfx='rise@.1')
def _(s):
    s.cam(1.0, 1.15, 540, 850); street(s, night=True); cr = s.cr
    obj(s, lambda c: globe(c, 540, 600, 230, s.t*4))
    act(s, DAUGHTER, 540, F+60, 150, 'wow', 'phone', prop=lambda c: phone_back(c, 540, chest(F+60, 150)+80, 105, 180))
    tag(cr, 540, 300, 'thế giới đã khác', '#2A5A8A', 56, k=s.at(.1))

@shot(146, sfx='pop@.3 pop@.55 pop@.8')
def _(s):
    s.cam(1.0, 1.06); bank(s, sign='NGÀY NAY'); cr = s.cr
    def tk(c): box(c, 100, 570, 250, 200, '#3A72B0', 18, 7); text(c, '%', 225, 700, 110, '#FFFFFF')
    def tp(c): doc(c, 540, 670, 220, 'TRÁI PHIẾU')
    def quy(c): basket(c, 870, 700, 250, 6, True)
    for k, (fn, x, lab) in enumerate(((tk, 225, 'tiết kiệm có lãi'), (tp, 540, 'trái phiếu'), (quy, 870, 'quỹ đầu tư'))):
        obj(s, lambda c, fn=fn, x=x, k=k: scaled(c, x, 670, s.at(.25+k*.25), fn)); tag(cr, x, 880, lab, '#1C2438', 34, k=s.at(.28+k*.25))
    act(s, DAUGHTER, 540, F+80, 140, 'glad', 'present', look=(0, -1))

@shot(147, sfx='pop@.2 ding@.65')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    lan(s, 270, F+20, 165, 'glad', 'hold', yaw=25, prop=lambda c: jewel_box(c, 280, chest(F+20, 165)+90, 200, 1))
    act(s, DAUGHTER, 790, F+20, 165, 'think' if s.u < .6 else 'happy', 'think' if s.u < .6 else 'present', yaw=-15, seed=1)
    bubble(cr, 700, 500, 600, 300, (790, 720), s.at(.15), True)
    if s.u > .2:
        obj(s, lambda c: (gold_bar(c, 540, 490, 150), box(c, 650, 440, 120, 100, '#3A72B0', 14, 6), text(c, '%', 710, 510, 60, '#FFFFFF'), doc(c, 870, 490, 100, 'TP')), .1)
    tag(cr, 540, 290, 'cách của con sẽ khác mẹ', '#1C2438', 46, k=s.at(.65))

@shot(148, sfx='pop@.3 pop@.5')
def _(s):
    cr = S(s, 'stage')
    ex(s, 540, F+40, 170, 'glad', 'point_up')
    for k, x in enumerate((300, 780)): tag(cr, x, 560, str(k+1), '#C8202C', 130, k=s.at(.2+k*.2))
    head_tag(cr, 'HAI ĐIỀU MANG THEO', s.at(.05), '#1C2438')

@shot(149, sfx='pop@.3 pop@.55 pop@.8')
def _(s):
    cr = S(s, 'plum')
    head_tag(cr, '1. Thói quen có gốc rễ thật', s.at(.05))
    def a(c): card(c, 220, 620, 290, 320); note(c, 220, 580, 200, '#C8B890', '₫'); arrow(c, (220, 700), (220, 620), '#FF6A5A', 16); text(c, 'lạm phát', 220, 752, 36, '#2A2A48')
    def b(c): card(c, 540, 620, 290, 320); house(c, 540, 660, 180); text(c, 'gia đình', 540, 752, 36, '#2A2A48')
    def d(c): card(c, 860, 620, 290, 320); gold_bar(c, 860, 590, 200); text(c, 'ưu điểm', 860, 752, 36, '#2A2A48')
    for k, (fn, x) in enumerate(((a, 220), (b, 540), (d, 860))): obj(s, lambda c, fn=fn, x=x, k=k: scaled(c, x, 620, s.at(.3+k*.22), fn))
    lan(s, 540, F+80, 140, 'glad', 'present', look=(0, -1))

@shot(150)
def _(s):
    s.cam(1.5, 1.6, 540, 870); home(s)
    lan(s, 540, F, 185, 'happy', 'heart')
    check_mark(s.cr, 790, 700, 80, s.at(.1))

@shot(151, sfx='fall@.55')
def _(s):
    cr = S(s, 'wine')
    head_tag(cr, 'nhưng vàng không miễn phí', s.at(.05), '#8A2A30')
    obj(s, lambda c: scaled(c, 280, 560, s.at(.25), lambda c2: (coin(c2, 280, 560, 120, '₫'),))); cross_mark(cr, 280, 560, 90, s.at(.4)); tag(cr, 280, 760, 'không sinh lãi', '#1C2438', 40, k=s.at(.4))
    obj(s, lambda c: line_chart(c, 540, 430, 460, 320, [3, 3.4, 2.4, 2, 1.7, 1.6], s.ramp(.55, .95), '#FF8A6A')); tag(cr, 770, 830, 'giảm rất lâu', '#1C2438', 40, k=s.at(.65))
    lan(s, 540, F+80, 140, 'serious', 'cross')

@shot(152, sfx='pop@.45')
def _(s):
    cr = S(s, 'stage')
    bar(cr, 320, 930, 220, 450, '#C8922A', 'MIẾNG trong nước', '', 1)
    bar(cr, 760, 930, 220, 378, '#3A72B0', 'THẾ GIỚI', '', 1)
    k = s.ramp(.35, .6)
    if k > .02:
        cr.rectangle(650, 480, 220, 72*k); cr.set_source_rgba(1, .25, .3, .4); cr.fill_preserve(); cr.set_source_rgb(1, .45, .4); cr.set_dash([18, 12]); cr.set_line_width(8); cr.stroke(); cr.set_dash([])
    head_tag(cr, 'còn phần chênh lệch', s.at(.45))
    lan(s, 540, F+100, 115, 'think', 'think', look=(0, -1))

@shot(153, sfx='pop@.3 thump@.45 ding@.7')
def _(s):
    cr = S(s, 'plum')
    head_tag(cr, '2. Câu hỏi đúng', s.at(.02))
    obj(s, lambda c: (card(c, 540, 540, 800, 220), text(c, '"Vàng tốt hay xấu?"', 540, 565, 66, '#54506A')))
    cross_mark(cr, 540, 540, 100, s.at(.4))
    scaled(cr, 540, 860, s.at(.55), lambda c: (box(c, 100, 720, 880, 280, '#C8202C', 34, 8), text(c, '"Vàng đóng vai trò gì', 540, 835, 64, '#FFFFFF'), text(c, 'trong tài sản của tôi?"', 540, 935, 64, '#FFFFFF', maxw=830)))
    ex(s, R=130, fy=F+100, pose='present')

@shot(154, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.12, 540, 1000); goldshop(s, counter=False); cr = s.cr
    for k, (who, x) in enumerate(((MAN, 930), (WOMAN, 790), (OLDMAN, 660))):
        act(s, who, x, F-120-k*10, 105, 'worry' if k % 2 else 'wow', 'hang', yaw=-60, seed=k)
    lan(s, 300, F+60, 180, 'happy', 'point_up', say=False)
    check_mark(cr, 520, 780, 80, s.at(.3))
    tag(cr, 800, 620, 'xếp hàng', '#1C2438', 40, k=s.at(.7))

@shot(155, sfx='thump@.3')
def _(s):
    cr = S(s, 'night', (1.0, 1.15), (540, 800))
    qmark(cr, 540, 850, 560, s.at(.1))
    ex(s, R=130, fy=F+80, pose='think', face='think')
    head_tag(cr, 'còn một câu hỏi lớn hơn', s.at(.35), '#1C2438')

@shot(156, sfx='pop@.3 rise@.55')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: globe(c, 540, 580, 240, s.t))
    obj(s, lambda c: jewel_box(c, 220, 1100, 250, 1))
    line(cr, [(420, 760), (260, 960)], '#FFD97A', 12, s.ramp(.3, .6), [22, 18])
    qmark(cr, 540, 660, 260, s.at(.65))
    head_tag(cr, 'giá vàng thế giới do ai quyết định?', s.at(.5), '#1C2438', 260, 44)
    lan(s, 660, F+60, 140, 'think', 'think', look=(0, -1))

@shot(157, sfx='thump@.1')
def _(s):
    s.cam(1.0, 1.12, 540, 850); stage(s, 'night', spot=(540, 420), rgb=(1, .8, .4)); cr = s.cr
    obj(s, lambda c: (silhouette(c, 250, 1200, 1.0), silhouette(c, 540, 1100, 1.05), silhouette(c, 830, 1200, 1.0)), .2)
    obj(s, lambda c: (box(c, 100, 1040, 880, 90, '#5A3420', 40, 8), box(c, 200, 1120, 680, 300, '#3A2012', 10, 7)))
    for k in range(3): coin(cr, 380+k*160, 1030, 40, '₫')
    qmark(cr, 540, 470, 200, s.at(.35)); head_tag(cr, 'một phòng kín đặt giá?', s.at(.2), '#1C2438', 260)

@shot(158, sfx='pop@.2')
def _(s):
    cr = S(s, 'stage', (1.0, 1.2), (540, 700))
    for k, (dx, dy, r) in enumerate(((-130, 0, 130), (100, 90, 95), (110, -120, 80))):
        a = s.t*(1.2 if k != 1 else -1.6)
        for j in range(10):
            ang = a+j*TAU/10; line(cr, [(540+dx+math.cos(ang)*r*.8, 660+dy+math.sin(ang)*r*.8), (540+dx+math.cos(ang)*r*1.15, 660+dy+math.sin(ang)*r*1.15)], '#C8CCD8', 30)
        obj(s, lambda c, dx=dx, dy=dy, r=r: (ell(c, 540+dx, 660+dy, r, r, '#A8B0C8', 8), ell(c, 540+dx, 660+dy, r*.35, r*.35, '#38467A', 7)), .15)
    ex(s, R=135, fy=F+80, pose='shrug', face='think')
    head_tag(cr, 'hay một cơ chế khác?', s.at(.1), '#1C2438')

@shot(159, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.06); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: (box(c, 100, 330, 880, 640, '#1C2438', 40, 9), globe(c, 540, 560, 150, s.t), gold_bar(c, 540, 750, 240)))
    text(cr, 'TẬP TIẾP THEO', 540, 395, 42, '#FFD97A')
    text(cr, 'Ai quyết định giá vàng', 540, 870, 58, '#FFFFFF', maxw=820); text(cr, 'trên thế giới?', 540, 940, 58, '#FFFFFF')
    ex(s, R=115, fy=F+100, pose='point_up', face='glad')

# ---------------------------------------------------------------- outro
@shot(160, sfx='pop@.2')
def _(s):
    s.cam(1.0, 1.1, 540, 950); office(s); cr = s.cr
    obj(s, lambda c: (bank_icon(c), ), .2) if False else None
    for k in range(5):
        ang = s.t*.6+k*TAU/5; obj(s, lambda c, ang=ang: coin(c, 540+math.cos(ang)*330, 650+math.sin(ang)*170, 62, '₫'), .2)
    obj(s, lambda c: gold_bar(c, 540, 650, 240))
    ex(s, 540, F+40, 165, 'glad', 'present')

@shot(161, sfx='click@.35 ding@.55')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
    tag(cr, 540, 450, 'SAU ĐỒNG TIỀN', '#161228', 88, k=s.at(.05))
    press = s.u > .35
    scaled(cr, 540, 700, s.at(.15), lambda c: (box(c, 280, 630, 520, 140, '#8A8E9A' if press else '#E8202C', 70, 8), text(c, 'ĐÃ ĐĂNG KÝ' if press else 'ĐĂNG KÝ', 540, 722, 58, '#FFFFFF')))
    ring_ = math.sin(s.t*14)*.25*(1 if s.u > .55 else 0)
    cr.save(); cr.translate(540, 870); cr.rotate(ring_)
    if s.u > .45: poly(cr, [(-90, 80), (-70, 50), (-64, -30), (-30, -80), (30, -80), (64, -30), (70, 50), (90, 80)], '#FFCE3C', 8); ell(cr, 0, 105, 28, 24, '#FFCE3C', 7)
    cr.restore()
    ex(s, R=112, fy=F+130, pose='point_up', face='happy')

@shot(162, sfx='ding@.1')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'stage'); cr = s.cr
    obj(s, lambda c: coin(c, 540, 620, 250, '₫'))
    tag(cr, 540, 960, 'SAU ĐỒNG TIỀN', '#C8202C', 80, k=s.at(.0))
    lan(s, 190, F+90, 120, 'happy', 'wave'); ex(s, 890, F+90, 120, 'happy', 'wave', say=False)

@shot(163)
def _(s):
    s.cam(1.1, 1.0); stage(s, 'stage'); cr = s.cr
    obj(s, lambda c: coin(c, 540, 560, 210, '₫'))
    lan(s, 290, F+60, 140, 'happy', 'wave')
    act(s, DAUGHTER, 790, F+60, 140, 'happy', 'wave', seed=1)
    tag(cr, 540, 1450, 'Hiểu về tiền. Hiểu về cuộc sống.', '#1C2438', 46)
