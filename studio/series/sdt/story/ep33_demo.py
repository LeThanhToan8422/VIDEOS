"""Pilot: ep33 beats 1-13 told by ACTING (shots, poses, props, a second character) instead of a presenter.
usage: python -X utf8 studio/series/sdt/story/ep33_demo.py stills | video"""
import sys, pathlib, json, math, subprocess
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import paths, cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
from chibi import *
from characters import hair_cap, arm2

W, HH = 1080, 1920
ROOT = paths.ROOT; BUILD = ROOT/'build'/'ep33'
beats = {b['id']: b for b in json.load(open(ROOT/'episodes'/'ep33'/'beats.json', encoding='utf-8'))}
tl = {b['id']: b for b in json.load(open(BUILD/'timeline.json', encoding='utf-8'))['beats']}
LAST = 13; T0 = tl[1]['start']-.3; T1 = tl[LAST]['end']


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(u): u = clamp(u); return u*u*(3-2*u)
def pop(u):     # overshoot appear 0->1
    u = clamp(u); return 1+2.7*(u-1)**3+1.7*(u-1)**2
def mix(a, b, u): return a+(b-a)*u


# ---------------------------------------------------------------- drawing helpers
def text(cr, s, x, y, size, col, anchor=.5):
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); ex = cr.text_extents(s)
    cr.move_to(x-ex.x_advance*anchor, y); cr.set_source_rgb(*H(col)); cr.show_text(s)

def box(cr, x, y, w, h, col, r=18, lw=6):
    rrect(cr, x, y, w, h, r); fs(cr, H(col), lw, stroke=lw > 0)

def grad(cr, y0, y1, c0, c1):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H(c0)); g.add_color_stop_rgb(1, *H(c1))
    cr.rectangle(-300, y0, W+600, y1-y0); cr.set_source(g); cr.fill()

def glow(cr, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 7); cr.fill()

def veil(cr, rgb, a):
    cr.rectangle(-600, -600, W+1200, HH+1200); cr.set_source_rgba(*rgb, a); cr.fill()

def line(cr, pts, col, lw, a=1):
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*H(col), a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

def room(cr, wall0, wall1, floor0, floor1, fy=1300):
    grad(cr, -300, fy, wall0, wall1); grad(cr, fy, HH+300, floor0, floor1)
    line(cr, [(-300, fy), (W+300, fy)], '#2A1C18', 8)
    for k in range(-3, 14): line(cr, [(540+(k-5)*90, fy), (540+(k-5)*230, HH+200)], '#2A1C18', 3, .25)

def gold_bar(cr, x, y, w, label='999,9'):
    h = w*.42
    poly(cr, [(x-w/2, y+h/2), (x-w*.36, y-h/2), (x+w*.36, y-h/2), (x+w/2, y+h/2)], H('#F4BE2C'), 7)
    poly(cr, [(x-w*.36, y-h/2), (x+w*.36, y-h/2), (x+w*.29, y-h*.18), (x-w*.29, y-h*.18)], H('#FFE27A'), 3)
    text(cr, label, x, y+h*.3, w*.15, '#8A5A08')

def window(cr, x, y, w, h, night):
    box(cr, x, y, w, h, '#1E2A58' if night else '#F6C884', 10, 9)
    if night:
        ell(cr, x+w*.7, y+h*.25, 34, 34); fs(cr, H('#FFF0C0'), 0, stroke=False)
        for k in range(14):
            ell(cr, x+30+(k*89) % (w-60), y+30+(k*53) % (h*.55), 3, 3); fs(cr, H('#FFFFFF'), 0, stroke=False)
    for k, bh in enumerate((.3, .45, .26, .38)):     # city roofs
        bx = x+8+k*(w-16)/4
        box(cr, bx, y+h*(1-bh), (w-16)/4-6, h*bh-8, '#2A2440' if night else '#B8785A', 4, 0)
        if night:
            for j in range(3): box(cr, bx+14, y+h*(1-bh)+18+j*34, 16, 18, '#FFD46A', 2, 0)
    line(cr, [(x+w/2, y), (x+w/2, y+h)], '#3A2418', 9); line(cr, [(x, y+h/2), (x+w, y+h/2)], '#3A2418', 9)


# ---------------------------------------------------------------- character rig
def ik(s, t, l1, l2, bend):
    dx, dy = t[0]-s[0], t[1]-s[1]; d = max(1e-3, math.hypot(dx, dy)); d2 = min(d, (l1+l2)*.999)
    t = (s[0]+dx/d*d2, s[1]+dy/d*d2)
    a = math.acos(clamp((l1*l1+d2*d2-l2*l2)/(2*l1*d2), -1, 1)); base = math.atan2(dy, dx)+bend*a
    return (s[0]+math.cos(base)*l1, s[1]+math.sin(base)*l1), t

class Actor:
    def __init__(self, who): self.who = who

    def geo(self, x, fy, R):
        ly = fy-R*.72; ty = ly-R*1.1
        return dict(ly=ly, ty=ty, head=(x, ty-R*.82), sh=[(x-R*.48, ty+R*.24), (x+R*.48, ty+R*.24)])

    def draw(self, cr, x, fy, R, eyes='open', mouth_='smile', brow=(.1, -.2), turn=0., nod=0., look=(0, 0), hands=None, legs_='stand', step=0., mop=.5, prop=None, sweat_=0):
        """hands = [(dx,dy) left, (dx,dy) right] in R units from the chest; prop(cr) is drawn under the hands."""
        g = self.geo(x, fy, R); ty, ly = g['ty'], g['ly']
        mom = self.who == 'me'
        skin = H('#E8B48C' if mom else '#F2C69B'); hair = H('#8E8890' if mom else '#231C1E')
        shirt = H('#8A4A8E' if mom else '#7FB2DE'); pants = H('#2A2630' if mom else '#2F3550'); shoe = H('#3A2420')
        if legs_ == 'sit':
            for s in (-1, 1):
                box(cr, x+s*R*.32-R*.2, ly-R*.1, R*.4, R*.34, '#2F3550', R*.14, R*.06)
        else:
            for s in (-1, 1):
                up = max(0, math.sin(step*math.pi*2+(0 if s > 0 else math.pi)))*R*.14 if legs_ == 'walk' else 0
                rrect(cr, x+s*R*.28-R*.14, ly-R*.1, R*.28, R*.72-up, R*.1); fs(cr, pants, R*.06)
                rrect(cr, x+s*R*.28-R*.21, ly+R*.5-up, R*.42, R*.22, R*.1); fs(cr, shoe, R*.06)
        torso(cr, x, ty, R, R*1.06, R*1.24, shirt)
        cr.save(); rrect(cr, x-R*.53, ty, R*1.06, R*1.24, R*.28); cr.clip()
        if mom:
            line(cr, [(x, ty+R*.1), (x, ty+R*1.2)], '#5A2A60', R*.05)
            for k in range(4): ell(cr, x+R*.08, ty+R*(.28+k*.24), R*.045, R*.045); fs(cr, H('#F4D890'), R*.02)
        else:
            for s in (-1, 1): poly(cr, [(x, ty+R*.18), (x+s*R*.36, ty-R*.04), (x+s*R*.08, ty-R*.08)], H('#F7F4EC'), R*.04)
            poly(cr, [(x-R*.09, ty+R*.18), (x+R*.09, ty+R*.18), (x+R*.14, ty+R*.86), (x, ty+R*1.04), (x-R*.14, ty+R*.86)], H('#2C3E78'), R*.04)
        cr.restore()
        hx, hy = x+turn*R*.08, g['head'][1]+nod*R*.14
        if mom: ell(cr, hx-turn*R*.2, hy-R*1.0, R*.4, R*.34); fs(cr, hair, R*.06)
        head_shape(cr, hx, hy, R, skin, 1.0, .95)
        for s in (-1, 1):
            if s*turn < .5: ell(cr, hx+s*R*.99, hy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
        hair_cap(cr, hx, hy, R, hair)
        e = dict(eyes=eyes, mouth=mouth_, brow=brow, mop=mop, blush=mom, look=look)
        if sweat_: e['sweat'] = sweat_
        fx = hx+turn*R*.2
        face(cr, fx, hy+nod*R*.08, R, e, ex=.33, ey=.05, my=.52, eye_s=.8 if not mom else .74, brow_thick=1.3, brow_col=H('#5A5458') if mom else INK)
        if not mom:
            gy = hy+nod*R*.08+R*.05
            for s in (-1, 1):
                rrect(cr, fx+s*R*.33-R*.26, gy-R*.21, R*.52, R*.42, R*.12); fs(cr, None, R*.045)
            line(cr, [(fx-R*.08, gy-R*.02), (fx+R*.08, gy-R*.02)], '#1A1210', R*.045)
        if prop: prop(cr)
        hands = hands or [(-.72, 1.02), (.72, 1.02)]
        for k, sgn in enumerate((-1, 1)):
            s = g['sh'][k]; t = (x+hands[k][0]*R, ty+hands[k][1]*R)
            el, t = ik(s, t, R*.62, R*.6, -sgn*1.0)
            ang = math.atan2(t[1]-el[1], t[0]-el[0])-math.pi/2
            arm2(cr, s, el, t, R*.21, shirt, skin, R*.2, ang, sgn)

QUAN, ME = Actor('quan'), Actor('me')


def phone(cr, x, y, w, h, screen):
    box(cr, x-w/2, y-h/2, w, h, '#17141C', w*.14, max(4, w*.03))
    cr.save(); rrect(cr, x-w*.44, y-h*.455, w*.88, h*.91, w*.08); cr.clip()
    cr.set_source_rgb(*H('#F4F8FF')); cr.paint(); screen(cr, x-w*.44, y-h*.455, w*.88, h*.91); cr.restore()

def phone_back(cr, x, y, w, h):
    box(cr, x-w/2, y-h/2, w, h, '#232030', w*.16, 6)
    ell(cr, x-w*.24, y-h*.34, w*.1, w*.1); fs(cr, H('#5A6478'), 4)

def desk(cr, y, col='#7A4A2A'):
    box(cr, -60, y, W+120, 64, col, 8, 7)
    box(cr, -40, y+60, W+80, 700, '#5A3420', 0, 7)
    for k in range(5): line(cr, [(-40, y+170+k*110), (W+40, y+160+k*110)], '#2A160C', 3, .35)

def ledgers(cr, x, y, n, seed=0):
    cols = ('#B8433A', '#2F6AA8', '#3F8A5A', '#C8922A')
    for k in range(n):
        dx = ((k*37+seed*13) % 30)-15
        box(cr, x-105+dx, y-(k+1)*40, 210, 40, cols[(k+seed) % 4], 6, 5)
        line(cr, [(x-90+dx, y-(k+1)*40+12), (x+90+dx, y-(k+1)*40+12)], '#F4F0E6', 6, .8)

def bubble(cr, x, y, w, h, tail, scale, think=False):
    cr.save(); cr.translate(x, y); cr.scale(scale, scale); cr.translate(-x, -y)
    if think:
        for k, r in ((1, 28), (2, 18)):
            px, py = mix(x, tail[0], .55+k*.17), mix(y+h/2, tail[1], .1+k*.36)
            ell(cr, px, py, r, r*.85); fs(cr, H('#FFFFFF'), 6)
    else:
        poly(cr, [(x-40, y+h/2-10), (tail[0], tail[1]), (x+40, y+h/2-10)], H('#FFFFFF'), 7)
    box(cr, x-w/2, y-h/2, w, h, '#FFFFFF', 60, 7)
    cr.restore()

def camera(cr, fx, fy, z, tx=540, ty=900):
    cr.translate(tx, ty); cr.scale(z, z); cr.translate(-fx, -fy)


# ---------------------------------------------------------------- shots: fn(cr, t, u, talk)
def s_office(cr, t, u, talk):
    camera(cr, 540, 900, mix(1.0, 1.12, ease(u)))
    room(cr, '#3A5A72', '#7A9AA8', '#8A6A4A', '#5A4230')
    window(cr, 90, 260, 380, 440, False)
    ell(cr, 830, 340, 90, 90); fs(cr, H('#F8F4EA'), 9); line(cr, [(830, 340), (830, 285)], '#1A1210', 8); line(cr, [(830, 340), (872, 362)], '#1A1210', 8)
    box(cr, 640, 500, 380, 26, '#6A4328', 5, 5)
    for k in range(6): box(cr, 660+k*56, 360+(k % 3)*18, 48, 140-(k % 3)*18, ('#B8433A', '#2F6AA8', '#C8922A')[k % 3], 6, 5)
    type_ = math.sin(t*14)
    QUAN.draw(cr, 540, 1420, 190, eyes='open', mouth_='smile', nod=.5, look=(0, .6), legs_='sit',
              hands=[(-.36, 1.12+.06*max(0, type_)), (.36, 1.12+.06*max(0, -type_))])
    desk(cr, 1210)
    ledgers(cr, 170, 1210, 7); ledgers(cr, 940, 1210, 4, 2)
    box(cr, 420, 1180, 250, 36, '#C8CCD6', 10, 5)        # keyboard
    for k in range(7): box(cr, 434+k*33, 1187, 26, 10, '#5A6478', 3, 0)
    box(cr, 300, 1300, 480, 96, '#1C2438', 20, 7); text(cr, 'QUÂN · KẾ TOÁN · HÀ NỘI', 540, 1362, 34, '#FFE9A8')

def s_card(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.08, 1.0, ease(u)))
    room(cr, '#40607A', '#8AA6B2', '#8A6A4A', '#5A4230', 1350)
    box(cr, 110, 230, 400, 400, '#F8F4EA', 16, 8); box(cr, 110, 230, 400, 90, '#C8302A', 14, 8); text(cr, 'THÁNG NÀY', 310, 292, 44, '#FFFFFF')
    for k in range(20): text(cr, str(k+8), 160+(k % 5)*76, 380+(k//5)*68, 32, '#3A2A2A')
    if u > .15: ell(cr, 312, 437, 44*pop((u-.15)*4), 40*pop((u-.15)*4)); cr.set_source_rgb(*H('#E8305A')); cr.set_line_width(10); cr.stroke()
    lift = ease(u*2.2)
    cx_, cy_ = mix(760, 420, lift), mix(1270, 1240, lift)
    def card(cr):
        cr.save(); cr.translate(cx_, cy_); cr.rotate(mix(-.3, .05, lift))
        cr.scale(.85, .85); box(cr, -150, -105, 300, 210, '#B81E2C', 16, 8); box(cr, -128, -84, 256, 168, '#B81E2C', 10, 0)
        cr.rectangle(-128, -84, 256, 168); cr.set_source_rgb(*H('#FFD97A')); cr.set_line_width(5); cr.stroke()
        cr.select_font_face('Microsoft YaHei', 0, 1); cr.set_font_size(110); ex = cr.text_extents('囍')
        cr.move_to(-ex.width/2-ex.x_bearing, -ex.height/2-ex.y_bearing); cr.set_source_rgb(*H('#FFD97A')); cr.show_text('囍')
        cr.restore()
    QUAN.draw(cr, 420, 1560, 210, eyes='happy' if u > .4 else 'open', mouth_='smile', turn=.5, look=(.6, 0), legs_='sit', prop=card,
              hands=[((cx_-120-420)/210, (cy_+60-(1560-210*1.82))/210), ((cx_+100-420)/210, (cy_+70-(1560-210*1.82))/210)])
    desk(cr, 1330); ledgers(cr, 940, 1330, 3, 1)
    if u > .45:
        for k in range(3):
            v = (u*2+k*.33) % 1; hx, hy = 830+k*60, 760-v*260
            cr.save(); cr.translate(hx, hy); s = 1+k*.25; cr.scale(s, s)
            cr.move_to(0, 16); cr.curve_to(-40, -14, -12, -40, 0, -14); cr.curve_to(12, -40, 40, -14, 0, 16); cr.set_source_rgba(1, .3, .45, 1-v); cr.fill(); cr.restore()
    box(cr, 240, 1420-1340, 600, 76, '#1C2438', 38, 6); text(cr, 'nhân vật giả định', 540, 130, 36, '#C8D8F0')

def s_mom(cr, t, u, talk):
    camera(cr, 540, 960, 1.0)
    room(cr, '#A8622E', '#E8B46A', '#9A6A44', '#66442C', 1330)
    window(cr, 70, 300, 330, 400, False)
    box(cr, 620, 300, 390, 520, '#6A3A24', 14, 9); line(cr, [(815, 310), (815, 810)], '#2A160C', 7)
    for k in (-1, 1): ell(cr, 815+k*30, 570, 12, 26); fs(cr, H('#F4C24A'), 5)
    walk = ease(u/.35); mx_ = mix(1260, 790, walk)
    say = u > .28
    QUAN.draw(cr, 280, 1460, 185, turn=.9 if walk > .4 else 0, look=(.8, -.1), brow=(.35, -.2), eyes='open', mouth_='o' if say else 'flat')
    ME.draw(cr, mx_, 1460, 185, turn=-.8, look=(-.8, 0), legs_='walk' if walk < 1 else 'stand', step=t*2.4,
            eyes='open', mouth_=('open' if int(t*9) % 2 else 'talk') if say and talk else 'smile', brow=(.2, .25) if say else (.1, -.1),
            hands=[(-1.2, -.25), (.62, 1.0)] if say else None)
    if say:
        s = pop((u-.28)*5)
        bubble(cr, 560, 440, 620, 320, (700, 760), s)
        if s > .6:
            gold_bar(cr, 560, 415, 260)
            text(cr, 'phải có 1 LƯỢNG', 560, 535, 46, '#7A1E22'); text(cr, 'cho đám cưới!', 560, 585, 36, '#7A1E22')

def night_room(cr, t, u, face_kw):
    room(cr, '#141A38', '#28345C', '#2A2438', '#181420', 1330)
    window(cr, 80, 260, 360, 430, True)
    box(cr, 640, 880, 500, 330, '#3A3A68', 60, 8); box(cr, 690, 820, 240, 140, '#8A90B8', 50, 8)   # headboard + pillow
    box(cr, -60, 1190, 1200, 190, '#4A5288', 60, 8)
    veil(cr, (.02, .03, .12), .35)
    glow(cr, 540, 1060, 520, (.55, .75, 1), .5)
    def ph(cr): phone_back(cr, 540, 1265, 170, 260)
    QUAN.draw(cr, 540, 1470, 210, legs_='sit', nod=.45, look=(0, .7), prop=ph, hands=[(-.45, .95), (.45, .92+.03*math.sin(t*6))], **face_kw)
    glow(cr, 540, 930, 270, (.6, .8, 1), .22)
    box(cr, -60, 1400, 1200, 700, '#343C6E', 80, 8)

def s_night(cr, t, u, talk):
    camera(cr, 540, 950, mix(1.0, 1.18, ease(u)))
    night_room(cr, t, u, dict(eyes='open', mouth_='flat', brow=(.1, -.1)))
    box(cr, 670, 300, 300, 90, '#0E1226', 45, 5); text(cr, '22:47', 820, 365, 54, '#E8F0FF')

def thumbs(cr, x, y, t, swipe):
    for s, dy in ((-1, 260), (1, 300-swipe*260)):
        ell(cr, x+s*330, y+dy+200, 110, 200, s*-.35); fs(cr, H('#F2C69B'), 9)
        ell(cr, x+s*262, y+dy+40, 62, 120, s*-.6); fs(cr, H('#F2C69B'), 9)

def price_screen(cr, x, y, w, h, title, sub, big, unit, col, spark_up):
    cr.rectangle(x, y, w, 150); cr.set_source_rgb(*H(col)); cr.fill()
    text(cr, title, x+w/2, y+68, 46, '#FFFFFF'); text(cr, sub, x+w/2, y+122, 30, '#FFF4D8')
    text(cr, big, x+w/2, y+330, 150 if len(big) < 5 else 128, '#14121C'); text(cr, unit, x+w/2, y+400, 40, '#54506A')
    pts = [(x+50+k*(w-100)/8, y+620-(k*14*spark_up)+math.sin(k*2.1)*30) for k in range(9)]
    line(cr, pts, col, 10)
    for k in range(3): box(cr, x+40, y+690+k*80, w-80, 56, '#E4E8F2', 14, 0)

def s_sjc(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.0, 1.06, ease(u)))
    grad(cr, -300, HH+300, '#141A38', '#28345C'); glow(cr, 540, 800, 800, (.5, .7, 1), .35)
    n = int(round(134*ease(u/.45)))
    phone(cr, 540, 850, 640, 1150, lambda cr, x, y, w, h: price_screen(cr, x, y, w, h, 'VÀNG MIẾNG SJC', 'giá bán ra', f'≈{n}', 'triệu đồng / lượng', '#B8782A', 1))
    thumbs(cr, 540, 850, t, 0)

def s_world(cr, t, u, talk):
    camera(cr, 540, 960, 1.04)
    grad(cr, -300, HH+300, '#141A38', '#28345C'); glow(cr, 540, 800, 800, (.5, .7, 1), .35)
    sw = ease((u-.12)/.22)
    def screen(cr, x, y, w, h):
        cr.save(); cr.translate(-sw*w, 0)
        price_screen(cr, x, y, w, h, 'VÀNG MIẾNG SJC', 'giá bán ra', '≈134', 'triệu đồng / lượng', '#B8782A', 1)
        price_screen(cr, x+w, y, w, h, 'VÀNG THẾ GIỚI', '1 ounce ≈ 31,1 g', '≈3.600', 'đô la Mỹ / ounce', '#2F6AA8', .4)
        cr.restore()
    phone(cr, 540, 850, 640, 1150, screen)
    thumbs(cr, 540, 850, t, math.sin(clamp((u-.1)/.3)*math.pi))

def s_calc(cr, t, u, talk):
    camera(cr, 540, 900, mix(1.0, 1.08, ease(u)))
    grad(cr, -300, HH+300, '#5A3420', '#3A2012')
    for k in range(9): line(cr, [(-60, 120+k*230), (1140, 90+k*230)], '#2A160C', 4, .5)
    glow(cr, 260, 300, 900, (1, .85, .55), .4)
    box(cr, 110, 250, 860, 1080, '#FBF7EA', 20, 9)
    for k in range(10): line(cr, [(150, 380+k*95), (930, 380+k*95)], '#8AB0D0', 3, .8)
    rows = (('3.600 $ / ounce', 450), ('× 1,2  (ra 1 lượng)', 640), ('× 26.000 đ / $', 830), ('≈ 113 triệu ?!', 1115))
    pen = (850, 1200)
    for k, (s, y) in enumerate(rows):
        v = clamp(u*4.4-k)
        if v <= 0: continue
        cr.save(); cr.rectangle(150, y-100, 780*v, 140); cr.clip()
        text(cr, s, 540, y, 66 if k < 3 else 84, '#1C2A68' if k < 3 else '#C8202C'); cr.restore()
        if v < 1: pen = (220+640*v, y+math.sin(t*30)*12)
    if u*4.4 > 3: line(cr, [(200, 960), (880, 960)], '#1C2A68', 8)
    cr.save(); cr.translate(*pen); cr.rotate(.6)
    box(cr, -24, -330, 48, 270, '#F4B83D', 8, 7); poly(cr, [(-24, -60), (24, -60), (0, 0)], H('#F2C69B'), 7); poly(cr, [(-8, -20), (8, -20), (0, 0)], INK, 2)
    cr.restore()
    ell(cr, pen[0]+150, pen[1]-90, 120, 90, .6); fs(cr, H('#F2C69B'), 9)
    ell(cr, pen[0]+70, pen[1]-120, 80, 38, .5); fs(cr, H('#F2C69B'), 8)

def s_freeze(cr, t, u, talk):
    z = mix(1.55, 2.05, pop(u*2.5))
    camera(cr, 540, 1000, z)
    night_room(cr, t, u, dict(eyes='shock', mouth_='o', brow=(.7, -.45), sweat_=1))
    cr.identity_matrix()
    for k in range(22):
        a = k/22*2*math.pi+.1; r0 = 620+40*((k*7) % 5)
        line(cr, [(540+math.cos(a)*r0, 900+math.sin(a)*r0*1.5), (540+math.cos(a)*1400, 900+math.sin(a)*2100)], '#FFFFFF', 10, .55)

def columns(cr, a, b, base=1150, k=5.9):
    for x, v, lab, col, sub in ((320, 134*a, 'TRONG NƯỚC', '#C8922A', '≈134 triệu'), (760, 118*b, 'THẾ GIỚI QUY ĐỔI', '#3A72B0', '≈113–118 triệu')):
        hh = v*k
        for j in range(max(1, int(hh//30))):
            box(cr, x-130, base-(j+1)*30, 260, 28, col, 8, 5)
        text(cr, lab, x, base+60, 34, '#C8D8F0')
        if v > 60: text(cr, sub, x, base+125, 50, '#FFFFFF')

def s_world_value(cr, t, u, talk):
    camera(cr, 540, 960, 1.0)
    room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1250)
    columns(cr, 1, ease(u/.5), 1190, 5.6)
    ell(cr, 760, 270, 76, 76); fs(cr, H('#3A8AD0'), 8)
    for dx, dy, r in ((-24, -20, 28), (26, 8, 34), (-10, 36, 18)): ell(cr, 760+dx, 270+dy, r, r*.7); fs(cr, H('#4AA860'), 0, stroke=False)
    gold_bar(cr, 320, 270, 210)

def s_gap(cr, t, u, talk):
    camera(cr, 540, 960, 1.0)
    room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1400)
    columns(cr, 1, 1, 1000, 4.6)
    top_a = 1000-int(134*4.6//30)*30; top_b = 1000-int(118*4.6//30)*30
    s = pop(u*3)
    cr.save(); cr.rectangle(625, top_a, 270, (top_b-top_a)*s); cr.set_source_rgba(1, .25, .3, .35+.25*math.sin(t*8)); cr.fill_preserve()
    cr.set_source_rgb(1, .4, .35); cr.set_dash([18, 12]); cr.set_line_width(8); cr.stroke(); cr.restore()
    if u > .25:
        box(cr, 260, 250-20, 560, 150, '#C8202C', 30, 8); text(cr, 'CHÊNH ≈ 16–20+', 540, 300, 58, '#FFFFFF'); text(cr, 'triệu đồng một lượng', 540, 355, 34, '#FFE9A8')
    QUAN.draw(cr, 540, 1570, 108, eyes='shock' if u < .5 else 'open', mouth_='wavy', brow=(.6, -.45), look=(.5, -.8), turn=.3, hands=[(-.78, -.55), (.78, -.55)], sweat_=1)

def scale_(cr, tilt, left, right):
    px, py = 540, 560
    poly(cr, [(430, 1130), (650, 1130), (570, 1080), (510, 1080)], H('#B8A070'), 8); box(cr, 522, py, 36, 540, '#D8C08A', 8, 7)
    ends = []
    for s in (-1, 1): ends.append((px+s*350*math.cos(tilt), py+s*350*math.sin(tilt)))
    line(cr, ends, '#3A2A18', 34); line(cr, ends, '#D8C08A', 22); ell(cr, px, py, 36, 36); fs(cr, H('#FFD97A'), 8)
    for (ex, ey), draw in zip(ends, (left, right)):
        for dx in (-130, 130): line(cr, [(ex, ey), (ex+dx, ey+290)], '#D8C08A', 7)
        box(cr, ex-160, ey+290, 320, 42, '#B8A070', 20, 7); draw(cr, ex, ey+232)

def tag(cr, x, y, s, col):
    box(cr, x-125, y-42, 250, 84, col, 20, 6); text(cr, s, x, y+16, 42, '#FFFFFF')

def s_same(cr, t, u, talk):
    camera(cr, 540, 960, 1.0)
    room(cr, '#2A2448', '#4A3E72', '#3A2C40', '#221A28', 1250)
    tip = ease((u-.45)/.25)
    def side(label, col):
        def f(cr, x, y):
            gold_bar(cr, x, y+6, 230)
            if u > .45: tag(cr, x, y+180, label, col)
        return f
    scale_(cr, -.16*tip, side('134 triệu', '#C8202C'), side('≈ 116 triệu', '#2F6AA8'))
    if u < .5:
        text(cr, 'cùng kim loại · cùng 999,9', 540, 330, 46, '#FFE9A8')
    else:
        text(cr, 'VÌ SAO CHÊNH?', 540, 330, 74, '#FFE9A8')
    look = math.sin(t*3.2)
    QUAN.draw(cr, 540, 1560, 135, eyes='open', mouth_='flat', brow=(.5, .35), turn=look*.8, look=(look, -.8), hands=[(-.55, .95), (.12, -.05)])

def s_who(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.0, 1.08, ease(u)))
    room(cr, '#120E22', '#2A2040', '#1A1420', '#0E0A12', 1300)
    columns(cr, 1, 1, 1100, 4.6)
    slide = ease(u/.6); x = mix(1350, 900, slide)
    # anonymous silhouette reaching into the gap
    ell(cr, x+120, 420, 110, 118); cr.set_source_rgb(.03, .02, .05); cr.fill()
    box(cr, x+10, 520, 250, 640, '#08060E', 90, 0); box(cr, x+20, 300, 200, 70, '#08060E', 30, 0); box(cr, x-10, 355, 260, 26, '#08060E', 12, 0)
    hand_x = x-150*slide
    line(cr, [(x+60, 640), (hand_x, 520)], '#08060E', 70)
    for k in (-1, 0, 1): line(cr, [(hand_x, 520), (hand_x-52, 520+k*34)], '#08060E', 22)
    for k in (-1, 1): ell(cr, x+120+k*36, 420, 11, 7); cr.set_source_rgb(1, .85, .3); cr.fill()
    for k in range(3):
        v = (u*1.6+k/3) % 1; cx_, cy_ = mix(760, x+60, v), 470-math.sin(v*math.pi)*150
        ell(cr, cx_, cy_, 40, 40); fs(cr, H('#FFCE3C'), 6); text(cr, '₫', cx_, cy_+15, 42, '#8A5A08')
    text(cr, 'AI HƯỞNG KHOẢN NÀY?', 540, 230, 62, '#FFE9A8')

def s_vanish(cr, t, u, talk):
    camera(cr, 540, 960, 1.0)
    room(cr, '#3A1C30', '#6A3448', '#3A2430', '#22141C', 1330)
    drop = ease((u-.3)/.45); price = int(round(mix(134, 116, drop)))
    y = mix(380, 560, drop)
    line(cr, [(110, 380), (970, 380)], '#FFD97A', 6, .5); text(cr, 'giá lúc mua: 134', 260, 360, 34, '#FFE9A8')
    if drop > .05:
        line(cr, [(870, 400), (870, y-20)], '#FF6A5A', 22); poly(cr, [(830, y-40), (910, y-40), (870, y+30)], H('#FF6A5A'), 6)
    tag(cr, 540, y, f'{price} triệu', '#C8202C' if drop < .5 else '#8A2A30')
    text(cr, 'NẾU CHÊNH BIẾN MẤT...', 540, 230, 58, '#FFE9A8')
    def bar(cr): gold_bar(cr, 540, 1300, 300)
    QUAN.draw(cr, 540, 1520, 200, eyes='shock' if drop > .5 else 'open', mouth_='frown', brow=(.55, -.45), nod=.3 if drop > .3 else 0, look=(0, -.5 if drop < .5 else .6),
              prop=bar, hands=[(-.68, .78), (.68, .78)], sweat_=1 if drop > .4 else 0)


def B(i, f=0.0): return tl[i]['start']+(tl[i]['speech_end']-tl[i]['start'])*f
CUTS = [(T0, s_office), (B(2), s_card), (B(3), s_mom), (B(3, .58), s_night), (B(4), s_sjc), (B(5), s_world), (B(6), s_calc),
        (B(7), s_freeze), (B(8), s_world_value), (B(9), s_gap), (B(10), s_same), (B(12), s_who), (B(13), s_vanish)]

# ---------------------------------------------------------------- compositing
FONT = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 60)
_yy, _xx = np.mgrid[0:HH, 0:W]
VIG = (1-.45*np.clip(np.sqrt(((_xx-540)/(W*.62))**2+((_yy-960)/(HH*.66))**2)-.45, 0, 1)**1.5).astype(np.float32)[..., None]


def subtitle(img, i, t):
    ws = beats[i]['text'].split(); a, b = tl[i]['start'], tl[i]['speech_end']; wt = [len(w)+2 for w in ws]; acc = a; cur = 0
    for k, w in enumerate(wt):
        if acc <= t: cur = k
        acc += (b-a)*w/sum(wt)
    d = ImageDraw.Draw(img); lines = [[]]; wd = 0
    for k, w in enumerate(ws):
        sw = d.textlength(w+' ', font=FONT)
        if wd+sw > 960 and lines[-1]: lines.append([]); wd = 0
        lines[-1].append((k, w, sw)); wd += sw
    li = next(n for n, l in enumerate(lines) if any(k == cur for k, _, _ in l)); y = 1600
    for l in lines[(li//2)*2:(li//2)*2+2]:
        x = (W-sum(sw for _, _, sw in l))/2
        for k, w, sw in l:
            d.text((x, y), w, font=FONT, fill=(255, 150, 205) if k == cur else (255, 255, 255), stroke_width=9, stroke_fill=(20, 12, 12)); x += sw
        y += 78


def frame(t):
    n = max(k for k, (a, _) in enumerate(CUTS) if a <= t or k == 0)
    a, fn = CUTS[n]; b = CUTS[n+1][0] if n+1 < len(CUTS) else T1
    i = next((i for i in range(1, LAST+1) if tl[i]['start'] <= t < tl[i]['end']), 1 if t < tl[1]['start'] else LAST)
    talk = tl[i]['start'] <= t < tl[i]['speech_end']
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); cr = cairo.Context(sf)
    fn(cr, t, clamp((t-a)/(b-a)), talk)
    arr = np.frombuffer(sf.get_data(), np.uint8).reshape(HH, W, 4)[..., [2, 1, 0]]
    img = Image.fromarray((arr*VIG).astype(np.uint8))
    subtitle(img, i, t)
    return img


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    out = BUILD/'demo'; out.mkdir(parents=True, exist_ok=True)
    if mode == 'stills':
        ims = [frame(a+((CUTS[k+1][0] if k+1 < len(CUTS) else T1)-a)*.8) for k, (a, _) in enumerate(CUTS)]
        sheet = Image.new('RGB', (360*7, 640*2))
        for k, im in enumerate(ims): sheet.paste(im.resize((360, 640)), ((k % 7)*360, (k//7)*640))
        sheet.save(out/'sheet.png')
    else:
        FPS = 15; n = int((T1-T0)*FPS)
        mp4 = ROOT/'output'/'ep33'/'demo_ke_chuyen_40s.mp4'
        ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                               '-ss', str(max(0, T0)), '-t', str(T1-T0), '-i', str(BUILD/'voice.wav'),
                               '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(mp4)], stdin=subprocess.PIPE)
        for k in range(n):
            ff.stdin.write(frame(T0+k/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print(mp4, n)
