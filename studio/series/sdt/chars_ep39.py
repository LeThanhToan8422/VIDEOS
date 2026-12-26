"""Cast for ep39: two fictional friends, Ha (Tokyo) and Tuan (Zurich). `duo` draws one or both."""
from chibi import *
from characters import hair_cap, lan_arms

STATE = dict(show='both', talk='both')      # set every frame by direction.mood


def ha(cr, cx, fy, R, e, body='down'):
    """Young woman: dark brown bob with hair clip, coral cardigan over white top."""
    skin = H('#F0C49C'); hair = H('#3A2620'); shirt = H('#E8705A'); skirt = H('#2E3A58')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    rrect(cr, cx-R*1.16, cy-R*.55, R*2.32, R*1.42, R*.62); fs(cr, hair, R*.06)   # bob behind head
    legs(cr, cx, ly, R, skirt, H('#8A4A3A'), .27, .62)
    torso(cr, cx, ty, R, R*1.0, R*1.2, shirt)
    cr.save(); rrect(cr, cx-R*.5, ty, R*1.0, R*1.2, R*.28); cr.clip()
    poly(cr, [(cx-R*.24, ty-R*.05), (cx+R*.24, ty-R*.05), (cx, ty+R*.62)], H('#F6F2EA'), R*.045)
    cr.restore()
    for k in range(3):
        ell(cr, cx, ty+R*(.74+k*.15), R*.04, R*.04); fs(cr, H('#FFE9C0'), R*.02)
    lan_arms(cr, cx, ty+R*.2, R, skin, shirt, body)
    head_shape(cr, cx, cy, R, skin, 1.02, .94)
    hair_cap(cr, cx, cy, R, hair)
    rrect(cr, cx+R*.5, cy-R*.62, R*.34, R*.13, R*.06); fs(cr, H('#FFD23C'), R*.035)
    e = dict(e); e.setdefault('blush', True)
    face(cr, cx, cy, R, e, ex=.31, ey=.08, my=.54, eye_s=.95, brow_thick=.85)


def tuan(cr, cx, fy, R, e, body='down'):
    """Young man: short black hair, round glasses, navy winter coat and grey scarf."""
    skin = H('#E3AE80'); hair = H('#1E1A1C'); coat = H('#2C4A72'); pants = H('#33302E')
    ly = fy-R*.62; ty = ly-R*1.05; cy = ty-R*.85
    legs(cr, cx, ly, R, pants, H('#4A3428'), .3, .62)
    torso(cr, cx, ty, R, R*1.1, R*1.22, coat)
    stroke_curve(cr, [(cx, ty+R*.42), (cx, ty+R*1.18)], R*.035, H('#182C48'))
    lan_arms(cr, cx, ty+R*.2, R, skin, coat, body)
    rrect(cr, cx-R*.5, ty-R*.08, R*1.0, R*.3, R*.14); fs(cr, H('#B8BCC4'), R*.05)
    rrect(cr, cx+R*.12, ty+R*.1, R*.26, R*.62, R*.08); fs(cr, H('#B8BCC4'), R*.05)
    head_shape(cr, cx, cy, R, skin, 1.0, .94)
    for s in (-1, 1):
        ell(cr, cx+s*R*.99, cy+R*.12, R*.12, R*.2); fs(cr, skin, R*.05)
    hair_cap(cr, cx, cy, R, hair)
    face(cr, cx, cy, R, dict(e), ex=.31, ey=.08, my=.56, eye_s=.8, brow_thick=1.25)
    for s in (-1, 1):
        cr.new_path(); cr.arc(cx+s*R*.31, cy+R*.08, R*.24, 0, 6.3)
        cr.set_source_rgb(*H('#3A2A20')); cr.set_line_width(R*.045); cr.stroke()
    stroke_curve(cr, [(cx-R*.07, cy+R*.06), (cx+R*.07, cy+R*.06)], R*.04, H('#3A2A20'))


def duo(cr, cx, fy, R, e, body='down', holding=None):
    show, talk = STATE['show'], STATE['talk']
    quiet = dict(e, mouth='smile')
    if show == 'ha': ha(cr, cx, fy, R, e, body)
    elif show == 'tuan': tuan(cr, cx, fy, R, e, body)
    else:
        r = R*.8
        for fn, name, x in ((ha, 'ha', cx-r*1.9), (tuan, 'tuan', cx+r*1.9)):
            on = talk in (name, 'both')
            fn(cr, x, fy, r, e if on else quiet, body if on else 'down')
    return fy-R*2.5
