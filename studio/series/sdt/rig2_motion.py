"""Motion test for rig2: walk in, turn around, ease between acting poses. -> output/ep33/nhan_vat_moi/chuyen_dong.mp4"""
import sys, pathlib, math, subprocess, cairo, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from rig2 import *
from rig2_sheet_lib import phone

ROOT = pathlib.Path(__file__).resolve().parents[3]; W, HH, FPS = 1080, 1920, 30
def ease(u): u = clamp(u); return u*u*(3-2*u)

# acting keys for Quan: time, yaw, left(dx,dy,angle), right(dx,dy,angle), hand kind, expression, label
REST = ((-.5, .7, 90, 0), (.5, .7, 90, 0))      # weight 0 = arms hang naturally
K = [(0.0, 90, *REST, 'relax', dict(), 'đi vào'),
     (2.4, 90, *REST, 'relax', dict(), 'đi vào'),
     (3.2, 0, *REST, 'relax', dict(), 'quay mặt ra'),
     (4.0, 0, (-.36, .5, -55), (.36, .5, -125), 'grip', dict(mouth='flat', look=(0, .8)), 'xem điện thoại'),
     (5.6, 0, (-.36, .5, -55), (.36, .5, -125), 'grip', dict(mouth='flat', look=(0, .8)), 'xem điện thoại'),
     (6.2, 0, (-1.02, -.62, -105), (1.02, -.62, -75), 'open', dict(eyes='wide', mouth='gasp', brow=(.8, -.4), sweat=1), 'sững người'),
     (7.6, 0, (-1.02, -.62, -105), (1.02, -.62, -75), 'open', dict(eyes='wide', mouth='gasp', brow=(.8, -.4), sweat=1), 'sững người'),
     (8.4, 18, (.3, .52, -5), (.28, -.2, -115), 'pinch', dict(mouth='flat', brow=(.45, .2), look=(.3, -.9)), 'suy nghĩ'),
     (10.0, 18, (.3, .52, -5), (.28, -.2, -115), 'pinch', dict(mouth='flat', brow=(.45, .2), look=(.3, -.9)), 'suy nghĩ'),
     (10.8, -35, *REST, 'relax', dict(mouth='smile'), 'quay sang mẹ'),
     (12.6, -35, *REST, 'relax', dict(eyes='happy', mouth='grin', blush=True), 'vui'),
     (14.0, 180, *REST, 'relax', dict(), 'quay lưng'),
     (15.0, 360, *REST, 'relax', dict(), 'quay lại')]

def state(t):
    for a, b in zip(K, K[1:]):
        if t <= b[0]:
            u = ease((t-a[0])/(b[0]-a[0]))
            yaw = a[1]+(b[1]-a[1])*u
            if yaw > 180: yaw -= 360
            arms = []
            for i in (2, 3):
                p = a[i] if len(a[i]) > 3 else (*a[i], 1)
                q = b[i] if len(b[i]) > 3 else (*b[i], 1)
                if p[3] == 0: p = (*q[:3], 0)        # leaving rest: aim straight at the new pose
                if q[3] == 0: q = (*p[:3], 0)
                arms.append(tuple(m+(n-m)*u for m, n in zip(p, q)))
            arms = tuple(arms)
            cur = b if u > .5 else a
            kind = cur[4] if cur[4] != 'relax' else (a if cur is b else b)[4]
            return yaw, arms, kind, cur[5], cur[6]
    b = K[-1]; return 0, REST, b[4], b[5], b[6]

def frame(t):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); cr = cairo.Context(sf)
    cr.set_source_rgb(*H('#E9DFD0')); cr.paint(); cr.rectangle(0, 1500, W, 420); paint(cr, H('#C9AE8C'))
    yaw, arms, kind, expr, label = state(t)
    R = 150; x = -150+690*clamp(t/2.6)
    walking = t < 2.6
    expr = dict(expr)
    if t % 2.7 < .12 and expr.get('eyes', 'open') == 'open': expr['eyes'] = 'closed'
    fy = 1560+(abs(math.sin(t*1.5*2*math.pi))*-14 if walking else math.sin(t*2.3)*2)
    oval(cr, x, 1562, 190, 24); cr.set_source_rgba(.2, .1, .1, .2); cr.fill()
    spec = None
    if not walking:
        spec = tuple((a[0], a[1], kind, a[2], a[3] if len(a) > 3 else 1) for a in arms)
    prop = None
    if kind == 'grip' and spec and spec[0][4] > .6:
        sh_y = fy-R*1.62-R*1.28; prop = phone(x, sh_y+R*.45+R*.36, R*.66, R*1.05)
    figure(cr, x, fy, R, QUAN, yaw=yaw, expr=expr, arms=spec, legs='walk' if walking else 'stand', phase=t*1.5, prop=prop, tilt=math.sin(t*1.3)*.025)
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(52); ex = cr.text_extents(label)
    cr.move_to(540-ex.x_advance/2, 260); cr.set_source_rgb(*INK); cr.show_text(label)
    sf.flush()
    return np.frombuffer(sf.get_data(), np.uint8).reshape(HH, W, 4)[..., [2, 1, 0]].copy()

if __name__ == '__main__':
    out = ROOT/'output'/'ep33'/'nhan_vat_moi'/'chuyen_dong.mp4'
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', str(out)], stdin=subprocess.PIPE)
    for k in range(int(15.5*FPS)): ff.stdin.write(frame(k/FPS).tobytes())
    ff.stdin.close(); ff.wait()
    from PIL import Image
    ts = [.4, 1.2, 2.0, 2.8, 3.1, 3.7, 4.8, 5.9, 6.8, 8.0, 9.2, 10.4, 11.8, 13.2, 13.6, 14.4]
    sheet = Image.new('RGB', (8*270, 2*480))
    for i, t in enumerate(ts): sheet.paste(Image.fromarray(frame(t)).resize((270, 480)), ((i % 8)*270, (i//8)*480))
    sheet.save(ROOT/'build'/'rig2'/'motion.png')
