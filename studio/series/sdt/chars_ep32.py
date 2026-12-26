"""Cast for ep32: chi Hanh, owner of a small gold shop in Hanoi (same rig as characters.py)."""
from chibi import *
from bg import shape
from characters import hair_cap, lan_arms


def chi_hanh(cr, cx, fy, R, e, body='down', holding=None):
    """~40yo: black bob with side locks, gold hairpin and earrings, burgundy blouse with cream collar, gold necklace."""
    skin = H('#F3C9A2'); hair = H('#2A1D22'); shirt = H('#9B2F4F'); pants = H('#2E2A3A')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#5A2A30'), .3, .62)
    # hair behind the head (bob to the shoulders)
    shape(cr, [(cx+x*R, cy+y*R) for x, y in [(-1.02, -.5), (-.6, -1.04), (0, -1.14), (.6, -1.04), (1.02, -.5), (1.2, .35), (1.14, .86), (.74, .9), (.5, .5), (-.5, .5), (-.74, .9), (-1.14, .86), (-1.2, .35)]],
          hair, R*.06, smooth=True, ol=INK)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    for s in (-1, 1):
        poly(cr, [(cx, ty+R*.36), (cx+s*R*.42, ty-R*.04), (cx+s*R*.12, ty-R*.08)], H('#F6E9D2'), R*.04)
    cr.restore()
    cr.new_path(); cr.move_to(cx-R*.2, ty+R*.16); cr.curve_to(cx-R*.12, ty+R*.62, cx+R*.12, ty+R*.62, cx+R*.2, ty+R*.16)
    cr.set_source_rgb(*H('#FFC93C')); cr.set_line_width(R*.04); cr.stroke()
    ell(cr, cx, ty+R*.54, R*.07, R*.08); fs(cr, H('#FFC93C'), R*.03)
    head_shape(cr, cx, cy, R, skin, 1.0, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*.98, cy+R*.14, R*.1, R*.18); fs(cr, skin, R*.05)
        ell(cr, cx+s*R*.99, cy+R*.38, R*.075, R*.075); fs(cr, H('#FFC93C'), R*.035)
    hair_cap(cr, cx, cy, R, hair)
    rrect(cr, cx+R*.5, cy-R*.82, R*.34, R*.11, R*.05); fs(cr, H('#FFC93C'), R*.035)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.3, ey=.05, my=.5, eye_s=.86, brow_thick=1.0)
    return cy
