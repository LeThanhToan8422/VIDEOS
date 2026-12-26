"""Scenes for ep35 'why the dollar rises when the world is unstable': office, safety, pipes, treasury, smile, emerging, rules."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *
from scenes_gold import gold_bar
from scenes_ep32 import text, line, room, front
from scenes_ep33 import board
from scenes_ep34 import disc


def desk(cr, col='#4A2E22'):
    rrect(cr, 0, 1355, 1080, 165, 8); fs(cr, H(col), 5); wood(cr, 0, 1355, 1080, 165, H(col), 5)


def screen(cr, x, y, w, h, col, up=True):
    rrect(cr, x, y, w, h, 12); fs(cr, H('#141A2A'), 5)
    pts = [(x+20+k*(w-40)/5, y+h*(.75-.1*k if up else .25+.1*k)+(14 if k % 2 else -8)) for k in range(6)]
    line(cr, pts, col, 7); rrect(cr, x+w/2-16, y+h, 32, 40, 4); fs(cr, H('#3A3A48'), 4)


def office():
    LY = Layers(); room(LY, '#3A5A78', '#5E86A8', (1, .92, .7), '#9A8A78', '#6A5A4C', 140, 420)
    cr = LY.begin('mid')
    rrect(cr, 60, 180, 960, 660, 12); fs(cr, H('#4A5A6A'), 8)
    vgrad(cr, 80, 200, 920, 620, [(0, '#8CC4EC'), (1, '#FFE2B0')])
    rnd = random.Random(5); x = 90
    while x < 970:
        w = rnd.randint(70, 130); h = rnd.randint(160, 430)
        rrect(cr, x, 820-h, w, h, 4); fs(cr, H(['#5E7890', '#7A90A8', '#4A627A'][rnd.randrange(3)]), 4)
        for yy in range(int(820-h+20), 790, 46):
            for xx in range(int(x+12), int(x+w-20), 30): rrect(cr, xx, yy, 14, 22, 2); cr.set_source_rgba(1, .95, .7, .8); cr.fill()
        x += w+10
    for xx in (387, 693): line(cr, [(xx, 200), (xx, 820)], '#4A5A6A', 14)
    rrect(cr, 300, 220, 480, 92, 14); fs(cr, H('#1F2A3A'), 6); text(cr, 'TP. HỒ CHÍ MINH', 540, 283, 46, '#FFE9A8')
    cr = LY.begin('props')
    desk(cr); screen(cr, 30, 1150, 250, 170, '#FF7A6E'); screen(cr, 800, 1150, 250, 170, '#5CE08A')
    front(LY, 101, '#2F5C55', '#3A7A70')
    return LY


def safety():
    LY = Layers(); room(LY, '#26304A', '#3A486A', (.85, .9, 1), '#7A6E66', '#4A423C', 120, 400)
    cr = LY.begin('mid')
    text(cr, '"AN TOÀN" THEO NGHĨA NÀO?', 540, 245, 54, '#FFD97A')
    for x, col, a, b in ((300, '#8A6A2A', 'GIỮ GIÁ', 'dài hạn'), (780, '#2F7A55', 'THANH KHOẢN', 'đổi ra tiền ngay')):
        rrect(cr, x-200, 320, 400, 520, 28); fs(cr, H(col), 8)
        poly(cr, [(x-110, 380), (x+110, 380), (x+100, 530), (x, 610), (x-100, 530)], H('#F4E8CC'), 8)
        if x < 540: gold_bar(cr, x-70, 440, 140, 80)
        else: disc(cr, x, 475, 68, '#3F8F5A', '$')
        text(cr, a, x, 710, 46, '#FFFFFF'); text(cr, b, x, 775, 38, '#FFF3DC')
    cr = LY.begin('props'); desk(cr, '#3A2A22')
    front(LY, 103, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def pipes():
    LY = Layers(); room(LY, '#10323A', '#1C505C', (.55, .9, 1), '#6A6258', '#40382E', 100, 420)
    cr = LY.begin('mid')
    rrect(cr, 290, 190, 500, 330, 30); fs(cr, H('#8AA6B8'), 9)
    vgrad(cr, 310, 290, 460, 210, [(0, '#5CD0F0'), (1, '#2A88B8')])
    text(cr, 'BỂ ĐÔ LA', 540, 268, 56, '#10323A'); text(cr, '$', 540, 450, 150, '#EFFFF4')
    for x, lab, col in ((200, 'DOANH NGHIỆP', '#B8582C'), (540, 'NGÂN HÀNG', '#7A4AA0'), (880, 'CHÍNH PHỦ', '#2F7A55')):
        x0 = 540+(x-540)*.5
        line(cr, [(x0, 520), (x0, 600), (x, 600), (x, 720)], '#1A2A30', 46); line(cr, [(x0, 520), (x0, 600), (x, 600), (x, 720)], '#5CD0F0', 26)
        rrect(cr, x-140, 720, 280, 110, 20); fs(cr, H(col), 7); text(cr, lab, x, 788, 32, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3A40')
    front(LY, 107, '#1E5A60', '#2F7A80', (.8, 1, 1))
    return LY


def treasury():
    LY = Layers(); room(LY, '#1E3A2E', '#2E5846', (1, .92, .65), '#8A7458', '#57482F', 135, 400)
    cr = LY.begin('mid')
    rrect(cr, 110, 200, 860, 620, 18); fs(cr, H('#F3EAD0'), 10); rrect(cr, 138, 228, 804, 564, 10); fs(cr, None, 5)
    text(cr, 'TRÁI PHIẾU KHO BẠC MỸ', 540, 320, 54, '#1E3A2E')
    disc(cr, 540, 470, 96, '#3F8F5A', '$')
    for k, t in enumerate(('1. Quy mô rất lớn', '2. Giao dịch sôi động', '3. Được tin là trả đúng hạn')):
        text(cr, t, 540, 645+k*60, 44, '#3A2A1C')
    cr = LY.begin('props'); desk(cr, '#5A2A1A')
    for x0 in (40, 800):
        for k in range(3): rrect(cr, x0+k*14, 1300-k*30, 210, 56, 8); fs(cr, H('#F3EAD0'), 5)
    front(LY, 109, '#1E5A40', '#2F7A55', (.9, 1, .9))
    return LY


def smile():
    LY = Layers(); room(LY, '#3A2440', '#58386A', (1, .9, .65), '#8A6A52', '#543E30', 115, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 690, '#1A1224')
    text(cr, '"NỤ CƯỜI CỦA ĐÔ LA"', 540, 275, 54, '#FFD97A')
    pts = [(160+k*38, 690-340*((k-10)/10)**2) for k in range(21)]
    line(cr, pts, '#7CF0A8', 16)
    text(cr, 'Khủng hoảng', 250, 340, 36, '#FFFFFF'); text(cr, 'Mỹ tăng mạnh', 820, 340, 36, '#FFFFFF')
    text(cr, 'êm đềm / bất ổn từ Mỹ', 540, 750, 36, '#CFC0E8'); text(cr, 'đô la có thể yếu', 540, 802, 36, '#FF9A8A')
    cr = LY.begin('props'); desk(cr, '#4A2E3A')
    front(LY, 113, '#4A2A5A', '#66407A')
    return LY


def emerging():
    LY = Layers(); room(LY, '#3A2418', '#5E3A24', (1, .7, .45), '#7A5A44', '#4A3426', 110, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 660, '#1E120C')
    text(cr, 'LÃI SUẤT MỸ TĂNG', 540, 275, 56, '#FFD97A')
    disc(cr, 540, 430, 90, '#3F8F5A', '$')
    for x, lab in ((200, 'Jakarta'), (540, 'Istanbul'), (880, 'São Paulo')):
        line(cr, [(x, 650), (540+(x-540)*.25, 540)], '#FF9A7A', 9)
        ex, ey = 540+(x-540)*.25, 540; d = math.atan2(ey-650, ex-x)
        poly(cr, [(ex+math.cos(d)*26, ey+math.sin(d)*26), (ex+math.cos(d+2.3)*26, ey+math.sin(d+2.3)*26), (ex+math.cos(d-2.3)*26, ey+math.sin(d-2.3)*26)], H('#FF9A7A'), 4)
        disc(cr, x, 700, 56, '#B8582C', '⌂'); text(cr, lab, x, 805, 40, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#3A2418')
    front(LY, 127, '#7A4A1E', '#96602A')
    return LY


def rules():
    LY = Layers(); room(LY, '#20404A', '#325E6C', (1, .95, .75), '#8A8478', '#565046', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'TRƯỚC KHI VỘI MUA ĐÔ LA', 540, 245, 54, '#FFD97A')
    for k, (lab, col) in enumerate((('AN TOÀN VỀ GÌ?', '#2F8F6A'), ('NHU CẦU THANH KHOẢN', '#3A62B8'), ('TRÁNH ĐÁM ĐÔNG', '#B8582C'), ('BIẾT RỦI RO CỦA MÌNH', '#7A4AA0'))):
        y = 310+k*135
        rrect(cr, 130, y, 820, 108, 22); fs(cr, H(col), 7); disc(cr, 200, y+54, 38, '#14202A', str(k+1)); text(cr, lab, 580, y+70, 42, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#4A3828')
    front(LY, 131, '#3A5A4A', '#52765E')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (office, safety, pipes, treasury, smile, emerging, rules):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
