"""ep34 beats 70-145."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from lib import *
from ep34 import (F, MAI, SEW1, SEW2, obj, mai, ex, S, head, lab, red, panel, usd, vnd, sewing, jacket, container, roll, workshop, dxy_line, warn)

def port(s):
    cr = s.cr; s.cam(1.0, 1.08); stage(s, 'stage'); sea(cr, s.t, 930, amp=16); return cr

def oil(cr, x, y, w):
    box(cr, x-w/2, y-w*1.2, w, w*1.2, '#3A3E52', 26, 8)
    for k in (.3, .8): line(cr, [(x-w/2, y-w*1.2*k), (x+w/2, y-w*1.2*k)], '#8A90A8', 10)
    ell(cr, x, y-w*.65, w*.14, w*.19, '#FFCE3C', 4)

# ---------------------------------------------------------------- imports and prices (70-82)
@shot(70, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); goldshop(s, sign='CHỢ'); cr = s.cr
    act(s, OLDMAN, 790, F-60, 135, 'worry', 'cheek', yaw=-25)
    mai(s, 290, F-60, 145, 'worry', 'think', yaw=25)
    glass_counter(cr, 1270)
    head(s, 'kênh 2: GIÁ CẢ', .1, 480, 60, '#C8202C')

@shot(71, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = port(s)
    for k, (fn, t_, a) in enumerate(((lambda c, x: roll(c, x, 750, 250), 'nguyên liệu', .2), (lambda c, x: sewing(c, x, 760, 1.0, s.t), 'máy móc', .45), (lambda c, x: oil(c, x, 850, 180), 'năng lượng', .7))):
        x = 210+k*330; obj(s, lambda c, x=x, fn=fn, a=a: scaled(c, x, 750, s.at(a), lambda c2: fn(c2, x))); lab(s, x, 920, t_, a, 36)
    head(s, 'Việt Nam NHẬP rất nhiều', .02, 320, 54)
    ex(s, R=88, fy=F+150, pose='present')

@shot(72, sfx='coins@.4')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (oil(c, 320, 900, 260), ring(c, 700, 640, 90), basket(c, 790, 880, 280, 6)))
    for x, y in ((320, 480), (700, 470), (860, 700)): usd(s, x, y, 70, .3)
    head(s, 'thế giới định giá bằng ĐÔ LA', .1, 300, 48)
    ex(s, R=90, fy=F+145, pose='point_up')

@shot(73, sfx='rise@.4')
def _(s):
    cr = S(s, 'green')
    d = math.sin(s.t*1.4)*.06+.28*s.ramp(.2, .6)
    obj(s, lambda c: scale(c, -d, lambda c2, x, y: coin(c2, x, y-50, 80, '$'), lambda c2, x, y: oil(c2, x, y, 110), 540, 480, 290))
    head(s, 'quy luật: đô yếu → giá hàng hóa hay TĂNG', .15, 290, 38, '#C8202C')
    ex(s, R=90, fy=F+150, pose='point_up')

@shot(74, sfx='pop@.2 pop@.45 coins@.65')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: oil(c, 540, 830, 220))
    for k, (who, x, sym) in enumerate(((MAN, 180, '€'), (WOMAN, 900, '¥'), (BOSS, 540, 'CN¥'))):
        if k < 2:
            act(s, who, x, 1190, 92, 'happy', 'point_r' if x < 500 else 'point_l', seed=k)
        obj(s, lambda c, x=x, sym=sym, k=k: coin(c, x, 680 if k < 2 else 420, 72, sym, '#C8D8F0'), .2)
    arrow(cr, (760, 820), (760, 460), '#FF6A5A', 30, s.ramp(.6, .9))
    head(s, 'thấy "rẻ" → mua nhiều → giá lên', .1, 290, 40)
    ex(s, R=85, fy=F+150, pose='present')

@shot(75, sfx='rise@.15 ding@.65')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: (line_chart(c, 90, 420, 900, 470, [2.6, 2.8, 3.1, 3.3, 3.3, 3.4, 3.4, 3.8, 4, 4.1, 4.3], s.ramp(.05, .7), '#FFCE3C', panel=True), gold_bar(c, 250, 520, 200, '')))
    head(s, 'năm 2025: VÀNG (vẽ minh họa)', .02, 320, 42)
    red(s, '+≈60–70% · tốt nhất từ 1979', .6, 970, 46)
    mai(s, 540, F+120, 108, 'wow', 'point_up', look=(0, -1))

@shot(76, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    obj(s, lambda c: basket(c, 540, 820, 340, 7))
    head(s, 'người tiêu dùng Việt: phụ thuộc HAI thứ', .2, 340, 40)
    mai(s, 540, F+80, 135, 'think', 'hold')

@shot(77, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 640, 420, 380, 'giá hàng hóa', 'bằng $', 90, .1)
    text(cr, '×', 540, 690, 130, '#FFD97A')
    panel(s, 790, 640, 420, 380, 'tỷ giá', 'USD/VND', 76, .45)
    red(s, 'cùng một lúc', .7, 950)
    ex(s, pose='present')

@shot(78, sfx='rise@.4')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (line(c, [(560, 600), (980, 600)], '#FFD97A', 14, 1, [26, 18]), bar(c, 300, 920, 260, 260+220*s.ramp(.3, .7), '#E8502A', 'giá bằng $')))
    text(cr, 'tỷ giá đứng yên', 770, 560, 40, '#FFFFFF'); vnd(s, 700, 700, 60); usd(s, 850, 700, 60)
    head(s, 'đô yếu → hàng nhập đắt lên (bằng $)', .1, 290, 40)
    mai(s, 750, F+100, 118, 'worry', 'think')

@shot(79, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine')
    h = 480
    obj(s, lambda c: (bar(c, 300, 920, 260, h, '#E8502A', 'giá bằng $'), bar(c, 780, 920, 260, h*s.ramp(.1, .55), '#C8503A', 'giá bằng đồng')))
    head(s, 'và cũng đắt lên bằng ĐỒNG', .4, 290, 46, '#C8202C')
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(80, sfx='fall@.3')
def _(s):
    cr = S(s, 'green')
    d = s.ramp(.25, .7)
    obj(s, lambda c: (coin(c, 300, mix(760, 520, d), 130, '$'), bar(c, 760, 940, 270, 480-190*d, '#3F8A5A', 'hàng hóa (bằng $)')))
    head(s, 'đô mạnh (2026) → hàng hóa hay rẻ đi', .1, 300, 40)
    mai(s, 300, F+100, 118, 'happy', 'point_up')

@shot(81, sfx='pop@.25 pop@.45 pop@.65')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: (scaled(c, 220, 800, s.at(.2), lambda c2: oil(c2, 220, 860, 170)),
                      scaled(c, 540, 750, s.at(.4), lambda c2: (box(c2, 420, 660, 240, 180, '#8A2A30', 16, 8), text(c2, 'THUẾ', 540, 770, 56, '#FFFFFF'))),
                      scaled(c, 870, 750, s.at(.6), lambda c2: boat(c2, 870, 800, 260))))
    for x, t_, a in ((220, 'giá dầu', .25), (540, 'thuế quan', .45), (870, 'vận chuyển', .65)): lab(s, x, 930, t_, a, 34)
    for x in (220, 540, 870): arrow(cr, (x, 560), (x, 420), '#FF6A5A', 22, s.ramp(.5, .8))
    head(s, 'vẫn có nguyên nhân làm giá TĂNG', .05, 290, 42)
    ex(s, R=85, fy=F+150, pose='shrug')

@shot(82)
def _(s):
    cr = S(s, 'stage')
    items = ('đô la', 'giá dầu', 'thuế quan', 'vận chuyển', 'nhu cầu')
    for i, t_ in enumerate(items):
        a = i*math.tau/5-math.pi/2+s.t*.15
        lab(s, 540+math.cos(a)*330, 660+math.sin(a)*240, t_, .05+i*.08, 36, '#C8202C' if i == 0 else '#1C2438')
    obj(s, lambda c: basket(c, 540, 690, 240, 5))
    head(s, 'đô la chỉ là MỘT trong nhiều yếu tố', .5, 290, 40)
    ex(s, R=85, fy=F+150, pose='explain')

# ---------------------------------------------------------------- dollar debt (83-96)
@shot(83, sfx='click@.3')
def _(s):
    s.cam(1.0, 1.1); workshop(s, False); cr = s.cr
    obj(s, lambda c: sewing(c, 760, 900, 1.5, s.t))
    mai(s, 280, F, 155, 'think', 'point_r', yaw=20, walk=(-160, 0, .35))
    head(s, 'kênh 3: NỢ BẰNG ĐÔ LA', .1, 420, 54, '#C8202C')

@shot(84, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG'); cr = s.cr
    mai(s, 260, F, 145, 'calm', 'give', yaw=30)
    act(s, CLERK, 820, F, 145, 'calm', 'take', yaw=-30, seed=1)
    for k in range(3):
        v = (s.u*1.3+k/3) % 1; obj(s, lambda c, v=v: note(c, mix(380, 700, v), 960-math.sin(v*math.pi)*130, 150, '#7FBF8A', '$'), .2)
    head(s, 'vay đô la → trả bằng đô la', .1, 600, 46)

@shot(85, sfx='pop@.2 coins@.5')
def _(s):
    cr = S(s, 'green')
    vnd(s, 220, 620, 110); usd(s, 860, 620, 110, .45)
    obj(s, lambda c: (box(c, 420, 560, 240, 130, '#1C2438', 20, 8), text(c, 'ĐỔI', 540, 650, 60, '#FFD97A')))
    arrow(cr, (340, 620), (410, 620), '#FFD97A', 18, s.ramp(.2, .4)); arrow(cr, (670, 620), (740, 620), '#FFD97A', 18, s.ramp(.4, .6))
    head(s, 'thu bằng đồng → phải đổi để trả', .1, 320, 44)
    mai(s, 540, F+90, 130, 'think', 'give')

@shot(86, sfx='thump@.6')
def _(s):
    cr = S(s, 'wine')
    lab(s, 290, 520, 'đô so với euro', .1, 40); usd(s, 200, 720, 80); obj(s, lambda c: coin(c, 390, 720, 80, '€', '#C8D8F0'))
    cross_mark(cr, 295, 720, 130, s.at(.4))
    lab(s, 790, 520, 'đô so với ĐỒNG', .55, 40, '#C8202C'); usd(s, 700, 720, 80, .55); vnd(s, 890, 720, 80, .6)
    check_mark(cr, 795, 900, 70, s.at(.75))
    head(s, 'điều quan trọng với chị Mai', .02, 290, 46)
    mai(s, 540, F+120, 108, 'serious', 'explain')

@shot(87, sfx='rise@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    a = s.ramp(.25, .7)
    obj(s, lambda c: (bar(c, 320, 960, 260, 440, '#8A90A8', 'đầu năm', '100'), box(c, 630, 960-440, 260, 440, '#8A90A8', 14, 6), box(c, 630, 960-440-28*a, 260, max(2, 28*a), '#E8502A', 6, 5)))
    text(cr, f'{100+2*a:.0f}', 760, 450, 56, '#FFFFFF'); text(cr, 'cuối năm', 760, 1014, 34, '#E8EEFF')
    head(s, 'tỷ giá +2% → nợ (bằng đồng) +2%', .1, 290, 40, '#C8202C')
    mai(s, 540, F+130, 100, 'think', 'think')

@shot(88)
def _(s):
    cr = S(s, 'green')
    panel(s, 540, 640, 460, 340, 'gánh thêm', '+2%', 160, .05)
    head(s, 'con số không lớn', .2, 340, 54, '#1C7A44')
    mai(s, 540, F+90, 130, 'happy', 'shrug')

@shot(89, sfx='rise@.25 thump@.7')
def _(s):
    cr = S(s, 'night', rgb=(1, .4, .35))
    a = s.ramp(.15, .7)
    obj(s, lambda c: (box(c, 540-110-90*a, 960-260-240*a, 220+180*a, 260+240*a, '#54506A', 20, 9), text(c, 'NỢ', 540, 960-90-120*a, 80+60*a, '#FFFFFF')))
    head(s, 'đồng tiền mất giá 20–30%', .05, 280, 50, '#C8202C')
    act(s, BOSS, 170, F+100, 110, 'shock', 'cheek')
    ex(s, 920, F+120, 95, 'serious', 'point_l')

@shot(90, sfx='ding@.35')
def _(s):
    cr = S(s, 'stage')
    sea(cr, s.t, 900, amp=14)
    obj(s, lambda c: (box(c, 440, 620, 200, 400, '#8A90A8', 14, 9), vnd_coin(c)))
    head(s, 'vì sao giữ tỷ giá ỔN ĐỊNH', .1, 320, 50)
    act(s, OFFICIAL, 180, F+100, 115, 'calm', 'point_r')

def vnd_coin(c): coin(c, 540, 520, 110, '₫', '#F4A23C')

@shot(91, sfx='thump@.5')
def _(s):
    cr = S(s, 'plum')
    a = s.ramp(.05, .4)
    obj(s, lambda c: (ell(c, 540, 700, 190+math.sin(s.t*9)*16*(1-a), 190+math.sin(s.t*9)*16*(1-a), '#8A90A8', 9), text(c, 'NỢ $', 540, 735, 84, '#FFFFFF')))
    obj(s, lambda c: lock(c, 540, 940, 150))
    head(s, 'nợ ngoại tệ không phình lên bất ngờ', .35, 320, 40)
    mai(s, 190, F+130, 105, 'happy', 'heart')

@shot(92, sfx='pop@.5')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    obj(s, lambda c: scaled(c, 780, 640, s.at(.45), lambda c2: icon_shield(c2, 780, 640, 250)))
    act(s, CLERK, 780, F, 135, 'glad', 'point_up', yaw=-25, say=True)
    mai(s, 270, F, 145, 'think', 'think', yaw=25)
    head(s, 'cân nhắc bảo hiểm tỷ giá', .2, 340, 46)

@shot(93)
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: doc(c, 540, 660, 440, 'GHI CHÚ', ('một cách nghĩ', 'về rủi ro')))
    red(s, 'không phải lời khuyên tài chính', .1, 1010, 42)
    ex(s, R=85, fy=F+150, pose='stop', face='serious')

@shot(94, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    obj(s, lambda c: doc(c, 540, 750, 470, 'BÁO CÁO NỢ CÔNG', ('có nợ bằng ngoại tệ', 'xem cơ cấu dư nợ')))
    act(s, OFFICIAL, 880, F+100, 118, 'calm', 'point_l', yaw=-25)

@shot(95, sfx='ding@.55')
def _(s):
    cr = S(s, 'green')
    cx, cy = 540, 680; f = .75*s.ramp(.1, .6)
    obj(s, lambda c: ell(c, cx, cy, 270, 270, '#8A90A8', 9))
    cr.new_sub_path(); cr.move_to(cx, cy); cr.arc(cx, cy, 270, -math.pi/2, -math.pi/2+math.tau*f); cr.close_path(); col(cr, '#F4A23C'); cr.fill_preserve(); col(cr, INK); cr.set_line_width(8); cr.stroke()
    head(s, 'khoảng 3/4 dư nợ: vay TRONG NƯỚC', .15, 300, 42)
    red(s, 'chủ yếu trái phiếu bằng đồng', .55, 1020, 42)
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(96, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: icon_shield(c, 540, 660, 380, '#3F8A5A'))
    head(s, 'rủi ro tỷ giá với nợ công nhỏ hơn', .1, 320, 42)
    ex(s, face='glad', pose='present')

# ---------------------------------------------------------------- reserves and capital (97-111)
def box_reserve(s, lv):
    obj(s, lambda c: well(c, 540, 990, 440, lv, s.t))

@shot(97, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'plum'); cr = s.cr
    obj(s, lambda c: safe(c, 540, 930, 430, s.ramp(.4, .6)))
    head(s, 'kênh 4: DỰ TRỮ NGOẠI HỐI', .1, 320, 50, '#C8202C')
    ex(s, R=92, fy=F+145, pose='point_up')

@shot(98, sfx='rise@.2')
def _(s):
    cr = S(s, 'wine')
    usd(s, 290, mix(780, 500, s.ramp(.1, .5)), 120); vnd(s, 790, mix(560, 830, s.ramp(.2, .65)), 120)
    head(s, 'đô mạnh → đồng chịu áp lực', .1, 300, 50)
    mai(s, 540, F+100, 118, 'worry', 'cheek')

@shot(99, sfx='coins@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 260, F-20, 140, 'serious', 'give', yaw=30)
    obj(s, lambda c: safe(c, 140, 700, 200, 1))
    for k in range(3):
        v = (s.u*1.5+k/3) % 1; obj(s, lambda c, v=v: note(c, mix(400, 900, v), 960-math.sin(v*math.pi)*150, 160, '#7FBF8A', '$', v-.5), .2)
    obj(s, lambda c: (box(c, 820, 930, 190, 120, '#1C2438', 16, 7), text(c, 'THỊ TRƯỜNG', 915, 1000, 30, '#FFFFFF', maxw=170)))
    head(s, 'bán đô từ dự trữ để giữ tỷ giá', .2, 270, 42)

@shot(100, sfx='ding@.5')
def _(s):
    cr = S(s, 'green')
    box_reserve(s, .92)
    head(s, 'đỉnh: tháng 1/2022', .05, 270, 44)
    tag(cr, 540, 430, 'hơn 111,8 tỷ đô la', '#C8202C', 56, k=s.at(.4))
    ex(s, 130, F+140, 92, 'glad', 'point_r')

@shot(101, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'wine')
    box_reserve(s, .92-.28*s.ramp(.15, .65))
    head(s, 'giữa tháng 6/2026', .05, 270, 44)
    tag(cr, 540, 430, 'còn ≈87,6 tỷ đô la', '#C8202C', 56, k=s.at(.5))
    mai(s, 130, F+140, 92, 'wow', 'point_r')

@shot(102, sfx='click@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F+40, 150, 'serious', 'explain', say=True)
    desk(cr, 1330)
    tag(cr, 540, 600, 'một phần do dùng để can thiệp', '#1C2438', 46, k=s.at(.25))
    tag(cr, 540, 730, 'ổn định thị trường ngoại hối', '#C8202C', 42, k=s.at(.55))

@shot(103, sfx='thump@.3')
def _(s):
    cr = S(s, 'stage')
    y = mix(350, 640, s.ramp(.1, .4)); sq = s.ramp(.35, .5)
    obj(s, lambda c: (box(c, 190, 820+sq*50, 700, 190-sq*50, '#6A8AC8', 80, 9), text(c, 'DỰ TRỮ', 540, 940+sq*22, 56, '#FFFFFF')))
    obj(s, lambda c: coin(c, 540, y+80, 120, '₫', '#F4A23C'))
    head(s, 'dự trữ là TẤM ĐỆM', .4, 300, 56, '#C8202C')
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(104, sfx='ding@.5')
def _(s):
    cr = S(s, 'night')
    for k in (-1, 1): arrow(cr, (540+k*420, 640), (540+k*200, 640), '#FF6A5A', 30, .5+.5*abs(math.sin(s.t*3)))
    obj(s, lambda c: (coin(c, 540, 620, 150, '₫', '#F4A23C'), box(c, 340, 800, 400, 130, '#6A8AC8', 60, 9)))
    head(s, 'giúp đồng tiền đứng vững', .1, 320, 50)
    mai(s, 540, F+110, 112, 'happy', 'present')

@shot(105, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'wine')
    used = int(s.u*3.6)
    for k in range(4):
        y = 900-k*110; gone = k >= 4-used
        if not gone: obj(s, lambda c, y=y: box(c, 260, y, 560, 100, '#6A8AC8', 46, 8), .2)
        else: line(cr, [(270, y+50), (810, y+50)], '#FFFFFF', 4, .35, [16, 14])
    head(s, 'không vô hạn: mỗi lần dùng là mỏng đi', .1, 320, 40, '#C8202C')
    ex(s, R=85, fy=F+150, pose='shrug', face='worry')

@shot(106, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    sea(cr, s.t, 800, amp=26)
    for k in range(5):
        v = (s.t*.18+k/5) % 1; obj(s, lambda c, v=v: coin(c, mix(-80, 1160, v), 700+math.sin(v*14)*30, 50, '$'), .2)
    head(s, 'ngoài ra còn DÒNG VỐN', .1, 340, 56, '#C8202C')
    ex(s, R=92, fy=F+145, pose='point_up')

def flows(s, out):
    cr = s.cr
    obj(s, lambda c: (card(c, 210, 640, 320, 300, '#1C2438'), card(c, 870, 640, 320, 300, '#1C2438')))
    text(cr, 'MỸ', 210, 670, 90, '#FFD97A'); text(cr, 'thị trường', 870, 620, 46, '#8FE8B0'); text(cr, 'mới nổi', 870, 700, 46, '#8FE8B0')
    for k in range(5):
        v = (s.u*1.4+k/5) % 1
        if out: v = 1-v
        obj(s, lambda c, v=v: coin(c, mix(370, 710, v), 640-math.sin(v*math.pi)*(150 if not out else -150), 42, '$'), .2)

@shot(107, sfx='coins@.2')
def _(s):
    cr = S(s, 'green')
    flows(s, False)
    head(s, 'đô yếu, lãi Mỹ thấp → vốn chảy RA', .05, 320, 40)
    lab(s, 870, 870, 'có Việt Nam', .6, 36, '#1C7A44')
    mai(s, 540, F+110, 112, 'happy', 'present')

@shot(108, sfx='coins@.2 thump@.6')
def _(s):
    cr = S(s, 'wine')
    flows(s, True)
    head(s, 'đô mạnh, lãi Mỹ cao → vốn chảy VỀ', .05, 320, 40, '#C8202C')
    mai(s, 540, F+110, 112, 'worry', 'think')

@shot(109, sfx='pop@.3 pop@.5')
def _(s):
    cr = S(s, 'past')
    for k, y_ in enumerate(('2013', '2022', '2026')):
        obj(s, lambda c, k=k, y_=y_: scaled(c, 220+k*320, 640, s.at(.1+k*.25), lambda c2: calendar(c2, 220+k*320, 640, 270, 'NĂM', y_)))
    head(s, 'lặp lại nhiều lần trong lịch sử', .05, 380, 44)
    ex(s, face='flat', pose='present')

@shot(110, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    act(s, OLDMAN, 270, F, 145, 'happy', 'hold', prop=lambda c: note(c, 270, chest(F, 145)+90, 190, '#7FBF8A', '$'))
    act(s, SEW1, 800, F, 145, 'happy', 'wave', walk=(1300, 0, .45), seed=1)
    for x in (110, 970):
        obj(s, lambda c, x=x: (line(c, [(x, 420), (x, 620)], '#6A4328', 14), ell(c, x, 420, 55, 55, '#F48AB0', 6)))
    head(s, 'KIỀU HỐI: tăng mạnh mùa Tết', .2, 340, 50, '#C8202C')

@shot(111, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    obj(s, lambda c: (calendar(c, 790, 700, 300, 'SẮP', 'TẾT'), line_chart(c, 120, 560, 440, 290, [3.2, 3.5, 3.8, 3.7, 3.3, 2.9], s.ramp(.2, .8), '#8FE8B0', lo=2, hi=4)))
    lab(s, 340, 920, 'kỳ vọng: tỷ giá hạ nhiệt', .5, 34)
    act(s, CLERK, 540, F+130, 108, 'glad', 'point_up', say=True)

# ---------------------------------------------------------------- who wins (112-124)
def who_scene(s, title_, who, face, pose, verdict, vc='#C8202C', prop=None, kind='stage'):
    cr = S(s, kind)
    head(s, title_, .02, 280, 46)
    if prop: obj(s, prop)
    act(s, who, 540, F+60, 135, face, pose)
    tag(cr, 540, 880, verdict, vc, 40, k=s.at(.4))
    return cr

@shot(112, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'đô mất giá mạnh: nhìn từng NHÓM', .1, 320, 44, '#C8202C')
    for i, who in enumerate((MAI, BOSS, MAN, OLDMAN, OFFICIAL)):
        act(s, who, 140+i*200, 1060, 68, 'think' if i % 2 else 'calm', 'hang', seed=i, say=False)
    qmark(cr, 540, 620, 200, s.at(.4))
    ex(s, R=85, fy=F+150, pose='point_up')

@shot(113)
def _(s):
    cr = S(s, 'stage')
    head(s, 'nhóm 1: doanh nghiệp XUẤT KHẨU', .05, 290, 44, '#C8202C')
    obj(s, lambda c: (container(c, 540, 700, 480, '#C8503A', 'XUẤT KHẨU'),))
    mai(s, 540, F+40, 150, 'calm', 'present')

@shot(114, sfx='ding@.45')
def _(s):
    cr = who_scene(s, 'xuất khẩu', MAI, 'happy', 'cheer', 'thường KHÔNG kém cạnh tranh hơn', '#1C7A44', lambda c: jacket(c, 540, 580, 230))
    check_mark(cr, 800, 580, 60, s.at(.5))

@shot(115, sfx='thump@.3')
def _(s):
    who_scene(s, 'nhưng...', MAI, 'worry', 'think', 'rủi ro chính sách thương mại vẫn còn', prop=lambda c: warn(c, 540, 580, 220), kind='wine')

@shot(116, sfx='rise@.4')
def _(s):
    cr = who_scene(s, 'doanh nghiệp NHẬP KHẨU', BOSS, 'worry', 'cheek', 'chi phí đầu vào có thể tăng', prop=lambda c: (container(c, 400, 680, 330, '#2F6AA8', 'NHẬP'), oil(c, 740, 690, 120)), kind='wine')
    arrow(cr, (890, 700), (890, 440), '#FF6A5A', 30, s.ramp(.3, .7))

@shot(117, sfx='click@.4')
def _(s):

    cr = S(s, 'green'); head(s, 'người NỢ đô la', .02, 270, 46)
    obj(s, lambda c: (bar(c, 540, 860, 260, 360, '#8A90A8', 'khoản nợ (bằng đồng)'),))
    line(cr, [(280, 500), (800, 500)], '#FFD97A', 8, 1, [20, 14])
    tag(cr, 540, 1010, 'đồng ổn định → gần như không đổi', '#2F6AA8', 36, k=s.at(.35))
    mai(s, 180, F+130, 105, 'calm', 'shrug')

@shot(118, sfx='fall@.35 ding@.7')
def _(s):
    cr = S(s, 'green')
    d = s.ramp(.3, .7)
    obj(s, lambda c: bar(c, 540, 920, 280, 420-110*d, '#3F8A5A', 'khoản nợ (bằng đồng)'))
    arrow(cr, (800, 520), (800, 720), '#8FE8B0', 30, d)
    head(s, 'đồng MẠNH LÊN so với đô → được lợi', .15, 300, 40, '#1C7A44')
    mai(s, 190, F+130, 105, 'happy', 'cheer')

@shot(119, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    act(s, OLDMAN, 540, F, 165, 'calm', 'hold', prop=lambda c: [note(c, 540, chest(F, 165)+100-i*22, 240, '#7FBF8A', '$') for i in range(3)])
    head(s, 'người GIỮ hoặc GỬI đô la', .1, 380, 52, '#C8202C')

@shot(120, sfx='pop@.2 fall@.6')
def _(s):
    cr = S(s, 'stage')
    panel(s, 290, 620, 420, 380, 'tính bằng đồng', '≈ như cũ', 80, .1)
    panel(s, 790, 620, 420, 380, 'sức mua nước ngoài', '↓ giảm', 90, .55, '#FF8A6A')
    head(s, 'giữ đô khi đô yếu', .02, 320, 50)
    act(s, OLDMAN, 540, F+90, 125, 'think', 'think')

@shot(121, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.1); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F-20, 160, 'happy', 'present')
    head(s, 'đô yếu: thường dễ thở hơn', .3, 600, 48, '#1C7A44')

@shot(122, sfx='coins@.4')
def _(s):
    cr = S(s, 'green')
    box_reserve(s, .45+.35*s.ramp(.3, .9))
    for k in range(4):
        v = (s.u*1.4+k/4) % 1; obj(s, lambda c, v=v: coin(c, 540+math.sin(k)*60, mix(330, 560, v), 40, '$'), .15)
    head(s, 'áp lực tỷ giá nhẹ → bổ sung dự trữ', .1, 270, 40)
    act(s, OFFICIAL, 130, F+140, 92, 'happy', 'point_r')

@shot(123)
def _(s):
    cr = S(s, 'plum')
    for i, (x, y) in enumerate(((250, 520), (790, 500), (540, 700), (280, 880), (800, 870))):
        for x2, y2 in ((540, 700),):
            line(cr, [(x, y), (x2, y2)], '#FFD97A', 8, .7, [18, 14])
        obj(s, lambda c, x=x, y=y, i=i: coin(c, x, y+math.sin(s.t*2+i)*14, 76, ('$', '₫', '%', '€', '¥')[i]), .2)
    head(s, 'không riêng lẻ, không phải công thức', .1, 320, 40, '#C8202C')
    ex(s, R=85, fy=F+150, pose='shrug')

@shot(124, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 540, F, 155, 'serious', 'point_up')
    desk(cr, 1330)
    tag(cr, 540, 640, 'kết quả còn tùy cách ĐIỀU HÀNH', '#C8202C', 44, k=s.at(.4))

# ---------------------------------------------------------------- back to chị Mai (125-141)
@shot(125, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); workshop(s)
    mai(s, 540, F+40, 165, 'glad', 'wave', walk=(1250, 0, .45))
    head(s, 'trở lại xưởng may Bình Dương', .15, 390, 46)

@shot(126, sfx='click@.5')
def _(s):
    s.cam(1.0, 1.08); workshop(s, False, night=True); cr = s.cr
    obj(s, lambda c: (ell(c, 750, 620, 170, 170, '#6A4AA8', 9), box(c, 640, 780, 220, 60, '#3A2A24', 14, 8), ell(c, 700, 560, 40, 28, '#C8B0E8', 0)))
    cross_mark(cr, 750, 620, 150, s.at(.45))
    mai(s, 300, F, 155, 'happy', 'stop', yaw=15)
    head(s, 'không cần đoán đô lên hay xuống', .1, 340, 42)

@shot(127, sfx='scratch@.2')
def _(s):
    s.cam(1.0, 1.15, 540, 900); office(s); cr = s.cr
    obj(s, lambda c: doc(c, 540, 760, 400, 'SỔ CỦA CHỊ MAI', ('doanh thu', 'chi phí', 'nợ')))
    mai(s, 870, F+100, 118, 'think', 'point_l', yaw=-25)
    head(s, 'nhìn vào con số của CHÍNH MÌNH', .2, 340, 42, '#C8202C')

@shot(128, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'green')
    head(s, '1 · thu bằng gì? chi bằng gì?', .02, 290, 46, '#C8202C')
    obj(s, lambda c: (card(c, 290, 640, 420, 400), card(c, 790, 640, 420, 400)))
    text(cr, 'DOANH THU', 290, 520, 46, '#2A2A48'); text(cr, 'CHI PHÍ', 790, 520, 46, '#2A2A48')
    qmark(cr, 290, 760, 190, s.at(.3), '#C8202C'); qmark(cr, 790, 760, 190, s.at(.6), '#C8202C')
    mai(s, 540, F+120, 108, 'think', 'present')

@shot(129, sfx='coins@.2 rise@.45 fall@.7')
def _(s):
    cr = S(s, 'stage')
    weak = s.u < .65
    obj(s, lambda c: (card(c, 290, 560, 420, 300), card(c, 790, 560, 420, 300)))
    text(cr, 'thu: ĐÔ LA', 290, 480, 44, '#2A2A48'); text(cr, 'chi: ĐỒNG', 790, 480, 44, '#2A2A48')
    usd(s, 290, 610, 80); vnd(s, 790, 610, 80)
    tag(cr, 540, 850, 'đồng yếu đi → hưởng lợi' if weak else 'đồng mạnh lên → chịu thiệt', '#1C7A44' if weak else '#C8202C', 46, k=s.at(.15))
    mai(s, 540, F+100, 118, 'happy' if weak else 'sad', 'cheer' if weak else 'cheek')

@shot(130, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, '2 · nợ ngoại tệ bao nhiêu? đáo hạn khi nào?', .02, 290, 36, '#C8202C')
    panel(s, 290, 640, 420, 380, 'dư nợ', '? $', 140, .2)
    obj(s, lambda c: scaled(c, 790, 640, s.at(.55), lambda c2: calendar(c2, 790, 640, 380, 'ĐÁO HẠN', '?')))
    mai(s, 540, F+120, 108, 'serious', 'think')

@shot(131, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'green')
    head(s, '3 · khách hàng chính ở đâu?', .02, 290, 46, '#C8202C')
    obj(s, lambda c: globe(c, 540, 650, 230, s.t))
    for x, y, t_ in ((230, 520, 'Mỹ?'), (860, 560, 'châu Âu?'), (260, 850, 'nơi khác?')): lab(s, x, y, t_, .2, 40)
    lab(s, 760, 920, 'có nhạy cảm với giá?', .65, 38, '#C8202C')
    mai(s, 540, F+120, 108, 'think', 'point_up')

@shot(132, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    act(s, CLERK, 800, F, 140, 'glad', 'explain', yaw=-25, say=True)
    mai(s, 270, F, 145, 'think', 'think', yaw=25)
    obj(s, lambda c: scaled(c, 540, 760, s.at(.3), lambda c2: icon_shield(c2, 540, 760, 220)))
    head(s, '4 · công cụ phòng ngừa rủi ro tỷ giá', .02, 560, 38, '#C8202C')

@shot(133)
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    act(s, MAN, 540, F+40, 165, 'glad', 'explain', say=True)
    head(s, 'với người bình thường: giản dị hơn', .2, 400, 44)

@shot(134, sfx='click@.5')
def _(s):
    cr = S(s, 'plum')
    k = math.cos(s.t*2.4)
    cr.save(); cr.translate(540, 640); cr.scale(max(.08, abs(k)), 1); obj(s, lambda c: coin(c, 0, 0, 230, '$', '#FFCE3C' if k > 0 else '#C8D8F0')); cr.restore()
    head(s, 'không tốt hay xấu tuyệt đối', .2, 320, 50)
    mai(s, 540, F+100, 118, 'calm', 'shrug')

@shot(135, sfx='pop@.2 pop@.55')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'stage'); cr = s.cr
    usd(s, 540, 500, 120)
    mai(s, 260, F, 150, 'happy', 'cheer' if s.u > .2 else 'hang')
    act(s, BOSS, 820, F, 150, 'sad', 'cheek' if s.u > .55 else 'hang', seed=1)
    lab(s, 260, 700, 'tin tốt', .2, 48, '#1C7A44'); lab(s, 820, 700, 'tin xấu', .55, 48, '#C8202C')

@shot(136, sfx='thump@.55')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 610, 420, 360, 'chỉ số', 'DXY', 110, .05, '#8A90A8')
    panel(s, 790, 610, 420, 360, 'chạm túi tiền bạn', 'USD/VND', 80, .35)
    obj(s, lambda c: scaled(c, 790, 900, s.at(.6), lambda c2: check_mark(c2, 790, 900, 70)))
    mai(s, 420, F+110, 112, 'glad', 'point_r')

@shot(137, sfx='pop@.3')
def _(s):
    cr = S(s, 'night')
    qmark(cr, 540, 760, 420, s.at(.2))
    head(s, 'năm nay còn một NGHỊCH LÝ', .1, 340, 50, '#C8202C')
    ex(s, face='doubt', pose='think')

@shot(138, sfx='thump@.15 rise@.4 pop@.7')
def _(s):
    s.cam(1.0, 1.08); room(s, 'wine'); cr = s.cr
    for x, k in ((200, 1.0), (880, .8)): flame(cr, x, 1000, k*1.6, s.t+x)
    obj(s, lambda c: (oil(c, 540, 850, 220), globe(c, 540, 440, 110, s.t*3)))
    arrow(cr, (740, 820), (740, 540), '#FF6A5A', 30, s.ramp(.25, .55))
    lab(s, 250, 560, 'chiến tranh', .1, 38); lab(s, 860, 700, 'lạm phát lo ngại', .55, 34)
    act(s, OLDMAN, 540+math.sin(s.t*25)*6*s.ramp(.7, .8), F+100, 118, 'worry', 'cheek')

@shot(139, sfx='rise@.3 ding@.75')
def _(s):
    cr = S(s, 'stage', rgb=(1, .8, .45))
    y = mix(880, 500, s.ramp(.25, .7))
    usd(s, 540, y, 170); arrow(cr, (820, 900), (820, 470), '#8FE8B0', 40, s.ramp(.3, .7))
    head(s, 'đô la không yếu đi mà MẠNH LÊN', .15, 290, 42, '#C8202C')
    mai(s, 190, F+110, 108, 'wow', 'shock')

@shot(140, sfx='pop@.2')
def _(s):
    cr = S(s, 'plum')
    usd(s, 540, 650, 190)
    for k, (x, y) in enumerate(((220, 500), (880, 540), (250, 880), (850, 860))): qmark(cr, x, y, 150, s.at(.1+k*.15))
    head(s, 'vì sao thế giới bất ổn, đô lại tăng?', .05, 290, 40)
    ex(s, pose='point_up', face='wow')

@shot(141, sfx='ding@.2')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: tv(c, 540, 620, 760, 'TẬP TIẾP THEO', lambda c2: (coin(c2, 540, 590, 130, '$'), arrow(c2, (760, 700), (760, 480), '#8FE8B0', 30))))
    mai(s, 280, F+80, 130, 'happy', 'wave'); ex(s, 790, F+80, 130, 'happy', 'point_l')

outro(shot, 142, EXPERT, MAI)
