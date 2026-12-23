"""Sau Dong Tien - chibi cast (pycairo, same rig as the Tay Du Ky engine). Cast must fit each episode's story.
Units: R = head radius, fy = feet y."""
import math, cairo
from chibi import *
from bg import shape

def hair_cap(cr, cx, cy, R, col, side=1):
    pts = [(-1.0, -.1), (-1.04, -.55), (-.72, -.98), (-.2, -1.1), (.4, -1.04), (.86, -.82), (1.04, -.45), (1.0, -.08),
           (.82, -.4), (.5, -.62), (.05, -.5), (-.4, -.64), (-.78, -.42)]
    shape(cr, [(cx+x*R, cy+y*R*.95) for x, y in pts], col, R*.06, smooth=True, ol=INK)
    cr.new_path(); cr.move_to(cx-R*.5, cy-R*.98); cr.curve_to(cx-R*.2, cy-R*.8, cx+R*.1, cy-R*.82, cx+R*.3, cy-R*.98)
    cr.set_source_rgba(1, 1, 1, .22); cr.set_line_width(R*.06); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def cup(cr, x, y, s, steam=True):
    rrect(cr, x-s*.5, y-s*.7, s, s*.7, s*.12); fs(cr, H('#F4F0E6'), s*.09)
    ell(cr, x+s*.58, y-s*.38, s*.2, s*.22); fs(cr, None, s*.08)
    ell(cr, x, y-s*.68, s*.46, s*.12); fs(cr, H('#4A2A18'), s*.05)
    if steam:
        for k in (-1, 1):
            cr.new_path(); cr.move_to(x+k*s*.2, y-s*.85); cr.curve_to(x+k*s*.5, y-s*1.1, x-k*s*.1, y-s*1.3, x+k*s*.25, y-s*1.6)
            cr.set_source_rgba(1, 1, 1, .7); cr.set_line_width(s*.09); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()

def nam(cr, cx, fy, R, e, body='down', holding=None):
    """Anh Nam, ~35yo owner of a small coffee shop in Da Nang: white shirt, brown apron, short black hair, light stubble."""
    skin = H('#F2C9A0'); hair = H('#1E1A1C'); shirt = H('#F1EFE8'); apron = H('#7A4B2A')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, H('#3C4A66'), H('#E9E2D0'), .3, .62)
    arms(cr, cx, ty+R*.2, R, R*1.0, skin, shirt, body)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    # apron bib + strap + pocket
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    poly(cr, [(cx-R*.34, ty+R*.25), (cx+R*.34, ty+R*.25), (cx+R*.42, ty+R*1.3), (cx-R*.42, ty+R*1.3)], apron, R*.05)
    rrect(cr, cx-R*.22, ty+R*.72, R*.44, R*.26, R*.05); fs(cr, sh(apron, 1.2), R*.04)
    cr.restore()
    for s in (-1, 1):
        limb(cr, (cx+s*R*.3, ty+R*.25), (cx+s*R*.17, ty+R*.02), R*.07, H('#4A2C16'))
    head_shape(cr, cx, cy, R, skin, 1.02, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*1.0, cy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
    # stubble + cheeks
    ell(cr, cx, cy+R*.68, R*.4, R*.14); cr.set_source_rgba(.15, .1, .1, .07); cr.fill()
    hair_cap(cr, cx, cy, R, hair)
    e = dict(e); e.setdefault('blush', False)
    face(cr, cx, cy, R, e, ex=.3, ey=.04, my=.52, eye_s=1.0, brow_thick=1.4)
    if holding == 'cup':
        cup(cr, cx+R*1.0, ty+R*.9, R*.34)
    return cy

def hand2(cr, p, r, skin, ang=0.0, flip=1):
    """Hand with thumb + 4 fingers (fan), outlined. ang rotates the fan (0 = fingers point down)."""
    x, y = p
    def rot(dx, dy):
        c, s_ = math.cos(ang), math.sin(ang); return x+dx*c-dy*s_, y+dx*s_+dy*c
    for k in range(4):
        fx = (-.55+k*.37)*r; fl = r*(.78 if k in (0, 3) else .95)
        px, py = rot(fx*flip, r*.55+fl*.35)
        ell(cr, px, py, r*.22, fl*.5, ang); fs(cr, skin, r*.2)
    tx, ty = rot(flip*r*.78, r*.05)
    ell(cr, tx, ty, r*.2, r*.42, ang-flip*.7); fs(cr, skin, r*.16)
    ell(cr, x, y, r*.82, r*.78, ang); fs(cr, skin, r*.18)

def arm2(cr, sh, el, hd, lw, sleeve, skin, hr, ang=0.0, flip=1):
    for col, w in ((INK, lw+R_OL(lw)), (sleeve, lw)):
        limb(cr, sh, el, w, col); limb(cr, el, hd, w*.92, col)
        ell(cr, el[0], el[1], w*.5, w*.5); cr.set_source_rgb(*col); cr.fill()
    # cuff
    a = math.atan2(hd[1]-el[1], hd[0]-el[0]); cx_, cy_ = hd[0]-math.cos(a)*hr*.9, hd[1]-math.sin(a)*hr*.9
    limb(cr, (cx_, cy_), (cx_+math.cos(a)*hr*.35, cy_+math.sin(a)*hr*.35), lw*.98, H('#EFE6D2'))
    hand2(cr, hd, hr, skin, ang, flip)

def R_OL(lw): return lw*.38

def lan_arms(cr, cx, sy, R, skin, sleeve, pose):
    lw = R*.19; hr = R*.215
    for sgn in (-1, 1):
        sx = cx+sgn*R*.5; sh = (sx, sy)
        if pose == 'up':
            el = (sx+sgn*R*.55, sy+R*.2); hd = (sx+sgn*R*.36, sy-R*.55); ang = sgn*.4+math.pi
        elif pose == 'wide':
            el = (sx+sgn*R*.5, sy+R*.42); hd = (sx+sgn*R*1.0, sy+R*.12); ang = -sgn*1.2
        elif pose == 'hold':
            el = (sx+sgn*R*.42, sy+R*.5); hd = (cx+sgn*R*.12, sy+R*.82); ang = sgn*.3
        elif pose == 'point':
            if sgn > 0: el = (sx+R*.5, sy+R*.3); hd = (sx+R*.98, sy-R*.2); ang = -1.4
            else: el = (sx-R*.2, sy+R*.45); hd = (sx-R*.16, sy+R*.95); ang = 0
        else:
            el = (sx+sgn*R*.26, sy+R*.46); hd = (sx+sgn*R*.2, sy+R*.96); ang = sgn*.1
        arm2(cr, sh, el, hd, lw, sleeve, skin, hr, ang, sgn)

def ba_lan(cr, cx, fy, R, e, body='down', holding=None):
    """Ba Lan, ~60yo retired woman in a small town in Nam Dinh: grey hair in a bun, brown ao ba ba, scarf, round face."""
    skin = H('#EBC29A'); hair = H('#B9B6B4'); shirt = H('#5F8F7A'); pants = H('#3B3433')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#6B4A36'), .3, .62)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    # scarf
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    poly(cr, [(cx-R*.45, ty-R*.05), (cx+R*.45, ty-R*.05), (cx+R*.3, ty+R*.38), (cx, ty+R*.5), (cx-R*.3, ty+R*.38)], H('#E3B04B'), R*.05)
    cr.restore()
    # hair bun behind head
    ell(cr, cx, cy-R*1.08, R*.36, R*.3); fs(cr, hair, R*.05)
    head_shape(cr, cx, cy, R, skin, 1.04, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*1.02, cy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    # wrinkles + soft cheeks
    for s in (-1, 1):
        cr.new_path(); cr.arc(cx+s*R*.55, cy+R*.42, R*.2, .3, 1.5) if s > 0 else cr.arc(cx+s*R*.55, cy+R*.42, R*.2, 1.64, 2.84)
        cr.set_source_rgba(.5, .3, .2, .35); cr.set_line_width(R*.03); cr.stroke()
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.3, ey=.05, my=.5, eye_s=.8, brow_thick=1.0)
    if holding == 'ring':
        ell(cr, cx+R*1.05, ty+R*.9, R*.16, R*.16); fs(cr, None, R*.06)
        cr.set_source_rgb(*H('#FFC93C')); cr.set_line_width(R*.07); cr.new_path(); cr.arc(cx+R*1.05, ty+R*.9, R*.16, 0, 6.3); cr.stroke()
    return cy
