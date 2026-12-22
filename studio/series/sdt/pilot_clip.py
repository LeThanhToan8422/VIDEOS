"""Pilot clip: ep30 beats 1-4 (anh Nam, quan ca phe). Voice = existing build/ep30 (Hai Dang). 1080x1920 @30fps.
usage: python -X utf8 studio/series/sdt/pilot_clip.py [still_t ...]   (with times -> only render those stills)"""
import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths, json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
import lighting, characters, anim
from stage import shot
from dialogue import lerp, ease, clampf, W, HH
FPS = 30; IDS = [1, 2, 3, 4]
R = paths.ROOT
beats = {b['id']: b for b in json.load(open(R/'episodes/ep30/beats.json', encoding='utf-8'))}
tl = {b['id']: b for b in json.load(open(R/'build/ep30/timeline.json', encoding='utf-8'))['beats']}
T0 = tl[IDS[0]]['start']-.3; T1 = tl[IDS[-1]]['end']+.2
# word timings: spread words over [start, speech_end] weighted by letters
SEG = []; WORDS = {}
for i in IDS:
    ws = beats[i]['text'].split(); a, b = tl[i]['start']-T0, tl[i]['speech_end']-T0
    wt = [len(w)+2 for w in ws]; tot = sum(wt); t = a; lst = []
    for w, k in zip(ws, wt):
        d = (b-a)*k/tot; lst.append((w, t, t+d)); t += d
    WORDS[i] = lst; SEG += lst
TRACK = anim.build_track(SEG); BLINK = anim.blink_times(T1-T0, 7)
# direction per beat: (body pose, eyes, brow, zoom0, zoom1, focus_y0, focus_y1, holding)
DIR = {1: ('down', 'open', (.25, -.3), 1.0, 1.15, 1085, 1085, 'cup'),
       2: ('up', 'happy', (.3, -.2), 1.15, 1.35, 1085, 1020, None),
       3: ('wide', 'open', (.25, -.3), 1.0, 1.2, 1085, 1050, None),
       4: ('down', 'open', (.2, -.4), 1.2, 1.45, 1050, 950, 'cup')}
def beat_at(t):
    for i in IDS:
        if tl[i]['start']-T0 <= t < tl[i]['end']-T0: return i
    return IDS[0] if t < 0 else IDS[-1]
FONT = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 60)
def subtitle(img, i, t):
    ws = WORDS[i]; cur = max([k for k, (_, a, _) in enumerate(ws) if a <= t] or [0])
    # wrap into lines of max ~ 880px
    d = ImageDraw.Draw(img); lines = [[]]; wd = 0
    for k, (w, _, _) in enumerate(ws):
        sw = d.textlength(w+' ', font=FONT)
        if wd+sw > 960 and lines[-1]: lines.append([]); wd = 0
        lines[-1].append((k, w, sw)); wd += sw
    # show the 2-line window containing the current word
    li = next(n for n, l in enumerate(lines) if any(k == cur for k, _, _ in l)); li0 = (li//2)*2
    y = 1480
    for l in lines[li0:li0+2]:
        total = sum(sw for _, _, sw in l); x = (W-total)/2
        for k, w, sw in l:
            col = (255, 150, 205) if k == cur else (255, 255, 255)
            d.text((x, y), w, font=FONT, fill=col, stroke_width=9, stroke_fill=(20, 12, 12)); x += sw
        y += 78
    return img
def frame(n):
    t = n/FPS; i = beat_at(t); body, eyes, brow, z0, z1, f0, f1, hold = DIR[i]
    a, b = tl[i]['start']-T0, tl[i]['end']-T0; u = (t-a)/(b-a)
    zoom = lerp(z0, z1, ease(u)); fy = lerp(f0, f1, ease(u)); fx = 540+math.sin(t*.5)*18
    fx, fy = clampf(zoom, (fx, fy))
    e = anim.expr_at(TRACK, BLINK, t, dict(eyes=eyes, brow=brow, mouth='smile'))
    talking = any(a_ <= t < b_ for _, a_, b_ in SEG)
    bob = math.sin(t*9)*5 if talking else math.sin(t*2)*2
    # little gesture: swap pose for a moment mid-beat
    pose = body if (u > .25 and u < .85) else 'down'
    acc = shot('cafe', [(characters.nam, 540, 160, e, dict(body=pose, holding=hold, _dy=bob))], zoom=zoom, focus=(fx, fy))
    im = Image.fromarray((acc*255).astype(np.uint8))
    return subtitle(im, i, t)
import cv2
def work(n):
    cv2.setNumThreads(1); return np.asarray(frame(n)).tobytes()
if __name__ == '__main__':
    out = paths.work('pilot')
    if len(sys.argv) > 1:
        for s in sys.argv[1:]: frame(int(float(s)*FPS)).save(out/f'clip_{s}.png')
        sys.exit()
    import multiprocessing as mp
    N = int((T1-T0)*FPS); wav = out/'voice.wav'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(T0), '-t', str(T1-T0), '-i', str(R/'build/ep30/voice.wav'), str(wav)], check=True)
    mp4 = R/'output'/'_test'/'sdt_pilot_cafe.mp4'; mp4.parent.mkdir(parents=True, exist_ok=True)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-', '-i', str(wav),
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-shortest', str(mp4)], stdin=subprocess.PIPE)
    with mp.Pool(max(2, mp.cpu_count()-1)) as pool:
        for k, fb in enumerate(pool.imap(work, range(N), chunksize=4)):
            ff.stdin.write(fb)
            if k % 60 == 0: print(k, '/', N, flush=True)
    ff.stdin.close(); ff.wait(); print(mp4)
