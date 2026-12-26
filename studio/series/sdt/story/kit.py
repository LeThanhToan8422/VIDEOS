"""Shared scene helpers for episodes 35-40 (registers no shots).
Layout rule: information above y=1000, narrator small at the bottom."""
import math
from engine import clamp, ease, pop, mix, lit, soften
from lib import *

F = 1500

def obj(s, fn, sh=.34): lit(s, fn, sh)
def who_(s, who, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, who, x, fy, R, face, pose, **kw)
def ex(s, x=540, fy=F+100, R=115, face='calm', pose='explain', **kw): kw.setdefault('say', True); act(s, EXPERT, x, fy, R, face, pose, **kw)
def S(s, kind='stage', z=(1.0, 1.1), f=(540, 960), **kw): s.cam(z[0], z[1], *f); stage(s, kind, **kw); return s.cr
def head(s, t, a=.05, y=290, size=44, c='#1C2438'): tag(s.cr, 540, y, t, c, size, k=s.at(a))
def lab(s, x, y, t, a=.2, size=36, c='#1C2438', w=None): tag(s.cr, x, y, t, c, size, k=s.at(a), w=w)
def red(s, t, a=.4, y=960, size=44): tag(s.cr, 540, y, t, '#C8202C', size, k=s.at(a))
def put(s, x, y, a, fn, sh=.3):
    """object that pops in at fraction a; fn(cr) draws it around (x, y)"""
    obj(s, lambda cr: scaled(cr, x, y, s.at(a), fn), sh)

def panel(s, x, y, w, h, top, big, size=96, a=0., bc='#FFD97A'):
    def d(cr):
        box(cr, x-w/2, y-h/2, w, h, '#1C2438', 28, 8)
        text(cr, top, x, y-h/2+58, 40, '#C8D8F0', maxw=w-40); text(cr, big, x, y+h/2-44, size, bc, maxw=w-40)
    put(s, x, y, a, d, .34)

def usd(s, x, y, r, a=0.): put(s, x, y, a, lambda c: coin(c, x, y, r, '$'))
def vnd(s, x, y, r, a=0.): put(s, x, y, a, lambda c: coin(c, x, y, r, '₫', '#F4A23C'))

def warn(cr, x, y, w):
    poly(cr, [(x, y-w*.6), (x+w*.6, y+w*.45), (x-w*.6, y+w*.45)], '#FFCE3C', 9); text(cr, '!', x, y+w*.32, w*.7, '#8A1A10')

def oil(cr, x, y, w):
    box(cr, x-w/2, y-w*1.2, w, w*1.2, '#3A3E52', 26, 8)
    for k in (.3, .8): line(cr, [(x-w/2, y-w*1.2*k), (x+w/2, y-w*1.2*k)], '#8A90A8', 10)
    ell(cr, x, y-w*.65, w*.14, w*.19, '#FFCE3C', 4)

def pie(s, x, y, r, frac, c='#FFCE3C'):
    cr = s.cr
    obj(s, lambda c_: ell(c_, x, y, r, r, '#8A90A8', 9))
    if frac > .001:
        cr.new_sub_path(); cr.move_to(x, y); cr.arc(x, y, r, -math.pi/2, -math.pi/2+math.tau*frac); cr.close_path()
        col(cr, c); cr.fill_preserve(); col(cr, INK); cr.set_line_width(8); cr.stroke()

def bank_box(cr, x, y, w=250, label='NGÂN HÀNG'):
    poly(cr, [(x-w/2, y-w*.28), (x, y-w*.55), (x+w/2, y-w*.28)], '#D8D4E0', 7)
    for k in range(4): box(cr, x-w*.4+k*w*.245, y-w*.27, w*.09, w*.45, '#E8E4EE', 6, 5)
    box(cr, x-w/2, y+w*.18, w, w*.16, '#C8C4D0', 6, 6); text(cr, label, x, y+w*.3, w*.1, '#2A2A48', maxw=w-16)

def card_txt(s, x, y, w, h, title_, a=0., c='#1C2438', tc='#FFFFFF', size=56):
    def d(cr):
        box(cr, x-w/2, y-h/2, w, h, c, 30, 8); text(cr, title_, x, y+size*.35, size, tc, maxw=w-40)
    put(s, x, y, a, d, .34)

def tank(s, x, y, w, h, level, label='', c='#4AA8E0'):
    """glass water tank standing on y"""
    cr = s.cr
    obj(s, lambda c_: box(c_, x-w/2, y-h, w, h, '#2A2A48', 20, 10), .2)
    top = y-12-(h-30)*clamp(level)
    pts = [(x-w/2+12+k*(w-24)/12, top+math.sin(k+s.t*4)*7) for k in range(13)]
    poly(cr, pts+[(x+w/2-12, y-12), (x-w/2+12, y-12)], c, 0)
    if label: text(cr, label, x, y-h*.45, w*.22, '#FFFFFF', maxw=w-30)

def tap(s, x, y):
    obj(s, lambda c: (box(c, x-60, y-24, 120, 48, '#B8B8C8', 14, 7), box(c, x+30, y, 38, 70, '#B8B8C8', 8, 7), ell(c, x-10, y-46, 40, 16, '#E8303A', 6)))

def drops(s, x, y0, y1, n=4, c='#6AC8F0', speed=1.2):
    for k in range(n):
        v = (s.t*speed+k/n) % 1; ell(s.cr, x, mix(y0, y1, v), 14, 22, c, 4)

def timeline(s, years, y=640, a=0.):
    n = len(years)
    for k, y_ in enumerate(years):
        x = 540+(k-(n-1)/2)*310
        put(s, x, y, a+k*.2, lambda c, x=x, y_=y_: calendar(c, x, y, 270, 'NĂM', y_))

def next_ep(s, host, friend, sym='?'):
    """standard teaser for the following episode"""
    obj(s, lambda c: tv(c, 540, 620, 760, 'TẬP TIẾP THEO', lambda c2: text(c2, sym, 540, 660, 190, '#FFD97A')))
    act(s, friend, 280, F+80, 130, 'happy', 'wave'); ex(s, 790, F+80, 130, 'happy', 'point_l')
