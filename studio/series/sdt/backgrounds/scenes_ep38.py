"""Scenes for ep38 'what are foreign reserves': grocery, tinbox, holdings, uses, asia97, tradeoff, vnres, myths."""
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


def rows(cr, title, items, y0=310, step=135):
    text(cr, title, 540, 245, 56, '#FFD97A')
    for k, (lab, col) in enumerate(items):
        y = y0+k*step
        rrect(cr, 130, y, 820, 108, 22); fs(cr, H(col), 7); disc(cr, 200, y+54, 38, '#14202A', str(k+1)); text(cr, lab, 580, y+70, 42, '#FFFFFF')


def tin(cr, x, y, w, h):
    rrect(cr, x, y, w, h, 18); fs(cr, H('#9AA8B4'), 8); rrect(cr, x-10, y-30, w+20, 46, 14); fs(cr, H('#B8C4CE'), 8)
    for k in range(1, 4): line(cr, [(x+k*w/4, y+26), (x+k*w/4, y+h-12)], '#6A7884', 5)


def grocery():
    LY = Layers(); room(LY, '#2F6A72', '#4A8A88', (1, .92, .65), '#B89A70', '#80684A', 130, 420)
    cr = LY.begin('mid')
    rrect(cr, 130, 180, 820, 120, 16); fs(cr, H('#A8302A'), 8); text(cr, 'TẠP HÓA BÁC BÌNH · CẦN THƠ', 540, 260, 44, '#FFE9A8')
    rnd = random.Random(6)
    for sy in (460, 610, 760):
        line(cr, [(70, sy), (1010, sy)], '#6A4328', 18)
        x = 90
        while x < 960:
            w = rnd.randint(46, 84); h = rnd.randint(60, 108)
            rrect(cr, x, sy-h-8, w, h, 12); fs(cr, H(['#E7476A', '#3FA2D9', '#F4B83D', '#5BA88C', '#F4F0E6'][rnd.randrange(5)]), 4)
            x += w+14
    cr = LY.begin('props'); desk(cr, '#7A4A28'); tin(cr, 800, 1250, 210, 100)
    for k in range(3):
        rrect(cr, 40+k*84, 1270-k*0, 76, 84, 16); fs(cr, H(['#F4B83D', '#C8603A', '#5BA88C'][k]), 5)
    front(LY, 227, '#2F7F45', '#3A9A55')
    return LY


def tinbox():
    LY = Layers(); room(LY, '#24304A', '#3E5478', (1, .92, .7), '#7A6E60', '#463E36', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'CHIẾC HỘP THIẾC CỦA QUỐC GIA', 540, 245, 52, '#FFD97A')
    tin(cr, 260, 470, 560, 330)
    for x, col, t in ((350, '#2F8F4A', '$'), (540, '#3A62B8', '€'), (730, '#C8922A', '¥')):
        disc(cr, x, 420, 76, col, t)
    text(cr, 'không để kiếm lời, để không gục ngã', 540, 870, 40, '#E8F0FF')
    cr = LY.begin('props'); desk(cr, '#3A2A22')
    front(LY, 229, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def holdings():
    LY = Layers(); room(LY, '#1E3A36', '#306058', (1, .92, .7), '#8A7A60', '#54483A', 110, 420)
    cr = LY.begin('mid')
    text(cr, 'TRONG HỘP CÓ GÌ?', 540, 245, 58, '#FFD97A')
    for k, (lab, col, sym) in enumerate((('NGOẠI TỆ MẠNH', '#2F8F4A', '$'), ('TRÁI PHIẾU, TIỀN GỬI', '#3A62B8', '€'), ('VÀNG', '#B8882A', ''), ('SDR (IMF)', '#7A4AA0', 'S'))):
        x = 100+(k % 2)*460; y = 320+(k//2)*270
        rrect(cr, x, y, 420, 230, 26); fs(cr, H(col), 8)
        if sym: disc(cr, x+210, y+84, 56, '#14202A', sym)
        else: gold_bar(cr, x+140, y+50, 140, 72)
        text(cr, lab, x+210, y+200, 36, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3A30')
    front(LY, 233, '#1E5A40', '#2F7A55', (.9, 1, .9))
    return LY


def uses():
    LY = Layers(); room(LY, '#2A2444', '#443A6C', (1, .9, .7), '#7A6A68', '#46393A', 120, 420)
    cr = LY.begin('mid')
    rows(cr, 'BỐN CÔNG DỤNG', (('CAN THIỆP TỶ GIÁ', '#2F8F6A'), ('BẢO ĐẢM THANH TOÁN', '#3A62B8'), ('TẠO NIỀM TIN', '#B8582C'), ('ĐỆM KHỦNG HOẢNG', '#7A4AA0')))
    cr = LY.begin('props'); desk(cr, '#3A2A40')
    front(LY, 239, '#4A2A5A', '#66407A')
    return LY


def asia97():
    LY = Layers(); room(LY, '#3A1418', '#66222A', (1, .5, .4), '#6A4448', '#38242A', 110, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 660, '#160A0E')
    text(cr, 'KHỦNG HOẢNG CHÂU Á · 1997', 540, 275, 50, '#FFD97A')
    pts = [(130, 420), (260, 425), (390, 418), (500, 430), (590, 560), (690, 640), (800, 700), (940, 760)]
    line(cr, pts, '#FF5A4A', 13)
    line(cr, [(500, 320), (500, 800)], '#FFD97A', 4, .7); text(cr, '2/7: thả nổi đồng baht', 700, 380, 34, '#FFFFFF')
    text(cr, 'THÁI LAN → INDONESIA → HÀN QUỐC', 540, 815, 34, '#FFB0A0')
    cr = LY.begin('props'); desk(cr, '#3A1E18')
    front(LY, 241, '#7A1E22', '#A0303A', (1, .6, .5))
    return LY


def tradeoff():
    LY = Layers(); room(LY, '#2A3840', '#42565E', (1, .92, .7), '#8A8478', '#565046', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'BAO NHIÊU LÀ ĐỦ?', 540, 245, 62, '#FFD97A')
    cx_, cy_ = 540, 700
    for a0, a1, col in ((math.pi, math.pi*1.33, '#C8302A'), (math.pi*1.33, math.pi*1.67, '#3F8F5A'), (math.pi*1.67, math.pi*2, '#C8922A')):
        cr.new_path(); cr.arc(cx_, cy_, 370, a0, a1); cr.arc_negative(cx_, cy_, 220, a1, a0); cr.close_path(); fs(cr, H(col), 8)
    line(cr, [(cx_, cy_), (cx_+40, cy_-300)], '#F4F0E6', 18); ell(cr, cx_, cy_, 44, 44); fs(cr, H('#FFD97A'), 7)
    text(cr, 'QUÁ ÍT', 235, 780, 42, '#FFFFFF'); text(cr, 'QUÁ NHIỀU', 845, 780, 42, '#FFFFFF')
    text(cr, 'dễ tổn thương', 235, 835, 32, '#FFB0A0'); text(cr, 'tốn kém', 845, 835, 32, '#FFE2A0')
    cr = LY.begin('props'); desk(cr, '#4A3828')
    front(LY, 251, '#3A5A4A', '#52765E')
    return LY


def vnres():
    LY = Layers(); room(LY, '#3A2A18', '#5E462A', (1, .88, .55), '#8A6A48', '#54402C', 115, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 690, '#1C140C')
    text(cr, 'DỰ TRỮ NGOẠI HỐI VIỆT NAM', 540, 275, 48, '#FFD97A')
    for x, v, lab, val, col in ((340, 111.8, '1/2022', '> 111,8 tỷ USD', '#F2C230'), (740, 87.6, '6/2026', '≈ 87,6 tỷ USD', '#FF7A6E')):
        h = v*3.3; rrect(cr, x-110, 760-h, 220, h, 10); fs(cr, H(col), 6)
        text(cr, val, x, 740-h, 38, '#FFFFFF'); text(cr, lab, x, 820, 42, '#F4F0E6')
    cr = LY.begin('props'); desk(cr, '#4A3020')
    front(LY, 257, '#7A5A10', '#9A7A20')
    return LY


def myths():
    LY = Layers(); room(LY, '#1E3048', '#304A6A', (.85, .9, 1), '#7A7268', '#48423C', 120, 420)
    cr = LY.begin('mid')
    rows(cr, 'BỐN HIỂU LẦM', (('GIẢM = SẮP KHỦNG HOẢNG?', '#8A3A34'), ('CÀNG NHIỀU CÀNG TỐT?', '#8A5A24'), ('TIỀN CỦA DÂN, CHIA ĐƯỢC?', '#5A4A88'), ('CHỈ LÀ ĐÔ LA?', '#2F5C86')))
    cr = LY.begin('props'); desk(cr, '#2A3248')
    front(LY, 263, '#24456A', '#2F5C86')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (grocery, tinbox, holdings, uses, asia97, tradeoff, vnres, myths):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
