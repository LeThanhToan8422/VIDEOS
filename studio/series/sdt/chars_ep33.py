"""Cast for ep33: anh Quan, 30yo accountant in Hanoi about to get married."""
from chibi import *
from characters import hair_cap, lan_arms


def anh_quan(cr, cx, fy, R, e, body='down', holding=None):
    """Side-parted short hair, rectangular glasses, light blue shirt, navy tie, dark trousers."""
    skin = H('#F2C69B'); hair = H('#231C1E'); shirt = H('#7FB2DE'); pants = H('#2F3550')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#2A1E1A'), .3, .62)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    for s in (-1, 1):
        poly(cr, [(cx, ty+R*.16), (cx+s*R*.34, ty-R*.04), (cx+s*R*.08, ty-R*.08)], H('#F7F4EC'), R*.04)
    poly(cr, [(cx-R*.09, ty+R*.16), (cx+R*.09, ty+R*.16), (cx+R*.14, ty+R*.82), (cx, ty+R*1.0), (cx-R*.14, ty+R*.82)], H('#2C3E78'), R*.04)
    rrect(cr, cx-R*.52, ty+R*1.02, R*1.04, R*.14, 2); fs(cr, H('#3A2A22'), R*.03)
    cr.restore()
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    head_shape(cr, cx, cy, R, skin, 1.0, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*.99, cy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    stroke_curve(cr, [(cx+R*.22, cy-R*.98), (cx+R*.34, cy-R*.72), (cx+R*.62, cy-R*.6)], R*.035, H('#6A5A60'))
    e = dict(e); e.setdefault('blush', False)
    face(cr, cx, cy, R, e, ex=.33, ey=.05, my=.52, eye_s=.74, brow_thick=1.3)
    for s in (-1, 1):
        rrect(cr, cx+s*R*.33-R*.25, cy+R*.05-R*.2, R*.5, R*.4, R*.12); fs(cr, None, R*.045)
    stroke_curve(cr, [(cx-R*.08, cy+R*.02), (cx, cy-R*.02), (cx+R*.08, cy+R*.02)], R*.045)
    return cy
