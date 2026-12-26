"""Scenes for ep33 'why domestic gold differs from world gold': wedding, calc, bridge, fx, tender, scenario, balance."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *
from scenes_gold import gold_bar, coin
from scenes_ep32 import text, line, room, front
from scenes import tube_house


def board(cr, x, y, w, h, fill='#14101A', r=20):
    rrect(cr, x, y, w, h, r); fs(cr, H(fill), 8)


def wedding():
    LY = Layers(); room(LY, '#8E2430', '#B23A42', (1, .85, .55), '#B58B66', '#80603F', 120, 420)
    cr = LY.begin('mid')
    ell(cr, 540, 470, 250, 250); fs(cr, H('#C8202C'), 10); ell(cr, 540, 470, 222, 222); cr.set_source_rgb(*H('#FFD97A')); cr.set_line_width(8); cr.stroke()
    cr.select_font_face('Microsoft YaHei', 0, 1); cr.set_font_size(280); ex = cr.text_extents('囍')
    cr.move_to(540-ex.width/2-ex.x_bearing, 470-ex.height/2-ex.y_bearing); cr.set_source_rgb(*H('#FFD97A')); cr.show_text('囍')
    for x in (150, 930):
        lantern(cr, x, 330, 1.0, glow=False); lantern(cr, x, 620, .7, glow=False)
    for k in range(17):
        ell(cr, 60+k*60, 190+math.sin(k*.8)*22, 24, 24); fs(cr, H('#FFF1D0' if k % 2 else '#FF8FA8'), 4)
    cr = LY.begin('props')
    rrect(cr, 700, 1330, 350, 40, 10); fs(cr, H('#8A5A38'), 5)
    for x in (726, 1002): rrect(cr, x, 1366, 24, 200, 6); fs(cr, H('#5A3A28'), 4)
    rrect(cr, 760, 1246, 190, 90, 12); fs(cr, H('#A0202C'), 6); rrect(cr, 760, 1222, 190, 40, 10); fs(cr, H('#C8303A'), 5)
    for k in range(2):
        ell(cr, 815+k*80, 1243, 34, 16); fs(cr, None, 9); cr.set_source_rgb(*H('#FFD24A')); cr.set_line_width(9); cr.stroke()
    rrect(cr, 60, 1150, 170, 280, 24); fs(cr, H('#1A1620'), 6)     # phone with price lookup
    rrect(cr, 74, 1180, 142, 215, 8); fs(cr, H('#EAF4FF'), 3)
    text(cr, 'SJC', 145, 1232, 40, '#C8202C'); line(cr, [(90, 1330), (120, 1290), (145, 1310), (175, 1260), (200, 1275)], '#2F8F4A', 7)
    front(LY, 37, '#7A1E22', '#A0303A')
    return LY


def calc():
    LY = Layers(); room(LY, '#203A5C', '#33547C', (.8, .9, 1), '#8A7A66', '#564A3E', 100, 420)
    cr = LY.begin('mid')
    board(cr, 70, 190, 940, 640, '#1F4A3A')
    text(cr, 'ĐỔI OUNCE SANG LƯỢNG', 540, 285, 56, '#FFE9A8')
    for k, t in enumerate(('1 ounce troy ≈ 31,1 g', '1 lượng = 37,5 g', '1 lượng ≈ 1,2 ounce', 'Giá USD × 1,2 × tỷ giá')):
        text(cr, t, 540, 395+k*105, 52, '#F4F0E6')
    line(cr, [(200, 640), (880, 640)], '#FFE9A8', 5, .8)
    cr = LY.begin('props')
    rrect(cr, 0, 1350, 1080, 170, 8); fs(cr, H('#6A4328'), 5); wood(cr, 0, 1350, 1080, 170, H('#6A4328'), 4)
    rrect(cr, 80, 1210, 190, 150, 14); fs(cr, H('#D8DCE4'), 5); rrect(cr, 98, 1226, 154, 44, 6); fs(cr, H('#9FD3B0'), 3)
    for j in range(2):
        for k in range(4): rrect(cr, 100+k*40, 1284+j*34, 30, 24, 5); fs(cr, H('#5A6478'), 2.5)
    for k in range(3): gold_bar(cr, 800+k*60, 1300-k*16, 100, 56+k*16)
    front(LY, 41, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def bridge():
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#4A97DA'), (.45, '#C6E6F2'), (.62, '#FFE6B8'), (1, '#E0B880')])
    for (x, y, s) in ((200, 300, 1.2), (830, 230, 1.0)): cloud2(cr, x, y, s, (1, 1, 1), (.88, .92, .98))
    hills(cr, 900, 40, H('#6FA89A'), 7, 160)
    cr = LY.begin('mid')
    vgrad(cr, 0, 960, W, 360, [(0, '#7CC3DE'), (1, '#3F88B0')])
    rrect(cr, -10, 740, 1100, 70, 6); fs(cr, H('#B06A48'), 6)        # narrow one-lane bridge
    for x in range(40, 1080, 200):
        rrect(cr, x, 800, 44, 330, 4); fs(cr, H('#8A5238'), 5)
        line(cr, [(x+22, 740), (x+22, 600)], '#5A3826', 12)
    line(cr, [(0, 620), (1080, 620)], '#5A3826', 10)
    for k, x in enumerate((90, 220, 350, 480, 610, 740)):        # queue of buyers
        ell(cr, x, 668, 28, 28); fs(cr, H('#F2C69B'), 4)
        rrect(cr, x-26, 692, 52, 50, 14); fs(cr, H(['#E7476A', '#3FA2D9', '#F4B83D', '#5BA88C'][k % 4]), 4)
    rrect(cr, 760, 440, 190, 120, 14); fs(cr, H('#FFF3DC'), 6); text(cr, '1 LÀN', 855, 518, 52, '#A0202C')
    line(cr, [(855, 560), (855, 740)], '#5A3826', 12)
    rrect(cr, 90, 260, 620, 130, 16); fs(cr, H('#7A1518'), 6); text(cr, 'NGUỒN CUNG HẸP', 400, 348, 62, '#FFD97A')
    cr = LY.begin('ground')
    vgrad(cr, 0, 1280, W, 640, [(0, '#C9BBA8'), (1, '#97866C')])
    for y in (1380, 1500, 1660): line(cr, [(0, y), (W, y)], '#4A3A2A', 3, .3)
    shadow(cr, 540, 1560, 500, 50, .3)
    front(LY, 43, '#2F7F45', '#3A9A55')
    return LY


def fx():
    LY = Layers(); room(LY, '#12352E', '#1E5246', (.6, 1, .8), '#6A5848', '#3E332A', 90, 450)
    cr = LY.begin('mid')
    board(cr, 90, 200, 900, 600, '#0E1C1C')
    text(cr, 'TỶ GIÁ USD / VND', 540, 300, 62, '#7CF0A8')
    ell(cr, 300, 520, 130, 130); fs(cr, H('#3F8F5A'), 10); text(cr, '$', 300, 570, 150, '#EFFFF4')
    ell(cr, 780, 520, 130, 130); fs(cr, H('#C8302A'), 10); text(cr, '₫', 780, 570, 150, '#FFF3DC')
    text(cr, '↔', 540, 562, 130, '#FFD97A')
    line(cr, [(160, 750), (300, 735), (430, 742), (560, 710), (700, 716), (920, 680)], '#FFD97A', 9)
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A3020'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A3020'), 7)
    for k in range(3):
        for j in range(4):
            rrect(cr, 60+k*84, 1330-j*24, 130, 30, 4); fs(cr, H('#7FBF8A'), 4)
            rrect(cr, 780+k*70, 1330-j*24, 130, 30, 4); fs(cr, H('#E89A8A'), 4)
    front(LY, 47, '#1E5A40', '#2F7A55', (.8, 1, .9))
    return LY


def tender():
    LY = Layers(); room(LY, '#3A2E48', '#544266', (1, .9, .65), '#8A6A4A', '#564030', 135, 380)
    cr = LY.begin('mid')
    poly(cr, [(150, 300), (540, 150), (930, 300)], H('#E8DCC0'), 7)
    rrect(cr, 150, 296, 780, 74, 4); fs(cr, H('#F3E8CC'), 6); text(cr, 'NGÂN HÀNG NHÀ NƯỚC', 540, 352, 52, '#5A2030')
    for x in range(190, 900, 140):
        rrect(cr, x, 370, 54, 450, 8); fs(cr, H('#E8DCC0'), 5); line(cr, [(x+18, 390), (x+18, 800)], '#B8A888', 4); line(cr, [(x+36, 390), (x+36, 800)], '#B8A888', 4)
    rrect(cr, 130, 820, 820, 44, 6); fs(cr, H('#D8CAA8'), 6)
    cr = LY.begin('props')
    rrect(cr, 0, 1350, 1080, 170, 8); fs(cr, H('#5A2A1A'), 5); wood(cr, 0, 1350, 1080, 170, H('#5A2A1A'), 6)
    for x0 in (40, 800):
        for row, n in enumerate((3, 2)):
            for k in range(n): gold_bar(cr, x0+k*76+row*38, 1296-row*52, 74, 50)
    line(cr, [(930, 1190), (985, 1120)], '#8A5A38', 22); rrect(cr, 935, 1070, 120, 64, 16); fs(cr, H('#6A4328'), 6)
    front(LY, 53, '#4A2A5A', '#66407A')
    return LY


def scenario():
    LY = Layers(); room(LY, '#3A1E2A', '#5A2E40', (1, .75, .6), '#7A5A4A', '#48342C', 110, 420)
    cr = LY.begin('mid')
    board(cr, 70, 190, 940, 650)
    text(cr, 'GIÁ TRONG NƯỚC = THẾ GIỚI + CHÊNH', 540, 280, 44, '#FFD97A')
    for x, lab, gap in ((300, 'LÚC MUA', 140), (780, 'CHÊNH THU HẸP', 70)):
        rrect(cr, x-110, 470, 220, 300, 8); fs(cr, H('#3F8FD8'), 5)
        rrect(cr, x-110, 470-gap, 220, gap, 8); fs(cr, H('#F2C230'), 5)
        text(cr, lab, x, 815, 36, '#F4F0E6'); text(cr, '100', x, 640, 60, '#FFFFFF'); text(cr, '+20' if gap > 100 else '+10', x, 470-gap/2+18, 52, '#3A2410')
    text(cr, '→', 540, 620, 110, '#FF7A6E')
    cr = LY.begin('props')
    rrect(cr, 0, 1355, 1080, 165, 8); fs(cr, H('#4A2A1E'), 5); wood(cr, 0, 1355, 1080, 165, H('#4A2A1E'), 3)
    for x in (80, 860):
        for j in range(5): ell(cr, x+60, 1346-j*20, 52, 15); fs(cr, H('#F2C230'), 4)
    front(LY, 59, '#7A1E22', '#A0303A')
    return LY


def balance():
    LY = Layers(); room(LY, '#26343F', '#3A505E', (1, .92, .7), '#8A8478', '#565046', 125, 380)
    cr = LY.begin('mid')
    line(cr, [(540, 330), (540, 860)], '#C9A04A', 34); rrect(cr, 420, 850, 240, 40, 12); fs(cr, H('#C9A04A'), 6)
    line(cr, [(190, 390), (890, 330)], '#C9A04A', 22); ell(cr, 540, 360, 36, 36); fs(cr, H('#FFD97A'), 7)
    for x, y, lab, col in ((190, 390, 'MỞ RỘNG', '#3F8F5A'), (890, 330, 'THẬN TRỌNG', '#B8582C')):
        line(cr, [(x, y), (x-110, y+230)], '#8A6A2A', 6); line(cr, [(x, y), (x+110, y+230)], '#8A6A2A', 6)
        poly(cr, [(x-140, y+230), (x+140, y+230), (x+95, y+285), (x-95, y+285)], H('#C9A04A'), 6)
        rrect(cr, x-150, y+300, 300, 80, 16); fs(cr, H(col), 6); text(cr, lab, x, y+354, 40, '#FFFFFF')
    for k in range(3): gold_bar(cr, 110+k*55, 560, 60, 58)
    for k in range(4):
        for j in range(3 if k % 2 else 2): ell(cr, 815+k*50, 548-j*16, 24, 10); fs(cr, H('#F2C230'), 3)
    cr = LY.begin('props')
    rrect(cr, 0, 1360, 1080, 160, 8); fs(cr, H('#4A3828'), 5); wood(cr, 0, 1360, 1080, 160, H('#4A3828'), 8)
    front(LY, 61, '#3A5A4A', '#52765E')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.22, thr=.82, vig=.45, grain=.014)
    for fn in (wedding, calc, bridge, fx, tender, scenario, balance):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
