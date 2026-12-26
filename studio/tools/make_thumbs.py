"""Ảnh bìa dọc phong cách chibi cho video dài + short (ep31 trở đi).

python -X utf8 studio/tools/make_thumbs.py ep31 [ep32 ...]
  -> output/<ep>/thumbnail_v.jpg và output/<ep>/shorts_thumbs/shortKK.jpg (1080x1920)
Chữ short lấy từ episodes/<ep>/shorts.json (titles)."""
import importlib, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'studio', 'series', 'sdt', 'story'))
import cairo
from PIL import Image
import engine
import lib

# ep: (dòng chữ bìa, tên nhân vật trong story/epXX.py hoặc lib, vật biểu tượng, nền)
EPS = {
    'ep31': (['VÌ SAO NGƯỜI VIỆT', 'THÍCH TÍCH', 'TRỮ VÀNG?'], 'LAN', 'gold', 'wine'),
    'ep32': (['AI QUYẾT ĐỊNH', 'GIÁ VÀNG', 'THẾ GIỚI?'], 'HANH', 'gold', 'night'),
    'ep33': (['VÌ SAO VÀNG', 'TRONG NƯỚC', 'ĐẮT HƠN?'], 'QUAN', 'gold', 'green'),
    'ep34': (['USD MẤT GIÁ,', 'VIỆT NAM', 'RA SAO?'], 'MAI', 'usd', 'wine'),
    'ep35': (['VÌ SAO BẤT ỔN', 'USD LẠI', 'TĂNG GIÁ?'], 'LINH', 'usd', 'night'),
    'ep36': (['VÀNG CÓ LUÔN', 'LÀ NƠI', 'TRÚ ẨN?'], 'THANH', 'gold', 'plum'),
    'ep37': (['SAO KHÔNG', 'IN TIỀN', 'ĐỂ GIÀU?'], 'TAM', 'note', 'stage'),
    'ep38': (['DỰ TRỮ', 'NGOẠI HỐI', 'LÀ GÌ?'], 'BINH', 'usd', 'green'),
    'ep39': (['TIỀN MẠNH', 'HAY YẾU', 'CÓ LỢI?'], 'HA', 'usd', 'night'),
    'ep40': (['VÀNG, USD', 'HAY', 'BITCOIN?'], 'HA', 'three', 'plum'),
}


def outlined(cr, s, y, size, fill, maxw=1000, stroke=18):
    cr.select_font_face('Arial', 0, 1); cr.set_font_size(size); w = cr.text_extents(s).x_advance
    if w > maxw: cr.set_font_size(size*maxw/w); w = maxw
    cr.new_path(); cr.move_to(540-w/2, y); cr.text_path(s)
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(stroke); lib.col(cr, '#1A1020'); cr.stroke_preserve(); lib.col(cr, fill); cr.fill()


def wrap(t, n=3):
    """chia tiêu đề thành tối đa n dòng gần bằng nhau"""
    words = t.split(); n = min(n, max(1, (len(t)+13)//14), len(words))
    best = None
    def split(ws, k):
        if k == 1: yield [' '.join(ws)]; return
        for i in range(1, len(ws)-k+2):
            for rest in split(ws[i:], k-1): yield [' '.join(ws[:i])]+rest
    for c in split(words, n):
        if best is None or max(map(len, c)) < max(map(len, best)): best = c
    return [x.upper() for x in best]


def symbol(cr, kind, y):
    if kind == 'gold': lib.gold_bar(cr, 540, y, 420)
    elif kind == 'usd': lib.coin(cr, 540, y, 130, '$')
    elif kind == 'note':
        for k, (dx, dy) in enumerate(((-150, 40), (150, 40), (0, -20))): lib.note(cr, 540+dx, y+dy, 330)
    else:
        lib.gold_bar(cr, 240, y, 280); lib.coin(cr, 540, y, 130, '$'); lib.coin(cr, 840, y, 130, 'BTC', '#F4A23C')


def cover(path, hero, kind, bg, top, lines, badge, face, pose):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, lib.W if hasattr(lib, 'W') else 1080, 1920); cr = cairo.Context(sf)
    s = engine.Ctx(cr, sf, 1.0, 1.0, 3.0, False)
    lib.stage(s, bg)
    lib.tag(cr, 540, 210, top, '#1C2438', 46)
    big = len(lines) > 0 and max(map(len, lines)) <= 12
    size = 138 if big else 112
    for k, line in enumerate(lines):
        outlined(cr, line, 400+k*(size+22), size, '#FFE14A' if k == len(lines)-1 else '#FFFFFF')
    engine.lit(s, lambda c: symbol(c, kind, 890), .3)
    lib.act(s, hero, 540, 1665, 130, face, pose, seed=.5)
    lib.tag(cr, 540, 1760, badge, '#C8202C', 58)
    img = Image.frombuffer('RGBA', (1080, 1920), bytes(sf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    os.makedirs(os.path.dirname(path), exist_ok=True); img.save(path, quality=92)


def make(ep):
    lines, name, kind, bg = EPS[ep]
    mod = importlib.import_module(ep)
    hero = getattr(mod, name, None) or getattr(lib, name)
    sj = json.load(open(os.path.join(ROOT, 'episodes', ep, 'shorts.json'), encoding='utf-8'))
    num = int(ep[2:]); out = os.path.join(ROOT, 'output', ep)
    cover(os.path.join(out, 'thumbnail_v.jpg'), hero, kind, bg, f'SAU ĐỒNG TIỀN · TẬP {num}', lines, 'TRỌN BỘ', 'think', 'think')
    n = len(sj['titles'])
    faces = (('wow', 'cheek'), ('think', 'think'), ('glad', 'point_up'), ('worry', 'shrug'), ('happy', 'present'))
    for k, t in enumerate(sj['titles'], 1):
        face, pose = faces[(k-1) % len(faces)]
        cover(os.path.join(out, 'shorts_thumbs', f'short{k:02d}.jpg'), hero, kind, bg, f'SAU ĐỒNG TIỀN · TẬP {num}', wrap(t), f'PHẦN {k}/{n}', face, pose)
    print('OK', ep, 1+n, 'ảnh')


if __name__ == '__main__':
    for e in sys.argv[1:]: make(e)
