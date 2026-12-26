"""Cast for ep37: ong Tam, head of the (fictional) Phuoc village."""
from chibi import *
from characters import lan_arms


def ong_tam(cr, cx, fy, R, e, body='down', holding=None):
    """Old village head: conical hat, white eyebrows and goatee, brown ao ba ba."""
    skin = H('#D9A577'); white = H('#E8E6E2'); shirt = H('#7A5232'); pants = H('#2E2A2A')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#4A3626'), .3, .62)
    torso(cr, cx, ty, R, R*1.04, R*1.2, shirt)
    stroke_curve(cr, [(cx, ty+R*.05), (cx, ty+R*.6), (cx, ty+R*1.15)], R*.04, H('#3A2418'))
    for k in range(4): ell(cr, cx+R*.09, ty+R*.25+k*R*.24, R*.045, R*.045); fs(cr, H('#E8D8B0'), R*.02)
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    head_shape(cr, cx, cy, R, skin, 1.0, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*.99, cy+R*.12, R*.11, R*.2); fs(cr, skin, R*.05)
        ell(cr, cx+s*R*.93, cy-R*.2, R*.16, R*.3, s*.25); fs(cr, white, R*.04)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.31, ey=.08, my=.52, eye_s=.74, brow_thick=1.2, brow_col=H('#8A847C'))
    poly(cr, [(cx-R*.17, cy+R*.9), (cx+R*.17, cy+R*.9), (cx, cy+R*1.34)], white, R*.045, smooth=False)
    poly(cr, [(cx-R*1.45, cy-R*.5), (cx, cy-R*1.55), (cx+R*1.45, cy-R*.5), (cx, cy-R*.7)], H('#E8CC8A'), R*.07)
    for k in (-.8, -.3, .3, .8):
        stroke_curve(cr, [(cx, cy-R*1.5), (cx+k*R*.65, cy-R*1.05), (cx+k*R*1.25, cy-R*.6)], R*.022, H('#A8884A'))
    return cy
