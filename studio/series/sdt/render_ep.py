"""Generic episode renderer (chibi 2D, 1080x1920). Renders per PART into build/<ep>/parts/pNN.mp4 (resumable), then concat+mux.
usage: python -X utf8 studio/series/sdt/render_ep.py <ep> still <sec>...   | parts [n...] | concat
Env RFPS (default 15): render rate; ffmpeg duplicates to 30 fps."""
import sys, pathlib, importlib.util
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import re, paths, json, math, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import lighting, characters, anim, cards
from stage import shot
from dialogue import lerp, ease, clampf, W, HH
EP = sys.argv[1]; R = paths.ROOT; RFPS = int(os.environ.get('RFPS', 15)); FPS = 30
spec = importlib.util.spec_from_file_location('direction', R/'episodes'/EP/'direction.py'); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
CH = getattr(characters, D.CHAR)
beats = {b['id']: b for b in json.load(open(R/'episodes'/EP/'beats.json', encoding='utf-8'))}
tl = {b['id']: b for b in json.load(open(R/'build'/EP/'timeline.json', encoding='utf-8'))['beats']}
IDS = sorted(beats); T0 = tl[IDS[0]]['start']-.3; T1 = tl[IDS[-1]]['end']+.2
WORDS = {}; SEG = []
for i in IDS:
    ws = beats[i]['text'].split(); a, b = tl[i]['start'], tl[i]['speech_end']; wt = [len(w)+2 for w in ws]; tot = sum(wt); t = a; lst = []
    for w, k in zip(ws, wt):
        d = (b-a)*k/tot; lst.append((w, t, t+d)); t += d
    WORDS[i] = lst; SEG += lst
TRACK = anim.build_track(SEG); BLINK = anim.blink_times(T1, 7)
PARTS = sorted({b['part'] for b in beats.values()})
def part_span(p):
    ids = [i for i in IDS if beats[i]['part'] == p]; a = tl[ids[0]]['start'] if p != PARTS[0] else T0
    nxt = [i for i in IDS if beats[i]['part'] == p+1]; b = tl[nxt[0]]['start'] if nxt else T1
    return a, b, ids
def beat_at(t):
    for i in IDS:
        if tl[i]['start'] <= t < tl[i]['end']: return i
    return IDS[0] if t < T0+.4 else IDS[-1]
FONT = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 60)
def subtitle(img, i, t):
    ws = WORDS[i]; cur = max([k for k, (_, a, _) in enumerate(ws) if a <= t] or [0])
    d = ImageDraw.Draw(img); lines = [[]]; wd = 0
    for k, (w, _, _) in enumerate(ws):
        sw = d.textlength(w+' ', font=FONT)
        if wd+sw > 960 and lines[-1]: lines.append([]); wd = 0
        lines[-1].append((k, w, sw)); wd += sw
    li = next(n for n, l in enumerate(lines) if any(k == cur for k, _, _ in l)); li0 = (li//2)*2; y = 1480
    for l in lines[li0:li0+2]:
        x = (W-sum(sw for _, _, sw in l))/2
        for k, w, sw in l:
            d.text((x, y), w, font=FONT, fill=(255, 150, 205) if k == cur else (255, 255, 255), stroke_width=9, stroke_fill=(20, 12, 12)); x += sw
        y += 78
    return img
POSES = ['down', 'up', 'down', 'wide', 'down', 'up']
def card_at(i, t):
    for a, b, sp in D.CARDS:
        if a <= i <= b:
            t0 = tl[a]['start']; t1 = tl[b]['end']
            return sp, min(1, (t-t0)/.35, (t1-t)/.3)
    return None, 0
def frame(n):
    t = T0+n/RFPS; i = beat_at(t); p = beats[i]['part']
    scene, cx, Rr, z0, z1, fyy, eyes, brow = D.PART[p]
    a, b, ids = part_span(p); u = min(1, max(0, (t-a)/(b-a)))
    zoom = lerp(z0, z1, ease(u)); fx, fy = clampf(zoom, (540+math.sin(t*.5)*18, fyy))
    if hasattr(D, 'mood'): eyes, brow = D.mood(beats[i]['text'], eyes, brow)
    e = anim.expr_at(TRACK, BLINK, t, dict(eyes=eyes, brow=brow, mouth='smile'))
    talking = any(a_ <= t < b_ for _, a_, b_ in SEG); bob = math.sin(t*9)*5 if talking else math.sin(t*2)*2
    ub = (t-tl[i]['start'])/max(.01, tl[i]['end']-tl[i]['start']); txt = beats[i]['text']; pose = ('wide' if txt.rstrip().endswith('?') else ('hold' if re.search(r'giữ|hộp|bà Lan', txt) else ('up' if i % 5 == 0 and brow[0] < .4 else 'down'))) if .2 < ub < .85 else 'down'
    if hasattr(D, 'pose'): pose = D.pose(i, txt, brow) if .2 < ub < .85 else 'down'
    acc = shot(scene, [(CH, cx, Rr, e, dict(body=pose, _dy=bob))], zoom=zoom, focus=(fx, fy))
    im = Image.fromarray((acc*255).astype(np.uint8)).convert('RGBA')
    sp, al = card_at(i, t)
    if sp: cards.draw(im, sp, al)
    return subtitle(im.convert('RGB'), i, t)
def work(n):
    cv2.setNumThreads(1); return np.asarray(frame(n)).tobytes()
def render_seg(mp4, n0, n1):
    import multiprocessing as mp
    tmp = mp4.with_suffix('.tmp.mp4')
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(RFPS), '-i', '-',
                           '-vf', f'fps={FPS}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-an', str(tmp)], stdin=subprocess.PIPE)
    with mp.Pool(int(os.environ.get('WORKERS', 3))) as pool:
        for fb in pool.imap(work, range(n0, n1), chunksize=1): ff.stdin.write(fb)
    ff.stdin.close(); ff.wait(); os.replace(tmp, mp4)
def render_part(p, SEGN=300):
    """Resumable: 300-frame segments (fresh worker pool each) -> pNN.mp4. Existing segments/parts are skipped."""
    a, b, _ = part_span(p); n0 = int((a-T0)*RFPS); n1 = int((b-T0)*RFPS)
    outd = paths.ROOT/'build'/EP/'parts'; outd.mkdir(parents=True, exist_ok=True); mp4 = outd/f'p{p:02d}.mp4'
    if mp4.exists(): print('skip', mp4, flush=True); return
    segs = []
    for k, s0 in enumerate(range(n0, n1, SEGN)):
        sm = outd/f'p{p:02d}_s{k:02d}.mp4'; segs.append(sm)
        if not sm.exists(): render_seg(sm, s0, min(n1, s0+SEGN))
        print(f'part {p}: {min(n1, s0+SEGN)-n0}/{n1-n0}', flush=True)
    lst = outd/f'p{p:02d}_list.txt'; lst.write_text(''.join(f"file '{x.name}'\n" for x in segs))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', str(lst), '-c', 'copy', str(mp4)], check=True)
    for x in segs: x.unlink()
    print('done', mp4, flush=True)
if __name__ == '__main__':
    cmd = sys.argv[2]
    if cmd == 'still':
        out = paths.work(EP)
        for s in sys.argv[3:]: frame(int((float(s)-T0)*RFPS)).save(out/f'clip_{s}.png')
    elif cmd == 'parts':
        for p in ([int(x) for x in sys.argv[3:]] or PARTS): render_part(p)
    elif cmd == 'concat':
        pd = R/'build'/EP/'parts'; lst = pd/'list.txt'; lst.write_text(''.join(f"file 'p{p:02d}.mp4'\n" for p in PARTS))
        mp4 = R/'build'/EP/'main_nobrand.mp4'; wav = R/'build'/EP/'voice.wav'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', str(lst), '-ss', str(T0), '-i', str(wav), '-c:v', 'copy', '-c:a', 'aac', '-shortest', str(mp4)], check=True); print(mp4)
