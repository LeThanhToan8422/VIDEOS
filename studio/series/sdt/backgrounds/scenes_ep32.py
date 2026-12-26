"""Scenes for ep32 'who sets the gold price': hanh_shop, london, phonefix, mine, vault, rates, panic.
Art lives above y=900 or at the sides so the character (head top ~y 900) does not cover signs."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *
from scenes_gold import gold_bar, coin


def text(cr, t, x, y, size, col, center=True):
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); e = cr.text_extents(t)
    cr.move_to(x-(e.width/2+e.x_bearing if center else 0), y); cr.set_source_rgb(*H(col)); cr.show_text(t)


def line(cr, pts, col, w, a=1.0):
    cr.new_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    r, g, b = H(col); cr.set_source_rgba(r, g, b, a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()


def room(LY, c0, c1, glow, floor0, floor1, stripes=110, glow_y=420):
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, c0), (.62, c1), (1, c0)])
    for x in range(0, W, stripes): line(cr, [(x, 0), (x, 1300)], '#FFFFFF', 3, .05)
    rgrad(cr, 540, glow_y, 820, glow, .5, 0)
    cr = LY.begin('ground')
    vgrad(cr, 0, 1300, W, 620, [(0, floor0), (1, floor1)])
    for y in (1380, 1490, 1640, 1810): line(cr, [(0, y), (W, y)], '#201410', 3, .3)
    for x in range(-200, W+300, 200): line(cr, [(x, 1300), (x-(x-540)*.6, 1920)], '#201410', 3, .2)
    rrect(cr, 0, 1286, W, 22, 2); fs(cr, H('#3A2A22'), 4)
    shadow(cr, 540, 1560, 500, 55, .32)


def front(LY, seed, c1, c2, dust=(1, .92, .65)):
    cr = LY.begin('fg')
    sparkle_dust(cr, 40, seed, 200, 1500, .5, (2, 5), dust)
    for (lx, ly, L, a, c) in ((-30, 1960, 360, -1.0, c1), (-30, 1960, 300, -1.35, c2), (1110, 1960, 380, -2.15, c1), (1110, 1960, 300, -1.8, c2)):
        leaf(cr, lx, ly, L, a, H(c))


def hanh_shop():
    LY = Layers(); room(LY, '#1F5A52', '#2F7A6C', (1, .9, .55), '#C7A67A', '#8F704E', glow_y=300)
    cr = LY.begin('mid')                                       # LED price board (no invented numbers)
    rrect(cr, 110, 200, 860, 560, 20); fs(cr, H('#141014'), 8)
    rrect(cr, 132, 222, 816, 516, 12); fs(cr, H('#1D1418'), 3)
    text(cr, 'BẢNG GIÁ VÀNG', 540, 305, 60, '#FFD97A')
    text(cr, 'MUA VÀO', 590, 385, 36, '#E8DCC8'); text(cr, 'BÁN RA', 810, 385, 36, '#E8DCC8')
    for k, t in enumerate(('Vàng miếng', 'Vàng nhẫn', 'Trang sức')):
        y = 475+k*100; text(cr, t, 165, y, 46, '#FFD97A', False)
        for x, up in ((590, k != 1), (810, k == 1)):
            for j in range(4):
                rrect(cr, x-80+j*34, y-30, 24, 34, 4); cr.set_source_rgba(1, .25, .2, .9); cr.fill()
            s = -1 if up else 1
            poly(cr, [(x+70, y-13+s*15), (x+56, y-13-s*9), (x+84, y-13-s*9)], H('#FF5A4A' if not up else '#5CE08A'), 0)
        line(cr, [(160, y+32), (920, y+32)], '#FFD97A', 2, .25)
    for lx in (60, 1020): lantern(cr, lx, 260, .55, glow=False)
    cr = LY.begin('props')                                     # glass counter
    rrect(cr, 20, 1100, 1040, 420, 10); fs(cr, H('#4A2418'), 6)
    vgrad(cr, 40, 1120, 1000, 230, [(0, '#BFE6F0'), (1, '#E8F6FA')])
    rrect(cr, 60, 1232, 960, 14, 3); fs(cr, H('#1F5A52'), 3)
    for k in range(9): gold_bar(cr, 70+k*105, 1186, 80, 44); coin(cr, 105+k*105, 1312, 26)
    apoly(cr, [(60, 1120), (300, 1120), (200, 1345), (40, 1345)], (1, 1, 1, .2))
    rrect(cr, 20, 1350, 1040, 170, 8); fs(cr, H('#6A3420'), 5); wood(cr, 20, 1350, 1040, 170, H('#6A3420'), 6)
    rrect(cr, 8, 1340, 1064, 26, 8); fs(cr, H('#C9A04A'), 4)
    front(LY, 11, '#7A1E22', '#A0303A')
    return LY


def london():
    LY = Layers(); room(LY, '#16223F', '#263A66', (.6, .75, 1), '#5A4B5E', '#332B40')
    cr = LY.begin('mid')                                       # auction screen + clock tower window
    rrect(cr, 70, 210, 660, 520, 18); fs(cr, H('#0E1526'), 7)
    text(cr, 'ĐẤU GIÁ VÀNG · LONDON', 400, 290, 46, '#FFD97A')
    text(cr, 'MUA', 240, 370, 40, '#5CE08A'); text(cr, 'BÁN', 560, 370, 40, '#FF7A6E')
    rnd = random.Random(4)
    for k in range(6):
        y = 400+k*48; wa = 250-k*26; wb = 120+k*26
        rrect(cr, 390-wa, y, wa, 34, 6); cr.set_source_rgba(.36, .88, .54, .85); cr.fill()
        rrect(cr, 410, y, wb, 34, 6); cr.set_source_rgba(1, .48, .43, .85); cr.fill()
    text(cr, 'MUA ≈ BÁN  →  GIÁ CHUẨN', 400, 708, 36, '#CFE0FF')
    rrect(cr, 780, 210, 240, 660, 110); fs(cr, H('#5A4A3A'), 7)
    vgrad(cr, 800, 232, 200, 615, [(0, '#7FA6D8'), (1, '#F2C79A')])
    rrect(cr, 850, 420, 100, 427, 4); fs(cr, H('#B89464'), 4)
    poly(cr, [(842, 420), (900, 300), (958, 420)], H('#5E7A6A'), 4)
    ell(cr, 900, 480, 38, 38); fs(cr, H('#FFF6DE'), 5); line(cr, [(900, 480), (900, 452)], '#22181A', 5); line(cr, [(900, 480), (920, 492)], '#22181A', 5)
    for y in range(560, 830, 80):
        rrect(cr, 872, y, 20, 50, 8); fs(cr, H('#4A3A2A'), 2); rrect(cr, 908, y, 20, 50, 8); fs(cr, H('#4A3A2A'), 2)
    cr = LY.begin('props')                                     # long bank desk with terminals
    for x in (60, 780):
        rrect(cr, x, 1150, 240, 160, 12); fs(cr, H('#1A2238'), 5)
        line(cr, [(x+25, 1270), (x+70, 1220), (x+120, 1245), (x+165, 1185), (x+215, 1205)], '#5CE08A', 6)
        rrect(cr, x+105, 1310, 30, 44, 4); fs(cr, H('#3A3A48'), 4)
    rrect(cr, 0, 1350, 1080, 170, 8); fs(cr, H('#4A2E22'), 5); wood(cr, 0, 1350, 1080, 170, H('#4A2E22'), 5)
    rrect(cr, -10, 1340, 1100, 26, 8); fs(cr, H('#8A6240'), 4)
    front(LY, 13, '#24456A', '#2F5C86', (.8, .9, 1))
    return LY


def phonefix():
    LY = Layers(); room(LY, '#3A2A1C', '#5A442C', (1, .75, .4), '#7A5A3C', '#4A3422', 80, 380)
    cr = LY.begin('mid')
    rrect(cr, 120, 200, 840, 130, 16); fs(cr, H('#2A1C12'), 6)
    text(cr, 'PHIÊN "FIX" QUA ĐIỆN THOẠI', 540, 285, 50, '#FFE2A0')
    ell(cr, 540, 520, 120, 120); fs(cr, H('#F4E8CC'), 10)
    for k in range(12):
        a = k*math.pi/6; line(cr, [(540+math.cos(a)*96, 520+math.sin(a)*96), (540+math.cos(a)*110, 520+math.sin(a)*110)], '#3A2A1C', 6)
    line(cr, [(540, 520), (540, 446)], '#3A2A1C', 9); line(cr, [(540, 520), (596, 548)], '#3A2A1C', 9)
    for x in (200, 880):                                       # wall phones with coiled cords
        for y in (440, 700):
            rrect(cr, x-70, y, 140, 180, 20); fs(cr, H('#1E1A1C'), 6)
            ell(cr, x, y+108, 46, 46); fs(cr, H('#C9B28A'), 5); ell(cr, x, y+108, 14, 14); fs(cr, H('#1E1A1C'), 3)
            rrect(cr, x-86, y+8, 172, 34, 17); fs(cr, H('#2E282A'), 5)
            line(cr, [(x-70+k*11, y+196+(14 if k % 2 else 0)) for k in range(13)], '#1E1A1C', 6)
    cr = LY.begin('props')
    rrect(cr, 0, 1340, 1080, 180, 8); fs(cr, H('#4A2A18'), 5); wood(cr, 0, 1340, 1080, 180, H('#4A2A18'), 9)
    for x in (110, 850):
        rrect(cr, x, 1282, 130, 56, 12); fs(cr, H('#1E1A1C'), 5)
        rrect(cr, x-12, 1250, 154, 30, 15); fs(cr, H('#2E282A'), 5)
    front(LY, 17, '#5A3A1E', '#7A5228')
    return LY


def mine():
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#5AA6E0'), (.4, '#BFE2F2'), (.55, '#FFE6B8'), (1, '#E0B880')])
    rgrad(cr, 820, 420, 600, (1, .9, .6), .7, 0)
    for (x, y, s) in ((220, 330, 1.2), (760, 240, 1.0)): cloud2(cr, x, y, s, (1, 1, 1), (.88, .92, .98))
    cr = LY.begin('mid')                                       # mountains, open pit with concentric benches, headframe
    peak_range(cr, 800, 300, H('#9C8FA8'), 4, lw=0); peak_range(cr, 860, 220, H('#B5835C'), 9, lw=0)
    rrect(cr, -10, 850, 1100, 480, 0); fs(cr, H('#D9A06A'), 4)
    for k, c in enumerate(('#C88A54', '#B47645', '#9D6238', '#854F2E', '#6A3C24')):
        ell(cr, 540, 1090+k*26, 600-k*100, 235-k*40); fs(cr, H(c), 5)
        cr.new_path(); cr.save(); cr.translate(540, 1078+k*26); cr.scale(600-k*100, 235-k*40); cr.arc(0, 0, .94, math.pi*1.05, math.pi*1.95); cr.restore()
        cr.set_source_rgba(1, .86, .62, .55); cr.set_line_width(6); cr.stroke()
    line(cr, [(150, 1150), (330, 1010), (560, 960), (760, 1020)], '#E8C090', 26, .8)
    for x0, x1 in ((840, 900), (1000, 940)): line(cr, [(x0, 900), (x1, 450)], '#3A2A22', 16)
    for y, dx in ((800, 66), (680, 52), (560, 40)):
        line(cr, [(920-dx, y), (920+dx, y-90)], '#3A2A22', 7); line(cr, [(920+dx, y), (920-dx, y-90)], '#3A2A22', 7)
    ell(cr, 920, 440, 56, 56); fs(cr, H('#E8554A'), 8); ell(cr, 920, 440, 14, 14); fs(cr, H('#3A2A22'), 4)
    rrect(cr, 60, 300, 470, 120, 14); fs(cr, H('#6A4328'), 6); text(cr, 'MỎ VÀNG', 295, 385, 70, '#FFD97A')
    for x in (120, 450): rrect(cr, x, 420, 22, 480, 4); fs(cr, H('#5A3826'), 5)
    cr = LY.begin('ground')
    vgrad(cr, 0, 1300, W, 620, [(0, '#C08A58'), (1, '#8A5A36')])
    rnd = random.Random(8)
    for _ in range(90):
        ell(cr, rnd.uniform(0, W), rnd.uniform(1330, 1900), rnd.uniform(6, 22), rnd.uniform(4, 12)); cr.set_source_rgba(.3, .18, .1, .35); cr.fill()
    shadow(cr, 540, 1560, 500, 55, .32)
    cr = LY.begin('props')                                     # haul truck (left), ore cart with gold (right)
    poly(cr, [(20, 1150), (300, 1150), (260, 1300), (60, 1300)], H('#F2B430'), 6)
    rrect(cr, 290, 1190, 90, 130, 12); fs(cr, H('#E09A20'), 6); rrect(cr, 306, 1204, 58, 50, 8); fs(cr, H('#BFE6F0'), 4)
    rrect(cr, 40, 1296, 340, 34, 10); fs(cr, H('#4A3A2A'), 5)
    for x in (100, 310):
        ell(cr, x, 1350, 56, 56); fs(cr, H('#2A2222'), 6); ell(cr, x, 1350, 20, 20); fs(cr, H('#BBB0A0'), 4)
    for k in range(14):
        ell(cr, 790+(k % 5)*48+(k//5)*20, 1262-(k//5)*30, 34, 28); fs(cr, H('#F2C230' if k % 3 == 0 else '#8A7460'), 4)
    poly(cr, [(750, 1260), (1050, 1260), (1010, 1380), (790, 1380)], H('#6A6A78'), 6)
    for x in (830, 970): ell(cr, x, 1400, 30, 30); fs(cr, H('#2A2222'), 5)
    front(LY, 19, '#6A7A30', '#88963A')
    return LY


def vault():
    LY = Layers(); room(LY, '#2B323C', '#4A5563', (.85, .92, 1), '#8A8F98', '#565B66', 135, 380)
    cr = LY.begin('mid')
    rrect(cr, 150, 190, 780, 110, 14); fs(cr, H('#1C222C'), 6)
    text(cr, 'KHO DỰ TRỮ QUỐC GIA', 540, 268, 54, '#FFD97A')
    ell(cr, 540, 610, 270, 270); fs(cr, H('#9AA2AE'), 9)       # vault door
    ell(cr, 540, 610, 220, 220); fs(cr, H('#B9C0CA'), 6)
    for k in range(12):
        a = k*math.pi/6; ell(cr, 540+math.cos(a)*245, 610+math.sin(a)*245, 13, 13); fs(cr, H('#5A626E'), 4)
    for k in range(6):
        a = k*math.pi/3; line(cr, [(540, 610), (540+math.cos(a)*130, 610+math.sin(a)*130)], '#3A404C', 20)
        ell(cr, 540+math.cos(a)*140, 610+math.sin(a)*140, 20, 20); fs(cr, H('#5A626E'), 4)
    ell(cr, 540, 610, 52, 52); fs(cr, H('#FFD97A'), 6)
    cr = LY.begin('props')                                     # pallets of bars at both sides
    for x0 in (30, 750):
        for row, n in enumerate((4, 3, 2)):
            for k in range(n): gold_bar(cr, x0+k*74+row*37, 1340-row*56, 72, 52)
        rrect(cr, x0-10, 1394, 320, 34, 6); fs(cr, H('#6A4328'), 5)
    front(LY, 23, '#3A4A5A', '#52667A', (.9, .95, 1))
    return LY


def rates():
    LY = Layers(); room(LY, '#14302E', '#1F4A48', (.5, 1, .8), '#6A5848', '#3E332A', 90, 500)
    cr = LY.begin('mid')                                       # two "valves": real rate and dollar
    for x, title, sym, col in ((290, 'LÃI SUẤT THỰC', '%', '#FFD97A'), (790, 'ĐÔ LA MỸ', '$', '#7CF0A8')):
        rrect(cr, x-220, 210, 440, 620, 24); fs(cr, H('#0E1C1C'), 7)
        text(cr, title, x, 295, 46, col)
        ell(cr, x, 520, 150, 150); fs(cr, H('#16302E'), 16)
        ell(cr, x, 520, 150, 150); cr.set_source_rgb(*H(col)); cr.set_line_width(10); cr.stroke()
        for k in range(4):
            a = k*math.pi/2+math.pi/4; line(cr, [(x, 520), (x+math.cos(a)*150, 520+math.sin(a)*150)], col, 12, .55)
        ell(cr, x, 520, 80, 80); fs(cr, H(col), 6); text(cr, sym, x, 556, 100, '#0E1C1C')
        line(cr, [(x-170, 770), (x-80, 730), (x-10, 752), (x+70, 700), (x+170, 720)], col, 8)
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A3020'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A3020'), 7)
    for k in range(3):
        for j in range(5): ell(cr, 90+k*70, 1352-j*18, 34, 12); fs(cr, H('#F2C230'), 4)
        rrect(cr, 800+k*70, 1340-k*12, 120, 24+k*12, 4); fs(cr, H('#7FBF8A'), 4)
    front(LY, 29, '#1E5A40', '#2F7A55', (.8, 1, .9))
    return LY


def panic():
    LY = Layers(); room(LY, '#3A0E16', '#66161E', (1, .35, .3), '#5A3A40', '#2E1C22')
    cr = LY.begin('mid')                                       # crashing chart wall
    rrect(cr, 70, 200, 940, 620, 22); fs(cr, H('#150A10'), 8)
    for y in range(300, 800, 90): line(cr, [(100, y), (980, y)], '#FF8A7A', 2, .18)
    pts = [(110, 640), (190, 560), (260, 590), (340, 460), (420, 500), (500, 330), (560, 300), (620, 440), (670, 420), (730, 600), (790, 570), (870, 720), (960, 750)]
    line(cr, pts, '#FF5A4A', 13)
    for k, (x, y) in enumerate(pts[1:], 1):
        up = y < pts[k-1][1]; rrect(cr, x-14, min(y, pts[k-1][1]), 28, abs(y-pts[k-1][1])+24, 4); fs(cr, H('#5CE08A' if up else '#FF5A4A'), 3)
    text(cr, 'BÁN THÁO', 800, 300, 64, '#FF7A6E')
    poly(cr, [(930, 330), (990, 330), (960, 380)], H('#FF5A4A'), 4)
    cr = LY.begin('props')
    for x in (40, 790):
        rrect(cr, x, 1140, 250, 180, 12); fs(cr, H('#1A0E14'), 5)
        line(cr, [(x+25, 1180), (x+80, 1215), (x+125, 1200), (x+175, 1270), (x+225, 1285)], '#FF5A4A', 8)
        rrect(cr, x+108, 1320, 34, 40, 4); fs(cr, H('#3A2A30'), 4)
    rrect(cr, 0, 1355, 1080, 165, 8); fs(cr, H('#3A1E18'), 5); wood(cr, 0, 1355, 1080, 165, H('#3A1E18'), 3)
    front(LY, 31, '#7A1E22', '#A0303A', (1, .6, .5))
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.22, thr=.82, vig=.45, grain=.014)
    for fn in (hanh_shop, london, phonefix, mine, vault, rates, panic):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
