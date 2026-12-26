"""Pilot v3: same shots and sound as v2, acted by the new rig (rig2). usage: ep33_demo_v3.py stills [u...] | video"""
import sys, pathlib, math, subprocess, cairo
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import ep33_demo_v2 as V
import rig2
from rig2 import QUAN, ME, figure, hand, blob, H
from PIL import Image

clamp, ease, pop, mix = V.clamp, V.ease, V.pop, V.mix
camera, room, soften, lit, glow, box, text, line, veil, window = V.camera, V.room, V.soften, V.lit, V.glow, V.box, V.text, V.line, V.veil, V.window
ST = V.ST
HANG = lambda s: (s*.5, .7, 'relax', 90, 0)


def act(cr, c, x, fy, R, yaw=0, expr=None, arms=None, legs='stand', phase=0., prop=None, tilt=0.):
    """figure + blink + breathing, lit by the shot's lamp"""
    t = ST['t']+(1.3 if c is ME else 0)
    e = dict(expr or {})
    if e.get('eyes', 'open') == 'open' and t % 3.1 < .12: e['eyes'] = 'closed'
    lit(cr, lambda k: figure(k, x, fy+math.sin(t*2.3)*R*.014, R, c, yaw=yaw, expr=e, arms=arms, legs=legs, phase=phase, prop=prop, tilt=tilt+math.sin(t*1.6)*.022))


def s_office(cr, t, u, talk):
    ST['light'] = ((-.85, -.5), (1., .84, .55))
    if u < .46: camera(cr, 540, 900, mix(1.0, 1.08, ease(u/.46)))
    elif u < .76: camera(cr, 560, 990, mix(1.7, 1.86, (u-.46)/.3))
    else: camera(cr, 420, 1040, mix(1.55, 1.68, (u-.76)/.24))
    room(cr, '#3A5A72', '#7A9AA8', '#8A6A4A', '#5A4230')
    window(cr, 90, 260, 380, 440, False)
    V.ell(cr, 830, 340, 90, 90); V.fs(cr, H('#F8F4EA'), 9); line(cr, [(830, 340), (830, 285)], '#1A1210', 8); line(cr, [(830, 340), (872, 362)], '#1A1210', 8)
    box(cr, 640, 500, 380, 26, '#6A4328', 5, 5)
    for k in range(6): box(cr, 660+k*56, 360+(k % 3)*18, 48, 140-(k % 3)*18, ('#B8433A', '#2F6AA8', '#C8922A')[k % 3], 6, 5)
    cr.move_to(95, 260); cr.line_to(470, 260); cr.line_to(900, 1280); cr.line_to(420, 1280); cr.close_path(); cr.set_source_rgba(1, .85, .5, .10); cr.fill()
    soften(5)
    typ = math.sin(t*15)
    act(cr, QUAN, 540, 1420, 172, yaw=8, legs='sit', expr=dict(mouth='smile', look=(0, .75)),
        arms=((-.42, .46+.07*max(0, typ), 'relax', 80), (.42, .46+.07*max(0, -typ), 'relax', 100)))
    V.desk(cr, 1210)
    V.ledgers(cr, 170, 1210, 7); V.ledgers(cr, 940, 1210, 4, 2)
    box(cr, 420, 1186, 250, 34, '#C8CCD6', 10, 5)
    for k in range(7): box(cr, 434+k*33, 1193, 26, 10, '#5A6478', 3, 0)
    cr.save(); cr.translate(285, 1176); cr.rotate(-.06); box(cr, -70, -50, 140, 84, '#B81E2C', 10, 6); cr.restore(); V.ell(cr, 285, 1172, 20, 20); cr.set_source_rgb(*H('#FFD97A')); cr.set_line_width(6); cr.stroke()
    if u < .46:
        box(cr, 300, 1300, 480, 96, '#1C2438', 20, 7); text(cr, 'QUÂN · KẾ TOÁN · HÀ NỘI', 540, 1362, 34, '#FFE9A8')
        V.front_blur(cr, lambda c: (V.plant(c, 40, 1620, 1, '#2F6A40'), V.plant(c, 1050, 1640, -1, '#2F6A40')))


def s_card(cr, t, u, talk):
    ST['light'] = ((.8, -.55), (1., .78, .6))
    if u < .55: camera(cr, 540, 960, mix(1.02, 1.1, ease(u/.55)))
    else: camera(cr, 440, 1050, mix(1.5, 1.64, (u-.55)/.45))
    room(cr, '#40607A', '#8AA6B2', '#8A6A4A', '#5A4230', 1350)
    box(cr, 110, 230, 400, 400, '#F8F4EA', 16, 8); box(cr, 110, 230, 400, 90, '#C8302A', 14, 8); text(cr, 'THÁNG NÀY', 310, 292, 44, '#FFFFFF')
    for k in range(20): text(cr, str(k+8), 160+(k % 5)*76, 380+(k//5)*68, 32, '#3A2A2A')
    if u > .15: V.ell(cr, 312, 437, 44*pop((u-.15)*4), 40*pop((u-.15)*4)); cr.set_source_rgb(*H('#E8305A')); cr.set_line_width(10); cr.stroke()
    soften(4.5)
    lift = pop(u*1.9); cx_, cy_ = mix(800, 420, lift), mix(1290, 1225, lift)
    def card(c):
        c.save(); c.translate(cx_, cy_); c.rotate(mix(-.3, .03, lift)); c.scale(.85, .85)
        box(c, -150, -105, 300, 210, '#B81E2C', 16, 8)
        c.rectangle(-128, -84, 256, 168); c.set_source_rgb(*H('#FFD97A')); c.set_line_width(5); c.stroke()
        c.select_font_face('Microsoft YaHei', 0, 1); c.set_font_size(110); ex = c.text_extents('囍')
        c.move_to(-ex.width/2-ex.x_bearing, -ex.height/2-ex.y_bearing); c.set_source_rgb(*H('#FFD97A')); c.show_text('囍'); c.restore()
    R, x, fy = 190, 420, 1520; chest = fy-R*1.69
    dl = ((cx_-122-x)/R, (cy_+45-chest)/R); dr = ((cx_+122-x)/R, (cy_+45-chest)/R)
    act(cr, QUAN, x, fy, R, legs='sit', expr=dict(eyes='happy' if u > .4 else 'open', mouth='grin' if u > .4 else 'smile', blush=u > .4, look=(.4, .4), brow=(.3, -.1)),
        arms=((*dl, 'grip', -35), (*dr, 'grip', -145)), prop=card, tilt=.05*math.sin(t*2.4))
    V.desk(cr, 1330); V.ledgers(cr, 940, 1330, 3, 1)
    if u > .3:
        for k in range(3):
            v = (u*2+k*.33) % 1; hx, hy = 800+k*60, 780-v*260
            cr.save(); cr.translate(hx, hy); s = 1+k*.25; cr.scale(s, s)
            cr.move_to(0, 16); cr.curve_to(-40, -14, -12, -40, 0, -14); cr.curve_to(12, -40, 40, -14, 0, 16); cr.set_source_rgba(1, .3, .45, 1-v); cr.fill(); cr.restore()
    box(cr, 240, 80, 600, 76, '#1C2438', 38, 6); text(cr, 'nhân vật giả định', 540, 130, 36, '#C8D8F0')


def s_mom(cr, t, u, talk):
    ST['light'] = ((-.8, -.5), (1., .8, .5))
    if u < .62: camera(cr, 540, 960, mix(1.0, 1.06, u))
    elif u < .82: camera(cr, 760, 1060, 1.72)
    else: camera(cr, 290, 1060, mix(1.66, 1.82, (u-.82)/.18))
    room(cr, '#A8622E', '#E8B46A', '#9A6A44', '#66442C', 1330)
    window(cr, 70, 300, 330, 400, False)
    box(cr, 620, 300, 390, 520, '#6A3A24', 14, 9); line(cr, [(815, 310), (815, 810)], '#2A160C', 7)
    for k in (-1, 1): V.ell(cr, 815+k*30, 570, 12, 26); V.fs(cr, H('#F4C24A'), 5)
    soften(4)
    walk = clamp(u/.34); mx_ = mix(1240, 780, walk); say = u > .28
    turn = ease((u-.28)/.1)
    act(cr, QUAN, 285, 1490, 152, yaw=mix(0, 42, ease((u-.2)/.14)),
        expr=dict(mouth='o' if say else 'flat', brow=(.45, -.2), look=(.7, -.1), eyes='wide' if .3 < u < .42 else 'open'),
        arms=(HANG(-1), HANG(1)) if not say else ((-.3, .62, 'fist', 20, turn), (.3, .62, 'fist', 160, turn)))
    gest = pop((u-.3)/.14); beat = .09*math.sin(t*9) if talk else 0
    act(cr, ME, mx_, 1490, 152, yaw=mix(-80, -34, ease((u-.3)/.12)), legs='walk' if walk < 1 else 'stand', phase=t*1.7,
        expr=dict(mouth=('open' if int(t*9) % 2 else 'talk') if say and talk else 'smile', brow=(.25, .2) if say else (.1, -.1)),
        arms=((-1.12, -.4+beat, 'point', -102, gest), (.35, .72, 'relax', 100, gest)) if say else (HANG(-1), HANG(1)))
    if u < .62: V.front_blur(cr, lambda c: (V.plant(c, 30, 1660, 1, '#7A2A22'), V.plant(c, 1060, 1660, -1, '#7A2A22')))
    if say and u < .62:
        s = pop((u-.28)*5)
        V.bubble(cr, 560, 440, 620, 320, (720, 700), s)
        if s > .6:
            V.gold_bar(cr, 560, 415, 260)
            text(cr, 'phải có 1 LƯỢNG', 560, 535, 46, '#7A1E22'); text(cr, 'cho đám cưới!', 560, 585, 36, '#7A1E22')


def night_room(cr, t, u, expr, lift=1., drop=0.):
    room(cr, '#141A38', '#28345C', '#2A2438', '#181420', 1330)
    window(cr, 80, 260, 360, 430, True)
    box(cr, 640, 880, 500, 330, '#3A3A68', 60, 8); box(cr, 690, 820, 240, 140, '#8A90B8', 50, 8)
    box(cr, -60, 1190, 1200, 190, '#4A5288', 60, 8)
    veil(cr, (.02, .03, .12), .35); soften(5)
    ST['light'] = ((0, .85), (.55, .78, 1.))
    glow(cr, 540, 1100, 520, (.55, .75, 1), .5)
    R, fy = 180, 1470; chest = fy-R*1.69
    py = mix(1420, 1245, lift)+drop
    dy = (py+55-chest)/R
    act(cr, QUAN, 540, fy, R, legs='sit', expr=expr,
        arms=((-.42, dy, 'grip', -50), (.42, dy, 'grip', -130)), prop=lambda c: V.phone_back(c, 540, py, 150, 240))
    glow(cr, 540, 960, 270, (.6, .8, 1), .2)
    box(cr, -60, 1400, 1200, 700, '#343C6E', 80, 8)


def s_night(cr, t, u, talk):
    if u < .5: camera(cr, 540, 950, mix(1.0, 1.08, ease(u/.5)))
    else: camera(cr, 540, 970, mix(1.6, 1.8, (u-.5)/.5))
    night_room(cr, t, u, dict(mouth='flat', brow=(.1, -.1), look=(0, .8)), lift=pop(u/.35))
    if u < .5: box(cr, 670, 300, 300, 90, '#0E1226', 45, 5); text(cr, '22:47', 820, 365, 54, '#E8F0FF')


def s_freeze(cr, t, u, talk):
    camera(cr, 540+math.sin(t*60)*6*max(0, 1-u*3), 985, mix(1.5, 2.1, pop(u*2.5)))
    night_room(cr, t, u, dict(eyes='wide', mouth='gasp', brow=(.75, -.45), sweat=1, look=(0, .5)), drop=34*pop(u*3))
    cr.identity_matrix()
    for k in range(22):
        a = k/22*2*math.pi+.1; r0 = 620+40*((k*7) % 5)
        line(cr, [(540+math.cos(a)*r0, 900+math.sin(a)*r0*1.5), (540+math.cos(a)*1400, 900+math.sin(a)*2100)], '#FFFFFF', 10, .55)


def big_hand(cr, wrist, ang, kind, flip, part, scale=3.0):
    cr.save(); cr.translate(*wrist); cr.scale(scale, scale); hand(cr, (0, 0), ang, 215, QUAN['skin'], kind, flip, part); cr.restore()


def holding(cr, screen, swipe=0.):
    hands = ((205, 1400, -math.pi/2+.12, -1), (875, 1430-swipe*170, -math.pi/2-.12, 1))
    for x, y, a, f in hands:
        blob(cr, [((x, y), (x+(-260 if f < 0 else 260), y+640), 84, 130)], QUAN['top'], 9)
        big_hand(cr, (x, y), a, 'grip', f, 'back')
    V.phone(cr, 540, 850, 640, 1150, screen)
    for x, y, a, f in hands:
        big_hand(cr, (x, y), a, 'grip', f, 'thumb')
        blob(cr, [((x, y+6), (x+(-30 if f < 0 else 30), y+70), 80, 84)], QUAN['sleeve_end'], 9, False)


def s_sjc(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.0, 1.06, ease(u)))
    V.grad(cr, -300, V.HH+300, '#141A38', '#28345C'); glow(cr, 540, 800, 800, (.5, .7, 1), .35)
    holding(cr, lambda c, x, y, w, h: V.price_screen(c, x, y, w, h, 'VÀNG MIẾNG SJC', 'giá bán ra', '≈134', 'triệu đồng / lượng', '#B8782A', 1))


def s_world(cr, t, u, talk):
    camera(cr, 540, 960, 1.04)
    V.grad(cr, -300, V.HH+300, '#141A38', '#28345C'); glow(cr, 540, 800, 800, (.5, .7, 1), .35)
    sw = ease((u-.12)/.22)
    def screen(c, x, y, w, h):
        c.save(); c.translate(-sw*w, 0)
        V.price_screen(c, x, y, w, h, 'VÀNG MIẾNG SJC', 'giá bán ra', '≈134', 'triệu đồng / lượng', '#B8782A', 1)
        V.price_screen(c, x+w, y, w, h, 'VÀNG THẾ GIỚI', '1 ounce ≈ 31,1 g', '≈3.600', 'đô la Mỹ / ounce', '#2F6AA8', .4)
        c.restore()
    holding(cr, screen, math.sin(clamp((u-.1)/.3)*math.pi))


def s_calc(cr, t, u, talk):
    rowf = clamp(u*4.4-.2, 0, 3.0)
    if u < .8: camera(cr, 540, mix(470, 1000, rowf/3.0), 1.3, 540, 860)
    else: camera(cr, 540, 860, mix(1.3, 1.0, ease((u-.8)/.12)))
    V.grad(cr, -300, V.HH+300, '#5A3420', '#3A2012')
    for k in range(9): line(cr, [(-60, 120+k*230), (1140, 90+k*230)], '#2A160C', 4, .5)
    glow(cr, 260, 300, 900, (1, .85, .55), .4)
    box(cr, 110, 250, 860, 1080, '#FBF7EA', 20, 9)
    for k in range(10): line(cr, [(150, 380+k*95), (930, 380+k*95)], '#8AB0D0', 3, .8)
    pen = (850, 1215)
    for k, (s, y) in enumerate((('3.600 $ / ounce', 450), ('× 1,2  (ra 1 lượng)', 640), ('× 26.000 đ / $', 830), ('≈ 113 triệu ?!', 1115))):
        v = clamp(u*4.4-k)
        if v <= 0: continue
        cr.save(); cr.rectangle(150, y-100, 780*v, 140); cr.clip()
        text(cr, s, 540, y, 66 if k < 3 else 84, '#1C2A68' if k < 3 else '#C8202C'); cr.restore()
        if v < 1: pen = (220+640*v, y+22+math.sin(t*30)*12)
    if u*4.4 > 3: line(cr, [(200, 960), (880, 960)], '#1C2A68', 8)
    # pencil, then the hand that pinches it
    tip = pen; d = (math.cos(.8), math.sin(.8))
    def on(a): return (tip[0]+d[0]*a, tip[1]+d[1]*a)
    line(cr, [on(60), on(330)], '#2A1A10', 58); line(cr, [on(60), on(330)], '#F4B83D', 42)
    V.poly(cr, [(on(62)[0]-d[1]*27, on(62)[1]+d[0]*27), (on(62)[0]+d[1]*27, on(62)[1]-d[0]*27), tip], H('#F2C69B'), 7)
    V.poly(cr, [(on(20)[0]-d[1]*9, on(20)[1]+d[0]*9), (on(20)[0]+d[1]*9, on(20)[1]-d[0]*9), tip], V.INK, 2)
    grip = on(120); a = math.pi+.55; sc = 2.1; uu = 215*.0092*sc
    wr = (grip[0]-math.cos(a)*42*uu, grip[1]-math.sin(a)*42*uu)
    blob(cr, [(wr, (wr[0]+420, wr[1]+250), 62, 96)], QUAN['top'], 8)
    big_hand(cr, wr, a, 'pinch', 1, 'all', sc)


def s_gap(cr, t, u, talk):
    ST['light'] = ((.1, -1.), (1., .45, .4))
    if u < .26:
        camera(cr, 540, 960, mix(1.0, 1.1, u/.26))
        room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1400)
        V.columns(cr, 1, 1, 1000, 4.6); soften(12, .7)
        g = pop(u/.1)
        act(cr, QUAN, 540, 1960, 265, expr=dict(eyes='wide', mouth='gasp', brow=(.75, -.45), sweat=1),
            arms=((-1.05, -.66, 'open', -105, g), (1.05, -.66, 'open', -75, g)))
        return
    camera(cr, 540, 960, mix(1.0, 1.05, (u-.26)/.74))
    room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1400)
    glow(cr, 540, 420, 620, (1, .3, .3), .22)
    lit(cr, lambda c: V.columns(c, 1, 1, 1000, 4.6))
    s = pop((u-.26)*4)
    top_a = 1000-int(134*4.6//30)*30; top_b = 1000-int(118*4.6//30)*30
    cr.save(); cr.rectangle(625, top_a, 270, (top_b-top_a)*s); cr.set_source_rgba(1, .25, .3, .35+.25*math.sin(t*8)); cr.fill_preserve()
    cr.set_source_rgb(1, .4, .35); cr.set_dash([18, 12]); cr.set_line_width(8); cr.stroke(); cr.restore()
    box(cr, 260, 230, 560, 150, '#C8202C', 30, 8); text(cr, 'CHÊNH ≈ 16–20+', 540, 300, 58, '#FFFFFF'); text(cr, 'triệu đồng một lượng', 540, 355, 34, '#FFE9A8')
    turn = ease((u-.42)/.16); g = ease((u-.56)/.12)     # looks at the columns, then turns round to us
    act(cr, QUAN, 540, 1590, 84, yaw=mix(180, 360, turn) if turn < 1 else 0,
        expr=dict(eyes='wide', mouth='wavy', brow=(.6, -.5), sweat=1),
        arms=((-.9, -.5, 'open', -105, g), (.9, -.5, 'open', -75, g)))


def s_same(cr, t, u, talk):
    ST['light'] = ((-.7, -.7), (.85, .75, 1.))
    if u < .34: camera(cr, 540, 780, mix(1.04, 1.08, u/.34))
    else: camera(cr, 540, 960, mix(1.0, 1.06, (u-.34)/.66))
    room(cr, '#2A2448', '#4A3E72', '#3A2C40', '#221A28', 1250)
    tip = pop((u-.45)/.25)
    def side(label, col):
        def f(c, x, y):
            V.gold_bar(c, x, y+6, 230)
            if u > .45: V.tag(c, x, y+180, label, col)
        return f
    soften(4); glow(cr, 540, 700, 620, (1, .85, .5), .2)
    lit(cr, lambda c: V.scale_(c, -.16*tip, side('134 triệu', '#C8202C'), side('≈ 116 triệu', '#2F6AA8')))
    text(cr, 'cùng kim loại · cùng 999,9' if u < .5 else 'VÌ SAO CHÊNH?', 540, 330, 46 if u < .5 else 74, '#FFE9A8')
    look = math.sin(t*2.6)
    act(cr, QUAN, 540, 1590, 108, yaw=look*28, expr=dict(mouth='flat', brow=(.5, .25), look=(look, -.85)),
        arms=((.3, .52, 'fist', -5), (.28, -.2, 'pinch', -115)), tilt=-.07)


def s_vanish(cr, t, u, talk):
    ST['light'] = ((0, -1.), (1., .5, .45))
    if u < .72: camera(cr, 540, 960, mix(1.0, 1.06, u/.72))
    else: camera(cr, 540, 940, mix(1.3, 1.42, (u-.72)/.28))
    room(cr, '#3A1C30', '#6A3448', '#3A2430', '#22141C', 1330)
    drop = ease((u-.3)/.45); price = int(round(mix(134, 116, drop))); y = mix(380, 560, drop)
    line(cr, [(110, 380), (970, 380)], '#FFD97A', 6, .5); text(cr, 'giá lúc mua: 134', mix(225, 340, drop), 360, 34, '#FFE9A8')
    if drop > .05:
        line(cr, [(870, 400), (870, y-20)], '#FF6A5A', 22); V.poly(cr, [(830, y-40), (910, y-40), (870, y+30)], H('#FF6A5A'), 6)
    V.tag(cr, 540, y, f'{price} triệu', '#C8202C' if drop < .5 else '#8A2A30')
    text(cr, 'NẾU CHÊNH BIẾN MẤT...', 540, 230, 58, '#FFE9A8')
    R, fy = 165, 1620; chest = fy-R*2.45
    by = 1270+30*drop; dy = (by+40-chest)/R
    look_down = drop > .3
    act(cr, QUAN, 540, fy, R, expr=dict(eyes='wide' if .5 < drop < .85 else 'open', mouth='frown', brow=(.55, -.55), sweat=1 if drop > .4 else 0, look=(0, .8 if look_down else -.8)),
        arms=((-.86, dy, 'grip', -12), (.86, dy, 'grip', -168)), prop=lambda c: V.gold_bar(c, 540, by, 290), tilt=.04*drop)


# swap the new shots into v2's timeline, effects and sound
SWAP = {n: globals()[n] for n in ('s_office', 's_card', 's_mom', 's_night', 's_sjc', 's_world', 's_calc', 's_freeze', 's_gap', 's_same', 's_vanish')}
V.CUTS = [(c, SWAP.get(f.__name__, f)) for c, f in V.CUTS]
for n, f in SWAP.items(): setattr(V, n, f)
V.HIT = {s_sjc: .25, s_world: .3}

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    out = V.BUILD/'demo'; CUTS, T0, T1 = V.CUTS, V.T0, V.T1
    if mode == 'stills':
        us = [float(x) for x in sys.argv[2:]] or [.2, .85]
        ims = [V.frame(a+((CUTS[k+1][0] if k+1 < len(CUTS) else T1)-a)*u) for u in us for k, (a, _) in enumerate(CUTS)]
        sheet = Image.new('RGB', (360*7, 640*math.ceil(len(ims)/7)))
        for k, im in enumerate(ims): sheet.paste(im.resize((360, 640)), ((k % 7)*360, (k//7)*640))
        sheet.save(out/'sheet3.png')
    else:
        FPS = 15; n = int((T1-T0)*FPS)
        mp4 = V.ROOT/'output'/'ep33'/'demo_ke_chuyen_v3.mp4'
        V.soundtrack(out/'mix.wav')
        ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                               '-i', str(out/'mix.wav'), '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(mp4)], stdin=subprocess.PIPE)
        for k in range(n): ff.stdin.write(V.frame(T0+k/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print(mp4, n)
