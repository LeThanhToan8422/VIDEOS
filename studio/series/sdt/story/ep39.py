"""ep39 'Tien te manh va yeu'. Ha (Tokyo) and Tuan (Zurich) are fictional."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

HA = person(DAUGHTER, top='#C8506A', hair='#2A1C20')
TUAN = person(MAN, top='#3A6A9A', hair='#1E181C')

def ha(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, HA, x, fy, R, face, pose, **kw)
def tuan(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, TUAN, x, fy, R, face, pose, **kw)

def yen(s, x, y, r, a=0.): put(s, x, y, a, lambda c: coin(c, x, y, r, '¥', '#F4A23C'))
def chf(s, x, y, r, a=0.): put(s, x, y, a, lambda c: coin(c, x, y, r, 'CHF', '#E8E4EE'))

def tokyo(s):
    cr = s.cr
    grad(cr, -500, 1360, '#1A1438', '#5A2A58'); floor(cr, 1360, '#6A6070', '#3A3448', False)
    for k, (x, h, c) in enumerate(((-40, 820, '#3A3A68'), (230, 980, '#4A3A6A'), (520, 760, '#2A4A68'), (790, 900, '#5A3A5A'))):
        box(cr, x, 1360-h, 260, h, c, 6, 7)
        for j in range(int((h-200)//110)):
            for m in range(3): box(cr, x+30+m*75, 1360-h+40+j*110, 48, 64, ('#FFD46A', '#8AE0F0', '#FF8AB0')[(k+j+m) % 3], 6, 4)
    soften(s, 4)
    text(cr, 'TOKYO', 540, 250, 90, '#FF8AB0')

def zurich(s):
    cr = s.cr
    grad(cr, -500, 1360, '#6AB8E8', '#DCF0F8'); floor(cr, 1360, '#A8A498', '#6A665E', False)
    for x, w, h in ((-100, 620, 760), (420, 800, 620)):
        poly(cr, [(x, 1360), (x+w*.5, 1360-h), (x+w, 1360)], '#7A8AA8', 7); poly(cr, [(x+w*.38, 1360-h*.76), (x+w*.5, 1360-h), (x+w*.62, 1360-h*.76)], '#FFFFFF', 5)
    for k, x in enumerate((60, 330, 640, 870)): house(cr, x+60, 1340, 190, False, ('#F4E0B8', '#E8C8A0', '#D8E0E8', '#F0D0C0')[k])
    soften(s, 3.5)
    text(cr, 'ZURICH', 540, 250, 90, '#1C2438')

def videocall(s, fa='calm', fb='calm', pa='explain', pb='explain', sa=False, sb=False):
    """split screen call: Ha on top, Tuan below"""
    cr = s.cr
    for y, c, nm in ((180, '#5A2A58', 'Hạ · Tokyo'), (800, '#2A5A8A', 'Tuấn · Zurich')):
        obj(s, lambda cr_, y=y, c=c: box(cr_, 90, y, 900, 570, c, 40, 10), .25)
        tag(cr, 300, y+60, nm, '#161228', 38)
    cr.save(); cr.rectangle(100, 190, 880, 550); cr.clip()
    act(s, HA, 540, 1010, 125, fa, pa, say=sa, shadow=False); cr.restore()
    cr.save(); cr.rectangle(100, 810, 880, 550); cr.clip()
    act(s, TUAN, 540, 1630, 125, fb, pb, say=sb, shadow=False); cr.restore()

# ---------------------------------------------------------------- two friends (1-17)
@shot(1, sfx='pop@.25 pop@.55')
def _(s):
    cr = S(s, 'stage')
    ha(s, 290, F, 150, 'happy', 'wave', walk=(-200, 0, .4)); tuan(s, 790, F, 150, 'happy', 'wave', walk=(1280, .1, .5), seed=1)
    head(s, 'hai người bạn: Hạ và Tuấn', .3, 420, 52, '#C8202C')

@shot(2)
def _(s):
    cr = S(s, 'stage', (1.15, 1.25), (540, 950))
    ha(s, 320, F, 160, 'glad', 'explain'); tuan(s, 760, F, 160, 'glad', 'hang', seed=1)
    lab(s, 540, 560, 'nhân vật giả định', .1, 42)

@shot(3, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); tokyo(s)
    ha(s, 540, F+40, 170, 'glad', 'present')
    lab(s, 540, 450, 'Hạ làm việc ở Tokyo', .3, 46)

@shot(4, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); zurich(s)
    tuan(s, 540, F+40, 170, 'glad', 'present')
    lab(s, 540, 450, 'Tuấn làm việc ở Zurich', .3, 46)

@shot(5, sfx='click@.2 ding@.5')
def _(s):
    s.cam(1.0, 1.05); stage(s, 'night'); videocall(s, 'happy', 'happy', 'wave', 'wave')

@shot(6, sfx='fall@.6')
def _(s):
    s.cam(1.0, 1.1); tokyo(s); cr = s.cr
    ha(s, 330, F+40, 165, 'sad', 'phone')
    a = s.ramp(.3, .75)
    yen(s, 770, 640, 110, .1); arrow(cr, (770, 800), (770, 960), k=a)
    lab(s, 540, 430, 'lương đổi ra đô la: giảm hẳn', .45, 42, '#C8202C')

@shot(7, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    s.cam(1.0, 1.08); tokyo(s); cr = s.cr
    for k, who in enumerate((MAN, WOMAN, BOSS, SON)):
        act(s, who, 140+k*270, F+40, 112, 'happy', 'point_up' if k % 2 else 'wave', seed=k, walk=(140+k*270+900, k*.08, .45+k*.08))
    lab(s, 540, 450, 'khách nước ngoài kéo đến vì thấy rẻ', .5, 40, '#1C7A44')

@shot(8, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); zurich(s)
    tuan(s, 540, F+40, 170, 'worry', 'shrug')
    lab(s, 540, 450, 'bên mình thì ngược lại', .25, 46)

@shot(9, sfx='coins@.3 thump@.7')
def _(s):
    s.cam(1.0, 1.08); zurich(s); cr = s.cr
    chf(s, 800, 620, 120, .1)
    put(s, 290, 640, .4, lambda c: doc(c, 290, 660, 320, 'HÓA ĐƠN', ('một bữa tối',), 'ĐẮT QUÁ', s.ramp(.6, .75)))
    tuan(s, 620, F+60, 140, 'shock', 'cheek')
    lab(s, 540, 400, 'franc mạnh: ăn ngoài là cả quyết định', .5, 38, '#C8202C')

@shot(10, sfx='coins@.4 ding@.7')
def _(s):
    s.cam(1.0, 1.08); zurich(s); cr = s.cr
    tuan(s, 290, F+40, 155, 'happy', 'present')
    put(s, 780, 900, 0, lambda c: bar(c, 780, 960, 240, 180+300*s.ramp(.4, .8), '#3F9A5A', ''))
    chf(s, 780, 540, 100, .2)
    lab(s, 540, 400, 'lương cao, tiết kiệm đổi ra được nhiều hơn', .5, 36, '#1C7A44')

@shot(11, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr
    videocall(s, 'think', 'think', 'think', 'think')
    put(s, 800, 770, .45, lambda c: qmark(c, 830, 830, 230))
    lab(s, 540, 1440, 'đồng tiền nước nào "tốt" hơn?', .6, 44, '#C8202C')

@shot(12, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'stage')
    chf(s, 290, 640, 180, .1); yen(s, 790, 640, 180, .45)
    lab(s, 290, 900, 'MẠNH: franc', .15, 46, '#1C7A44'); lab(s, 790, 900, 'YẾU: yên', .5, 46, '#C8202C')
    head(s, 'mạnh hay yếu?', .02, 300, 58)
    ex(s, pose='shrug')

@shot(13, sfx='ding@.3 thump@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'đồng tiền MẠNH là...', .02, 290, 50)
    panel(s, 290, 640, 440, 400, 'dấu hiệu', 'khỏe?', 90, .2, '#8FE8B0')
    panel(s, 790, 640, 440, 400, 'hay', 'gánh nặng?', 64, .6, '#FF8A6A')
    lab(s, 790, 900, 'cho người xuất khẩu', .7, 34)
    ex(s, pose='present')

@shot(14, sfx='ding@.3 pop@.65')
def _(s):
    cr = S(s, 'wine')
    head(s, 'đồng tiền YẾU là...', .02, 290, 50)
    panel(s, 290, 640, 440, 400, 'một', 'thất bại?', 70, .2, '#FF8A6A')
    panel(s, 790, 640, 440, 400, 'hay', 'chiến lược?', 62, .6, '#8FE8B0')
    ex(s, pose='present', face='think')

@shot(15, sfx='thump@.45')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 500, 700, 200, 'mạnh = tốt', .1, '#2A6A4A', size=70)
    card_txt(s, 540, 780, 700, 200, 'yếu = xấu', .35, '#8A2A30', size=70)
    qmark(cr, 930, 690, 200, s.at(.65))
    ex(s, pose='shrug', face='doubt')

@shot(16, sfx='ding@.35')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CHÍNH PHỦ'); cr = s.cr
    put(s, 540, 700, .2, lambda c: scale(c, math.sin(s.t*2)*.1, lambda c2, x, y: text(c2, 'quá mạnh', x, y, 36, '#FFFFFF'), lambda c2, x, y: text(c2, 'quá yếu', x, y, 36, '#FFFFFF'), 540, 620, 280))
    lab(s, 540, 270, 'hiếm khi muốn ở một thái cực', .5, 44, '#C8202C')
    act(s, OFFICIAL, 180, F+160, 90, 'think', 'think')

@shot(17, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .2, lambda c: qmark(c, 540, 720, 380))
    head(s, 'vì sao?', .15, 290, 70)
    ex(s, pose='point_up', face='glad')

# ---------------------------------------------------------------- what "strong" means (18-28)
@shot(18, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); classroom(s); cr = s.cr
    text(cr, '"MẠNH" LÀ GÌ?', 540, 520, 100, '#F4F4E8')
    ex(s, R=130, fy=F+80, pose='point_up')

def exchange(s, up, a=.1, title_=''):
    """1 unit of money buys n foreign coins"""
    cr = s.cr
    put(s, 250, 640, 0, lambda c: coin(c, 250, 640, 150, 'nội', '#C8D8F0'))
    arrow(cr, (430, 640), (580, 640), '#FFD97A', 30, s.ramp(a, a+.2))
    n = 5 if up else 2
    for k in range(n): usd(s, 720+(k % 2)*190, 470+(k//2)*180, 80, a+.2+k*.08)

@shot(19, sfx='coins@.35 coins@.55')
def _(s):
    cr = S(s, 'green'); exchange(s, True, .2)
    head(s, 'MẠNH lên = đổi được NHIỀU ngoại tệ hơn', .05, 270, 40, '#1C7A44')
    ex(s, pose='present', face='glad')

@shot(20, sfx='coins@.35')
def _(s):
    cr = S(s, 'wine'); exchange(s, False, .2)
    head(s, 'YẾU đi = đổi được ÍT hơn', .05, 270, 46, '#C8202C')
    ex(s, pose='present')

@shot(21, sfx='thump@.35 thump@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, 'nó không nói gì về...', .02, 290, 50)
    card_txt(s, 500, 500, 760, 200, 'đáng tin hay không', .15, '#54506A', size=56); cross_mark(cr, 940, 420, 70, s.at(.4))
    card_txt(s, 500, 780, 760, 200, 'giàu hay nghèo', .5, '#54506A', size=62); cross_mark(cr, 940, 700, 70, s.at(.7))
    ex(s, pose='stop', face='serious')

@shot(22, sfx='ding@.4 ding@.7')
def _(s):
    cr = S(s, 'green')
    panel(s, 290, 620, 440, 380, 'mạnh', '≠ tốt', 100, .3, '#FFD97A')
    panel(s, 790, 620, 440, 380, 'yếu', '≠ xấu', 100, .6, '#FFD97A')
    head(s, 'điều này quan trọng', .02, 300, 50)
    ex(s, pose='point_up')

@shot(23, sfx='rise@.35')
def _(s):
    cr = S(s, 'green')
    head(s, 'mạnh vì năng suất tăng', .05, 290, 50, '#1C7A44')
    put(s, 290, 680, .15, lambda c: factory(c, 290, 800, 360))
    arrow(cr, (480, 800), (480, 500), '#3FBF5A', 34, s.ramp(.35, .6))
    chf(s, 780, 640, 150, .55)
    ex(s, pose='present', face='glad')

@shot(24, sfx='coins@.3 thump@.65')
def _(s):
    cr = S(s, 'night')
    head(s, 'hoặc chỉ vì...', .02, 290, 50)
    panel(s, 290, 620, 440, 380, 'lãi suất', 'CAO', 110, .15, '#FFD97A')
    panel(s, 790, 620, 440, 380, 'nhà đầu tư', 'LO SỢ', 90, .55, '#FF8A6A')
    for k in range(4):
        v = (s.u*1.5+k/4) % 1; obj(s, lambda c, v=v, k=k: note(c, mix(80+k*40, 540, v), mix(980, 860, v), 120), .1)
    ex(s, R=70, fy=F+195, pose='point_up')

@shot(25, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    head(s, 'yếu vì kinh tế kém', .05, 290, 52, '#C8202C')
    price(s, [8, 7.4, 6.6, 5, 4.4, 3, 2.2], s.ramp(.15, .75), c='#FF6A5A')
    ex(s, R=68, fy=F+200, pose='present', face='worry')

def price(s, vals, k, marks=(), y=360, h=580, c='#FFD97A', lo=0, hi=10):
    obj(s, lambda cr: line_chart(cr, 60, y, 960, h, vals, k, c, lo, hi, marks), .25)

@shot(26, sfx='click@.3 ding@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    panel(s, 760, 700, 420, 380, 'chủ động', 'hạ lãi suất', 60, .15, '#8FE8B0'); arrow(cr, (760, 620), (760, 780), '#3FBF5A', 28, s.ramp(.35, .55))
    act(s, OFFICIAL, 300, F-20, 135, 'glad', 'point_r', yaw=20)
    lab(s, 540, 270, 'để kích thích tăng trưởng', .55, 46)

@shot(27, sfx='ding@.3 ding@.65')
def _(s):
    cr = S(s, 'plum')
    head(s, 'câu hỏi hữu ích hơn', .02, 290, 50)
    card_txt(s, 540, 520, 880, 200, 'mạnh/yếu VÌ SAO?', .25, '#2A5A8A', size=70)
    card_txt(s, 540, 800, 880, 200, 'AI được, AI mất?', .6, '#8A2A30', size=70)
    ex(s, pose='point_up')

@shot(28, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 620, .1, lambda c: scale(c, math.sin(s.t*2.4)*.12, lambda c2, x, y: check_mark(c2, x, y-40, 60), lambda c2, x, y: cross_mark(c2, x, y-40, 50), 540, 420, 290))
    head(s, 'nhìn cả hai phía', .15, 290, 56)
    ex(s, x=180, R=80, fy=F+170, pose='present')

# ---------------------------------------------------------------- strong (29-44)
def side(s, strong, a=.02):
    head(s, 'khi đồng tiền MẠNH lên' if strong else 'khi đồng tiền YẾU đi', a, 270, 46, '#1C7A44' if strong else '#C8202C')

def crate(c, x, y, w, t):
    box(c, x-w/2, y-w*.7, w, w*.7, '#C8A060', 16, 8); line(c, [(x-w/2, y-w*.35), (x+w/2, y-w*.35)], '#8A6A3A', 8); text(c, t, x, y-w*.42, w*.17, '#4A2A10', maxw=w-16)

@shot(29, sfx='rise@.4')
def _(s):
    cr = S(s, 'green'); side(s, True)
    chf(s, 540, mix(820, 560, s.ramp(.1, .6)), 200, 0); arrow(cr, (850, 900), (850, 480), '#3FBF5A', 40, s.ramp(.15, .6))
    ex(s, pose='point_up', face='glad')

@shot(30, sfx='pop@.3 fall@.6')
def _(s):
    cr = S(s, 'green'); side(s, True)
    put(s, 380, 800, .1, lambda c: crate(c, 380, 850, 380, 'HÀNG NHẬP'))
    put(s, 780, 640, .3, lambda c: (poly(c, [(660, 560), (880, 560), (940, 640), (880, 720), (660, 720)], '#FFF4DC', 8), text(c, 'RẺ', 780, 670, 84, '#1C7A44')))
    ex(s, pose='present', face='glad')

@shot(31, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'stage'); side(s, True)
    for k, (who, t) in enumerate(((MAN, 'nhà nhập khẩu'), (WOMAN, 'thích hàng ngoại'), (SON, 'đi du lịch'))):
        x = 200+k*340
        act(s, who, x, 1040, 90, 'happy', 'hold', seed=k, shadow=False); lab(s, x, 1105, t, .2+k*.2, 34)
        put(s, x, 430, .25+k*.2, lambda c, x=x: (note(c, x, 470, 210), note(c, x+14, 420, 210), note(c, x-10, 370, 210)))
    ex(s, R=65, fy=F+200, pose='present', face='glad')

@shot(32, sfx='pop@.3 fall@.65')
def _(s):
    cr = S(s, 'night'); side(s, True)
    put(s, 230, 640, .1, lambda c: oil(c, 230, 740, 210)); put(s, 500, 660, .25, lambda c: crate(c, 500, 740, 230, 'nguyên liệu'))
    put(s, 850, 700, .45, lambda c: bar(c, 850, 900, 220, 420-170*s.ramp(.6, .85), '#E8A23A', 'lạm phát'))
    arrow(cr, (1010, 500), (1010, 660), '#3FBF5A', 28, s.ramp(.6, .85))
    lab(s, 420, 900, 'giá trong nước dễ ổn định hơn', .55, 36)
    ex(s, R=68, fy=F+200, pose='point_up')

@shot(33, sfx='fall@.35')
def _(s):
    cr = S(s, 'green'); side(s, True)
    w = 460-160*s.ramp(.2, .7)
    put(s, 540, 700, 0, lambda c: (box(c, 540-w/2, 880-w, w, w, '#54506A', 24, 9), text(c, 'NỢ $', 540, 880-w*.4, w*.24, '#FFFFFF')))
    lab(s, 540, 980, 'nợ bằng ngoại tệ nhẹ đi', .4, 46, '#1C7A44')
    ex(s, R=70, fy=F+195, pose='present', face='glad')

@shot(34, sfx='coins@.3 ding@.7')
def _(s):
    cr = S(s, 'stage'); side(s, True)
    put(s, 270, 600, .05, lambda c: factory(c, 270, 700, 320)); lab(s, 270, 770, 'công ty vay đô la', .1, 36)
    put(s, 790, 700, 0, lambda c: bar(c, 790, 900, 260, 430-150*s.ramp(.35, .7), '#C8922A', 'nội tệ cần để trả'))
    arrow(cr, (970, 500), (970, 680), '#3FBF5A', 28, s.ramp(.35, .7))
    ex(s, R=68, fy=F+200, pose='point_up')

@shot(35, sfx='thump@.3')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 620, .1, lambda c: warn(c, 540, 660, 380))
    head(s, 'nhưng có mặt trái', .2, 290, 58, '#C8202C')
    ex(s, pose='stop', face='serious')

@shot(36, sfx='rise@.3')
def _(s):
    cr = S(s, 'wine'); side(s, True)
    put(s, 300, 820, .1, lambda c: crate(c, 300, 850, 350, 'HÀNG XUẤT'))
    put(s, 720, 640, .3, lambda c: (poly(c, [(600, 560), (820, 560), (880, 640), (820, 720), (600, 720)], '#FFF4DC', 8), text(c, 'ĐẮT', 720, 670, 80, '#C8202C')))
    act(s, BOSS, 830, 1190, 85, 'worry', 'stop', seed=1)
    lab(s, 830, 450, 'người nước ngoài', .4, 36)
    ex(s, R=68, fy=F+200, pose='present')

@shot(37, sfx='pop@.3 pop@.65')
def _(s):
    cr = S(s, 'night'); side(s, True)
    panel(s, 290, 640, 440, 420, 'tăng giá', 'mất khách', 62, .25, '#FF8A6A')
    panel(s, 790, 640, 440, 420, 'giữ giá', 'lãi mỏng', 70, .65, '#FF8A6A')
    put(s, 290, 640, .35, lambda c: warn(c, 290, 660, 150)); put(s, 790, 660, .75, lambda c: coin(c, 790, 650, 60, '₫'))
    ex(s, pose='shrug', face='worry')

@shot(38, sfx='fall@.45')
def _(s):
    s.cam(1.0, 1.08); zurich(s); cr = s.cr
    act(s, WOMAN, 330, F+40, 140, 'shock', 'cheek')
    for k in range(3): act(s, (MAN, BOSS, SON)[k], mix(620+k*180, 1300+k*180, s.ramp(.45, .9)), F+40, 110, 'sad', 'hang', seed=k, legs='walk' if s.u > .45 else 'stand', yaw=75 if s.u > .45 else 0)
    lab(s, 540, 400, 'du khách thấy đắt đỏ → du lịch có thể giảm', .3, 34, '#C8202C')

@shot(39, sfx='thump@.3 thump@.6')
def _(s):
    cr = S(s, 'stage'); side(s, True)
    put(s, 270, 850, .15, lambda c: crate(c, 270, 880, 340, 'hàng nội'))
    put(s, mix(1300, 790, s.ramp(.25, .55)), 850, .2, lambda c: crate(c, mix(1300, 790, s.ramp(.25, .55)), 880, 340, 'nhập: RẺ'))
    text(cr, 'VS', 540, 780, 90, '#FFD97A')
    lab(s, 540, 500, 'cạnh tranh ngay trên sân nhà', .55, 42)
    ex(s, R=70, fy=F+195, pose='present', face='worry')

@shot(40, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.1); zurich(s); cr = s.cr
    chf(s, 540, 620, 180, .2)
    lab(s, 540, 450, 'Thụy Sĩ, ví dụ điển hình', .1, 46)
    ex(s, R=110, fy=F+90, pose='point_up')

@shot(41, sfx='ding@.55')
def _(s):
    cr = S(s, 'green')
    head(s, 'franc mạnh qua nhiều thập kỷ', .05, 270, 44)
    price(s, [2, 2.6, 3.4, 3.8, 5, 5.6, 7, 8.4], s.ramp(.1, .75), c='#8FE8B0')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='point_up', face='glad')

@shot(42, sfx='pop@.2 pop@.45 ding@.7')
def _(s):
    cr = S(s, 'stage')
    for k, t in enumerate(('lạm phát thấp', 'tài chính ổn định')):
        card_txt(s, 540, 380+k*165, 700, 130, t, .1+k*.25, '#2A6A4A', size=52)
    put(s, 540, 830, .65, lambda c: (icon_shield(c, 540, 820, 270, '#3A8AD0'),))
    lab(s, 540, 1040, 'nơi trú ẩn của nhà đầu tư', .7, 42)
    ex(s, x=180, R=68, fy=F+200, pose='present', face='glad')

@shot(43, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 700, .1, lambda c: factory(c, 540, 850, 480))
    head(s, 'cái giá cho xuất khẩu là rất thật', .2, 290, 44, '#C8202C')
    ex(s, pose='present', face='serious')

@shot(44, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, .25, lambda c: calendar(c, 540, 640, 460, 'THÁNG 1', '2015'))
    head(s, 'hãy nhìn chuyện đã xảy ra', .05, 290, 48)
    ex(s, pose='point_up', face='serious')

# ---------------------------------------------------------------- the Swiss floor (45-56)
def floor_line(s, rate='1,20', a=.3):
    put(s, 290, 640, 0, lambda c: coin(c, 290, 640, 150, '€'))
    text(s.cr, '=', 540, 690, 130, '#FFD97A')
    chf(s, 800, 640, 150, 0)
    lab(s, 800, 850, f'≥ {rate} franc', a, 50)

@shot(45, sfx='click@.55')
def _(s):
    cr = S(s, 'stage'); floor_line(s, '1,20', .5)
    head(s, 'từ 2011: mức sàn', .05, 290, 54, '#C8202C')
    lab(s, 290, 850, '1 euro', .3, 50)
    put(s, 540, 960, .65, lambda c: lock(c, 540, 970, 130))
    ex(s, x=180, R=68, fy=F+200, pose='point_up')

@shot(46, sfx='pop@.25 rise@.55')
def _(s):
    cr = S(s, 'green')
    head(s, 'ngăn franc lên giá quá nhanh', .02, 270, 44)
    pie(s, 540, 640, 260, .42*s.ramp(.45, .75), '#3A6AD0')
    lab(s, 540, 960, 'hơn 40% hàng xuất khẩu đi khu vực euro', .6, 38)
    ex(s, R=68, fy=F+200, pose='present')

@shot(47, sfx='scratch@.45 thump@.7')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NHTW THỤY SĨ'); cr = s.cr
    put(s, 290, 640, .02, lambda c: calendar(c, 290, 640, 340, 'THÁNG 1/2015', '15'))
    card_txt(s, 780, 600, 430, 170, 'BỎ mức sàn', .45, '#8A2A30', size=54)
    card_txt(s, 780, 810, 430, 170, 'lãi −0,75%', .7, '#2A5A8A', size=58)
    act(s, OFFICIAL, 540, F+150, 100, 'serious', 'stop')

@shot(48, sfx='thump@.3')
def _(s):
    cr = S(s, 'night')
    head(s, 'phản ứng tức thì', .15, 300, 58, '#C8202C')
    for k, (x, c) in enumerate(((220, MAN), (540, WOMAN), (860, BOSS))):
        act(s, c, x, 1000, 90, 'shock', 'shock', seed=k, shadow=False)
        put(s, x, 560, .2+k*.12, lambda c_, x=x: (box(c_, x-90, 470, 180, 290, '#141020', 24, 8), line(c_, [(x-60, 700), (x-20, 660), (x+10, 680), (x+60, 510)], '#FF5A4A', 12)))
    ex(s, R=65, fy=F+205, pose='present', face='shock')

@shot(49, sfx='rise@.2 fall@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'franc so với euro (đường minh họa)', .05, 270, 40)
    price(s, [3, 3, 3, 3, 9, 7.6, 6.6, 6.4], s.ramp(.05, .85), [(4, 'có lúc ≈ +30%', -40)], c='#FF6A5A')
    ex(s, R=65, fy=F+205, pose='point_up', face='wow')

@shot(50, sfx='thump@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NHTW THỤY SĨ'); cr = s.cr
    act(s, OFFICIAL, 290, F, 130, 'serious', 'explain', yaw=20)
    for k in range(4): put(s, 720+(k % 2)*200, 640+(k//2)*260, .35+k*.08, lambda c, k=k: silhouette(c, 720+(k % 2)*200, 760+(k//2)*260, .42, True))
    lab(s, 540, 270, 'nếu không rút: tấn công đầu cơ khổng lồ', .5, 40, '#C8202C')

@shot(51, sfx='fall@.25 fall@.5')
def _(s):
    cr = S(s, 'night')
    head(s, 'cổ phiếu ngân hàng, xuất khẩu rơi mạnh', .05, 270, 40, '#C8202C')
    price(s, [8, 8.2, 7.9, 4.6, 3.6, 4.1, 3.4], s.ramp(.1, .7), c='#FF6A5A')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ex(s, R=65, fy=F+205, pose='present', face='worry')

@shot(52, sfx='rise@.3 thump@.7')
def _(s):
    s.cam(1.0, 1.1); stage(s, 'night'); cr = s.cr
    obj(s, lambda c: sea(c, s.t, mix(1150, 760, s.ramp(.1, .7)), amp=70))
    put(s, 540, 560, .1, lambda c: clockface_spin(c, 540, 560, 170, s.t*3))
    lab(s, 540, 330, 'Swatch: "một cơn sóng thần"', .35, 46, '#C8202C')
    ex(s, R=70, fy=F+195, pose='point_up', face='shock')

@shot(53, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    chf(s, 540, mix(800, 480, s.ramp(.1, .4)), 170, 0); arrow(cr, (860, 920), (860, 440), '#FF6A5A', 44, s.ramp(.1, .45))
    lab(s, 540, 960, 'mạnh lên quá nhanh cũng gây đau', .5, 44, '#C8202C')
    ex(s, R=75, fy=F+185, pose='present', face='serious')

@shot(54, sfx='ding@.35')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 620, 720, 240, 'đồng tiền mạnh là xấu', .05, '#54506A', size=56); cross_mark(cr, 900, 490, 100, s.at(.35))
    ex(s, pose='stop')

@shot(55, sfx='ding@.3 pop@.65')
def _(s):
    cr = S(s, 'green')
    head(s, 'nguy hiểm là TỐC ĐỘ và BẤT NGỜ', .02, 270, 44, '#C8202C')
    put(s, 540, 500, .15, lambda c: clockface_spin(c, 540, 500, 150, s.t))
    for k, t in enumerate(('giá', 'chi phí', 'thị trường')):
        card_txt(s, 230+k*310, 820, 280, 140, t, .45+k*.15, '#2A5A8A', size=50)
    lab(s, 540, 1000, 'cần thời gian để điều chỉnh', .6, 40)
    ex(s, R=65, fy=F+205, pose='point_up')

@shot(56, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .1, lambda c: coin(c, 540, 620, 240, 'yếu', '#C8D8F0'))
    head(s, 'giờ nhìn phía ngược lại', .15, 290, 52)
    ex(s, pose='point_l')

import ep39b  # noqa: E402,F401
