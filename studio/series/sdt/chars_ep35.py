"""Cast for ep35: chi Linh, finance director of an equipment importer in HCMC."""
from chibi import *
from bg import shape
from characters import hair_cap, lan_arms


def chi_linh(cr, cx, fy, R, e, body='down', holding=None):
    """Short bob with side fringe, thin round glasses, navy blazer over white top, pearl earrings."""
    skin = H('#F5CDA8'); hair = H('#3A2420'); suit = H('#27365E'); pants = H('#22283E')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#1A1418'), .3, .62)
    shape(cr, [(cx+x*R, cy+y*R) for x, y in [(-1.04, -.5), (-.6, -1.06), (0, -1.16), (.6, -1.06), (1.04, -.5), (1.14, .3), (.92, .66), (.62, .42), (-.62, .42), (-.92, .66), (-1.14, .3)]], hair, R*.06, smooth=True, ol=INK)
    torso(cr, cx, ty, R, R*1.0, R*1.2, suit)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    poly(cr, [(cx-R*.26, ty-R*.05), (cx+R*.26, ty-R*.05), (cx, ty+R*.7)], H('#F8F5EE'), R*.045)
    cr.restore()
    ell(cr, cx+R*.3, ty+R*.55, R*.07, R*.07); fs(cr, H('#FFC93C'), R*.03)
    lan_arms(cr, cx, ty+R*.2, R, skin, suit, body)
    head_shape(cr, cx, cy, R, skin, 1.0, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*.99, cy+R*.36, R*.08, R*.08); fs(cr, H('#FFFFFF'), R*.035)
    hair_cap(cr, cx, cy, R, hair)
    shape(cr, [(cx+x*R, cy+y*R) for x, y in [(-.9, -.55), (-.3, -1.0), (.55, -.86), (.1, -.62), (-.5, -.36)]], hair, R*.04, smooth=True, ol=INK)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.32, ey=.06, my=.52, eye_s=.76, brow_thick=1.1)
    for s in (-1, 1):
        ell(cr, cx+s*R*.32, cy+R*.07, R*.24, R*.22); fs(cr, None, R*.035)
    stroke_curve(cr, [(cx-R*.09, cy+R*.05), (cx, cy+R*.02), (cx+R*.09, cy+R*.05)], R*.035)
    return cy
