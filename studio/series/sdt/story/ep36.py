"""ep36 'Vàng có phải nơi trú ẩn an toàn trong mọi cuộc khủng hoảng?'. Ong Thanh is fictional."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

THANH = person(MAN, top='#A8603A', hair='#2A2428', wrinkle=True)
FRIEND = person(OLDMAN, top='#6A7A5A', hair='#8A8490')

def thanh(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, THANH, x, fy, R, face, pose, **kw)

def store(s, fy=1360):
    """the building-materials shop"""
    room(s, 'shop', fy); cr = s.cr
    box(cr, 150, 190, 780, 140, '#2A5A8A', 26, 9); text(cr, 'VẬT LIỆU XÂY DỰNG', 540, 288, 62, '#FFFFFF', maxw=730)
    for r in range(5):
        for k in range(3): box(cr, 50+k*108+(r % 2)*40, 1000+r*68, 100, 58, '#B8583A', 6, 5)
    for r in range(3): box(cr, 720-(r % 2)*24, 1100+r*84, 320, 78, '#C8C4B0', 28, 6); text(cr, 'XI MĂNG', 870-(r % 2)*24, 1152+r*84, 34, '#4A4A58')
    for k in range(4): line(cr, [(690, 560+k*60), (1040, 540+k*60)], '#8A90A8', 26)
    soften(s, 4)

def bars5(s, x, y, w=190, a=0., n=5):
    for k in range(n):
        put(s, x+(k-(n-1)/2)*w*.9 if n < 4 else x+((k % 3)-1 if k < 3 else k-3.5)*w*1.02, y+(0 if k < 3 else w*.55), a+k*.07,
            lambda c, k=k: gold_bar(c, x+((k % 3)-1 if k < 3 else k-3.5)*w*1.02 if n >= 4 else x+(k-(n-1)/2)*w*.9, y+(0 if k < 3 else w*.55), w))

def price(s, vals, k, marks=(), y=360, h=560, c='#FFD97A', lo=None, hi=None):
    obj(s, lambda cr: line_chart(cr, 60, y, 960, h, vals, k, c, lo, hi, marks), .25)

# ---------------------------------------------------------------- ong Thanh (1-16)
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); store(s)
    thanh(s, 540, F+40, 170, 'glad', 'wave' if s.u > .5 else 'hang', walk=(-160, 0, .35))
    head(s, 'ông Thành · 45 tuổi', .25, 420, 52, '#C8202C'); lab(s, 540, 550, 'cửa hàng vật liệu · Đà Nẵng', .55, 40)

@shot(2)
def _(s):
    s.cam(1.3, 1.42, 540, 930); store(s)
    thanh(s, 540, F, 180, 'happy', 'explain')
    lab(s, 540, 600, 'nhân vật giả định', .1, 40); lab(s, 540, 700, 'số liệu minh họa', .5, 40)

@shot(3, sfx='thump@.2 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'cuối tháng 1 / 2026', .05, 290, 48)
    for k, (t, c) in enumerate((('GIÁ VÀNG LẬP KỶ LỤC', '#C8922A'), ('CHIẾN SỰ CĂNG THẲNG', '#A8202C'), ('THẾ GIỚI BẤT ỔN', '#54506A'))):
        card_txt(s, 540, 470+k*200, 860, 150, t, .2+k*.2, c, size=54)
    thanh(s, 540, F+130, 105, 'wow', 'phone', say=False)

@shot(4, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); store(s); cr = s.cr
    thanh(s, 300, F+40, 150, 'think', 'think', yaw=15)
    act(s, FRIEND, 800, F+40, 150, 'glad', 'point_l', yaw=-25)
    bubble(cr, 600, 520, 760, 210, (760, 760), s.at(.2));
    if s.at(.2) > .9: text(cr, 'Vàng là nơi trú ẩn', 600, 505, 52, '#1C2438'); text(cr, 'an toàn!', 600, 580, 52, '#C8202C')

@shot(5, sfx='coins@.3 ding@.7')
def _(s):
    s.cam(1.0, 1.1); store(s); cr = s.cr
    act(s, FRIEND, 800, F+40, 150, 'happy', 'cheer' if s.u < .6 else 'explain', yaw=-20)
    thanh(s, 300, F+40, 150, 'glad' if s.u > .6 else 'calm', 'chest' if s.u > .6 else 'hang', yaw=20)
    bubble(cr, 560, 500, 800, 220, (740, 760), s.at(.05))
    if s.at(.05) > .9: text(cr, 'Khủng hoảng đến,', 560, 485, 50, '#1C2438'); text(cr, 'vàng không bao giờ phụ mình', 560, 560, 46, '#C8202C')
    lab(s, 300, 700, 'ông Thành tin', .7, 40)

@shot(6, sfx='coins@.3 thump@.75')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='TIỆM VÀNG'); cr = s.cr
    bars5(s, 540, 600, 250, .2)
    head(s, '5 lượng × ≈190 triệu', .4, 420, 52); red(s, '≈ 950 triệu đồng', .7, 960, 56)
    thanh(s, 540, F+110, 112, 'glad', 'give', say=False)

@shot(7, sfx='fall@.4')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, .05, lambda c: calendar(c, 540, 620, 380, 'THÁNG', '12'))
    head(s, 'vàng miếng SJC, giá mua vào', .2, 320, 42); red(s, '≈ 130,5 triệu / lượng', .5, 930, 56)
    ex(s, R=82, fy=F+155, pose='present')

@shot(8, sfx='fall@.2 thump@.6')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 650, 0, lambda c: (bar(c, 300, 900, 280, 520, '#C8922A', 'lúc mua', '≈190'), bar(c, 780, 900, 280, mix(520, 357, s.ramp(.2, .65)), '#E8502A', 'bán hôm nay', '≈130')))
    red(s, '−60 triệu mỗi lượng', .6, 280, 52)
    thanh(s, 540, F+170, 80, 'sad', 'hang')

@shot(9, sfx='thump@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    panel(s, 540, 520, 700, 300, '5 lượng', '≈ 300 triệu', 96, .1, '#FF8A6A')
    panel(s, 540, 850, 700, 260, 'tương đương', '−31%', 110, .55, '#FF6A5A')
    thanh(s, 540, F+150, 95, 'shock', 'cheek')

@shot(10)
def _(s):
    s.cam(1.35, 1.5, 540, 900); store(s)
    thanh(s, 540, F-20, 180, 'sad', 'hang', look=(0, .6))
    head(s, 'đau nhất không phải con số', .25, 520, 40)

@shot(11, sfx='pop@.35')
def _(s):
    cr = S(s, 'plum')
    head(s, 'ông đã làm đúng lời khuyên', .05, 320, 48)
    put(s, 540, 640, .3, lambda c: (icon_shield(c, 540, 640, 380, '#8A6A3A'), gold_bar(c, 540, 700, 220)))
    lab(s, 540, 960, 'mua tài sản trú ẩn TRƯỚC khủng hoảng', .55, 38)
    thanh(s, 180, F+140, 100, 'sad', 'shrug')

@shot(12, sfx='thump@.2 rise@.5 rise@.75')
def _(s):
    cr = S(s, 'night')
    head(s, 'và bất ổn thật sự đã xảy ra', .05, 300, 48)
    put(s, 230, 640, .2, lambda c: flame(c, 230, 760, 1.3, s.t)); lab(s, 230, 860, 'xung đột', .25, 40)
    put(s, 540, 760, .45, lambda c: oil(c, 540, 760, 200)); arrow(cr, (690, 740), (690, 520), k=s.ramp(.5, .65)); lab(s, 540, 860, 'giá dầu', .5, 40)
    put(s, 870, 640, .7, lambda c: warn(c, 870, 660, 220)); lab(s, 870, 860, 'lạm phát', .75, 40)
    thanh(s, 540, F+150, 95, 'worry', 'hang', look=(0, -1))

@shot(13, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 620, 0, lambda c: (icon_shield(c, 540, 620, 420, '#8A6A3A'),))
    line(cr, [(560, 340), (500, 500), (600, 620), (510, 760), (545, 870)], '#2A0A0A', 26, s.at(.35))
    red(s, 'vàng không che chở cho ông', .5, 970, 48)
    thanh(s, 180, F+140, 100, 'sad', 'hang')

@shot(14, sfx='ding@.3 pop@.6')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 650, .1, lambda c: gold_bar(c, 540, 650, 380))
    put(s, 540, 450, .35, lambda c: qmark(c, 540, 450, 220))
    head(s, 'câu hỏi hôm nay', .05, 250, 52, '#C8202C'); lab(s, 540, 870, 'trú ẩn an toàn trong MỌI khủng hoảng?', .55, 40)
    ex(s, pose='point_up', R=90, fy=F+140)

@shot(15, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    card_txt(s, 540, 560, 640, 190, 'niềm tin', .05, '#54506A', size=64); cross_mark(cr, 900, 480, 70, s.at(.3))
    card_txt(s, 540, 820, 640, 190, 'khẩu hiệu', .35, '#54506A', size=64); cross_mark(cr, 900, 740, 70, s.at(.6))
    ex(s, pose='stop', face='serious')

@shot(16, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 700); classroom(s); cr = s.cr
    text(cr, 'LỊCH SỬ', 540, 360, 86, '#F4F4E8')
    for k, y_ in enumerate(('1980', '2008', '2020', '2026')):
        put(s, 180+k*240, 620, .2+k*.15, lambda c, k=k, y_=y_: calendar(c, 180+k*240, 620, 190, 'NĂM', y_))
    ex(s, R=115, fy=F+100, pose='point_up', face='glad')

# ---------------------------------------------------------------- definitions (17-29)
@shot(17, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); classroom(s); cr = s.cr
    text(cr, 'ĐỊNH NGHĨA', 540, 520, 104, '#F4F4E8')
    ex(s, R=130, fy=F+80, pose='point_up')

@shot(18, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'stage')
    head(s, 'hai khái niệm gần giống nhau', .05, 300, 46)
    panel(s, 290, 660, 440, 420, 'thuật ngữ 1', 'phòng ngừa', 66, .25, '#8FE8B0')
    panel(s, 790, 660, 440, 420, 'thuật ngữ 2', 'trú ẩn', 66, .5, '#FFD97A')
    ex(s, pose='present')

@shot(19, sfx='rise@.25 fall@.5')
def _(s):
    cr = S(s, 'green')
    head(s, 'PHÒNG NGỪA: trung bình đi ngược chiều', .05, 270, 40, '#1C7A44')
    price(s, [3, 3.6, 3.2, 4.4, 4.1, 5.2, 5.0, 6.2], s.ramp(.15, .7), y=340, h=290)
    price(s, [6.2, 5.4, 5.8, 4.5, 4.9, 3.8, 4.0, 2.8], s.ramp(.25, .8), y=660, h=290, c='#FF6A5A')
    lab(s, 220, 400, 'vàng', .2, 36, '#8A6A1A'); lab(s, 260, 720, 'chứng khoán', .35, 36)
    ex(s, R=82, fy=F+155, pose='point_up')

@shot(20, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'TRÚ ẨN AN TOÀN: giữ giá hoặc tăng giá', .05, 280, 40, '#8A6A1A')
    put(s, 540, 660, .2, lambda c: (icon_shield(c, 540, 660, 420, '#3F8A5A'), gold_bar(c, 540, 720, 240)))
    arrow(cr, (880, 760), (880, 480), '#3FBF5A', 34, s.ramp(.4, .65))
    ex(s, pose='present')

@shot(21, sfx='thump@.2 fall@.3')
def _(s):
    s.cam(1.0, 1.12); stage(s, 'night'); cr = s.cr
    head(s, 'đúng lúc thị trường hoảng loạn', .1, 290, 46, '#C8202C')
    price(s, [8, 8.2, 7.9, 8.1, 6, 4, 2.4, 2], s.ramp(.05, .55), y=350, h=330, c='#FF6A5A')
    for k, x in enumerate((200, 540, 880)):
        act(s, (MAN, WOMAN, BOSS)[k], x, 1010, 62, 'shock', 'cheer', seed=k, shadow=False)
    ex(s, R=75, fy=F+170, pose='point_up', face='serious')

@shot(22)
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .05, lambda c: scale(c, math.sin(s.t*2)*.08, lambda c2, x, y: text(c2, 'phòng ngừa', x, y, 40, '#FFFFFF'), lambda c2, x, y: text(c2, 'trú ẩn', x, y, 40, '#FFD97A'), 540, 420, 290))
    head(s, 'khác biệt rất quan trọng', .2, 290, 50)
    ex(s, x=180, R=90, fy=F+150, pose='point_up')

@shot(23, sfx='coins@.15 thump@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'tốt trung bình nhiều năm...', .05, 280, 44)
    price(s, [2, 3, 3.5, 4.6, 5.4, 6.5, 7.4, 8.2, 3.2], s.ramp(.1, .85), y=340, h=600)
    red(s, '...gục đúng ngày sụp đổ', .7, 990, 44)
    ex(s, R=75, fy=F+180, pose='shrug')

@shot(24, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 620, 720, 240, 'NƠI TRÚ ẨN', .05, '#54506A', size=84); cross_mark(cr, 900, 480, 100, s.at(.35))
    ex(s, pose='stop', face='serious')

@shot(25, sfx='ding@.55')
def _(s):
    s.cam(1.0, 1.12, 540, 900); stage(s, 'night'); cr = s.cr
    put(s, 540, 620, .4, lambda c: qmark(c, 540, 660, 320))
    head(s, 'trú ẩn khỏi CÁI GÌ?', .55, 300, 60, '#C8202C')
    ex(s, R=130, fy=F+80, pose='think', face='think')

@shot(26, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'khủng hoảng không chỉ có một loại', .05, 310, 44)
    for k, x in enumerate((230, 540, 850)):
        put(s, x, 680, .2+k*.2, lambda c, x=x: warn(c, x, 700, 250))
    ex(s, pose='present')

CRISES = (('LẠM PHÁT', '#C8702A'), ('CHIẾN TRANH', '#A8202C'), ('THIẾU TIỀN MẶT', '#3A6AA8'), ('MẤT NIỀM TIN TIỀN TỆ', '#6A4A8A'))

@shot(27, sfx='pop@.05 pop@.3 pop@.55 pop@.75')
def _(s):
    cr = S(s, 'night')
    for k, (t, c) in enumerate(CRISES):
        card_txt(s, 540, 370+k*180, 820, 140, t, .02+k*.23, c, size=50)
    ex(s, R=80, fy=F+165, pose='point_up')

@shot(28, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    head(s, 'mỗi loại cần một lá chắn khác', .05, 300, 46)
    for k, (t, c) in enumerate(CRISES):
        x, y = 290+(k % 2)*500, 540+(k//2)*330
        put(s, x, y, .1+k*.12, lambda c_, x=x, y=y, c=c: icon_shield(c_, x, y, 230, c))
    ex(s, R=78, fy=F+170, pose='shrug')

@shot(29, sfx='rise@.4')
def _(s):
    cr = S(s, 'green')
    head(s, 'hỏi vàng, từng loại một', .05, 310, 52)
    put(s, 540, 700, .15, lambda c: (gold_bar(c, 540, 720, 440), qmark(c, 540, 560, 160)))
    lab(s, 540, 940, 'dựa trên những gì đã xảy ra thật', .55, 40)
    ex(s, pose='present', face='glad')

# ---------------------------------------------------------------- when gold shines (30-43)
@shot(30, sfx='ding@.2')
def _(s):
    cr = S(s, 'stage')
    for k in range(10): sparkle(cr, 180+(k*233) % 740, 420+(k*157) % 500, 34, s.t+k)
    put(s, 540, 660, 0, lambda c: gold_bar(c, 540, 660, 560))
    head(s, 'những lúc vàng tỏa sáng', .2, 290, 52, '#8A6A1A')
    ex(s, pose='present', face='glad')

@shot(31, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    panel(s, 540, 620, 640, 380, 'ví dụ kinh điển', 'THẬP NIÊN 1970', 66, .15)
    ex(s, pose='point_up')

@shot(32, sfx='thump@.25 rise@.5 fall@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'đầu 1970s', .05, 280, 46)
    put(s, 270, 600, .1, lambda c: (note(c, 200, 600, 260, label='$'), gold_bar(c, 280, 780, 200)))
    line(cr, [(100, 700), (460, 660)], '#FF6A5A', 16, s.at(.3)); lab(s, 270, 920, 'đô la rời vàng', .3, 38)
    arrow(cr, (640, 820), (640, 480), k=s.ramp(.45, .65)); lab(s, 640, 920, 'lạm phát', .5, 38)
    put(s, 900, 650, .7, lambda c: (note(c, 900, 660, 220, '#C8C8C0', rot=.5), qmark(c, 900, 540, 120))); lab(s, 880, 920, 'mất niềm tin', .75, 36)
    ex(s, R=75, fy=F+180, pose='point_up')

@shot(33, sfx='rise@.3 ding@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'giá vàng thế giới, USD/ounce', .05, 270, 42)
    price(s, [40, 65, 160, 140, 130, 190, 300, 850], s.ramp(.1, .75), [(7, '850 (1/1980)', -40)], y=340, h=620, lo=0, hi=850)
    ex(s, R=75, fy=F+180, pose='point_up', face='wow')

@shot(34, sfx='pop@.4')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'stage'); cr = s.cr
    obj(s, lambda c: sea(c, s.t, 900))
    put(s, 540, 640, .2, lambda c: (buoy(c, 540, 660, 250), gold_bar(c, 540, 660, 190)))
    act(s, OLDMAN, 180, 1010, 80, 'happy', 'wave', shadow=False)
    head(s, 'vàng đúng là chiếc phao', .4, 300, 50)

@shot(35, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    head(s, 'Việt Nam, thập niên 1980', .1, 290, 48, '#8A6A1A')
    panel(s, 540, 640, 720, 360, 'lạm phát mỗi năm', 'hàng trăm %', 100, .45, '#FF8A6A')
    ex(s, pose='point_up', face='serious')

@shot(36, sfx='coins@.2 fall@.6')
def _(s):
    s.cam(1.0, 1.08); past_market(s); cr = s.cr
    act(s, WOMAN, 290, F, 140, 'happy', 'hold', yaw=15)
    put(s, 290, 520, .15, lambda c: (gold_bar(c, 290, 540, 260), coin(c, 290, 420, 60, '$')))
    lab(s, 290, 660, 'giữ vàng, ngoại tệ', .25, 34, '#1C7A44')
    act(s, OLDMAN, 800, F, 140, 'sad', 'shrug', yaw=-15)
    for k in range(3): put(s, 800, 520, .5, lambda c, k=k: note(c, 800+(k-1)*40, 520+((s.t*40+k*60) % 90), 180, '#C8C8C0', rot=k*.4-.4))
    lab(s, 800, 720, 'giữ tiền mặt: thiệt nhất', .6, 32, '#C8202C')

@shot(37, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: calendar(c, 540, 640, 440, 'NĂM', '2025'))
    head(s, 'một ví dụ gần hơn', .25, 310, 50)
    ex(s, pose='present')

@shot(38, sfx='rise@.2 coins@.5')
def _(s):
    cr = S(s, 'green')
    put(s, 420, 650, 0, lambda c: bar(c, 420, 920, 340, 520*s.ramp(.05, .45), '#F4BE2C', 'giá vàng 2025', '≈ +60–70%'))
    put(s, 820, 700, .55, lambda c: calendar(c, 820, 660, 260, 'TỐT NHẤT TỪ', '1979'))
    ex(s, R=80, fy=F+165, pose='point_up', face='glad')

@shot(39, sfx='fall@.2 coins@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    panel(s, 290, 660, 420, 300, 'đồng đô la', '≈ −9%', 90, .1, '#FF8A6A')
    for k in range(8):
        put(s, 700+(k % 3)*110, 860-(k//3)*75, .45+k*.05, lambda c, k=k: gold_bar(c, 700+(k % 3)*110, 860-(k//3)*75, 110, ''))
    lab(s, 800, 960, 'mua hàng trăm tấn', .6, 38)
    act(s, OFFICIAL, 250, F+120, 105, 'serious', 'present')

@shot(40, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    head(s, 'lo ngại về giá trị đồng tiền', .05, 300, 46)
    put(s, 320, 640, .1, lambda c: (note(c, 320, 640, 360, label='tiền giấy'), qmark(c, 320, 520, 150)))
    put(s, 780, 640, .5, lambda c: gold_bar(c, 780, 660, 340))
    arrow(cr, (340, 860), (740, 860), '#FFD97A', 30, s.ramp(.45, .7))
    lab(s, 540, 970, 'vàng được ưa chuộng', .65, 40)
    ex(s, R=76, fy=F+180, pose='explain')

@shot(41, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    head(s, 'điểm chung: NỖI SỢ VỀ TIỀN', .05, 300, 46, '#C8202C')
    panel(s, 290, 640, 420, 300, 'sợ', 'lạm phát', 80, .35, '#FF8A6A')
    panel(s, 790, 640, 420, 300, 'sợ', 'mất giá tiền', 70, .6, '#FF8A6A')
    for k, x in enumerate((420, 660)):
        act(s, (MAN, WOMAN)[k], x, 1070, 58, 'worry', 'cheek', seed=k, shadow=False)
    ex(s, R=72, fy=F+185, pose='present')

@shot(42, sfx='ding@.35')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: gold_bar(c, 540, 660, 420))
    check_mark(cr, 800, 500, 110, s.at(.35))
    head(s, 'khủng hoảng kiểu này: vàng khá tốt', .2, 310, 42, '#1C7A44')
    ex(s, pose='present', face='glad')

@shot(43, sfx='thump@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 650, 0, lambda c: pie_half(c))
    head(s, 'mới một nửa bức tranh', .2, 290, 52)
    ex(s, pose='stop', face='serious')

def pie_half(c):
    ell(c, 540, 650, 250, 250, '#54506A', 10)
    c.new_sub_path(); c.arc(540, 650, 250, -math.pi/2, math.pi/2); c.close_path(); col(c, '#FFCE3C'); c.fill_preserve(); col(c, INK); c.set_line_width(9); c.stroke()
    text(c, '?', 410, 710, 180, '#FFFFFF')

# ---------------------------------------------------------------- when gold fails (44-61)
@shot(44, sfx='thump@.2')
def _(s):
    s.cam(1.0, 1.15, 540, 800); stage(s, 'night'); cr = s.cr
    put(s, 540, 650, 0, lambda c: pie_half(c))
    head(s, 'nửa còn lại, ít được nhắc', .1, 290, 48)
    ex(s, pose='point_l', face='serious')

@shot(45, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='LEHMAN BROTHERS'); cr = s.cr
    head(s, 'khủng hoảng tài chính 2008', .15, 560, 50, '#C8202C')
    line(cr, [(470, 470), (560, 640), (500, 800), (590, 1000)], '#2A0A0A', 20, s.at(.45))
    ex(s, pose='point_up', face='serious')

@shot(46, sfx='rise@.2 scratch@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'nhiều người nghĩ: vàng tăng vọt?', .05, 300, 44)
    arrow(cr, (260, 900), (800, 440), '#FFD97A', 46, s.ramp(.1, .5))
    put(s, 800, 420, .4, lambda c: gold_bar(c, 800, 420, 220))
    cross_mark(cr, 540, 660, 150, s.at(.7))
    ex(s, R=85, fy=F+150, pose='shrug', face='doubt')

V08 = [850, 1000, 930, 856, 920, 830, 777, 830, 700, 760, 870]

@shot(47, sfx='fall@.55')
def _(s):
    cr = S(s, 'night')
    head(s, '2008 · USD/ounce', .05, 270, 44)
    price(s, V08, s.ramp(.1, .9)*.3, [(1, '> 1.000 (đầu năm)', -40), (3, '≈ 856 (5)', 90)], y=340, h=620, lo=650, hi=1040)
    ex(s, R=75, fy=F+180, pose='point_up')

@shot(48, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    head(s, 'tháng 9: Lehman phá sản', .05, 270, 44, '#C8202C')
    price(s, V08, mix(.3, .6, s.ramp(.05, .5)), [(1, '> 1.000', -40), (6, '≈ 777', 90)], y=340, h=620, lo=650, hi=1040)
    ex(s, R=75, fy=F+180, pose='point_up', face='worry')

@shot(49, sfx='fall@.2 thump@.6')
def _(s):
    cr = S(s, 'night')
    head(s, 'tháng 11: chạm đáy', .05, 270, 44, '#C8202C')
    price(s, V08, mix(.6, .8, s.ramp(.05, .35)), [(1, '> 1.000', -40), (8, '≈ 700', 70)], y=340, h=620, lo=650, hi=1040)
    red(s, '≈ −30% từ đỉnh', .55, 1010, 46)
    ex(s, R=72, fy=F+185, pose='present', face='serious')

@shot(50, sfx='coins@.5 fall@.7')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'wine'); cr = s.cr
    head(s, 'ai cũng bán mọi thứ lấy tiền mặt', .25, 290, 42, '#C8202C')
    for k, x in enumerate((190, 540, 890)):
        act(s, (MAN, WOMAN, BOSS)[k], x, 1030, 70, 'worry', 'give', seed=k, shadow=False)
        v = s.ramp(.3+k*.1, .65+k*.1)
        put(s, x, 560, .05, lambda c, k=k, x=x, v=v: (gold_bar(c, x, mix(480, 600, v), 200) if k == 0 else (house(c, x, mix(540, 660, v), 190) if k == 1 else doc(c, x, mix(480, 580, v), 170, 'CỔ PHIẾU'))))
        arrow(cr, (x+110, 450), (x+110, 660), '#FF6A5A', 22, v)
    ex(s, R=72, fy=F+185, pose='shrug', face='serious')

@shot(51, sfx='rise@.3 ding@.75')
def _(s):
    cr = S(s, 'green')
    head(s, 'sau đó hồi phục mạnh', .05, 270, 46, '#1C7A44')
    price(s, [700, 900, 950, 1100, 1220, 1400, 1550, 1900], s.ramp(.1, .75), [(0, '11/2008', 70), (7, '8/2011: ≈ +170%', -40)], y=340, h=620, lo=600, hi=1900)
    ex(s, R=75, fy=F+180, pose='point_up', face='glad')

@shot(52, sfx='thump@.5')
def _(s):
    s.cam(1.0, 1.12, 540, 900); office(s); cr = s.cr
    act(s, MAN, 540, F, 165, 'sad', 'give')
    put(s, 850, 1000, .1, lambda c: gold_bar(c, 850, 1020, 200))
    head(s, 'cần tiền cuối 2008?', .1, 380, 48); red(s, 'phải bán ở đáy', .55, 520, 56)

@shot(53, sfx='pop@.25')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: calendar(c, 540, 640, 440, 'THÁNG 3', '2020'))
    head(s, 'câu chuyện lặp lại', .35, 310, 50)
    ex(s, pose='point_up', face='serious')

@shot(54, sfx='fall@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'đại dịch: vàng giảm cùng cổ phiếu', .05, 270, 40, '#C8202C')
    price(s, [8, 8.3, 7.6, 5.5, 4, 3.6], s.ramp(.15, .55), y=340, h=290, c='#FFD97A')
    price(s, [9, 9.1, 7.5, 4.8, 3, 2.6], s.ramp(.15, .55), y=650, h=290, c='#FF6A5A')
    lab(s, 220, 400, 'vàng', .1, 36, '#8A6A1A'); lab(s, 240, 710, 'cổ phiếu', .15, 36)
    red(s, 'có tuần tệ nhất từ 1983', .65, 1010, 44)
    ex(s, R=70, fy=F+190, pose='present', face='worry')

@shot(55, sfx='fall@.2 rise@.6')
def _(s):
    cr = S(s, 'stage')
    head(s, '2020 · đỉnh → đáy ≈ −14%', .05, 270, 46)
    price(s, [1680, 1700, 1550, 1460, 1600, 1720, 1800, 2060], s.ramp(.1, .9), [(3, '≈ −14%', 80), (7, 'đỉnh mới', -40)], y=340, h=620, lo=1350, hi=2060)
    ex(s, R=75, fy=F+180, pose='explain')

@shot(56, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    head(s, 'và những giai đoạn DÀI hơn', .05, 320, 50)
    put(s, 540, 650, .15, lambda c: clockface_spin(c, 540, 650, 250, s.t*3))
    ex(s, pose='point_up', face='serious')

V80 = [850, 500, 400, 320, 450, 380, 360, 270, 255, 280, 400, 600, 870]

@shot(57, sfx='fall@.3')
def _(s):
    cr = S(s, 'night')
    head(s, 'sau đỉnh 1980: rơi suốt 2 thập kỷ', .05, 270, 40, '#C8202C')
    price(s, V80, s.ramp(.1, .9)*.667, [(0, '850 (1980)', -40), (8, '≈ 250', 80)], y=340, h=620, lo=150, hi=900)
    ex(s, R=75, fy=F+180, pose='point_up', face='serious')

@shot(58, sfx='rise@.4 ding@.8')
def _(s):
    cr = S(s, 'night')
    head(s, 'gần 30 năm mới vượt đỉnh cũ', .05, 270, 44)
    price(s, V80, mix(.667, 1, s.ramp(.1, .75)), [(0, '850 (1980)', -40), (12, '2008', -40)], y=340, h=620, lo=150, hi=900)
    lab(s, 540, 1010, 'đỉnh danh nghĩa, chưa tính lạm phát', .6, 34)
    ex(s, R=72, fy=F+185, pose='shrug')

@shot(59, sfx='fall@.3 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, '2011 → 2015: giảm gần một nửa', .05, 270, 44, '#C8202C')
    price(s, [1900, 1700, 1680, 1400, 1250, 1200, 1150, 1050], s.ramp(.1, .8), [(0, '≈ 1.900', -40), (7, '≈ 1.050', 70)], y=340, h=620, lo=950, hi=1950)
    ex(s, R=75, fy=F+180, pose='present', face='worry')

@shot(60, sfx='rise@.3 rise@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'cả hai giai đoạn: trùng một phần với', .05, 290, 40)
    for k, (x, t) in enumerate(((300, 'lãi suất thực'), (780, 'đô la'))):
        a = s.ramp(.3+k*.2, .7+k*.2)
        panel(s, x, 650, 420, 420, t, 'TĂNG', 100, .2+k*.2, '#FF8A6A')
        arrow(cr, (x, 720), (x, mix(720, 560, a)), '#FF6A5A', 34, a)
    ex(s, pose='point_up')

@shot(61, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 650, .05, lambda c: calendar(c, 540, 650, 440, 'BỐI CẢNH', '2026'))
    head(s, 'đó cũng là bối cảnh hôm nay', .25, 310, 46, '#C8202C')
    thanh(s, 180, F+130, 105, 'worry', 'hang', look=(.7, -.7))
    ex(s, x=780, R=90, fy=F+140, pose='point_l')

# ---------------------------------------------------------------- back to 2026 (62-74)
@shot(62, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); store(s); cr = s.cr
    thanh(s, 540, F+40, 170, 'sad', 'hang', walk=(1240, 0, .45))
    head(s, 'quay lại với ông Thành · 2026', .2, 450, 46)

@shot(63, sfx='rise@.3 ding@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'cuối tháng 1: kỷ lục', .05, 270, 46, '#8A6A1A')
    price(s, [4300, 4600, 4900, 5200, 5600], s.ramp(.1, .7), [(4, '≈ 5.600 USD', -40)], y=340, h=620, lo=3400, hi=5700)
    thanh(s, 180, F+170, 80, 'glad', 'cheer')

@shot(64, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'rồi giảm gần như liên tục', .05, 270, 44, '#C8202C')
    price(s, [5600, 5100, 5200, 4700, 4500, 4600, 4100, 3900, 3600], s.ramp(.05, .65), [(0, '≈ 5.600', -40), (8, '≈ 3.600 (12)', 70)], y=340, h=620, lo=3400, hi=5700)
    red(s, 'thấp hơn đỉnh ≈ 1/3', .7, 1010, 46)
    thanh(s, 180, F+170, 80, 'shock', 'cheek')

@shot(65, sfx='pop@.3 thump@.65')
def _(s):
    cr = S(s, 'wine')
    obj(s, lambda c: tv(c, 540, 620, 900, 'THEO CNBC', lambda c2: (text(c2, 'năm tệ nhất', 540, 530, 76, '#FFFFFF'), text(c2, 'từ 2013', 540, 630, 76, '#FFD97A'))))
    red(s, 'mất hơn 15% từ đầu năm', .6, 990, 46)
    ex(s, R=75, fy=F+180, pose='present', face='serious')

@shot(66, sfx='pop@.35 pop@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, 'nguyên nhân được nhắc nhiều nhất', .05, 290, 42)
    panel(s, 300, 660, 420, 320, 'thứ nhất', 'lãi suất', 90, .35, '#FFD97A')
    panel(s, 780, 660, 420, 320, 'thứ hai', 'đô la', 90, .65, '#8FE8B0')
    ex(s, pose='point_up')

@shot(67, sfx='thump@.3 rise@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CỤC DỰ TRỮ LIÊN BANG MỸ'); cr = s.cr
    act(s, OFFICIAL, 300, F-60, 140, 'serious', 'point_up', yaw=20)
    panel(s, 750, 720, 420, 360, 'lãi suất', 'TĂNG', 100, .2, '#FF8A6A')
    arrow(cr, (750, 800), (750, 650), k=s.ramp(.5, .7))
    lab(s, 540, 270, 'lạm phát tăng → Fed nâng lãi', .1, 38, '#C8202C')

@shot(68, sfx='rise@.2 rise@.55')
def _(s):
    cr = S(s, 'green')
    put(s, 290, 640, .05, lambda c: doc(c, 290, 640, 340, 'TRÁI PHIẾU', ('lợi suất đi lên',)))
    arrow(cr, (480, 800), (480, 480), '#3FBF5A', 30, s.ramp(.2, .45))
    put(s, 780, 640, .5, lambda c: coin(c, 780, 640, 160, '$'))
    arrow(cr, (990, 800), (990, 480), '#3FBF5A', 30, s.ramp(.55, .8))
    head(s, 'đô la mạnh lên', .55, 290, 46)
    ex(s, pose='present')

@shot(69, sfx='coins@.45 thump@.75')
def _(s):
    cr = S(s, 'plum')
    head(s, 'vàng không trả lãi', .02, 270, 50, '#C8202C')
    put(s, 290, 660, .1, lambda c: gold_bar(c, 290, 680, 330)); lab(s, 290, 860, 'lãi: 0', .2, 46)
    put(s, 790, 660, .35, lambda c: (coin(c, 790, 660, 130, '$'),))
    for k in range(4):
        v = (s.u*1.6+k/4) % 1
        if s.u > .4: obj(s, lambda c, v=v, k=k: coin(c, 790+(k-1.5)*70, mix(590, 430, v), 34, '$'), .1)
    lab(s, 790, 860, 'gửi đô la: có lãi', .45, 40, '#1C7A44')
    red(s, 'giữ vàng trở nên đắt hơn', .75, 990, 46)
    ex(s, R=72, fy=F+185, pose='shrug')

@shot(70, sfx='coins@.3 fall@.65')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='TIỆM VÀNG'); cr = s.cr
    price(s, [3, 5, 7, 9, 7.5, 5.5, 3], s.ramp(.1, .8), y=380, h=380)
    for k, x in enumerate((200, 540, 880)):
        act(s, (WOMAN, MAN, BOSS)[k], x, 1050, 65, 'worry' if s.u > .5 else 'happy', 'give' if s.u > .5 else 'cheer', seed=k, shadow=False)
    lab(s, 540, 300, 'mua khi tăng → bán khi quay đầu', .45, 40)
    ex(s, R=70, fy=F+190, pose='point_up')

@shot(71, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'bất ổn là có thật', .1, 280, 48)
    put(s, 260, 620, .15, lambda c: flame(c, 260, 740, 1.4, s.t)); put(s, 260, 800, .2, lambda c: globe(c, 260, 800, 120, s.t))
    put(s, 780, 750, .3, lambda c: gold_bar(c, 780, mix(600, 850, s.ramp(.5, .85)), 340))
    arrow(cr, (780, 420), (780, 560), '#FF6A5A', 34, s.ramp(.5, .75))
    red(s, 'nhưng không đủ để giữ giá', .65, 1000, 46)
    ex(s, R=72, fy=F+185, pose='present', face='serious')

@shot(72, sfx='rise@.25 thump@.65')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, 0, lambda c: scale(c, .22*s.ramp(.55, .8), lambda c2, x, y: flame(c2, x, y+24, .8, s.t), lambda c2, x, y: (coin(c2, x, y-50, 70, '$'), text(c2, 'lãi suất', x, y+110, 40, '#FFFFFF')), 540, 400, 290))
    head(s, 'lãi suất + đô la có thể mạnh hơn', .55, 290, 42)
    ex(s, x=180, R=85, fy=F+160, pose='point_up')

@shot(73, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); store(s); cr = s.cr
    thanh(s, 330, F+40, 160, 'think', 'think', yaw=12)
    ex(s, x=780, fy=F+40, R=140, pose='explain')
    head(s, 'không phải chuyện bất thường', .2, 480, 46)

@shot(74, sfx='ding@.3 thump@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'một quy luật', .05, 280, 54)
    panel(s, 300, 640, 440, 400, 'một số rủi ro', 'phòng TỐT', 66, .3, '#8FE8B0'); check_mark(cr, 300, 650, 70, s.at(.4))
    panel(s, 780, 640, 440, 400, 'loại khác', 'phòng KÉM', 66, .6, '#FF8A6A'); cross_mark(cr, 780, 650, 60, s.at(.7))
    ex(s, pose='present')

import ep36b  # noqa: E402,F401
