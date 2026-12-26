"""Data cards (PIL overlays, 1080x1920): stat / bars / drop / list. A card spec is a dict; draw(img, spec, alpha) composites it at the top."""
from PIL import Image, ImageDraw, ImageFont
GOLD = (255, 217, 122); WHITE = (255, 255, 255); DARK = (28, 16, 20); RED = (255, 120, 110); GREEN = (140, 230, 160); BLUE = (130, 200, 255)
_F = {}
def font(sz, bold=True):
    k = (sz, bold)
    if k not in _F: _F[k] = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf', sz)
    return _F[k]
X0, X1, Y0 = 70, 1010, 170

def _panel(d, h):
    d.rounded_rectangle((X0, Y0, X1, Y0+h), 36, fill=DARK+(252,), outline=GOLD+(255,), width=5)
def _ctext(d, y, t, f, col):
    w = d.textlength(t, font=f); d.text(((X0+X1)/2-w/2, y), t, font=f, fill=col+(255,))
def _fit(d, t, sz, maxw):
    while sz > 28 and d.textlength(t, font=font(sz)) > maxw: sz -= 4
    return font(sz)

def draw(img, spec, alpha=1.0):
    if alpha <= 0: return img
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); k = spec['type']; mw = X1-X0-80
    A = 245
    if spec.get('soft'):
        from PIL import ImageFilter
        top = img.crop((0, 0, img.size[0], 880)); m = Image.new('L', top.size, 0); md = ImageDraw.Draw(m)
        for yy in range(0, 880, 4): md.rectangle((0, yy, top.size[0], yy+4), fill=int(255*alpha*min(1, (880-yy)/180)))
        img.paste(top.filter(ImageFilter.GaussianBlur(20)), (0, 0), m); A = 125
    for yy in range(0, 880, 4): d.rectangle((0, yy, img.size[0], yy+4), fill=(10, 6, 8, A if yy < 700 else int(A*max(0, 1-(yy-700)/180))))
    if k == 'stat':
        h = 470; _panel(d, h)
        _ctext(d, Y0+40, spec['kicker'], _fit(d, spec['kicker'], 46, mw), GOLD)
        _ctext(d, Y0+130, spec['big'], _fit(d, spec['big'], 170, mw), spec.get('col', WHITE))
        for i, s in enumerate(spec.get('sub', [])): _ctext(d, Y0+340+i*56, s, _fit(d, s, 40, mw), (225, 215, 200))
    elif k == 'bars':
        rows = spec['rows']; h = 150+len(rows)*170; _panel(d, h)
        _ctext(d, Y0+34, spec['title'], _fit(d, spec['title'], 46, mw), GOLD)
        mx = max(r[1] for r in rows)
        for i, (lab, val, txt, col) in enumerate(rows):
            y = Y0+120+i*170; d.text((X0+40, y), lab, font=font(40), fill=WHITE+(255,))
            bw = max(30, (X1-X0-80)*val/mx*.98); d.rounded_rectangle((X0+40, y+52, X0+40+bw, y+112), 18, fill=col+(255,))
            f = font(40); tw = d.textlength(txt, font=f)
            if bw > tw+40: d.text((X0+40+bw-tw-18, y+58), txt, font=f, fill=DARK+(255,))
            else: d.text((X0+40+bw+14, y+58), txt, font=f, fill=col+(255,))
    elif k == 'drop':
        h = 520; _panel(d, h); _ctext(d, Y0+34, spec['title'], _fit(d, spec['title'], 46, mw), GOLD)
        for i, (lab, a, b) in enumerate(spec['rows']):
            y = Y0+130+i*190; d.text((X0+40, y), lab, font=font(34), fill=(225, 215, 200, 255))
            d.text((X0+40, y+48), a, font=font(66), fill=GREEN+(255,))
            d.text((X0+400, y+52), '→', font=font(66), fill=WHITE+(255,))
            d.text((X0+500, y+48), b, font=font(66), fill=RED+(255,))
    elif k == 'list':
        its = spec['items']; h = 130+len(its)*118; _panel(d, h); _ctext(d, Y0+34, spec['title'], _fit(d, spec['title'], 46, mw), GOLD)
        for i, t in enumerate(its):
            y = Y0+120+i*118; d.ellipse((X0+40, y+10, X0+100, y+70), fill=GOLD+(255,)); d.text((X0+57, y+14), str(i+1), font=font(44), fill=DARK+(255,))
            d.text((X0+125, y+14), t, font=_fit(d, t, 40, mw-90), fill=WHITE+(255,))
    if alpha < 1: ov.putalpha(ov.getchannel('A').point(lambda v: int(v*alpha)))
    img.paste(ov, (0, 0), ov); return img
