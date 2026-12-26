"""Scenes for ep36 'is gold really a safe haven': store, shields, shine, history, costs, vnrisk, guard."""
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


def shield(cr, x, y, s, col):
    poly(cr, [(x-s, y-s), (x+s, y-s), (x+s*.9, y+s*.35), (x, y+s*1.2), (x-s*.9, y+s*.35)], H(col), 9)


def store():
    LY = Layers(); room(LY, '#C8D4D8', '#E4D8BC', (1, .95, .7), '#B0A090', '#7E7060', 140, 400)
    cr = LY.begin('mid')
    rrect(cr, 90, 180, 900, 130, 16); fs(cr, H('#A8302A'), 8); text(cr, 'VẬT LIỆU XÂY DỰNG · ĐÀ NẴNG', 540, 265, 46, '#FFE9A8')
    for sy in (520, 760):
        line(cr, [(60, sy), (1020, sy)], '#5A4A3A', 16)
    for k in range(5):
        x = 80+k*190; rrect(cr, x, 380, 160, 134, 26); fs(cr, H('#B8B4AC'), 6); text(cr, 'XI MĂNG', x+80, 458, 30, '#3A342E')
    for row in range(5):
        for k in range(12):
            rrect(cr, 62+k*80+(row % 2)*20, 720-row*34, 74, 30, 3); fs(cr, H('#C8603A'), 4)
    cr = LY.begin('props')
    for x, y in ((20, 1310), (60, 1200), (850, 1310)):
        rrect(cr, x, y, 200, 115, 30); fs(cr, H('#C8C4BC'), 6); line(cr, [(x+20, y+58), (x+180, y+58)], '#8A867E', 10)
    for k in range(4): line(cr, [(900+k*34, 1300), (940+k*34, 900)], '#7A8290', 14)
    front(LY, 137, '#2F5C55', '#3A7A70')
    return LY


def shields():
    LY = Layers(); room(LY, '#24304A', '#384A6A', (.85, .9, 1), '#7A6E66', '#4A423C', 120, 400)
    cr = LY.begin('mid')
    text(cr, 'HAI LOẠI "LÁ CHẮN"', 540, 245, 58, '#FFD97A')
    for x, col, a, b, c in ((300, '#8A6A2A', 'PHÒNG NGỪA', 'đi ngược chiều', 'về trung bình'), (780, '#2F7A55', 'TRÚ ẨN', 'giữ giá đúng lúc', 'hoảng loạn')):
        shield(cr, x, 460, 160, col); text(cr, a, x, 450, 40, '#FFFFFF')
        text(cr, b, x, 730, 40, '#FFF3DC'); text(cr, c, x, 785, 40, '#FFF3DC')
    cr = LY.begin('props'); desk(cr, '#3A2A22')
    front(LY, 139, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def shine():
    LY = Layers(); room(LY, '#5A3A10', '#8A6420', (1, .9, .5), '#8A6A3A', '#543E22', 110, 420)
    cr = LY.begin('mid')
    for k in range(16):
        a = k*math.pi/8; line(cr, [(540+math.cos(a)*230, 520+math.sin(a)*230), (540+math.cos(a)*360, 520+math.sin(a)*360)], '#FFE27A', 16, .55)
    ell(cr, 540, 520, 220, 220); fs(cr, H('#F2C230'), 10)
    gold_bar(cr, 410, 440, 260, 140)
    rrect(cr, 170, 830, 740, 90, 20); fs(cr, H('#3A2410'), 6); text(cr, 'KHI NỖI SỢ LÀ VỀ TIỀN', 540, 890, 46, '#FFE9A8')
    cr = LY.begin('props'); desk(cr, '#5A3A18')
    for x0 in (40, 800):
        for row, n in enumerate((3, 2, 1)):
            for k in range(n): gold_bar(cr, x0+k*76+row*38, 1296-row*52, 74, 50)
    front(LY, 149, '#7A5A10', '#9A7A20')
    return LY


def history():
    LY = Layers(); room(LY, '#1C2A2A', '#304644', (1, .9, .6), '#7A6A54', '#483E30', 100, 420)
    cr = LY.begin('mid')
    board(cr, 50, 170, 980, 700, '#101A1A')
    text(cr, 'GIÁ VÀNG (USD/OUNCE)', 540, 255, 50, '#FFD97A')
    P = [(100, 790, '', 0), (260, 590, '850 · 1980', -1), (420, 750, '≈250 · cuối 90s', 1), (560, 590, '2008', 0), (680, 480, '≈1.900 · 2011', -1), (770, 580, '≈1.050 · 2015', 1), (900, 340, '≈5.600', -1), (980, 440, '≈3.600', 1)]
    line(cr, [(x, y) for x, y, _, _ in P], '#F2C230', 11)
    for x, y, lab, d in P[1:]:
        ell(cr, x, y, 13, 13); fs(cr, H('#FFF3C4'), 4)
        if lab: text(cr, lab, min(x, 920), y+(-30 if d < 0 else 55 if d > 0 else -30), 32, '#F4F0E6')
    text(cr, 'sơ đồ minh họa, không theo tỷ lệ', 540, 848, 28, '#9AB0AC')
    cr = LY.begin('props'); desk(cr, '#3A2E20')
    front(LY, 151, '#1E5A40', '#2F7A55', (.9, 1, .9))
    return LY


def costs():
    LY = Layers(); room(LY, '#3A2030', '#5C3450', (1, .85, .65), '#8A6A58', '#54403A', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'CHI PHÍ GIỮ VÀNG', 540, 245, 58, '#FFD97A')
    for k, (lab, col) in enumerate((('MẤT LÃI (cơ hội)', '#2F8F6A'), ('CHÊNH MUA – BÁN ≈ 3%', '#3A62B8'), ('CHÊNH VỚI THẾ GIỚI', '#B8582C'), ('CẤT GIỮ, AN NINH', '#7A4AA0'))):
        y = 310+k*135
        rrect(cr, 130, y, 820, 108, 22); fs(cr, H(col), 7); disc(cr, 200, y+54, 38, '#14202A', str(k+1)); text(cr, lab, 580, y+70, 42, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#4A2E22')
    front(LY, 157, '#7A1E22', '#A0303A')
    return LY


def vnrisk():
    LY = Layers(); room(LY, '#123848', '#20586A', (.7, .95, 1), '#7A7064', '#48423A', 110, 420)
    cr = LY.begin('mid')
    text(cr, 'BA THỨ CÙNG LÚC', 540, 245, 58, '#FFD97A')
    for x, y, col, sym, lab in ((250, 450, '#C8922A', '$', 'Vàng thế giới'), (830, 450, '#2F8F4A', '↔', 'Tỷ giá'), (540, 660, '#C8302A', '+', 'Chênh trong nước')):
        ell(cr, x, y, 130, 130); fs(cr, H(col), 9); text(cr, sym, x, y+38, 110, '#FFFFFF'); text(cr, lab, x, y+190, 42, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3A40')
    front(LY, 163, '#1E5A60', '#2F7A80', (.85, 1, 1))
    return LY


def guard():
    LY = Layers(); room(LY, '#26263A', '#3E3E5C', (1, .92, .7), '#7A6E6A', '#46403E', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'VỆ SĨ CÓ SỞ TRƯỜNG', 540, 240, 56, '#FFD97A')
    shield(cr, 540, 440, 140, '#C9A04A'); gold_bar(cr, 465, 395, 150, 80)
    for x, col, head, items in ((290, '#2F7A55', 'CHỐNG TỐT', ('Lạm phát kéo dài', 'Tiền mất giá', 'Lãi suất thực thấp')), (790, '#A0303A', 'CHỐNG KÉM', ('Cần tiền mặt gấp', 'Lãi suất thực cao', 'Đô la mạnh'))):
        rrect(cr, x-230, 640, 460, 250, 22); fs(cr, H(col), 7); text(cr, head, x, 695, 42, '#FFE9A8')
        for k, t in enumerate(items): text(cr, t, x, 755+k*50, 36, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#3A2E3A')
    front(LY, 167, '#4A2A5A', '#66407A')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (store, shields, shine, history, costs, vnrisk, guard):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
