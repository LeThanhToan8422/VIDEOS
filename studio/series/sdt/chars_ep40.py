"""Cast for ep40: chi Ha (35, office worker) and three friends: anh Dung (gold), chi Phuong (USD), Khoa (Bitcoin)."""
from chibi import *
from characters import hair_cap, lan_arms

STATE = dict(friend=None, talk='ha')        # set every frame by direction.mood


def person(cr, cx, fy, R, e, body, skin, hair, shirt, pants, shoe, style):
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    if style == 'long':                                         # chi Ha: long hair behind
        rrect(cr, cx-R*1.14, cy-R*.55, R*2.28, R*2.05, R*.7); fs(cr, hair, R*.06)
    if style == 'pony':                                         # chi Phuong: high ponytail
        ell(cr, cx+R*1.12, cy-R*.35, R*.34, R*.72); fs(cr, hair, R*.06)
    legs(cr, cx, ly, R, pants, shoe, .29, .62)
    torso(cr, cx, ty, R, R*(1.14 if style == 'dung' else 1.0), R*1.2, shirt)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    if style == 'long':
        poly(cr, [(cx-R*.3, ty-R*.05), (cx+R*.3, ty-R*.05), (cx, ty+R*.55)], H('#F6F2EA'), R*.045)
    if style == 'dung':
        for k in (-1, 0, 1): stroke_curve(cr, [(cx+k*R*.26, ty), (cx+k*R*.26, ty+R*1.2)], R*.04, H('#F2D88A'))
    cr.restore()
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    if style == 'khoa':                                         # hoodie collar + strings
        rrect(cr, cx-R*.48, ty-R*.08, R*.96, R*.28, R*.14); fs(cr, sh(shirt, .8), R*.045)
        for s in (-1, 1): stroke_curve(cr, [(cx+s*R*.14, ty+R*.16), (cx+s*R*.17, ty+R*.6)], R*.045, H('#F4F0E6'))
    head_shape(cr, cx, cy, R, skin, 1.02, .94)
    if style in ('dung', 'khoa'):
        for s in (-1, 1):
            ell(cr, cx+s*R*1.0, cy+R*.12, R*.12, R*.2); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    if style == 'khoa':
        for k, dx in enumerate((-.42, -.08, .28)):
            poly(cr, [(cx+R*dx, cy-R*.84), (cx+R*(dx+.14), cy-R*(1.2+.06*(k % 2))), (cx+R*(dx+.34), cy-R*.82)], hair, R*.045)
    e = dict(e)
    if style in ('long', 'pony'): e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.31, ey=.08, my=.54, eye_s=.95 if style in ('long', 'pony') else .8, brow_thick=.85 if style in ('long', 'pony') else 1.25)
    if style == 'pony':
        for s in (-1, 1):
            rrect(cr, cx+s*R*.31-R*.24, cy-R*.1, R*.48, R*.36, R*.12)
            cr.set_source_rgb(*H('#8A2A3A')); cr.set_line_width(R*.045); cr.stroke()
        stroke_curve(cr, [(cx-R*.07, cy+R*.03), (cx+R*.07, cy+R*.03)], R*.04, H('#8A2A3A'))


WHO = dict(
    ha=('#F0C49C', '#2E201C', '#3F8F86', '#2E3448', '#7A4A3A', 'long'),
    dung=('#DCA274', '#1E1A1C', '#B8842A', '#3A342E', '#3A2A20', 'dung'),
    phuong=('#EFC29A', '#4A2A20', '#8A4A9A', '#332C40', '#5A2A3A', 'pony'),
    khoa=('#E8B488', '#22202A', '#3A4660', '#22242C', '#E8E4DA', 'khoa'))


def draw(name, cr, cx, fy, R, e, body):
    skin, hair, shirt, pants, shoe, style = WHO[name]
    person(cr, cx, fy, R, e, body, H(skin), H(hair), H(shirt), H(pants), H(shoe), style)


def hoi_ban(cr, cx, fy, R, e, body='down', holding=None):
    friend, talk = STATE['friend'], STATE['talk']
    if not friend:
        draw('ha', cr, cx, fy, R, e, body)
    else:
        r = R*.8; quiet = dict(e, mouth='smile')
        for name, x in (('ha', cx-r*1.9), (friend, cx+r*1.9)):
            on = talk == name
            draw(name, cr, x, fy, r, e if on else quiet, body if on else 'down')
    return fy-R*2.5
