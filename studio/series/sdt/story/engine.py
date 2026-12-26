"""Storyboard engine for the "act out the content" style (docs/STORY_STYLE_RULES.md).
An episode file (story/epXX.py) registers shots with @shot(beat, frac); this module renders them.
usage: python -X utf8 studio/series/sdt/story/engine.py epXX stills [beat...] | sheet | video"""
import sys, os, pathlib, json, math, subprocess, wave, importlib
_HERE = pathlib.Path(__file__).resolve().parent
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
sys.path.insert(0, str(_HERE.parent)); sys.path.insert(0, str(_HERE))
import paths, cairo, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

W, HH = 1080, 1920
FPS = 15
ROOT = paths.ROOT


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(u): u = clamp(u); return u*u*(3-2*u)
def pop(u): u = clamp(u); return 1+2.7*(u-1)**3+1.7*(u-1)**2
def mix(a, b, u): return a+(b-a)*u


SHOTS = []          # (beat, frac, fn, sfx)

def shot(beat, frac=0., sfx=''):
    """sfx: 'name@u name@u' with names pop ding thump click scratch coins fall rise shutter"""
    def reg(fn):
        SHOTS.append((beat, frac, fn, sfx)); return fn
    return reg


class Ctx:
    """what a shot function receives"""
    def __init__(self, cr, sf, t, u, dur, talk):
        self.cr, self.sf, self.t, self.u, self.talk, self.dur = cr, sf, t, u, talk, dur
        self.age = u*dur
        self.light = ((-.8, -.6), (1., .86, .6))

    def cam(self, z0=1., z1=None, fx=540, fy=960, tx=None, ty=None):
        z = mix(z0, z0*1.06 if z1 is None else z1, ease(self.u))
        self.cr.translate(fx if tx is None else tx, fy if ty is None else ty); self.cr.scale(z, z); self.cr.translate(-fx, -fy)

    def at(self, a, speed=4.):
        """0..1 overshoot entrance that starts at shot fraction a (speed in 1/seconds)"""
        return pop((self.age-a*self.dur)*speed)

    def ramp(self, a, b): return ease((self.u-a)/max(1e-6, b-a))


def pixels(sf):
    sf.flush(); return np.frombuffer(sf.get_data(), np.uint8).reshape(HH, W, 4)


def soften(s, sigma=4., dim=1.):
    """depth of field: blur everything drawn so far"""
    a = pixels(s.sf)
    sm = cv2.resize(a, (W//2, HH//2), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), sigma/2)
    if dim != 1.: sm[..., :3] = (sm[..., :3]*dim).astype(np.uint8)
    a[:] = cv2.resize(sm, (W, HH), interpolation=cv2.INTER_LINEAR); s.sf.mark_dirty()


def lit(s, draw, shadow=.36, sepia=False):
    """draw on its own layer, add rim light, form shading and a soft drop shadow, then composite"""
    cr = s.cr
    tmp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c2 = cairo.Context(tmp); c2.set_matrix(cr.get_matrix()); draw(c2)
    a = pixels(tmp)
    cols, rows = np.nonzero(a[..., 3].any(0))[0], np.nonzero(a[..., 3].any(1))[0]
    if not len(rows): return
    x0, x1, y0, y1 = max(0, cols[0]-50), min(W, cols[-1]+51), max(0, rows[0]-50), min(HH, rows[-1]+51)
    roi = a[y0:y1, x0:x1].astype(np.float32)/255; al = roi[..., 3]
    (dx, dy), col = s.light; h, w = al.shape
    M = np.float32([[1, 0, -dx*13], [0, 1, -dy*13]])
    rim = cv2.GaussianBlur(np.clip(al-cv2.warpAffine(al, M, (w, h)), 0, 1), (0, 0), 3.5)*al
    gx = ((np.arange(w, dtype=np.float32)-w/2)*dx/(w/2))[None, :]; gy = ((np.arange(h, dtype=np.float32)-h/2)*dy/(h/2))[:, None]
    shade = 1+.16*np.clip(gx+gy, -1, 1)
    rgb = roi[..., :3]*shade[..., None]+rim[..., None]*np.array(col[::-1], np.float32)*.75
    rgb = np.minimum(np.clip(rgb, 0, 1), al[..., None])
    a[y0:y1, x0:x1, :3] = (rgb*255).astype(np.uint8); tmp.mark_dirty()
    sh_ = cv2.GaussianBlur(cv2.resize(al, (max(1, w//4), max(1, h//4))), (0, 0), 6)
    sh_ = (cv2.resize(sh_, (w, h))*shadow*255).astype(np.uint8)
    buf = np.zeros((HH, W, 4), np.uint8); ox, oy = int(-dx*34), int(-dy*20)+14
    X0, X1, Y0, Y1 = max(0, x0+ox), min(W, x1+ox), max(0, y0+oy), min(HH, y1+oy)
    if X1 > X0 and Y1 > Y0: buf[Y0:Y1, X0:X1, 3] = sh_[Y0-y0-oy:Y1-y0-oy, X0-x0-ox:X1-x0-ox]
    ssf = cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, W, HH)
    cr.save(); cr.identity_matrix(); cr.set_source_surface(ssf, 0, 0); cr.paint(); cr.set_source_surface(tmp, 0, 0); cr.paint(); cr.restore()


# ---------------------------------------------------------------- episode
class Episode:
    def __init__(self, ep):
        self.ep = ep; self.build = ROOT/'build'/ep
        importlib.import_module(ep)     # registers SHOTS
        self.beats = {b['id']: b for b in json.load(open(ROOT/'episodes'/ep/'beats.json', encoding='utf-8'))}
        self.tl = {b['id']: b for b in json.load(open(self.build/'timeline.json', encoding='utf-8'))['beats']}
        ids = sorted(self.beats); self.ids = ids
        have = {b for b, _, _, _ in SHOTS}
        miss = [i for i in ids if i not in have]
        if miss: print('beats without their own shot:', miss)
        self.T0 = self.tl[ids[0]]['start']-.3; self.T1 = self.tl[ids[-1]]['end']+.2

        def when(b, f): x = self.tl[b]; return x['start']+(x['speech_end']-x['start'])*f
        self.cuts = sorted(((when(b, f), fn, sfx) for b, f, fn, sfx in SHOTS), key=lambda c: c[0])
        self.cuts[0] = (self.T0,)+self.cuts[0][1:]
        self.starts = [c[0] for c in self.cuts]
        rng = np.random.default_rng(5); self.dust = rng.random((40, 4))
        yy, xx = np.mgrid[0:HH, 0:W]
        self.vig = (1-.42*np.clip(np.sqrt(((xx-540)/(W*.62))**2+((yy-960)/(HH*.66))**2)-.45, 0, 1)**1.5).astype(np.float32)[..., None]
        self.font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 60)

    def span(self, n):
        return self.cuts[n][0], (self.cuts[n+1][0] if n+1 < len(self.cuts) else self.T1)

    def beat_at(self, t):
        cur = self.ids[0]
        for i in self.ids:
            if self.tl[i]['start'] <= t: cur = i
        return cur

    def subtitle(self, img, i, t):
        ws = self.beats[i]['text'].split(); a, b = self.tl[i]['start'], self.tl[i]['speech_end']; wt = [len(w)+2 for w in ws]; acc = a; cur = 0
        for k, w in enumerate(wt):
            if acc <= t: cur = k
            acc += (b-a)*w/sum(wt)
        d = ImageDraw.Draw(img); lines = [[]]; wd = 0
        for k, w in enumerate(ws):
            sw = d.textlength(w+' ', font=self.font)
            if wd+sw > 960 and lines[-1]: lines.append([]); wd = 0
            lines[-1].append((k, w, sw)); wd += sw
        li = next(n for n, l in enumerate(lines) if any(k == cur for k, _, _ in l)); y = 1600
        for l in lines[(li//2)*2:(li//2)*2+2]:
            x = (W-sum(sw for _, _, sw in l))/2
            for k, w, sw in l:
                d.text((x, y), w, font=self.font, fill=(255, 150, 205) if k == cur else (255, 255, 255), stroke_width=9, stroke_fill=(20, 12, 12)); x += sw
            y += 78

    def frame(self, t):
        import bisect
        n = max(0, bisect.bisect_right(self.starts, t)-1)
        a, b = self.span(n); fn = self.cuts[n][1]
        i = self.beat_at(t)
        talk = self.tl[i]['start'] <= t < self.tl[i]['speech_end']
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); cr = cairo.Context(sf)
        s = Ctx(cr, sf, t, clamp((t-a)/(b-a)), b-a, talk)
        fn(s)
        arr = pixels(sf)[..., [2, 1, 0]].astype(np.float32)/255
        tc = t-a
        if n and tc < .2:           # every cut lands with a small push
            k = 1-ease(tc/.2); z = 1+.07*k
            arr = cv2.warpAffine(arr, np.float32([[z, 0, 540*(1-z)], [0, z, 960*(1-z)]]), (W, HH), borderMode=cv2.BORDER_REFLECT)
        small = cv2.resize(arr, (270, 480), interpolation=cv2.INTER_AREA)
        bl = cv2.GaussianBlur(np.clip((small-.72)/.28, 0, 1), (0, 0), 9)
        arr = 1-(1-arr)*(1-cv2.resize(bl, (W, HH))*.28)
        lum = arr.mean(-1, keepdims=True); arr = lum+(arr-lum)*1.10
        arr = np.clip(arr, 0, 1); arr = arr*.62+arr*arr*(3-2*arr)*.38
        d = np.zeros((480, 270), np.float32)
        for x, y, r, v in self.dust:
            cv2.circle(d, (int((x*270+math.sin(t*.6+v*9)*8) % 270), int((y*480-t*(4+v*9)) % 480)), 1+int(r*2), .25+.45*v, -1)
        arr = arr+cv2.resize(cv2.GaussianBlur(d, (0, 0), .9), (W, HH))[..., None]*.18
        img = Image.fromarray((np.clip(arr*self.vig, 0, 1)*255).astype(np.uint8))
        self.subtitle(img, i, t)
        return img

    # ------------------------------------------------------------ sound
    def soundtrack(self, path):
        w = wave.open(str(self.build/'voice.wav')); sr = w.getframerate(); ch = w.getnchannels()
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
        v = v.reshape(-1, ch).mean(1)
        v = v[int(max(0, self.T0)*sr):int(self.T1*sr)]
        if self.T0 < 0: v = np.concatenate([np.zeros(int(-self.T0*sr), np.float32), v])
        v = np.concatenate([v, np.zeros(max(0, int((self.T1-self.T0)*sr)-len(v)), np.float32)])
        fx = np.zeros(len(v), np.float32); rs = np.random.default_rng(9)
        tt = lambda d: np.arange(int(d*sr))/sr
        def tone(f, d, dec): x = tt(d); return np.sin(2*np.pi*f*x)*np.exp(-x*dec)*np.minimum(1, x*400)
        def noise(d, lo, hi):
            x = rs.standard_normal(int(d*sr)); f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1/sr); f[(fr < lo) | (fr > hi)] = 0
            y = np.fft.irfft(f, len(x)); return (y/(np.abs(y).max()+1e-9)).astype(np.float32)
        def add(at, sig, g):
            i = int((at-self.T0)*sr)
            if 0 <= i < len(fx): m = min(len(sig), len(fx)-i); fx[i:i+m] += sig[:m]*g
        x = noise(.3, 300, 3500); whoosh = x*np.sin(np.linspace(0, np.pi, len(x)))**2
        x = tt(.12); popw = np.sin(2*np.pi*(520+900*x)*x)*np.exp(-x*32)
        click = noise(.035, 1800, 7000)*np.exp(-tt(.035)*130)
        ding = tone(1320, .9, 5)+.5*tone(1980, .9, 7)
        thump = tone(62, .5, 9)+.4*tone(95, .5, 14)
        x = noise(.6, 2500, 7500); scratch = x*(.5+.5*np.sin(tt(.6)*60))*np.hanning(len(x))
        x = tt(1.4); fall = np.sin(2*np.pi*(520*x-120*x*x))*np.hanning(len(x))
        rise = np.sin(2*np.pi*(240*x+170*x*x))*np.hanning(len(x))
        coins = np.zeros(int(1.0*sr))
        for k in range(8):
            c = tone(2200+rs.uniform(-300, 700), .25, 18); i = int(k*.09*sr); coins[i:i+len(c)] += c[:len(coins)-i]
        bank = dict(pop=(popw, .18), ding=(ding, .1), thump=(thump, .45), click=(click, .12), scratch=(scratch, .05), coins=(coins, .07), fall=(fall, .08), rise=(rise, .07), shutter=(noise(.09, 800, 6000), .14))
        for n, (c, fn, sfx) in enumerate(self.cuts):
            a, b = self.span(n)
            if n: add(c-.13, whoosh, .09)
            for item in sfx.split():
                name, _, u = item.partition('@'); sig, g = bank[name]; add(a+(b-a)*float(u or 0), sig, g)
        mus = np.zeros(len(v), np.float32)
        x = tt(4.6); env = np.minimum(1, x/1.2)*np.minimum(1, (4.6-x)/1.2)
        pads = [sum(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x+1) for f in chord)*env/4
                for chord in ((220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7))]
        for k in range(int(len(v)/sr/4)+1):
            i = int(k*4*sr); m = max(0, min(len(pads[0]), len(mus)-i)); mus[i:i+m] += pads[k % 4][:m]
        out = v+fx*.8+mus*.03
        out = out/max(1., np.abs(out).max()/.97)
        o = wave.open(str(path), 'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((out*32767).astype(np.int16).tobytes()); o.close()


# ---------------------------------------------------------------- rendering
_EP = None

def _init(ep):
    global _EP
    cv2.setNumThreads(1); _EP = Episode(ep)

def _work(k): return _EP.frame(_EP.T0+k/FPS).tobytes()


def video(ep):
    """resumable: 450-frame segments in build/<ep>/story/ (delete that folder after changing shots)"""
    import multiprocessing as mp
    E = Episode(ep); d = E.build/'story'; d.mkdir(parents=True, exist_ok=True)
    n = int((E.T1-E.T0)*FPS); SEG = 450; segs = []
    for k, s0 in enumerate(range(0, n, SEG)):
        sm = d/f's{k:03d}.mp4'; segs.append(sm)
        if not sm.exists():
            tmp = d/f's{k:03d}.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                                   '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', str(tmp)], stdin=subprocess.PIPE)
            with mp.Pool(int(os.environ.get('WORKERS', 3)), _init, (ep,)) as pool:
                for fb in pool.imap(_work, range(s0, min(n, s0+SEG))): ff.stdin.write(fb)
            ff.stdin.close()
            if ff.wait(): raise SystemExit('ffmpeg failed')
            os.replace(tmp, sm)
        print(f'{ep}: {min(n, s0+SEG)}/{n}', flush=True)
    lst = d/'list.txt'; lst.write_text(''.join(f"file '{x.name}'\n" for x in segs))
    E.soundtrack(d/'mix.wav')
    out = ROOT/'output'/ep/f'sau_dong_tien_{ep}_dien_raw.mp4'; out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', str(lst), '-i', str(d/'mix.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(out)], check=True)
    print(out, flush=True)


if __name__ == '__main__':
    import engine       # so that episode files and this run share one SHOTS list
    ep, mode = sys.argv[1], sys.argv[2]
    if mode == 'video': engine.video(ep)
    else:
        E = engine.Episode(ep); out = E.build/'story_stills'; out.mkdir(parents=True, exist_ok=True)
        pick = [int(x) for x in sys.argv[3:]]
        idx = [n for n, c in enumerate(E.cuts) if not pick or E.beat_at(c[0]+.35) in pick]
        ims = []
        for n in idx:
            a, b = E.span(n); im = E.frame(a+(b-a)*(.75 if mode != 'early' else .25)).resize((270, 480))
            ImageDraw.Draw(im).text((8, 8), str(E.beat_at(a+.35)), fill=(255, 255, 0), font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30))
            ims.append(im)
        for p in range(0, len(ims), 32):
            chunk = ims[p:p+32]; sheet = Image.new('RGB', (270*8, 480*((len(chunk)+7)//8)))
            for k, im in enumerate(chunk): sheet.paste(im, ((k % 8)*270, (k//8)*480))
            sheet.save(out/f'sheet{p//32+1:02d}.png')
        print(len(ims), 'shots ->', out)
