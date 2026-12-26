"""ep40 beats 106-162."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *
from ep40 import HA, DUNG, PHUONG, KHOA, ha, gold, btc, dong, three, price, column, basket

BINH = person(OLDMAN, top='#7A5A3A', hair='#8A848C')

# ---------------------------------------------------------------- four questions (106-123)
def table(s, rows, title_, a=.1, step=.2):
    """one question, one answer per asset"""
    head(s, title_, .02, 290, 46)
    for k, (kind, t, c, frac) in enumerate(rows):
        y = 460+k*220
        if kind == 'gold': gold(s, 210, y, 240, a+k*step)
        elif kind == 'usd': usd(s, 210, y, 90, a+k*step)
        else: btc(s, 210, y, 90, a+k*step)
        card_txt(s, 700, y, 640, 170, t, a+.05+k*step, c, size=50)

@shot(106, sfx='pop@.3 pop@.45 pop@.6 pop@.75')
def _(s):
    cr = S(s, 'stage')
    head(s, 'bốn câu hỏi đơn giản', .02, 300, 56)
    for k in range(4): panel(s, 290+(k % 2)*500, 540+(k//2)*330, 440, 280, 'câu hỏi', str(k+1), 150, .2+k*.15)
    ex(s, x=540, R=55, fy=F+230, pose='point_up', face='glad')

@shot(107, sfx='coins@.45')
def _(s):
    cr = S(s, 'night')
    head(s, '1. có tạo ra thu nhập không?', .05, 290, 48)
    three(s, 620, .2, .1)
    put(s, 540, 960, .55, lambda c: qmark(c, 540, 1000, 190))
    ex(s, x=940, R=55, fy=F+230, pose='point_l', face='think')

@shot(108, sfx='thump@.3 thump@.7')
def _(s):
    cr = S(s, 'wine')
    table(s, (('gold', 'không', '#8A2A30', 0), ('btc', 'không', '#8A2A30', 0)), '1. thu nhập', .15, .4)
    ex(s, pose='present')

@shot(109, sfx='pop@.3 thump@.7')
def _(s):
    cr = S(s, 'green')
    head(s, 'đô la: có, nếu mua được tài sản trả lãi', .02, 290, 38)
    usd(s, 540, 500, 140, .05)
    card_txt(s, 290, 780, 440, 220, 'trái phiếu: có', .25, '#2A6A4A', size=52)
    card_txt(s, 790, 780, 440, 220, 'gửi ở VN: 0%', .65, '#8A2A30', size=52)
    ex(s, pose='point_up')

@shot(110, sfx='rise@.35')
def _(s):
    cr = S(s, 'night')
    head(s, '2. biến động mạnh đến đâu?', .05, 290, 48)
    obj(s, lambda c: line(c, [(90+k*45, 640+math.sin(k*1.1+s.t*3)*160*s.ramp(.1, .6)) for k in range(21)], '#FFD97A', 14))
    ex(s, pose='present', face='think')

def waves(s, n):
    """one wiggling line per asset, the first n rows shown"""
    cr = s.cr
    for k, (t, amp, c) in enumerate((('đô la / đồng', 12, '#8FE8B0'), ('vàng', 55, '#FFD97A'), ('Bitcoin', 100, '#F4A23C'))[:n]):
        y = 440+k*240
        obj(s, lambda c_, y=y: box(c_, 70, y-115, 940, 220, '#141020', 24, 8), .2)
        text(cr, t, 250, y-60, 42, c)
        line(cr, [(110+j*29, y+20+math.sin(j*1.3+s.t*3+k)*amp*.8) for j in range(31)], c, 10)

@shot(111, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage'); waves(s, 1)
    lab(s, 540, 700, 'rất ít, vì tỷ giá được điều hành', .35, 42)
    ex(s, pose='point_up')

@shot(112, sfx='rise@.4')
def _(s):
    cr = S(s, 'stage'); waves(s, 2)
    lab(s, 540, 950, 'vừa, đôi lúc rất mạnh khi bất ổn', .35, 42)
    ex(s, R=75, fy=F+185, pose='present')

@shot(113, sfx='thump@.35')
def _(s):
    cr = S(s, 'stage'); waves(s, 3)
    lab(s, 540, 1090, 'mạnh nhất', .2, 48, '#C8202C')
    ex(s, x=940, R=55, fy=F+230, pose='point_l', face='shock')

@shot(114, sfx='ding@.4 ding@.75')
def _(s):
    cr = S(s, 'night')
    head(s, '3. nguồn cung có giới hạn? ai nắm?', .05, 290, 42)
    three(s, 620, .2, .12)
    put(s, 540, 950, .65, lambda c: lock(c, 540, 960, 170))
    ex(s, x=940, R=55, fy=F+230, pose='point_l')

@shot(115, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    gold(s, 540, 640, 560, .05)
    lab(s, 540, 900, 'bị giới hạn bởi tự nhiên', .25, 50, '#1C7A44')
    ex(s, pose='present')

@shot(116, sfx='click@.3')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 600, .05, lambda c: (box(c, 190, 420, 700, 380, '#101820', 24, 9), *[line(c, [(230, 490+k*70), (230+(360, 560, 440, 600, 300)[k], 490+k*70)], '#8FE8B0', 16) for k in range(5)]))
    btc(s, 850, 780, 100, .3)
    lab(s, 540, 930, 'bị giới hạn bởi mã nguồn', .4, 50)
    ex(s, pose='point_up')

@shot(117, sfx='coins@.35 coins@.65')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='CỤC DỰ TRỮ LIÊN BANG'); cr = s.cr
    usd(s, 290, 660, 140, .05)
    for k in range(4): usd(s, 660+(k % 2)*170, 580+(k//2)*170, 70, .45+k*.1)
    lab(s, 540, 270, 'do Fed quản lý, có thể mở rộng', .2, 44)
    act(s, OFFICIAL, 540, F+150, 100, 'calm', 'present')

@shot(118, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    head(s, '4. bán ra có dễ và rẻ không?', .05, 320, 48)
    ha(s, 540, F+40, 150, 'think', 'think')

@shot(119, sfx='coins@.35 thump@.7')
def _(s):
    s.cam(1.0, 1.08); goldshop(s); cr = s.cr
    panel(s, 540, 640, 760, 330, 'bán được khắp nơi', 'chênh ≈ 3%', 96, .35, '#FF8A6A')
    lab(s, 540, 880, 'vàng', .05, 56, '#8A6A1A')
    act(s, DUNG, 540, F+100, 100, 'happy', 'give')

@shot(120, sfx='ding@.3 thump@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'đô la', .02, 290, 60, '#1C7A44')
    usd(s, 540, 600, 180, .05)
    card_txt(s, 290, 880, 440, 170, 'bán: dễ', .25, '#2A6A4A', size=56)
    card_txt(s, 790, 880, 440, 170, 'giao dịch: hạn chế', .55, '#8A2A30', size=44)
    ex(s, pose='present')

@shot(121, sfx='pop@.3 thump@.65')
def _(s):
    cr = S(s, 'night')
    head(s, 'Bitcoin', .02, 290, 60)
    btc(s, 540, 600, 180, .05)
    card_txt(s, 290, 880, 440, 170, 'giao dịch 24/7', .25, '#2A6A4A', size=48)
    card_txt(s, 790, 880, 440, 170, 'đang xây kênh', .6, '#8A2A30', size=48)
    ex(s, pose='shrug')

@shot(122, sfx='scratch@.45')
def _(s):
    cr = S(s, 'wine')
    head(s, 'không thứ nào đứng đầu mọi cột', .05, 290, 46, '#C8202C')
    obj(s, lambda c: box(c, 70, 390, 940, 620, '#141020', 26, 10), .2)
    for j, t in enumerate(('thu nhập', 'êm', 'khan', 'dễ bán')): text(cr, t, 420+j*170, 460, 38, '#C8D8F0')
    for k, (t, m) in enumerate((('vàng', (0, 1, 1, 1)), ('đô la', (1, 1, 0, 1)), ('BTC', (0, 0, 1, 0)))):
        y = 580+k*170; text(cr, t, 200, y+16, 48, '#FFD97A')
        for j, v in enumerate(m):
            (check_mark if v else cross_mark)(cr, 420+j*170, y, 46, s.at(.1+k*.15+j*.05))
    ex(s, R=55, fy=F+230, pose='point_up')

@shot(123, sfx='pop@.3 ding@.65')
def _(s):
    cr = S(s, 'green')
    pie(s, 540, 640, 270, .999)
    cr.save()
    for k, (a0, a1, c) in enumerate(((0, .35, '#3F9A5A'), (.35, .6, '#3A8AD0'), (.6, 1, '#FFCE3C'))):
        cr.new_sub_path(); cr.move_to(540, 640); cr.arc(540, 640, 265*s.at(.15+k*.2), -math.pi/2+math.tau*a0, -math.pi/2+math.tau*a1); cr.close_path(); col(cr, c); cr.fill_preserve(); col(cr, INK); cr.set_line_width(8); cr.stroke()
    cr.restore()
    head(s, 'vì vậy mới có danh mục đa dạng', .05, 300, 46, '#1C7A44')
    ex(s, pose='present', face='glad')

# ---------------------------------------------------------------- three things (124-136)
@shot(124, sfx='pop@.3 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'plum')
    head(s, 'ba điều nên nhớ', .02, 300, 56)
    for k in range(3): panel(s, 220+k*320, 640, 270, 340, 'điều', str(k+1), 170, .2+k*.2)
    ex(s, pose='point_up', face='glad')

@shot(125, sfx='ding@.3 click@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, '1. mục tiêu là gì, khi nào cần tiền', .02, 290, 44)
    put(s, 290, 640, .15, lambda c: icon_shield(c, 290, 630, 290, '#3A8AD0'))
    put(s, 790, 640, .5, lambda c: clockface_spin(c, 790, 640, 170, s.t*2))
    lab(s, 290, 870, 'để làm gì', .25, 42); lab(s, 790, 870, 'bao giờ', .6, 42)
    ha(s, 540, F+100, 100, 'think', 'think')

@shot(126, sfx='coins@.35')
def _(s):
    s.cam(1.0, 1.08); bank(s); cr = s.cr
    put(s, 290, 660, .05, lambda c: calendar(c, 290, 660, 340, 'THÁNG NỮA', '6'))
    card_txt(s, 780, 660, 440, 260, 'ổn định, dễ rút', .4, '#2A6A4A', size=50)
    lab(s, 540, 270, 'tiền dùng trong sáu tháng', .1, 46)
    ha(s, 540, F+100, 100, 'glad', 'point_up')

@shot(127, sfx='fall@.35')
def _(s):
    cr = S(s, 'wine')
    head(s, 'không nên: có thể mất 30% trong 6 tháng', .02, 290, 38, '#C8202C')
    price(s, [8, 8.2, 7.4, 6.6, 6, 5.6], s.ramp(.15, .65), [(5, '−30%', 80)], c='#FF6A5A')
    lab(s, 540, 1000, 'đường minh họa', .3, 32)
    ha(s, 540, F+130, 90, 'worry', 'cheek')

@shot(128, sfx='rise@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 520, .05, lambda c: calendar(c, 540, 520, 360, 'NĂM NỮA', '10'))
    price(s, [3, 5, 3.6, 5.8, 4.8, 7, 6, 8.4], s.ramp(.1, .8), y=730, h=300, c='#8FE8B0')
    head(s, 'tiền để lâu chịu được biến động hơn', .15, 290, 40, '#1C7A44')
    ex(s, R=58, fy=F+225, pose='present')

@shot(129, sfx='thump@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, '2. quỹ dự phòng quan trọng hơn cả', .02, 290, 44, '#C8202C')
    put(s, 540, 640, .15, lambda c: (box(c, 320, 520, 440, 280, '#B8B8C8', 30, 9), box(c, 300, 480, 480, 70, '#D8D4E0', 20, 9), text(c, 'DỰ PHÒNG', 540, 690, 62, INK)))
    put(s, 540, 920, .55, lambda c: icon_shield(c, 540, 910, 190, '#3A8AD0'))
    ex(s, x=180, R=75, fy=F+185, pose='point_up', face='serious')

@shot(130, sfx='pop@.3 pop@.55 pop@.75')
def _(s):
    cr = S(s, 'green')
    head(s, 'vài tháng chi tiêu', .02, 290, 56)
    for k, t in enumerate(('an toàn', 'dễ rút', 'trước khi đầu tư')):
        card_txt(s, 500, 420+k*190, 700, 150, t, .25+k*.22, '#2A6A4A', size=60); check_mark(cr, 930, 420+k*190, 50, s.at(.35+k*.22))
    ex(s, R=65, fy=F+205, pose='present')

@shot(131, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); home(s, False); cr = s.cr
    put(s, 620, 700, .2, lambda c: (box(c, 450, 600, 340, 240, '#A8ACB8', 26, 9), box(c, 430, 560, 380, 70, '#C8CCD8', 18, 9), text(c, 'hộp thiếc', 620, 750, 46, INK)))
    act(s, BINH, 250, F+40, 140, 'happy', 'point_r')
    lab(s, 540, 350, 'như bác Bình, tập dự trữ ngoại hối', .25, 40)

@shot(132, sfx='thump@.4')
def _(s):
    cr = S(s, 'wine')
    head(s, '3. đa dạng ≠ mua tất cả', .02, 290, 50)
    for k in range(3): put(s, 220+k*320, 640, .15+k*.1, lambda c, k=k: (poly(c, [(110+k*320, 580), (330+k*320, 580), (300+k*320, 750), (140+k*320, 750)], '#B8783A', 8), coin(c, 220+k*320, 560, 62, ('$', '₫', '€')[k])))
    lab(s, 540, 890, 'để một lần sai không kết liễu bạn', .55, 44, '#C8202C')
    ex(s, pose='present')

@shot(133, sfx='coins@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'một số chuyên gia gợi ý', .02, 290, 46)
    pie(s, 540, 640, 260, .08*s.ramp(.25, .55), '#FFCE3C')
    lab(s, 540, 980, 'vàng ≈ 5–10% tài sản', .5, 52, '#8A6A1A')
    gold(s, 160, 640, 200, .3)
    ex(s, x=940, R=58, fy=F+225, pose='point_l')

@shot(134, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 500, 760, 200, 'gợi ý chung', .05, '#2A5A8A', size=72)
    card_txt(s, 540, 780, 760, 200, 'không phải quy tắc', .35, '#8A2A30', size=64)
    for k, who in enumerate((DUNG, PHUONG, KHOA)): act(s, who, 190+k*350, 1200, 62, 'calm', 'shrug', seed=k, shadow=False)
    ex(s, x=940, R=55, fy=F+230, pose='point_up')

@shot(135, sfx='thump@.45')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 640, .15, lambda c: (box(c, 390, 490, 300, 300, '#54506A', 50, 10), text(c, '?', 540, 720, 230, '#FFD97A')))
    head(s, 'không hiểu một tài sản...', .05, 300, 50)
    ha(s, 540, F+100, 100, 'think', 'think')

@shot(136, sfx='rise@.2 thump@.7')
def _(s):
    cr = S(s, 'night')
    price(s, [2, 2.6, 3.8, 5.4, 7.4, 9.4], s.ramp(.05, .55), y=360, h=440, c='#8FE8B0')
    put(s, 540, 930, .65, lambda c: warn(c, 540, 940, 190))
    head(s, 'mua chỉ vì đang tăng: DỪNG LẠI', .1, 290, 44, '#C8202C')
    ex(s, x=180, R=68, fy=F+200, pose='stop', face='serious')

# ---------------------------------------------------------------- Ha decides (137-149)
@shot(137, sfx='pop@.3')
def _(s):
    s.cam(1.0, 1.1); office(s); cr = s.cr
    ha(s, 540, F+40, 170, 'think', 'think')
    lab(s, 540, 420, 'trở lại với chị Hà', .2, 48)

@shot(138, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'cả ba đều có lý do chính đáng', .05, 330, 46, '#1C7A44')
    for k, (who, x) in enumerate(((DUNG, 200), (PHUONG, 540), (KHOA, 880))):
        act(s, who, x, 900, 85, 'happy', 'wave', seed=k, shadow=False)
        check_mark(cr, x, 960, 60, s.at(.4+k*.12))
    ha(s, 540, F+40, 100, 'glad', 'present', seed=4)

def reason(s, who, draw, t, c):
    act(s, who, 290, F, 140, 'happy', 'present')
    draw()
    card_txt(s, 760, 900, 500, 180, t, .45, c, size=46)

@shot(139, sfx='ding@.3 coins@.6')
def _(s):
    cr = S(s, 'wine'); reason(s, DUNG, lambda: gold(s, 760, 620, 400, .15), 'lâu đời, khan hiếm', '#8A6A1A')

@shot(140, sfx='ding@.3 coins@.6')
def _(s):
    cr = S(s, 'green'); reason(s, PHUONG, lambda: (put(s, 760, 620, .1, lambda c: globe(c, 760, 620, 170, s.t)), usd(s, 760, 620, 75, .3)), 'vị thế đặc biệt', '#2A6A4A')

@shot(141, sfx='ding@.3 coins@.6')
def _(s):
    cr = S(s, 'night'); reason(s, KHOA, lambda: btc(s, 760, 620, 180, .15), '21 triệu, cố định', '#A85A10')

@shot(142, sfx='fall@.3 fall@.55')
def _(s):
    cr = S(s, 'wine')
    head(s, 'thứ nào cũng có năm tệ', .02, 290, 50, '#C8202C')
    three(s, 560, .05, .1)
    for k, x in enumerate((200, 540, 880)): arrow(cr, (x, 800), (x, 960), '#FF6A5A', 34, s.ramp(.35+k*.12, .6+k*.12))
    ha(s, 540, F+120, 90, 'worry', 'cheek')

@shot(143, sfx='pop@.35')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 520, 760, 220, 'vàng? đô? coin?', .1, '#54506A', size=68); cross_mark(cr, 900, 420, 90, s.at(.5))
    head(s, 'đáp án không nằm ở một cái tên', .2, 300, 46)
    ha(s, 540, F+60, 130, 'think', 'shrug')

def jars(s, fills):
    cr = s.cr
    for k, (t, c) in enumerate((('dùng gần', '#4AA8E0'), ('dài hạn', '#8FE8B0'))):
        x = 300+k*480
        tank(s, x, 960, 380, 480, fills[k], '', c)
        lab(s, x, 430, t, .1+k*.2, 46)

@shot(144, sfx='coins@.35 coins@.65')
def _(s):
    cr = S(s, 'green'); jars(s, (.7*s.ramp(.3, .65), 0))
    head(s, 'tách tiền theo mục đích', .02, 290, 50, '#1C7A44')
    lab(s, 300, 1020, 'an toàn, dễ rút', .6, 40)
    ha(s, 540, F+130, 90, 'glad', 'present')

@shot(145, sfx='coins@.3 pop@.65')
def _(s):
    cr = S(s, 'green'); jars(s, (.7, .65*s.ramp(.1, .4)))
    gold(s, 650, 880, 160, .45); usd(s, 790, 840, 55, .55); btc(s, 900, 890, 55, .65)
    head(s, 'phần dài hạn: chia theo sức chịu đựng', .02, 290, 40)
    ha(s, 540, F+130, 90, 'glad', 'point_r')

@shot(146, sfx='thump@.4')
def _(s):
    s.cam(1.0, 1.08); home(s); cr = s.cr
    head(s, 'mất 1/3 mà mất ngủ? đừng dùng tiền đó', .05, 330, 38, '#C8202C')
    put(s, 800, 620, .25, lambda c: (ell(c, 800, 620, 110, 110, '#FFE9A0', 8), ell(c, 850, 590, 96, 96, '#232A4A', 0)))
    act(s, HA, 430, F+40, 160, 'worry', 'cheek')
    lab(s, 800, 830, 'trằn trọc', .5, 42)

@shot(147, sfx='ding@.3')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 460, 800, 220, 'KHÔNG phải lời khuyên đầu tư', .05, '#8A2A30', size=48)
    put(s, 540, 780, .45, lambda c: qmark(c, 540, 860, 300))
    lab(s, 540, 1000, 'không ai biết năm sau cái nào tăng', .55, 40)
    ex(s, x=940, R=58, fy=F+225, pose='shrug', face='serious')

@shot(148, sfx='ding@.45')
def _(s):
    cr = S(s, 'stage')
    head(s, 'người giữ sức mua tốt nhất...', .02, 290, 48)
    card_txt(s, 540, 620, 800, 240, 'chọn ĐÚNG tài sản', .4, '#54506A', size=62); cross_mark(cr, 910, 490, 100, s.at(.7))
    ex(s, pose='point_up')

@shot(149, sfx='ding@.3 ding@.65')
def _(s):
    cr = S(s, 'green')
    card_txt(s, 500, 470, 760, 200, 'hiểu rủi ro của mình', .15, '#2A6A4A', size=56); check_mark(cr, 940, 390, 60, s.at(.35))
    card_txt(s, 500, 750, 760, 200, 'không đặt cược tất cả', .55, '#2A6A4A', size=54); check_mark(cr, 940, 670, 60, s.at(.75))
    ha(s, 540, F+100, 100, 'glad', 'cheer')

# ---------------------------------------------------------------- series recap (150-158)
@shot(150, sfx='ding@.3')
def _(s):
    cr = S(s, 'plum')
    head(s, 'hết Series Vàng, USD và tỷ giá', .05, 300, 46)
    put(s, 540, 640, .15, lambda c: (box(c, 140, 590, 800, 100, '#2A2A48', 50, 9), box(c, 155, 605, 770*s.ramp(.2, .65), 70, '#3FBF5A', 35, 0)))
    lab(s, 540, 820, '10 tập', .6, 60, '#1C7A44')
    ex(s, pose='cheer', face='happy')

def recap(s, items, title_='chúng ta đã hiểu'):
    head(s, title_, .02, 290, 48)
    for k, (t, c) in enumerate(items):
        card_txt(s, 540, 430+k*190, 860, 150, t, .1+k*.26, c, size=48)

@shot(151, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'night')
    recap(s, (('vì sao người Việt giữ vàng', '#8A6A1A'), ('ai quyết định giá vàng', '#6A4A2A'), ('vì sao giá trong nước khác', '#8A2A30')))
    ex(s, pose='present')

@shot(152, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'night')
    recap(s, (('đô la lên xuống thì sao', '#2A6A4A'), ('vì sao đô tăng khi bất ổn', '#2A5A8A')))
    usd(s, 540, 870, 120, .6)
    ex(s, pose='point_up')

@shot(153, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'night')
    recap(s, (('vàng không trú mọi khủng hoảng', '#8A6A1A'), ('không in tiền để giàu được', '#8A2A30')))
    dong(s, 540, 880, 420, .6, 'in tiền'); cross_mark(cr, 540, 880, 120, s.at(.75))
    ex(s, pose='stop')

@shot(154, sfx='pop@.2 pop@.55')
def _(s):
    cr = S(s, 'night')
    recap(s, (('dự trữ ngoại hối là gì', '#6A3A6A'), ('tiền mạnh yếu nghĩa là gì', '#2A5A8A')))
    put(s, 540, 960, .6, lambda c: tank(s, 540, 1020, 260, 260, .65, '$'))
    ex(s, x=940, R=58, fy=F+225, pose='point_l', face='glad')

def market(s, k):
    obj(s, lambda c: box(c, 90, 400, 900, 560, '#101820', 26, 10), .2)
    cr = s.cr
    for j in range(12):
        o = 660+math.sin(j*1.3)*110-j*8; h = 90+(j % 3)*30; up = j % 4 != 1
        if j/12 <= k:
            line(cr, [(150+j*70, o-h*.8), (150+j*70, o+h*.8)], '#C8D8F0', 6)
            box(cr, 128+j*70, o-h/2, 44, h, '#3FBF5A' if up else '#E8503A', 6, 4)

@shot(155, sfx='rise@.35')
def _(s):
    cr = S(s, 'stage'); market(s, s.ramp(.1, .8))
    head(s, 'còn một lựa chọn: chứng khoán', .05, 290, 48)
    lab(s, 540, 920, 'đồ họa minh họa', .3, 32, '#54506A')
    ex(s, pose='point_up', face='glad')

@shot(156, sfx='pop@.3')
def _(s):
    cr = S(s, 'night'); market(s, 1)
    put(s, 540, 640, .2, lambda c: qmark(c, 540, 750, 340))
    head(s, 'nó hoạt động thế nào?', .1, 290, 52)
    ex(s, pose='think', face='think')

@shot(157, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'green')
    recap(s, (('sở giao dịch', '#2A5A8A'), ('cổ đông', '#2A6A4A'), ('khớp lệnh', '#6A3A6A')), 'là gì?')
    ex(s, pose='present', face='think')

@shot(158, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    next_ep(s, EXPERT, HA, 'CK?')
    lab(s, 540, 960, 'series mới: thị trường chứng khoán', .3, 40, '#C8202C')

outro(shot, 159, EXPERT, HA)
