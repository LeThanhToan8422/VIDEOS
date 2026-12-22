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
