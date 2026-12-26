"""ep36 beats 75-135."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep36 import THANH, thanh, store, price

def costs(s, n, a=0.):
    for k, t in enumerate(('chi phí cơ hội', 'chênh lệch mua bán', 'chênh lệch thế giới', 'cất giữ, an ninh')[:n]):
        card_txt(s, 540, 420+k*155, 760, 125, f'{k+1}. {t}', a if k == n-1 else 0, '#8A2A30' if k == n-1 else '#54506A', size=46)

# ---------------------------------------------------------------- hidden costs (75-91)
@shot(75, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (gold_bar(c, 540, 680, 420), doc(c, 800, 520, 200, 'CHI PHÍ')))
    head(s, 'những chi phí ít khi tính đến', .2, 290, 46, '#C8202C')
    ex(s, pose='point_up')

@shot(76, sfx='thump@.2')
def _(s):
    cr = S(s, 'wine')
    costs(s, 1, .1)
    ex(s, pose='present')

@shot(77, sfx='pop@.3 pop@.6')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 650, 0, lambda c: gold_bar(c, 540, 680, 440))
    card_txt(s, 290, 420, 320, 130, 'lãi', .2, '#54506A', size=56); cross_mark(cr, 440, 370, 50, s.at(.4))
    card_txt(s, 790, 420, 320, 130, 'cổ tức', .5, '#54506A', size=56); cross_mark(cr, 940, 370, 50, s.at(.7))
    head(s, 'vàng không sinh ra gì', .05, 270, 46)
    ex(s, pose='shrug')

@shot(78, sfx='coins@.3 coins@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'mỗi năm giữ vàng = một năm bỏ lãi', .05, 270, 40)
    for k in range(3):
        x = 220+k*320
        put(s, x, 520, .15+k*.2, lambda c, x=x, k=k: calendar(c, x, 520, 250, 'NĂM', str(k+1)))
        put(s, x, 820, .3+k*.2, lambda c, x=x: (coin(c, x-40, 820, 60, '₫'), coin(c, x+40, 850, 60, '₫'))); cross_mark(cr, x+80, 760, 40, s.at(.4+k*.2))
    lab(s, 540, 970, 'lãi tiền gửi, trái phiếu', .55, 38)
    ex(s, R=75, fy=F+180, pose='present')

@shot(79, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='LÃI SUẤT 2026: CAO'); cr = s.cr
    a = s.ramp(.2, .7)
    put(s, 400, 800, 0, lambda c: bar(c, 400, 940, 300, 140+300*a, '#E8502A', ''))
    text(cr, 'chi phí cơ hội', 400, 995, 40, '#1C2438')
    arrow(cr, (660, 900), (660, 560), k=a)
    ex(s, x=850, R=100, fy=F+100, pose='point_up', face='serious')

@shot(80, sfx='thump@.2')
def _(s):
    cr = S(s, 'wine')
    costs(s, 2, .1)
    ex(s, pose='present')

@shot(81, sfx='pop@.3 pop@.55')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='VÀNG MIẾNG SJC'); cr = s.cr
    panel(s, 300, 640, 420, 340, 'tiệm mua vào', 'giá thấp', 70, .25, '#FF8A6A')
    panel(s, 780, 640, 420, 340, 'tiệm bán ra', 'giá cao', 70, .45, '#8FE8B0')
    red(s, 'chênh ≈ 4 triệu / lượng', .65, 920, 50)
    act(s, CLERK, 540, F+120, 105, 'calm', 'present')

@shot(82, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, 0, lambda c: ell(c, 540, 640, 260, 260, '#FFCE3C', 10))
    c0 = s.ramp(.1, .4)
    if c0 > .01:
        cr.new_sub_path(); cr.move_to(540, 640); cr.arc(540, 640, 260, -math.pi/2, -math.pi/2+math.tau*.03*3*c0); cr.close_path(); col(cr, '#E8303A'); cr.fill_preserve(); col(cr, INK); cr.set_line_width(8); cr.stroke()
    head(s, '≈ 3% giá trị', .2, 300, 60, '#C8202C'); lab(s, 540, 980, 'mua xong đã lỗ phần này', .5, 40)
    thanh(s, 180, F+140, 100, 'worry', 'think')

@shot(83, sfx='thump@.2')
def _(s):
    cr = S(s, 'wine')
    costs(s, 3, .1)
    ex(s, pose='present')

@shot(84, sfx='rise@.3 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'trong nước cao hơn quy đổi thế giới', .05, 270, 40)
    put(s, 540, 650, 0, lambda c: (bar(c, 300, 900, 300, 380, '#3A8AD0', 'thế giới quy đổi'), bar(c, 780, 900, 300, 380+140*s.ramp(.2, .5), '#C8922A', 'trong nước')))
    line(cr, [(450, 520), (630, 520)], '#FF6A5A', 12, s.at(.45), [20, 14])
    red(s, '10 đến hơn 20 triệu / lượng', .55, 1020, 44)
    thanh(s, 540, F+185, 72, 'worry', 'hang', look=(0, -1))

@shot(85, sfx='fall@.3')
def _(s):
    cr = S(s, 'wine')
    v = s.ramp(.2, .75)
    put(s, 540, 650, 0, lambda c: (bar(c, 300, 900, 300, 380, '#3A8AD0', 'thế giới quy đổi'), bar(c, 780, 900, 300, 520-130*v, '#C8922A', 'trong nước')))
    arrow(cr, (980, 390), (980, 520), k=v)
    head(s, 'phần chênh có thể CO LẠI', .1, 270, 48, '#C8202C')
    ex(s, R=72, fy=F+185, pose='point_up', face='serious')

@shot(86, sfx='thump@.2')
def _(s):
    cr = S(s, 'wine')
    costs(s, 4, .1)
    ex(s, R=85, fy=F+150, pose='present')

@shot(87, sfx='thump@.35')
def _(s):
    s.cam(1.0, 1.1); room(s, 'night'); cr = s.cr
    put(s, 290, 900, 0, lambda c: safe(c, 290, 960, 360, s.ramp(.2, .5)))
    obj(s, lambda c: thief(c, mix(1200, 750, s.ramp(.1, .6)), 1050, .85))
    head(s, 'giữ trong nhà: rủi ro mất cắp', .15, 330, 46, '#C8202C')
    thanh(s, 540, F+170, 80, 'shock', 'shock')

@shot(88, sfx='coins@.45')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG'); cr = s.cr
    put(s, 420, 750, 0, lambda c: (safe(c, 420, 920, 400), lock(c, 420, 720, 90)))
    for k in range(3):
        v = (s.u*1.3+k/3) % 1
        if s.u > .3: obj(s, lambda c, v=v: coin(c, mix(900, 640, v), 760, 48, '₫'), .1)
    head(s, 'gửi ngân hàng: trả phí', .2, 580, 48)
    thanh(s, 850, F+40, 112, 'flat', 'give', yaw=-20)

@shot(89, sfx='pop@.25 fall@.65')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='TIỆM VÀNG', counter=False); cr = s.cr
    put(s, 290, 660, .05, lambda c: (necklace(c, 290, 560, 260), ring(c, 290, 820, 70)))
    lab(s, 290, 930, 'vàng trang sức', .15, 38)
    panel(s, 760, 620, 400, 300, 'tiền công', 'mất', 100, .4, '#FF8A6A')
    lab(s, 760, 870, 'bán lại thường không lấy được', .65, 30)
    ex(s, pose='point_up')

@shot(90, sfx='thump@.3 thump@.55')
def _(s):
    cr = S(s, 'night')
    for k, t in enumerate(('cơ hội', 'mua bán', 'chênh thế giới', 'cất giữ')):
        card_txt(s, 540, 800-k*125, 620, 110, t, k*.1, '#54506A', size=44)
    head(s, 'ngắn hạn: giữ vàng khá ĐẮT', .5, 270, 46, '#C8202C')
    thanh(s, 540, F+160, 90, 'worry', 'carry')

@shot(91, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    head(s, 'hợp hơn với mục tiêu DÀI HẠN', .05, 290, 46, '#1C7A44')
    timeline(s, ('1', '5', '10+'), 540, .15)
    arrow(cr, (150, 750), (930, 750), '#FFD97A', 30, s.ramp(.3, .7))
    lab(s, 540, 880, 'biết trước: giữ để làm gì', .6, 44)
    ex(s, pose='present', face='glad')

# ---------------------------------------------------------------- Vietnam (92-100)
@shot(92, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    head(s, 'Việt Nam có đặc điểm riêng', .1, 320, 48, '#C8202C')
    put(s, 540, 620, .3, lambda c: gold_bar(c, 540, 620, 300))
    ex(s, R=130, fy=F+80, pose='point_up')

@shot(93, sfx='pop@.3 pop@.55 pop@.75')
def _(s):
    cr = S(s, 'stage')
    head(s, 'vàng tính bằng đồng', .05, 280, 48)
    put(s, 540, 500, .1, lambda c: (gold_bar(c, 540, 500, 300), coin(c, 760, 500, 70, '₫', '#F4A23C')))
    for k, x in enumerate((230, 540, 850)):
        arrow(cr, (x, 800), (mix(x, 540, .6), 610), '#FFD97A', 20, s.ramp(.25+k*.2, .45+k*.2))
        put(s, x, 900, .25+k*.2, lambda c, x=x, k=k: (ell(c, x, 900, 110, 110, ('#3A8AD0', '#3F8A5A', '#8A4A8A')[k], 8), text(c, str(k+1), x, 930, 90, '#FFFFFF')))
    ex(s, R=72, fy=F+190, pose='present')

@shot(94, sfx='pop@.1 pop@.4 pop@.7')
def _(s):
    cr = S(s, 'green')
    for k, t in enumerate(('1. giá vàng thế giới (USD)', '2. tỷ giá USD / đồng', '3. chênh lệch trong nước')):
        card_txt(s, 540, 440+k*210, 880, 160, t, .05+k*.3, ('#2A5A8A', '#2A6A4A', '#6A3A6A')[k], size=48)
    ex(s, pose='point_up')

@shot(95, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    put(s, 340, 650, 0, lambda c: coin(c, 340, mix(600, 700, s.ramp(.3, .7)), 160, '₫', '#F4A23C'))
    put(s, 780, 620, 0, lambda c: coin(c, 780, mix(660, 580, s.ramp(.3, .7)), 140, '$'))
    head(s, 'đồng yếu ≈ 2% so với đô la (2026)', .1, 290, 42)
    ex(s, pose='present')

@shot(96, sfx='ding@.55')
def _(s):
    cr = S(s, 'stage')
    head(s, '→ vàng tính bằng đồng giảm ít hơn', .1, 270, 40)
    put(s, 540, 650, 0, lambda c: (bar(c, 320, 900, 300, 480*s.ramp(.15, .5), '#E8502A', 'vàng tính bằng đô la', 'giảm nhiều'), bar(c, 760, 900, 300, 380*s.ramp(.4, .75), '#C8922A', 'vàng tính bằng đồng', 'giảm ít hơn')))
    lab(s, 540, 1030, 'cột = mức giảm (minh họa)', .6, 32)
    ex(s, R=68, fy=F+195, pose='point_up')

@shot(97, sfx='rise@.4 rise@.65')
def _(s):
    cr = S(s, 'night')
    head(s, 'khi lạm phát cao, đồng nội tệ yếu', .05, 290, 42, '#C8202C')
    for k, (x, t) in enumerate(((300, 'giá cả'), (780, 'đô la'))):
        a = s.ramp(.25+k*.2, .65+k*.2)
        panel(s, x, 650, 420, 420, t, 'TĂNG', 100, .15+k*.2, '#FF8A6A')
        arrow(cr, (x, 730), (x, mix(730, 560, a)), '#FF6A5A', 34, a)
    ex(s, pose='present', face='serious')

@shot(98, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    put(s, 540, 620, .1, lambda c: (icon_shield(c, 540, 620, 340, '#8A6A3A'), gold_bar(c, 540, 660, 210)))
    act(s, WOMAN, 230, F+40, 135, 'happy', 'present', yaw=10); act(s, OLDMAN, 850, F+40, 135, 'happy', 'hang', yaw=-10)
    lab(s, 540, 300, 'kỳ vọng giữ sức mua → thói quen', .45, 38)

@shot(99, sfx='fall@.35 thump@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'nhưng 2026: lãi suất tăng, đô la mạnh', .05, 270, 38)
    price(s, [9, 8.6, 8.8, 7.4, 7, 5.8, 5], s.ramp(.25, .7), y=340, h=560)
    red(s, 'vàng giảm mạnh, lạm phát vẫn còn', .65, 990, 40)
    thanh(s, 180, F+170, 80, 'worry', 'cheek')

@shot(100, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    head(s, 'hai rủi ro không luôn đi cùng', .05, 300, 46)
    a = s.ramp(.2, .7)
    put(s, mix(470, 260, a), 650, .1, lambda c: (warn(c, mix(470, 260, a), 660, 240), text(c, 'lạm phát', mix(470, 260, a), 860, 40, '#FFFFFF')))
    put(s, mix(610, 820, a), 650, .1, lambda c: (coin(c, mix(610, 820, a), 640, 110, '$'), text(c, 'lãi & đô la', mix(610, 820, a), 860, 40, '#FFFFFF')))
    ex(s, pose='shrug')

# ---------------------------------------------------------------- how to think (101-117)
def guard(s, x=540, fy=1150, R=110, face='serious', pose='stop', **kw):
    act(s, BOSS, x, fy, R, face, pose, **kw)

@shot(101, sfx='ding@.2')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 700, 360))
    head(s, 'vậy chúng ta nên nghĩ gì?', .2, 290, 50)
    ex(s, R=105, fy=F+110, pose='think', face='think')

@shot(102, sfx='thump@.3')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'night'); cr = s.cr
    guard(s, 540, 1030, 100, 'serious', 'cross')
    put(s, 850, 750, .3, lambda c: icon_shield(c, 850, 750, 230, '#8A6A3A'))
    head(s, 'vàng: một vệ sĩ có tài riêng', .15, 290, 46, '#8A6A1A'); lab(s, 540, 400, 'không phải người bất tử', .65, 38)
    ex(s, R=70, fy=F+190, pose='point_up')

GOOD = ('lạm phát cao kéo dài', 'đồng tiền mất giá nặng', 'địa chính trị kéo dài', 'lãi suất thực thấp / âm')

def shield_list(s, items, start=0, c='#2A6A4A', mark=True):
    for k, t in enumerate(items):
        a = 0 if k < start else .15+(k-start)*.3
        card_txt(s, 500, 400+k*165, 780, 130, t, a, c, size=44)
        if mark: check_mark(s.cr, 950, 400+k*165, 45, s.at(a+.1))

@shot(103, sfx='ding@.2 ding@.5')
def _(s):
    cr = S(s, 'green')
    head(s, 'bảo vệ TỐT trước', .02, 270, 48, '#1C7A44')
    shield_list(s, GOOD[:2])
    guard(s, 540, 1110, 90, 'happy', 'present')
    ex(s, x=900, R=70, fy=F+190, pose='point_up')

@shot(104, sfx='ding@.2 ding@.5')
def _(s):
    cr = S(s, 'green')
    head(s, 'bảo vệ TỐT trước', 0, 270, 48, '#1C7A44')
    shield_list(s, GOOD, 2)
    ex(s, x=900, R=70, fy=F+190, pose='present')

@shot(105, sfx='thump@.3 thump@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'bảo vệ KÉM trước', .02, 270, 48, '#C8202C')
    for k, t in enumerate(('hoảng loạn thiếu tiền mặt', 'lãi suất thực cao + đô la mạnh')):
        card_txt(s, 500, 420+k*180, 800, 150, t, .15+k*.45, '#8A2A30', size=44); cross_mark(cr, 950, 420+k*180, 40, s.at(.25+k*.45))
    guard(s, 540, 1230, 85, 'worry', 'shrug')
    ex(s, x=900, R=70, fy=F+190, pose='present', face='serious')

@shot(106, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); goldshop(s, sign='TIỆM VÀNG'); cr = s.cr
    head(s, 'trước khi mua, hãy tự hỏi', .2, 440, 46)
    thanh(s, 330, F+40, 150, 'think', 'think')
    ex(s, x=780, fy=F+40, R=135, pose='point_l')

def question(s, n, t):
    head(s, f'câu hỏi {n}', .02, 270, 40, '#54506A')
    card_txt(s, 540, 420, 920, 150, t, .08, '#1C2438', '#FFD97A', 56)

@shot(107, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage'); question(s, 1, 'Bạn đang sợ điều gì?')
    put(s, 540, 760, .35, lambda c: qmark(c, 540, 860, 300))
    thanh(s, 180, F+140, 100, 'think', 'think')
    ex(s, x=840, R=90, fy=F+140, pose='point_up')

@shot(108, sfx='ding@.45')
def _(s):
    cr = S(s, 'green'); question(s, 1, 'Sợ lạm phát dài hạn?')
    put(s, 540, 740, .15, lambda c: gold_bar(c, 540, 760, 380))
    check_mark(cr, 790, 640, 80, s.at(.5)); lab(s, 540, 930, 'vàng có thể có vai trò', .55, 44, '#1C7A44')
    ex(s, pose='present', face='glad')

@shot(109, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine'); question(s, 1, 'Cần tiền mặt trong năm tới?')
    put(s, 540, 740, .15, lambda c: gold_bar(c, 540, 760, 380))
    warn(cr, 800, 660, 180*min(1, s.at(.5))) if s.at(.5) > .05 else None
    red(s, 'vàng rất rủi ro', .55, 940, 52)
    ex(s, pose='stop', face='serious')

@shot(110, sfx='click@.3')
def _(s):
    cr = S(s, 'stage'); question(s, 2, 'Bạn giữ trong bao lâu?')
    put(s, 540, 760, .25, lambda c: clockface_spin(c, 540, 760, 220, s.t*2))
    ex(s, pose='point_up')

@shot(111, sfx='rise@.4')
def _(s):
    cr = S(s, 'night'); question(s, 2, 'Càng ngắn càng đáng sợ')
    for k, (x, t, h) in enumerate(((270, 'vài tháng', 360), (540, 'vài năm', 230), (810, 'rất dài', 130))):
        put(s, x, 800, 0, lambda c, x=x, t=t, h=h, k=k: bar(c, x, 930, 200, h*s.ramp(.1+k*.2, .4+k*.2), ('#E8502A', '#E8A23A', '#3F8A5A')[k], t))
    lab(s, 540, 1030, 'rủi ro chi phí + biến động (minh họa)', .6, 32)
    ex(s, x=930, R=68, fy=F+195, pose='present')

@shot(112, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage'); question(s, 3, 'Vàng chiếm bao nhiêu tài sản?')
    pie(s, 540, 760, 230, .5*s.ramp(.2, .7)); qmark(cr, 540, 830, 190, s.at(.6), '#1C2438')
    ex(s, R=72, fy=F+190, pose='point_up')

@shot(113, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); question(s, 3, 'Một phần nhỏ')
    pie(s, 540, 740, 230, .15*s.ramp(.1, .45))
    put(s, 860, 820, .4, lambda c: buoy(c, 860, 820, 120))
    lab(s, 540, 1020, 'có thể là chiếc phao', .5, 46, '#1C7A44')
    ex(s, x=190, R=72, fy=F+190, pose='present', face='glad')

@shot(114, sfx='thump@.5')
def _(s):
    cr = S(s, 'wine'); question(s, 3, 'Toàn bộ tiết kiệm')
    pie(s, 540, 740, 230, s.ramp(.05, .45))
    red(s, 'là một canh bạc', .55, 1020, 54)
    thanh(s, 180, F+170, 80, 'worry', 'cheek')
    ex(s, x=900, R=70, fy=F+190, pose='stop', face='serious')

@shot(115, sfx='fall@.3')
def _(s):
    cr = S(s, 'night'); question(s, 4, 'Giá giảm 1/3, có chịu được?')
    price(s, [9, 8.4, 8.6, 7.4, 7.2, 6, 5.6], s.ramp(.15, .6), y=540, h=400)
    lab(s, 540, 1010, 'mà không phải bán', .6, 44)
    thanh(s, 180, F+170, 80, 'worry', 'think')
    ex(s, x=900, R=70, fy=F+190, pose='point_up')

@shot(116, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 620, 800, 220, 'LỜI KHUYÊN MUA / BÁN', .05, '#54506A', size=56)
    cross_mark(cr, 900, 490, 90, s.at(.35))
    red(s, 'đây không phải lời khuyên mua hay bán', .45, 920, 40)
    ex(s, face='serious', pose='stop')

@shot(117, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (doc(c, 540, 640, 440, 'TỰ HỎI', ('1. sợ điều gì?', '2. giữ bao lâu?', '3. bao nhiêu %?', '4. giảm 1/3 thì sao?')),))
    head(s, 'một cách đặt câu hỏi', .25, 270, 46)
    ex(s, pose='present', face='glad')

# ---------------------------------------------------------------- back to ong Thanh (118-127)
@shot(118, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); store(s); cr = s.cr
    thanh(s, 540, F+40, 170, 'calm', 'wave', walk=(-160, 0, .45))
    head(s, 'quay lại ông Thành', .2, 450, 50)

@shot(119, sfx='ding@.5')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: gold_bar(c, 540, 660, 420))
    check_mark(cr, 800, 500, 100, s.at(.5))
    head(s, 'tin vàng giữ giá trị: không sai', .2, 300, 44, '#1C7A44')
    thanh(s, 540, F+130, 108, 'calm', 'present')

@shot(120, sfx='thump@.3 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'ông sai ở hai chỗ', .02, 270, 48, '#C8202C')
    card_txt(s, 540, 470, 880, 170, '1. nghĩ vàng không thể giảm', .1, '#8A2A30', size=48)
    card_txt(s, 540, 690, 880, 170, '2. dồn ≈ 1 tỷ vào một lần mua', .45, '#8A2A30', size=48)
    lab(s, 540, 880, 'đúng lúc giá nóng nhất', .7, 42)
    thanh(s, 540, F+160, 92, 'sad', 'hang')

@shot(121, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'nếu dài hạn và không phải bán', .05, 290, 44)
    timeline(s, ('2026', '2030', '20··'), 560, .15)
    lab(s, 540, 880, 'một năm xấu chưa chắc là thất bại', .6, 40)
    thanh(s, 180, F+140, 100, 'think', 'think')
    ex(s, x=840, R=90, fy=F+140, pose='point_up')

@shot(122, sfx='fall@.15 rise@.5')
def _(s):
    cr = S(s, 'green')
    head(s, 'từng hồi phục, dù có khi rất lâu', .05, 270, 42)
    price(s, V, s.ramp(.1, .85), [(0, '1980', -40), (8, '2008', -40)], y=340, h=620, lo=150, hi=950)
    ex(s, R=72, fy=F+190, pose='present')

V = [850, 500, 380, 320, 420, 270, 260, 600, 900]

@shot(123, sfx='thump@.45')
def _(s):
    cr = S(s, 'night')
    head(s, 'nếu cần tiền trong 6 tháng', .05, 290, 48)
    put(s, 540, 620, .1, lambda c: calendar(c, 540, 620, 380, 'CẦN SAU', '6 th'))
    red(s, 'ông đã chọn sai công cụ', .5, 950, 52)
    thanh(s, 180, F+140, 100, 'shock', 'cheek')
    ex(s, x=840, R=90, fy=F+140, pose='present', face='serious')

@shot(124, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 700); classroom(s); cr = s.cr
    text(cr, 'BÀI HỌC', 540, 540, 110, '#F4F4E8')
    ex(s, R=130, fy=F+80, pose='point_up', face='glad')

@shot(125, sfx='thump@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 680, .05, lambda c: gold_bar(c, 540, 700, 420))
    put(s, 540, 450, .2, lambda c: qmark(c, 540, 500, 220))
    head(s, 'không tài sản nào an toàn', .1, 270, 46); lab(s, 540, 950, 'trong MỌI cuộc khủng hoảng', .5, 46, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(126, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'stage')
    panel(s, 300, 600, 440, 420, 'rủi ro này', 'an toàn', 80, .1, '#8FE8B0'); check_mark(cr, 300, 610, 70, s.at(.25))
    panel(s, 780, 600, 440, 420, 'rủi ro khác', 'nguy hiểm', 70, .5, '#FF8A6A'); warn(cr, 780, 630, 130*min(1, s.at(.65))) if s.at(.65) > .05 else None
    lab(s, 540, 910, 'cùng một tài sản', .7, 42)
    ex(s, pose='present')

@shot(127, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.12); store(s); cr = s.cr
    thanh(s, 540, F+40, 170, 'glad', 'chest')
    head(s, 'hiểu điều đó → không bị bất ngờ', .2, 450, 42, '#1C7A44')

# ---------------------------------------------------------------- teaser (128-131)
@shot(128, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.1); past_market(s); cr = s.cr
    put(s, 540, 620, .1, lambda c: (gold_bar(c, 540, 680, 360), coin(c, 540, 480, 120, '₫'), qmark(c, 800, 560, 180)))
    head(s, 'câu hỏi ở gốc rễ lịch sử vàng', .3, 290, 42)
    ex(s, pose='point_up')

@shot(129, sfx='pop@.3 fall@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'vì sao gắn tiền với vàng, rồi bỏ?', .05, 290, 42)
    put(s, 300, 640, .1, lambda c: gold_bar(c, 300, 660, 300)); put(s, 780, 640, .2, lambda c: note(c, 780, 640, 360, label='TIỀN'))
    a = s.ramp(.55, .8)
    line(cr, [(440, 640), (640, 640)], '#FFD97A', 22, 1-a, [26, 18])
    cross_mark(cr, 540, 640, 70, s.at(.65))
    ex(s, pose='shrug', face='think')

@shot(130, sfx='coins@.3 coins@.65')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    put(s, 540, 760, 0, lambda c: (box(c, 300, 640, 480, 280, '#8A90A8', 20, 9), box(c, 400, 560, 280, 100, '#54506A', 14, 8), text(c, 'MÁY IN TIỀN', 540, 800, 52, '#1C2438')))
    for k in range(7):
        v = (s.t*.7+k/7) % 1; obj(s, lambda c, v=v, k=k: note(c, 540+(k-3)*110*v*1.4, mix(590, 390, v), 150, rot=math.sin(s.t*3+k)*.5), .15)
    head(s, 'sao không in thật nhiều để giàu?', .1, 280, 42, '#C8202C')
    ex(s, R=75, fy=F+180, pose='shrug', face='wow')

@shot(131, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, THANH, 'IN?')
    lab(s, 540, 960, 'vì sao không thể tùy ý in tiền để giàu', .3, 36, '#C8202C')

outro(shot, 132, EXPERT, THANH)
