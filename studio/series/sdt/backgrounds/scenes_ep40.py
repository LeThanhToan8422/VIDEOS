"""Scenes for ep40 'gold, USD or Bitcoin': f_save, f_power, f_gold, f_usd, f_btc, f_race, f_table, f_tips, f_jars, f_series."""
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


def coin(cr, x, y, r):
    """Bitcoin coin: a B with two ticks (Arial has no bitcoin glyph)."""
    disc(cr, x, y, r, '#E8922A', 'B')
    for dx in (-.14, .1):
        line(cr, [(x+r*dx, y-r*.62), (x+r*dx, y-r*.42)], '#FFFFFF', r*.09)
        line(cr, [(x+r*dx, y+r*.42), (x+r*dx, y+r*.62)], '#FFFFFF', r*.09)


def bill(cr, x, y, w, h):
    rrect(cr, x, y, w, h, 14); fs(cr, H('#4A9A5A'), 7); ell(cr, x+w/2, y+h/2, h*.3, h*.3); fs(cr, H('#A8D8A8'), 4)
    text(cr, '$', x+w/2, y+h*.68, h*.46, '#1E5A2A')


def three(cr, y):
    gold_bar(cr, 110, y-60, 220, 116); bill(cr, 410, y-70, 260, 140); coin(cr, 860, y, 92)


def f_save():
    LY = Layers(); room(LY, '#24405A', '#3C6280', (1, .92, .68), '#A88A62', '#705840', 125, 420)
    cr = LY.begin('mid')
    text(cr, '300 TRIỆU, CHỌN GÌ?', 540, 245, 60, '#FFD97A')
    board(cr, 70, 320, 940, 500, '#14222E')
    three(cr, 530)
    for x, t in ((220, 'VÀNG'), (540, 'ĐÔ LA'), (860, 'BITCOIN')): text(cr, t, x, 700, 44, '#FFFFFF')
    text(cr, '?', 540, 790, 66, '#FFD97A')
    cr = LY.begin('props'); desk(cr, '#6A4830')
    front(LY, 317, '#2F7F45', '#3A9A55')
    return LY


def f_power():
    LY = Layers(); room(LY, '#3A2A38', '#5E4258', (1, .85, .6), '#8A6A58', '#543C38', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'ĐƯỜNG CHẠY LẠM PHÁT', 540, 245, 56, '#FFD97A')
    board(cr, 70, 320, 940, 520, '#1C1018')
    for k in range(4): line(cr, [(110, 420+k*100), (970, 420+k*100)], '#F4F0E6', 4, .35)
    for k in range(6): rrect(cr, 850, 380+k*66, 66, 66, 2); fs(cr, H('#F4F0E6' if k % 2 else '#2A2A30'), 3)
    gold_bar(cr, 420, 430, 120, 66); bill(cr, 250, 530, 130, 72); coin(cr, 620, 670, 42)
    for k in range(3): line(cr, [(130+k*20, 740+k*22), (260+k*40, 740+k*22)], '#FF7A6A', 10)
    text(cr, 'GIÁ CẢ', 440, 790, 44, '#FF9A8A')
    cr = LY.begin('props'); desk(cr, '#4A2E38')
    front(LY, 331, '#7A3A5A', '#9A5274', (1, .85, .85))
    return LY


def _pc(cr, items):
    for k, (lab, col) in enumerate(items):
        y = 660+k*105; rrect(cr, 190, y, 700, 86, 20); fs(cr, H(col), 7); text(cr, lab, 540, y+57, 38, '#FFFFFF')


def f_gold():
    LY = Layers(); room(LY, '#4A3414', '#72541E', (1, .9, .55), '#8A6A40', '#54401E', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'VÀNG', 540, 250, 72, '#FFE9A8')
    for row, n in enumerate((3, 2, 1)):
        for k in range(n): gold_bar(cr, 540-n*120+k*240+10, 520-row*108, 220, 104)
    _pc(cr, (('KHAN HIẾM, LỊCH SỬ DÀI', '#2F7A4A'), ('KHÔNG LÃI, CÓ THỂ GIẢM SÂU', '#A83A2A')))
    cr = LY.begin('props'); desk(cr, '#4A3018')
    front(LY, 337, '#7A5A10', '#9A7A20')
    return LY


def f_usd():
    LY = Layers(); room(LY, '#1A3A30', '#2C5C4A', (.95, 1, .8), '#8A7A60', '#54483A', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'ĐÔ LA MỸ', 540, 250, 72, '#D8FFD8')
    for k in range(3): bill(cr, 270+k*30, 470-k*70, 480, 150)
    _pc(cr, (('VAI TRÒ TOÀN CẦU', '#2F7A4A'), ('GỬI USD TRONG NƯỚC: LÃI 0%', '#A83A2A')))
    cr = LY.begin('props'); desk(cr, '#2A3A28')
    front(LY, 347, '#1E5A40', '#2F7A55', (.9, 1, .9))
    return LY


def f_btc():
    LY = Layers(); room(LY, '#1A1C34', '#2E3258', (.85, .85, 1), '#6A6478', '#3A3648', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'BITCOIN', 540, 250, 72, '#FFC87A')
    board(cr, 130, 310, 820, 320, '#0E1020')
    line(cr, [(170, 560), (260, 520), (340, 545), (440, 380), (500, 450), (570, 350), (650, 500), (730, 470), (830, 590), (910, 570)], '#FF8A3A', 10)
    coin(cr, 240, 400, 66)
    _pc(cr, (('TỐI ĐA 21 TRIỆU', '#2F5C9A'), ('BIẾN ĐỘNG RẤT MẠNH', '#A83A2A')))
    cr = LY.begin('props'); desk(cr, '#24243A')
    front(LY, 349, '#2A2A68', '#40408A', (.8, .8, 1))
    return LY


def f_race():
    LY = Layers(); room(LY, '#2A3840', '#42565E', (1, .92, .7), '#8A8478', '#565046', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'THÍ NGHIỆM HAI NĂM', 540, 245, 56, '#FFD97A')
    for x, yr in ((300, '2025'), (780, '2026')):
        board(cr, x-220, 310, 440, 550, '#101A20'); text(cr, yr, x, 390, 56, '#FFFFFF')
    for x, ups in ((300, (True, False, True)), (780, (False, True, False))):
        for k, (name, up) in enumerate(zip(('VÀNG', 'ĐÔ LA', 'BITCOIN'), ups)):
            y = 440+k*130
            if x == 300 and k == 2:     # 2025: the script only gives the October peak, not the year's result
                rrect(cr, x-190, y, 380, 108, 18); fs(cr, H('#5A5A6A'), 6); text(cr, 'BITCOIN: đỉnh T10', x, y+68, 36, '#FFFFFF'); continue
            rrect(cr, x-190, y, 380, 108, 18); fs(cr, H('#2F7A4A' if up else '#A83A2A'), 6)
            text(cr, name, x-50, y+68, 38, '#FFFFFF')
            s = -1 if up else 1
            poly(cr, [(x+115, y+54+s*34), (x+80, y+54-s*26), (x+150, y+54-s*26)], H('#FFFFFF'), 4)
    cr = LY.begin('props'); desk(cr, '#4A3828')
    front(LY, 353, '#3A5A4A', '#52765E')
    return LY


def f_table():
    LY = Layers(); room(LY, '#2A2444', '#443A6C', (1, .9, .7), '#7A6A68', '#46393A', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'BỐN CÂU HỎI', 540, 245, 62, '#FFD97A')
    cols = (480, 670, 860)
    for x, t, c in zip(cols, ('VÀNG', 'ĐÔ LA', 'BTC'), ('#B8882A', '#2F8F4A', '#C8702A')):
        rrect(cr, x-90, 310, 180, 90, 14); fs(cr, H(c), 6); text(cr, t, x, 370, 38, '#FFFFFF')
    rows = (('Thu nhập?', ('không', 'tùy', 'không')), ('Biến động?', ('vừa', 'rất ít', 'rất lớn')),
            ('Nguồn cung?', ('tự nhiên', 'Fed', 'mã nguồn')), ('Bán ở VN?', ('dễ, ~3%', 'bị giới hạn', 'đang xây')))
    for k, (q, vals) in enumerate(rows):
        y = 420+k*115
        rrect(cr, 60, y, 320, 100, 14); fs(cr, H('#1C1830'), 6); text(cr, q, 220, y+62, 36, '#FFE9A8')
        for x, v in zip(cols, vals):
            rrect(cr, x-90, y, 180, 100, 14); fs(cr, H('#F4F0E6'), 6); text(cr, v, x, y+62, 30, '#1C1830')
    cr = LY.begin('props'); desk(cr, '#3A2A40')
    front(LY, 359, '#4A2A5A', '#66407A')
    return LY


def f_tips():
    LY = Layers(); room(LY, '#1E3048', '#304A6A', (.85, .9, 1), '#7A7268', '#48423C', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'TRƯỚC KHI CHỌN', 540, 245, 60, '#FFD97A')
    for k, (lab, col) in enumerate((('MỤC TIÊU VÀ THỜI HẠN', '#2F8F6A'), ('QUỸ KHẨN CẤP TRƯỚC', '#3A62B8'), ('KHÔNG DỒN MỘT CHỖ', '#B8582C'), ('KHÔNG HIỂU THÌ DỪNG', '#8A3A34'))):
        y = 320+k*135
        rrect(cr, 130, y, 820, 108, 22); fs(cr, H(col), 7); disc(cr, 200, y+54, 38, '#14202A', str(k+1)); text(cr, lab, 580, y+70, 42, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3248')
    front(LY, 367, '#24456A', '#2F5C86')
    return LY


def f_jars():
    LY = Layers(); room(LY, '#38283A', '#5A4054', (1, .9, .68), '#A88462', '#6C5040', 125, 420)
    cr = LY.begin('mid')
    text(cr, 'CHIA THEO MỤC ĐÍCH', 540, 245, 56, '#FFD97A')
    for k, (lab, sub, lv, col) in enumerate((('CẦN GẦN', 'an toàn, dễ rút', .75, '#4AA0D8'), ('DÀI HẠN', 'nhiều loại', .6, '#E8A82A'), ('CHỊU LỖ ĐƯỢC', 'phần nhỏ', .25, '#D8604A'))):
        x = 80+k*320
        rrect(cr, x, 380, 280, 380, 40); fs(cr, H('#DCEAF0'), 8)
        cr.save(); rrect(cr, x+6, 386, 268, 368, 36); cr.clip(); cr.rectangle(x, 760-380*lv, 280, 380*lv); cr.set_source_rgb(*H(col)); cr.fill(); cr.restore()
        rrect(cr, x+50, 340, 180, 52, 14); fs(cr, H('#8A6A4A'), 6)
        text(cr, lab, x+140, 820, 36, '#FFFFFF'); text(cr, sub, x+140, 868, 30, '#F4E0D0')
    cr = LY.begin('props'); desk(cr, '#4A3040')
    front(LY, 373, '#5A3A6A', '#76548A')
    return LY


def f_series():
    LY = Layers(); room(LY, '#3A1E20', '#5E3232', (1, .85, .55), '#8A6248', '#543A2C', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'HẾT SERIES VÀNG · USD · TỶ GIÁ', 540, 245, 46, '#FFD97A')
    three(cr, 420)
    board(cr, 130, 560, 820, 320, '#140C0C')
    text(cr, 'SERIES MỚI: CHỨNG KHOÁN', 540, 630, 42, '#FFFFFF')
    for k, h in enumerate((70, 110, 90, 140, 120, 180, 160, 200)):
        x = 200+k*90; up = k not in (2, 4, 6)
        line(cr, [(x+25, 860-h-30), (x+25, 860)], '#C8C0B0', 4)
        rrect(cr, x, 850-h, 50, h*.6, 6); fs(cr, H('#3FC070' if up else '#F0604A'), 4)
    cr = LY.begin('props'); desk(cr, '#4A2418')
    front(LY, 379, '#7A1E22', '#A0303A', (1, .7, .6))
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (f_save, f_power, f_gold, f_usd, f_btc, f_race, f_table, f_tips, f_jars, f_series):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
