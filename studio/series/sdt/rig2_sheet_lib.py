"""Small shared props for rig2 scripts."""
import math
from rig2 import H, paint, oval

def phone(x, y, w, h, back=True):
    def f(cr):
        cr.save(); cr.translate(x, y); r = w*.14
        cr.new_sub_path(); cr.arc(w/2-r, -h/2+r, r, -math.pi/2, 0); cr.arc(w/2-r, h/2-r, r, 0, math.pi/2)
        cr.arc(-w/2+r, h/2-r, r, math.pi/2, math.pi); cr.arc(-w/2+r, -h/2+r, r, math.pi, 1.5*math.pi); cr.close_path()
        paint(cr, H('#2A2636'), w*.04); oval(cr, -w*.24, -h*.33, w*.09, w*.09); paint(cr, H('#6A7490'), w*.025); cr.restore()
    return f
