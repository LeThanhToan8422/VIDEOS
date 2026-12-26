"""ep38 beats 73-137."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep38 import BINH, KID, SELLER, binh, grocery, tin, tin_at, USES

# ---------------------------------------------------------------- costs (73-89)
@shot(73, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 640, .1, lambda c: (tin(c, 540, 820, 460, 0, 'dự trữ'),))
    put(s, 820, 500, .4, lambda c: (box(c, 720, 440, 220, 120, '#FFF4DC', 16, 8), text(c, 'GIÁ?', 830, 525, 62, '#C8202C')))
    head(s, 'có tốn kém không? Có', .02, 290, 52, '#C8202C')
    ex(s, pose='point_up', face='serious')

@shot(74, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    head(s, 'chi phí thứ nhất', .02, 270, 40, '#54506A')
    card_txt(s, 540, 620, 760, 240, 'CHI PHÍ CƠ HỘI', .25, '#8A2A30', size=72)
    ex(s, pose='present')

@shot(75, sfx='ding@.4')
def _(s):
    cr = S(s, 'green')
    head(s, 'đầu tư vào tài sản an toàn, dễ bán', .05, 280, 42)
    put(s, 540, 650, .2, lambda c: doc(c, 540, 650, 440, 'TRÁI PHIẾU', ('chính phủ Mỹ',), 'AN TOÀN', s.ramp(.6, .75)))
    ex(s, x=180, R=78, fy=F+175, pose='point_up')

@shot(76, sfx='rise@.25 rise@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'lợi suất thấp hơn nhiều (minh họa)', .02, 270, 40)
    for k, (t, h, c) in enumerate((('trái phiếu Mỹ', 160, '#3A8AD0'), ('lãi đi vay', 400, '#E8502A'), ('đầu tư trong nước', 500, '#3F9A5A'))):
        x = 220+k*320
        put(s, x, 750, 0, lambda c_, x=x, h=h, c=c, t=t, k=k: bar(c_, x, 940, 260, h*s.ramp(.05+k*.25, .4+k*.25), c, t))
    ex(s, R=65, fy=F+200, pose='present')

@shot(77, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); grocery(s); cr = s.cr
    tin_at(s, 780, 960, 320, .05)
    put(s, 300, 900, .5, lambda c: (box(c, 190, 800, 220, 160, '#C8A060', 20, 8), box(c, 250, 690, 200, 130, '#C8A060', 20, 8)))
    binh(s, 540, F+90, 130, 'think', 'think')
    head(s, 'nằm trong hộp thay vì nhập hàng', .2, 420, 42)

@shot(78, sfx='thump@.35')
def _(s):
    cr = S(s, 'stage')
    head(s, 'chi phí thứ hai', .02, 270, 40, '#54506A')
    card_txt(s, 540, 620, 760, 240, 'RỦI RO GIÁ TRỊ', .25, '#8A2A30', size=72)
    ex(s, pose='present', face='serious')

@shot(79, sfx='rise@.4 fall@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'báo cáo bằng đô la', .02, 270, 48)
    v = 3+.35*math.sin(s.t*2.4)
    put(s, 540, 640, .1, lambda c: (box(c, 220, 500, 640, 280, '#141020', 26, 10), text(c, 'TỔNG DỰ TRỮ', 540, 580, 40, '#C8D8F0'), text(c, f'{v*1000:,.0f}'.replace(',', '.')+' tỷ $', 540, 720, 100, '#8FE8B0')))
    lab(s, 540, 900, 'số thay đổi theo tỷ giá và giá tài sản', .5, 38); lab(s, 540, 1000, '(số minh họa)', .55, 30)
    ex(s, R=68, fy=F+200, pose='point_up')

@shot(80, sfx='ding@.45')
def _(s):
    cr = S(s, 'plum')
    card_txt(s, 540, 520, 620, 190, 'không ai mua', .2, '#54506A', size=60)
    card_txt(s, 540, 780, 620, 190, 'không ai bán', .5, '#54506A', size=60)
    head(s, 'mà con số vẫn đổi', .05, 290, 52)
    ex(s, pose='shrug', face='wow')

@shot(81, sfx='rise@.2 fall@.55')
def _(s):
    cr = S(s, 'wine')
    head(s, 'đô la mạnh lên', .02, 280, 50, '#C8202C')
    a = s.ramp(.15, .6)
    put(s, 250, 650, 0, lambda c: coin(c, 250, mix(700, 560, a), 140, '$'))
    put(s, 680, 650, .1, lambda c: coin(c, 640, mix(600, 760, a), 90, '€'))
    put(s, 900, 650, .1, lambda c: coin(c, 890, mix(600, 760, a), 90, '¥'))
    arrow(cr, (250, 920), (250, 800), '#3FBF5A', 30, a)
    lab(s, 760, 920, 'euro, yên quy ra đô: giảm', .55, 38, '#C8202C')
    ex(s, R=70, fy=F+195, pose='present')

@shot(82, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: doc(c, 540, 650, 460, 'BÁO CÁO THÁNG 11', ('Trung Quốc: giảm do', 'tỷ giá và giá tài sản')))
    ex(s, x=180, R=80, fy=F+170, pose='point_up')

@shot(83, sfx='thump@.3')
def _(s):
    cr = S(s, 'green')
    card_txt(s, 540, 600, 700, 230, 'vì bán đi', .05, '#54506A', size=70); cross_mark(cr, 880, 470, 100, s.at(.3))
    lab(s, 540, 850, 'không phải vì nước đó bán ra', .45, 44)
    ex(s, pose='stop')

@shot(84, sfx='coins@.3 coins@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    head(s, 'chi phí thứ ba: mua đô, bơm nội tệ', .05, 270, 40, '#C8202C')
    act(s, OFFICIAL, 540, F, 120, 'calm', 'present')
    for k in range(4):
        v = (s.u*1.4+k/4) % 1
        obj(s, lambda c, v=v: coin(c, mix(80, 430, v), 700-math.sin(v*math.pi)*110, 52, '$'), .1)
        if s.u > .45: obj(s, lambda c, v=v: note(c, mix(660, 1000, v), 700-math.sin(v*math.pi)*110, 130, label='₫'), .1)
    lab(s, 240, 850, 'mua ngoại tệ', .2, 38); lab(s, 840, 850, 'bơm tiền đồng', .5, 38)

@shot(85, sfx='rise@.35')
def _(s):
    cr = S(s, 'night')
    head(s, 'lượng tiền trong nước tăng', .1, 290, 48)
    put(s, 540, 700, 0, lambda c: tank(s, 540, 960, 420, 520, mix(.35, .85, s.ramp(.2, .7)), 'tiền đồng', '#E8A23A'))
    arrow(cr, (880, 900), (880, 540), '#FF6A5A', 34, s.ramp(.3, .65))
    ex(s, x=180, R=72, fy=F+190, pose='present', face='serious')

@shot(86, sfx='coins@.25 ding@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    put(s, 540, 740, 0, lambda c: tank(s, 540, 960, 380, 440, mix(.85, .5, s.ramp(.15, .7)), 'tiền đồng', '#E8A23A'))
    for k in range(4):
        v = (s.u*1.4+k/4) % 1; obj(s, lambda c, v=v: note(c, mix(690, 980, v), mix(640, 520, v), 120, label='₫'), .1)
    lab(s, 540, 270, 'hút bớt tiền về để tránh lạm phát', .35, 40, '#C8202C')
    act(s, OFFICIAL, 180, F+140, 95, 'serious', 'take')

@shot(87, sfx='thump@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: qmark(c, 540, 730, 340))
    head(s, 'không có mức lý tưởng cho mọi nước', .15, 290, 40)
    ex(s, pose='shrug')

@shot(88, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 640, 440, 420, 'quá ít', 'dễ tổn thương', 56, .1, '#FF8A6A'); put(s, 290, 640, .25, lambda c: warn(c, 290, 660, 180))
    panel(s, 790, 640, 440, 420, 'quá nhiều', 'tốn kém', 80, .5, '#FFD97A'); put(s, 790, 640, .65, lambda c: coin(c, 790, 640, 95, '$'))
    ex(s, pose='present')

@shot(89, sfx='ding@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, 0, lambda c: scale(c, math.sin(s.t*2.5)*.16, lambda c2, x, y: text(c2, 'ít', x, y, 60, '#FFFFFF'), lambda c2, x, y: text(c2, 'nhiều', x, y, 56, '#FFFFFF'), 540, 420, 290))
    head(s, 'vẫn tranh luận về điểm cân bằng', .1, 280, 42)
    ex(s, x=180, R=80, fy=F+170, pose='think', face='think')

# ---------------------------------------------------------------- Vietnam (90-107)
@shot(90, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    tin_at(s, 540, 860, 480, .05, 0, 'VIỆT NAM')
    head(s, 'còn chiếc hộp của Việt Nam?', .2, 320, 48, '#C8202C')
    ex(s, R=110, fy=F+90, pose='point_up')

@shot(91, sfx='rise@.35')
def _(s):
    cr = S(s, 'stage')
    head(s, 'theo Ngân hàng Nhà nước', .05, 280, 44)
    panel(s, 540, 640, 820, 420, 'đỉnh, tháng 1/2022', '> 111,8 tỷ USD', 100, .4, '#8FE8B0')
    ex(s, pose='present', face='glad')

@shot(92, sfx='fall@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'dự trữ ngoại hối nhà nước (tỷ USD)', .02, 270, 40)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 900, 300, 500, '#3F9A5A', '1/2022', '111,8'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 900, 300, mix(500, 392, s.ramp(.2, .65)), '#E8A23A', '18/6/2026', '87,6'))
    ex(s, R=65, fy=F+200, pose='point_up', face='serious')

@shot(93, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    act(s, OFFICIAL, 300, F-20, 135, 'serious', 'explain', yaw=20)
    tin_at(s, 800, 960, 330, .1, .8, 'dự trữ')
    for k in range(3):
        v = (s.u*1.4+k/3) % 1; obj(s, lambda c, v=v: coin(c, mix(800, 560, v), 660-math.sin(v*math.pi)*120, 48, '$'), .1)
    lab(s, 540, 270, 'giảm chủ yếu do can thiệp', .35, 46, '#C8202C')

@shot(94, sfx='ding@.55')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: (line_chart(c, 100, 430, 880, 420, [3, 4.5, 3.4, 4.2, 3.7, 3.9, 3.8, 3.82], s.ramp(.1, .8), '#8FE8B0', 2, 5),))
    head(s, 'ổn định thị trường khi tỷ giá căng', .1, 300, 42)
    lab(s, 540, 930, 'đường minh họa', .3, 32)
    ex(s, pose='present')

@shot(95, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    for k, (x, y) in enumerate(((400, 550), (680, 550), (400, 800), (680, 800))):
        put(s, x, y, .1+k*.12, lambda c, x=x, y=y, k=k: (box(c, x-135, y-120, 270, 240, ('#3A8AD0', '#3F9A5A', '#E8A23A', '#C86A8A')[k], 30, 9), ell(c, x+(135 if k % 2 == 0 else -135), y, 34, 34, ('#3A8AD0', '#3F9A5A', '#E8A23A', '#C86A8A')[k], 7)))
    head(s, 'ghép với các tập trước', .05, 290, 48)
    ex(s, pose='point_up')

@shot(96, sfx='rise@.2 rise@.55')
def _(s):
    cr = S(s, 'night')
    head(s, '2026', .02, 270, 56)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 920, 300, 520*s.ramp(.1, .4), '#3A8AD0', 'đô la toàn cầu', '+≈8%'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 920, 300, 130*s.ramp(.5, .8), '#C8922A', 'so với đồng Việt Nam', '+≈2%'))
    ex(s, R=65, fy=F+200, pose='present')

@shot(97, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 620, 760, 240, 'ỔN ĐỊNH ≠ MIỄN PHÍ', .2, '#8A2A30', size=60)
    ex(s, pose='point_up', face='serious')

@shot(98, sfx='coins@.3 coins@.6')
def _(s):
    cr = S(s, 'stage')
    tin_at(s, 300, 860, 400, 0, .9, 'dự trữ')
    for k in range(5):
        v = (s.u*1.5+k/5) % 1; obj(s, lambda c, v=v: coin(c, mix(360, 940, v), 690-math.sin(v*math.pi)*200, 50, '$'), .1)
    head(s, 'một phần chi phí: bán đô la', .1, 300, 46)
    ex(s, pose='present')

@shot(99, sfx='coins@.2 coins@.45 coins@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'nguồn bổ sung', .02, 270, 50, '#1C7A44')
    for k, t in enumerate(('thặng dư thương mại', 'vốn đầu tư nước ngoài', 'kiều hối')):
        card_txt(s, 540, 390+k*130, 760, 105, t, .1+k*.25, '#2A6A4A', size=44)
    tin_at(s, 540, 1000, 320, 0, 1, 'dự trữ')
    ex(s, x=180, R=70, fy=F+195, pose='point_up', face='glad')

@shot(100, sfx='ding@.35 coins@.65')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    act(s, LAN, 300, F+40, 140, 'happy', 'hold'); act(s, DAUGHTER, 780, F+40, 140, 'happy', 'wave')
    for k in range(5):
        v = (s.t*.4+k/5) % 1; obj(s, lambda c, v=v, k=k: note(c, 180+k*190, mix(430, 760, v), 130, label='kiều hối', rot=math.sin(k+v*4)*.4), .1)
    head(s, 'cuối năm: kỳ vọng tỷ giá hạ nhiệt', .5, 320, 42)

@shot(101, sfx='pop@.35')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 630, .1, lambda c: doc(c, 540, 640, 460, 'NGHỊ ĐỊNH 50/2014', ('quản lý dự trữ', 'ngoại hối nhà nước'), 'ĐỀ XUẤT SỬA', s.ramp(.5, .7)))
    ex(s, x=180, R=80, fy=F+170, pose='point_up')

@shot(102, sfx='pop@.4')
def _(s):
    cr = S(s, 'green')
    head(s, 'bổ sung SDR vào nguồn dự trữ', .05, 290, 44)
    put(s, 290, 620, .15, lambda c: coin(c, 290, 620, 170, 'SDR', '#8AD0E8'))
    arrow(cr, (480, 620), (620, 620), '#FFD97A', 30, s.ramp(.35, .6))
    tin_at(s, 810, 760, 340, .3, .7, 'dự trữ')
    ex(s, pose='present')

@shot(103, sfx='click@.55')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (box(c, 280, 600, 520, 120, '#8A90A8', 30, 9), box(c, 500, 430, 80, 200, '#C8303A', 24, 8), ell(c, 540, 430, 80, 80, '#E8403A', 8)))
    head(s, '+ thêm công cụ can thiệp tỷ giá', .3, 280, 42)
    lab(s, 540, 860, 'theo đề xuất của NHNN', .55, 40)
    ex(s, pose='point_up')

@shot(104, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 500, 700, 200, 'ĐỀ XUẤT', .05, '#2A5A8A', size=76)
    card_txt(s, 540, 800, 700, 200, 'CHƯA có hiệu lực', .45, '#8A2A30', size=62)
    ex(s, pose='stop', face='serious')

@shot(105, sfx='pop@.3')
def _(s):
    cr = S(s, 'night')
    panel(s, 540, 620, 760, 400, 'một thước đo', '87,6 tỷ USD', 120, .15, '#FFD97A')
    head(s, 'con số không tự nói hết', .05, 290, 48)
    ex(s, pose='shrug')

@shot(106, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'đủ hay thiếu còn tùy', .02, 280, 48)
    for k, t in enumerate(('quy mô nhập khẩu', 'nợ nước ngoài ngắn hạn', 'độ ổn định dòng vốn')):
        card_txt(s, 540, 440+k*200, 800, 150, t, .1+k*.25, '#2A5A8A', size=50)
    ex(s, R=75, fy=F+190, pose='present')

@shot(107, sfx='click@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    put(s, 540, 740, .05, lambda c: safe(c, 540, 920, 420, 0)); put(s, 540, 690, .35, lambda c: lock(c, 540, 690, 120))
    lab(s, 540, 270, 'ngoài NHTW khó ai đủ dữ liệu', .5, 42)
    act(s, MAN, 180, F+130, 100, 'think', 'think')

# ---------------------------------------------------------------- myths (108-118)
def myth(s, n, t, a=.05):
    head(s, f'hiểu lầm {n}', .02, 260, 40, '#C8202C')
    card_txt(s, 540, 420, 900, 170, t, a, '#54506A', size=46)

@shot(108, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    for k in range(4): put(s, 180+k*240, 640, .1+k*.12, lambda c, k=k: qmark(c, 180+k*240, 700, 240))
    head(s, 'vài hiểu lầm cần làm rõ', .02, 290, 50)
    ex(s, pose='point_up')

@shot(109, sfx='thump@.6')
def _(s):
    cr = S(s, 'wine'); myth(s, 1, '"Dự trữ giảm = sắp khủng hoảng"')
    put(s, 540, 740, .2, lambda c: warn(c, 540, 770, 260)); cross_mark(cr, 540, 720, 170, s.at(.65))
    ex(s, pose='stop', face='serious')

@shot(110, sfx='coins@.35')
def _(s):
    cr = S(s, 'green'); myth(s, 1, 'chủ động dùng để làm dịu', 0)
    tin_at(s, 300, 900, 340, 0, .9, 'dự trữ')
    for k in range(4):
        v = (s.u*1.4+k/4) % 1; obj(s, lambda c, v=v: coin(c, mix(360, 880, v), 760-math.sin(v*math.pi)*140, 48, '$'), .1)
    lab(s, 540, 1000, 'đúng với mục đích của nó', .5, 44, '#1C7A44')
    ex(s, R=65, fy=F+200, pose='present', face='glad')

@shot(111, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'đáng lo khi...', .02, 270, 50, '#C8202C')
    price(s, [9, 8, 6.8, 5.4, 4, 2.6, 1.4], s.ramp(.1, .7))
    lab(s, 540, 1000, 'giảm liên tục, nhanh, áp lực không dịu', .45, 38, '#C8202C')
    ex(s, R=62, fy=F+205, pose='point_up', face='worry')

def price(s, vals, k, c='#FF6A5A'):
    obj(s, lambda cr: line_chart(cr, 60, 340, 960, 580, vals, k, c, 0, 10), .25)

@shot(112, sfx='thump@.6')
def _(s):
    cr = S(s, 'wine'); myth(s, 2, '"Dự trữ càng nhiều càng tốt"')
    put(s, 540, 750, .1, lambda c: tank(s, 540, 960, 340, 420, .95, 'dự trữ'))
    cross_mark(cr, 540, 720, 170, s.at(.55))
    ex(s, x=900, R=68, fy=F+195, pose='stop', face='serious')

@shot(113, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); myth(s, 2, 'quan trọng là ĐỦ cho mục tiêu', 0)
    put(s, 540, 750, .1, lambda c: tank(s, 540, 960, 340, 420, .62, 'đủ'))
    line(cr, [(300, 700), (780, 700)], '#FFFFFF', 9, s.at(.35), [24, 16]); check_mark(cr, 870, 690, 70, s.at(.5))
    ex(s, x=180, R=70, fy=F+195, pose='present', face='glad')

@shot(114, sfx='thump@.6')
def _(s):
    cr = S(s, 'wine'); myth(s, 3, '"Tiền của dân, lấy ra chia"')
    for k, x in enumerate((230, 540, 850)): act(s, (MAN, LAN, SON)[k], x, 1010, 80, 'glad', 'cheer', seed=k, shadow=False)
    cross_mark(cr, 540, 780, 180, s.at(.6))
    ex(s, R=65, fy=F+205, pose='stop', face='serious')

@shot(115, sfx='ding@.35')
def _(s):
    cr = S(s, 'stage'); myth(s, 3, 'tài sản của NHTW, có đối ứng', 0)
    put(s, 540, 740, .2, lambda c: scale(c, 0, lambda c2, x, y: coin(c2, x, y-40, 70, '$'), lambda c2, x, y: note(c2, x, y-40, 200, label='₫'), 540, 580, 280))
    lab(s, 280, 1040, 'dự trữ', .35, 40); lab(s, 800, 1040, 'tiền đồng đã phát hành', .55, 36)
    ex(s, R=62, fy=F+205, pose='point_up')

@shot(116, sfx='fall@.3')
def _(s):
    cr = S(s, 'night'); myth(s, 3, 'chi hằng ngày → cạn tấm đệm', 0)
    put(s, 540, 750, 0, lambda c: tank(s, 540, 960, 380, 420, mix(.85, .06, s.ramp(.1, .7)), 'tấm đệm'))
    ex(s, x=180, R=70, fy=F+195, pose='present', face='serious')

@shot(117, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'green'); myth(s, 4, '"Dự trữ chỉ là đô la"')
    put(s, 290, 720, .15, lambda c: coin(c, 290, 720, 160, '$'))
    put(s, 790, 720, .55, lambda c: gold_bar(c, 790, 750, 320))
    lab(s, 290, 950, 'phần lớn: ngoại tệ mạnh', .25, 36); lab(s, 790, 950, 'còn có vàng', .65, 36)
    ex(s, R=65, fy=F+205, pose='shrug')

@shot(118, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage'); myth(s, 4, 'tỷ lệ do NHTW quyết định', 0)
    for k, (c_, f) in enumerate((('#3F9A5A', .6), ('#F4BE2C', .25))): pass
    put(s, 540, 760, .05, lambda c: (ell(c, 540, 750, 220, 220, '#3F9A5A', 9),))
    for a0, a1, col_ in ((-.25, -.05, '#F4BE2C'), (-.05, .03, '#8AD0E8'), (.03, .12, '#C86A8A')):
        cr.new_sub_path(); cr.move_to(540, 750); cr.arc(540, 750, 220, a0*math.tau, a1*math.tau); cr.close_path(); col(cr, col_); cr.fill_preserve(); col(cr, INK); cr.set_line_width(7); cr.stroke()
    lab(s, 540, 1040, 'ngoại tệ · vàng · SDR · khác (minh họa)', .4, 36)
    ex(s, x=180, R=70, fy=F+195, pose='present')

# ---------------------------------------------------------------- back to bac Binh (119-133)
@shot(119, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); grocery(s)
    binh(s, 540, F+40, 170, 'calm', 'wave', walk=(-160, 0, .45))
    head(s, 'quay về tiệm của bác Bình', .2, 430, 48)

@shot(120, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); grocery(s); cr = s.cr
    tin_at(s, 540, 1000, 460, .05)
    head(s, 'hộp thiếc không làm tiệm giàu lên', .2, 430, 42)
    binh(s, 180, F+110, 110, 'calm', 'shrug')

@shot(121, sfx='rise@.2 ding@.65')
def _(s):
    s.cam(1.0, 1.1); street(s, night=True); cr = s.cr
    for k in range(40):
        v = (s.t*1.3+k*.137) % 1; x = (k*263) % 1080; line(cr, [(x, v*1200+150), (x-14, v*1200+210)], '#BFE0F4', 5, .7)
    binh(s, 330, F+60, 145, 'calm', 'hold'); obj(s, lambda c: tin(c, 330, F-190, 200, 0, ''))
    act(s, SELLER, 800, F+60, 140, 'happy', 'present', yaw=-20)
    head(s, 'bình tĩnh khi bão tới, người ta tin', .25, 330, 44)

@shot(122, sfx='click@.3 ding@.7')
def _(s):
    cr = S(s, 'green')
    put(s, 290, 560, .1, lambda c: clockface_spin(c, 290, 560, 180, s.t*2))
    put(s, 800, 560, .4, lambda c: (poly(c, [(720, 700), (780, 420), (820, 420), (880, 700)], '#8A8078', 8), check_mark(c, 800, 460, 80)))
    head(s, 'thời gian để quyết định đúng', .2, 290, 46, '#1C7A44')
    binh(s, 540, F+80, 135, 'glad', 'think')

@shot(123, sfx='ding@.35')
def _(s):
    cr = S(s, 'stage')
    tin_at(s, 290, 850, 340, .05, 0, '3 tháng')
    text(cr, '=', 540, 760, 140, '#FFD97A')
    tin_at(s, 790, 850, 340, .35, 0, 'QUỐC GIA')
    head(s, 'dự trữ ngoại hối cũng vậy', .2, 340, 50)
    ex(s, pose='present')

@shot(124, sfx='ding@.55')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 620, 440, 340, 'không phải', 'mục tiêu', 76, .05, '#FF8A6A')
    panel(s, 790, 620, 440, 340, 'mà là', 'phương tiện', 66, .35, '#8FE8B0')
    lab(s, 540, 920, '1. giữ ổn định tỷ giá', .65, 46)
    ex(s, pose='point_up')

@shot(125, sfx='pop@.25 pop@.65')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 450, 820, 190, '2. trả được khoản bằng ngoại tệ', .1, '#2A5A8A', size=44)
    card_txt(s, 540, 730, 820, 190, '3. xây dựng lòng tin', .55, '#2A6A4A', size=54)
    ex(s, pose='present')

@shot(126, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'plum')
    head(s, 'ba điều mang theo', .02, 300, 54)
    for k in range(3): panel(s, 220+k*320, 640, 270, 340, 'điều', str(k+1), 170, .2+k*.2)
    ex(s, pose='point_up', face='glad')

@shot(127, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    cr = S(s, 'green')
    head(s, '1. là tài sản của NHTW', .02, 270, 46)
    put(s, 220, 620, .1, lambda c: note(c, 220, 620, 320, label='ngoại tệ'))
    put(s, 560, 620, .3, lambda c: gold_bar(c, 560, 640, 250))
    put(s, 870, 620, .5, lambda c: coin(c, 870, 620, 120, 'SDR', '#8AD0E8'))
    lab(s, 540, 880, 'không phải tiền chính phủ để tiêu', .65, 44, '#C8202C')
    ex(s, pose='present')

@shot(128, sfx='pop@.2 pop@.4 pop@.55 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, '2. bốn việc chính', .02, 270, 48)
    for k, t in enumerate(USES): card_txt(s, 540, 410+k*170, 760, 135, t, .1+k*.18, ('#2A5A8A', '#2A6A4A', '#6A3A6A', '#8A2A30')[k], size=50)
    ex(s, R=70, fy=F+200, pose='point_up')

@shot(129, sfx='ding@.45')
def _(s):
    cr = S(s, 'wine')
    head(s, '3. có chi phí → đánh đổi', .02, 270, 46)
    put(s, 540, 620, 0, lambda c: scale(c, math.sin(s.t*2)*.1, lambda c2, x, y: icon_shield(c2, x, y-50, 130), lambda c2, x, y: coin(c2, x, y-40, 70, '$'), 540, 430, 290))
    ex(s, x=180, R=80, fy=F+170, pose='present')

@shot(130, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .15, lambda c: qmark(c, 540, 720, 380))
    head(s, 'một câu hỏi nối tiếp', .1, 290, 52)
    ex(s, pose='point_up')

@shot(131, sfx='rise@.25 fall@.6')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 640, .1, lambda c: coin(c, 290, mix(700, 540, s.ramp(.15, .5)), 150, 'mạnh'))
    put(s, 790, 640, .4, lambda c: coin(c, 790, mix(560, 760, s.ramp(.5, .85)), 150, 'yếu', '#C8D8F0'))
    head(s, 'nhiều nước giữ mạnh, nhiều nước để yếu', .1, 290, 40)
    ex(s, pose='shrug')

@shot(132, sfx='ding@.55')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 600, 0, lambda c: scale(c, math.sin(s.t*2.2)*.18, lambda c2, x, y: text(c2, 'MẠNH', x, y, 56, '#FFD97A'), lambda c2, x, y: text(c2, 'YẾU', x, y, 56, '#8AC8F0'), 540, 420, 300))
    head(s, 'cái nào thực sự có lợi?', .3, 290, 52, '#C8202C')
    ex(s, x=180, R=80, fy=F+170, pose='think', face='think')

@shot(133, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, BINH, '$ >< ₫')
    lab(s, 540, 960, 'tiền tệ mạnh và yếu, cái nào lợi?', .3, 38, '#C8202C')

outro(shot, 134, EXPERT, BINH)
