"""Cast for ep36: ong Thanh, 45yo owner of a building-material store in Da Nang."""
from chibi import *
from characters import hair_cap, lan_arms


def ong_thanh(cr, cx, fy, R, e, body='down', holding=None):
    """Receding grey-flecked hair, thick moustache, olive polo shirt, khaki trousers, pen in chest pocket."""
    skin = H('#DFA87C'); hair = H('#35302E'); shirt = H('#6E7F3E'); pants = H('#8A7454')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#3A2A20'), .32, .62)
    torso(cr, cx, ty, R, R*1.12, R*1.22, shirt)
    cr.save(); rrect(cr, cx-R*.56, ty, R*1.12, R*1.22, R*.28); cr.clip()
    for s in (-1, 1):
        poly(cr, [(cx, ty+R*.24), (cx+s*R*.36, ty-R*.04), (cx+s*R*.06, ty-R*.08)], H('#8CA052'), R*.04)
    rrect(cr, cx+R*.16, ty+R*.4, R*.28, R*.3, R*.04); fs(cr, sh(shirt, .85), R*.035)
    cr.restore()
    rrect(cr, cx+R*.24, ty+R*.28, R*.07, R*.26, R*.02); fs(cr, H('#E7476A'), R*.025)
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    head_shape(cr, cx, cy, R, skin, 1.04, .96)
    for s in (-1, 1):
        ell(cr, cx+s*R*1.02, cy+R*.12, R*.12, R*.21); fs(cr, skin, R*.05)
    for s in (-1, 1):
        ell(cr, cx+s*R*.82, cy-R*.42, R*.26, R*.42, s*.35); fs(cr, hair, R*.045)
    for k in (-1, 0, 1):
        stroke_curve(cr, [(cx+k*R*.2, cy-R*.93), (cx+k*R*.2+R*.12, cy-R*.82), (cx+k*R*.2+R*.3, cy-R*.82)], R*.045, hair)
    e = dict(e); e.setdefault('blush', False)
    face(cr, cx, cy, R, e, ex=.31, ey=.03, my=.6, eye_s=.8, brow_thick=1.6)
    for s in (-1, 1):
        ell(cr, cx+s*R*.17, cy+R*.42, R*.2, R*.08, s*.22); fs(cr, hair, R*.03)
    return cy
