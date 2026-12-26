"""Scenes for ep37 'why printing money cannot make a country rich': village, ticket, drought, press, hyper, vn1986, world, limits, build."""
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
from scenes_ep35 import desk


def loaf(cr, x, y, s=1.0):
    ell(cr, x, y, 46*s, 28*s); fs(cr, H('#D9933C'), 4)
    for k in (-1, 0, 1): line(cr, [(x+k*18*s-6, y-18*s), (x+k*18*s+6, y-4*s)], '#FFE0A0', 5)


def note(cr, x, y, w, h, col, t='ĐỒNG'):
    rrect(cr, x, y, w, h, 8); fs(cr, H(col), 4); ell(cr, x+w/2, y+h/2, h*.28, h*.28); fs(cr, H('#F4F0D8'), 2)
    text(cr, t, x+w/2, y+h*.62, h*.22, '#3A3A2A')


def sky_village(LY, top, mid):
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, top), (.45, mid), (.62, '#FFE6B8'), (1, '#D8B070')])
    for (x, y, s) in ((200, 300, 1.2), (850, 240, 1.0)): cloud2(cr, x, y, s, (1, 1, 1), (.88, .92, .98))
    hills(cr, 900, 50, H('#6FA86A'), 7, 180)


def huts(cr, base=1250):
    for x, col in ((40, '#E8C890'), (420, '#F0D8A8'), (800, '#D8B880')):
        rrect(cr, x, base-200, 240, 200, 6); fs(cr, H(col), 6)
        poly(cr, [(x-35, base-196), (x+120, base-330), (x+275, base-196)], H('#8A5A32'), 6)
        rrect(cr, x+90, base-120, 66, 120, 6); fs(cr, H('#5A3A22'), 4)


def ground_dirt(LY, c0, c1):
    cr = LY.begin('ground')
    vgrad(cr, 0, 1250, W, 670, [(0, c0), (1, c1)])
    for y in (1380, 1500, 1660): line(cr, [(0, y), (W, y)], '#5A3A22', 3, .25)
    shadow(cr, 540, 1560, 500, 50, .3)


def village():
    LY = Layers(); sky_village(LY, '#4A97DA', '#B8E2F2')
    cr = LY.begin('mid'); huts(cr)
    rrect(cr, 250, 420, 580, 120, 18); fs(cr, H('#7A4A22'), 7); text(cr, 'CHỢ LÀNG PHƯỚC', 540, 500, 56, '#FFE9A8')
    ground_dirt(LY, '#D8B884', '#A88858')
    cr = LY.begin('props')
    desk(cr, '#8A5A32')
    for row, n in enumerate((4, 3)):
        for k in range(n): loaf(cr, 60+k*78+row*39, 1326-row*46); loaf(cr, 800+k*70+row*35, 1326-row*46)
    front(LY, 173, '#2F7F45', '#3A9A55')
    return LY


def ticket():
    LY = Layers(); room(LY, '#20404A', '#325E6C', (1, .95, .75), '#8A7A60', '#54483A', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'TIỀN = PHIẾU ĐÒI HÀNG', 540, 245, 58, '#FFD97A')
    rrect(cr, 190, 310, 700, 260, 14); fs(cr, H('#B8D8A0'), 6); rrect(cr, 214, 334, 652, 212, 8); fs(cr, None, 3); text(cr, 'PHIẾU ĐÒI HÀNG', 540, 462, 58, '#2A3A20')
    for k in range(5): loaf(cr, 170+k*130, 720, 1.2)
    for k, c in enumerate(('#C8302A', '#3A62B8', '#2F8F6A')):
        poly(cr, [(780+k*60, 710), (810+k*60, 680), (840+k*60, 710), (835+k*60, 750), (785+k*60, 750)], H(c), 4)
    text(cr, 'phiếu nhiều hơn, hàng không đổi → mỗi phiếu mua ít hơn', 540, 830, 34, '#E8F4F4')
    cr = LY.begin('props'); desk(cr, '#4A3020')
    front(LY, 179, '#1E5A60', '#2F7A80')
    return LY


def drought():
    LY = Layers()
    cr = LY.begin('far')
    vgrad(cr, 0, 0, W, HH, [(0, '#C8803A'), (.45, '#F0B860'), (.62, '#FFE0A0'), (1, '#C89050')])
    ell(cr, 830, 330, 120, 120); cr.set_source_rgb(1, .95, .7); cr.fill()
    hills(cr, 900, 40, H('#A8783A'), 7, 180)
    cr = LY.begin('mid'); huts(cr)
    rrect(cr, 210, 500, 660, 120, 18); fs(cr, H('#6A3A1A'), 7); text(cr, 'CÓ HÀNG, THIẾU NGƯỜI MUA', 540, 578, 44, '#FFE9A8')
    ground_dirt(LY, '#C89058', '#8A5A30')
    cr = LY.begin('ground')
    rnd = random.Random(2)
    for _ in range(26):
        x = rnd.uniform(0, W); y = rnd.uniform(1360, 1880); line(cr, [(x, y), (x+rnd.uniform(-60, 60), y+30), (x+rnd.uniform(-60, 60), y+70)], '#5A3416', 4, .7)
    cr = LY.begin('props'); desk(cr, '#7A4A22')
    for k in range(4): loaf(cr, 70+k*70, 1326); loaf(cr, 800+k*70, 1326)
    front(LY, 181, '#8A6A20', '#A8842A')
    return LY


def press():
    LY = Layers(); room(LY, '#2A2440', '#423A66', (1, .85, .6), '#7A6A5A', '#463C32', 115, 420)
    cr = LY.begin('mid')
    rrect(cr, 180, 170, 720, 110, 14); fs(cr, H('#14101E'), 7); text(cr, '"THUẾ VÔ HÌNH"', 540, 248, 58, '#FFD97A')
    rrect(cr, 200, 470, 680, 330, 30); fs(cr, H('#5A6472'), 9)
    for x in (330, 750):
        ell(cr, x, 520, 100, 100); fs(cr, H('#8A929C'), 8); ell(cr, x, 520, 30, 30); fs(cr, H('#3A404C'), 6)
    rrect(cr, 330, 600, 420, 46, 10); fs(cr, H('#14101E'), 5)
    for k in range(3): note(cr, 370+k*12, 640+k*56, 320, 100, '#B8D8A0')
    for x, y, a in ((90, 380, -.3), (930, 350, .35), (80, 640, .25), (960, 640, -.2)):
        cr.save(); cr.translate(x, y); cr.rotate(a); note(cr, -70, -36, 140, 72, '#B8D8A0'); cr.restore()
    cr = LY.begin('props'); desk(cr, '#3A2A3A')
    for x0 in (40, 820):
        for k in range(5): note(cr, x0+(k % 2)*14, 1320-k*26, 200, 56, '#A8CC90')
    front(LY, 191, '#4A2A5A', '#66407A')
    return LY


def hyper():
    LY = Layers(); room(LY, '#3A2A22', '#5E463A', (1, .8, .55), '#7A6050', '#46362C', 90, 420)
    cr = LY.begin('mid')
    text(cr, 'SIÊU LẠM PHÁT', 540, 245, 66, '#FFD97A')
    for k, (t, y_) in enumerate((('ĐỨC · 1923', 310), ('HUNGARY · 1946', 420), ('ZIMBABWE · 2008', 530))):
        rrect(cr, 230, y_, 620, 90, 18); fs(cr, H(['#8A2A24', '#2F5C86', '#2F7A45'][k]), 7); text(cr, t, 540, y_+62, 46, '#FFFFFF')
    rnd = random.Random(7)                                     # wheelbarrow full of notes
    for _ in range(40):
        note(cr, rnd.uniform(330, 620), rnd.uniform(660, 750), 120, 56, ['#B8D8A0', '#E8D8A0', '#D8B8A0'][rnd.randrange(3)])
    poly(cr, [(290, 750), (800, 750), (720, 870), (370, 870)], H('#7A8290'), 8)
    ell(cr, 690, 890, 52, 52); fs(cr, H('#2A2222'), 8); ell(cr, 690, 890, 16, 16); fs(cr, H('#BBB0A0'), 4)
    line(cr, [(300, 760), (170, 690)], '#5A3A22', 18)
    cr = LY.begin('props'); desk(cr, '#4A2E22')
    for x0 in (20, 820):
        for k in range(6): note(cr, x0+(k % 2)*18, 1322-k*24, 220, 54, '#E8D8A0')
    front(LY, 193, '#7A4A1E', '#96602A')
    return LY


def vn1986():
    LY = Layers(); room(LY, '#8A9A8A', '#B8B8A0', (1, .95, .7), '#9A8A6A', '#6A5A44', 150, 420)
    cr = LY.begin('mid')
    rrect(cr, 150, 190, 780, 120, 10); fs(cr, H('#A8302A'), 8); text(cr, 'CỬA HÀNG MẬU DỊCH · 1980s', 540, 270, 46, '#FFE9A8')
    rrect(cr, 200, 360, 680, 330, 10); fs(cr, H('#5A4A38'), 8)
    for sy in (490, 620):
        line(cr, [(215, sy), (865, sy)], '#8A6A44', 14)
    for k in range(3): rrect(cr, 260+k*220, 424, 60, 58, 6); fs(cr, H('#C8B890'), 4)
    for k, x in enumerate((120, 260, 400, 540, 680, 820, 960)):
        ell(cr, x, 760, 40, 40); fs(cr, H('#D8A878'), 5); poly(cr, [(x-62, 748), (x, 700), (x+62, 748)], H('#E8CC8A'), 5)
        rrect(cr, x-40, 798, 80, 110, 20); fs(cr, H(['#5A6A7A', '#6A5A48', '#4A6A50', '#7A4A48'][k % 4]), 5)
    cr = LY.begin('props'); desk(cr, '#5A3A22')
    front(LY, 197, '#4A6A3A', '#64824A')
    return LY


def world():
    LY = Layers(); room(LY, '#142A4A', '#24466E', (.75, .88, 1), '#6A6472', '#3C3844', 110, 420)
    cr = LY.begin('mid')
    text(cr, 'VÌ SAO HỌ CHƯA SỤP ĐỔ?', 540, 245, 56, '#FFD97A')
    for k, (lab, col, sym) in enumerate((('NỢ BẰNG TIỀN MÌNH', '#2F8F6A', '$'), ('THỂ CHẾ ĐỘC LẬP', '#3A62B8', '1'), ('NIỀM TIN TOÀN CẦU', '#B8582C', '€'), ('KINH TẾ LỚN, ĐA DẠNG', '#7A4AA0', '¥'))):
        y = 310+k*135
        rrect(cr, 130, y, 820, 108, 22); fs(cr, H(col), 7); disc(cr, 200, y+54, 38, '#14202A', str(k+1)); text(cr, lab, 580, y+70, 42, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3248')
    front(LY, 199, '#24456A', '#2F5C86')
    return LY


def limits():
    LY = Layers(); room(LY, '#30202A', '#4E3444', (1, .85, .65), '#7A6458', '#46382F', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'BA GIỚI HẠN', 540, 245, 68, '#FFD97A')
    for x, col, lab in ((220, '#B8582C', 'SẢN XUẤT'), (540, '#3A62B8', 'NIỀM TIN'), (860, '#2F8F6A', 'NGOẠI THƯƠNG')):
        rrect(cr, x-145, 330, 290, 540, 16); fs(cr, H(col), 9)
        for y in range(420, 860, 80): line(cr, [(x-140, y), (x+140, y)], '#000000', 4, .22)
        disc(cr, x, 470, 62, '#14202A', str([220, 540, 860].index(x)+1)); text(cr, lab, x, 650, 31, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#3A2430')
    front(LY, 211, '#7A1E22', '#A0303A')
    return LY


def rebuild():
    LY = Layers(); sky_village(LY, '#4A97DA', '#C8EAF2')
    cr = LY.begin('mid'); huts(cr)
    poly(cr, [(420, 1260), (660, 1260), (600, 940), (520, 940)], H('#C8A878'), 5)      # road
    rrect(cr, 80, 760, 200, 110, 10); fs(cr, H('#9AA2AE'), 6); ell(cr, 180, 762, 100, 26); fs(cr, H('#3F88B0'), 6)  # well
    for x in (95, 265): line(cr, [(x, 760), (x, 620)], '#6A4328', 14)
    poly(cr, [(60, 628), (180, 560), (300, 628)], H('#A8472E'), 6)
    rrect(cr, 760, 660, 260, 210, 8); fs(cr, H('#F3DDB0'), 6); poly(cr, [(735, 664), (890, 560), (1045, 664)], H('#2F6A8A'), 6)
    text(cr, 'LỚP HỌC NGHỀ', 890, 720, 30, '#3A2410')
    for k in range(2): rrect(cr, 790+k*120, 750, 80, 70, 6); fs(cr, H('#8FC3DA'), 5)
    rrect(cr, 250, 380, 580, 120, 18); fs(cr, H('#2F6A3A'), 7); text(cr, 'LÀM RA NHIỀU HƠN', 540, 460, 54, '#FFE9A8')
    ground_dirt(LY, '#C8C088', '#8A8450')
    cr = LY.begin('props'); desk(cr, '#8A5A32')
    for row, n in enumerate((4, 3, 2)):
        for k in range(n): loaf(cr, 60+k*78+row*39, 1326-row*46); loaf(cr, 790+k*76+row*38, 1326-row*46)
    front(LY, 223, '#2F7F45', '#3A9A55')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (village, ticket, drought, press, hyper, vn1986, world, limits, rebuild):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
