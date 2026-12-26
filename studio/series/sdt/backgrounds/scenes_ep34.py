"""Scenes for ep34 'what if the USD falls hard': workshop, dxy, band, port, imports, loan, groups."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *
from scenes_gold import coin
from scenes_ep32 import text, line, room, front
from scenes_ep33 import board


def disc(cr, x, y, r, col, sym, fg='#FFFFFF'):
    ell(cr, x, y, r, r); fs(cr, H(col), 7); text(cr, sym, x, y+r*.36, r*1.05, fg)


def sewing(cr, x, y):
    rrect(cr, x, y, 250, 36, 8); fs(cr, H('#C48A52'), 5)
    for lx in (x+20, x+210): rrect(cr, lx, y+32, 20, 160, 4); fs(cr, H('#4A4A55'), 4)
    poly(cr, [(x+40, y), (x+40, y-105), (x+200, y-105), (x+200, y-62), (x+95, y-62), (x+95, y)], H('#E9EEF2'), 5)
    ell(cr, x+212, y-82, 22, 22); fs(cr, H('#8A929C'), 4)
    line(cr, [(x+180, y-62), (x+180, y-8)], '#3A3A44', 5)


def workshop():
    LY = Layers(); room(LY, '#B9C9C4', '#D8D4BC', (1, .95, .7), '#A8957A', '#7A6A54', 140, 400)
    cr = LY.begin('mid')
    for x in (60, 390, 720):
        rrect(cr, x, 180, 300, 190, 8); fs(cr, H('#A8D8EE'), 7)
        line(cr, [(x+150, 180), (x+150, 370)], '#4A5A60', 7); line(cr, [(x, 275), (x+300, 275)], '#4A5A60', 7)
    rrect(cr, 190, 420, 700, 96, 14); fs(cr, H('#1F4A5A'), 7); text(cr, 'XƯỞNG MAY · BÌNH DƯƠNG', 540, 486, 48, '#FFE9A8')
    line(cr, [(60, 600), (1020, 600)], '#5A5048', 9)
    for k, c in enumerate(('#2F5C86', '#A0303A', '#3A7A55', '#C8842A', '#5A4A7A', '#2F5C86')):
        x = 140+k*160
        poly(cr, [(x-30, 606), (x+30, 606), (x+66, 650), (x+44, 672), (x+38, 660), (x+42, 770), (x-42, 770), (x-38, 660), (x-44, 672), (x-66, 650)], H(c), 5)
    cr = LY.begin('props')
    sewing(cr, 20, 1300); sewing(cr, 810, 1300)
    for k, c in enumerate(('#E7476A', '#3FA2D9', '#F4B83D')):
        rrect(cr, 30, 1500-k*2+k*0, 10, 10, 2)
    for k, c in enumerate(('#E7476A', '#3FA2D9', '#F4B83D')):
        ell(cr, 290+k*8, 1180-k*46, 70, 24); fs(cr, H(c), 5)
    front(LY, 67, '#2F7F45', '#3A9A55')
    return LY


def dxy():
    LY = Layers(); room(LY, '#141C34', '#22305A', (.65, .8, 1), '#5A4E62', '#322C40', 100, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 690, '#0E1526')
    text(cr, 'CHỈ SỐ ĐÔ LA (DXY)', 540, 275, 58, '#FFD97A')
    disc(cr, 540, 520, 115, '#2F8F4A', '$')
    for k, (sym, col) in enumerate((('€', '#3A62B8'), ('¥', '#B8444A'), ('£', '#7A4AA0'), ('C$', '#B8582C'), ('kr', '#2F7A8A'), ('Fr', '#8A6A2A'))):
        a = -math.pi/2+k*math.pi/3; x = 540+math.cos(a)*285; y = 540+math.sin(a)*195
        line(cr, [(540+math.cos(a)*125, 520+math.sin(a)*120), (x, y)], '#8AA8E0', 4, .5); disc(cr, x, y, 62, col, sym)
    text(cr, 'đo đô la với các đồng tiền lớn, không phải tiền đồng', 540, 830, 34, '#CFE0FF')
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A2E22'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A2E22'), 5)
    for x in (50, 800):
        rrect(cr, x, 1170, 230, 150, 12); fs(cr, H('#1A2238'), 5)
        line(cr, [(x+25, 1285), (x+70, 1240), (x+120, 1262), (x+165, 1205), (x+205, 1222)], '#5CE08A', 6)
        rrect(cr, x+100, 1320, 30, 44, 4); fs(cr, H('#3A3A48'), 4)
    front(LY, 71, '#24456A', '#2F5C86', (.8, .9, 1))
    return LY


def band():
    LY = Layers(); room(LY, '#1C3A3A', '#2C5654', (.8, 1, .85), '#8A7A60', '#54483A', 120, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 670, '#10201F')
    text(cr, 'TỶ GIÁ TRUNG TÂM ± 5%', 540, 275, 54, '#FFD97A')
    for y, col, lab in ((380, '#FF7A6E', 'TRẦN +5%'), (560, '#FFD97A', 'TRUNG TÂM'), (740, '#5CE08A', 'SÀN −5%')):
        for x in range(130, 960, 44): line(cr, [(x, y), (x+24, y)], col, 8)
        text(cr, lab, 140, y-20, 40, col, False)
    pts = [(400+k*42, 530-22*math.sin(k*.9)-k*5) for k in range(14)]
    line(cr, pts, '#FFFFFF', 9)
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A3020'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A3020'), 7)
    for k in range(3):
        for j in range(4):
            rrect(cr, 50+k*76, 1330-j*24, 130, 30, 4); fs(cr, H('#7FBF8A'), 4)
    for j in range(5): ell(cr, 910, 1346-j*20, 56, 15); fs(cr, H('#F2C230'), 4)
    front(LY, 73, '#1E5A40', '#2F7A55', (.8, 1, .9))
    return LY


def port():
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#3F8FD8'), (.4, '#A8DCF2'), (.55, '#FFE6B8'), (1, '#E0B880')])
    for (x, y, s) in ((200, 280, 1.2), (850, 220, 1.0), (560, 470, .7)): cloud2(cr, x, y, s, (1, 1, 1), (.88, .92, .98))
    cr = LY.begin('mid')
    vgrad(cr, 0, 940, W, 380, [(0, '#5FB0D0'), (1, '#2F759C')])
    poly(cr, [(60, 900), (1030, 900), (930, 1070), (170, 1070)], H('#A8302A'), 7)
    cols = ('#2F8F6A', '#E8A22E', '#3A62B8', '#C8444A', '#7A4AA0')
    for row in range(3):
        for k in range(6-row):
            rrect(cr, 130+row*66+k*136, 820-row*82, 130, 80, 6); fs(cr, H(cols[(k+row*2) % 5]), 5)
            for j in range(1, 4): line(cr, [(130+row*66+k*136+j*32, 828-row*82), (130+row*66+k*136+j*32, 892-row*82)], '#000000', 3, .25)
    line(cr, [(980, 960), (980, 330)], '#E8A22E', 30); line(cr, [(980, 340), (560, 340)], '#E8A22E', 24); line(cr, [(640, 345), (640, 520)], '#3A2A22', 5)
    rrect(cr, 575, 520, 130, 72, 6); fs(cr, H('#3A62B8'), 5)
    rrect(cr, 70, 300, 420, 110, 16); fs(cr, H('#1F4A5A'), 7); text(cr, 'CẢNG XUẤT HÀNG', 280, 373, 44, '#FFE9A8')
    cr = LY.begin('ground')
    vgrad(cr, 0, 1280, W, 640, [(0, '#B8B0A4'), (1, '#7E766C')])
    for y in (1380, 1500, 1660): line(cr, [(0, y), (W, y)], '#3A342E', 3, .3)
    line(cr, [(0, 1300), (W, 1300)], '#F4C430', 14)
    shadow(cr, 540, 1560, 500, 50, .3)
    cr = LY.begin('props')
    for x, y, c in ((20, 1300, '#C8444A'), (60, 1170, '#2F8F6A'), (830, 1300, '#3A62B8')):
        rrect(cr, x, y, 230, 126, 8); fs(cr, H(c), 6)
        for j in range(1, 7): line(cr, [(x+j*32, y+12), (x+j*32, y+114)], '#000000', 4, .25)
    front(LY, 79, '#2F5C55', '#3A7A70')
    return LY


def imports():
    LY = Layers(); room(LY, '#4A3A2A', '#6E5A40', (1, .85, .55), '#8A7458', '#57482F', 130, 420)
    cr = LY.begin('mid')
    rrect(cr, 170, 190, 740, 110, 14); fs(cr, H('#2A1E14'), 7); text(cr, 'HÀNG NHẬP KHẨU', 540, 268, 60, '#FFD97A')
    for k, x in enumerate((130, 290)):
        for y in (520, 700):
            rrect(cr, x, y, 150, 170, 26); fs(cr, H('#2F5C86' if y > 600 else '#A0303A'), 6)
            line(cr, [(x, y+50), (x+150, y+50)], '#1A1210', 6); line(cr, [(x, y+120), (x+150, y+120)], '#1A1210', 6)
    text(cr, 'DẦU', 290, 470, 56, '#FFE9A8')
    ell(cr, 810, 640, 150, 150); fs(cr, H('#8A929C'), 8); ell(cr, 810, 640, 60, 60); fs(cr, H('#4A3A2A'), 6)
    for k in range(10):
        a = k*math.pi/5; rrect(cr, 810+math.cos(a)*166-22, 640+math.sin(a)*166-22, 44, 44, 8); fs(cr, H('#8A929C'), 5)
    text(cr, 'MÁY MÓC', 810, 470, 52, '#FFE9A8')
    cr = LY.begin('props')
    for x, y in ((20, 1290), (90, 1140), (830, 1290), (900, 1150)):
        rrect(cr, x, y, 170, 140, 8); fs(cr, H('#B8884E'), 6); line(cr, [(x+85, y), (x+85, y+140)], '#8A6234', 14)
    front(LY, 83, '#5A3A1E', '#7A5228')
    return LY


def loan():
    LY = Layers(); room(LY, '#2E2440', '#463660', (1, .9, .7), '#8A6A52', '#543E30', 110, 420)
    cr = LY.begin('mid')
    board(cr, 90, 190, 900, 640, '#1A1424')
    text(cr, 'NỢ TÍNH BẰNG ĐÔ LA', 540, 290, 58, '#FFD97A')
    disc(cr, 300, 500, 125, '#2F8F4A', '$'); disc(cr, 780, 500, 125, '#C8302A', '₫', '#FFF3DC')
    text(cr, '→', 540, 540, 130, '#FFFFFF'); text(cr, 'trả nợ phải đổi đồng sang đô la', 540, 720, 42, '#E8DCF8')
    cr = LY.begin('props')
    rrect(cr, 0, 1350, 1080, 170, 8); fs(cr, H('#5A2A1A'), 5); wood(cr, 0, 1350, 1080, 170, H('#5A2A1A'), 6)
    for k in range(3):
        rrect(cr, 60+k*26, 1290-k*26, 210, 62, 8); fs(cr, H(['#F4F0E6', '#E8E0CC', '#FFF8EA'][k]), 5)
    sewing(cr, 800, 1230)
    front(LY, 89, '#4A2A5A', '#66407A')
    return LY


def groups():
    LY = Layers(); room(LY, '#20384A', '#32546C', (1, .95, .75), '#8A8478', '#565046', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'ĐÔ LA YẾU: AI ĐƯỢC, AI MẤT?', 540, 245, 54, '#FFD97A')
    for k, (lab, col) in enumerate((('XUẤT KHẨU', '#2F8F6A'), ('NHẬP KHẨU', '#B8582C'), ('NGƯỜI VAY', '#7A4AA0'), ('GIỮ ĐÔ LA', '#3A62B8'))):
        x = 100+(k % 2)*460; y = 320+(k//2)*270
        rrect(cr, x, y, 420, 230, 26); fs(cr, H(col), 8)
        disc(cr, x+210, y+84, 56, '#14202A', ['', '', '₫', '$'][k]); text(cr, lab, x+210, y+200, 46, '#FFFFFF')
        if k < 2:
            d = -1 if k == 0 else 1; ax, ay = x+210, y+84
            line(cr, [(ax-24, ay-24*d), (ax+24, ay+24*d)], '#FFFFFF', 10)
            line(cr, [(ax+24, ay+24*d), (ax-4, ay+24*d)], '#FFFFFF', 10); line(cr, [(ax+24, ay+24*d), (ax+24, ay-4*d)], '#FFFFFF', 10)
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A3828'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A3828'), 8)
    for x in (80, 860):
        for j in range(5): ell(cr, x+60, 1346-j*20, 52, 15); fs(cr, H('#F2C230'), 4)
    front(LY, 97, '#3A5A4A', '#52765E')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (workshop, dxy, band, port, imports, loan, groups):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
