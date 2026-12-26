"""Cast for ep38: bac Binh, long-time grocer in Can Tho."""
from chibi import *
from characters import hair_cap, lan_arms


def bac_binh(cr, cx, fy, R, e, body='down', holding=None):
    """Salt-and-pepper crew cut, round face, white tank-style shirt with open blue shirt, checkered khan ran."""
    skin = H('#D89E70'); hair = H('#8E8A86'); shirt = H('#3F6FA8'); pants = H('#3A3430')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#5A4030'), .32, .62)
    torso(cr, cx, ty, R, R*1.12, R*1.22, shirt)
    cr.save(); rrect(cr, cx-R*.56, ty, R*1.12, R*1.22, R*.28); cr.clip()
    poly(cr, [(cx-R*.24, ty-R*.05), (cx+R*.24, ty-R*.05), (cx+R*.18, ty+R*1.3), (cx-R*.18, ty+R*1.3)], H('#F4F0E6'), R*.045)
    cr.restore()
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    for s in (-1, 1):                                           # khan ran ends
        x0 = cx+s*R*.3
        poly(cr, [(x0-R*.13, ty), (x0+R*.13, ty), (x0+s*R*.06+R*.13, ty+R*.72), (x0+s*R*.06-R*.13, ty+R*.72)], H('#F4F0E6'), R*.04)
        for k in range(4):
            stroke_curve(cr, [(x0-R*.11, ty+R*(.14+k*.16)), (x0+R*.11, ty+R*(.14+k*.16))], R*.035, H('#3A3440'))
    head_shape(cr, cx, cy, R, skin, 1.05, .95)
    for s in (-1, 1):
        ell(cr, cx+s*R*1.03, cy+R*.12, R*.12, R*.21); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.31, ey=.07, my=.54, eye_s=.74, brow_thick=1.3, brow_col=H('#6A6460'))
    for s in (-1, 1):
        stroke_curve(cr, [(cx+s*R*.52, cy+R*.34), (cx+s*R*.44, cy+R*.52), (cx+s*R*.36, cy+R*.62)], R*.028, H('#9A6444'))
    return cy
