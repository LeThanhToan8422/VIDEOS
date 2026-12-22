import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo, os
from bg import *
from characters import cup

FLOOR = 1500

def awning(cr, x, y, w, h, c1, c2, n=8):
    sw = w/n
    for i in range(n):
        poly(cr, [(x+i*sw, y), (x+(i+1)*sw, y), (x+(i+1)*sw+6, y+h), (x+i*sw-6, y+h)], c1 if i % 2 == 0 else c2, 3.5)
    for i in range(n):
        ell(cr, x+i*sw+sw/2, y+h, sw/2+3, 9); fs(cr, c1 if i % 2 == 0 else c2, 3.5)

def tube_house(cr, x, base, w, h, col, seed, wins=True):
    rnd = random.Random(seed)
    rrect(cr, x, base-h, w, h, 4); fs(cr, col, 4)
    apoly(cr, [(x+w*.7, base-h), (x+w, base-h), (x+w, base), (x+w*.7, base)], (0, 0, 0, .12))
    rrect(cr, x-8, base-h-14, w+16, 18, 4); fs(cr, sh(col, .8), 4)
    if wins:
        for fy_ in range(int(base-h+40), int(base-90), 120):
            for wx in (x+w*.2, x+w*.58):
                rrect(cr, wx, fy_, w*.22, 72, 4); fs(cr, H('#8FC3DA') if rnd.random() < .7 else H('#2A3550'), 3.5)
                cr.new_path(); cr.move_to(wx+w*.11, fy_); cr.line_to(wx+w*.11, fy_+72); cr.set_source_rgb(*INK); cr.set_line_width(2.5); cr.stroke()

def palm(cr, x, y, h, lean=1, seed=1):
    rnd = random.Random(seed)
    cr.new_path(); cr.move_to(x-h*.03, y); cr.curve_to(x+lean*h*.05, y-h*.4, x+lean*h*.1, y-h*.7, x+lean*h*.14, y-h)
    cr.set_source_rgb(*INK); cr.set_line_width(h*.075); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke_preserve()
    cr.set_source_rgb(*H('#8A6A45')); cr.set_line_width(h*.055); cr.stroke()
    tx, ty = x+lean*h*.14, y-h
    for k in range(9):
        a = -math.pi/2+(k-4)*0.42+rnd.uniform(-.08, .08)
        leaf(cr, tx, ty, h*.5, a+math.pi*0+0.0 if False else a, H('#3E9B4F') if k % 2 else H('#35893F'))
    for dx in (-.03, .03):
        ell(cr, tx+dx*h, ty+h*.03, h*.03, h*.03); fs(cr, H('#7A5230'), 2.5)

def cafe():
    LY = Layers()
    # ------------------------------------------------ far: morning sky, Son Tra mountain, sea haze
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#3F8FD8'), (.22, '#7CC3EE'), (.42, '#C6E6F2'), (.52, '#FFE9BE'), (.62, '#FFC98A'), (1, '#E9B07A')])
    # sun + god rays
    sx_, sy_ = 800, 700
    rgrad(cr, sx_, sy_, 640, (1, .88, .55), .8, 0)
    for k in range(14):
        a0 = -math.pi+k*math.pi/13; w0 = .05
        cr.new_path(); cr.move_to(sx_, sy_); cr.line_to(sx_+math.cos(a0-w0)*1500, sy_+math.sin(a0-w0)*1500); cr.line_to(sx_+math.cos(a0+w0)*1500, sy_+math.sin(a0+w0)*1500); cr.close_path()
        cr.set_source_rgba(1, .95, .7, .07); cr.fill()
    ell(cr, sx_, sy_, 70, 70); cr.set_source_rgb(1, .96, .74); cr.fill()
    ell(cr, sx_, sy_, 50, 50); cr.set_source_rgb(1, .99, .9); cr.fill()
    # layered clouds: high wispy streaks, mid puffy with shaded undersides
    for (x0, y0, wd) in ((60, 180, 420), (560, 90, 520), (420, 420, 460), (-40, 560, 380)):
        for k in range(5):
            ell(cr, x0+wd*(.1+.2*k), y0+(k%2)*14, wd*.14, 16); cr.set_source_rgba(1, 1, 1, .45); cr.fill()
    for (cx_, cy_, s_) in ((170, 320, 1.15), (790, 250, 1.3), (880, 880, .9), (60, 830, .8)):
        cloud2(cr, cx_, cy_, s_, (1, .98, .95), (.93, .8, .78))
    # birds
    for (bx, by, bs) in ((300, 560, 1.0), (360, 520, .8), (430, 575, .7)):
        cr.new_path(); cr.move_to(bx-26*bs, by); cr.curve_to(bx-12*bs, by-18*bs, bx-2*bs, by-8*bs, bx, by); cr.curve_to(bx+2*bs, by-8*bs, bx+12*bs, by-18*bs, bx+26*bs, by)
        cr.set_source_rgb(*INK); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    # Son Tra: two ridges (far pale, near green with tree texture)
    peak_range(cr, 960, 300, H('#A9C9D6'), 4, lw=0)
    peak_range(cr, 990, 250, H('#6F9E94'), 9, lw=0)
    rr = random.Random(5)
    for _ in range(60):
        tx = rr.uniform(0, W); ty = rr.uniform(850, 985)
        ell(cr, tx, ty, rr.uniform(14, 26), rr.uniform(8, 14)); cr.set_source_rgba(.25, .5, .4, .35); cr.fill()
    hills(cr, 1000, 40, H('#4F8F80'), 7, 160)
    fog(cr, 880, 260, (1, .93, .8), .5)
    # sea strip + sailing boat
    vgrad(cr, 0, 960, W, 190, [(0, '#8CC9DA'), (1, '#4FA0C0')])
    for i in range(40):
        r = random.Random(i); x = r.uniform(0, W); y = r.uniform(1020, 1140)
        cr.new_path(); cr.move_to(x, y); cr.line_to(x+r.uniform(30, 80), y); cr.set_source_rgba(1, 1, 1, .45); cr.set_line_width(3); cr.stroke()
    for i in range(26):
        r = random.Random(100+i); x = 800+r.uniform(-140, 140); y = r.uniform(965, 1140)
        cr.new_path(); cr.move_to(x, y); cr.line_to(x+r.uniform(20, 60), y); cr.set_source_rgba(1, .95, .7, .8); cr.set_line_width(4); cr.stroke()
    # ------------------------------------------------ mid: street row of tube houses + palms (soft)
    cr = LY.begin('mid')
    cols = ['#F2B6A0', '#F4D58A', '#9FD3C7', '#E9A1B2', '#B9C8F0', '#F6C58B']
    x = -60; i = 0
    while x < W:
        w = 130+random.Random(i).randint(0, 50); h = random.Random(i+40).randint(250, 430)
        tube_house(cr, x, 1290, w, h, H(cols[i % len(cols)]), i); x += w+random.Random(i+7).randint(30, 110); i += 1
    palm(cr, 70, 1300, 380, 1, 2); palm(cr, 1010, 1300, 420, -1, 5)
    fog(cr, 1050, 220, (1, .92, .78), .35)
    # ------------------------------------------------ ground: street + pavement
    cr = LY.begin('ground')
    vgrad(cr, 0, 1250, W, 670, [(0, '#C9BBA8'), (1, '#A99886')])
    vgrad(cr, 0, 1380, W, 540, [(0, '#D8C9AE'), (1, '#B8A688')])
    for k, y in enumerate((1380, 1450, 1540, 1650, 1790)):
        cr.new_path(); cr.move_to(0, y); cr.line_to(W, y); cr.set_source_rgba(.4, .3, .2, .3); cr.set_line_width(3); cr.stroke()
    rnd = random.Random(9)
    for r_, y0, y1 in ((0, 1380, 1450), (1, 1450, 1540), (2, 1540, 1650), (3, 1650, 1790), (4, 1790, 1920)):
        step = 130+r_*30; off = (r_ % 2)*step/2
        for x in range(int(-off), W+step, step):
            cr.new_path(); cr.move_to(x, y0); cr.line_to(x-(x-W/2)*.02, y1); cr.set_source_rgba(.4, .3, .2, .25); cr.set_line_width(2.5); cr.stroke()
    shadow(cr, 540, 1510, 520, 60, .32)
    rrect(cr, -10, 1690, W+20, 26, 4); fs(cr, H('#E3D9C4'), 4)
    vgrad(cr, 0, 1716, W, 204, [(0, '#6E6A6A'), (1, '#4F4B4F')])
    for x in range(20, W, 190):
        rrect(cr, x, 1830, 110, 14, 4); cr.set_source_rgba(1, 1, 1, .8); cr.fill()
    # ------------------------------------------------ props: the cafe shopfront + tables
    cr = LY.begin('props')
    cr.save(); cr.translate(540, 1440); cr.scale(.72, .72); cr.translate(-540, -1440)
    # building body
    rrect(cr, 40, 720, 1000, 720, 6); fs(cr, H('#F6E7C8'), 5)
    apoly(cr, [(820, 720), (1040, 720), (1040, 1440), (820, 1440)], (.4, .25, .1, .10))
    rrect(cr, 20, 690, 1040, 50, 6); fs(cr, H('#A8472E'), 5)
    # upper floor window + flower balcony
    rrect(cr, 120, 790, 300, 210, 8); fs(cr, H('#9AD1E6'), 5)
    rrect(cr, 640, 790, 300, 210, 8); fs(cr, H('#9AD1E6'), 5)
    for wx in (120, 640):
        cr.new_path(); cr.move_to(wx+150, 790); cr.line_to(wx+150, 1000); cr.move_to(wx, 895); cr.line_to(wx+300, 895); cr.set_source_rgb(*INK); cr.set_line_width(5); cr.stroke()
        apoly(cr, [(wx+30, 800), (wx+110, 800), (wx+40, 1030), (wx-20, 1030)], (1, 1, 1, .22))
        rrect(cr, wx-14, 996, 328, 34, 6); fs(cr, H('#8A5A38'), 4)
        for k in range(9):
            ell(cr, wx+8+k*36, 990, 16, 16); fs(cr, H(['#E7476A', '#F4B83D', '#FFFFFF'][k % 3]), 3)
    # sign board
    rrect(cr, 280, 590, 520, 150, 16); fs(cr, H('#5A2E1A'), 6)
    rrect(cr, 294, 604, 492, 122, 10); fs(cr, H('#8A4B26'), 3)
    wood(cr, 294, 604, 492, 122, H('#8A4B26'), 3)
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(70); cr.set_source_rgb(*H('#FFD97A'))
    t = 'CÀ PHÊ NAM'; ext = cr.text_extents(t); cr.move_to(540-ext.width/2-ext.x_bearing, 683); cr.show_text(t)
    # shopfront opening, counter, shelves, coffee machine
    rrect(cr, 90, 1080, 900, 360, 10); fs(cr, H('#4A2E22'), 5)
    vgrad(cr, 98, 1088, 884, 344, [(0, '#8A5A3C'), (1, '#5A3A28')])
    for sy in (1150, 1235):
        rrect(cr, 130, sy, 380, 16, 4); fs(cr, H('#C9A56B'), 3)
        for k in range(7):
            c = [H('#F4F0E6'), H('#D9693C'), H('#5BA88C'), H('#E9C25A')][k % 4]
            rrect(cr, 148+k*52, sy-46, 34, 46, 6); fs(cr, c, 3)
    rrect(cr, 560, 1135, 380, 220, 14); fs(cr, H('#CED3D8'), 5)
    rrect(cr, 580, 1155, 340, 70, 8); fs(cr, H('#2A3340'), 4)
    for k in range(3): ell(cr, 640+k*100, 1190, 24, 24); fs(cr, H(['#6EE7A0', '#F4B83D', '#E7476A'][k]), 3)
    for k in range(2):
        rrect(cr, 640+k*140, 1280, 28, 50, 6); fs(cr, H('#9AA3AD'), 3)
        cup(cr, 654+k*140, 1352, 54, steam=False)
    rrect(cr, 90, 1360, 900, 100, 10); fs(cr, H('#B87A45'), 5)
    wood(cr, 90, 1360, 900, 100, H('#B87A45'), 11)
    rrect(cr, 90, 1352, 900, 24, 8); fs(cr, H('#D7A56A'), 4)
    # awning
    awning(cr, 50, 1050, 980, 56, H('#D9382C'), H('#FFF3DC'), 10)
    # string lanterns
    for i, x in enumerate((130, 330, 540, 750, 950)):
        lantern(cr, x, 1190+(i % 2)*10, .5, glow=False)
    cr.restore()
    # cafe table set (left) + scooter (right)
    for tx in (190, 520):
        shadow(cr, tx, 1500, 130, 20, .4)
        ell(cr, tx, 1420, 108, 24); fs(cr, H('#D9A066'), 5)
        rrect(cr, tx-10, 1440, 20, 60, 6); fs(cr, H('#5A3A28'), 4)
        ell(cr, tx, 1502, 52, 11); fs(cr, H('#5A3A28'), 4)
        cup(cr, tx-30, 1412, 46); cup(cr, tx+34, 1418, 40, steam=False)
        for sx in (-1, 1):
            ell(cr, tx+sx*160, 1456, 48, 18); fs(cr, H('#E7476A') if tx == 190 else H('#3FA2D9'), 4)
            rrect(cr, tx+sx*160-6, 1470, 12, 50, 4); fs(cr, H('#5A3A28'), 3)
    # scooter (Vespa-style)
    sx0, sy0 = 900, 1575
    shadow(cr, sx0, sy0+8, 150, 16, .4)
    for wx in (sx0-95, sx0+95):
        ell(cr, wx, sy0-36, 40, 40); fs(cr, H('#222222'), 5); ell(cr, wx, sy0-36, 15, 15); fs(cr, H('#BBBBBB'), 3)
    poly(cr, [(sx0-110, sy0-70), (sx0-60, sy0-125), (sx0+10, sy0-120), (sx0+30, sy0-75), (sx0+60, sy0-70), (sx0+70, sy0-40), (sx0-60, sy0-40), (sx0-100, sy0-45)], H('#E8554A'), 5)
    poly(cr, [(sx0+60, sy0-70), (sx0+85, sy0-160), (sx0+110, sy0-158), (sx0+100, sy0-50), (sx0+75, sy0-40)], H('#D9473C'), 5)
    rrect(cr, sx0-80, sy0-140, 100, 26, 12); fs(cr, H('#3A2A22'), 4)
    cr.new_path(); cr.move_to(sx0+88, sy0-160); cr.line_to(sx0+70, sy0-195); cr.line_to(sx0+120, sy0-198); cr.set_source_rgb(*INK); cr.set_line_width(7); cr.stroke()
    ell(cr, sx0+112, sy0-136, 11, 11); fs(cr, H('#FFF1B0'), 3)
    # coffee beans sack (front-left)
    rrect(cr, 30, 1440, 100, 120, 16); fs(cr, H('#D8B98A'), 4)
    for k in range(6):
        ell(cr, 50+k%3*28, 1432+k//3*14, 11, 7, .5*k); fs(cr, H('#5A3A22'), 2.5)
    # ------------------------------------------------ fg: leaves framing the top corners + dust
    cr = LY.begin('fg')
    for (lx, ly, L, a) in ((-20, 40, 420, .6), (-20, 40, 360, .95), (60, -10, 300, .4), (1100, 60, 440, math.pi-.5), (1100, 60, 360, math.pi-.9), (1020, -20, 280, math.pi-.2)):
        leaf(cr, lx, ly, L, a, H('#2F8F4A') if lx < 500 else H('#3AA356'))
    sparkle_dust(cr, 45, 3, 200, 1500, .5, (2, 5), (1, .95, .8))
    return LY

if __name__ == '__main__':
    LY = cafe()
    LY.finish('cafe', exposure=.96, shadow_tint=(.04, .02, .08), hi_tint=(1.05, 1.0, .93), sat=1.15, bloom=.2, thr=.82, vig=.4, grain=.014)
    print('cafe done')
