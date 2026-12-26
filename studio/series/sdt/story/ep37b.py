"""ep37 beats 70-160."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep37 import TAM, SELLER, VA, VB, tam, village, bread, loaves, bills, stall, rain, thing, price, ticket

def year(s, t, place, a=.02):
    head(s, f'{place} · {t}', a, 270, 50, '#C8202C')

def factory_stop(s, x, y, w, a=0.):
    put(s, x, y, a, lambda c: factory(c, x, y, w)); cross_mark(s.cr, x, y-w*.4, w*.22, s.at(a+.25))

# ---------------------------------------------------------------- hyperinflation (70-90)
@shot(70, sfx='rise@.3 thump@.7')
def _(s):
    s.cam(1.0, 1.15, 540, 700); stage(s, 'wine'); cr = s.cr
    for k in range(14):
        a = s.t*2.2+k*.45; r = 40+k*24*(.6+.4*s.u)
        obj(s, lambda c, a=a, r=r, k=k: note(c, 540+math.cos(a)*r, 620+math.sin(a)*r*.75, 90+k*6, rot=a), .1)
    head(s, 'khi vòng xoáy vượt kiểm soát', .15, 270, 48, '#C8202C')
    ex(s, pose='point_up', face='shock')

@shot(71, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage')
    head(s, 'ngưỡng Phillip Cagan đề xuất (1956)', .05, 290, 40)
    panel(s, 540, 640, 760, 420, 'siêu lạm phát: giá tăng', '> 50% / tháng', 96, .45, '#FF8A6A')
    ex(s, pose='point_up')

@shot(72, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 540, 640, .3, lambda c: calendar(c, 540, 640, 440, 'NƯỚC ĐỨC', '1923'))
    head(s, 'câu chuyện thứ nhất', .05, 300, 50)
    ex(s, pose='point_up')

@shot(73, sfx='thump@.35 thump@.65')
def _(s):
    cr = S(s, 'night')
    year(s, 'sau chiến tranh', 'Đức')
    put(s, 540, 640, .15, lambda c: (box(c, 320, 520, 440, 360, '#54506A', 30, 9), text(c, 'NỢ', 540, 750, 170, '#FFFFFF')))
    put(s, 540, 420, .5, lambda c: (box(c, 360, 380, 360, 140, '#8A2A30', 20, 8), text(c, 'BỒI THƯỜNG', 540, 475, 46, '#FFFFFF')))
    act(s, OLDMAN, 180, F+120, 100, 'worry', 'carry')
    ex(s, x=880, R=78, fy=F+170, pose='point_l')

@shot(74, sfx='thump@.3 thump@.55')
def _(s):
    cr = S(s, 'wine')
    year(s, 'tháng 1/1923', 'vùng Ruhr')
    factory_stop(s, 540, 850, 460, .1)
    for k in range(5): obj(s, lambda c, k=k: silhouette(c, mix(-120, 130+k*205, s.ramp(.3+k*.05, .7+k*.05)), 1010, .3, True), .2)
    lab(s, 540, 1070, 'quân Pháp và Bỉ chiếm đóng', .5, 38)

@shot(75, sfx='coins@.4 coins@.7')
def _(s):
    cr = S(s, 'stage'); rain(s, 18, 'mác', 330, 900, .55)
    put(s, 540, 720, .05, lambda c: (box(c, 320, 660, 440, 240, '#8A90A8', 20, 9), text(c, 'MÁY IN', 540, 800, 64, '#1C2438')))
    head(s, 'đình công → in tiền trả lương', .1, 270, 44, '#C8202C')
    ex(s, R=75, fy=F+180, pose='shrug', face='wow')

@shot(76, sfx='rise@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    year(s, 'tháng 11/1923', 'Đức')
    put(s, 250, 620, .1, lambda c: coin(c, 250, 620, 140, '$'))
    text(cr, '=', 500, 660, 130, '#FFD97A')
    panel(s, 780, 620, 440, 320, 'khoảng', '4 nghìn tỷ', 66, .45, '#FF8A6A')
    lab(s, 780, 860, 'mác Đức', .55, 44)
    for k in range(9): put(s, 160+k*95, 990-(k % 3)*34, .55+k*.03, lambda c, k=k: note(c, 160+k*95, 990-(k % 3)*34, 150, '#C8C8C0', rot=math.sin(k*2)*.4))
    ex(s, R=68, fy=F+195, pose='present', face='shock')

@shot(77, sfx='rise@.3 ding@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'tháng tồi tệ nhất', .05, 290, 48)
    panel(s, 540, 640, 800, 400, 'lạm phát trong MỘT tháng (ước tính)', '≈ 29.500%', 130, .35, '#FF8A6A')
    ex(s, pose='point_up', face='shock')

@shot(78, sfx='ding@.45')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 620, .2, lambda c: note(c, 540, 620, 640, '#E8C86A', 'RENTENMARK'))
    put(s, 800, 800, .55, lambda c: lock(c, 800, 830, 160))
    head(s, 'đồng tiền mới, giới hạn chặt', .1, 300, 48, '#1C7A44')
    ex(s, pose='present')

@shot(79, sfx='ding@.3 fall@.6')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 300, 640, .1, lambda c: doc(c, 300, 640, 340, 'BỒI THƯỜNG', ('điều chỉnh lại',), 'SỬA', s.ramp(.25, .4)))
    put(s, 790, 640, .5, lambda c: (icon_shield(c, 790, 640, 320, '#3F8A5A'),))
    head(s, 'cơn bão mới dịu đi', .55, 300, 52, '#1C7A44')
    ex(s, pose='present', face='glad')

@shot(80, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, .1, lambda c: calendar(c, 540, 640, 440, 'HUNGARY', '1946'))
    head(s, 'câu chuyện thứ hai', .02, 290, 48); red(s, 'tệ nhất từng ghi nhận', .55, 970, 46)
    ex(s, pose='point_up', face='serious')

@shot(81, sfx='rise@.35 ding@.6 ding@.8')
def _(s):
    cr = S(s, 'wine')
    year(s, 'tháng 7/1946', 'Hungary')
    put(s, 290, 620, .1, lambda c: clockface_spin(c, 290, 620, 190, s.t*5))
    panel(s, 760, 620, 440, 380, 'cứ mỗi ≈ 15 giờ', 'giá ×2', 110, .5, '#FF8A6A')
    for k in range(4):
        put(s, 180+k*240, 920, .55+k*.1, lambda c, k=k: (bread(c, 180+k*240, 920, 150), text(c, f'×{2**k}', 180+k*240, 1010, 44, '#FFD97A')))
    lab(s, 540, 370, 'theo Steve Hanke', .2, 34)
    ex(s, R=65, fy=F+200, pose='present', face='shock')

@shot(82, sfx='thump@.3 rise@.6')
def _(s):
    cr = S(s, 'night')
    year(s, '1946', 'Hungary')
    factory_stop(s, 300, 800, 380, .1)
    panel(s, 790, 650, 420, 340, 'chính phủ', 'cần tiền', 80, .5, '#FFD97A')
    lab(s, 540, 940, 'sản xuất vừa bị chiến tranh tàn phá', .3, 40)
    ex(s, pose='present')

@shot(83, sfx='thump@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: calendar(c, 540, 640, 440, 'ZIMBABWE', '2008'))
    head(s, 'câu chuyện thứ ba', .05, 290, 48)
    ex(s, pose='point_up')

@shot(84, sfx='fall@.25 coins@.65')
def _(s):
    s.cam(1.0, 1.08); drought_field(s); cr = s.cr
    head(s, 'nông nghiệp sụp đổ', .1, 300, 50, '#C8202C')
    for k in range(5):
        v = (s.u*1.2+k/5) % 1
        if s.u > .5: obj(s, lambda c, v=v, k=k: note(c, 160+k*190, mix(430, 900, v), 150, rot=math.sin(v*6+k)*.6), .1)
    act(s, VA, 300, F+90, 130, 'sad', 'shrug'); act(s, OFFICIAL, 800, F+90, 130, 'worry', 'hold')

def drought_field(s):
    cr = s.cr
    grad(cr, -500, 1360, '#E8A858', '#F4DCA0'); floor(cr, 1360, '#B8925A', '#8A6A40', False)
    for k in range(9):
        x = 80+k*120; line(cr, [(x, 1340), (x, 1230), (x+44, 1200)], '#8A6A2A', 10); line(cr, [(x, 1260), (x-38, 1225)], '#8A6A2A', 9)

@shot(85, sfx='rise@.2 thump@.7')
def _(s):
    cr = S(s, 'night')
    year(s, 'đỉnh tháng 11/2008', 'Zimbabwe')
    price(s, [1, 1.3, 1.8, 2.6, 4, 7, 12, 22], s.ramp(.1, .75), c='#FF6A5A', lo=0, hi=22)
    lab(s, 540, 1010, 'lạm phát (đường minh họa)', .3, 34)
    ex(s, R=68, fy=F+195, pose='point_up', face='shock')

@shot(86, sfx='pop@.3 fall@.7')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 500, .1, lambda c: note(c, 540, 500, 760, '#C8E0A0', '100.000.000.000.000'))
    lab(s, 540, 720, 'một trăm nghìn tỷ đô la Zimbabwe', .3, 38)
    put(s, 540, 870, .65, lambda c: bread(c, 540, 870, 250)); cross_mark(cr, 720, 830, 60, s.at(.8))
    head(s, 'gần như không mua nổi ổ bánh mì', .65, 290, 42, '#C8202C')
    ex(s, R=68, fy=F+195, pose='shrug', face='wow')

@shot(87, sfx='thump@.3 coins@.55')
def _(s):
    cr = S(s, 'wine')
    year(s, '2009', 'Zimbabwe')
    put(s, 290, 620, .05, lambda c: note(c, 290, 620, 360, '#C8C8C0', 'nội tệ')); cross_mark(cr, 290, 620, 110, s.at(.3))
    put(s, 790, 620, .5, lambda c: coin(c, 790, 620, 170, '$'))
    lab(s, 790, 850, 'dùng ngoại tệ', .6, 44, '#1C7A44')
    red(s, 'không còn ai tin đồng nội tệ', .75, 970, 44)
    ex(s, pose='present')

@shot(88, sfx='pop@.2 pop@.35 pop@.5')
def _(s):
    cr = S(s, 'night')
    head(s, 'điểm chung của cả ba', .02, 270, 50)
    for k, (nm, y_) in enumerate((('Đức', '1923'), ('Hungary', '1946'), ('Zimbabwe', '2008'))):
        x = 200+k*340
        put(s, x, 450, .1+k*.12, lambda c, x=x, nm=nm, y_=y_: calendar(c, x, 450, 260, nm, y_))
        factory_stop(s, x, 800, 260, .45+k*.1)
    lab(s, 540, 920, 'sản xuất tê liệt đúng lúc in nhanh nhất', .7, 36, '#C8202C')
    ex(s, R=75, fy=F+185, pose='point_up', face='serious')

@shot(89, sfx='rise@.2 fall@.6')
def _(s):
    cr = S(s, 'wine')
    a, b = s.ramp(.1, .45), s.ramp(.55, .85)
    put(s, 300, 700, 0, lambda c: bar(c, 300, 920, 300, 220+340*a, '#E8A23A', 'tiền'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 920, 300, 400-280*b, '#3F8A5A', 'hàng'))
    head(s, 'tiền tăng, hàng giảm', .1, 270, 52)
    ex(s, R=68, fy=F+195, pose='present')

@shot(90, sfx='thump@.25')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 450, 0, lambda c: text(c, 'TIỀN', 540, 480, 130, '#FFCE3C'))
    obj(s, lambda c: line(c, [(240, 600), (840, 600)], '#FFFFFF', 20))
    put(s, 540, 760, 0, lambda c: text(c, 'HÀNG', 540, 790, 130, '#8FE8B0'))
    line(cr, [(200, 330), (520, 560), (470, 640), (900, 900)], '#FF3A3A', 24, s.at(.3))
    red(s, 'phép chia sụp đổ', .5, 970, 56)
    ex(s, R=68, fy=F+195, pose='shrug', face='shock')

# ---------------------------------------------------------------- Vietnam (91-104)
@shot(91, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    head(s, 'câu chuyện không chỉ ở nước ngoài', .1, 300, 42, '#C8202C')
    ex(s, R=135, fy=F+60, pose='point_up', face='serious')

@shot(92, sfx='pop@.3 ding@.65')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 540, 620, .1, lambda c: calendar(c, 540, 620, 420, 'VIỆT NAM', '1985'))
    lab(s, 540, 920, 'tổng điều chỉnh giá, lương, tiền · đổi tiền', .5, 36, '#C8202C')
    ex(s, pose='present')

@shot(93, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 480, 760, 200, 'mục tiêu: chặn lạm phát', .05, '#2A6A4A', size=52)
    card_txt(s, 540, 780, 760, 200, 'kết quả: NGƯỢC LẠI', .55, '#8A2A30', size=56)
    arrow(cr, (540, 590), (540, 670), '#FFD97A', 28, s.ramp(.35, .55))
    ex(s, pose='shrug', face='serious')

@shot(94, sfx='rise@.25 fall@.65')
def _(s):
    cr = S(s, 'night')
    put(s, 300, 700, 0, lambda c: bar(c, 300, 920, 300, 200+360*s.ramp(.1, .5), '#E8A23A', 'tiền phát hành'))
    put(s, 780, 700, 0, lambda c: bar(c, 780, 920, 300, 190, '#3F8A5A', 'hàng hóa'))
    line(cr, [(130, 640), (470, 640)], '#FFFFFF', 8, s.at(.4), [22, 16]); lab(s, 300, 690, 'kế hoạch', .45, 32)
    head(s, 'phát hành vượt xa kế hoạch', .1, 270, 46, '#C8202C')
    ex(s, R=68, fy=F+195, pose='point_up')

@shot(95, sfx='rise@.3 ding@.75')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 420, .1, lambda c: calendar(c, 540, 420, 260, 'NĂM', '1986'))
    panel(s, 540, 760, 760, 320, 'lạm phát (cách tính thường trích dẫn)', '≈ 775%', 140, .4, '#FF8A6A')
    ex(s, pose='point_up', face='wow')

@shot(96, sfx='fall@.3 fall@.6')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    head(s, 'tiền lương mất giá từng tháng', .1, 310, 46, '#C8202C')
    act(s, LAN, 330, F+40, 150, 'sad', 'hold')
    bills(s, 330, F-180, 3 if s.u < .4 else 2 if s.u < .7 else 1, 190, 0, 'lương')
    act(s, VA, 800, F+40, 145, 'worry', 'think')

@shot(97, sfx='pop@.35 pop@.55 pop@.75')
def _(s):
    s.cam(1.0, 1.08); past_market(s); cr = s.cr
    head(s, 'khan hiếm, đổ xô đổi tiền', .05, 290, 46)
    act(s, WOMAN, 540, F+90, 130, 'worry', 'hold')
    for k, (x, t) in enumerate(((210, 'hàng hóa'), (540, 'vàng'), (870, 'ngoại tệ'))):
        put(s, x, 620, .25+k*.2, lambda c, k=k, x=x: (box(c, x-110, 540, 220, 160, '#C8A060', 20, 8) if k == 0 else (gold_bar(c, x, 620, 230) if k == 1 else coin(c, x, 620, 100, '$'))))
        lab(s, x, 790, t, .3+k*.2, 38)

@shot(98, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); home(s, night=True); cr = s.cr
    head(s, 'ký ức in vào thói quen giữ vàng', .1, 310, 44, '#8A6A1A')
    act(s, LAN, 290, F+40, 145, 'calm', 'hold'); put(s, 290, F-190, .2, lambda c: gold_bar(c, 290, F-190, 180))
    act(s, DAUGHTER, 800, F+40, 135, 'happy', 'hold'); put(s, 800, F-170, .55, lambda c: ring(c, 800, F-175, 60))
    lab(s, 540, 450, 'cả hai thế hệ', .6, 40)

@shot(99, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 560, 0, lambda c: (box(c, 360, 500, 360, 220, '#8A90A8', 20, 9), text(c, 'máy in tốt hơn', 540, 625, 44, '#1C2438')))
    cross_mark(cr, 760, 450, 80, s.at(.35))
    card_txt(s, 540, 870, 760, 190, 'mà là cả một HỆ THỐNG', .65, '#2A6A4A', size=52)
    ex(s, pose='present')

@shot(100, sfx='pop@.1 pop@.4 pop@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'đổi mới kinh tế', .02, 280, 54, '#1C7A44')
    put(s, 230, 620, .15, lambda c: factory(c, 230, 700, 280)); lab(s, 230, 780, 'sản xuất', .2, 38)
    put(s, 540, 620, .4, lambda c: (box(c, 420, 620, 240, 60, '#9A6A3A', 8, 7), poly(c, [(410, 540), (670, 540), (640, 480), (440, 480)], '#C8303A', 8))); lab(s, 540, 780, 'thương mại', .45, 38)
    put(s, 850, 620, .65, lambda c: lock(c, 850, 660, 170)); lab(s, 850, 780, 'kiểm soát in tiền', .7, 34)
    ex(s, pose='point_up', face='glad')

@shot(101, sfx='fall@.3 ding@.75')
def _(s):
    cr = S(s, 'stage')
    head(s, 'đầu 1990s: còn hai con số', .05, 270, 46, '#1C7A44')
    price(s, [775, 360, 370, 95, 36, 67, 67, 18], s.ramp(.1, .75), [(0, '≈775% (1986)', -40), (7, 'hai con số', -40)], lo=0, hi=800)
    lab(s, 540, 1010, 'đường minh họa', .3, 32)
    ex(s, R=68, fy=F+195, pose='point_up', face='glad')

@shot(102, sfx='ding@.45')
def _(s):
    cr = S(s, 'plum')
    head(s, 'Luật Ngân sách nhà nước: bù bội chi bằng', .02, 280, 38)
    card_txt(s, 540, 500, 700, 200, 'vay trong nước', .35, '#2A5A8A', size=60)
    card_txt(s, 540, 780, 700, 200, 'vay nước ngoài', .65, '#2A6A4A', size=60)
    ex(s, pose='present')

@shot(103, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    head(s, 'bài học để thoát vòng xoáy', .05, 290, 48)
    card_txt(s, 540, 620, 700, 220, 'không chỉ là in ít hơn', .35, '#54506A', size=52)
    ex(s, pose='stop', face='serious')

@shot(104, sfx='rise@.2 ding@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'làm ra nhiều hơn', .05, 290, 56, '#1C7A44')
    loaves(s, 540, 450, 50, 84, 10, .1)
    put(s, 540, 880, .55, lambda c: icon_shield(c, 540, 870, 250, '#3A8AD0'))
    lab(s, 540, 1050, 'giữ vững niềm tin vào đồng tiền', .65, 40)

# ---------------------------------------------------------------- why the US and Japan survive (105-122)
def powers(s, y=640, a=.1):
    for k, (nm, sym) in enumerate((('Mỹ', '$'), ('Nhật Bản', '¥'), ('Châu Âu', '€'))):
        x = 200+k*340
        put(s, x, y, a+k*.15, lambda c, x=x, sym=sym: coin(c, x, y, 130, sym)); lab(s, x, y+190, nm, a+.05+k*.15, 40)

@shot(105, sfx='pop@.3 pop@.55')
def _(s):
    cr = S(s, 'stage')
    powers(s, 620, .2)
    head(s, 'in tiền nguy hiểm, vậy còn họ?', .05, 290, 44)
    ex(s, pose='think', face='think')

@shot(106, sfx='ding@.3')
def _(s):
    cr = S(s, 'night')
    powers(s, 620, 0)
    head(s, 'tạo rất nhiều tiền', .02, 280, 46); lab(s, 540, 960, 'mà không siêu lạm phát?', .4, 46, '#C8202C')
    ex(s, pose='shrug', face='wow')

@shot(107, sfx='pop@.3')
def _(s):
    cr = S(s, 'green')
    for k in range(4):
        put(s, 180+k*240, 640, .1+k*.15, lambda c, k=k: (ell(c, 180+k*240, 640, 100, 100, '#FFCE3C', 9), text(c, str(k+1), 180+k*240, 675, 100, '#6A3A10')))
    head(s, 'có mấy lý do khác biệt', .02, 310, 50)
    ex(s, pose='point_up')

def reason(s, n, t):
    head(s, f'lý do {n}', .02, 270, 40, '#54506A')
    card_txt(s, 540, 410, 920, 140, t, .06, '#1C2438', '#FFD97A', 54)

@shot(108, sfx='ding@.5')
def _(s):
    cr = S(s, 'stage'); reason(s, 1, 'Nợ bằng chính đồng tiền mình')
    put(s, 540, 750, .3, lambda c: doc(c, 540, 750, 340, 'KHOẢN NỢ', ('ghi bằng $ / ¥',), 'NỘI TỆ', s.ramp(.55, .75)))
    ex(s, x=180, R=80, fy=F+160, pose='point_up')

@shot(109, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine'); reason(s, 1, 'Đức 1923: nợ thứ không in được')
    put(s, 290, 720, .3, lambda c: gold_bar(c, 290, 740, 340)); put(s, 790, 720, .5, lambda c: coin(c, 790, 720, 150, '$'))
    lab(s, 540, 950, 'bồi thường bằng vàng và ngoại tệ', .6, 40)
    ex(s, pose='shrug', face='serious')

@shot(110, sfx='coins@.4')
def _(s):
    cr = S(s, 'green'); reason(s, 1, 'Mỹ, Nhật: tạo được thứ mình nợ')
    put(s, 290, 720, .25, lambda c: coin(c, 290, 720, 170, '$')); put(s, 790, 720, .5, lambda c: coin(c, 790, 720, 170, '¥'))
    check_mark(cr, 460, 620, 60, s.at(.4)); check_mark(cr, 960, 620, 60, s.at(.65))
    ex(s, pose='present', face='glad')

@shot(111, sfx='thump@.55')
def _(s):
    cr = S(s, 'night'); reason(s, 1, 'Nợ ngoại tệ: in cũng vô ích')
    put(s, 290, 740, .1, lambda c: note(c, 290, 740, 360, label='nội tệ'))
    arrow(cr, (480, 740), (620, 740), '#FFD97A', 26, s.ramp(.25, .45))
    put(s, 800, 740, .3, lambda c: (coin(c, 800, 740, 150, '$')))
    cross_mark(cr, 550, 740, 80, s.at(.55))
    ex(s, pose='stop', face='serious')

@shot(112, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    reason(s, 2, 'THỂ CHẾ')
    ex(s, R=135, fy=F+60, pose='point_up')

@shot(113, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'stage'); reason(s, 2, 'Thể chế')
    panel(s, 290, 740, 440, 360, 'độc lập', 'khỏi chính trị', 56, .25, '#8FE8B0')
    panel(s, 790, 740, 440, 360, 'mục tiêu', 'lạm phát rõ', 62, .6, '#FFD97A')
    ex(s, pose='present')

@shot(114, sfx='rise@.25 thump@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CỤC DỰ TRỮ LIÊN BANG MỸ'); cr = s.cr
    head(s, 'tăng lãi mạnh, dù gây đau (2026)', .15, 270, 44, '#C8202C')
    a = s.ramp(.15, .55)
    panel(s, 760, 700, 400, 380, 'lãi suất', 'TĂNG', 100, .1, '#FF8A6A'); arrow(cr, (760, 800), (760, mix(800, 620, a)), k=a)
    act(s, OFFICIAL, 300, F-40, 140, 'serious', 'stop', yaw=20)

@shot(115, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); reason(s, 3, 'NIỀM TIN')
    put(s, 540, 750, .2, lambda c: icon_shield(c, 540, 750, 380, '#3A8AD0'))
    ex(s, pose='point_up', face='glad')

@shot(116, sfx='coins@.3 coins@.6')
def _(s):
    cr = S(s, 'night'); reason(s, 3, 'Cả thế giới muốn giữ')
    put(s, 540, 760, .05, lambda c: globe(c, 540, 760, 210, s.t))
    for k, sym in enumerate(('$', '€', '¥')):
        a = s.t*.9+k*math.tau/3; obj(s, lambda c, a=a, sym=sym: coin(c, 540+math.cos(a)*330, 760+math.sin(a)*150, 74, sym), .2)
    ex(s, R=75, fy=F+185, pose='present')

@shot(117, sfx='fall@.3')
def _(s):
    cr = S(s, 'stage'); reason(s, 3, 'Nhu cầu toàn cầu hấp thụ tiền mới')
    for k in range(5):
        v = (s.u*1.2+k/5) % 1; obj(s, lambda c, v=v, k=k: note(c, 160+k*190, mix(540, 740, v), 140, rot=math.sin(k+v*5)*.4), .1)
    put(s, 540, 880, 0, lambda c: globe(c, 540, 870, 130, s.t))
    ex(s, x=180, R=75, fy=F+185, pose='point_up')

@shot(118, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine'); reason(s, 3, 'Nước nhỏ, ít được tin: không có')
    put(s, 540, 750, .1, lambda c: note(c, 540, 750, 420, '#C8C8C0', 'nội tệ'))
    cross_mark(cr, 790, 640, 80, s.at(.45))
    ex(s, pose='shrug', face='serious')

@shot(119, sfx='pop@.25 pop@.4 pop@.55')
def _(s):
    cr = S(s, 'green'); reason(s, 4, 'Kinh tế lớn và đa dạng')
    for k in range(6):
        x, y = 230+(k % 3)*310, 660+(k//3)*240
        put(s, x, y, .15+k*.1, lambda c, k=k, x=x, y=y: thing(c, k, x, y))
    lab(s, 540, 1050, 'không phải nhập mọi thứ bằng ngoại tệ', .7, 36)

@shot(120, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, .15, lambda c: warn(c, 540, 690, 380))
    head(s, 'nhưng họ cũng không thoát hệ quả', .1, 300, 42, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(121, sfx='rise@.3 rise@.65')
def _(s):
    cr = S(s, 'stage')
    put(s, 290, 600, .05, lambda c: calendar(c, 290, 600, 360, 'LẠM PHÁT', '21–22'))
    put(s, 790, 600, .5, lambda c: calendar(c, 790, 600, 360, 'NÂNG LÃI', '2026'))
    arrow(cr, (490, 600), (590, 600), '#FFD97A', 26, s.ramp(.35, .5))
    ex(s, pose='point_up')

@shot(122, sfx='coins@.3')
def _(s):
    cr = S(s, 'plum')
    head(s, 'tạo tiền luôn có một cái giá', .05, 290, 48, '#C8202C')
    for k, t in enumerate(('chậm hơn', 'mềm hơn', 'dạng khác')):
        card_txt(s, 540, 450+k*200, 620, 150, t, .25+k*.22, '#54506A', size=56)
    ex(s, R=72, fy=F+190, pose='present')

# ---------------------------------------------------------------- three limits (123-140)
LIMITS = ('sản xuất', 'niềm tin', 'ngoại thương')

def limit(s, n):
    head(s, f'giới hạn {n}', .02, 270, 40, '#C8202C')
    card_txt(s, 540, 410, 760, 140, LIMITS[n-1].upper(), .05, '#1C2438', '#FFD97A', 62)

@shot(123, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'ba giới hạn cơ bản', .05, 300, 54)
    for k, t in enumerate(LIMITS): card_txt(s, 540, 450+k*200, 700, 160, f'{k+1}. ?', .3+k*.2, '#54506A', size=64)
    ex(s, R=75, fy=F+185, pose='point_up')

@shot(124, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); limit(s, 1)
    put(s, 540, 760, .2, lambda c: factory(c, 540, 930, 430))
    ex(s, pose='present')

@shot(125, sfx='pop@.3')
def _(s):
    cr = S(s, 'green'); limit(s, 1)
    put(s, 540, 700, .1, lambda c: ticket(c, 540, 700, 640))
    lab(s, 540, 940, 'tiền chỉ là phiếu đòi hàng', .4, 44)
    ex(s, pose='point_up')

@shot(126, sfx='rise@.4')
def _(s):
    cr = S(s, 'wine'); limit(s, 1)
    put(s, 290, 750, 0, lambda c: bar(c, 290, 940, 260, 260, '#3F8A5A', 'hàng'))
    put(s, 540, 750, 0, lambda c: bar(c, 540, 940, 260, 200+200*s.ramp(.1, .4), '#E8A23A', 'phiếu'))
    put(s, 790, 750, 0, lambda c: bar(c, 790, 940, 260, 200+220*s.ramp(.45, .8), '#E8502A', 'giá'))
    ex(s, R=65, fy=F+200, pose='present')

@shot(127, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage'); limit(s, 2)
    put(s, 540, 760, .2, lambda c: icon_shield(c, 540, 760, 400, '#3A8AD0'))
    ex(s, pose='point_up')

@shot(128, sfx='ding@.35')
def _(s):
    cr = S(s, 'plum'); limit(s, 2)
    put(s, 540, 750, .1, lambda c: note(c, 540, 750, 640, label='LỜI HỨA'))
    ex(s, pose='present', face='think')

@shot(129, sfx='coins@.3 coins@.6')
def _(s):
    cr = S(s, 'night'); limit(s, 2)
    act(s, VA, 230, 1010, 100, 'worry', 'give')
    for k in range(4):
        v = (s.u*2+k/4) % 1; obj(s, lambda c, v=v, k=k: note(c, mix(330, 660, v), 800-math.sin(v*math.pi)*160, 130, rot=v*5), .1)
    put(s, 830, 700, .5, lambda c: gold_bar(c, 830, 720, 280))
    lab(s, 830, 860, 'vàng', .55, 40)
    ex(s, x=900, R=68, fy=F+195, pose='present')

@shot(130, sfx='rise@.5 thump@.75')
def _(s):
    cr = S(s, 'wine'); limit(s, 2)
    put(s, 230, 720, .05, lambda c: coin(c, 230, 720, 120, '$')); put(s, 540, 720, .2, lambda c: (box(c, 420, 640, 240, 170, '#C8A060', 24, 8), text(c, 'HÀNG', 540, 745, 58, '#4A2A10')))
    for k in range(3): arrow(cr, (820, 860-k*110), (960, 760-k*110), '#FF6A5A', 24, s.ramp(.3+k*.15, .55+k*.15))
    red(s, 'lời tiên tri tự thành sự thật', .65, 970, 44)
    ex(s, pose='shrug', face='serious')

@shot(131, sfx='thump@.4')
def _(s):
    cr = S(s, 'night')
    year(s, 'bỏ đồng nội tệ', 'Zimbabwe')
    put(s, 540, 660, 0, lambda c: note(c, 540, 660, 620, '#C8C8C0', 'đô la Zimbabwe')); cross_mark(cr, 540, 660, 190, s.at(.45))
    ex(s, pose='present')

@shot(132, sfx='scratch@.55')
def _(s):
    cr = S(s, 'stage')
    year(s, '2018', 'Venezuela')
    put(s, 540, 640, .1, lambda c: note(c, 540, 640, 760, '#C8E0A0', '1 00000' if s.u < .6 else '1'))
    cross_mark(cr, 620, 640, 90, s.at(.5) if s.u < .65 else 0)
    lab(s, 540, 920, 'cắt năm số 0 khỏi đồng bolivar', .45, 42)
    ex(s, pose='point_up')

@shot(133, sfx='rise@.3 ding@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'Quỹ Tiền tệ Quốc tế (IMF) dự báo', .05, 290, 42)
    panel(s, 540, 640, 800, 400, 'lạm phát có thể tới', '1.000.000%', 130, .4, '#FF8A6A')
    ex(s, pose='point_up', face='shock')

@shot(134, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); limit(s, 3)
    put(s, 540, 750, .15, lambda c: (sea(c, s.t, 860), boat(c, mix(200, 700, s.u), 840, 340, False), box(c, mix(200, 700, s.u)-90, 700, 180, 90, '#E8A23A', 8, 7)))
    ex(s, pose='present')

@shot(135, sfx='thump@.55')
def _(s):
    cr = S(s, 'stage'); limit(s, 3)
    put(s, 300, 720, .1, lambda c: (box(c, 170, 660, 260, 180, '#C8A060', 20, 8), text(c, 'NHẬP', 300, 775, 56, '#4A2A10')))
    put(s, 790, 720, .3, lambda c: coin(c, 790, 720, 150, '$'))
    cross_mark(cr, 920, 600, 60, s.at(.6)); lab(s, 790, 940, 'không in được', .65, 40, '#C8202C')
    ex(s, pose='point_up', face='serious')

@shot(136, sfx='fall@.2 rise@.55')
def _(s):
    cr = S(s, 'night'); limit(s, 3)
    a, b = s.ramp(.1, .4), s.ramp(.5, .8)
    put(s, 290, 720, 0, lambda c: coin(c, 290, mix(660, 800, a), 120, 'nội', '#C8D8F0'))
    put(s, 780, 720, 0, lambda c: bar(c, 780, 940, 320, 180+240*b, '#E8502A', 'giá hàng nhập'))
    ex(s, R=70, fy=F+195, pose='present')

@shot(137, sfx='thump@.3 thump@.65')
def _(s):
    s.cam(1.0, 1.1); street(s, night=True); cr = s.cr
    head(s, 'giới hạn phụ: chính trị', .05, 300, 46, '#C8202C')
    lab(s, 540, 430, 'người nghèo mất nhiều nhất → bất ổn', .4, 38)
    for k, who in enumerate((VA, LAN, MAN, VB)):
        act(s, who, 150+k*260, F+60, 105, 'serious', 'cheer' if k % 2 else 'point_up', seed=k)

@shot(138, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: note(c, 540, 640, 560, label='tiền mới'))
    check_mark(cr, 850, 480, 90, s.at(.5))
    head(s, 'không phải: không bao giờ được in', .1, 300, 42)
    ex(s, pose='shrug', face='glad')

@shot(139, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    put(s, 540, 660, .1, lambda c: (buoy(c, 540, 660, 260),))
    head(s, 'khủng hoảng: công cụ cần thiết', .2, 300, 46, '#1C7A44')
    ex(s, pose='present')

@shot(140, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 480, 760, 200, 'vượt qua cơn sốc', .05, '#2A6A4A', size=60); check_mark(cr, 950, 400, 60, s.at(.25))
    card_txt(s, 540, 780, 760, 200, 'con đường làm giàu', .45, '#8A2A30', size=60); cross_mark(cr, 950, 700, 55, s.at(.65))
    ex(s, pose='point_up', face='serious')

# ---------------------------------------------------------------- back to the village (141-156)
@shot(141, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); village(s)
    tam(s, 540, F+40, 170, 'calm', 'wave', walk=(-160, 0, .45))
    head(s, 'quay lại với ông Tâm', .2, 450, 50)

@shot(142, sfx='thump@.5')
def _(s):
    s.cam(1.15, 1.28, 540, 920); village(s)
    tam(s, 540, F, 175, 'sad', 'think')
    head(s, 'vài tháng sau: nhận ra sai lầm', .2, 560, 40)

@shot(143, sfx='fall@.3')
def _(s):
    s.cam(1.0, 1.1); village(s); stall(s, 540, 1000)
    loaves(s, 540, 860, 24, 70, 8)
    act(s, VA, 160, F+100, 120, 'sad', 'shrug'); tam(s, 870, F+100, 120, 'sad', 'hang')
    head(s, 'làng không giàu lên', .2, 420, 52, '#C8202C')

@shot(144, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); village(s)
    tam(s, 320, F+40, 155, 'sad' if s.u < .5 else 'calm', 'hang')
    ex(s, x=780, fy=F+40, R=140, pose='explain', face='glad')
    head(s, 'nhiều chính phủ thật cũng từng mắc', .3, 450, 40)

@shot(145, sfx='ding@.55')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 620, .1, lambda c: (bread(c, 540, 640, 480), qmark(c, 540, 520, 180)))
    head(s, 'làm sao làm ra NHIỀU bánh hơn?', .45, 300, 46, '#1C7A44')
    tam(s, 540, F+110, 112, 'glad', 'point_up')

def well_(c): well(c, 290, 600, 240, .7, 0)

@shot(146, sfx='pop@.1 pop@.3 pop@.55 pop@.8')
def _(s):
    cr = S(s, 'green')
    put(s, 290, 520, .02, lambda c: well(c, 290, 620, 250, .7, s.t)); lab(s, 290, 690, 'đào giếng', .05, 40)
    put(s, 790, 520, .22, lambda c: (box(c, 660, 430, 120, 180, '#3A8AD0', 8, 7), box(c, 800, 430, 120, 180, '#E8A23A', 8, 7))); lab(s, 790, 690, 'dạy nghề', .25, 40)
    put(s, 290, 880, .45, lambda c: (poly(c, [(170, 960), (250, 780), (330, 780), (410, 960)], '#8A8078', 8), line(c, [(290, 800), (290, 940)], '#FFFFFF', 10, 1, [30, 20]))); lab(s, 290, 1020, 'mở đường', .48, 40)
    put(s, 790, 880, .7, lambda c: icon_shield(c, 790, 870, 190, '#6A4A8A')); lab(s, 790, 1020, 'luật công bằng', .73, 40)
    tam(s, 540, F+180, 75, 'glad', 'present')

@shot(147, sfx='rise@.4 ding@.75')
def _(s):
    s.cam(1.0, 1.1); village(s); cr = s.cr
    loaves(s, 540, 560, int(10+30*s.ramp(.3, .8)), 86, 8)
    tam(s, 300, F+60, 135, 'happy', 'present'); act(s, SELLER, 800, F+60, 135, 'happy', 'cheer')
    head(s, 'chậm hơn, nhưng làm giàu thật', .2, 330, 44, '#1C7A44')

@shot(148, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'ba điều mang theo', .02, 300, 54)
    for k in range(3): panel(s, 220+k*320, 640, 270, 340, 'điều', str(k+1), 170, .2+k*.2)
    ex(s, pose='point_up', face='glad')

@shot(149, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    head(s, '1. của cải thật', .02, 270, 46, '#1C7A44')
    for k, (i, t) in enumerate(((0, 'hàng hóa'), (3, 'dịch vụ'), (5, 'năng suất'))):
        x = 200+k*340
        put(s, x, 620, .1+k*.15, lambda c, x=x, i=i: thing(c, i, x, 620)); lab(s, x, 800, t, .15+k*.15, 40)
    lab(s, 540, 960, 'không phải số tiền in ra', .65, 44, '#C8202C')
    ex(s, R=72, fy=F+190, pose='present')

@shot(150, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    head(s, '2. in thêm tiền', .02, 270, 46)
    put(s, 540, 650, .1, lambda c: buoy(c, 540, 650, 240))
    lab(s, 540, 960, 'có thể giúp vượt khủng hoảng', .45, 44, '#1C7A44')
    ex(s, pose='present')

@shot(151, sfx='rise@.2 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'nhưng vượt giới hạn...', .02, 270, 46, '#C8202C')
    a = s.ramp(.1, .6)
    panel(s, 290, 620, 420, 360, 'giá', 'TĂNG', 100, .05, '#FF8A6A'); arrow(cr, (290, 710), (290, mix(710, 540, a)), k=a)
    act(s, LAN, 790, 850, 100, 'sad', 'hold')
    lab(s, 790, 940, 'người giữ tiền thiệt nhất', .65, 34)
    ex(s, R=72, fy=F+190, pose='point_up', face='serious')

@shot(152, sfx='pop@.3 pop@.45 pop@.6')
def _(s):
    cr = S(s, 'night')
    head(s, '3. an toàn hơn là nhờ', .02, 270, 46)
    for k, t in enumerate(('thể chế', 'niềm tin', 'quy mô nền kinh tế')):
        card_txt(s, 500, 420+k*180, 700, 140, t, .15+k*.18, '#2A5A8A', size=54); check_mark(cr, 930, 420+k*180, 45, s.at(.25+k*.18))
    lab(s, 540, 970, 'không phải nhờ máy in', .72, 44, '#C8202C')
    ex(s, R=68, fy=F+195, pose='stop')

@shot(153, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    put(s, 540, 800, .1, lambda c: safe(c, 540, 940, 460, s.ramp(.25, .55)))
    head(s, 'giữ dự trữ ngoại tệ và vàng', .4, 270, 46, '#8A6A1A')
    ex(s, x=880, R=80, fy=F+160, pose='point_l')

@shot(154, sfx='ding@.3')
def _(s):
    cr = S(s, 'night')
    obj(s, lambda c: sea(c, s.t, 880, amp=50))
    put(s, 540, 620, .1, lambda c: icon_shield(c, 540, 620, 360, '#3A8AD0'))
    put(s, 540, 640, .25, lambda c: note(c, 540, 650, 240, label='₫'))
    head(s, 'bảo vệ lòng tin khi có sóng gió', .3, 290, 44)
    ex(s, pose='present')

@shot(155, sfx='pop@.3 ding@.6')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'stage'); cr = s.cr
    put(s, 540, 640, .1, lambda c: (safe(c, 540, 830, 360, 0), qmark(c, 820, 560, 200)))
    head(s, 'DỰ TRỮ NGOẠI HỐI là gì?', .15, 290, 52, '#C8202C')
    ex(s, pose='think', face='think')

@shot(156, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, TAM, '$ ?')
    lab(s, 540, 960, 'vì sao quốc gia nào cũng cần dự trữ?', .3, 38, '#C8202C')

outro(shot, 157, EXPERT, TAM)
