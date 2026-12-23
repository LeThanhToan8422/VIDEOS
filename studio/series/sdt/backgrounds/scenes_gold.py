"""Interior scenes for the gold series: 'home' (Ba Lan's room, Nam Dinh) and 'goldshop' (jeweller counter + price board)."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *

def gold_bar(cr, x, y, w, h):
    poly(cr, [(x+w*.12, y), (x+w*.88, y), (x+w, y+h), (x, y+h)], H('#F2C230'), 3.5)
    poly(cr, [(x+w*.2, y+h*.12), (x+w*.8, y+h*.12), (x+w*.86, y+h*.5), (x+w*.14, y+h*.5)], H('#FFE27A'), 0)

def coin(cr, x, y, r):
    ell(cr, x, y, r, r*.9); fs(cr, H('#F2C230'), 3); ell(cr, x, y, r*.62, r*.55); fs(cr, H('#FFE27A'), 2)

def home(night=False):
    LY = Layers()
    cr = LY.begin('far')                                   # wall
    vgrad(cr, 0, 0, W, HH, [(0, '#5A4A5E'), (.6, '#4A3A48'), (1, '#33283A')] if night else [(0, '#EFC9A0'), (.6, '#E3B88A'), (1, '#C79E70')])
    for x in range(0, W, 120):
        cr.new_path(); cr.move_to(x, 0); cr.line_to(x, 1320); cr.set_source_rgba(.5, .35, .15, .08); cr.set_line_width(4); cr.stroke()
    rgrad(cr, 880, 1300, 800, (1, .78, .4), .75, 0) if night else rgrad(cr, 760, 520, 700, (1, .88, .55), .55, 0)
    cr = LY.begin('mid')                                   # window + wardrobe
    rrect(cr, 640, 330, 340, 460, 10); fs(cr, H('#8A5A38'), 6)
    vgrad(cr, 660, 350, 300, 420, [(0, '#15213F'), (1, '#2B3B66')] if night else [(0, '#BFE1F0'), (1, '#F5E7C0')])
    if night:
        ell(cr, 880, 450, 34, 34); cr.set_source_rgb(*H('#FFF3C4')); cr.fill()
    cr.new_path(); cr.move_to(810, 350); cr.line_to(810, 770); cr.move_to(660, 560); cr.line_to(960, 560); cr.set_source_rgb(*H('#8A5A38')); cr.set_line_width(8); cr.stroke()
    if not night: apoly(cr, [(670, 360), (780, 360), (700, 760), (660, 760)], (1, 1, 1, .25))
    poly(cr, [(600, 320), (680, 320), (640, 900), (580, 900)], H('#C96B4A'), 4); poly(cr, [(940, 320), (1020, 320), (1040, 900), (980, 900)], H('#C96B4A'), 4)
    rrect(cr, 60, 360, 420, 960, 10); fs(cr, H('#5A3526'), 6)     # wardrobe
    wood(cr, 60, 360, 420, 960, H('#5A3526'), 3)
    rrect(cr, 80, 380, 180, 660, 6); fs(cr, H('#6A402D'), 4); rrect(cr, 280, 380, 180, 660, 6); fs(cr, H('#6A402D'), 4)
    for hx in (235, 285): ell(cr, hx, 700, 9, 22); fs(cr, H('#E3B04B'), 3)
    rrect(cr, 80, 1060, 380, 240, 6); fs(cr, H('#8E5A38'), 4); ell(cr, 270, 1180, 14, 14); fs(cr, H('#E3B04B'), 3)
    # framed ancestor photo + calendar
    rrect(cr, 520, 400, 90, 120, 6); fs(cr, H('#4A2C18'), 4); rrect(cr, 530, 410, 70, 100, 4); fs(cr, H('#CDBB98'), 2)
    ell(cr, 565, 450, 17, 20); fs(cr, H('#8E7A60'), 2); ell(cr, 565, 505, 28, 26); fs(cr, H('#8E7A60'), 2)
    cr = LY.begin('ground')                                # floor tiles
    vgrad(cr, 0, 1300, W, 620, [(0, '#B58B66'), (1, '#8E6A4A')])
    for y in (1380, 1480, 1620, 1800):
        cr.new_path(); cr.move_to(0, y); cr.line_to(W, y); cr.set_source_rgba(.3, .2, .1, .3); cr.set_line_width(3); cr.stroke()
    for x in range(-200, W+300, 200):
        cr.new_path(); cr.move_to(x, 1300); cr.line_to(x-(x-540)*.6, 1920); cr.set_source_rgba(.3, .2, .1, .25); cr.set_line_width(3); cr.stroke()
    rrect(cr, 0, 1285, W, 24, 2); fs(cr, H('#5A3A28'), 4)
    shadow(cr, 540, 1560, 480, 60, .3)
    cr = LY.begin('props')                                 # wooden table with the box
    shadow(cr, 880, 1580, 190, 22, .4)
    rrect(cr, 700, 1380, 360, 32, 8); fs(cr, H('#C48A52'), 5); wood(cr, 700, 1380, 360, 32, H('#C48A52'), 4)
    for lx in (730, 1000): rrect(cr, lx, 1410, 24, 170, 6); fs(cr, H('#6A4328'), 4)
    rrect(cr, 760, 1310, 180, 72, 10); fs(cr, H('#7A2E24'), 5)          # lacquered box
    rrect(cr, 760, 1290, 180, 34, 8); fs(cr, H('#A03A2C'), 5)
    for k in range(3): ell(cr, 800+k*50, 1304, 14, 6); fs(cr, H('#F2C230'), 2.5)
    gold_bar(cr, 972, 1348, 62, 34); coin(cr, 960, 1372, 18)
    # oil lamp glow
    cr = LY.begin('fg')
    sparkle_dust(cr, 40, 7, 200, 1500, .45, (2, 5), (1, .93, .7))
    for (lx, ly, L, a, c) in ((-30, 1960, 360, -1.0, '#2F7F45'), (-30, 1960, 300, -1.35, '#3A9A55'), (1110, 1960, 380, -2.15, '#2F7F45'), (1110, 1960, 300, -1.8, '#3A9A55')):
        leaf(cr, lx, ly, L, a, H(c))
    return LY

def goldshop():
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#6A1A1E'), (.5, '#8C2A28'), (1, '#4A1214')])
    for x in range(0, W, 90):
        cr.new_path(); cr.move_to(x, 0); cr.line_to(x, HH); cr.set_source_rgba(1, .8, .4, .05); cr.set_line_width(3); cr.stroke()
    rgrad(cr, 540, 300, 800, (1, .85, .45), .5, 0)
    cr = LY.begin('mid')                                    # price board (static frame; numbers drawn per-frame as cards)
    rrect(cr, 120, 220, 840, 520, 18); fs(cr, H('#1A1214'), 7)
    rrect(cr, 138, 238, 804, 484, 12); fs(cr, H('#241418'), 3)
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(52); cr.set_source_rgb(*H('#FFD97A'))
    for k, t in enumerate(('GIÁ VÀNG HÔM NAY', 'SJC  1 lượng', 'Nhẫn trơn  1 chỉ', 'Vàng 24K  1 chỉ')):
        cr.set_font_size(58 if k == 0 else 46); cr.move_to(175, 320+k*105); cr.show_text(t)
    for k in range(1, 4):
        cr.new_path(); cr.move_to(160, 345+(k-1)*105+105-10); cr.line_to(920, 345+(k-1)*105+105-10); cr.set_source_rgba(1, .85, .4, .25); cr.set_line_width(2); cr.stroke()
    for (lx) in (200, 540, 880):
        lantern(cr, lx, 130, .6, glow=False)
    cr = LY.begin('ground')
    vgrad(cr, 0, 1280, W, 640, [(0, '#D9C9A6'), (1, '#9C8A66')])
    for y in (1380, 1520, 1700):
        cr.new_path(); cr.move_to(0, y); cr.line_to(W, y); cr.set_source_rgba(.3, .2, .1, .25); cr.set_line_width(3); cr.stroke()
    shadow(cr, 540, 1560, 480, 50, .3)
    cr = LY.begin('props')                                  # glass counter with gold display
    rrect(cr, 20, 1000, 1040, 520, 10); fs(cr, H('#4A2418'), 6)
    vgrad(cr, 40, 1020, 1000, 330, [(0, '#BFE6F0'), (1, '#E8F6FA')])
    for sy in (1120, 1235):
        rrect(cr, 60, sy, 960, 14, 3); fs(cr, H('#7A1E22'), 3)
    rnd = random.Random(3)
    for k in range(9):
        gold_bar(cr, 70+k*105, 1070, 80, 42)
    for k in range(9): coin(cr, 105+k*105, 1210, 26)
    for k in range(7):
        ell(cr, 100+k*135, 1318, 26, 14); fs(cr, None, 7); cr.set_source_rgb(*H('#F2C230')); cr.set_line_width(7); cr.new_path(); cr.save(); cr.translate(100+k*135, 1318); cr.scale(1, .54); cr.arc(0, 0, 26, 0, 6.3); cr.restore(); cr.stroke()
    apoly(cr, [(60, 1020), (300, 1020), (200, 1350), (40, 1350)], (1, 1, 1, .2))
    rrect(cr, 20, 1350, 1040, 170, 8); fs(cr, H('#5A2A1A'), 5); wood(cr, 20, 1350, 1040, 170, H('#5A2A1A'), 6)
    rrect(cr, 8, 1340, 1064, 26, 8); fs(cr, H('#C9A04A'), 4)
    cr = LY.begin('fg')
    sparkle_dust(cr, 50, 11, 300, 1500, .6, (2, 6), (1, .9, .5))
    for (lx, ly, L, a, c) in ((-30, 1960, 360, -1.0, '#7A1E22'), (1110, 1960, 380, -2.15, '#7A1E22')):
        leaf(cr, lx, ly, L, a, H(c))
    return LY

def street(dusk=False):
    """Small-town street (Nam Dinh): tube houses, palms, a gold-shop front with sign. dusk=True -> warm/cool evening."""
    from scenes import tube_house, palm, awning
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#3A3F7A'), (.35, '#B9618A'), (.6, '#FFB070'), (1, '#FFD9A0')] if dusk else [(0, '#4A97DA'), (.35, '#9ED3F0'), (.6, '#E4F2F4'), (1, '#FFE6B8')])
    rgrad(cr, 800, 900, 700, (1, .75, .4) if dusk else (1, .92, .65), .7, 0)
    for (cx_, cy_, s_) in ((200, 330, 1.2), (800, 250, 1.3), (900, 640, .9)):
        cloud2(cr, cx_, cy_, s_, (1, .85, .8) if dusk else (1, 1, 1), (.85, .62, .68) if dusk else (.88, .92, .98))
    hills(cr, 1000, 40, H('#5E7F7A') if dusk else H('#6FA89A'), 7, 160)
    cr = LY.begin('mid')
    cols = ['#E8B09A', '#F0D08A', '#9ACBC0', '#DD9AAE', '#B3C0EA', '#F2BE86']; x = -60; i = 0
    while x < W:
        w = 130+random.Random(i).randint(0, 50); h = random.Random(i+40).randint(280, 460)
        tube_house(cr, x, 1290, w, h, H(cols[i % 6]), i); x += w+random.Random(i+7).randint(20, 70); i += 1
    palm(cr, 60, 1300, 380, 1, 2); palm(cr, 1020, 1300, 400, -1, 5)
    if dusk: rrect(cr, 0, 0, W, 1300, 0); cr.set_source_rgba(.1, .05, .25, .25); cr.fill()
    cr = LY.begin('ground')
    vgrad(cr, 0, 1280, W, 640, [(0, '#C9BBA8'), (1, '#A99886')])
    for y in (1380, 1480, 1600, 1760):
        cr.new_path(); cr.move_to(0, y); cr.line_to(W, y); cr.set_source_rgba(.4, .3, .2, .3); cr.set_line_width(3); cr.stroke()
    shadow(cr, 540, 1560, 500, 50, .3)
    cr = LY.begin('props')                       # gold shop front, behind the character
    rrect(cr, 150, 640, 780, 780, 8); fs(cr, H('#F3DDB0'), 5)
    rrect(cr, 130, 610, 820, 56, 8); fs(cr, H('#8C1F24'), 5)
    rrect(cr, 260, 470, 560, 150, 18); fs(cr, H('#7A1518'), 6); rrect(cr, 274, 484, 532, 122, 12); fs(cr, H('#A62A2E'), 3)
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(76); cr.set_source_rgb(*H('#FFD97A'))
    t = 'TIỆM VÀNG'; ext = cr.text_extents(t); cr.move_to(540-ext.width/2-ext.x_bearing, 572); cr.show_text(t)
    rrect(cr, 230, 900, 620, 440, 10); fs(cr, H('#2A1A18'), 5)
    vgrad(cr, 242, 912, 596, 416, [(0, '#FFE9A8'), (1, '#E8B85C')] if dusk else [(0, '#FFF4C8'), (1, '#F0CC7A')])
    for sy in (1040, 1160):
        rrect(cr, 262, sy, 556, 12, 3); fs(cr, H('#7A1E22'), 3)
    for k in range(5): gold_bar(cr, 280+k*105, 988, 78, 40); coin(cr, 310+k*105, 1110, 26)
    awning(cr, 140, 840, 800, 56, H('#C8302A'), H('#FFF3DC'), 10)
    for lx in (230, 850): lantern(cr, lx, 740, .6, glow=False)
    cr = LY.begin('fg')
    sparkle_dust(cr, 40, 5, 200, 1500, .5, (2, 5), (1, .9, .6))
    for (lx, ly, L, a, c) in ((-30, 1960, 360, -1.0, '#2F7F45'), (-30, 1960, 300, -1.35, '#3A9A55'), (1110, 1960, 380, -2.15, '#2F7F45'), (1110, 1960, 300, -1.8, '#3A9A55')):
        leaf(cr, lx, ly, L, a, H(c))
    return LY

if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .92), sat=1.12, bloom=.25, thr=.8, vig=.45, grain=.014)
    home().finish('home', **kw); print('home')
    home(True).finish('home_night', **dict(kw, exposure=.9)); print('home_night')
    goldshop().finish('goldshop', **kw); print('goldshop')
    street().finish('street', **kw); street(True).finish('street_dusk', **dict(kw, exposure=.92)); print('street')
