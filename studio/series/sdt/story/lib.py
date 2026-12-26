"""Sets, cast, poses and props shared by all storyboard episodes."""
import math, cairo
from engine import W, HH, clamp, ease, pop, mix, lit, soften
import rig2
from rig2 import H, shade, blob, figure, hand, QUAN, ME

TAU = math.pi*2
INK = '#2B1A1F'


def col(cr, c, a=1.):
    cr.set_source_rgba(*(H(c) if isinstance(c, str) else c), a)

def box(cr, x, y, w, h, c, r=18, lw=6, a=1.):
    r = max(0, min(r, w/2, h/2))
    cr.new_sub_path()
    if r:
        cr.arc(x+w-r, y+r, r, -math.pi/2, 0); cr.arc(x+w-r, y+h-r, r, 0, math.pi/2); cr.arc(x+r, y+h-r, r, math.pi/2, math.pi); cr.arc(x+r, y+r, r, math.pi, 1.5*math.pi); cr.close_path()
    else: cr.rectangle(x, y, w, h)
    col(cr, c, a)
    if lw: cr.fill_preserve(); col(cr, INK); cr.set_line_width(lw); cr.stroke()
    else: cr.fill()

def ell(cr, x, y, rx, ry, c, lw=6, a=1.):
    cr.save(); cr.translate(x, y); cr.scale(max(.1, rx), max(.1, ry)); cr.new_sub_path(); cr.arc(0, 0, 1, 0, TAU); cr.restore()
    col(cr, c, a)
    if lw: cr.fill_preserve(); col(cr, INK); cr.set_line_width(lw); cr.stroke()
    else: cr.fill()

def poly(cr, pts, c, lw=6, a=1.):
    cr.new_sub_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); col(cr, c, a); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if lw: cr.fill_preserve(); col(cr, INK); cr.set_line_width(lw); cr.stroke()
    else: cr.fill()

def line(cr, pts, c, lw, a=1., dash=None):
    cr.new_sub_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    col(cr, c, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash: cr.set_dash(dash)
    cr.stroke(); cr.set_dash([])

def text(cr, s, x, y, size, c='#FFFFFF', anchor=.5, font='Arial', maxw=None, a=1.):
    cr.select_font_face(font, 0, 1); cr.set_font_size(size); ex = cr.text_extents(s)
    if maxw and ex.x_advance > maxw: cr.set_font_size(size*maxw/ex.x_advance); ex = cr.text_extents(s)
    cr.move_to(x-ex.x_advance*anchor, y); col(cr, c, a); cr.show_text(s)

def grad(cr, y0, y1, c0, c1, x0=-600, w=W+1200):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H(c0)); g.add_color_stop_rgb(1, *H(c1))
    cr.rectangle(x0, y0, w, y1-y0); cr.set_source(g); cr.fill()

def glow(cr, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    cr.set_source(g); cr.new_sub_path(); cr.arc(x, y, r, 0, TAU); cr.fill()

def scaled(cr, x, y, k, draw):
    if k <= .01: return
    cr.save(); cr.translate(x, y); cr.scale(k, k); cr.translate(-x, -y); draw(cr); cr.restore()


# ================================================================ cast
def person(base, **kw):
    d = dict(base); d.update({k: (H(v) if isinstance(v, str) and v.startswith('#') else v) for k, v in kw.items()}); return d

_SHORT = dict(style='tee', glasses=False, sleeve_end=None, parting=False)
LAN = person(ME, top='#8A4668', bottom='#3A3244', hair='#6E6670', brow='#554C52')            # bà Lan, 60
DAUGHTER = person(ME, top='#F08C7A', bottom='#4A4A6A', hair='#2E2028', skin='#F6CBA4', bun=False, wrinkle=False, blush=True, long=True, style='tee',
                  brow='#2E2028', locks=((30, 62, 1.04), (-26, -56, 1.04)))
WOMAN = person(DAUGHTER, top='#4FA39A', hair='#3A2420', long=False, bun=True)
MAN = person(QUAN, top='#5B8C5A', bottom='#3A3440', **_SHORT)
SON = person(QUAN, top='#D98A3D', hair='#1E181C', **_SHORT)
CLERK = person(QUAN, top='#F2EEE4', bottom='#2E2A38', glasses=False, tie=False, sleeve_end=None)
EXPERT = person(QUAN, top='#4A5578', hair='#4A444C')
BOSS = person(QUAN, top='#3E3A4A', hair='#8A8490', glasses=False)
OLDMAN = person(QUAN, top='#8C7A5C', bottom='#40383A', hair='#B4AEB4', wrinkle=True, **_SHORT)
OFFICIAL = person(QUAN, top='#2F3A5A', hair='#2A2228', glasses=True)


def HANG(): return (None, None)

POSE = dict(
    hang=(None, None),
    hold=((-.42, .55, 'grip', -40), (.42, .55, 'grip', -140)),            # something in front of the belly
    hold_hi=((-.5, .2, 'grip', -35), (.5, .2, 'grip', -145)),
    carry=((-.86, .5, 'grip', -12), (.86, .5, 'grip', -168)),             # wide object
    point_l=((-1.3, -.35, 'point', -165), None),
    point_r=(None, (1.3, -.35, 'point', -15)),
    point_up=(None, (.95, -.55, 'point', -85)),
    think=((.3, .52, 'fist', -5), (.28, -.2, 'pinch', -115)),
    shock=((-.95, -.45, 'open', -105), (.95, -.45, 'open', -75)),
    shrug=((-1.15, .3, 'open', 200), (1.15, .3, 'open', -20)),
    cheer=((-1.05, -1.15, 'fist', -100), (1.05, -1.15, 'fist', -80)),
    explain=(None, (1.0, .15, 'open', -25)),
    present=((-1.1, .1, 'open', 195), (1.1, .1, 'open', -15)),
    heart=((-.1, .3, 'open', -15), None),
    give=(None, (1.3, .25, 'grip', -10)),
    take=((-1.3, .25, 'grip', 190), None),
    stop=(None, (.9, -.35, 'open', -88)),
    cross=((.5, .4, 'fist', 5), (-.5, .5, 'fist', 175)),
    chest=((-.2, .55, 'fist', 10), (.2, .55, 'fist', 170)),
    phone=((-.3, .45, 'grip', -55), (.3, .45, 'grip', -125)),
    wave=(None, (1.0, -1.0, 'open', -80)),
    cheek=((-.55, -.55, 'open', -75), (.55, -.55, 'open', -105)),
)

FACE = dict(
    calm=dict(mouth='smile'),
    happy=dict(eyes='happy', mouth='grin', blush=True),
    glad=dict(mouth='grin', brow=(.3, -.1)),
    sad=dict(mouth='frown', brow=(.2, -.5)),
    worry=dict(mouth='wavy', brow=(.55, -.5), sweat=1),
    shock=dict(eyes='wide', mouth='gasp', brow=(.75, -.4), sweat=1),
    wow=dict(eyes='wide', mouth='o', brow=(.6, -.2)),
    think=dict(mouth='flat', brow=(.45, .3), look=(.6, -.7)),
    flat=dict(mouth='flat'),
    serious=dict(mouth='flat', brow=(-.1, .35)),
    doubt=dict(eyes='half', mouth='flat', brow=(.3, .35)),
    closed=dict(eyes='closed', mouth='smile'),
)


def act(s, who, x, fy, R, face='calm', pose='hang', yaw=0., legs='stand', say=False, prop=None, tilt=0., look=None, gest=1., seed=0., walk=None, shadow=True, **kw):
    """an acting figure: blinks, breathes, talks when say=True and the narrator is speaking.
    pose = name or ((left),(right)); gest 0..1 raises the arms from hanging; walk=(x_from, a, b) walks in between shot fractions."""
    t = s.t+seed
    e = dict(FACE[face] if isinstance(face, str) else face)
    if e.get('eyes', 'open') == 'open' and t % 3.1 < .13: e['eyes'] = 'closed'
    if look: e['look'] = look
    if say and s.talk: e['mouth'] = ('open', 'talk', 'smile', 'talk')[int(t*9) % 4]
    arms = POSE[pose] if isinstance(pose, str) else pose
    g = clamp(gest)
    arms = tuple(None if a is None else (a[0], a[1]+math.sin(t*3.1)*.03, a[2], a[3] if len(a) > 3 else 0, g) for a in arms)
    if walk:
        x0, a, b = walk; k = clamp((s.u-a)/max(1e-6, b-a))
        if k < 1: legs = 'walk'; yaw = 75 if x > x0 else -75
        x = mix(x0, x, k)
    fy2 = fy+math.sin(t*2.3)*R*.014
    lit(s, lambda cr: figure(cr, x, fy2, R, who, yaw=yaw, expr=e, arms=arms, legs=legs, phase=t*1.7, prop=prop, tilt=tilt+math.sin(t*1.6)*.022), shadow=.36 if shadow else 0)


def chest(fy, R, legs='stand'): return fy-R*((.86 if legs == 'sit' else 1.62)+1.28)+R*.45
def headxy(x, fy, R, legs='stand'): return x, fy-R*((.86 if legs == 'sit' else 1.62)+1.28+1.02)


# ================================================================ sets
def floor(cr, fy, c0, c1, boards=True):
    grad(cr, fy, HH+400, c0, c1); line(cr, [(-400, fy), (W+400, fy)], '#2A1C18', 8)
    if boards:
        for k in range(-3, 14): line(cr, [(540+(k-5)*90, fy), (540+(k-5)*230, HH+300)], '#2A1C18', 3, .25)

def window(cr, x, y, w, h, night=False):
    box(cr, x, y, w, h, '#1E2A58' if night else '#F6C884', 10, 9)
    for k, bh in enumerate((.3, .45, .26, .38)):
        bx = x+8+k*(w-16)/4; box(cr, bx, y+h*(1-bh), (w-16)/4-6, h*bh-8, '#2A2440' if night else '#B8785A', 4, 0)
        if night:
            for j in range(3): box(cr, bx+14, y+h*(1-bh)+18+j*34, 16, 18, '#FFD46A', 2, 0)
    if night: ell(cr, x+w*.72, y+h*.22, 30, 30, '#FFF0C0', 0)
    line(cr, [(x+w/2, y), (x+w/2, y+h)], '#3A2418', 9); line(cr, [(x, y+h/2), (x+w, y+h/2)], '#3A2418', 9)

def wardrobe(cr, x, y, w=420, h=900, open_=0.):
    box(cr, x, y, w, h, '#7A4428', 16, 9)
    if open_ <= .02:
        line(cr, [(x+w/2, y+12), (x+w/2, y+h-12)], '#2A160C', 7)
        for k in (-1, 1): ell(cr, x+w/2+k*30, y+h/2, 12, 28, '#F4C24A', 5)
        for k in (0, 1): box(cr, x+24+k*(w/2), y+40, w/2-48, h-80, '#8A5234', 12, 4)
    else:
        box(cr, x+22, y+22, w-44, h-44, '#4A2414', 8, 5)
        for j in (.34, .62): box(cr, x+22, y+h*j, w-44, 22, '#8A5234', 4, 5)
        for k in (-1, 1):
            d = w/2*(1-open_*.8); xx = x if k < 0 else x+w-d
            box(cr, xx-(0 if k < 0 else 0), y, d, h, '#8A5234', 10, 8)

def shelf(cr, x, y, w, seed=0):
    box(cr, x, y, w, 24, '#6A4328', 5, 5)
    n = int(w//62)
    for k in range(n): box(cr, x+14+k*60, y-130+((k+seed) % 3)*18, 48, 130-((k+seed) % 3)*18, ('#B8433A', '#2F6AA8', '#C8922A', '#3F8A5A')[(k+seed) % 4], 6, 5)

def clock(cr, x, y, r, hh=10, mm=10):
    ell(cr, x, y, r, r, '#F8F4EA', 9)
    for ang, l in ((hh/12*TAU, .5), (mm/60*TAU, .75)): line(cr, [(x, y), (x+math.sin(ang)*r*l, y-math.cos(ang)*r*l)], '#1A1210', 8)

def plant(cr, x, y, k=1.):
    for j in range(5):
        a = -math.pi/2+(j-2)*.42
        cr.save(); cr.translate(x, y-90*k); cr.rotate(a); ell(cr, 90*k, 0, 100*k, 30*k, '#3F7A4A' if j % 2 else '#4F9458', 5); cr.restore()
    poly(cr, [(x-55*k, y-100*k), (x+55*k, y-100*k), (x+40*k, y), (x-40*k, y)], '#B8673E', 7)

def lamp(cr, x, y, k=1.):
    line(cr, [(x, y), (x, y-260*k)], '#3A2A24', 16*k); poly(cr, [(x-90*k, y-250*k), (x+90*k, y-250*k), (x+55*k, y-360*k), (x-55*k, y-360*k)], '#F6C45A', 7); glow(cr, x, y-260*k, 330*k, (1, .85, .5), .3)

def altar(cr, x, y):
    box(cr, x-170, y, 340, 40, '#8A2A20', 6, 6); box(cr, x-120, y-170, 240, 170, '#A8382A', 8, 7); box(cr, x-90, y-140, 180, 110, '#F4D890', 4, 5)
    for k in (-1, 1): line(cr, [(x+k*140, y), (x+k*140, y-90)], '#E8C870', 10); ell(cr, x+k*140, y-105, 9, 16, '#FF9A3A', 3)


ROOMS = dict(
    home=('#B06A3A', '#EBB878', '#9A6A44', '#66442C'),
    bedroom=('#4E7A86', '#A8C4BE', '#8A6A4A', '#5A4230'),
    office=('#3A5A72', '#7A9AA8', '#8A6A4A', '#5A4230'),
    night=('#141A38', '#2E3C68', '#2A2438', '#181420'),
    stage=('#141A38', '#38467A', '#2A2438', '#181420'),
    plum=('#2A2448', '#584A84', '#3A2C40', '#221A28'),
    wine=('#3A1C30', '#7A3C52', '#3A2430', '#22141C'),
    green=('#1E4A44', '#4E8A72', '#5A4A34', '#362C20'),
    past=('#6A5434', '#B89A68', '#6A5232', '#42321E'),
    bank=('#5A6A88', '#B8C4D4', '#8A8490', '#5A5662'),
    shop=('#8A2A24', '#D0603C', '#6A4430', '#3E281C'),
)

def room(s, kind, fy=1360, light=None):
    cr = s.cr; a, b, c, d = ROOMS[kind]
    grad(cr, -500, fy, a, b); floor(cr, fy, c, d)
    if light: s.light = light
    elif kind in ('night', 'stage', 'plum'): s.light = ((-.3, -.9), (.6, .78, 1.))
    elif kind == 'wine': s.light = ((0, -1.), (1., .55, .45))

def stage(s, kind='stage', fy=1360, spot=(540, 650), rgb=(.55, .7, 1.)):
    """clean backdrop for objects and numbers"""
    room(s, kind, fy); glow(s.cr, spot[0], spot[1], 700, rgb, .28)

def home(s, open_wardrobe=None, fy=1360, night=False, blur=True):
    room(s, 'night' if night else 'home', fy); cr = s.cr
    window(cr, 70, 330, 330, 400, night)
    if open_wardrobe is not None: wardrobe(cr, 620, fy-940, 420, 940, open_wardrobe)
    else: shelf(cr, 640, 640, 380); altar(cr, 830, 980)
    if blur: soften(s, 4)

def office(s, fy=1360, blur=True):
    room(s, 'office', fy); cr = s.cr
    window(cr, 90, 270, 380, 440); clock(cr, 830, 350, 90); shelf(cr, 640, 640, 380, 1)
    if blur: soften(s, 4)

def goldshop(s, fy=1360, blur=True, counter=False, sign='TIỆM VÀNG'):
    room(s, 'shop', fy); cr = s.cr
    box(cr, 170, 210, 740, 150, '#A81E24', 26, 9); text(cr, sign, 540, 318, 90, '#FFD97A', maxw=680)
    for j in (520, 720):
        box(cr, 80, j, 920, 22, '#C8922A', 4, 5)
        for k in range(7):
            x = 150+k*130
            if k % 2: ring(cr, x, j-34, 34)
            else: gold_bar(cr, x, j-34, 90, '')
    if blur: soften(s, 4)
    if counter: glass_counter(cr, fy-240)

def glass_counter(cr, y):
    box(cr, -40, y, W+80, 60, '#E8D8B0', 10, 7); box(cr, -20, y+58, W+40, 230, '#7A2A22', 8, 7)
    box(cr, 40, y+82, W-80, 180, '#BFE0EA', 10, 6, .55)
    for k in range(6): ring(cr, 140+k*160, y+190, 38)

def bank(s, fy=1360, blur=True, sign='NGÂN HÀNG'):
    room(s, 'bank', fy); cr = s.cr
    poly(cr, [(60, 380), (540, 190), (1020, 380)], '#D8D4E0', 9); box(cr, 80, 380, 920, 70, '#E8E4EE', 6, 7)
    text(cr, sign, 540, 432, 52, '#2A2A48', maxw=860)
    for k in range(5): box(cr, 130+k*200, 450, 76, fy-500, '#D8D4E0', 16, 7)
    box(cr, 60, fy-60, 960, 60, '#C8C4D0', 6, 7)
    if blur: soften(s, 3)

def street(s, fy=1360, blur=True, night=False):
    cr = s.cr
    grad(cr, -500, fy, '#141A38' if night else '#7ABCE0', '#3A3A68' if night else '#F2DCB0'); floor(cr, fy, '#8A8078', '#57504C', False)
    if night: s.light = ((-.4, -.8), (.6, .75, 1.))
    for k, (x, h, c) in enumerate(((-60, 700, '#D8884A'), (250, 860, '#6AA0A8'), (570, 620, '#C86A5A'), (850, 780, '#E0B060'))):
        box(cr, x, fy-h, 290, h, c, 6, 7)
        for j in range(int((h-330)//150)):
            for m in (0, 1): box(cr, x+40+m*125, fy-h+40+j*150, 85, 100, '#FFD46A' if night else '#FFF4DC', 8, 6)
        poly(cr, [(x-10, fy-290), (x+300, fy-290), (x+270, fy-230), (x+20, fy-230)], '#B81E2C', 6)
        box(cr, x+60, fy-220, 170, 220, '#4A2A20', 8, 6)
        if k == 2: box(cr, x+25, fy-390, 240, 80, '#A81E24', 10, 6); text(cr, 'TIỆM VÀNG', x+145, fy-336, 36, '#FFD97A')
    if blur: soften(s, 4)

def countryside(s, fy=1360, blur=True, night=False):
    cr = s.cr
    grad(cr, -500, fy, '#6AB0DC', '#F4E4B8')
    for x, y, rx, ry, c in ((200, fy, 620, 330, '#8AB86A'), (900, fy, 700, 420, '#6FA258')): ell(cr, x, y, rx, ry, c, 7)
    box(cr, 90, fy-430, 340, 300, '#F4E0B8', 6, 8); poly(cr, [(50, fy-420), (260, fy-600), (470, fy-420)], '#B8503A', 8); box(cr, 220, fy-300, 90, 170, '#6A3A24', 6, 6)
    floor(cr, fy, '#B08A5A', '#7A5A38', False)
    if blur: soften(s, 3.5)

def past_market(s, fy=1360, blur=True):
    room(s, 'past', fy, ((-.7, -.6), (1., .8, .5))); cr = s.cr
    for k, x in enumerate((40, 380, 720)):
        poly(cr, [(x-20, 520), (x+340, 520), (x+310, 420), (x+10, 420)], ('#8A5A3A', '#7A6A3A', '#6A5A4A')[k], 7)
        for m in (0, 1): line(cr, [(x+20+m*280, 520), (x+20+m*280, fy)], '#4A3222', 14)
        box(cr, x+20, 820, 280, 40, '#9A7A50', 4, 6)
        for m in range(4): ell(cr, x+60+m*66, 795, 36, 30, ('#C8A060', '#B88A50', '#D0B070')[m % 3], 5)
    if blur: soften(s, 4)

def classroom(s, fy=1360):
    room(s, 'green', fy); cr = s.cr
    box(cr, 70, 230, 940, 660, '#24443A', 14, 14)

def desk(cr, y, c='#7A4A2A'):
    box(cr, -60, y, W+120, 64, c, 8, 7); box(cr, -40, y+60, W+80, 800, '#5A3420', 0, 7)
    for k in range(5): line(cr, [(-40, y+170+k*110), (W+40, y+160+k*110)], '#2A160C', 3, .35)


# ================================================================ props and data
def gold_bar(cr, x, y, w, label='999,9'):
    h = w*.42
    poly(cr, [(x-w/2, y+h/2), (x-w*.36, y-h/2), (x+w*.36, y-h/2), (x+w/2, y+h/2)], '#F4BE2C', max(3, w*.025))
    poly(cr, [(x-w*.36, y-h/2), (x+w*.36, y-h/2), (x+w*.29, y-h*.18), (x-w*.29, y-h*.18)], '#FFE27A', 3)
    if label: text(cr, label, x, y+h*.3, w*.15, '#8A5A08')

def ring(cr, x, y, r):
    for c, lw in ((INK, r*.42), ('#F4BE2C', r*.28)):
        cr.save(); cr.translate(x, y); cr.scale(1, .82); cr.new_sub_path(); cr.arc(0, 0, r, 0, TAU); cr.restore(); col(cr, c); cr.set_line_width(lw); cr.stroke()
    cr.new_sub_path(); cr.arc(x, y, r*.96, 3.6, 4.4); col(cr, '#FFF2B0'); cr.set_line_width(r*.1); cr.stroke()

def necklace(cr, x, y, w, drop=None):
    drop = drop or w*.55
    for k in range(17):
        u = k/16; px = x-w/2+w*u; py = y+math.sin(u*math.pi)*drop
        ell(cr, px, py, w*.035, w*.035, '#F4BE2C', 3)
    ell(cr, x, y+drop+w*.07, w*.06, w*.075, '#FFD86A', 4)

def coin(cr, x, y, r, label='', c='#FFCE3C'):
    ell(cr, x, y, r, r, c, max(3, r*.12)); ell(cr, x, y, r*.72, r*.72, c, max(2, r*.06))
    if label: text(cr, label, x, y+r*.34, r*.95, '#8A5A08', maxw=r*1.3)

def note(cr, x, y, w, c='#7FBF8A', label='', rot=0.):
    cr.save(); cr.translate(x, y); cr.rotate(rot); h = w*.46
    box(cr, -w/2, -h/2, w, h, c, 8, 4); box(cr, -w/2+12, -h/2+10, w-24, h-20, c, 6, 3); ell(cr, 0, 0, h*.28, h*.28, '#F4F0DC', 3)
    if label: text(cr, label, 0, h*.12, h*.34, '#1A3A28', maxw=w*.7)
    cr.restore()

def notes_stack(cr, x, y, n, w=200, c='#7FBF8A'):
    for k in range(n): box(cr, x-w/2+((k*17) % 9)-4, y-(k+1)*24, w, 24, c, 5, 4)

def cloth(cr, x, y, w, open_=1.):
    poly(cr, [(x-w/2, y), (x-w*.34, y-w*.16), (x+w*.34, y-w*.16), (x+w/2, y), (x+w*.34, y+w*.16), (x-w*.34, y+w*.16)], '#C8A878', 6)
    line(cr, [(x-w*.3, y-w*.1), (x+w*.2, y+w*.1)], '#A88858', 5)

def jewel_box(cr, x, y, w, open_=1., items=True):
    """a small lacquer box; open_ 0..1 lifts the lid"""
    h = w*.42; lid = open_
    if lid > .05:
        poly(cr, [(x-w/2, y-h/2), (x+w/2, y-h/2), (x+w/2-w*.06, y-h/2-w*.44*lid), (x-w/2+w*.06, y-h/2-w*.44*lid)], '#8A2A24', 7)
        poly(cr, [(x-w*.4, y-h/2-10), (x+w*.4, y-h/2-10), (x+w*.36, y-h/2-w*.37*lid), (x-w*.36, y-h/2-w*.37*lid)], '#E8B4A0', 4)
    box(cr, x-w/2, y-h/2, w, h, '#A8342C', 14, 7)
    line(cr, [(x-w/2+14, y-h/2+18), (x+w/2-14, y-h/2+18)], '#F4C24A', 6)
    ell(cr, x, y+8, w*.05, w*.05, '#F4C24A', 4)
    if items and lid > .5:
        for k in (-1, 0, 1): ring(cr, x+k*w*.2, y-h/2-16, w*.08)
        necklace(cr, x-w*.24, y-h/2-30, w*.24, w*.1); gold_bar(cr, x+w*.3, y-h/2-24, w*.24, '')
    if lid <= .05: box(cr, x-w/2-6, y-h/2-30, w+12, 40, '#8A2A24', 12, 7)

def scarves(cr, x, y, w=330, n=4):
    for k in range(n):
        c = ('#5A7AB8', '#B85A6A', '#6A9A6A', '#C8A050', '#8A6AA8')[k % 5]
        box(cr, x-w/2+((k*31) % 24)-12, y-(k+1)*46, w, 50, c, 22, 6)
        for m in range(8): line(cr, [(x-w/2+30+m*36, y-(k+1)*46+10), (x-w/2+44+m*36, y-(k+1)*46+40)], '#FFFFFF', 4, .35)

def phone(cr, x, y, w, h, screen):
    box(cr, x-w/2, y-h/2, w, h, '#17141C', w*.14, max(4, w*.03))
    cr.save(); cr.rectangle(x-w*.43, y-h*.445, w*.86, h*.89); cr.clip(); col(cr, '#F4F8FF'); cr.paint(); screen(cr, x-w*.43, y-h*.445, w*.86, h*.89); cr.restore()

def phone_back(cr, x, y, w, h):
    box(cr, x-w/2, y-h/2, w, h, '#232030', w*.16, 6); ell(cr, x-w*.24, y-h*.34, w*.1, w*.1, '#5A6478', 4)

def big_hand(cr, wrist, ang, skin, kind, flip, part='all', k=2.):
    cr.save(); cr.translate(*wrist); cr.scale(k, k); hand(cr, (0, 0), ang, 215, skin, kind, flip, part); cr.restore()

def holding(s, draw, x, y, w, h, who=QUAN):
    """the view from the eyes: two large hands holding a flat object centred at (x,y)"""
    skin, top = who['skin'], who['top']
    hands = []
    for side in (-1, 1):
        ang = -math.pi/2-side*.72; wr = (x+side*(w/2+70), y+h*.36); hands.append((wr, ang, -side))
    def under(cr):
        for side, (wr, ang, flip) in zip((-1, 1), hands):
            blob(cr, [(wr, (wr[0]+side*150, wr[1]+620), 74, 112)], top, 8); big_hand(cr, wr, ang, skin, 'grip', flip, 'back')
    lit(s, under, .3); lit(s, draw, .34)
    def over(cr):
        for wr, ang, flip in hands: big_hand(cr, wr, ang, skin, 'grip', flip, 'thumb')
    lit(s, over, .2)

def card(cr, x, y, w, h, c='#FBF7EA', r=22): box(cr, x-w/2, y-h/2, w, h, c, r, 8)

def tag(cr, x, y, s_, c='#C8202C', size=46, sub='', k=1., w=None):
    if k <= .02: return
    def d(cr):
        cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); tw = cr.text_extents(s_).x_advance
        if sub: cr.set_font_size(size*.55); tw = max(tw, cr.text_extents(sub).x_advance)
        ww = w or min(1000, tw+size*1.2); hh = size*(2.45 if sub else 1.7)
        box(cr, x-ww/2, y-size*1.15, ww, hh, c, 24, 7)
        text(cr, s_, x, y+size*(-.0 if sub else .06), size, '#FFFFFF', maxw=ww-30)
        if sub: text(cr, sub, x, y+size*.82, size*.55, '#FFE9A8', maxw=ww-30)
    scaled(cr, x, y, k, d)

def title(cr, s_, y=250, size=66, c='#FFE9A8', k=1.):
    if k <= .02: return
    def d(cr):
        cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); tw = min(980, cr.text_extents(s_).x_advance)
        box(cr, 540-tw/2-30, y-size*1.05, tw+60, size*1.5, '#161228', 30, 0, .78)
        text(cr, s_, 540, y, size, c, maxw=980)
    scaled(cr, 540, y, k, d)

def bubble(cr, x, y, w, h, tail, k=1., think=False):
    if k <= .02: return
    def d(cr):
        if think:
            for j, r in ((1, 30), (2, 19)): ell(cr, mix(x, tail[0], .5+j*.18), mix(y+h/2, tail[1], .1+j*.36), r, r*.85, '#FFFFFF', 6)
        else: poly(cr, [(x-44, y+h/2-12), tail, (x+44, y+h/2-12)], '#FFFFFF', 7)
        box(cr, x-w/2, y-h/2, w, h, '#FFFFFF', 60, 7)
    scaled(cr, x, y, k, d)

def cross_mark(cr, x, y, r, k=1.):
    if k > .02:
        for a, b in ((1, 1), (1, -1)): line(cr, [(x-r*k, y-r*k*b), (x+r*k, y+r*k*b)], INK, r*.42); line(cr, [(x-r*k, y-r*k*b), (x+r*k, y+r*k*b)], '#E8303A', r*.26)

def check_mark(cr, x, y, r, k=1.):
    if k > .02:
        p = [(x-r*k, y), (x-r*.3*k, y+r*.7*k), (x+r*k, y-r*.7*k)]; line(cr, p, INK, r*.42); line(cr, p, '#3FBF5A', r*.26)

def qmark(cr, x, y, size, k=1., c='#FFD97A'):
    if k > .02: scaled(cr, x, y, k, lambda cr: (text(cr, '?', x+5, y+5, size, INK), text(cr, '?', x, y, size, c)))

def arrow(cr, p0, p1, c='#FF6A5A', lw=26, k=1.):
    if k <= .02: return
    q = (mix(p0[0], p1[0], k), mix(p0[1], p1[1], k)); a = math.atan2(p1[1]-p0[1], p1[0]-p0[0]); h = lw*2.2
    base = (q[0]-math.cos(a)*h, q[1]-math.sin(a)*h)
    line(cr, [p0, base], INK, lw+10); line(cr, [p0, base], c, lw)
    poly(cr, [q, (base[0]-math.sin(a)*h*.8, base[1]+math.cos(a)*h*.8), (base[0]+math.sin(a)*h*.8, base[1]-math.cos(a)*h*.8)], c, 6)

def line_chart(cr, x, y, w, h, vals, k=1., c='#FFD97A', lo=None, hi=None, marks=(), panel=True):
    """vals drawn left to right up to fraction k; marks = [(index, label, dy)]"""
    if panel: box(cr, x, y, w, h, '#16183A', 26, 8)
    lo = min(vals) if lo is None else lo; hi = max(vals) if hi is None else hi
    for j in range(1, 4): line(cr, [(x+30, y+h*j/4), (x+w-30, y+h*j/4)], '#FFFFFF', 2, .15)
    pts = [(x+50+i*(w-100)/(len(vals)-1), y+h-70-(v-lo)/max(1e-9, hi-lo)*(h-170)) for i, v in enumerate(vals)]
    f = clamp(k)*(len(pts)-1); n = int(f); vis = pts[:n+1]
    if n < len(pts)-1: a, b = pts[n], pts[n+1]; vis = vis+[(mix(a[0], b[0], f-n), mix(a[1], b[1], f-n))]
    if len(vis) > 1: line(cr, vis, INK, 22); line(cr, vis, c, 13)
    ell(cr, *vis[-1], 17, 17, c, 6)
    for i, label, dy in marks:
        if f >= i-1e-6: ell(cr, *pts[i], 14, 14, '#FFFFFF', 5); tag(cr, clamp(pts[i][0], x+150, x+w-150), pts[i][1]+dy, label, '#C8202C', 36)
    return pts

def bar(cr, x, base, w, h, c, label='', value='', k=1., lab_c='#E8EEFF'):
    hh = h*clamp(k)
    if hh > 6: box(cr, x-w/2, base-hh, w, hh, c, 14, 6); line(cr, [(x-w/2+22, base-hh+18), (x-w/2+22, base-14)], '#FFFFFF', 9, .28)
    if label: text(cr, label, x, base+54, 34, lab_c, maxw=w+90)
    if value and k > .7: text(cr, value, x, base-hh-26, 48, '#FFFFFF', maxw=w+110)

def blocks(cr, x, base, value, c, unit=30, k=5.):
    for j in range(max(1, int(value*k//unit))): box(cr, x-120, base-(j+1)*unit, 240, unit-2, c, 8, 5)

def scale(cr, tilt, left, right, px=540, py=640, arm=340):
    """balance: tilt>0 lowers the right pan. left/right(cr,x,y) draw what sits on each pan."""
    poly(cr, [(px-120, py+620), (px+120, py+620), (px+40, py+560), (px-40, py+560)], '#B8A070', 8); box(cr, px-18, py, 36, 570, '#D8C08A', 8, 7)
    ends = [(px+k*arm*math.cos(tilt), py+k*arm*math.sin(tilt)) for k in (-1, 1)]
    line(cr, ends, '#3A2A18', 34); line(cr, ends, '#D8C08A', 22); ell(cr, px, py, 36, 36, '#FFD97A', 8)
    for (ex, ey), draw in zip(ends, (left, right)):
        for d in (-125, 125): line(cr, [(ex, ey), (ex+d, ey+290)], '#D8C08A', 7)
        box(cr, ex-155, ey+290, 310, 42, '#B8A070', 20, 7); draw(cr, ex, ey+262)

def house(cr, x, y, w, lit_=True, c='#F4E0B8'):
    box(cr, x-w/2, y-w*.6, w, w*.6, c, 6, 7); poly(cr, [(x-w*.62, y-w*.58), (x, y-w*1.02), (x+w*.62, y-w*.58)], '#B8503A', 7)
    box(cr, x-w*.1, y-w*.32, w*.2, w*.32, '#6A3A24', 6, 5)
    for k in (-1, 1): box(cr, x+k*w*.3-w*.09, y-w*.45, w*.18, w*.17, '#FFD46A' if lit_ else '#8AB0C8', 4, 5)

def factory(cr, x, y, w):
    box(cr, x-w/2, y-w*.45, w, w*.45, '#8A90A8', 6, 7)
    poly(cr, [(x-w/2, y-w*.45), (x-w/2, y-w*.68), (x-w*.17, y-w*.45), (x-w*.17, y-w*.68), (x+w*.16, y-w*.45)], '#8A90A8', 7)
    box(cr, x+w*.24, y-w*.92, w*.15, w*.48, '#B8503A', 6, 7)
    for k in range(3): box(cr, x-w*.38+k*w*.28, y-w*.3, w*.16, w*.14, '#FFD46A', 4, 5)

def smoke(cr, x, y, t, k=1.):
    for j in range(4):
        v = (t*.35+j/4) % 1; ell(cr, x+math.sin(v*6+j)*30, y-v*260, (26+v*60)*k, (22+v*46)*k, '#D8D8E0', 0, .7*(1-v))

def safe(cr, x, y, w, open_=0.):
    box(cr, x-w/2, y-w, w, w, '#5A6078', 22, 9)
    if open_ > .05:
        box(cr, x-w*.4, y-w*.9, w*.8, w*.8, '#22243A', 10, 6); line(cr, [(x-w*.4, y-w*.48), (x+w*.4, y-w*.48)], '#4A4E6A', 9)
        for k in range(3): gold_bar(cr, x-w*.2+k*w*.2, y-w*.55, w*.18, '')
        notes_stack(cr, x-w*.1, y-w*.12, 4, w*.34)
    else:
        box(cr, x-w*.4, y-w*.9, w*.8, w*.8, '#767E9A', 14, 7); ell(cr, x, y-w*.5, w*.17, w*.17, '#C8CCD8', 7)
        for k in range(8): a = k*TAU/8; line(cr, [(x+math.cos(a)*w*.1, y-w*.5+math.sin(a)*w*.1), (x+math.cos(a)*w*.15, y-w*.5+math.sin(a)*w*.15)], INK, 6)
    for k in (-1, 1): box(cr, x+k*w*.36-w*.07, y-8, w*.14, w*.07, '#3A3E52', 6, 5)

def doc(cr, x, y, w, head, lines=(), stamp='', k=0., tint_='#FBF7EA'):
    h = w*1.28; box(cr, x-w/2, y-h/2, w, h, tint_, 14, 8)
    text(cr, head, x, y-h*.36, w*.105, '#1C2A68', maxw=w*.86); line(cr, [(x-w*.34, y-h*.3), (x+w*.34, y-h*.3)], '#1C2A68', 5)
    for j, s_ in enumerate(lines): text(cr, s_, x, y-h*.18+j*w*.13, w*.072, '#2A2A40', maxw=w*.86)
    for j in range(len(lines), 6): line(cr, [(x-w*.38, y-h*.18+j*w*.13), (x+w*(.38 if j % 3 else .2), y-h*.18+j*w*.13)], '#B8B4A8', 9)
    if stamp and k > .02:
        cr.save(); cr.translate(x+w*.12, y+h*.3); cr.rotate(-.18); cr.scale(2-k if k < 1 else 1, 2-k if k < 1 else 1)
        box(cr, -w*.3, -w*.09, w*.6, w*.18, '#FFFFFF', 12, 0, .85); cr.rectangle(-w*.3, -w*.09, w*.6, w*.18); col(cr, '#D0202C'); cr.set_line_width(9); cr.stroke()
        text(cr, stamp, 0, w*.035, w*.1, '#D0202C', maxw=w*.55); cr.restore()

def tv(cr, x, y, w, head, draw=None):
    h = w*.62; box(cr, x-w/2, y-h/2, w, h, '#17141C', 24, 8); box(cr, x-w/2+18, y-h/2+18, w-36, h-36, '#22407A', 10, 0)
    cr.save(); cr.rectangle(x-w/2+18, y-h/2+18, w-36, h-36); cr.clip()
    if draw: draw(cr)
    box(cr, x-w/2+18, y+h/2-18-h*.19, w-36, h*.19, '#C8202C', 0, 0); text(cr, head, x, y+h/2-h*.085, h*.095, '#FFFFFF', maxw=w-70); cr.restore()
    line(cr, [(x-w*.18, y+h/2+40), (x+w*.18, y+h/2+40)], '#2A2430', 18); line(cr, [(x, y+h/2), (x, y+h/2+40)], '#2A2430', 26)

def calendar(cr, x, y, w, head, big, c='#C8302A'):
    box(cr, x-w/2, y-w/2, w, w, '#F8F4EA', 18, 8); box(cr, x-w/2, y-w/2, w, w*.26, c, 16, 8)
    text(cr, head, x, y-w*.31, w*.13, '#FFFFFF', maxw=w*.9); text(cr, big, x, y+w*.28, w*.34, '#2A1A20', maxw=w*.86)

def egg(cr, x, y, w, c='#F4D0A0'): ell(cr, x, y, w/2, w*.64, c, 5); ell(cr, x-w*.14, y-w*.2, w*.09, w*.16, '#FFF4DC', 0)

def basket(cr, x, y, w, eggs=0, cgold=False):
    for k in range(eggs): egg(cr, x-w*.3+(k % 4)*w*.2+(w*.1 if k >= 4 else 0), y-w*.3-(k//4)*w*.16, w*.18, '#FFD046' if cgold else '#F4D0A0')
    poly(cr, [(x-w/2, y-w*.24), (x+w/2, y-w*.24), (x+w*.36, y+w*.16), (x-w*.36, y+w*.16)], '#B8803E', 8)
    for j in range(1, 3): line(cr, [(x-w*.45+j*14, y-w*.24+j*w*.13), (x+w*.45-j*14, y-w*.24+j*w*.13)], '#7A4E22', 7)
    for k in range(-3, 4): line(cr, [(x+k*w*.14, y-w*.22), (x+k*w*.1, y+w*.14)], '#7A4E22', 5)

def buoy(cr, x, y, r):
    for k in range(8):
        cr.new_sub_path(); cr.arc(x, y, r, k*TAU/8, (k+1)*TAU/8); cr.arc_negative(x, y, r*.52, (k+1)*TAU/8, k*TAU/8); cr.close_path()
        col(cr, '#E8403A' if k % 2 else '#FFF4EC'); cr.fill_preserve(); col(cr, INK); cr.set_line_width(5); cr.stroke()

def boat(cr, x, y, w, sail=True):
    poly(cr, [(x-w/2, y-w*.16), (x+w/2, y-w*.16), (x+w*.32, y+w*.1), (x-w*.32, y+w*.1)], '#8A4A2A', 8)
    if sail:
        line(cr, [(x, y-w*.16), (x, y-w*.9)], '#4A2A18', 14); poly(cr, [(x+10, y-w*.86), (x+10, y-w*.24), (x+w*.4, y-w*.24)], '#FFF4DC', 7)

def sea(cr, t, y, c='#2F6AA8', amp=28):
    for j, (dy, cc) in enumerate(((0, c), (90, '#245688'))):
        pts = [(-200+k*60, y+dy+math.sin(k*.9+t*2+j*2)*amp) for k in range(25)]
        poly(cr, pts+[(1300, HH+200), (-200, HH+200)], cc, 7)

def well(cr, x, y, w, level=.5, t=0.):
    """a village well shown in section so the water level is visible"""
    h = w*1.05; box(cr, x-w/2, y-h, w, h, '#9A9AA8', 18, 9); box(cr, x-w*.38, y-h+20, w*.76, h-44, '#2A2A40', 10, 5)
    wy = y-24-(h-60)*level
    pts = [(x-w*.37+k*w*.74/12, wy+math.sin(k+t*3)*8) for k in range(13)]
    poly(cr, pts+[(x+w*.37, y-26), (x-w*.37, y-26)], '#4AA8E0', 0)
    for k in range(5): line(cr, [(x-w/2+10, y-h*k/5-6), (x-w*.4, y-h*k/5-6)], '#6A6A78', 5); line(cr, [(x+w*.4, y-h*k/5-40), (x+w/2-10, y-h*k/5-40)], '#6A6A78', 5)
    ell(cr, x, y-h, w*.56, w*.1, '#B8B8C8', 8); ell(cr, x, y-h, w*.4, w*.055, '#2A2A40', 5)

def lock(cr, x, y, w, open_=False):
    cr.new_sub_path(); cr.arc(x+(w*.25 if open_ else 0), y-w*.55, w*.3, math.pi, 0); cr.line_to(x+(w*.25 if open_ else 0)+w*.3, y-w*.3); col(cr, INK); cr.set_line_width(w*.18); cr.stroke()
    box(cr, x-w/2, y-w*.4, w, w*.75, '#F4BE2C', 18, 8); ell(cr, x, y-w*.08, w*.08, w*.08, '#2A1A10', 0); box(cr, x-w*.035, y-w*.06, w*.07, w*.2, '#2A1A10', 3, 0)

def silhouette(cr, x, y, k=1., hat=True, c='#0A0812'):
    """anonymous figure, feet at y"""
    ell(cr, x, y-520*k, 105*k, 112*k, c, 0); box(cr, x-135*k, y-430*k, 270*k, 430*k, c, 100*k, 0)
    if hat: box(cr, x-100*k, y-660*k, 200*k, 70*k, c, 30*k, 0); box(cr, x-145*k, y-605*k, 290*k, 28*k, c, 12*k, 0)

def thief(cr, x, y, k=1.):
    silhouette(cr, x, y, k, False); box(cr, x-95*k, y-560*k, 190*k, 46*k, '#3A3650', 18*k, 0)
    for j in (-1, 1): ell(cr, x+j*40*k, y-537*k, 16*k, 11*k, '#FFE27A', 0)
    ell(cr, x+170*k, y-300*k, 95*k, 110*k, '#6A5438', 7); text(cr, '₫', x+170*k, y-270*k, 80*k, '#FFD97A')

def flame(cr, x, y, k, t):
    for r, c, ph in ((1.0, '#E8502A', 0), (.66, '#FF9A2A', 2), (.36, '#FFE27A', 4)):
        sw = math.sin(t*9+ph)*14*k; w = 90*k*r; h = 250*k*r
        cr.new_sub_path(); cr.move_to(x, y); cr.curve_to(x-w*1.3, y-h*.1, x-w*.6, y-h*.6, x+sw, y-h); cr.curve_to(x+w*.5, y-h*.6, x+w*1.3, y-h*.1, x, y); col(cr, c); cr.fill()

def globe(cr, x, y, r, t=0.):
    ell(cr, x, y, r, r, '#3A8AD0', 8)
    cr.save(); cr.new_sub_path(); cr.arc(x, y, r-5, 0, TAU); cr.clip()
    for k, (dy, rx, ry) in enumerate(((-.4, .4, .26), (.15, .5, .3), (.55, .3, .18), (-.1, .24, .2))):
        xx = x+((k*.55+t*.06) % 2-1)*r*1.3; ell(cr, xx, y+dy*r, rx*r, ry*r, '#4AA860', 0)
    cr.restore(); ell(cr, x-r*.35, y-r*.4, r*.2, r*.13, '#FFFFFF', 0, .45)

def clockface_spin(cr, x, y, r, t): clock(cr, x, y, r, t*2 % 12, t*24 % 60)

def icon_shield(cr, x, y, w, c='#3A8AD0'):
    poly(cr, [(x-w/2, y-w*.5), (x, y-w*.66), (x+w/2, y-w*.5), (x+w*.42, y+w*.16), (x, y+w*.6), (x-w*.42, y+w*.16)], c, 8); check_mark(cr, x, y-w*.04, w*.22)

def sparkle(cr, x, y, r, t, c='#FFF4B0'):
    k = .6+.4*math.sin(t*7+x)
    poly(cr, [(x, y-r*k), (x+r*.22*k, y-r*.22*k), (x+r*k, y), (x+r*.22*k, y+r*.22*k), (x, y+r*k), (x-r*.22*k, y+r*.22*k), (x-r*k, y), (x-r*.22*k, y-r*.22*k)], c, 0)

def rain_money(cr, t, n=16, y0=200, y1=1300):
    for k in range(n):
        v = (t*.22+k*.137) % 1; note(cr, 80+(k*233) % 920+math.sin(t+k)*30, mix(y0, y1, v), 130, rot=math.sin(t*2+k)*.6)


# ================================================================ shared closing shots (subscribe + slogan)
def outro(shot, n, host, friend=None):
    """registers the 4 closing shots on beats n..n+3"""
    @shot(n, sfx='pop@.2')
    def _(s):
        s.cam(1.0, 1.1, 540, 950); office(s); cr = s.cr
        for k in range(5):
            a = s.t*.6+k*TAU/5; lit(s, lambda c, a=a: coin(c, 540+math.cos(a)*330, 640+math.sin(a)*170, 62, '₫'), .2)
        lit(s, lambda c: gold_bar(c, 540, 640, 240))
        act(s, host, 540, 1540, 160, 'glad', 'present', say=True)

    @shot(n+1, sfx='click@.35 ding@.55')
    def _(s):
        s.cam(1.0, 1.08); stage(s, 'wine'); cr = s.cr
        tag(cr, 540, 430, 'SAU ĐỒNG TIỀN', '#161228', 88, k=s.at(.05)); press = s.u > .35
        scaled(cr, 540, 690, s.at(.15), lambda c: (box(c, 280, 620, 520, 140, '#8A8E9A' if press else '#E8202C', 70, 8), text(c, 'ĐÃ ĐĂNG KÝ' if press else 'ĐĂNG KÝ', 540, 712, 58, '#FFFFFF')))
        cr.save(); cr.translate(540, 860); cr.rotate(math.sin(s.t*14)*.25*(1 if s.u > .55 else 0))
        if s.u > .45: poly(cr, [(-90, 80), (-70, 50), (-64, -30), (-30, -80), (30, -80), (64, -30), (70, 50), (90, 80)], '#FFCE3C', 8); ell(cr, 0, 105, 28, 24, '#FFCE3C', 7)
        cr.restore()
        act(s, host, 540, 1630, 112, 'happy', 'point_up', say=True)

    @shot(n+2, sfx='ding@.1')
    def _(s):
        s.cam(1.0, 1.1); stage(s, 'stage'); cr = s.cr
        lit(s, lambda c: coin(c, 540, 560, 240, '₫'))
        tag(cr, 540, 900, 'SAU ĐỒNG TIỀN', '#C8202C', 80, k=s.at(0))
        act(s, host, 290, 1590, 120, 'happy', 'wave'); act(s, friend or DAUGHTER, 790, 1590, 120, 'happy', 'wave', seed=1)

    @shot(n+3)
    def _(s):
        s.cam(1.08, 1.0); stage(s, 'stage'); cr = s.cr
        lit(s, lambda c: coin(c, 540, 540, 210, '₫'))
        act(s, host, 290, 1420, 130, 'happy', 'wave'); act(s, friend or DAUGHTER, 790, 1420, 130, 'happy', 'wave', seed=1)
        tag(cr, 540, 1480, 'Hiểu về tiền. Hiểu về cuộc sống.', '#1C2438', 46)
