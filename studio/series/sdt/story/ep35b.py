"""ep35 beats 94-131."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep35 import LINH, linh

# ---------------------------------------------------------------- developing countries and Vietnam (94-104)
@shot(94, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .1, lambda c: (globe(c, 540, 640, 230, s.t), box(c, 620, 750, 300, 130, '#8A2A30', 20, 8), text(c, 'NỢ $', 770, 840, 64, '#FFFFFF')))
    head(s, 'một nước đang phát triển nợ đô la', .05, 310, 44)
    linh(s, 180, F+130, 105, 'think', 'think')

@shot(95, sfx='fall@.2 rise@.5')
def _(s):
    cr = S(s, 'wine')
    a, b = s.ramp(.15, .45), s.ramp(.5, .85)
    put(s, 290, 640, 0, lambda c: coin(c, 290, mix(540, 760, a), 130, 'nội', '#C8D8F0'))
    put(s, 780, 700, 0, lambda c: (box(c, 650, 900-260-200*b, 260, 260+200*b, '#54506A', 20, 9), text(c, 'NỢ', 780, 820, 80, '#FFFFFF')))
    head(s, 'đồng yếu đi → nợ (nội tệ) phình ra', .1, 290, 42, '#C8202C')
    lab(s, 290, 960, 'đồng nội tệ', .2, 36)
    ex(s, R=82, fy=F+155, pose='point_up')

@shot(96, sfx='rise@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='VAY MỚI BẰNG ĐÔ LA'); cr = s.cr
    a = s.ramp(.2, .7)
    panel(s, 540, 750, 560, 340, 'lãi suất vay', 'đắt hơn', 110, .2, '#FF8A6A')
    arrow(cr, (900, 920), (900, 920-320*a), '#FF6A5A', 34, a)
    linh(s, 180, F+100, 112, 'worry', 'cheek')

@shot(97, sfx='coins@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 850, 650, 0, lambda c: (card(c, 850, 650, 320, 300, '#1C2438'), text(c, 'MỸ', 850, 685, 100, '#FFD97A')))
    put(s, 230, 650, 0, lambda c: (card(c, 230, 650, 320, 300, '#1C2438'), text(c, 'thị trường', 230, 630, 46, '#8FE8B0'), text(c, 'mới nổi', 230, 710, 46, '#8FE8B0')))
    for k in range(6):
        v = (s.u*1.4+k/6) % 1; obj(s, lambda c, v=v: coin(c, mix(390, 690, v), 650-math.sin(v*math.pi)*170, 40, '$'), .1)
    head(s, 'vốn chảy ra, quay về Mỹ', .1, 310, 48)
    ex(s, R=88, fy=F+150, pose='present')

@shot(98, sfx='rise@.3 thump@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NHTW MỘT NƯỚC MỚI NỔI'); cr = s.cr
    a = s.ramp(.15, .5)
    act(s, OFFICIAL, 250, F-40, 140, 'serious', 'point_up', yaw=20)
    put(s, 640, 780, 0, lambda c: bar(c, 640, 960, 200, 160+220*a, '#E8502A', ''))
    text(cr, 'lãi suất', 640, 1010, 36, '#1C2438')
    put(s, 900, 860, .55, lambda c: factory(c, 900, 940, 220))
    lab(s, 540, 270, 'phải nâng lãi dù kinh tế cần lãi thấp', .55, 36, '#C8202C')

@shot(99, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 660, .1, lambda c: (globe(c, 540, 660, 250, s.t), coin(c, 540, 660, 110, '$')))
    head(s, 'đồng tiền của Mỹ,', .25, 300, 48); red(s, 'vấn đề của cả thế giới', .6, 1000, 48)
    ex(s, R=85, fy=F+150, pose='shrug')

@shot(100, sfx='click@.2 thump@.65')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    put(s, 540, 450, .05, lambda c: bank_box(c, 540, 450, 330, 'WASHINGTON'))
    for k, (x, nm) in enumerate(((250, 'Jakarta'), (830, 'Istanbul'))):
        line(cr, [(540, 560), (x, 760)], '#FF6A5A', 12, s.ramp(.25, .55), [22, 16])
        put(s, x, 860, .35+k*.15, lambda c, x=x: factory(c, x, 900, 240)); lab(s, x, 960, nm, .4+k*.15, 38)
    head(s, 'một quyết định lãi suất', .05, 270, 44)
    ex(s, R=80, fy=F+160, pose='point_up', face='serious')

@shot(101, sfx='ding@.45')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .2, lambda c: (icon_shield(c, 540, 640, 340, '#3F8A5A'), coin(c, 540, 640, 80, '₫', '#F4A23C')))
    head(s, 'Việt Nam: giảm nhẹ nhờ tỷ giá được quản lý', .1, 320, 36)
    linh(s, 540, F+100, 118, 'happy', 'present')

@shot(102, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 700, 0, lambda c: (bar(c, 320, 960, 260, 520*s.ramp(.4, .7), '#3A8AD0', 'chỉ số đô la', '+≈8%'), bar(c, 760, 960, 260, 130*s.ramp(.05, .35), '#C8922A', 'đô la / đồng', '+≈2%')))
    head(s, '2026', .05, 290, 52)
    ex(s, R=88, fy=F+150, pose='point_up')

@shot(103, sfx='thump@.45')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'wine'); cr = s.cr
    put(s, 540, 700, .05, lambda c: safe(c, 540, 920, 430, 1))
    for x in (130, 950): arrow(cr, (x, 700), (x+(190 if x < 500 else -190), 700), '#FF6A5A', 34, s.ramp(.35, .65))
    head(s, 'cái giá: áp lực dồn sang DỰ TRỮ', .1, 320, 42, '#C8202C')
    linh(s, 180, F+140, 100, 'worry', 'think')

@shot(104, sfx='fall@.25 ding@.75')
def _(s):
    cr = S(s, 'night')
    a = s.ramp(.25, .7)
    put(s, 540, 700, 0, lambda c: (bar(c, 320, 940, 260, 500, '#4AA8E0', 'đỉnh 2022', 'hơn 111 tỷ $'), bar(c, 760, 940, 260, 500-110*a, '#3A8AD0', 'giữa 2026', '≈88 tỷ $' if a > .8 else '')))
    head(s, 'dự trữ ngoại hối Việt Nam', .05, 290, 44)
    ex(s, R=85, fy=F+150, pose='point_up')

# ---------------------------------------------------------------- lessons (105-118)
@shot(105, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); home(s); cr = s.cr
    linh(s, 320, F+30, 155, 'think', 'think', walk=(-160, 0, .35))
    act(s, MAN, 800, F+30, 155, 'calm', 'shrug', yaw=-20, seed=1)
    head(s, 'người bình thường rút ra gì?', .2, 420, 48, '#C8202C')

@shot(106, sfx='thump@.55')
def _(s):
    cr = S(s, 'green')
    head(s, 'điều 1', .02, 300, 56, '#C8202C')
    card_txt(s, 540, 520, 760, 160, 'tài sản an toàn', .1, '#2F6AA8')
    text(cr, '≠', 540, 690, 130, '#FFD97A', a=1 if s.u > .35 else 0)
    card_txt(s, 540, 840, 760, 160, 'tài sản không bao giờ giảm', .45, '#54506A', size=46)
    ex(s, R=85, fy=F+150, pose='stop')

@shot(107, sfx='fall@.2 fall@.45 fall@.65')
def _(s):
    cr = S(s, 'wine')
    for k, (fn, nm) in enumerate(((lambda c, x, y: gold_bar(c, x, y, 240, ''), 'vàng'), (lambda c, x, y: coin(c, x, y, 110, '$'), 'đô la'), (lambda c, x, y: doc(c, x, y, 210, 'TRÁI PHIẾU', ()), 'trái phiếu'))):
        x = 220+k*320; a = s.ramp(.1+k*.2, .4+k*.2); y = 520+180*a
        put(s, x, y, 0, lambda c, x=x, y=y, fn=fn: fn(c, x, y)); lab(s, x, 900, nm, .05+k*.1, 38)
        arrow(cr, (x+110, 420), (x+110, 420+200*a), '#FF6A5A', 20, a)
    head(s, 'đều có thể giảm', .05, 300, 50)
    linh(s, 540, F+130, 100, 'wow', 'shrug')

@shot(108, sfx='pop@.35')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, 0, lambda c: icon_shield(c, 540, 620, 300))
    bubble(cr, 540, 910, 860, 150, (540, 1060), s.at(.3))
    if s.at(.3) > .8: text(cr, 'an toàn về gì, trong tình huống nào?', 540, 928, 44, '#2A2A48', maxw=800)
    ex(s, R=90, fy=F+150, pose='point_up')

@shot(109, sfx='click@.5')
def _(s):
    cr = S(s, 'green')
    head(s, 'điều 2', .02, 300, 56, '#C8202C')
    put(s, 290, 650, .1, lambda c: factory(c, 290, 760, 300))
    put(s, 790, 650, .3, lambda c: coin(c, 790, 650, 150, '$'))
    text(cr, '≠', 540, 690, 130, '#FFD97A', a=1 if s.u > .5 else 0)
    lab(s, 540, 920, 'tỷ giá không chỉ là sức khỏe kinh tế', .45, 40)
    linh(s, 540, F+100, 118, 'think', 'explain')

@shot(110, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 650, 0, lambda c: globe(c, 540, 650, 230, s.t))
    for k in range(8):
        a = k*math.tau/8+s.t*.4; v = (s.t*.6+k/8) % 1
        usd_x, usd_y = 540+math.cos(a)*mix(430, 250, v), 650+math.sin(a)*mix(330, 230, v)
        obj(s, lambda c, x=usd_x, y=usd_y: coin(c, x, y, 36, '$'), .1)
    red(s, 'nhu cầu thanh khoản của CẢ THẾ GIỚI', .3, 1030, 40)
    ex(s, R=82, fy=F+155, pose='present')

@shot(111, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    put(s, 290, 680, 0, lambda c: (house(c, 290, 760, 330),))
    put(s, 820, 620, .3, lambda c: (flame(c, 820, 760, 1.5, s.t),))
    arrow(cr, (700, 700), (500, 700), '#FF6A5A', 30, s.ramp(.45, .7))
    lab(s, 290, 870, 'Việt Nam', .1, 40); lab(s, 820, 870, 'nguyên nhân bên ngoài', .5, 36, '#C8202C')
    head(s, 'một đợt đô tăng ngắn có thể vậy', .05, 310, 42)
    linh(s, 540, F+120, 108, 'calm', 'point_r')

@shot(112, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.08); street(s); cr = s.cr
    head(s, 'điều 3: cẩn thận tâm lý đám đông', .1, 420, 44, '#C8202C')
    for k, who in enumerate((MAN, WOMAN, SON, OLDMAN, BOSS)):
        x = mix(-200-k*120, 150+k*195, s.ramp(.1, .75))
        act(s, who, x, 1190+(k % 2)*60, 82, 'worry', 'hang', legs='walk' if s.u < .75 else 'stand', yaw=75 if s.u < .75 else 0, seed=k)

@shot(113, sfx='coins@.3 rise@.5')
def _(s):
    s.cam(1.0, 1.08); goldshop(s, sign='QUẦY ĐỔI NGOẠI TỆ'); cr = s.cr
    for k, who in enumerate((MAN, WOMAN, SON)):
        act(s, who, 180+k*360, F-160, 95, 'worry', 'cheer' if int(s.t*3+k) % 2 else 'give', seed=k)
    glass_counter(cr, 1270)
    a = s.ramp(.35, .8)
    arrow(cr, (900, 820), (900, 820-300*a), '#FF6A5A', 36, a)
    lab(s, 470, 520, 'vội mua "phòng thân" → cầu tăng → giá lên', .3, 34, '#C8202C')
    usd(s, 470, 700, 90, .1)

@shot(114, sfx='fall@.3')
def _(s):
    cr = S(s, 'green')
    obj(s, lambda c: line_chart(c, 90, 420, 900, 440, [2, 2.3, 3.1, 4.2, 4.6, 3.8, 3.0, 2.7, 2.6], s.ramp(.05, .9), '#8FE8B0'))
    head(s, 'thường hạ nhiệt khi nguyên nhân dịu đi', .1, 320, 40)
    text(cr, '(minh họa)', 540, 910, 34, '#FFFFFF')
    linh(s, 540, F+130, 100, 'happy', 'present')

@shot(115, sfx='ding@.5')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    put(s, 760, 720, .3, lambda c: calendar(c, 760, 720, 330, 'QUANH TẾT', '2027'))
    put(s, 320, 760, .55, lambda c: (note(c, 320, 700, 280, '#7FBF8A', '$', -.1), note(c, 320, 820, 280, '#7FBF8A', '$', .1)))
    lab(s, 540, 1030, 'kỳ vọng hạ nhiệt khi kiều hối về', .5, 40)
    act(s, CLERK, 540, F+130, 105, 'glad', 'point_up', say=True)

@shot(116, sfx='thump@.2')
def _(s):
    cr = S(s, 'night')
    for k, x in enumerate((290, 540, 790)): qmark(cr, x, 700+math.sin(s.t*2+k)*40, 220, s.at(k*.15))
    red(s, 'DỰ BÁO, không chắc chắn', .2, 940, 54)
    ex(s, face='serious', pose='shrug')

@shot(117, sfx='pop@.3 ding@.65')
def _(s):
    s.cam(1.0, 1.08); office(s); cr = s.cr
    put(s, 780, 700, .1, lambda c: doc(c, 780, 700, 330, 'SỔ NGOẠI TỆ', ('nợ', 'thu nhập', 'đáo hạn')))
    linh(s, 290, F, 150, 'serious', 'point_r', yaw=20)
    head(s, 'điều 4: biết RỦI RO tỷ giá của mình', .1, 320, 40, '#C8202C')
    lab(s, 780, 960, 'thay vì đoán đô đi đâu', .55, 36)

@shot(118, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 620, 800, 220, 'LỜI KHUYÊN ĐẦU TƯ', .05, '#54506A', size=64)
    cross_mark(cr, 900, 490, 90, s.at(.35))
    red(s, 'đây không phải lời khuyên đầu tư', .45, 920, 44)
    ex(s, face='serious', pose='stop')

# ---------------------------------------------------------------- back to chị Linh (119-127)
@shot(119, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.15, 540, 950); office(s); cr = s.cr
    linh(s, 540, F+20, 170, 'glad', 'wave', walk=(1250, 0, .45))
    head(s, 'quay lại với chị Linh', .2, 420, 48)

@shot(120, sfx='rise@.3')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: line_chart(c, 90, 420, 900, 440, [2, 2.1, 3.0, 2.9, 3.8, 3.7, 4.9], s.ramp(.05, .8), '#8FE8B0'))
    head(s, 'thế giới bất ổn → đô la nhích lên', .1, 320, 42)
    linh(s, 540, F+130, 100, 'glad', 'point_up')

@shot(121, sfx='pop@.35 pop@.55 pop@.75')
def _(s):
    cr = S(s, 'green')
    usd(s, 540, 500, 130)
    for k, (t_, fn) in enumerate((('nợ', lambda c, x: (box(c, x-110, 700, 220, 150, '#8A2A30', 18, 8), text(c, 'NỢ', x, 800, 60, '#FFFFFF'))), ('thương mại', lambda c, x: boat(c, x, 820, 240)), ('dự trữ', lambda c, x: safe(c, x, 860, 180)))):
        x = 220+k*320; put(s, x, 790, .3+k*.2, lambda c, x=x, fn=fn: fn(c, x)); lab(s, x, 940, t_, .35+k*.2, 40)
    head(s, 'không phải vì Mỹ hoàn hảo', .02, 290, 46, '#C8202C')
    ex(s, R=82, fy=F+155, pose='present')

@shot(122, sfx='coins@.25 ding@.7')
def _(s):
    cr = S(s, 'night')
    usd(s, 540, 520, 160)
    for k, who in enumerate((MAN, LINH, BOSS)):
        x = 200+k*340
        act(s, who, x, 1150, 68, 'worry', 'cheer', seed=k)
        arrow(cr, (x, 780), (mix(x, 540, .6), 700), '#FFD97A', 18, s.ramp(.2+k*.1, .5+k*.1))
    head(s, 'cần thanh khoản + phải trả nợ → mua đô', .05, 300, 38)
    ex(s, R=78, fy=F+165, pose='point_up')

@shot(123, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.12, 540, 900); stage(s, 'plum'); cr = s.cr
    linh(s, 540, F-60, 175, 'think', 'stop')
    red(s, 'không phải quy luật tuyệt đối', .3, 420, 46)

@shot(124, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    a = s.ramp(.3, .75)
    put(s, 390, 640, 0, lambda c: coin(c, 390, mix(540, 780, a), 150, '$'))
    put(s, 790, 620, .1, lambda c: calendar(c, 790, 620, 340, 'NĂM', '2025'))
    arrow(cr, (150, 500), (150, 840), '#FF6A5A', 32, a)
    head(s, 'bất ổn từ chính Mỹ → đô có thể yếu', .05, 310, 40, '#C8202C')
    linh(s, 540, F+100, 118, 'wow', 'point_up')

@shot(125, sfx='rise@.15 fall@.55')
def _(s):
    cr = S(s, 'stage')
    a = s.ramp(.45, .85)
    put(s, 290, 640, 0, lambda c: coin(c, 290, mix(700, 560, s.ramp(.1, .4)), 140, '$'))
    put(s, 790, 640, 0, lambda c: gold_bar(c, 790, mix(540, 760, a), 320, ''))
    qmark(cr, 540, 640, 230, s.at(.6))
    head(s, 'vàng: sao năm nay lại giảm?', .05, 320, 46, '#C8202C')
    linh(s, 540, F+120, 108, 'doubt', 'think')

@shot(126, sfx='ding@.3')
def _(s):
    cr = S(s, 'night', rgb=(1, .75, .35))
    put(s, 540, 660, 0, lambda c: gold_bar(c, 540, 660, 460, ''))
    qmark(cr, 850, 500, 220, s.at(.25)); qmark(cr, 220, 560, 170, s.at(.45))
    head(s, 'vàng có an toàn trong MỌI khủng hoảng?', .1, 320, 38, '#C8202C')
    ex(s, face='doubt', pose='point_up')

@shot(127, sfx='ding@.2')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, LINH, 'VÀNG?')

outro(shot, 128, EXPERT, LINH)
