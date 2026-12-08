"""Nhận diện kênh "SAU ĐỒNG TIỀN" (v2): intro 5 s + outro 16 s, dựng bằng Python (PIL + numpy), rồi ghép vào video tập.
Ý tưởng hình: đồng xu vàng 3D (khắc ₫) rơi + lật → chạm "ting" (loé sáng, sóng, tia lửa) → bay lên, tên kênh vàng kim loại hiện từng chữ
với vệt sáng quét qua; nền navy có tia sáng xoay chậm và bụi vàng bay. Outro: xu xoay + nút ĐĂNG KÝ bấm → ĐÃ ĐĂNG KÝ, chuông rung.
Giọng = Hải Đăng (cùng giọng video; sinh bằng tools/tc/giong-kaggle.py từ kenh/brand/loi.json) + tiếng xu coin.wav, ở episodes/tai-chinh/kenh/brand/.

  python studio/tools/brand.py voice                           → build/brand/intro.wav, outro.wav (từ build/brand/wavs/b001,b002 do Kaggle sinh) + coin.wav (tiếng xu tự tổng hợp)
  python studio/tools/brand.py still                           → vài khung mẫu build/brand/still-*.png để xem trước khi dựng
  python studio/tools/brand.py build                           → build/brand/intro.mp4, outro.mp4 (1080x1920, 30fps)
  python studio/tools/brand.py attach <vào.mp4> <ra.mp4>       → intro + video + outro (mã hoá lại để khớp fps/định dạng)
  python studio/tools/brand.py short                           → build/brand/end-short.mp4 (thẻ kết 3 s cho video ngắn)
Mã chuyển từ dự án VIDEO-ANIMATION (tools/tc/brand.py); bỏ phần thẻ short riêng của dự án Blender.
Khung đẩy thẳng vào ffmpeg qua pipe (không ghi PNG)."""
import json, math, os, subprocess, sys
from functools import lru_cache
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); BR = ROOT / "build/brand"; OUT = ROOT / "build/brand"; WAVS = BR / "wavs"
LAND = False   # chỉ làm khung dọc 1080x1920
W, H = (1920, 1080) if LAND else (1080, 1920); FPS, SR = 24, 48000   # FPS = nhịp thiết kế của hoạt hình; xuất ra OFPS khung/giây bằng cách lấy mẫu f phân số
OFPS = 30; SUF = "_h" if LAND else ""
CHANNEL = "SAU ĐỒNG TIỀN"; SLOGAN = ["Hiểu câu chuyện phía sau", "mỗi đồng tiền"]
GOLD = (255, 213, 74); PAPER = (255, 250, 240); NAVY = (15, 26, 43)
FB = "C:/Windows/Fonts/arialbd.ttf"; FR = "C:/Windows/Fonts/arial.ttf"

# ───────────── tiện ích số học ─────────────
@lru_cache(maxsize=None)
def spring(frame, damping, stiffness):
    if frame <= 0: return 0.0
    x, v, dt = 0.0, 0.0, 1 / (FPS * 40)
    for _ in range(int(frame * 40)):
        v += (-stiffness * (x - 1) - damping * v) * dt; x += v * dt
    return x
def clamp(x, a=0.0, b=1.0): return min(b, max(a, x))
def lerp(f, a, b, c, d): return c + (d - c) * clamp((f - a) / (b - a))
def lerp3(f, ks, vs):
    if f <= ks[0]: return vs[0]
    for i in range(len(ks) - 1):
        if f <= ks[i + 1]: return vs[i] + (vs[i + 1] - vs[i]) * (f - ks[i]) / (ks[i + 1] - ks[i])
    return vs[-1]
def out_cubic(t): t = clamp(t); return 1 - (1 - t) ** 3
def comp(im, layer, x, y):
    """alpha_composite có cắt theo khung (toạ độ có thể âm / vượt biên)."""
    x, y = int(x), int(y); x0, y0 = max(0, -x), max(0, -y); x1, y1 = min(layer.width, W - x), min(layer.height, H - y)
    if x1 > x0 and y1 > y0: im.alpha_composite(layer.crop((x0, y0, x1, y1)), (x + x0, y + y0))
def font(path, size): return ImageFont.truetype(path, int(size))
def fit(txt, path, maxw, size, spacing):
    while sum(ImageFont.truetype(path, size).getlength(c) + spacing for c in txt) - spacing > maxw: size -= 2
    return font(path, size)

# ───────────── nền: gradient + tia sáng + bụi vàng ─────────────
def bg(cy):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - cy) / (H * .5)) ** 2); t = np.clip(d, 0, 1)[..., None]
    c0, c1, c2 = np.array((34, 56, 92), np.float32), np.array(NAVY, np.float32), np.array((5, 10, 19), np.float32)
    return Image.fromarray(np.where(t < .65, c0 + (c1 - c0) * (t / .65), c1 + (c2 - c1) * ((t - .65) / .35)).astype(np.uint8)).convert("RGBA")
BG = bg(H * .5)
QW, QH = W // 4, H // 4
_qy, _qx = np.mgrid[0:QH, 0:QW].astype(np.float32)
@lru_cache(maxsize=None)
def ray_geo(cx, cy):
    dx, dy = _qx - cx / 4, _qy - cy / 4
    return np.arctan2(dy, dx), np.sqrt(dx * dx + dy * dy)
def rays(im, cx, cy, f, strength=1.0, n=7):
    ang, rad = ray_geo(int(cx), int(cy))
    r = (.5 + .5 * np.sin(ang * n + f * .03)) ** 3 * (.5 + .5 * np.sin(ang * 3 - f * .02 + 1)) * np.exp(-rad / (H * .16))
    a = (r * 150 * strength).clip(0, 255).astype(np.uint8)
    lay = np.zeros((QH, QW, 4), np.uint8); lay[..., 0], lay[..., 1], lay[..., 2], lay[..., 3] = 255, 214, 110, a
    comp(im, Image.fromarray(lay, "RGBA").resize((W, H), Image.BILINEAR), 0, 0)
@lru_cache(maxsize=None)
def glow_sprite(r, col=(255, 213, 74)):
    r = int(r); yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32); d = np.sqrt(xx * xx + yy * yy) / r
    a = (np.clip(1 - d, 0, 1) ** 2 * 255).astype(np.uint8); s = np.zeros((2 * r + 1, 2 * r + 1, 4), np.uint8); s[..., :3] = col; s[..., 3] = a
    return Image.fromarray(s, "RGBA")
_rng = np.random.default_rng(11)
DUST = [dict(x=_rng.uniform(0, W), y=_rng.uniform(0, H + 300), v=_rng.uniform(.6, 2.2), r=_rng.choice([5, 8, 12, 18]), ph=_rng.uniform(0, 6.28), al=_rng.uniform(.25, .8)) for _ in range(46)]
def dust(im, f, k=1.0):
    for p in DUST:
        y = (p["y"] - p["v"] * f * 1.4) % (H + 300) - 150; x = p["x"] + 22 * math.sin(p["ph"] + f / 34)
        tw = .55 + .45 * math.sin(p["ph"] * 3 + f / 9); sp = glow_sprite(p["r"])
        if p["al"] * tw * k < .99:
            s = sp.copy(); s.putalpha(s.getchannel("A").point(lambda v, m=p["al"] * tw * k: int(v * m))); sp = s
        comp(im, sp, x - p["r"], y - p["r"])

# ───────────── đồng xu 3D khắc ₫ ─────────────
S0 = 520
def make_coin():
    yy, xx = np.mgrid[0:S0, 0:S0].astype(np.float32); r = S0 / 2
    dx, dy = (xx - r) / r, (yy - r) / r; rad = np.sqrt(dx * dx + dy * dy); g = np.sqrt((dx + .3) ** 2 + (dy + .4) ** 2) / 1.3
    stops = [(0, (255, 243, 176)), (.35, (255, 213, 74)), (.7, (224, 168, 0)), (1, (168, 116, 0))]
    img = np.zeros((S0, S0, 3), np.float32)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        m = (g >= a) & (g <= b); t = ((g - a) / (b - a))[..., None]
        img = np.where(m[..., None], np.array(ca, np.float32) + (np.array(cb, np.float32) - np.array(ca, np.float32)) * t, img)
    img = np.where((g > 1)[..., None], np.array(stops[-1][1], np.float32), img)
    img = np.where(((rad > .94) & (rad <= 1))[..., None], np.array((201, 143, 0), np.float32), img)
    img = np.where(((rad > .915) & (rad <= .94))[..., None], np.array((255, 226, 122), np.float32), img)
    img = np.where(((rad > .78) & (rad < .80))[..., None], img * .75 + np.array((150, 100, 0), np.float32) * .25, img)
    c = Image.fromarray(img.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(c); f = font(FB, S0 * .5)
    d.text((S0 / 2 + 4, S0 / 2 + 4), "₫", font=f, fill=(255, 238, 160, 255), anchor="mm"); d.text((S0 / 2, S0 / 2), "₫", font=f, fill=(150, 100, 0, 255), anchor="mm")
    c.putalpha(Image.fromarray((np.clip((1 - rad) * (S0 / 2), 0, 1) * 255).astype(np.uint8))); return c
COIN = make_coin()
def paste_coin(im, cx, cy, size, turn, glow=0.0, glint=-1.0):
    ang = turn * 2 * math.pi; c = math.cos(ang); face = max(.05, abs(c)); th = size * .10 * abs(math.sin(ang))
    size = max(4, int(size)); w = max(2, int(size * face)); sgn = 1 if c >= 0 else -1
    if glow > .01: comp(im, _faded(glow_sprite(int(size * .85)), glow * .8), cx - size * .85, cy - size * .85)
    if th > 1:   # cạnh xu dày
        lay = Image.new("RGBA", (int(w + th + 6), size + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(int(th) + 1):
            sh = 150 + int(60 * k / max(1, th)); d.ellipse((k, 1, k + w, size), fill=(sh, int(sh * .68), 0, 255))
        comp(im, lay, cx - (w + th) / 2 - sgn * th * .0, cy - size / 2)
    fc = COIN.resize((w, size), Image.LANCZOS)
    if glint > -.5:   # vệt sáng chéo quét qua mặt xu
        a = np.asarray(fc, np.float32); yy, xx = np.mgrid[0:size, 0:w].astype(np.float32); u = (xx / w + yy / size * .6) - glint
        band = np.exp(-(u / .09) ** 2)[..., None] * .75; a[..., :3] = a[..., :3] + (255 - a[..., :3]) * band; fc = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    comp(im, fc, cx - w / 2 + sgn * th / 2, cy - size / 2)
def _faded(img, k):
    s = img.copy(); s.putalpha(s.getchannel("A").point(lambda v: int(v * clamp(k)))); return s

# ───────────── chữ ─────────────
def text_c(im, txt, cx, cy, fnt, fill, alpha=1.0, spacing=0, shadow=True):
    w = sum(fnt.getlength(ch) + spacing for ch in txt) - spacing; h = fnt.size * 1.5
    lay = Image.new("RGBA", (int(w + 80), int(h + 80)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x = 40
    if shadow:
        sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); x2 = 40
        for ch in txt: sd.text((x2, 46 + fnt.size * .08), ch, font=fnt, fill=(0, 0, 0, 140)); x2 += fnt.getlength(ch) + spacing
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(fnt.size * .08)))
    for ch in txt: d.text((x, 40), ch, font=fnt, fill=fill + (255,)); x += fnt.getlength(ch) + spacing
    if alpha < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    comp(im, lay, cx - lay.width / 2, cy - lay.height / 2 + fnt.size * .15)
@lru_cache(maxsize=None)
def grad_col(h):
    t = (np.arange(h, dtype=np.float32) / h)[:, None]; top, mid, bot = np.array((255, 240, 170), np.float32), np.array((255, 205, 55), np.float32), np.array((172, 116, 0), np.float32)
    return np.where(t < .5, top + (mid - top) * (t / .5), mid + (bot - mid) * ((t - .5) / .5))
def gold_text(im, txt, cx, cy, fnt, sp, prog, sx=-9999, glow=.35):
    """Chữ vàng kim loại: từng chữ hiện theo prog(i) (0..1), vệt sáng chéo ở x = sx (toạ độ khung)."""
    ws = [fnt.getlength(c) for c in txt]; tw = sum(ws) + sp * (len(txt) - 1); pad = int(fnt.size * .9); fh = int(fnt.size * 1.35)
    LW, LH = int(tw) + 2 * pad, fh + 2 * pad; layer = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); x = float(pad); gx0 = cx - LW / 2
    for i, c in enumerate(txt):
        p = clamp(prog(i)); pe = out_cubic(p)
        if p > 0 and c != " ":
            m = Image.new("L", (int(ws[i]) + 24, fh), 0); ImageDraw.Draw(m).text((12, int(fnt.size * .06)), c, font=fnt, fill=255)
            a = np.asarray(m, np.float32) / 255 * p; h, w = a.shape; gc = grad_col(h)[:, None, :]
            xs = (gx0 + x - 12 + np.arange(w))[None, :]; ys = np.arange(h)[:, None]; u = (xs - sx) + .45 * ys; band = np.exp(-(u / (fnt.size * .32)) ** 2)[..., None]
            rgb = gc + (255 - gc) * band * .92; patch = Image.fromarray(np.dstack([np.broadcast_to(rgb, (h, w, 3)), a * 255]).clip(0, 255).astype(np.uint8), "RGBA")
            layer.alpha_composite(patch, (int(x - 12), pad + int((1 - pe) * fnt.size * .45)))
        x += ws[i] + sp
    al = layer.getchannel("A"); out = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    if glow > 0: out.alpha_composite(Image.merge("RGBA", (*Image.new("RGB", (LW, LH), (255, 200, 60)).split(), al.filter(ImageFilter.GaussianBlur(fnt.size * .22)).point(lambda v: int(v * glow)))))
    sh = Image.merge("RGBA", (*Image.new("RGB", (LW, LH), (0, 0, 0)).split(), ImageChops.offset(al.filter(ImageFilter.GaussianBlur(fnt.size * .07)), 0, int(fnt.size * .06)).point(lambda v: int(v * .6))))
    out.alpha_composite(sh); out.alpha_composite(layer); comp(im, out, cx - LW / 2, cy - LH / 2); return tw

# ───────────── bố cục ─────────────
if LAND:
    TI = fit(CHANNEL, FB, 1500, 124, 6); SI = font(FR, 46); TO = fit(CHANNEL, FB, 1100, 96, 5); SO = font(FR, 40); THX = font(FB, 44); CLOSE = font(FR, 36); BTN = font(FB, 40)
    LI = dict(coin=300, rise=230, ty=660, ry=745, sy=815, slog=[" ".join(SLOGAN)])
    LO = dict(coin=170, cy=170, ty=360, sy=445, slog=[" ".join(SLOGAN)], thx=590, by=745, bw=470, bh=110, cl=900)
else:
    TI = fit(CHANNEL, FB, 940, 124, 6); SI = font(FR, 50); TO = fit(CHANNEL, FB, 900, 100, 5); SO = font(FR, 46); THX = font(FB, 52); CLOSE = font(FR, 40); BTN = font(FB, 44)
    LI = dict(coin=400, rise=340, ty=1030, ry=1125, sy=1205, slog=SLOGAN)
    LO = dict(coin=240, cy=450, ty=700, sy=830, slog=SLOGAN, thx=1050, by=1270, bw=560, bh=130, cl=1500)

# ───────────── INTRO ─────────────
IMPACT = 26
def intro_frame(f):
    im = BG.copy(); cx, cy0 = W / 2, H / 2
    up = spring(f - 30, 16, 90); inc = spring(f, 14, 90); drop = (1 - out_cubic(f / IMPACT)) * H * .35 if f < IMPACT else 0
    size = LI["coin"] * (.4 + .6 * inc) * (1 - .45 * up); cy = cy0 - drop - LI["rise"] * up; flip = lerp(f, 0, IMPACT, 2.5, 0)
    rays(im, cx, cy, f, strength=lerp(f, IMPACT - 4, IMPACT + 10, .25, 1.0)); dust(im, f)
    # sóng + tia lửa khi xu chạm
    t = f - IMPACT
    if 0 <= t < 30:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for k, dl in enumerate((0, 5)):
            tt = t - dl
            if tt >= 0:
                r = LI["coin"] * (.5 + tt * .075); a = int(210 * (1 - tt / 30) ** 2); d.ellipse((cx - r, cy0 - r * .55, cx + r, cy0 + r * .55) if False else (cx - r, cy0 - r, cx + r, cy0 + r), outline=(255, 226, 130, a), width=max(2, int(8 - tt * .2)))
        comp(im, ov, 0, 0)
        for i in range(44):
            r0 = np.random.default_rng(i); a0 = r0.uniform(0, 6.283); v = r0.uniform(8, 26); life = r0.uniform(14, 30)
            if t < life:
                px = cx + math.cos(a0) * v * t * 1.3; py = cy0 + math.sin(a0) * v * t * 1.3 + .6 * t * t
                comp(im, _faded(glow_sprite(int(7 + r0.integers(0, 8))), 1 - t / life), px - 14, py - 14)
    paste_coin(im, cx, cy, size, flip, glow=lerp3(f, [IMPACT - 2, IMPACT + 3, 60], [0, 1, .35]), glint=lerp(f, IMPACT, IMPACT + 18, -.3, 1.4))
    if 0 <= t < 10: comp(im, Image.new("RGBA", (W, H), (255, 236, 170, int(64 * (1 - t / 10) ** 2))), 0, 0)
    tw = sum(TI.getlength(c) + 6 for c in CHANNEL) - 6
    gold_text(im, CHANNEL, W / 2, LI["ty"], TI, 6, lambda i: (f - (36 + i * 1.7)) / 14, sx=W / 2 - tw / 2 - 150 + lerp(f, 58, 90, 0, tw + 300))
    sub = lerp(f, 58, 74, 0, 1); rw = int(600 * sub)
    if rw > 1:
        px = np.zeros((4, rw, 4), np.uint8); px[..., :3] = GOLD; px[..., 3] = (255 * np.sin(np.linspace(0, math.pi, rw)))[None, :]
        comp(im, Image.fromarray(px, "RGBA"), W // 2 - rw // 2, LI["ry"])
    for i, ln in enumerate(LI["slog"]):
        a = lerp(f, 64 + i * 8, 82 + i * 8, 0, 1); text_c(im, ln, W / 2, LI["sy"] + i * 68 + (1 - a) * 22, SI, PAPER, alpha=a, shadow=False)
    return im.convert("RGB")

# ───────────── OUTRO ─────────────
@lru_cache(maxsize=None)
def bell_img(size, col):
    S = size * 4; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((S * .46, S * .04, S * .54, S * .14), fill=col); d.ellipse((S * .22, S * .1, S * .78, S * .78), fill=col)
    d.rectangle((S * .22, S * .45, S * .78, S * .78), fill=col); d.rounded_rectangle((S * .1, S * .7, S * .9, S * .82), S * .05, fill=col); d.ellipse((S * .41, S * .82, S * .59, S * .98), fill=col)
    return im.resize((size, size), Image.LANCZOS)
@lru_cache(maxsize=None)
def cursor_img(k):
    S = int(k * 4); im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); pts = [(0, 0), (0, 44), (11, 34), (19, 52), (28, 48), (20, 31), (34, 31)]; pts = [(x * S / 70, y * S / 70) for x, y in pts]
    d.polygon(pts, fill=(255, 255, 255, 255), outline=(20, 20, 20, 255)); d.line(pts + [pts[0]], fill=(20, 20, 20, 255), width=max(2, S // 28)); return im.resize((int(k), int(k)), Image.LANCZOS)
BTN_T0, BTN_CLICK = 78, 124
def subscribe(im, f):
    bw, bh, cx, cy = LO["bw"], LO["bh"], W / 2, LO["by"]; a = clamp((f - BTN_T0) / 8)
    if a <= 0: return
    done = f >= BTN_CLICK + 3; sc = (.6 + .4 * spring(f - BTN_T0, 14, 120)) * (1 - .07 * lerp3(f, [BTN_CLICK - 2, BTN_CLICK + 1, BTN_CLICK + 6], [0, 1, 0]))
    if BTN_T0 + 10 < f < BTN_CLICK:   # vòng gợi ý nhấp
        for k in range(2):
            t = ((f - BTN_T0) / 22 + k * .5) % 1; ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); e = t * 60
            d.rounded_rectangle((cx - bw / 2 - e, cy - bh / 2 - e, cx + bw / 2 + e, cy + bh / 2 + e), bh / 2 + e, outline=(255, 90, 80, int(170 * (1 - t))), width=4); comp(im, ov, 0, 0)
    Z = 2; lay = Image.new("RGBA", (int(bw * Z) + 40 * Z, int(bh * Z) + 40 * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); o = 20 * Z
    d.rounded_rectangle((o, o + 8 * Z, o + bw * Z, o + bh * Z + 8 * Z), bh * Z / 2, fill=(0, 0, 0, 90)); lay = lay.filter(ImageFilter.GaussianBlur(7)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((o, o, o + bw * Z, o + bh * Z), bh * Z / 2, fill=((70, 76, 92, 255) if done else (230, 38, 34, 255)))
    if not done:
        hl = Image.new("RGBA", lay.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle((o + 4, o + 4, o + bw * Z - 4, o + bh * Z * .5), bh * Z / 2, fill=(255, 255, 255, 30)); lay.alpha_composite(hl)
    lay = lay.resize((lay.width // Z, lay.height // Z), Image.LANCZOS)
    txt = "ĐÃ ĐĂNG KÝ" if done else "ĐĂNG KÝ"; dd = ImageDraw.Draw(lay); tw = BTN.getlength(txt); isz = int(bh * .56)
    gx = (lay.width - (isz + 22 + tw)) / 2
    shake = 26 * math.sin((f - BTN_CLICK - 3) * .95) * math.exp(-(f - BTN_CLICK - 3) / 13) if done and f > BTN_CLICK + 3 else 0
    bell = bell_img(isz, (255, 255, 255, 255)).rotate(shake, resample=Image.BICUBIC, expand=False); lay.alpha_composite(bell, (int(gx), int(lay.height / 2 - isz / 2)))
    dd.text((gx + isz + 22, lay.height / 2 + bh * .02), txt, font=BTN, fill=(255, 255, 255, 255), anchor="lm")
    lay = lay.resize((max(2, int(lay.width * sc)), max(2, int(lay.height * sc))), Image.LANCZOS); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    comp(im, lay, cx - lay.width / 2, cy - lay.height / 2)
    if BTN_T0 + 14 < f < BTN_CLICK + 22:   # con trỏ chuột bay tới và bấm
        k = out_cubic((f - (BTN_T0 + 14)) / (BTN_CLICK - BTN_T0 - 14)); tx, ty = cx + bw * .18, cy + bh * .25; sx, sy = cx + bw * .85, cy + bh * 3.2
        al = 1 - clamp((f - BTN_CLICK - 8) / 14); cur = cursor_img(int(bh * .55)); cur = _faded(cur, al * clamp((f - BTN_T0 - 14) / 5)); comp(im, cur, sx + (tx - sx) * k, sy + (ty - sy) * k + (6 if BTN_CLICK - 1 < f < BTN_CLICK + 5 else 0))
def outro_frame(f):
    im = BG.copy(); cx = W / 2; cy = LO["cy"]; a = spring(f, 16, 90)
    rays(im, cx, cy, f + 40, strength=.8); dust(im, f + 60)
    paste_coin(im, cx, cy + (1 - a) * -60, LO["coin"] * (.5 + .5 * a), f / FPS * .32, glow=.45, glint=((f % 96) / 96) * 2.2 - .5)
    tw = sum(TO.getlength(c) + 5 for c in CHANNEL) - 5
    gold_text(im, CHANNEL, cx, LO["ty"], TO, 5, lambda i: (f - (8 + i * 1.8)) / 14, sx=cx - tw / 2 - 200 + ((f % 110) / 50) * (tw + 400))
    for i, ln in enumerate(LO["slog"]): text_c(im, ln, cx, LO["sy"] + i * 62, SO, PAPER, alpha=lerp(f, 30 + i * 6, 46 + i * 6, 0, 1), shadow=False)
    text_c(im, "Cảm ơn bạn đã xem", cx, LO["thx"] + (1 - lerp(f, 52, 70, 0, 1)) * 20, THX, PAPER, alpha=lerp(f, 52, 70, 0, 1))
    subscribe(im, f)
    text_c(im, "Câu chuyện tiếp theo đang chờ bạn", cx, LO["cl"] + (1 - lerp(f, BTN_CLICK + 16, BTN_CLICK + 34, 0, 1)) * 18, CLOSE, GOLD, alpha=lerp(f, BTN_CLICK + 16, BTN_CLICK + 34, 0, 1), shadow=False)
    if f > 16 * FPS - 8: comp(im, Image.new("RGBA", (W, H), (5, 10, 19, int(255 * lerp(f, 16 * FPS - 8, 16 * FPS - 1, 0, 1)))), 0, 0)
    return im.convert("RGB")

# ───────────── thẻ kết 3 s cho video ngắn (TikTok / Reels / Shorts) ─────────────
def short_end_frame(f):
    im = BG.copy(); cx = W / 2; a = spring(f, 16, 90); t = lerp(f, 14, 28, 0, 1)
    rays(im, cx, 640, f + 20, strength=.8); dust(im, f + 30)
    paste_coin(im, cx, 640 - (1 - a) * 80, 260 * (.5 + .5 * a), f / FPS * .4, glow=.5, glint=((f % 48) / 48) * 2.2 - .5)
    tw = sum(TO.getlength(c) + 5 for c in CHANNEL) - 5
    gold_text(im, CHANNEL, cx, 900, TO, 5, lambda i: (f - (4 + i * 1.2)) / 10, sx=cx - tw / 2 - 200 + lerp(f, 14, 50, 0, tw + 400))
    for i, ln in enumerate(["Xem bản đầy đủ", "trên kênh"]): text_c(im, ln, cx, 1050 + i * 70, THX, PAPER, alpha=t, shadow=True)
    text_c(im, "Theo dõi để không bỏ lỡ tập tiếp theo", cx, 1250, CLOSE, GOLD, alpha=t, shadow=False)
    return im.convert("RGB")

# ───────────── dựng + ghép ─────────────
def load(p, tmp):
    subprocess.run([FF, "-y", "-i", str(p), "-ar", str(SR), "-ac", "1", str(tmp)], capture_output=True, check=True); a, _ = sf.read(tmp); return a
def build_one(name, fn, secs, parts):
    OUT.mkdir(parents=True, exist_ok=True); n = int(secs * OFPS); au = np.zeros(int(secs * SR))
    for src, at, vol in parts:
        a = load(src, OUT / "_t.wav") * vol; i = int(at * SR); au[i:i + len(a)] += a[:len(au) - i]
    sf.write(OUT / f"{name}{SUF}.wav", np.clip(au, -1, 1), SR)
    p = subprocess.Popen([FF, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(OFPS), "-i", "-", "-i", str(OUT / f"{name}{SUF}.wav"),
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(OFPS), "-c:a", "aac", "-b:a", "160k", "-t", str(secs), str(OUT / f"{name}{SUF}.mp4")], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for f in range(n): p.stdin.write(fn(f * FPS / OFPS).tobytes())
    p.stdin.close(); p.wait(); print(f"OK {OUT / (name + SUF + '.mp4')} ({n} khung)")
INTRO_AUDIO = [(BR / "intro.wav", 1.5, 1.0), (BR / "coin.wav", IMPACT / FPS, .55)]
OUTRO_AUDIO = [(BR / "outro.wav", 0, 1.0), (BR / "coin.wav", BTN_CLICK / FPS, .35)]
def build():
    build_one("intro", intro_frame, 5, INTRO_AUDIO); build_one("outro", outro_frame, 16, OUTRO_AUDIO)
def still():
    OUT.mkdir(parents=True, exist_ok=True)
    for nm, fn, fr in [("intro", intro_frame, [14, 27, 34, 52, 70, 118]), ("outro", outro_frame, [20, 70, 100, 130, 200, 300])]:
        for f in fr: fn(f).save(OUT / f"still-{nm}{SUF}-{f}.png")
    print("OK still")
def attach(src, dst):
    """intro + video + outro. Mã hoá lại (concat filter) vì video chính có thể khác dải màu/fps với intro/outro."""
    src, dst = Path(src).resolve(), Path(dst).resolve(); dst.parent.mkdir(parents=True, exist_ok=True)
    ins = [OUT / "intro.mp4", src, OUT / "outro.mp4"]
    fc = "".join(f"[{i}:v]scale={W}:{H},fps={OFPS},format=yuv420p,setsar=1[v{i}];[{i}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=mono[a{i}];" for i in range(3))
    fc += "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]"
    cmd = [FF, "-y"] + sum([["-i", str(p)] for p in ins], []) + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stderr[-600:] if r.returncode else f"OK {dst}")

def voice():
    """Giọng Hải Đăng từ Kaggle (b001 = intro, b002 = outro) -> cắt khoảng lặng; tiếng xu 'ting' tự tổng hợp."""
    def trim(a, th=.01):
        idx = np.nonzero(np.abs(a) > th)[0]; return a[max(0, idx[0] - int(.05 * SR)):idx[-1] + int(.15 * SR)] if len(idx) else a
    BR.mkdir(parents=True, exist_ok=True)
    for src, name in (("b001", "intro"), ("b002", "outro")):
        a = load(WAVS / f"{src}.wav", OUT / "_t.wav"); a = trim(a); sf.write(BR / f"{name}.wav", a, SR); print(name, f"{len(a) / SR:.2f}s")
    coin(); print("coin 0.90s")

# ───────────── thẻ mở / thẻ kết cho video ngắn (khung dọc) — cùng nhận diện với intro/outro ─────────────
LABEL = font(FB, 40); BADGE = font(FB, 60); HOOK = font(FB, 78); NEXT = font(FB, 70); SMALL = font(FR, 42)
def wrap(txt, fnt, maxw):
    lines, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if cur and fnt.getlength(t) > maxw: lines.append(cur); cur = w
        else: cur = t
    return lines + ([cur] if cur else [])
def dots(im, cx, y, n, cur, a=1.0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); gap = 56; x0 = cx - gap * (n - 1) / 2
    for i in range(n):
        r = 16 if i + 1 == cur else 9; col = GOLD + (int(255 * a),) if i + 1 == cur else (255, 255, 255, int(90 * a)); d.ellipse((x0 + i * gap - r, y - r, x0 + i * gap + r, y + r), fill=col)
    comp(im, ov, 0, 0)
LABEL = font(FB, 40); BADGE = font(FB, 60); HOOK = font(FB, 84); NEXT = font(FB, 76); SMALL = font(FR, 42)
def open_frame_fn(part, total, hook, series, ep="", prev=""):
    def fn(f):
        im = BG.copy(); cx = W / 2; a = spring(f, 16, 90); t = lerp(f, 8, 22, 0, 1)
        rays(im, cx, 560, f, strength=.7); dust(im, f)
        paste_coin(im, cx, 400 - (1 - a) * 60, 190 * (.6 + .4 * a), f / FPS * .35, glow=.4, glint=((f % 60) / 60) * 2.2 - .5)
        text_c(im, series, cx, 590, LABEL, GOLD, alpha=a, spacing=3, shadow=False)
        bw, bh = 560, 96; pill = Image.new("RGBA", (bw + 20, bh + 20), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle((10, 10, bw + 10, bh + 10), bh / 2, fill=GOLD + (255,))
        pill.putalpha(pill.getchannel("A").point(lambda v: int(v * a))); comp(im, pill, cx - bw / 2 - 10, 700 - bh / 2 - 10 + (1 - a) * 20)
        text_c(im, f"{ep}PHẦN {part}/{total}", cx, 700, BADGE, NAVY, alpha=a, shadow=False)
        lines = wrap(hook, HOOK, 920)
        for i, ln in enumerate(lines): text_c(im, ln, cx, 940 + i * 110 + (1 - t) * 30, HOOK, PAPER, alpha=t)
        if prev:
            for i, ln in enumerate(wrap("Trước đó: " + prev, SMALL, 880)): text_c(im, ln, cx, 1330 + i * 56, SMALL, (207, 216, 230), alpha=t, shadow=False)
        dots(im, cx, 1620, total, part, a)
        return im.convert("RGB")
    return fn
def end_frame_fn(part, total, nxt, series):
    def fn(f):
        im = BG.copy(); cx = W / 2; a = spring(f, 16, 90); t = lerp(f, 6, 20, 0, 1); u = lerp(f, 16, 30, 0, 1)
        rays(im, cx, 520, f + 30, strength=.7); dust(im, f + 50)
        paste_coin(im, cx, 360, 190 * (.6 + .4 * a), f / FPS * .35 + .3, glow=.4, glint=((f % 60) / 60) * 2.2 - .5)
        text_c(im, "XEM TIẾP" if part < total else "SẮP TỚI", cx, 640, LABEL, GOLD, alpha=t, spacing=6, shadow=False)
        for i, ln in enumerate(wrap(nxt, NEXT, 900)): text_c(im, ln, cx, 760 + i * 96 + (1 - t) * 24, NEXT, PAPER, alpha=t)
        dots(im, cx, 1130, total, part + (1 if part < total else 0), t)
        tw = sum(TO.getlength(c) + 5 for c in CHANNEL) - 5
        gold_text(im, CHANNEL, cx, 1400, TO, 5, lambda i: (f - (14 + i * 1.2)) / 10, sx=cx - tw / 2 - 200 + lerp(f, 24, 70, 0, tw + 400))
        text_c(im, "Theo dõi để không bỏ lỡ", cx, 1520, SMALL, (207, 216, 230), alpha=u, shadow=False)
        return im.convert("RGB")
    return fn

def coin():
    """Tiếng xu 'ting' tự tổng hợp -> build/brand/coin.wav"""
    BR.mkdir(parents=True, exist_ok=True)
    t = np.arange(int(.9 * SR)) / SR; env = np.exp(-t * 6.5)
    ting = sum(w * np.sin(2 * np.pi * f * t) for f, w in ((2637, 1.0), (3951, .5), (5274, .25), (7902, .08))) * env
    click = np.random.default_rng(3).normal(0, 1, len(t)) * np.exp(-t * 90) * .5
    c = ting + click; c = c / np.abs(c).max() * .8; sf.write(BR / "coin.wav", c, SR)
def short_cards(outdir, k, total, title, nxt, series, ep, prev, open_secs=4.0, end_secs=5.0):
    """Dựng open-kk.mp4 và end-kk.mp4 vào outdir (thay cho thẻ chữ đơn giản)."""
    global OUT
    if not (BR / "coin.wav").exists(): coin()
    save, OUT = OUT, Path(outdir); OUT.mkdir(parents=True, exist_ok=True)
    try:
        build_one(f"open-{k:02d}", open_frame_fn(k, total, title, series, ep, prev), open_secs, [(BR / "coin.wav", .15, .5)])
        build_one(f"end-{k:02d}", end_frame_fn(k, total, nxt, series), end_secs, [(BR / "coin.wav", .1, .3)])
    finally: OUT = save
    return Path(outdir) / f"open-{k:02d}.mp4", Path(outdir) / f"end-{k:02d}.mp4"

if __name__ == "__main__":
    if sys.argv[1] == "voice": voice()
    elif sys.argv[1] == "build": build()
    elif sys.argv[1] == "still": still()
    elif sys.argv[1] == "short": build_one("end-short", short_end_frame, 3, [(BR / "coin.wav", .5, .35)])
    elif sys.argv[1] == "attach": attach(sys.argv[2], sys.argv[3])
