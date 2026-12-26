"""Model sheets for rig2: turnaround, expressions, hands, poses. -> build/rig2/*.png"""
import sys, pathlib, math, cairo
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from rig2 import *

OUT = pathlib.Path(__file__).resolve().parents[3]/'build'/'rig2'; OUT.mkdir(parents=True, exist_ok=True)

def text(cr, s, x, y, size=34, col=INK):
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); ex = cr.text_extents(s)
    cr.move_to(x-ex.x_advance/2, y); cr.set_source_rgb(*col); cr.show_text(s)

def sheet(w, h, title):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cr = cairo.Context(sf)
    cr.set_source_rgb(*H('#EFE6D8')); cr.paint(); text(cr, title, w/2, 70, 50)
    return sf, cr

def card(cr, x, y, w, h, col='#DCCFBE'):
    cr.rectangle(x, y, w, h); cr.set_source_rgb(*H(col)); cr.fill()

def floor(cr, x, y, r):
    oval(cr, x, y, r, r*.14); cr.set_source_rgba(.2, .1, .1, .18); cr.fill()

from rig2_sheet_lib import phone


# 1) turnaround
sf, cr = sheet(2160, 1640, 'XOAY NGƯỜI: trước · nghiêng 3/4 · ngang · sau lưng')
for row, (c, name) in enumerate(((QUAN, 'Anh Quân'), (ME, 'Mẹ Quân'))):
    fy = 790+row*760
    card(cr, 30, fy-640, 2100, 720, '#E4D9C8' if row == 0 else '#E8D6DA')
    for k, (yaw, lab) in enumerate(((0, 'Trước'), (38, '3/4'), (90, 'Ngang'), (-38, '3/4 trái'), (180, 'Sau lưng'))):
        x = 260+k*410; floor(cr, x, fy, 130); figure(cr, x, fy, 118, c, yaw=yaw)
        text(cr, lab, x, fy+60, 30)
    text(cr, name, 465, fy+62, 34, H('#8A2A3A'))
sf.write_to_png(str(OUT/'1_turn.png'))

# 2) expressions + hands
sf, cr = sheet(2160, 1900, 'BIỂU CẢM VÀ BÀN TAY')
faces = (('Bình thường', {}), ('Vui', dict(eyes='happy', mouth='grin', blush=True, brow=(.3, -.1))),
         ('Sững người', dict(eyes='wide', mouth='gasp', brow=(.8, -.35), sweat=1)), ('Lo lắng', dict(mouth='wavy', brow=(.4, -.8))),
         ('Nghi ngờ', dict(eyes='half', mouth='flat', brow=(-.1, .5), look=(.7, 0))), ('Nghĩ', dict(mouth='flat', brow=(.45, .1), look=(.6, -.9))),
         ('Đang nói', dict(mouth='open', brow=(.3, 0))), ('Buồn', dict(eyes='closed', mouth='frown', brow=(.1, -.8))))
for row, c in enumerate((QUAN, ME)):
    for k, (lab, e) in enumerate(faces):
        x = 180+(k % 4)*600 if False else 150+k*266; y = 330+row*420
        card(cr, x-128, y-190, 256, 390)
        head(cr, x, y, 100, c, 0 if k % 3 else 18, e)
        text(cr, lab, x, y+175, 28)
for k, (kind, lab) in enumerate((('relax', 'Thả lỏng'), ('open', 'Xòe'), ('fist', 'Nắm'), ('point', 'Chỉ'), ('pinch', 'Nhón'), ('grip', 'Cầm đồ'))):
    x = 200+k*352; y = 1350
    card(cr, x-166, y-180, 332, 420)
    R = 250
    if kind == 'grip':
        hand(cr, (x-10, y+150), -math.pi/2, R, QUAN['skin'], kind, 1, 'back'); phone(x+22, y-10, 110, 230)(cr); hand(cr, (x-10, y+150), -math.pi/2, R, QUAN['skin'], kind, 1, 'thumb')
    else:
        hand(cr, (x, y+140), -math.pi/2, R, QUAN['skin'], kind, 1)
    text(cr, lab, x, y+225, 32)
sf.write_to_png(str(OUT/'2_face_hand.png'))

# 3) acting poses
sf, cr = sheet(2160, 1900, 'TƯ THẾ DIỄN')
R = 112
def cell(k):
    x, y = 290+(k % 4)*527, 830+(k//4)*900
    card(cr, x-250, y-700, 500, 820); floor(cr, x, y, 150); return x, y
def chest(y, sit=False): return y-R*(.86 if sit else 1.62)-R*1.28+R*.45

x, y = cell(0); ch = chest(y)
figure(cr, x, y, R, QUAN, expr=dict(mouth='flat', brow=(.1, -.2), look=(0, .8)), arms=((-.36, .5, 'grip', -55), (.36, .5, 'grip', -125)), tilt=.05,
       prop=phone(x, ch+R*.36, R*.66, R*1.05))
text(cr, 'Xem điện thoại', x, y+90)
x, y = cell(1)
figure(cr, x, y, R, QUAN, yaw=18, expr=dict(mouth='flat', brow=(.45, .2), look=(.3, -.9)), arms=((.3, .52, 'fist', -5), (.28, -.2, 'pinch', -115)), tilt=-.08)
text(cr, 'Suy nghĩ', x, y+90)
x, y = cell(2)
figure(cr, x, y, R, QUAN, expr=dict(eyes='wide', mouth='gasp', brow=(.8, -.4), sweat=1), arms=((-1.02, -.62, 'open', -105), (1.02, -.62, 'open', -75)))
text(cr, 'Sững người', x, y+90)
x, y = cell(3)
figure(cr, x, y, R, ME, yaw=-42, expr=dict(mouth='open', brow=(.25, .2)), arms=((-1.18, -.45, 'point', -108), (.34, .75, 'relax', 100)))
text(cr, 'Mẹ dặn dò', x, y+90)
x, y = cell(4)
figure(cr, x, y, R, QUAN, yaw=90, legs='walk', phase=.22, expr=dict(mouth='smile'), arms=((-.55, .75, 'relax'), (.6, .65, 'relax')))
text(cr, 'Đi bộ (nhìn ngang)', x, y+90)
x, y = cell(5)
cr.rectangle(x-R*1.0, y-R*.9, R*1.5, R*.18); paint(cr, H('#8A5A38'), 6); cr.rectangle(x-R*.9, y-R*.75, R*.14, R*.75); paint(cr, H('#6A4428'), 5); cr.rectangle(x-R*1.0, y-R*2.4, R*.16, R*1.6); paint(cr, H('#8A5A38'), 6)
figure(cr, x-R*.35, y, R, QUAN, yaw=62, legs='sit', expr=dict(mouth='smile', look=(.5, .5)), arms=((.75, .55, 'relax', 10), (1.05, .5, 'relax', 10)))
cr.rectangle(x+R*.42, y-R*1.5, R*1.65, R*.18); paint(cr, H('#8A5A38'), 6); cr.rectangle(x+R*1.75, y-R*1.34, R*.16, R*1.34); paint(cr, H('#6A4428'), 5)
text(cr, 'Ngồi làm việc', x, y+90)
# two characters interacting: mother hands over a red envelope
x, y = cell(6); x2 = x+527
card(cr, x+250, y-700, 527, 820); floor(cr, x+40, y, 150); floor(cr, x2-40, y, 150)
env_x, env_y = x+264, chest(y)+R*.55
def env(cr):
    cr.save(); cr.translate(env_x, env_y); cr.rectangle(-R*.45, -R*.3, R*.9, R*.6); paint(cr, H('#C22430'), 6); oval(cr, 0, 0, R*.14, R*.14); paint(cr, H('#FFD36A'), 4); cr.restore()
figure(cr, x+40, y, R, QUAN, yaw=48, expr=dict(eyes='happy', mouth='grin', blush=True), arms=((.9, .3, 'relax', -10), ((env_x-R*.36-x-40)/R, .55, 'grip', -10)))
figure(cr, x2-40, y, R, ME, yaw=-48, expr=dict(eyes='happy', mouth='smile'), arms=(((env_x+R*.36-x2+40)/R, .55, 'grip', 190), (.3, .8, 'relax', 95)), prop=env)
text(cr, 'Hai người tương tác: mẹ trao phong bao', x+264, y+90)
sf.write_to_png(str(OUT/'3_pose.png'))
print('ok', OUT)
