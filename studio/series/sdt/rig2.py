"""Character rig v2 (pycairo): jointed body, real hands, head that turns (yaw -180..180), cel shading.
Units: R = head radius; (x, fy) = point on the floor between the feet."""
import math, cairo

INK = (.17, .10, .12)

def H(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
def shade(c, k=.80): return (c[0]*k, c[1]*k*.97, min(1, c[2]*k*1.03))
def tint(c, k=1.12): return tuple(min(1, v*k) for v in c)
def rad(d): return math.radians(d)
def clamp(v, a=0., b=1.): return max(a, min(b, v))


# ------------------------------------------------------------------ primitives
def capsule(cr, a, b, ra, rb):
    """tapered round-ended segment as a sub path"""
    d = math.hypot(b[0]-a[0], b[1]-a[1]); base = math.atan2(b[1]-a[1], b[0]-a[0])
    if d < abs(ra-rb)+1e-3:
        p, r = (a, ra) if ra > rb else (b, rb); cr.new_sub_path(); cr.arc(p[0], p[1], r, 0, 2*math.pi); return
    t = math.acos((ra-rb)/d)
    cr.new_sub_path(); cr.arc(a[0], a[1], ra, base+t, base+2*math.pi-t); cr.arc(b[0], b[1], rb, base-t, base+t); cr.close_path()

def blob(cr, segs, fill, lw, shadow=True, seam=None):
    """union of capsules with ONE outline: stroke every part first, then fill over the inner lines"""
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    def outline():
        for s in segs:
            capsule(cr, *s); cr.set_source_rgb(*INK); cr.set_line_width(lw*2); cr.stroke()
    if seam is None: outline()
    else:           # seam = (shoulder_point, radius, torso_path): draw the line everywhere except circle AND torso
        pt, r, body = seam
        for region in (lambda: (cr.new_sub_path(), cr.arc(pt[0], pt[1], r, 0, 2*math.pi)), body):
            cr.save(); cr.new_path(); cr.rectangle(-5000, -5000, 20000, 20000); region()
            cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.clip(); cr.set_fill_rule(cairo.FILL_RULE_WINDING); outline(); cr.restore()
    for s in segs:
        capsule(cr, *s); cr.set_source_rgb(*fill); cr.fill()
    if shadow:
        for a, b, ra, rb in segs:
            cr.save(); capsule(cr, a, b, ra, rb); cr.clip()
            capsule(cr, (a[0]+ra*.75, a[1]+ra*.55), (b[0]+rb*.75, b[1]+rb*.55), ra, rb); cr.set_source_rgb(*shade(fill, .9 if ra < 14 else .86)); cr.fill(); cr.restore()

def oval(cr, x, y, rx, ry, rot=0.):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(max(rx, .01), max(ry, .01)); cr.new_sub_path(); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore()

def paint(cr, fill, lw=0):
    cr.set_source_rgb(*fill)
    if lw: cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(lw); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    else: cr.fill()

def stroke(cr, col, lw):
    cr.set_source_rgb(*col); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

def curve(cr, p0, p1, p2, p3):
    cr.move_to(*p0); cr.curve_to(*p1, *p2, *p3)

def smooth(cr, pts):
    """closed Catmull-Rom path"""
    n = len(pts); cr.new_sub_path(); cr.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        cr.curve_to(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6, p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6, *p2)
    cr.close_path()


# ------------------------------------------------------------------ hands
def hand(cr, wrist, ang, R, skin, kind='relax', flip=1, part='all'):
    """wrist point, ang = direction of the fingers, flip = thumb side. part 'back'/'thumb' lets a prop sit inside a grip."""
    u = R*.0092
    def P(x, y):
        y *= flip; c, s = math.cos(ang), math.sin(ang)
        return (wrist[0]+(x*c-y*s)*u, wrist[1]+(x*s+y*c)*u)
    def seg(a, b, ra, rb): return (P(*a), P(*b), ra*u, rb*u)
    lw = R*.028; creases = []
    palm = seg((5, 0), (19, 0), 13, 17)
    if kind == 'relax':
        f = [seg((20, -10), (36, -10), 6.8, 6), seg((21, -2), (39, -1), 7, 6.2), seg((21, 6), (37, 8), 6.8, 6), seg((19, 12), (31, 16), 6, 5.2)]
        th = [seg((8, -12), (22, -20), 7.5, 6)]
        creases = [((26, -6), (37, -5.5)), ((26, 2.5), (38, 3.5))]
    elif kind == 'open':
        f = [seg((20, -10), (42, -21), 6.6, 5.8), seg((22, -3), (48, -6), 6.8, 6), seg((22, 5), (46, 9), 6.6, 5.8), seg((19, 12), (37, 23), 5.8, 5)]
        th = [seg((8, -11), (20, -31), 7.6, 6)]
    elif kind == 'fist':
        f = [seg((16, -8), (27, -8), 9, 8.5), seg((17, 1), (29, 1), 9, 8.5), seg((16, 9), (26, 10), 8.5, 8)]
        th = [seg((9, -13), (26, -12), 7.5, 6.5)]
        creases = [((22, -3.5), (35, -3.5)), ((22, 5.5), (34, 5.5))]
    elif kind == 'point':
        f = [seg((18, -9), (52, -11), 7, 6), seg((16, 0), (27, 2), 9, 8), seg((15, 9), (25, 11), 8.5, 7.5)]
        th = [seg((8, -10), (23, -2), 7, 6)]
        creases = [((20, 5.5), (32, 7))]
    elif kind == 'pinch':
        f = [seg((18, -8), (34, -13), 6.8, 5.6), seg((34, -13), (43, -6), 5.6, 4.8), seg((17, 2), (29, 6), 8, 7), seg((15, 10), (25, 14), 7, 6)]
        th = [seg((8, -10), (26, -3), 7.5, 6), seg((26, -3), (40, -3), 6, 5)]
    else:   # grip: fingers wrap behind an object, thumb lies over it
        f = [seg((17, -6), (31, -13), 7.5, 6.4), seg((18, 2), (34, -2), 7.5, 6.4), seg((18, 10), (33, 9), 7, 6)]
        th = [seg((9, -9), (20, -24), 8, 6.6), seg((20, -24), (31, -27), 6.6, 5.6)]
    if part in ('all', 'back'):
        blob(cr, [palm]+f+(th if part == 'all' else []), skin, lw)
        for a, b in creases:
            cr.move_to(*P(*a)); cr.line_to(*P(*b)); stroke(cr, shade(skin, .6), lw*.7)
        if part == 'all' and kind in ('relax', 'fist', 'point'):
            blob(cr, th, skin, lw*.55, False)       # thumb reads as its own shape
        if part == 'all' and kind in ('open', 'pinch'):       # one short line shows where the thumb lies
            a0, b0 = (12, -7), (23, -12) if kind != 'open' else (19, -13)
            cr.move_to(*P(*a0)); cr.line_to(*P(*b0)); stroke(cr, shade(skin, .6), lw*.7)
    if part == 'thumb':
        blob(cr, th, skin, lw)


# ------------------------------------------------------------------ head
def head(cr, cx, cy, R, c, yaw=0., expr=None, tilt=0.):
    e = dict(eyes='open', mouth='smile', brow=(0., 0.), look=(0., 0.), blush=c.get('blush', False), sweat=0)
    e.update(expr or {})
    cr.save(); cr.translate(cx, cy+R*.75); cr.rotate(tilt); cr.translate(-cx, -(cy+R*.75))
    sy = math.sin(rad(yaw)); cyw = math.cos(rad(yaw)); lw = R*.045
    skin, hair = c['skin'], c['hair']
    def px(phi, k=1.0): return cx+R*k*math.sin(rad(yaw+phi))
    def vis(phi): return math.cos(rad(yaw+phi))
    fyaw = yaw*(.78 if abs(yaw) <= 100 else 1.0)          # feature yaw
    def fx_(phi, k=1.0): return cx+R*k*math.sin(rad(fyaw+phi))
    def fvis(phi): return math.cos(rad(fyaw+phi))

    def bun():
        bx = px(180, .72); by = cy-R*.86
        oval(cr, bx, by, R*.42, R*.36); paint(cr, hair, lw)
        cr.arc(bx, by, R*.25, 2.6, 5.6); stroke(cr, shade(hair, .7), lw*.6)

    def long_hair():
        bx = cx-R*.12*sy
        smooth(cr, [(bx, cy-R*1.05), (bx+R*.95, cy-R*.7), (bx+R*1.16, cy+R*.2), (bx+R*1.2, cy+R*1.2), (bx+R*.7, cy+R*1.5),
                    (bx, cy+R*1.36), (bx-R*.7, cy+R*1.5), (bx-R*1.2, cy+R*1.2), (bx-R*1.16, cy+R*.2), (bx-R*.95, cy-R*.7)])
        paint(cr, shade(hair, .86), lw)

    if c.get('long') and vis(180) <= .3: long_hair()
    if c.get('bun') and vis(180) <= .3: bun()
    for side in (-95, 95):                       # ears behind
        if -.45 < vis(side) <= .25:
            oval(cr, px(side, 1.0), cy+R*.14, R*.13, R*.2); paint(cr, skin, lw)

    # skull + jaw; the chin travels with the turn
    ch = sy*R*.2
    def head_path():
        smooth(cr, [(cx, cy-R*1.02), (cx+R*.72, cy-R*.76), (cx+R*.98, cy-R*.05), (cx+R*.86+min(0, ch)*.3, cy+R*.55),
                    (cx+R*.42+ch, cy+R*.90), (cx+ch, cy+R*.99), (cx-R*.42+ch, cy+R*.90), (cx-R*.86+max(0, ch)*.3, cy+R*.55),
                    (cx-R*.98, cy-R*.05), (cx-R*.72, cy-R*.76)])
    head_path(); paint(cr, skin)
    cr.save(); head_path(); cr.clip()
    cr.rectangle(cx-R*2, cy-R*2, R*4, R*4); cr.new_sub_path(); oval(cr, cx-R*.2, cy-R*.16, R*1.04, R*1.04)
    cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); paint(cr, shade(skin, .87)); cr.set_fill_rule(cairo.FILL_RULE_WINDING)
    g = cairo.RadialGradient(cx-R*.35+ch, cy-R*.1, R*.1, cx-R*.35+ch, cy-R*.1, R*1.3)
    g.add_color_stop_rgba(0, 1, .97, .9, .38); g.add_color_stop_rgba(1, 1, .97, .9, 0); cr.set_source(g); cr.paint()
    cr.restore()
    head_path(); stroke(cr, INK, lw)

    if abs(sy) > .72 and cyw > -.2:              # profile nose breaks the outline
        d = 1 if sy > 0 else -1; nx = cx+d*R*.95
        curve(cr, (nx-d*R*.02, cy+R*.14), (nx+d*R*.2, cy+R*.3), (nx+d*R*.18, cy+R*.4), (nx-d*R*.03, cy+R*.42))
        cr.set_source_rgb(*skin); cr.fill_preserve(); stroke(cr, INK, lw)

    # features
    if cyw > -.35:
        ey = cy+R*.12
        for s in (-1, 1):
            phi = s*24
            if fvis(phi) < .3: continue
            ex = fx_(phi, .9); k = clamp(fvis(phi), .62, 1.)
            w, h = R*.155*k, R*.205
            if e.get('blush') and vis(s*40) > .35:
                oval(cr, fx_(s*40, .86), ey+R*.3, R*.15*max(.4, fvis(s*40)), R*.08); cr.set_source_rgba(1, .38, .36, .34); cr.fill()
            kind = e['eyes']
            if kind == 'happy':
                curve(cr, (ex-w, ey+R*.04), (ex-w*.5, ey-R*.17), (ex+w*.5, ey-R*.17), (ex+w, ey+R*.04)); stroke(cr, INK, lw*1.5)
            elif kind == 'closed':
                curve(cr, (ex-w, ey), (ex-w*.5, ey+R*.11), (ex+w*.5, ey+R*.11), (ex+w, ey)); stroke(cr, INK, lw*1.3)
            else:
                wide = kind == 'wide'
                if wide: w *= 1.16; h *= 1.18
                oval(cr, ex, ey, w, h); paint(cr, (1, 1, 1))
                cr.save(); oval(cr, ex, ey, w, h); cr.clip()
                ir = w*(.45 if wide else .76); lx, ly = e['look']
                ix = ex+(lx+sy*.5)*(w-ir*.7); iy = ey+ly*(h-ir)*.9+R*.015
                oval(cr, ix, iy, ir, ir*(1.0 if wide else 1.18)); paint(cr, c.get('iris', H('#4A2E24')))
                oval(cr, ix, iy, ir*.52, ir*.62); paint(cr, (.08, .04, .05))
                oval(cr, ix-ir*.32, iy-ir*.45, ir*.34, ir*.34); paint(cr, (1, 1, 1))
                oval(cr, ix+ir*.34, iy+ir*.45, ir*.16, ir*.16); paint(cr, (1, 1, 1))
                if kind == 'half':
                    cr.rectangle(ex-w*1.2, ey-h*1.3, w*2.4, h*1.15); paint(cr, shade(skin, .93))
                    cr.move_to(ex-w*1.1, ey-h*.15); cr.line_to(ex+w*1.1, ey-h*.15); stroke(cr, INK, lw)
                cr.restore()
                if kind != 'half':
                    cr.save(); cr.translate(ex, ey); cr.scale(w, h); cr.arc(0, 0, 1.02, rad(192), rad(348)); cr.restore(); stroke(cr, INK, lw*1.35)
                    cr.save(); cr.translate(ex, ey); cr.scale(w, h); cr.arc(0, 0, 1, rad(25), rad(155)); cr.restore(); stroke(cr, shade(skin, .62), lw*.6)
            up, ang = e['brow']
            by = ey-R*.37-up*R*.2
            curve(cr, (ex-s*w*1.05, by+ang*R*.16), (ex-s*w*.3, by-R*.06+ang*R*.06), (ex+s*w*.4, by-R*.07-ang*R*.05), (ex+s*w*1.15, by+R*.01-ang*R*.09))
            stroke(cr, c.get('brow', hair), lw*c.get('brow_w', 1.6))
        if fvis(0) > .05:
            nx = fx_(0, .93); ny = cy+R*.38
            if abs(sy) <= .72:
                curve(cr, (nx+sy*R*.04, ny-R*.035), (nx+R*.035+sy*R*.07, ny+R*.005), (nx+R*.02+sy*R*.05, ny+R*.035), (nx-R*.025, ny+R*.035)); stroke(cr, shade(skin, .68), lw*.75)
            mouth(cr, fx_(0, .70), cy+R*.63, R, e['mouth'], clamp(.5+.5*max(0, fvis(0)), .5, 1.), skin)
            if c.get('wrinkle'):
                for s in (-1, 1):
                    if fvis(s*42) > .3:
                        curve(cr, (fx_(s*30, .84), ny+R*.12), (fx_(s*40, .82), ny+R*.2), (fx_(s*40, .8), ny+R*.3), (fx_(s*34, .78), ny+R*.35)); stroke(cr, shade(skin, .72), lw*.5)

    hair_shape(cr, cx, cy, R, c, yaw)
    if c.get('long') and vis(180) > .3: long_hair()

    for side in (-95, 95):                       # ears in front
        if vis(side) > .25:
            ox = px(side, .95)
            oval(cr, ox, cy+R*.15, R*.14, R*.21); paint(cr, skin, lw)
            cr.arc(ox, cy+R*.15, R*.075, 1.2, 4.6); stroke(cr, shade(skin, .65), lw*.7)
    if c.get('glasses') and cyw > -.35:
        col = H('#3A2C38'); ey = cy+R*.13; lens = []
        for s in (-1, 1):
            if fvis(s*24) < .3: continue
            ex = fx_(s*24, .92); w = R*.265*clamp(fvis(s*24), .66, 1.)
            x0, y0, w2, h2, r = ex-w, ey-R*.29, w*2, R*.55, min(R*.21, w*.85)
            cr.new_sub_path(); cr.arc(x0+w2-r, y0+r, r, -math.pi/2, 0); cr.arc(x0+w2-r, y0+h2-r, r, 0, math.pi/2)
            cr.arc(x0+r, y0+h2-r, r, math.pi/2, math.pi); cr.arc(x0+r, y0+r, r, math.pi, 1.5*math.pi); cr.close_path()
            cr.set_source_rgba(.75, .9, 1, .10); cr.fill_preserve(); stroke(cr, col, lw*.8)
            cr.move_to(x0+w2*.14, y0+h2*.3); cr.line_to(x0+w2*.3, y0+h2*.13); cr.set_source_rgba(1, 1, 1, .85); cr.set_line_width(lw*.7); cr.stroke()
            lens.append((ex, w, s))
        if len(lens) == 2:
            cr.move_to(lens[0][0]+lens[0][1], ey-R*.07); cr.curve_to(cx+R*math.sin(rad(fyaw))*.9, ey-R*.11, cx+R*math.sin(rad(fyaw))*.9, ey-R*.11, lens[1][0]-lens[1][1], ey-R*.07); stroke(cr, col, lw*.8)
        for ex, w, s in lens:
            if vis(s*95) > .1:
                edge = ex+s*w*(1 if cyw > 0 else -1); ear = px(s*95, .95)
                cr.move_to(edge, ey-R*.08); cr.line_to(edge+(ear-edge)*(.55 if abs(sy) < .72 else .9), ey-R*.04); stroke(cr, col, lw*.8)
    if c.get('bun') and vis(180) > .3: bun()
    if e['sweat']:
        sx, syy = cx+R*.93, cy-R*.3
        curve(cr, (sx, syy-R*.18), (sx+R*.17, syy+R*.05), (sx+R*.12, syy+R*.17), (sx, syy+R*.17))
        cr.curve_to(sx-R*.12, syy+R*.17, sx-R*.17, syy+R*.05, sx, syy-R*.18); cr.close_path(); paint(cr, H('#A8E4FF'), lw*.7)
    cr.restore()


def hair_shape(cr, cx, cy, R, c, yaw):
    """hairline defined around the head, so every turn angle (including the back) comes out of one function"""
    lw = R*.045; hair = c['hair']; n = 34
    def hl(a):      # a = angle from the middle of the face, degrees -> hairline height
        a = abs((a+180) % 360-180)
        keys = c['hairline']
        for (a0, y0), (a1, y1) in zip(keys, keys[1:]):
            if a <= a1: return y0+(y1-y0)*(a-a0)/max(1e-6, a1-a0)
        return keys[-1][1]
    bottom = []
    for i in range(n+1):
        lam = -90+180*i/n; a = lam-yaw
        x = cx+R*1.02*math.sin(rad(lam)); y = cy+R*(hl(a)+c.get('part', lambda a: 0)((a+180) % 360-180))
        bottom.append((x, y))
    vol = c.get('volume', 1.12)
    cr.move_to(cx-R*1.04, bottom[0][1])
    cr.curve_to(cx-R*1.16*vol, cy-R*.55, cx-R*.78*vol, cy-R*1.2*vol, cx, cy-R*1.13*vol)
    cr.curve_to(cx+R*.78*vol, cy-R*1.2*vol, cx+R*1.16*vol, cy-R*.55, cx+R*1.04, bottom[-1][1])
    for p in reversed(bottom): cr.line_to(*p)
    cr.close_path()
    g = cairo.LinearGradient(cx-R, cy-R*1.2, cx+R*.8, cy+R*.4)
    g.add_color_stop_rgb(0, *tint(hair, 1.25)); g.add_color_stop_rgb(.45, *hair); g.add_color_stop_rgb(1, *shade(hair, .72))
    cr.set_source(g); cr.fill_preserve(); stroke(cr, INK, lw)
    sy = math.sin(rad(yaw))
    curve(cr, (cx-R*.62, cy-R*.78), (cx-R*.4, cy-R*1.0), (cx-R*.08, cy-R*1.05), (cx+R*.18, cy-R*1.0)); stroke(cr, tint(hair, 1.9), lw*1.3)
    for a0, a1, top_ in c.get('locks', ()):
        if math.cos(rad(yaw+a0)) > .15:
            x0 = cx+R*.93*math.sin(rad(yaw+a0)); x1 = cx+R*.99*math.sin(rad(yaw+a1))
            curve(cr, (cx+(x0-cx)*.3, cy-R*top_), (cx+(x0-cx)*.7, cy-R*(top_-.04)), (x1*.9+x0*.1, cy-R*.72), (x1, cy+R*min(-.34, hl(a1)-.1))); stroke(cr, shade(hair, .62), lw*.7)
    if c.get('parting') and math.cos(rad(yaw)) > -.2:
        curve(cr, (cx+R*(.3+sy*.5), cy-R*1.1), (cx+R*(.34+sy*.55), cy-R*.92), (cx+R*(.2+sy*.6), cy-R*.72), (cx+R*(-.05+sy*.7), cy-R*.62)); stroke(cr, shade(hair, .55), lw)


def mouth(cr, x, y, R, kind, k, skin):
    lw = R*.042; w = R*k
    if kind == 'smile': curve(cr, (x-w*.17, y-R*.02), (x-w*.08, y+R*.1), (x+w*.08, y+R*.1), (x+w*.17, y-R*.02)); stroke(cr, INK, lw)
    elif kind == 'flat': cr.move_to(x-w*.12, y+R*.02); cr.line_to(x+w*.12, y+R*.02); stroke(cr, INK, lw)
    elif kind == 'frown': curve(cr, (x-w*.15, y+R*.09), (x-w*.07, y-R*.03), (x+w*.07, y-R*.03), (x+w*.15, y+R*.09)); stroke(cr, INK, lw)
    elif kind == 'wavy':
        curve(cr, (x-w*.2, y+R*.04), (x-w*.1, y-R*.06), (x-w*.02, y+R*.12), (x+w*.06, y+R*.03)); cr.curve_to(x+w*.12, y-R*.03, x+w*.16, y+R*.03, x+w*.2, y+R*.02); stroke(cr, INK, lw)
    else:
        if kind == 'grin':
            def path(): curve(cr, (x-w*.24, y-R*.05), (x-w*.08, y+R*.0), (x+w*.08, y+R*.0), (x+w*.24, y-R*.05)); cr.curve_to(x+w*.18, y+R*.28, x-w*.18, y+R*.28, x-w*.24, y-R*.05); cr.close_path()
        else:
            rx, ry = {'o': (.085, .11), 'open': (.14, .12), 'talk': (.11, .075), 'gasp': (.13, .18)}[kind]
            def path(): oval(cr, x, y+R*.05, w*rx, R*ry)
        path(); paint(cr, H('#7A2430'))
        cr.save(); path(); cr.clip()
        oval(cr, x, y+R*.2, w*.15, R*.09); paint(cr, H('#F08088'))
        if kind in ('grin', 'open'): cr.rectangle(x-w*.3, y-R*.12, w*.6, R*.11); paint(cr, (1, 1, 1))
        cr.restore(); path(); stroke(cr, INK, lw)


# ------------------------------------------------------------------ cast
QUAN = dict(skin=H('#F6CBA0'), hair=H('#2C2228'), top=H('#6FA8DC'), bottom=H('#37406A'), shoe=H('#4A2E28'), sleeve_end=H('#F4F1EA'),
            glasses=True, parting=True, style='office', locks=((55, 68, .98), (-48, -66, .95), (140, 158, .95), (-140, -160, .95)), brow_w=1.9, volume=1.1,
            hairline=[(0, -.52), (16, -.66), (24, -.5), (38, -.6), (58, -.34), (72, .1), (90, -.02), (112, .42), (140, .62), (180, .66)],
            part=lambda a: -.13*math.exp(-((a-22)/16)**2)+.07*math.exp(-((a+26)/24)**2))
ME = dict(skin=H('#EDBA92'), hair=H('#A49CA4'), top=H('#9A4E92'), bottom=H('#35303E'), shoe=H('#4A2E38'), bun=True, blush=True, wrinkle=True,
          style='baba', locks=((28, 58, 1.04), (-28, -58, 1.04), (130, 150, .9), (-130, -150, .9)), brow=H('#7A6E74'), brow_w=1.2, volume=1.08,
          hairline=[(0, -.66), (30, -.54), (60, -.24), (85, .14), (110, .4), (150, .5), (180, .52)],
          part=lambda a: -.1*math.exp(-(a/10)**2))


# ------------------------------------------------------------------ body
def ik(s, t, l1, l2, pick):
    dx, dy = t[0]-s[0], t[1]-s[1]; d = max(1e-3, math.hypot(dx, dy)); d2 = clamp(d, abs(l1-l2)*1.02, (l1+l2)*.999)
    t = (s[0]+dx/d*d2, s[1]+dy/d*d2)
    a = math.acos(clamp((l1*l1+d2*d2-l2*l2)/(2*l1*d2), -1, 1)); base = math.atan2(dy, dx)
    els = [(s[0]+math.cos(base+k*a)*l1, s[1]+math.sin(base+k*a)*l1) for k in (-1, 1)]
    return max(els, key=pick), t


def figure(cr, x, fy, R, c, yaw=0., head_yaw=None, expr=None, tilt=0., arms=None, legs='stand', phase=0., prop=None):
    """arms = (left, right); each (dx, dy, hand_kind[, hand_angle_deg]) with dx,dy in R from the chest, or None (hanging).
    prop(cr) is drawn between the fingers and the thumbs so grips really hold it."""
    hy_ = yaw if head_yaw is None else head_yaw
    sy, cyw = math.sin(rad(yaw)), math.cos(rad(yaw)); lw = R*.045
    sit = legs == 'sit'
    hip = fy-R*(.86 if sit else 1.62)
    sh_y = hip-R*1.28; neck = sh_y-R*.1
    hw = R*(.64*abs(cyw)+.5*abs(sy)); hipw = R*(.46*abs(cyw)+.42*abs(sy))
    top, bot, skin = c['top'], c['bottom'], c['skin']

    def leg(side):
        hx = x+side*R*.26*cyw; h0 = (hx, hip)
        if sit:
            knee = (hx+sy*R*.85+side*R*.08*abs(cyw), hip+R*.12+R*.18*abs(cyw)); foot = (knee[0]+sy*R*.05, fy-R*.14)
        else:
            swing = math.sin(phase*2*math.pi+(0 if side > 0 else math.pi)) if legs == 'walk' else 0
            foot = (hx+side*R*.05*abs(cyw)+swing*R*.5*sy, fy-R*.14-max(0, swing)*R*.2)
            knee = ((h0[0]+foot[0])/2+sy*R*.07+max(0, swing)*sy*R*.16, (h0[1]+foot[1])/2)
        blob(cr, [(h0, knee, R*.25, R*.19), (knee, foot, R*.19, R*.14)], bot, lw)
        toe = (foot[0]+sy*R*.3+side*R*.05*abs(cyw), foot[1]+R*.07)
        heel = (foot[0]-sy*R*.06-side*R*.035*abs(cyw), foot[1]+R*.04)
        blob(cr, [(heel, (toe[0]+side*R*.04*abs(cyw), toe[1]), R*.15, R*.135)], c['shoe'], lw)

    def arm(side):
        spec = (arms or (None, None))[0 if side < 0 else 1]
        s0 = (x+hw*.86*math.sin(rad(yaw+side*90)), sh_y+R*.27)
        hang = (s0[0]+side*R*.2*cyw+sy*R*.12, s0[1]+R*1.28)
        w = 0. if spec is None else (spec[4] if len(spec) > 4 else 1.)    # 0 = hanging, 1 = full gesture
        tgt, kind, ha = hang, 'relax', None
        if w > 0:
            tgt = (hang[0]+(x+spec[0]*R-hang[0])*w, hang[1]+(sh_y+R*.45+spec[1]*R-hang[1])*w)
            if w > .5: kind = spec[2]
        l1, l2 = R*.72, R*.66
        out = side*cyw-sy*.9          # elbows hang down, a little outward or backward
        el, wr = ik(s0, tgt, l1, l2, lambda p: p[1]+(p[0]-s0[0])*out*.4)
        ha = math.atan2(wr[1]-el[1], wr[0]-el[0])
        if w > 0 and len(spec) > 3:     # turn the wrist towards the asked angle by the short way
            ha += ((rad(spec[3])-ha+math.pi) % (2*math.pi)-math.pi)*w
        blob(cr, [(s0, el, R*.18, R*.135), (el, wr, R*.135, R*.1)], top, lw, seam=None if side in far else (s0, R*.3, torso_path))
        ux, uy = math.cos(ha), math.sin(ha)
        if c.get('sleeve_end'):
            fa = math.atan2(wr[1]-el[1], wr[0]-el[0])
            blob(cr, [((wr[0]-math.cos(fa)*R*.09, wr[1]-math.sin(fa)*R*.09), wr, R*.118, R*.112)], c['sleeve_end'], lw*.8, False)
        return wr, ha, kind

    z = {s: math.cos(rad(yaw+s*90)) for s in (-1, 1)}
    order = sorted((-1, 1), key=lambda s: z[s])
    far = [s for s in order if z[s] < -.3 and ((arms or (None, None))[0 if s < 0 else 1] is None or abs(yaw) > 55)]
    thumbs = []
    def do_arm(s):
        wr, ha, kind = arm(s); flip = -s if cyw >= 0 else s
        if cyw < -.5: flip = -s
        if kind == 'grip':
            hand(cr, wr, ha, R, skin, kind, flip, 'back'); thumbs.append((wr, ha, flip))
        else:
            hand(cr, wr, ha, R, skin, kind, flip)

    for s in far: do_arm(s)
    for s in sorted((-1, 1), key=lambda s: math.cos(rad(yaw+s*90))): leg(s)
    blob(cr, [((x-hipw*.48, hip), (x+hipw*.48, hip), R*.19, R*.19)], bot, 0, False)

    # neck
    blob(cr, [((x+sy*R*.06, neck-R*.22), (x+sy*R*.04, sh_y+R*.12), R*.2, R*.22)], shade(skin, .9), lw, False)

    def torso_path():
        cr.new_sub_path()
        hem = hip+R*(.22 if c['style'] == 'baba' else .08)
        cr.move_to(x-hw*.55, sh_y)
        cr.curve_to(x-hw*.95, sh_y+R*.02, x-hw*1.08, sh_y+R*.22, x-hw*1.02, sh_y+R*.5)
        cr.curve_to(x-hw*.86, sh_y+R*.85, x-hipw*.95, hip-R*.25, x-hipw*(1.12 if c['style'] == 'baba' else 1.02), hem)
        cr.curve_to(x-hipw*.4, hem+R*.09, x+hipw*.4, hem+R*.09, x+hipw*(1.12 if c['style'] == 'baba' else 1.02), hem)
        cr.curve_to(x+hipw*.95, hip-R*.25, x+hw*.86, sh_y+R*.85, x+hw*1.02, sh_y+R*.5)
        cr.curve_to(x+hw*1.08, sh_y+R*.22, x+hw*.95, sh_y+R*.02, x+hw*.55, sh_y)
        cr.curve_to(x+hw*.25, sh_y-R*.1, x-hw*.25, sh_y-R*.1, x-hw*.55, sh_y); cr.close_path()
    torso_path(); paint(cr, top)
    cr.save(); torso_path(); cr.clip()
    oval(cr, x+hw*1.15, hip-R*.4, hw*.75, R*1.5); paint(cr, shade(top, .82))
    oval(cr, x-hw*.55, sh_y+R*.2, hw*.34, R*.34); cr.set_source_rgba(1, 1, 1, .16); cr.fill()
    g = cairo.LinearGradient(x-hw, sh_y, x+hw, hip)
    g.add_color_stop_rgba(0, 1, 1, 1, .14); g.add_color_stop_rgba(.55, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, .1, .14); cr.set_source(g); cr.paint()
    oval(cr, x+sy*R*.12, sh_y-R*.1, hw*.55, R*.22); paint(cr, shade(top, .86))
    fx = x+sy*hw*.8                                  # middle of the chest
    if cyw > -.2:
        k = max(.35, cyw)
        if c['style'] == 'office':
          if c.get('tie', True):
            cr.move_to(fx, sh_y+R*.26); cr.line_to(fx-R*.09*k, sh_y+R*.4); cr.line_to(fx-R*.14*k, sh_y+R*1.0); cr.line_to(fx, sh_y+R*1.14)
            cr.line_to(fx+R*.14*k, sh_y+R*1.0); cr.line_to(fx+R*.09*k, sh_y+R*.4); cr.close_path(); paint(cr, H('#2D4686'), lw*.8)
          if True:
            for s in (-1, 1):
                cr.move_to(fx, sh_y+R*.27); cr.line_to(fx+s*R*.36*k, sh_y+R*.14); cr.line_to(fx+s*R*.2*k, sh_y-R*.14); cr.line_to(fx+s*R*.03, sh_y+R*.04); cr.close_path(); paint(cr, H('#F8F5EE'), lw*.8)
            cr.rectangle(x-hw*1.3, hip-R*.1, hw*2.6, R*.13); paint(cr, H('#3A2A24'), lw*.7)
            cr.rectangle(fx-R*.09, hip-R*.1, R*.18, R*.13); paint(cr, H('#D9B45A'), lw*.7)
        elif c['style'] == 'tee':
            curve(cr, (fx-R*.3*k, sh_y-R*.04), (fx-R*.14*k, sh_y+R*.2), (fx+R*.14*k, sh_y+R*.2), (fx+R*.3*k, sh_y-R*.04)); stroke(cr, shade(top, .6), lw*1.8)
        else:
            curve(cr, (fx-R*.24*k, sh_y-R*.02), (fx-R*.12*k, sh_y+R*.14), (fx+R*.12*k, sh_y+R*.14), (fx+R*.24*k, sh_y-R*.02)); stroke(cr, shade(top, .6), lw*1.6)
            cr.move_to(fx, sh_y+R*.12); cr.line_to(fx+sy*R*.05, hip+R*.3); stroke(cr, shade(top, .62), lw)
            for j in range(4): oval(cr, fx+R*.09*k, sh_y+R*(.34+j*.28), R*.05, R*.05); paint(cr, H('#F6DC9A'), lw*.6)
            for s in (-1, 1): cr.rectangle(x+s*hw*.45-R*.16, hip-R*.28, R*.32, R*.04); paint(cr, shade(top, .65))
    else:
        cr.move_to(x-R*.3, sh_y+R*.04); cr.curve_to(x-R*.1, sh_y+R*.14, x+R*.1, sh_y+R*.14, x+R*.3, sh_y+R*.04); stroke(cr, shade(top, .6), lw*1.3)
        cr.move_to(x, sh_y+R*.35); cr.line_to(x, hip); stroke(cr, shade(top, .8), lw*.8)
    cr.restore()
    torso_path(); stroke(cr, INK, lw)

    near = [s for s in order if s not in far]
    hy = neck-R*.92
    # head first when the hands are raised in front of the face
    head(cr, x+sy*R*.1, hy, R, c, hy_, expr, tilt)
    for s in near: do_arm(s)
    if prop: prop(cr)
    for wr, ha, flip in thumbs: hand(cr, wr, ha, R, skin, 'grip', flip, 'thumb')
    return dict(head=(x, hy), chest=(x, sh_y+R*.45), hip=hip)
