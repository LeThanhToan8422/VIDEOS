"""Scenes for ep39 'strong vs weak currency': call, meaning, zurich, snb, tokyo, race, vnflow, roles, recap."""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import math, random, cairo
from bg import *
from scenes_ep32 import text, line, room, front
from scenes_ep33 import board
from scenes_ep34 import disc
from scenes_ep35 import desk


def fuji(cr, x, y, w, h):
    rrect(cr, x, y, w, h, 18); fs(cr, H('#F4B8A0'), 8)
    cr.save(); rrect(cr, x, y, w, h, 18); cr.clip()
    ell(cr, x+w*.75, y+h*.22, 46, 46); fs(cr, H('#E8503A'), 0)
    poly(cr, [(x, y+h), (x+w*.38, y+h*.3), (x+w*.62, y+h*.3), (x+w, y+h)], H('#5A6A9A'), 6)
    poly(cr, [(x+w*.38, y+h*.3), (x+w*.62, y+h*.3), (x+w*.7, y+h*.47), (x+w*.56, y+h*.42), (x+w*.5, y+h*.52), (x+w*.42, y+h*.42), (x+w*.3, y+h*.47)], H('#F6F4F0'), 4)
    cr.restore()


def alps(cr, x, y, w, h):
    rrect(cr, x, y, w, h, 18); fs(cr, H('#A8D4F0'), 8)
    cr.save(); rrect(cr, x, y, w, h, 18); cr.clip()
    for dx, ph, col in ((0, .42, '#6A8098'), (.34, .22, '#566C86')):
        px, py = x+w*(dx+.33), y+h*ph
        poly(cr, [(px-w*.45, y+h), (px, py), (px+w*.45, y+h)], H(col), 6)
        poly(cr, [(px-w*.13, py+h*.17), (px, py), (px+w*.13, py+h*.17), (px+w*.04, py+h*.13), (px-w*.05, py+h*.2)], H('#F8FAFF'), 4)
    cr.restore()


def arrow(cr, x, y, up, col):
    s = -1 if up else 1
    poly(cr, [(x-42, y-s*90), (x+42, y-s*90), (x+42, y), (x+95, y), (x, y+s*110), (x-95, y), (x-42, y)], H(col), 8)


def call():
    LY = Layers(); room(LY, '#24304A', '#3A4C70', (1, .9, .7), '#7A6A60', '#46393A', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'CUỘC GỌI VIDEO BUỔI TỐI', 540, 245, 52, '#FFD97A')
    fuji(cr, 70, 320, 450, 430); alps(cr, 560, 320, 450, 430)
    text(cr, 'HẠ · TOKYO', 295, 820, 46, '#FFFFFF'); text(cr, 'TUẤN · ZURICH', 785, 820, 46, '#FFFFFF')
    text(cr, 'đồng yên yếu', 295, 875, 34, '#FFB0A0'); text(cr, 'đồng franc mạnh', 785, 875, 34, '#A8F0C0')
    cr = LY.begin('props'); desk(cr, '#3A2A30')
    front(LY, 269, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def meaning():
    LY = Layers(); room(LY, '#1E3A36', '#306058', (1, .92, .7), '#8A7A60', '#54483A', 110, 420)
    cr = LY.begin('mid')
    text(cr, '"MẠNH" HAY "YẾU" LÀ GÌ?', 540, 245, 52, '#FFD97A')
    board(cr, 80, 310, 440, 560, '#10241C'); board(cr, 560, 310, 440, 560, '#2A1414')
    arrow(cr, 300, 520, True, '#4ACF7A'); arrow(cr, 780, 520, False, '#FF6A5A')
    text(cr, 'MẠNH LÊN', 300, 720, 48, '#FFFFFF'); text(cr, 'đổi được nhiều hơn', 300, 790, 32, '#A8F0C0')
    text(cr, 'YẾU ĐI', 780, 720, 48, '#FFFFFF'); text(cr, 'đổi được ít hơn', 780, 790, 32, '#FFB0A0')
    cr = LY.begin('props'); desk(cr, '#2A3A30')
    front(LY, 271, '#1E5A40', '#2F7A55', (.9, 1, .9))
    return LY


def zurich():
    LY = Layers(); room(LY, '#2A4060', '#4A6A92', (.9, .95, 1), '#8A8078', '#524A46', 125, 420)
    cr = LY.begin('mid')
    alps(cr, 70, 180, 940, 520)
    for k, (lab, col) in enumerate((('NHẬP KHẨU RẺ HƠN', '#2F8F5A'), ('XUẤT KHẨU ĐẮT HƠN', '#B8432F'))):
        y = 730+k*100; rrect(cr, 190, y, 700, 84, 20); fs(cr, H(col), 7); text(cr, lab, 540, y+56, 40, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#4A3424')
    for k in range(3):
        x = 50+k*80; ell(cr, x+34, 1310, 36, 36); fs(cr, H('#D8D4CC'), 6); ell(cr, x+34, 1310, 22, 22); fs(cr, H('#F8F6F0'), 3)
        line(cr, [(x+34, 1310), (x+34, 1294)], '#2A2A30', 4); line(cr, [(x+34, 1310), (x+46, 1316)], '#2A2A30', 4)
    front(LY, 277, '#24456A', '#2F5C86', (.85, .92, 1))
    return LY


def snb():
    LY = Layers(); room(LY, '#2A1C30', '#4A3050', (1, .7, .55), '#6A5458', '#38282E', 110, 420)
    cr = LY.begin('mid')
    board(cr, 70, 180, 940, 690, '#140C18')
    text(cr, 'EUR/CHF · 15/1/2015', 540, 275, 50, '#FFD97A')
    line(cr, [(120, 420), (960, 420)], '#FFD97A', 5, .8); text(cr, 'mức sàn 1,20', 290, 395, 34, '#FFE9A8')
    pts = [(130, 408), (220, 414), (310, 406), (400, 415), (500, 409), (560, 412), (590, 760), (650, 620), (720, 660), (820, 630), (940, 645)]
    line(cr, pts, '#FF5A4A', 12)
    text(cr, 'bỏ sàn: franc vọt lên', 760, 560, 34, '#FFFFFF')
    text(cr, 'Ngân hàng Quốc gia Thụy Sĩ', 540, 830, 34, '#C8B8E0')
    cr = LY.begin('props'); desk(cr, '#3A1E28')
    front(LY, 281, '#5A2438', '#7A3450', (1, .75, .7))
    return LY


def tokyo():
    LY = Layers(); room(LY, '#3A2438', '#6A3A52', (1, .75, .6), '#8A6A60', '#523C38', 120, 420)
    cr = LY.begin('mid')
    fuji(cr, 70, 180, 940, 520)
    for k, (lab, col) in enumerate((('XUẤT KHẨU, DU LỊCH LỢI', '#2F8F5A'), ('NHẬP KHẨU ĐẮT, GIÁ TĂNG', '#B8432F'))):
        y = 730+k*100; rrect(cr, 170, y, 740, 84, 20); fs(cr, H(col), 7); text(cr, lab, 540, y+56, 40, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#5A2E28')
    rrect(cr, 830, 1250, 170, 110, 40); fs(cr, H('#D8382A'), 7); text(cr, '¥', 915, 1330, 66, '#FFF4D0')
    front(LY, 283, '#A04A68', '#C06884', (1, .85, .85))
    return LY


def race():
    LY = Layers(); room(LY, '#3A3428', '#5A5040', (1, .9, .65), '#7A6C58', '#484034', 115, 420)
    cr = LY.begin('mid')
    text(cr, 'THẬP NIÊN 1930', 540, 245, 60, '#FFD97A')
    text(cr, 'đua nhau phá giá', 540, 310, 38, '#FFF0D0')
    for k, sym in enumerate(('£', '$', '¥', '₣')):
        x = 100+k*230; h = 420-k*30
        rrect(cr, x, 370, 180, h, 18); fs(cr, H(['#6A7A5A', '#7A6248', '#8A4A40', '#4A5A78'][k]), 7)
        disc(cr, x+90, 450, 60, '#14202A', sym); arrow(cr, x+90, 370+h-130, False, '#FF8A70')
    text(cr, 'ai cũng hạ giá → không ai thắng', 540, 870, 40, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#4A3824')
    front(LY, 293, '#6A5A30', '#8A7A40')
    return LY


def vnflow():
    LY = Layers(); room(LY, '#1E4050', '#32687A', (1, .92, .65), '#A88A62', '#705840', 125, 420)
    cr = LY.begin('mid')
    text(cr, 'VIỆT NAM: HAI CHIỀU', 540, 245, 56, '#FFD97A')
    for k, (lab, sub, col, right) in enumerate((('XUẤT KHẨU', 'hàng đi', '#2F8F5A', True), ('NHẬP NGUYÊN LIỆU', 'máy móc về', '#B8702A', False))):
        y = 340+k*250
        p = [(130, y), (860, y), (950, y+95), (860, y+190), (130, y+190)] if right else [(950, y), (220, y), (130, y+95), (220, y+190), (950, y+190)]
        poly(cr, p, H(col), 8)
        text(cr, lab, 540, y+95, 54, '#FFFFFF'); text(cr, sub, 540, y+155, 36, '#FFF0D0')
    cr = LY.begin('props'); desk(cr, '#2A4A50')
    for k, col in enumerate(('#C8302A', '#2F6AB8', '#E8A82A')):
        rrect(cr, 40+k*88, 1270, 80, 90, 8); fs(cr, H(col), 6)
        for j in range(1, 3): line(cr, [(40+k*88+j*27, 1282), (40+k*88+j*27, 1348)], '#202830', 4, .5)
    front(LY, 307, '#24685A', '#2F8A74', (.9, 1, .9))
    return LY


def roles():
    LY = Layers(); room(LY, '#2A2444', '#443A6C', (1, .9, .7), '#7A6A68', '#46393A', 120, 420)
    cr = LY.begin('mid')
    text(cr, 'BẠN LÀ AI?', 540, 245, 66, '#FFD97A')
    for k, (lab, col) in enumerate((('NHÀ XUẤT KHẨU', '#2F8F6A'), ('NHÀ NHẬP KHẨU', '#3A62B8'), ('DU HỌC SINH', '#B8582C'), ('NGƯỜI GỬI TIẾT KIỆM', '#7A4AA0'), ('NGƯỜI NỢ NGOẠI TỆ', '#8A3A34'), ('LÀM DU LỊCH', '#2F6A88'))):
        x = 80+(k % 2)*470; y = 320+(k//2)*190
        rrect(cr, x, y, 450, 160, 24); fs(cr, H(col), 7); text(cr, lab, x+225, y+95, 34, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#3A2A40')
    front(LY, 311, '#4A2A5A', '#66407A')
    return LY


def recap():
    LY = Layers(); room(LY, '#243848', '#3C5C6E', (1, .92, .7), '#8A8070', '#564E44', 125, 400)
    cr = LY.begin('mid')
    text(cr, 'KHÔNG ĐỒNG TIỀN NÀO', 540, 245, 52, '#FFD97A'); text(cr, '"TỐT HƠN" TUYỆT ĐỐI', 540, 315, 52, '#FFD97A')
    line(cr, [(540, 440), (540, 820)], '#D8C8A0', 24); poly(cr, [(440, 850), (640, 850), (540, 780)], H('#D8C8A0'), 7)
    line(cr, [(220, 470), (860, 470)], '#D8C8A0', 18); ell(cr, 540, 460, 34, 34); fs(cr, H('#FFD97A'), 7)
    for x, sym, col, lab in ((220, '¥', '#D8382A', 'yên'), (860, '₣', '#2F6AB8', 'franc')):
        for dx in (-90, 90): line(cr, [(x, 470), (x+dx, 660)], '#D8C8A0', 5)
        rrect(cr, x-130, 660, 260, 44, 20); fs(cr, H('#B8A878'), 7); disc(cr, x, 600, 62, col, sym); text(cr, lab, x, 760, 38, '#FFFFFF')
    cr = LY.begin('props'); desk(cr, '#2A3848')
    front(LY, 313, '#24456A', '#2F5C86')
    return LY


if __name__ == '__main__':
    kw = dict(exposure=.98, shadow_tint=(.05, .02, .06), hi_tint=(1.05, 1.0, .93), sat=1.12, bloom=.2, thr=.84, vig=.45, grain=.014)
    for fn in (call, meaning, zurich, snb, tokyo, race, vnflow, roles, recap):
        if len(sys.argv) == 1 or fn.__name__ in sys.argv[1:]:
            fn().finish(fn.__name__, **kw); print(fn.__name__, flush=True)
