"""Cast for ep34: chi Mai, owner of a small garment workshop in Binh Duong."""
from chibi import *
from bg import shape
from characters import hair_cap, lan_arms


def chi_mai(cr, cx, fy, R, e, body='down', holding=None):
    """High ponytail, teal work blouse, mustard apron, tape measure around the neck."""
    skin = H('#EFBD93'); hair = H('#241A1C'); shirt = H('#2F8C8A'); pants = H('#38364A'); apron = H('#D89B2E')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#4A3428'), .3, .62)
    shape(cr, [(cx+x*R, cy+y*R) for x, y in [(.5, -1.0), (1.15, -1.16), (1.5, -.6), (1.42, .2), (1.16, .62), (1.12, -.1), (.86, -.6)]], hair, R*.06, smooth=True, ol=INK)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    poly(cr, [(cx-R*.32, ty+R*.34), (cx+R*.32, ty+R*.34), (cx+R*.44, ty+R*1.3), (cx-R*.44, ty+R*1.3)], apron, R*.05)
    rrect(cr, cx-R*.2, ty+R*.72, R*.4, R*.26, R*.05); fs(cr, sh(apron, 1.2), R*.04)
    cr.restore()
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    for s in (-1, 1):
        limb(cr, (cx+s*R*.14, ty), (cx+s*R*.24, ty+R*.78), R*.075, H('#FFE27A'))
    head_shape(cr, cx, cy, R, skin, 1.02, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*1.0, cy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    ell(cr, cx+R*.82, cy-R*.82, R*.14, R*.16); fs(cr, H('#E7476A'), R*.04)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.31, ey=.05, my=.51, eye_s=.88, brow_thick=1.15)
    return cy
