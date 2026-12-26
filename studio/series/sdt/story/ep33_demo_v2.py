"""Pilot: ep33 beats 1-13 told by ACTING (shots, poses, props, a second character) instead of a presenter.
usage: python -X utf8 studio/series/sdt/story/ep33_demo.py stills | video"""
import sys, pathlib, json, math, subprocess
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import paths, cairo, cv2, wave, numpy as np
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


# ---------------------------------------------------------------- depth and light
ST = dict(t=0., sf=None, light=((-.8, -.6), (1., .86, .6)))

def pixels(sf):
    sf.flush(); return np.frombuffer(sf.get_data(), np.uint8).reshape(HH, W, 4)

def soften(sigma=3.2, dim=1.):
    """depth of field: blur everything drawn so far (the background)"""
    a = pixels(ST['sf'])
    sm = cv2.resize(a, (W//2, HH//2), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), sigma/2)
    if dim != 1.: sm[..., :3] = (sm[..., :3]*dim).astype(np.uint8)
    a[:] = cv2.resize(sm, (W, HH), interpolation=cv2.INTER_LINEAR); ST['sf'].mark_dirty()

def lit(cr, draw, shadow=.38):
    """draw on its own layer, add rim light, form shading and a soft drop shadow, then composite"""
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c2 = cairo.Context(tmp); c2.set_matrix(cr.get_matrix()); draw(c2)
    a = pixels(tmp); ys, xs = np.nonzero(a[..., 3])
    if not len(ys): return
    x0, x1, y0, y1 = max(0, xs.min()-50), min(W, xs.max()+51), max(0, ys.min()-50), min(HH, ys.max()+51)
    roi = a[y0:y1, x0:x1].astype(np.float32)/255; al = roi[..., 3]
    (dx, dy), col = ST['light']; h, w = al.shape
    M = np.float32([[1, 0, -dx*13], [0, 1, -dy*13]])
    rim = cv2.GaussianBlur(np.clip(al-cv2.warpAffine(al, M, (w, h)), 0, 1), (0, 0), 3.5)*al
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = ((xx-w/2)*dx/(w/2)+(yy-h/2)*dy/(h/2))
    shade = 1+.16*np.clip(g, -1, 1)
    rgb = roi[..., :3]*shade[..., None]
    rgb = rgb+rim[..., None]*np.array(col[::-1], np.float32)*.75
    rgb = np.minimum(np.clip(rgb, 0, 1), al[..., None])
    a[y0:y1, x0:x1, :3] = (rgb*255).astype(np.uint8); tmp.mark_dirty()
    sh_ = cv2.GaussianBlur(cv2.resize(al, (max(1, w//4), max(1, h//4))), (0, 0), 6)
    sh_ = (cv2.resize(sh_, (w, h))*shadow*255).astype(np.uint8)
    buf = np.zeros((HH, W, 4), np.uint8); ox, oy = int(-dx*34), int(-dy*20)+14
    X0, X1, Y0, Y1 = max(0, x0+ox), min(W, x1+ox), max(0, y0+oy), min(HH, y1+oy)
    buf[Y0:Y1, X0:X1, 3] = sh_[Y0-y0-oy:Y1-y0-oy, X0-x0-ox:X1-x0-ox]
    ssf = cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, W, HH)
    cr.save(); cr.identity_matrix(); cr.set_source_surface(ssf, 0, 0); cr.paint(); cr.set_source_surface(tmp, 0, 0); cr.paint(); cr.restore()

def front_blur(cr, draw, sigma=9):
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); draw(cairo.Context(tmp))
    a = pixels(tmp); a[:] = cv2.GaussianBlur(a, (0, 0), sigma); tmp.mark_dirty()
    cr.save(); cr.identity_matrix(); cr.set_source_surface(tmp, 0, 0); cr.paint(); cr.restore()

def plant(cr, x, y, sgn, col):
    from bg import leaf
    for k in range(4):
        leaf(cr, x, y, 300-k*26, -math.pi/2+sgn*(.15+k*.33)+math.sin(ST['t']*1.3+k)*.02, H(col))


# ---------------------------------------------------------------- character rig
def ik(s, t, l1, l2, side):
    dx, dy = t[0]-s[0], t[1]-s[1]; d = max(1e-3, math.hypot(dx, dy)); d2 = min(d, (l1+l2)*.999)
    t = (s[0]+dx/d*d2, s[1]+dy/d*d2)
    a = math.acos(clamp((l1*l1+d2*d2-l2*l2)/(2*l1*d2), -1, 1)); base = math.atan2(dy, dx)
    els = [(s[0]+math.cos(base+k*a)*l1, s[1]+math.sin(base+k*a)*l1) for k in (-1, 1)]
    return max(els, key=lambda e: e[1]+side*(e[0]-s[0])*.45), t

class Actor:
    def __init__(self, who): self.who = who

    def geo(self, x, fy, R):
        ly = fy-R*.72; ty = ly-R*1.1
        return dict(ly=ly, ty=ty, head=(x, ty-R*.82), sh=[(x-R*.48, ty+R*.24), (x+R*.48, ty+R*.24)])

    def draw(self, cr, *a, **k):
        lit(cr, lambda c: self._draw(c, *a, **k))

    def _draw(self, cr, x, fy, R, eyes='open', mouth_='smile', brow=(.1, -.2), turn=0., nod=0., look=(0, 0), hands=None, legs_='stand', step=0., mop=.5, prop=None, sweat_=0):
        """hands = [(dx,dy) left, (dx,dy) right] in R units from the chest; prop(cr) is drawn under the hands."""
        t = ST['t']+(1.3 if self.who == 'me' else 0)
        if eyes == 'open' and t % 3.1 < .13: eyes = 'closed'
        fy += math.sin(t*2.3)*R*.012; nod += math.sin(t*1.7)*.05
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
            el, t = ik(s, t, R*.6, R*.58, sgn)
            ang = math.atan2(t[1]-el[1], t[0]-el[0])-math.pi/2
            arm2(cr, s, el, t, R*.26, shirt, skin, R*.2, ang, sgn)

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
    ST['light'] = ((-.85, -.5), (1., .84, .55))
    if u < .46: camera(cr, 540, 900, mix(1.0, 1.08, ease(u/.46)))
    elif u < .76: camera(cr, 560, 1010, mix(1.75, 1.9, (u-.46)/.3))
    else: camera(cr, 420, 1040, mix(1.55, 1.68, (u-.76)/.24))
    room(cr, '#3A5A72', '#7A9AA8', '#8A6A4A', '#5A4230')
    window(cr, 90, 260, 380, 440, False)
    ell(cr, 830, 340, 90, 90); fs(cr, H('#F8F4EA'), 9); line(cr, [(830, 340), (830, 285)], '#1A1210', 8); line(cr, [(830, 340), (872, 362)], '#1A1210', 8)
    box(cr, 640, 500, 380, 26, '#6A4328', 5, 5)
    for k in range(6): box(cr, 660+k*56, 360+(k % 3)*18, 48, 140-(k % 3)*18, ('#B8433A', '#2F6AA8', '#C8922A')[k % 3], 6, 5)
    poly(cr, [(90, 700), (470, 700), (880, 1300), (330, 1300)], None, 0) if False else None
    cr.move_to(95, 260); cr.line_to(470, 260); cr.line_to(900, 1280); cr.line_to(420, 1280); cr.close_path(); cr.set_source_rgba(1, .85, .5, .10); cr.fill()
    soften(5)
    type_ = math.sin(t*14)
    QUAN.draw(cr, 540, 1420, 190, eyes='open', mouth_='smile', nod=.5, look=(0, .6), legs_='sit',
              hands=[(-.36, 1.12+.06*max(0, type_)), (.36, 1.12+.06*max(0, -type_))])
    desk(cr, 1210)
    ledgers(cr, 170, 1210, 7); ledgers(cr, 940, 1210, 4, 2)
    box(cr, 420, 1180, 250, 36, '#C8CCD6', 10, 5)        # keyboard
    for k in range(7): box(cr, 434+k*33, 1187, 26, 10, '#5A6478', 3, 0)
    cr.save(); cr.translate(300, 1176); cr.rotate(-.06); box(cr, -70, -50, 140, 84, '#B81E2C', 10, 6); cr.restore(); ell(cr, 300, 1172, 20, 20); cr.set_source_rgb(*H('#FFD97A')); cr.set_line_width(6); cr.stroke()
    if u < .46:
        box(cr, 300, 1300, 480, 96, '#1C2438', 20, 7); text(cr, 'QUÂN · KẾ TOÁN · HÀ NỘI', 540, 1362, 34, '#FFE9A8')
        front_blur(cr, lambda c: (plant(c, 40, 1620, 1, '#2F6A40'), plant(c, 1050, 1640, -1, '#2F6A40')))

def s_card(cr, t, u, talk):
    ST['light'] = ((.8, -.55), (1., .78, .6))
    if u < .55: camera(cr, 540, 960, mix(1.02, 1.1, ease(u/.55)))
    else: camera(cr, 440, 1060, mix(1.55, 1.68, (u-.55)/.45))
    room(cr, '#40607A', '#8AA6B2', '#8A6A4A', '#5A4230', 1350)
    box(cr, 110, 230, 400, 400, '#F8F4EA', 16, 8); box(cr, 110, 230, 400, 90, '#C8302A', 14, 8); text(cr, 'THÁNG NÀY', 310, 292, 44, '#FFFFFF')
    for k in range(20): text(cr, str(k+8), 160+(k % 5)*76, 380+(k//5)*68, 32, '#3A2A2A')
    if u > .15: ell(cr, 312, 437, 44*pop((u-.15)*4), 40*pop((u-.15)*4)); cr.set_source_rgb(*H('#E8305A')); cr.set_line_width(10); cr.stroke()
    soften(4.5)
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
    if u > .3:
        for k in range(3):
            v = (u*2+k*.33) % 1; hx, hy = 830+k*60, 760-v*260
            cr.save(); cr.translate(hx, hy); s = 1+k*.25; cr.scale(s, s)
            cr.move_to(0, 16); cr.curve_to(-40, -14, -12, -40, 0, -14); cr.curve_to(12, -40, 40, -14, 0, 16); cr.set_source_rgba(1, .3, .45, 1-v); cr.fill(); cr.restore()
    box(cr, 240, 1420-1340, 600, 76, '#1C2438', 38, 6); text(cr, 'nhân vật giả định', 540, 130, 36, '#C8D8F0')

def s_mom(cr, t, u, talk):
    ST['light'] = ((-.8, -.5), (1., .8, .5))
    if u < .62: camera(cr, 540, 960, mix(1.0, 1.05, u))
    elif u < .82: camera(cr, 780, 1080, 1.75)
    else: camera(cr, 290, 1100, mix(1.7, 1.85, (u-.82)/.18))
    room(cr, '#A8622E', '#E8B46A', '#9A6A44', '#66442C', 1330)
    window(cr, 70, 300, 330, 400, False)
    box(cr, 620, 300, 390, 520, '#6A3A24', 14, 9); line(cr, [(815, 310), (815, 810)], '#2A160C', 7)
    for k in (-1, 1): ell(cr, 815+k*30, 570, 12, 26); fs(cr, H('#F4C24A'), 5)
    soften(4)
    walk = ease(u/.35); mx_ = mix(1260, 790, walk)
    say = u > .28
    QUAN.draw(cr, 280, 1460, 185, turn=.9 if walk > .4 else 0, look=(.8, -.1), brow=(.35, -.2), eyes='open', mouth_='o' if say else 'flat')
    ME.draw(cr, mx_, 1460, 185, turn=-.8, look=(-.8, 0), legs_='walk' if walk < 1 else 'stand', step=t*2.4,
            eyes='open', mouth_=('open' if int(t*9) % 2 else 'talk') if say and talk else 'smile', brow=(.2, .25) if say else (.1, -.1),
            hands=[(-1.05, -.35+.06*math.sin(t*9)), (.62, 1.0)] if say else None)
    if u < .62: front_blur(cr, lambda c: (plant(c, 30, 1640, 1, '#7A2A22'), plant(c, 1060, 1640, -1, '#7A2A22')))
    if say and u < .62:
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
    soften(5)
    ST['light'] = ((0, .85), (.55, .78, 1.))
    glow(cr, 540, 1060, 520, (.55, .75, 1), .5)
    def ph(cr): phone_back(cr, 540, 1265, 170, 260)
    QUAN.draw(cr, 540, 1470, 210, legs_='sit', nod=.45, look=(0, .7), prop=ph, hands=[(-.45, .95), (.45, .92+.03*math.sin(t*6))], **face_kw)
    glow(cr, 540, 930, 270, (.6, .8, 1), .22)
    box(cr, -60, 1400, 1200, 700, '#343C6E', 80, 8)

def s_night(cr, t, u, talk):
    if u < .5: camera(cr, 540, 950, mix(1.0, 1.08, ease(u/.5)))
    else: camera(cr, 540, 970, mix(1.6, 1.8, (u-.5)/.5))
    night_room(cr, t, u, dict(eyes='open', mouth_='flat', brow=(.1, -.1)))
    box(cr, 670, 300, 300, 90, '#0E1226', 45, 5); text(cr, '22:47', 820, 365, 54, '#E8F0FF')

def thumbs(cr, x, y, t, swipe):
    for s, dy in ((-1, 260), (1, 300-swipe*260)):
        ell(cr, x+s*330, y+dy+200, 110, 200, s*-.35); fs(cr, H('#F2C69B'), 9)
        ell(cr, x+s*262, y+dy+40, 62, 120, s*-.6); fs(cr, H('#F2C69B'), 9)

def price_screen(cr, x, y, w, h, title, sub, big, unit, col, spark_up):
    cr.rectangle(x, y, w, 150); cr.set_source_rgb(*H(col)); cr.fill()
    text(cr, title, x+w/2, y+68, 46, '#FFFFFF'); text(cr, sub, x+w/2, y+122, 30, '#FFF4D8')
    text(cr, big, x+w/2, y+330, (150 if len(big) < 5 else 128)*(1+.12*max(0, 1-abs(ST['t']%1000-ST['hit'])*4)), '#14121C'); text(cr, unit, x+w/2, y+400, 40, '#54506A')
    pts = [(x+50+k*(w-100)/8, y+620-(k*14*spark_up)+math.sin(k*2.1)*30) for k in range(9)]
    line(cr, pts, col, 10)
    for k in range(3): box(cr, x+40, y+690+k*80, w-80, 56, '#E4E8F2', 14, 0)

def s_sjc(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.0, 1.06, ease(u)))
    grad(cr, -300, HH+300, '#141A38', '#28345C'); glow(cr, 540, 800, 800, (.5, .7, 1), .35)
    n = 134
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
    rowf = clamp(u*4.4-.2, 0, 3.0)
    if u < .8: camera(cr, 540, mix(470, 1000, rowf/3.0), 1.3, 540, 860)
    else: camera(cr, 540, 860, mix(1.3, 1.0, ease((u-.8)/.12)))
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
    z = mix(1.5, 2.15, pop(u*2.5))
    camera(cr, 540+math.sin(t*60)*6*max(0, 1-u*3), 985, z)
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
    camera(cr, 540, 960, mix(1.0, 1.08, u))
    room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1250)
    glow(cr, 540, 500, 700, (.5, .65, 1), .25)
    lit(cr, lambda c: columns(c, 1, ease(u/.5), 1190, 5.6))
    ell(cr, 760, 270, 76, 76); fs(cr, H('#3A8AD0'), 8)
    for dx, dy, r in ((-24, -20, 28), (26, 8, 34), (-10, 36, 18)): ell(cr, 760+dx, 270+dy, r, r*.7); fs(cr, H('#4AA860'), 0, stroke=False)
    gold_bar(cr, 320, 270, 210)

def s_gap(cr, t, u, talk):
    ST['light'] = ((.1, -1.), (1., .45, .4))
    if u < .26:    # reaction insert first
        camera(cr, 540, 960, mix(1.0, 1.1, u/.26))
        room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1400)
        columns(cr, 1, 1, 1000, 4.6); soften(12, .7)
        QUAN.draw(cr, 540, 1800, 260, eyes='shock', mouth_='o', brow=(.65, -.45), hands=[(-.9, -.2), (.9, -.2)], sweat_=1)
        return
    camera(cr, 540, 960, mix(1.0, 1.05, (u-.26)/.74))
    room(cr, '#141A38', '#2E3C68', '#2A2438', '#181420', 1400)
    glow(cr, 540, 420, 620, (1, .3, .3), .22)
    lit(cr, lambda c: columns(c, 1, 1, 1000, 4.6))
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
    ST['light'] = ((-.7, -.7), (.85, .75, 1.))
    if u < .34: camera(cr, 540, 780, mix(1.04, 1.08, u/.34))
    else: camera(cr, 540, 960, mix(1.0, 1.06, (u-.34)/.66))
    room(cr, '#2A2448', '#4A3E72', '#3A2C40', '#221A28', 1250)
    tip = ease((u-.45)/.25)
    def side(label, col):
        def f(cr, x, y):
            gold_bar(cr, x, y+6, 230)
            if u > .45: tag(cr, x, y+180, label, col)
        return f
    soften(4); glow(cr, 540, 700, 620, (1, .85, .5), .2)
    lit(cr, lambda c: scale_(c, -.16*tip, side('134 triệu', '#C8202C'), side('≈ 116 triệu', '#2F6AA8')))
    if u < .5:
        text(cr, 'cùng kim loại · cùng 999,9', 540, 330, 46, '#FFE9A8')
    else:
        text(cr, 'VÌ SAO CHÊNH?', 540, 330, 74, '#FFE9A8')
    look = math.sin(t*3.2)
    QUAN.draw(cr, 540, 1560, 135, eyes='open', mouth_='flat', brow=(.5, .35), turn=look*.8, look=(look, -.8), hands=[(-.55, .95), (.12, -.05)])

def s_who(cr, t, u, talk):
    camera(cr, 540, 960, mix(1.0, 1.08, ease(u)))
    ST['light'] = ((.9, -.3), (1., .75, .3))
    room(cr, '#120E22', '#2A2040', '#1A1420', '#0E0A12', 1300)
    glow(cr, 960, 420, 560, (1, .7, .25), .30)
    lit(cr, lambda c: columns(c, 1, 1, 1100, 4.6))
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
    ST['light'] = ((0, -1.), (1., .5, .45))
    if u < .72: camera(cr, 540, 960, mix(1.0, 1.06, u/.72))
    else: camera(cr, 540, 940, mix(1.3, 1.42, (u-.72)/.28))
    room(cr, '#3A1C30', '#6A3448', '#3A2430', '#22141C', 1330)
    drop = ease((u-.3)/.45); price = int(round(mix(134, 116, drop)))
    y = mix(380, 560, drop)
    line(cr, [(110, 380), (970, 380)], '#FFD97A', 6, .5); text(cr, 'giá lúc mua: 134', 340, 360, 34, '#FFE9A8')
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


HIT = {s_sjc: .25, s_world: .3}
rng = np.random.default_rng(5)
DUST = rng.random((46, 4))

def frame(t):
    n = max(k for k, (a, _) in enumerate(CUTS) if a <= t or k == 0)
    a, fn = CUTS[n]; b = CUTS[n+1][0] if n+1 < len(CUTS) else T1
    i = next((i for i in range(1, LAST+1) if tl[i]['start'] <= t < tl[i]['end']), 1 if t < tl[1]['start'] else LAST)
    talk = tl[i]['start'] <= t < tl[i]['speech_end']
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); cr = cairo.Context(sf)
    ST.update(t=t, sf=sf, light=((-.8, -.6), (1., .86, .6)), hit=a+HIT.get(fn, -9)*(b-a))
    fn(cr, t, clamp((t-a)/(b-a)), talk)
    arr = pixels(sf)[..., [2, 1, 0]].astype(np.float32)/255
    tc = t-a
    if n and tc < .22:      # every cut lands with a small push; phone shots whip sideways
        k = 1-ease(tc/.22); z = 1+.09*k
        arr = cv2.warpAffine(arr, np.float32([[z, 0, 540*(1-z)], [0, z, 960*(1-z)]]), (W, HH), borderMode=cv2.BORDER_REFLECT)
        if fn in (s_sjc, s_calc, s_world_value, s_who): arr = cv2.blur(arr, (max(1, int(110*k)), 1))
    small = cv2.resize(arr, (270, 480), interpolation=cv2.INTER_AREA)
    bl = cv2.GaussianBlur(np.clip((small-.72)/.28, 0, 1), (0, 0), 9)
    arr = 1-(1-arr)*(1-cv2.resize(bl, (W, HH))*.30)
    lum = arr.mean(-1, keepdims=True); arr = lum+(arr-lum)*1.10
    arr = np.clip(arr, 0, 1); arr = arr*.6+arr*arr*(3-2*arr)*.4
    d = np.zeros((480, 270), np.float32)
    for x, y, r, v in DUST:
        cv2.circle(d, (int((x*270+math.sin(t*.6+v*9)*8) % 270), int((y*480-t*(4+v*9)) % 480)), 1+int(r*2), .25+.45*v, -1)
    arr = arr+cv2.resize(cv2.GaussianBlur(d, (0, 0), .9), (W, HH))[..., None]*.22
    img = Image.fromarray((np.clip(arr*VIG, 0, 1)*255).astype(np.uint8))
    subtitle(img, i, t)
    return img


# ---------------------------------------------------------------- sound design (synthesised)
def soundtrack(path):
    w = wave.open(str(BUILD/'voice.wav')); sr = w.getframerate(); ch = w.getnchannels()
    v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    v = v.reshape(-1, ch).mean(1)[int(T0*sr):int(T1*sr)]
    fx = np.zeros(len(v), np.float32); rs = np.random.default_rng(9)
    def add(at, sig, g):
        i = int((at-T0)*sr)
        if 0 <= i < len(fx): m = min(len(sig), len(fx)-i); fx[i:i+m] += sig[:m]*g
    def tt(d): return np.arange(int(d*sr))/sr
    def tone(f, d, dec): x = tt(d); return np.sin(2*np.pi*f*x)*np.exp(-x*dec)*np.minimum(1, x*400)
    def noise(d, lo, hi):
        x = rs.standard_normal(int(d*sr)); f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1/sr); f[(fr < lo) | (fr > hi)] = 0
        y = np.fft.irfft(f, len(x)); return (y/(np.abs(y).max()+1e-9)).astype(np.float32)
    def whoosh(at): x = noise(.32, 300, 3500); add(at-.14, x*np.sin(np.linspace(0, np.pi, len(x)))**2, .16)
    def click(at, g=.12): x = noise(.035, 1800, 7000); add(at, x*np.exp(-tt(.035)*130), g)
    def pop_(at, f=520): x = tt(.12); add(at, np.sin(2*np.pi*(f+900*x)*x)*np.exp(-x*32), .22)
    def ding(at, f=1320): add(at, tone(f, .9, 5)+.5*tone(f*1.5, .9, 7), .13)
    def thump(at, g=.5): add(at, tone(62, .5, 9)+.4*tone(95, .5, 14), g)
    cut = {fn: (c, (CUTS[k+1][0] if k+1 < len(CUTS) else T1)) for k, (c, fn) in enumerate(CUTS)}
    at = lambda fn, u: cut[fn][0]+(cut[fn][1]-cut[fn][0])*u
    for c, fn in CUTS[1:]: whoosh(c)
    for k in range(34): click(at(s_office, .02)+k*.135+rs.uniform(-.03, .03), .09)
    ding(at(s_card, .2), 1568); ding(at(s_card, .32), 2093)
    for k in range(5): thump(at(s_mom, .03+k*.06), .12)
    pop_(at(s_mom, .28)); ding(at(s_mom, .4), 1760)
    ding(at(s_night, .03), 1175)
    pop_(at(s_sjc, .25), 700); click(at(s_world, .14), .2); whoosh(at(s_world, .22)); pop_(at(s_world, .33), 700)
    for k in range(4):
        x = noise(.55, 2500, 7500); add(at(s_calc, k/4.4+.01), x*(.5+.5*np.sin(tt(.55)*60))*np.hanning(len(x)), .055)
    thump(at(s_freeze, .02), .8); add(at(s_freeze, .02), tone(1900, 1.2, 3), .05); thump(at(s_freeze, .45), .35); thump(at(s_freeze, .7), .3)
    for k in range(10): click(at(s_world_value, .03+k*.045), .1)
    thump(at(s_gap, .01), .5); pop_(at(s_gap, .34), 440); ding(at(s_gap, .5), 880)
    thump(at(s_same, .52), .35); pop_(at(s_same, .46)); pop_(at(s_same, .5), 420)
    for k in range(6): ding(at(s_who, .15+k*.13), 1760+rs.uniform(-120, 260))
    x = tt(1.6); add(at(s_vanish, .3), np.sin(2*np.pi*(520*x-110*x*x))*np.hanning(len(x)), .09)
    thump(at(s_vanish, .72), .6)
    # soft pad bed: two slow chords per 8 s
    mus = np.zeros(len(v), np.float32)
    for k in range(int(len(v)/sr/4)+1):
        chord = ((220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7))[k % 4]
        x = tt(4.6); env = np.minimum(1, x/1.2)*np.minimum(1, (4.6-x)/1.2)
        sig = sum(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x+1) for f in chord)*env/4
        i = int(k*4*sr); m = max(0, min(len(sig), len(mus)-i)); mus[i:i+m] += sig[:m]
    mix_ = v+fx*.8+mus*.035
    mix_ = mix_/max(1., np.abs(mix_).max()/.97)
    o = wave.open(str(path), 'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((mix_*32767).astype(np.int16).tobytes()); o.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    out = BUILD/'demo'; out.mkdir(parents=True, exist_ok=True)
    if mode == 'stills':
        us = [float(x) for x in sys.argv[2:]] or [.2, .85]
        ims = [frame(a+((CUTS[k+1][0] if k+1 < len(CUTS) else T1)-a)*u) for u in us for k, (a, _) in enumerate(CUTS)]
        sheet = Image.new('RGB', (270*len(CUTS), 480*len(us)))
        for k, im in enumerate(ims): sheet.paste(im.resize((270, 480)), ((k % len(CUTS))*270, (k//len(CUTS))*480))
        sheet.save(out/'sheet2.png')
    else:
        FPS = 15; n = int((T1-T0)*FPS)
        mp4 = ROOT/'output'/'ep33'/'demo_ke_chuyen_v2.mp4'
        soundtrack(out/'mix.wav')
        ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                               '-i', str(out/'mix.wav'), '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(mp4)], stdin=subprocess.PIPE)
        for k in range(n):
            ff.stdin.write(frame(T0+k/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print(mp4, n)
