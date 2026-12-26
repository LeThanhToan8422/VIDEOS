"""ep38 'Du tru ngoai hoi la gi?'. Bac Binh is a fictional grocer in Can Tho."""
import math
from engine import shot, clamp, ease, pop, mix, lit, soften
from kit import *

BINH = person(OLDMAN, top='#7A5A3A', hair='#8A848C')
KID = person(SON, top='#D98A3D')

def binh(s, x=540, fy=F, R=160, face='calm', pose='hang', **kw): act(s, BINH, x, fy, R, face, pose, **kw)

def grocery(s):
    room(s, 'shop', 1360); cr = s.cr
    box(cr, 190, 190, 700, 140, '#1F6A4A', 26, 9); text(cr, 'TẠP HÓA BÁC BÌNH', 540, 286, 60, '#FFFFFF', maxw=650)
    for j, y in enumerate((620, 830)):
        box(cr, 40, y, 1000, 26, '#8A5A32', 4, 5)
        for k in range(10):
            c = ('#E8503A', '#3A8AD0', '#F4BE2C', '#3F9A5A', '#C86AA8')[(k+j*2) % 5]
            if (k+j) % 3: box(cr, 62+k*100, y-105, 72, 105, c, 12, 6); ell(cr, 98+k*100, y-55, 22, 18, '#FFF4DC', 3)
            else: box(cr, 72+k*100, y-135, 50, 135, c, 20, 6); box(cr, 84+k*100, y-158, 26, 26, '#E8E4D8', 5, 4)
    for k, x in enumerate((60, 800)): box(cr, x, 1140, 230, 220, '#C8A060', 22, 8); text(cr, ('GẠO', 'MUỐI')[k], x+115, 1265, 46, '#4A2A10')
    soften(s, 4)

def tin(cr, x, y, w, open_=0., label='3 tháng'):
    """the biscuit tin with the emergency money; y = bottom"""
    h = w*.62
    if open_ > .05:
        for k in range(4): note(cr, x-w*.2+k*w*.13, y-h-w*.06*math.sin(k+1)-10, w*.42, rot=(k-1.5)*.16)
    box(cr, x-w/2, y-h, w, h, '#B8C0CC', 26, 9); box(cr, x-w*.42, y-h*.72, w*.84, h*.46, '#C8303A', 14, 6)
    text(cr, label, x, y-h*.4, w*.13, '#FFF4DC', maxw=w*.75)
    lid = y-h-w*.08-open_*w*.26; box(cr, x-w*.53, lid, w*1.06, w*.12, '#8A93A4', 14, 8)

def tin_at(s, x, y, w, a=0., open_=0., label='3 tháng'): put(s, x, y-w*.3, a, lambda c: tin(c, x, y, w, open_, label))

def flood(s, y=1220):
    obj(s, lambda c: sea(c, s.t, y, '#4A7A9A', 20), .1)

def rain_(s, n=40):
    for k in range(n):
        v = (s.t*1.3+k*.137) % 1; x = (k*263) % 1080; line(s.cr, [(x, v*1200+150), (x-14, v*1200+210)], '#BFE0F4', 5, .7)

# ---------------------------------------------------------------- bac Binh (1-17)
@shot(1, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.1, 540, 950); grocery(s)
    binh(s, 540, F+40, 170, 'glad', 'wave', walk=(-160, 0, .4))
    head(s, 'bác Bình · tiệm tạp hóa ở Cần Thơ', .3, 420, 44, '#C8202C')

@shot(2)
def _(s):
    s.cam(1.3, 1.42, 540, 930); grocery(s)
    binh(s, 540, F, 180, 'happy', 'explain')
    lab(s, 540, 610, 'nhân vật giả định', .1, 40)

@shot(3, sfx='coins@.55')
def _(s):
    s.cam(1.0, 1.08); grocery(s); cr = s.cr
    binh(s, 300, F+60, 145, 'happy', 'give', yaw=15)
    act(s, KID, 820, F+60, 145, 'happy', 'think', yaw=-20)
    for k in range(3):
        v = (s.u*1.4+k/3) % 1; obj(s, lambda c, v=v: note(c, mix(400, 720, v), 760-math.sin(v*math.pi)*120, 130), .1)
    head(s, 'tiền lãi → nhập thêm hàng', .4, 450, 46)

@shot(4, sfx='click@.35 ding@.65')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, 0, lambda c: wardrobe(c, 330, 300, 420, 620, s.ramp(.1, .35)))
    tin_at(s, 540, 820, 300, .35)
    head(s, 'đủ cho tiệm cầm cự 3 tháng', .6, 1000, 46)
    binh(s, 180, F+130, 105, 'calm', 'point_r')

@shot(5, sfx='rise@.2 thump@.7')
def _(s):
    s.cam(1.0, 1.1); street(s, night=True); cr = s.cr
    rain_(s); flood(s, mix(1420, 1180, s.ramp(.05, .6)))
    obj(s, lambda c: (boat(c, mix(1250, 800, s.ramp(.3, .9)), 1210+math.sin(s.t*3)*10, 300, False), box(c, mix(1250, 800, s.ramp(.3, .9))-80, 1100, 160, 70, '#C8A060', 12, 7)))
    head(s, 'lũ ngập đường, khách vắng', .2, 320, 50, '#C8202C')
    binh(s, 300, F+120, 130, 'worry', 'cheek')

@shot(6, sfx='thump@.35')
def _(s):
    cr = S(s, 'stage')
    obj(s, lambda c: (box(c, 160, 900, 760, 90, '#E8E4EE', 24, 8), box(c, 150, 770, 60, 300, '#8A90A8', 14, 7), box(c, 870, 840, 60, 230, '#8A90A8', 14, 7), box(c, 220, 840, 210, 80, '#FFFFFF', 34, 7)))
    act(s, BINH, 320, 900, 105, 'closed', 'hang', legs='sit', shadow=False)
    obj(s, lambda c: box(c, 400, 850, 500, 120, '#6AA0C8', 30, 8))
    put(s, 800, 600, .3, lambda c: (box(c, 720, 520, 160, 160, '#F4F4F8', 30, 8), box(c, 778, 540, 44, 120, '#E8303A', 6, 0), box(c, 740, 578, 120, 44, '#E8303A', 6, 0)))
    head(s, 'bác nằm viện cả tháng', .15, 320, 50)

@shot(7, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.1); grocery(s); cr = s.cr
    tin_at(s, 540, 1000, 440, .05, s.ramp(.3, .6))
    head(s, 'tiệm không phải đóng cửa', .5, 430, 52, '#1C7A44')
    binh(s, 180, F+110, 110, 'glad', 'present')

@shot(8, sfx='thump@.3 ding@.65')
def _(s):
    cr = S(s, 'stage')
    card_txt(s, 540, 450, 760, 190, 'vay nóng lãi cắt cổ', .1, '#8A2A30', size=54); cross_mark(cr, 930, 370, 70, s.at(.3))
    act(s, SELLER, 300, 1200, 108, 'happy', 'give', yaw=20)
    put(s, 540, 1090, .65, lambda c: box(c, 450, 1020, 180, 140, '#C8A060', 18, 8))
    binh(s, 780, 1200, 108, 'happy', 'take', yaw=-20)
    lab(s, 540, 700, 'nhà cung cấp vẫn cho nhập chịu', .6, 42, '#1C7A44')

SELLER = person(WOMAN, top='#B8603A', hair='#2A1C1A')

@shot(9, sfx='pop@.45')
def _(s):
    s.cam(1.0, 1.1); grocery(s); cr = s.cr
    tin_at(s, 760, 1000, 340, 0)
    act(s, KID, 290, F+50, 150, 'doubt', 'point_r', yaw=20)
    lab(s, 760, 620, 'nằm im, lãi: 0', .45, 44, '#C8202C')

@shot(10, sfx='pop@.1 ding@.6')
def _(s):
    s.cam(1.0, 1.08); grocery(s); cr = s.cr
    act(s, KID, 260, F+60, 140, 'doubt', 'shrug', yaw=15)
    binh(s, 800, F+60, 145, 'happy', 'explain', yaw=-15)
    bubble(cr, 400, 480, 620, 180, (280, 740), s.at(.05))
    if s.at(.05) > .9: text(cr, 'Sao ba không đem đi đầu tư?', 400, 495, 38, '#1C2438')
    bubble(cr, 690, 690, 600, 150, (800, 800), s.at(.6))
    if s.at(.6) > .9: text(cr, 'Không để kiếm lời', 690, 707, 46, '#C8202C')

@shot(11, sfx='thump@.3')
def _(s):
    s.cam(1.2, 1.35, 540, 900); grocery(s)
    binh(s, 540, F, 180, 'glad', 'chest')
    lab(s, 540, 590, 'để mình không gục ngã', .2, 50, '#C8202C')

@shot(12, sfx='rise@.25')
def _(s):
    cr = S(s, 'night')
    put(s, 540, 640, 0, lambda c: globe(c, 540, 620, mix(160, 330, s.ramp(.2, .8)), s.t))
    put(s, 540, 760, .1, lambda c: tin(c, 540, mix(800, 900, s.u), mix(200, 560, s.ramp(.2, .8)), 0, '?'))
    head(s, 'phóng to cho cả một quốc gia', .1, 290, 46)

@shot(13, sfx='ding@.2 coins@.5')
def _(s):
    cr = S(s, 'stage')
    tin_at(s, 540, 860, 640, 0, s.ramp(.2, .6), 'QUỐC GIA')
    head(s, 'DỰ TRỮ NGOẠI HỐI', .1, 300, 70, '#C8202C')
    ex(s, pose='point_up', face='glad')

@shot(14, sfx='pop@.2 pop@.4 pop@.6')
def _(s):
    cr = S(s, 'green')
    head(s, 'nước nào cũng có chiếc hộp', .02, 290, 46)
    for k, nm in enumerate(('Mỹ', 'Việt Nam', 'Trung Quốc', 'nước nhỏ')):
        x, y = 290+(k % 2)*500, 620+(k//2)*330
        tin_at(s, x, y, 300 if k < 3 else 210, .1+k*.18, 0, nm)
    ex(s, R=70, fy=F+190, pose='present')

@shot(15, sfx='click@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    put(s, 540, 760, .1, lambda c: safe(c, 540, 940, 440, 0))
    put(s, 540, 700, .55, lambda c: lock(c, 540, 700, 120))
    lab(s, 540, 270, 'ít người nhìn thấy', .6, 46)
    act(s, OFFICIAL, 190, F+120, 100, 'serious', 'hang')

@shot(16, sfx='rise@.3 coins@.6')
def _(s):
    cr = S(s, 'plum')
    tin_at(s, 540, 850, 600, 0, s.ramp(.15, .5), '?')
    put(s, 540, 400, .45, lambda c: qmark(c, 540, 450, 200))
    head(s, 'bên trong có gì, để làm gì?', .6, 990, 44)
    ex(s, R=75, fy=F+185, pose='point_up')

@shot(17, sfx='pop@.2 pop@.45 pop@.7')
def _(s):
    cr = S(s, 'stage')
    for k, t in enumerate(('vì sao quan trọng?', 'có tốn kém không?', 'Việt Nam đang ở đâu?')):
        card_txt(s, 540, 420+k*220, 820, 170, t, .1+k*.25, ('#2A5A8A', '#8A2A30', '#2A6A4A')[k], size=56)
    ex(s, pose='present')

# ---------------------------------------------------------------- what is in the box (18-30)
@shot(18, sfx='ding@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    card_txt(s, 540, 700, 860, 220, 'ngoại tệ + tài sản quốc tế', .2, '#1C2438', '#FFD97A', 52)
    lab(s, 540, 900, 'do ngân hàng trung ương nắm giữ', .55, 38)
    ex(s, pose='present')

@shot(19, sfx='coins@.4')
def _(s):
    cr = S(s, 'green')
    tin_at(s, 540, 850, 560, 0, s.ramp(.2, .7), 'dự trữ')
    head(s, 'sẵn sàng dùng khi cần', .2, 320, 54, '#1C7A44')
    ex(s, pose='point_up', face='glad')

@shot(20, sfx='pop@.2 pop@.45 ding@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'phần lớn', .02, 270, 48)
    put(s, 290, 620, .15, lambda c: doc(c, 290, 620, 320, 'TRÁI PHIẾU', ('đồng tiền mạnh',)))
    put(s, 780, 620, .4, lambda c: (safe(c, 780, 760, 300, 1.)))
    lab(s, 780, 830, 'tiền gửi', .45, 40)
    put(s, 540, 940, .65, lambda c: coin(c, 540, 940, 90, '$'))
    ex(s, x=180, R=78, fy=F+170, pose='point_up')

@shot(21, sfx='pop@.2 pop@.35 pop@.5 pop@.7')
def _(s):
    cr = S(s, 'night')
    head(s, 'cũng có các đồng khác', .02, 290, 48)
    for k, (sym, nm) in enumerate((('€', 'euro'), ('¥', 'yên Nhật'), ('£', 'bảng Anh'), ('元', 'nhân dân tệ'))):
        x, y = 290+(k % 2)*500, 520+(k//2)*320
        put(s, x, y, .1+k*.17, lambda c, x=x, y=y, sym=sym, k=k: coin(c, x, y, 110 if k < 3 else 80, sym if k < 3 else 'CNY'))
        lab(s, x, y+165, nm, .15+k*.17, 38)
    ex(s, R=68, fy=F+195, pose='present')

@shot(22, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    for k in range(6):
        put(s, 340+(k % 3)*200, 780-(k//3)*100, .1+k*.07, lambda c, k=k: gold_bar(c, 340+(k % 3)*200, 780-(k//3)*100, 190))
    head(s, 'ngoài ra còn có VÀNG', .1, 320, 56, '#8A6A1A')
    ex(s, pose='point_up', face='glad')

@shot(23, sfx='pop@.35')
def _(s):
    cr = S(s, 'plum')
    head(s, 'do Quỹ Tiền tệ Quốc tế (IMF) phát hành', .05, 290, 40)
    put(s, 540, 620, .4, lambda c: coin(c, 540, 620, 240, 'SDR', '#8AD0E8'))
    lab(s, 540, 940, 'quyền rút vốn đặc biệt', .55, 48)
    ex(s, pose='present')

@shot(24, sfx='rise@.3 ding@.65')
def _(s):
    cr = S(s, 'night')
    head(s, 'toàn thế giới, cuối 2025 (theo IMF)', .05, 290, 40)
    put(s, 540, 520, .1, lambda c: globe(c, 540, 520, 150, s.t))
    panel(s, 540, 840, 800, 300, 'dự trữ bằng ngoại tệ', '≈ 13.000 tỷ USD', 90, .4, '#FFD97A')
    ex(s, R=72, fy=F+195, pose='point_up', face='wow')

@shot(25, sfx='pop@.25 pop@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, 'tỷ trọng trong dự trữ ngoại tệ', .02, 270, 44)
    pie(s, 540, 640, 270, .57*s.ramp(.1, .5), '#3F9A5A')
    lab(s, 800, 530, 'USD ≈ 57%', .45, 50, '#1C7A44')
    lab(s, 280, 820, 'nhân dân tệ ≈ 2%', .65, 42, '#C8202C')
    ex(s, R=72, fy=F+195, pose='present')

@shot(26, sfx='coins@.35')
def _(s):
    cr = S(s, 'green')
    head(s, 'vàng được tính riêng', .02, 270, 50, '#8A6A1A')
    pie(s, 540, 620, 250, .18*s.ramp(.25, .65), '#F4BE2C')
    lab(s, 540, 960, 'ngân hàng trung ương ≈ 18% vàng trên mặt đất', .55, 36)
    ex(s, R=72, fy=F+195, pose='point_up')

@shot(27, sfx='thump@.35 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'KHÔNG PHẢI', .02, 280, 60, '#C8202C')
    card_txt(s, 500, 480, 760, 200, 'tiền chính phủ chi hằng ngày', .2, '#54506A', size=46); cross_mark(cr, 940, 400, 70, s.at(.4))
    card_txt(s, 500, 760, 760, 200, 'tiền của người dân', .55, '#54506A', size=52); cross_mark(cr, 940, 680, 70, s.at(.75))
    ex(s, pose='stop', face='serious')

@shot(28, sfx='click@.3')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG TRUNG ƯƠNG'); cr = s.cr
    put(s, 540, 760, .1, lambda c: safe(c, 540, 940, 420, 1.))
    lab(s, 540, 270, 'tài sản của NHTW, cho chính sách tiền tệ', .4, 38)
    act(s, OFFICIAL, 880, F+90, 115, 'calm', 'point_l', yaw=-20)

@shot(29, sfx='ding@.3 ding@.7')
def _(s):
    cr = S(s, 'stage')
    head(s, 'nhất là để giữ', .02, 280, 46)
    panel(s, 290, 640, 440, 420, 'đồng tiền', 'ổn định', 80, .15, '#8FE8B0')
    panel(s, 790, 640, 440, 420, 'quốc gia', 'trả được nợ', 62, .55, '#FFD97A')
    ex(s, pose='present')

@shot(30, sfx='pop@.3')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .1, lambda c: qmark(c, 540, 720, 380))
    head(s, 'vậy dùng nó để làm gì?', .15, 290, 54)
    ex(s, pose='think', face='think')

# ---------------------------------------------------------------- four uses (31-48)
USES = ('can thiệp tỷ giá', 'bảo đảm thanh toán', 'tạo niềm tin', 'đệm khủng hoảng')

def use(s, n):
    head(s, f'công dụng {n}', .02, 260, 40, '#54506A')
    card_txt(s, 540, 390, 820, 130, USES[n-1].upper(), .04, '#1C2438', '#FFD97A', 56)

@shot(31, sfx='pop@.2 pop@.35 pop@.5 pop@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, 'bốn công dụng chính', .02, 280, 54)
    for k, t in enumerate(USES): card_txt(s, 540, 420+k*170, 760, 135, f'{k+1}. {t}', .15+k*.16, ('#2A5A8A', '#2A6A4A', '#6A3A6A', '#8A2A30')[k], size=48)
    ex(s, R=72, fy=F+195, pose='point_up')

@shot(32, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); use(s, 1)
    put(s, 540, 740, .2, lambda c: scale(c, math.sin(s.t*2)*.1, lambda c2, x, y: coin(c2, x, y-40, 70, '$'), lambda c2, x, y: coin(c2, x, y-40, 70, '₫', '#F4A23C'), 540, 560, 280))
    ex(s, x=180, R=75, fy=F+185, pose='point_up')

def crowd(s, fy=1050, face='worry', pose='cheer', R=65):
    for k, x in enumerate((180, 330, 480)):
        act(s, (MAN, WOMAN, BOSS)[k], x, fy, R, face, pose, seed=k, shadow=False)

@shot(33, sfx='rise@.3')
def _(s):
    cr = S(s, 'wine'); use(s, 1)
    put(s, 800, 640, .1, lambda c: coin(c, 800, 640, 140, '$'))
    for k in range(3): arrow(cr, (340+k*70, 860), (640+k*40, 700+k*30), '#FFD97A', 18, s.ramp(.2+k*.15, .45+k*.15))
    crowd(s, 1090, 'worry', 'point_up', 66)
    lab(s, 800, 860, 'ai cũng muốn mua', .55, 40, '#C8202C')
    ex(s, x=880, R=70, fy=F+190, pose='present', face='serious')

@shot(34, sfx='coins@.3 coins@.6')
def _(s):
    cr = S(s, 'stage'); use(s, 1)
    tin_at(s, 270, 860, 360, 0, .8, 'dự trữ')
    for k in range(5):
        v = (s.u*1.5+k/5) % 1
        if s.u > .25: obj(s, lambda c, v=v: coin(c, mix(330, 830, v), 690-math.sin(v*math.pi)*180, 48, '$'), .1)
    put(s, 850, 840, .1, lambda c: (box(c, 720, 780, 260, 130, '#3A6AA8', 20, 8), text(c, 'THỊ TRƯỜNG', 850, 860, 34, '#FFFFFF')))
    lab(s, 540, 1000, 'bán đô la → làm dịu cơn khát', .6, 44)
    act(s, OFFICIAL, 180, F+150, 90, 'serious', 'give')

@shot(35, sfx='coins@.3')
def _(s):
    cr = S(s, 'green'); use(s, 1)
    tin_at(s, 270, 860, 360, 0, .8, 'dự trữ')
    for k in range(5):
        v = (s.u*1.5+k/5) % 1
        if s.u > .25: obj(s, lambda c, v=v: coin(c, mix(830, 330, v), 690-math.sin(v*math.pi)*180, 48, '$'), .1)
    put(s, 850, 840, .1, lambda c: (box(c, 720, 780, 260, 130, '#3A6AA8', 20, 8), text(c, 'THỊ TRƯỜNG', 850, 860, 34, '#FFFFFF')))
    lab(s, 540, 1000, 'đồng nội tệ lên quá mức → mua đô la vào', .5, 38)
    ex(s, R=68, fy=F+195, pose='point_up')

@shot(36, sfx='ding@.4')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NGÂN HÀNG NHÀ NƯỚC'); cr = s.cr
    card_txt(s, 540, 700, 800, 200, 'Việt Nam cũng làm theo cách này', .25, '#2A6A4A', size=46)
    act(s, OFFICIAL, 540, F+150, 105, 'calm', 'present')

@shot(37, sfx='pop@.3')
def _(s):
    cr = S(s, 'stage'); use(s, 2)
    put(s, 540, 700, .2, lambda c: doc(c, 540, 720, 400, 'HÓA ĐƠN', ('trả bằng ngoại tệ',), 'ĐẾN HẠN', s.ramp(.55, .75)))
    ex(s, x=180, R=75, fy=F+185, pose='point_up')

@shot(38, sfx='pop@.25 pop@.45 pop@.65 pop@.8')
def _(s):
    cr = S(s, 'night'); use(s, 2)
    put(s, 250, 640, .1, lambda c: oil(c, 250, 720, 180)); lab(s, 250, 790, 'xăng dầu', .15, 38)
    put(s, 750, 640, .3, lambda c: factory(c, 750, 720, 270)); lab(s, 750, 790, 'máy móc', .35, 38)
    put(s, 250, 920, .5, lambda c: (box(c, 150, 870, 200, 110, '#C8A060', 18, 8))); lab(s, 250, 1040, 'nguyên liệu', .55, 38)
    put(s, 750, 920, .7, lambda c: note(c, 750, 920, 300, label='NỢ NN')); lab(s, 750, 1040, 'trả nợ nước ngoài', .75, 38)

@shot(39, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'wine'); use(s, 2)
    put(s, 290, 750, 0, lambda c: tank(s, 290, 960, 300, 420, mix(.8, 0, s.ramp(.1, .55)), 'ngoại tệ'))
    put(s, 800, 720, .5, lambda c: oil(c, 800, 800, 180)); cross_mark(cr, 800, 690, 100, s.at(.65))
    lab(s, 800, 900, 'không nhập được', .7, 40, '#C8202C')
    ex(s, R=68, fy=F+195, pose='shrug', face='worry')

@shot(40, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); use(s, 2)
    put(s, 540, 720, .1, lambda c: (icon_shield(c, 540, 710, 400, '#3F8A5A'), coin(c, 540, 830, 80, '$')))
    ex(s, pose='present', face='glad')

@shot(41, sfx='rise@.35')
def _(s):
    cr = S(s, 'stage'); use(s, 2)
    head(s, 'ngưỡng tham khảo', .2, 540, 42)
    for k in range(3):
        put(s, 260+k*280, 760, .35+k*.15, lambda c, k=k: calendar(c, 260+k*280, 760, 230, 'NHẬP KHẨU', f'T{k+1}'))
    lab(s, 540, 970, '≈ 3 tháng nhập khẩu (mỗi nước khác nhau)', .7, 38)
    ex(s, R=68, fy=F+195, pose='point_up')

@shot(42, sfx='ding@.3')
def _(s):
    cr = S(s, 'green'); use(s, 3)
    put(s, 540, 720, .2, lambda c: icon_shield(c, 540, 710, 420, '#3A8AD0'))
    ex(s, pose='point_up', face='glad')

@shot(43, sfx='pop@.35')
def _(s):
    s.cam(1.0, 1.08); stage(s, 'night'); cr = s.cr; use(s, 3)
    for k in range(3):
        box_y = 900-k*110
        put(s, 700, box_y, .1+k*.1, lambda c, y=box_y: (box(c, 560, y-55, 300, 100, '#8AD0A0', 16, 8), text(c, 'DỰ TRỮ', 710, y+10, 40, '#14402A')))
    act(s, BOSS, 250, 1150, 110, 'think', 'think', yaw=20)
    lab(s, 250, 560, 'nhà đầu tư, xếp hạng', .35, 36)
    ex(s, R=68, fy=F+195, pose='present')

@shot(44, sfx='coins@.3 ding@.6')
def _(s):
    cr = S(s, 'green'); use(s, 3)
    act(s, BOSS, 230, 1150, 110, 'happy', 'give', yaw=20)
    for k in range(4):
        v = (s.u*1.4+k/4) % 1; obj(s, lambda c, v=v: note(c, mix(350, 720, v), 800-math.sin(v*math.pi)*140, 140), .1)
    put(s, 830, 900, .1, lambda c: factory(c, 830, 980, 300))
    lab(s, 540, 560, 'yên tâm cho vay và đầu tư', .35, 46, '#1C7A44')
    ex(s, R=68, fy=F+195, pose='point_up', face='glad')

@shot(45, sfx='fall@.35')
def _(s):
    cr = S(s, 'stage'); use(s, 3)
    a = s.ramp(.15, .65)
    put(s, 290, 750, 0, lambda c: bar(c, 290, 940, 300, 420-200*a, '#E8A23A', 'nhà nước'))
    put(s, 790, 750, 0, lambda c: bar(c, 790, 940, 300, 400-200*a, '#E8502A', 'doanh nghiệp'))
    arrow(cr, (540, 560), (540, 860), '#3FBF5A', 36, a)
    lab(s, 540, 1085, 'chi phí vay giảm (minh họa)', .5, 38)
    ex(s, R=65, fy=F+200, pose='present')

@shot(46, sfx='ding@.3')
def _(s):
    cr = S(s, 'wine'); use(s, 4)
    put(s, 540, 740, .2, lambda c: (box(c, 240, 700, 600, 200, '#C86A8A', 90, 9), line(c, [(300, 780), (780, 780)], '#FFF4DC', 8, .6), text(c, 'ĐỆM', 540, 850, 70, '#FFFFFF')))
    ex(s, pose='point_up')

@shot(47, sfx='rise@.2 fall@.5')
def _(s):
    cr = S(s, 'night'); use(s, 4)
    head(s, 'vốn rút ra đột ngột · châu Á 1997', .1, 520, 40, '#C8202C')
    tin_at(s, 280, 920, 340, 0, .6, 'dự trữ')
    for k in range(5):
        v = (s.u*1.5+k/5) % 1; obj(s, lambda c, v=v, k=k: note(c, mix(520, 1180, v), 760+math.sin(k*2+v*6)*80, 150, rot=math.sin(v*7+k)*.5), .1)
    lab(s, 540, 1000, 'dự trữ cho thời gian xoay xở', .6, 42)
    ex(s, R=68, fy=F+195, pose='present', face='serious')

@shot(48, sfx='thump@.55')
def _(s):
    cr = S(s, 'wine')
    tin_at(s, 540, 860, 560, 0, 1, 'TRỐNG') if s.u < .02 else tin_at(s, 540, 860, 560, 0, 0, 'TRỐNG')
    head(s, '1997: chiếc hộp trống thì sao?', .2, 320, 50, '#C8202C')
    ex(s, pose='point_up', face='serious')

# ---------------------------------------------------------------- Thailand 1997 (49-59)
@shot(49, sfx='click@.35 coins@.6')
def _(s):
    s.cam(1.0, 1.1); street(s); cr = s.cr
    head(s, 'Thái Lan, giữa thập niên 1990', .05, 290, 46)
    put(s, 290, 620, .15, lambda c: coin(c, 290, 620, 130, 'baht', '#8AD0A0'))
    put(s, 790, 620, .25, lambda c: coin(c, 790, 620, 130, '$'))
    line(cr, [(430, 620), (650, 620)], '#FFD97A', 26, s.at(.35)); put(s, 540, 620, .4, lambda c: lock(c, 540, 640, 110))
    lab(s, 540, 830, 'neo baht vào đô la, vay nhiều ngoại tệ', .6, 40)
    ex(s, R=90, fy=F+140, pose='point_up')

@shot(50, sfx='rise@.2 fall@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'nhà đầu tư nghi ngờ → bán baht', .05, 280, 44, '#C8202C')
    for k in range(8):
        v = (s.u*1.5+k/8) % 1; obj(s, lambda c, v=v, k=k: coin(c, 150+k*112, mix(400, 900, v), 62, 'baht', '#8AD0A0'), .1)
    for k, x in enumerate((180, 540, 900)): act(s, (BOSS, MAN, WOMAN)[k], x, 1130, 62, 'worry', 'stop', seed=k, shadow=False)
    ex(s, R=65, fy=F+200, pose='present', face='serious')

@shot(51, sfx='coins@.3 coins@.6')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NHTW THÁI LAN'); cr = s.cr
    tin_at(s, 290, 920, 380, 0, .8, 'dự trữ')
    for k in range(5):
        v = (s.u*1.8+k/5) % 1; obj(s, lambda c, v=v: coin(c, mix(360, 900, v), 750-math.sin(v*math.pi)*200, 50, '$'), .1)
    put(s, 880, 880, 0, lambda c: coin(c, 880, 900, 90, 'baht', '#8AD0A0'))
    lab(s, 540, 270, 'bán đô la để chống đỡ', .3, 46, '#C8202C')
    act(s, OFFICIAL, 700, F+140, 95, 'worry', 'give')

@shot(52, sfx='fall@.2 thump@.7')
def _(s):
    cr = S(s, 'wine')
    put(s, 540, 700, 0, lambda c: tank(s, 540, 960, 420, 520, mix(.55, .04, s.ramp(.05, .75)), 'dự trữ'))
    head(s, 'nhưng dự trữ không đủ dày', .15, 300, 50, '#C8202C')
    ex(s, x=180, R=72, fy=F+190, pose='shrug', face='worry')

@shot(53, sfx='thump@.25 fall@.45')
def _(s):
    cr = S(s, 'night')
    put(s, 250, 520, .05, lambda c: calendar(c, 250, 520, 300, 'THÁNG 7/1997', '2'))
    head(s, 'thả nổi đồng baht', .2, 280, 52, '#C8202C')
    put(s, 760, 600, .1, lambda c: coin(c, 760, mix(520, 900, s.ramp(.45, .8)), 130, 'baht', '#8AD0A0'))
    arrow(cr, (960, 500), (960, 900), '#FF6A5A', 34, s.ramp(.45, .8))
    lab(s, 420, 920, 'mất giá rất mạnh', .6, 44)
    ex(s, R=70, fy=F+195, pose='point_up', face='shock')

@shot(54, sfx='thump@.2 thump@.45 thump@.65')
def _(s):
    cr = S(s, 'stage')
    head(s, 'khủng hoảng lan nhanh', .02, 290, 50, '#C8202C')
    for k, (x, y, nm) in enumerate(((220, 560, 'Thái Lan'), (760, 500, 'Hàn Quốc'), (380, 860, 'Indonesia'), (850, 850, 'nhiều nước'))):
        put(s, x, y, .05+k*.2, lambda c, x=x, y=y: flame(c, x, y+80, .9, s.t+x)); lab(s, x, y+140, nm, .1+k*.2, 38)
    for a_, b_ in (((290, 540), (660, 490)), ((320, 610), (370, 750)), ((500, 860), (740, 850))):
        arrow(cr, a_, b_, '#FFD97A', 14, s.ramp(.25, .75))
    ex(s, R=65, fy=F+200, pose='present', face='shock')

@shot(55, sfx='rise@.35 thump@.7')
def _(s):
    cr = S(s, 'wine')
    head(s, 'nợ đô la phình ra', .05, 290, 52, '#C8202C')
    a = s.ramp(.2, .7)
    put(s, 640, 700, 0, lambda c: (box(c, 640-150-60*a, 880-280-240*a, 300+120*a, 280+240*a, '#54506A', 24, 9), text(c, 'NỢ $', 640, 800, 90, '#FFFFFF')))
    act(s, MAN, 210, 1060, 110, 'shock', 'cheek')
    ex(s, x=920, R=68, fy=F+190, pose='point_l', face='serious')

@shot(56, sfx='ding@.45')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='QUỸ TIỀN TỆ QUỐC TẾ (IMF)'); cr = s.cr
    put(s, 540, 640, .25, lambda c: buoy(c, 540, 660, 210))
    for k, x in enumerate((220, 540, 860)): act(s, (MAN, WOMAN, BOSS)[k], x, 1150, 70, 'worry', 'cheer', seed=k)
    lab(s, 540, 270, 'nhờ hỗ trợ khẩn cấp', .4, 46, '#C8202C')

@shot(57, sfx='coins@.3 coins@.55 ding@.8')
def _(s):
    cr = S(s, 'green')
    head(s, 'bài học: tích lũy dự trữ như bảo hiểm', .1, 280, 40, '#1C7A44')
    put(s, 540, 700, 0, lambda c: tank(s, 540, 960, 420, 520, mix(.1, .95, s.ramp(.1, .8)), 'dự trữ'))
    put(s, 850, 560, .7, lambda c: icon_shield(c, 850, 560, 200, '#3A8AD0'))
    ex(s, x=180, R=72, fy=F+190, pose='present', face='glad')

@shot(58, sfx='ding@.3')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 640, .05, lambda c: globe(c, 540, 640, 260, s.t))
    for k, (x, y) in enumerate(((230, 500), (850, 520), (300, 860), (800, 860))): tin_at(s, x, y, 200, .2+k*.12, 0, 'châu Á')
    head(s, 'nhiều nền kinh tế châu Á dự trữ lớn', .15, 290, 40)
    ex(s, R=68, fy=F+195, pose='point_up')

@shot(59, sfx='pop@.35')
def _(s):
    cr = S(s, 'plum')
    put(s, 540, 620, .2, lambda c: qmark(c, 540, 720, 380))
    head(s, 'ai đang giữ nhiều nhất?', .15, 290, 54, '#C8202C')
    ex(s, pose='think', face='think')

# ---------------------------------------------------------------- China and gold (60-72)
@shot(60, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    tin_at(s, 540, 860, 640, 0, s.ramp(.2, .6), 'TRUNG QUỐC')
    head(s, 'lớn nhất thế giới', .3, 290, 56, '#8A6A1A')
    ex(s, pose='point_up', face='glad')

@shot(61, sfx='rise@.35')
def _(s):
    cr = S(s, 'night')
    head(s, 'công bố đầu tháng 12/2026', .05, 290, 44)
    panel(s, 540, 640, 820, 420, 'dự trữ ngoại hối cuối tháng 11', '≈ 3.384 tỷ USD', 100, .4, '#FFD97A')
    ex(s, pose='present')

@shot(62, sfx='fall@.25')
def _(s):
    cr = S(s, 'wine')
    panel(s, 290, 640, 420, 400, 'trong tháng', '≈ −21 tỷ', 90, .1, '#FF8A6A')
    put(s, 790, 540, .5, lambda c: (coin(c, 720, 560, 80, '$'), coin(c, 870, 620, 80, '€')))
    lab(s, 790, 780, 'do tỷ giá', .55, 40); lab(s, 790, 880, 'và giá tài sản', .65, 40)
    ex(s, pose='point_up')

@shot(63, sfx='coins@.3 coins@.6')
def _(s):
    s.cam(1.0, 1.12); stage(s, 'night'); cr = s.cr
    head(s, 'âm thầm mua vàng đều đặn', .1, 290, 48, '#8A6A1A')
    tin_at(s, 540, 960, 420, 0, 1, 'Trung Quốc')
    for k in range(3):
        v = (s.u*1.2+k/3) % 1; obj(s, lambda c, v=v, k=k: gold_bar(c, 540+(k-1)*90, mix(360, 640, v), 150, ''), .15)
    act(s, OFFICIAL, 180, F+140, 95, 'calm', 'hang', look=(.6, -.6))

@shot(64, sfx='ding@.55')
def _(s):
    s.cam(1.0, 1.08); bank(s, sign='NHTW TRUNG QUỐC'); cr = s.cr
    panel(s, 540, 700, 800, 340, 'vàng dự trữ cuối tháng 11', '≈ 78,94 triệu oz', 84, .35, '#FFD97A')
    ex(s, pose='point_up')

@shot(65, sfx='coins@.35')
def _(s):
    cr = S(s, 'green')
    panel(s, 540, 500, 700, 300, 'thêm trong tháng', '+640 nghìn oz', 90, .1, '#FFD97A')
    for k in range(6):
        put(s, 340+(k % 3)*200, 930-(k//3)*95, .45+k*.07, lambda c, k=k: gold_bar(c, 340+(k % 3)*200, 930-(k//3)*95, 190))
    lab(s, 540, 740, '≈ hai chục tấn', .6, 48)
    ex(s, R=68, fy=F+195, pose='present')

@shot(66, sfx='coins@.4 ding@.7')
def _(s):
    cr = S(s, 'stage')
    put(s, 540, 500, .05, lambda c: globe(c, 540, 500, 160, s.t))
    panel(s, 540, 840, 800, 300, 'NHTW thế giới mua ròng, 2025', '≈ 863 tấn vàng', 86, .35, '#FFD97A')
    ex(s, R=68, fy=F+200, pose='point_up', face='wow')

@shot(67, sfx='pop@.35')
def _(s):
    cr = S(s, 'plum')
    put(s, 280, 640, .1, lambda c: note(c, 280, 640, 360, label='ngoại tệ'))
    arrow(cr, (470, 640), (620, 640), '#FFD97A', 30, s.ramp(.25, .5))
    put(s, 800, 640, .35, lambda c: gold_bar(c, 800, 660, 320))
    put(s, 540, 430, .55, lambda c: qmark(c, 540, 480, 200))
    head(s, 'vì sao chuyển sang vàng?', .1, 270, 48)
    ex(s, pose='think', face='think')

@shot(68, sfx='thump@.55')
def _(s):
    cr = S(s, 'night')
    head(s, 'sau 2022', .02, 270, 52, '#C8202C')
    put(s, 540, 650, .1, lambda c: safe(c, 540, 850, 440, 0))
    put(s, 540, 620, .5, lambda c: (lock(c, 540, 660, 220)))
    lab(s, 540, 960, 'tài sản ngoại tệ của Nga bị phong tỏa', .6, 40)
    ex(s, R=68, fy=F+200, pose='point_up', face='serious')

@shot(69, sfx='click@.3 ding@.7')
def _(s):
    cr = S(s, 'stage')
    panel(s, 290, 620, 440, 400, 'ở nước ngoài', 'có thể bị đóng băng', 44, .15, '#FF8A6A')
    put(s, 290, 640, .3, lambda c: lock(c, 290, 660, 140))
    panel(s, 790, 620, 440, 400, 'vàng trong nước', 'thì không', 70, .6, '#8FE8B0')
    put(s, 790, 640, .7, lambda c: gold_bar(c, 790, 650, 240))
    ex(s, pose='present')

@shot(70, sfx='ding@.3')
def _(s):
    cr = S(s, 'green')
    put(s, 540, 640, .1, lambda c: gold_bar(c, 540, 680, 500))
    head(s, 'vàng không thuộc quốc gia nào', .4, 300, 48, '#8A6A1A')
    lab(s, 540, 920, 'bớt lệ thuộc một đồng tiền', .15, 42)
    ex(s, pose='point_up', face='glad')

@shot(71, sfx='thump@.35')
def _(s):
    cr = S(s, 'wine')
    card_txt(s, 540, 600, 780, 240, 'rời bỏ đô la hàng loạt', .05, '#54506A', size=58); cross_mark(cr, 920, 470, 100, s.at(.35))
    ex(s, pose='stop', face='serious')

@shot(72, sfx='ding@.4')
def _(s):
    cr = S(s, 'stage')
    head(s, 'tỷ trọng đô la', .02, 270, 48)
    pie(s, 540, 640, 260, .57*s.ramp(.1, .5), '#3F9A5A')
    lab(s, 540, 960, 'vẫn ≈ 57%, giảm rất chậm', .45, 46)
    ex(s, R=72, fy=F+195, pose='present')

import ep38b  # noqa: E402,F401
