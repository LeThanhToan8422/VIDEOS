"""Hàng đợi đăng video SAU ĐỒNG TIỀN lên YouTube / Facebook Page / TikTok.

Chạy từ gốc repo:
  python -X utf8 studio/tools/publish.py meta [ep04 ep05 ...]      # tạo tiêu đề/mô tả/chương -> episodes/<ep>/publish.json (sửa tay được)
  python -X utf8 studio/tools/publish.py plan --start 2026-12-14   # xếp lịch (1 video dài + 2 shorts mỗi ngày) -> publish/queue.json
  python -X utf8 studio/tools/publish.py status                    # xem trạng thái từng mục
  python -X utf8 studio/tools/publish.py auth youtube              # cấp quyền YouTube một lần (mở trình duyệt)
  python -X utf8 studio/tools/publish.py run [--platform youtube] [--ep ep21] [--limit 3]        # CHẠY THỬ, không gửi gì
  python -X utf8 studio/tools/publish.py run --go ...              # gửi thật (riêng tư + hẹn giờ / nháp, KHÔNG đăng công khai ngay)
Xem docs/PUBLISHING.md để cấp khóa. Khóa/token nằm trong .secrets/publish.json (git bỏ qua)."""
import subprocess, argparse, datetime as dt, json, os, re, sys, time, urllib.parse, webbrowser
import http.server
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import media  # kho video trên GitHub Release (chạy được trên GitHub Actions không có thư mục output/)

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
SECRETS = '.secrets/publish.json'
CHANNEL = 'main'  # kênh SAU ĐỒNG TIỀN (kênh Một Phút Sử Việt nằm ở nhánh histories, công cụ riêng)
EXPECT = {'main': 'SAU ĐỒNG TIỀN'}  # tên kênh phải khớp mới được đăng
QUEUE = 'publish/queue.json'
CONFIG = 'publish/config.json'
INTRO_SEC = 5.0  # intro kênh ở đầu video đã ghép (brand.py attach), chương YouTube lệch tương ứng

# thư mục tập -> số video trong Series.md
VIDEO_NO = {'ep01': 11, 'ep02': 12, 'ep03': 13, 'ep04': 16, 'ep05': 15, 'ep06': 17, 'ep07': 14, 'ep08': 18, 'ep09': 19, 'ep10': 20}
VIDEO_NO.update({f'ep{n}': n + 10 for n in range(11, 41)})
SERIES_TAGS = {
    'VÀNG, USD VÀ TỶ GIÁ': ['GiaVang', 'USD', 'TaiChinh'],
    'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ': ['NganHang', 'TienTe', 'TaiChinh'],
    'KINH TẾ VIỆT NAM': ['KinhTeVietNam', 'KinhTe', 'TaiChinh'],
    'KINH TẾ THẾ GIỚI': ['KinhTeTheGioi', 'KinhTe', 'TaiChinh'],
}
OLD_SHORTS = {  # shorts ep02/ep03 làm trước khi có shorts.json
    'ep02': ['Một khoản vay có thể tạo ra tiền mới?', 'Ngân hàng không đơn giản lấy tiền gửi rồi cho vay', 'Theo dõi một tỷ đồng được tạo ra như thế nào',
             'Tiền mới được tạo ra, nhưng giàu có có tăng lên không?', 'Điều gì ngăn ngân hàng tạo ra tiền vô hạn? (1/2)',
             'Điều gì ngăn ngân hàng tạo ra tiền vô hạn? (2/2)', 'Khi bạn trả nợ, tiền cũng có thể biến mất', 'Kết luận: ngân hàng còn tham gia tạo ra tiền'],
    'ep03': ['Điều gì xảy ra nếu hàng triệu người cùng rút tiền?', 'Ngân hàng không giữ toàn bộ tiền gửi trong kho', 'Khi niềm tin biến thành cuộc đua rút tiền',
             'Mất thanh khoản không giống với phá sản', 'Silicon Valley Bank sụp đổ nhanh đến mức nào?', 'Ngân hàng trung ương có cứu được ngân hàng bị rút tiền?',
             'Ngân hàng sụp đổ, tiền gửi được bảo vệ đến đâu?', 'Một cuộc bank run không chỉ là chuyện của một ngân hàng', 'Kết luận: thứ ngân hàng cần nhất không chỉ là tiền'],
}
SERIES_TAGS_VI = {
    'VÀNG, USD VÀ TỶ GIÁ': ['giá vàng', 'đô la Mỹ', 'tỷ giá'],
    'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ': ['ngân hàng', 'hệ thống ngân hàng', 'hệ thống tiền tệ'],
    'KINH TẾ VIỆT NAM': ['kinh tế Việt Nam', 'kinh tế vĩ mô', 'nền kinh tế Việt Nam'],
    'KINH TẾ THẾ GIỚI': ['kinh tế thế giới', 'kinh tế toàn cầu', 'kinh tế vĩ mô'],
}
DISCLAIMER = ('Các nhân vật và con số trong ví dụ mở đầu là giả định để dễ hình dung. '
              'Nội dung mang tính giáo dục, không phải lời khuyên đầu tư. '
              'Hình ảnh do kênh tự vẽ bằng code; giọng đọc là giọng tổng hợp (AI).')

DEFAULT_CONFIG = {
    'tz': '+07:00', 'long_time': '20:00', 'short_times': ['12:00', '16:00', '19:00', '21:30'],
    'youtube': {'category_id': '27', 'language': 'vi', 'made_for_kids': False, 'synthetic_disclosure': True},
    'tiktok': {'is_aigc': True},
    'facebook_horizon_days': 29,
    'skip': ['ep01', 'ep02', 'ep03'],  # đã đăng trên kênh trước khi có công cụ này
}


def long_file(ep):
    """bản "diễn theo lời" (_dien) nếu có, không thì tên cũ"""
    new = f'output/{ep}/sau_dong_tien_{ep}_dien.mp4'
    return new if os.path.exists(new) else f'output/{ep}/sau_dong_tien_{ep}.mp4'


def jload(p, default=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def jsave(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def cfg():
    c = json.loads(json.dumps(DEFAULT_CONFIG)); u = jload(CONFIG, {})
    for k, v in u.items():
        c[k] = {**c[k], **v} if isinstance(v, dict) and isinstance(c.get(k), dict) else v
    return c


# ───────────────────────── metadata ─────────────────────────
def series_md():
    """{video_no: (title, series_name)} từ Series.md"""
    out = {}; cur = ''
    for ln in open('Series.md', encoding='utf-8'):
        m = re.match(r'## Series \d+\s*[–-]\s*(.+)', ln.strip())
        if m: cur = m.group(1).strip(); continue
        m = re.match(r'\|\s*(\d+)[^|]*\|\s*\*\*(.+?)\*\*', ln)
        if m: out[int(m.group(1))] = (m.group(2).strip(), cur)
    return out


def hook(ep):
    """vài câu đầu của PHẦN 1 làm đoạn mở đầu mô tả"""
    paras, in1 = [], False
    for ln in open(f'episodes/{ep}/script.md', encoding='utf-8'):
        ln = ln.strip()
        if ln.startswith('## PHẦN 1'): in1 = True; continue
        if ln.startswith('## PHẦN 2'): break
        if in1 and ln: paras.append(ln)
    s = ' '.join(paras)
    s = re.sub(r'\s+', ' ', s)
    return (s[:330].rsplit(' ', 1)[0] + '…') if len(s) > 330 else s


def sources_line(ep):
    for ln in open(f'episodes/{ep}/script.md', encoding='utf-8'):
        if ln.startswith('# (') and 'Số liệu' in ln:
            m = re.search(r'Số liệu (?:từ|tham khảo từ)?\s*(.+?)(?:;|\.)?\s*(?:xem sources\.md|Nhân vật|Ví dụ|\))', ln)
            if m: return m.group(1).strip().rstrip(',;. ')
    return ''


def part_titles(ep):
    out = []
    for ln in open(f'episodes/{ep}/script.md', encoding='utf-8'):
        m = re.match(r'## PHẦN \d+ \| (.+)', ln.strip())
        if m:
            t = m.group(1).strip()
            out.append('Tập tiếp theo' if t.upper() == 'CTA' else t[:1].upper() + t[1:].lower())
    return out


def ts(sec):
    sec = max(0, int(sec)); return f'{sec // 60:02d}:{sec % 60:02d}'


def chapters(ep):
    tl = jload(f'build/{ep}/timeline.json')
    titles = part_titles(ep)
    if not tl or not titles: return []
    ps = tl['parts']; out = []
    meta = jload(f'episodes/{ep}/shorts.json', {})
    if meta.get('groups'):  # short ghép nhiều phần: mỗi chương = một nhóm, tên theo short
        for k, (g, t) in enumerate(zip(meta['groups'], meta['titles'])):
            out.append((0 if k == 0 else ps[g[0] - 1]['start'] + INTRO_SEC, t))
        return out
    sj = jload(f'episodes/{ep}/shorts.json', {}).get('titles', [])  # tiêu đề viết tay đúng chính tả/tên riêng
    for i, p in enumerate(ps):
        t = sj[i] if i < len(sj) else (titles[i] if i < len(titles) else p['title'])
        if i == len(ps) - 1 and titles and titles[-1] == 'Tập tiếp theo': t = 'Tập tiếp theo'
        start = 0 if i == 0 else p['start'] + INTRO_SEC
        out.append((start, t))
    return out


def tags_for(series, titles):
    base = ['Sau Dong Tien', 'SAU ĐỒNG TIỀN'] + SERIES_TAGS_VI.get(series, ['kinh tế']) + ['kiến thức tài chính', 'tài chính cá nhân', 'kinh tế học', 'tiền tệ', 'giáo dục tài chính', 'giải thích kinh tế', 'kinh tế dễ hiểu', 'video hoạt hình giáo dục']
    out, n = [], 0
    for t in base + [x.lower().rstrip('?') for x in titles]:
        if t in out or len(t) > 45: continue
        if n + len(t) + 1 > 450: break
        out.append(t); n += len(t) + 1
    return out


def cut_title(t, n=100):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0]


def build_meta(ep):
    no = VIDEO_NO[ep]; num = int(ep[2:]); sm = series_md()
    title, series = sm.get(no, (f'Tập {no}', ''))
    sj = jload(f'episodes/{ep}/shorts.json', {})
    ptitles = sj.get('titles', []) or OLD_SHORTS.get(ep, [])
    nxt = sj.get('next', '')
    tags = ['SauĐồngTiền'] + SERIES_TAGS.get(series, ['KinhTe'])
    hashtags = ' '.join('#' + t for t in tags)
    ch = chapters(ep)
    chap = '\n'.join(f'{ts(s)} {t}' for s, t in ch) if len(ch) >= 3 else ''
    src = sources_line(ep)
    bullets = [f'🔹 {t}' for t in ptitles[:9]]
    desc = [hook(ep), '']
    if bullets: desc += ['Trong tập này, **SAU ĐỒNG TIỀN** sẽ cùng bạn đi qua:', ''] + bullets + ['']
    desc += ['📺 Đừng quên LIKE, CHIA SẺ và ĐĂNG KÝ kênh **SAU ĐỒNG TIỀN** để cùng khám phá những câu chuyện phía sau đồng tiền.', '']
    if nxt: desc += [f'🔔 Tập tiếp theo: {nxt}', '']
    if chap: desc += ['Chương:', chap, '']
    desc += [f'Series: {series}.', 'SAU ĐỒNG TIỀN – Hiểu về tiền. Hiểu về cuộc sống.', '']
    if src: desc += [f'Nguồn tham khảo chính: {src}.', '']
    desc += [DISCLAIMER, '', hashtags]
    meta = {'ep': ep, 'video_no': no, 'series': series,
            'long': {'title': cut_title(title.upper()), 'description': '\n'.join(desc).strip(), 'tags': tags_for(series, ptitles)},
            'shorts': []}
    files = sorted(f for f in os.listdir(f'output/{ep}/shorts') if f.endswith('.mp4')) if os.path.isdir(f'output/{ep}/shorts') else []
    n = len(files)
    for i, f in enumerate(files):
        t = ptitles[i] if i < len(ptitles) else f'Phần {i + 1}'
        d = [f'**[Tập {num} – Phần {i + 1}/{n}] {t.upper()}**', '',
             f'Đây là phần {i + 1}/{n} của video đầy đủ "{title}".', '{long_url}',
             '📺 Xem bản đầy đủ và các phần khác trên kênh SAU ĐỒNG TIỀN. Đừng quên LIKE, ĐĂNG KÝ và bật chuông thông báo!', '', DISCLAIMER, '',
             hashtags + ' #Shorts']
        meta['shorts'].append({'file': f'output/{ep}/shorts/{f}', 'title': cut_title(f'[Tập {num} – Phần {i + 1}/{n}] {t.upper()}'),
                               'description': '\n'.join(d), 'tags': tags_for(series, [t]), 'caption': f'{t} {hashtags}'})
    meta['long']['file'] = long_file(ep)
    return meta


def hook_short(ep, i):
    """1–2 câu đầu của phần thứ i trong script làm mô tả ngắn cho short"""
    parts, cur = [], None
    for ln in open(f'episodes/{ep}/script.md', encoding='utf-8'):
        ln = ln.strip()
        if ln.startswith('## PHẦN'): cur = []; parts.append(cur); continue
        if cur is not None and ln and not ln.startswith('#'): cur.append(ln)
    if i >= len(parts) or not parts[i]: return ''
    t = re.sub(r'\s+', ' ', ' '.join(parts[i]))
    return (t[:260].rsplit(' ', 1)[0] + '…') if len(t) > 260 else t


def cmd_meta(a):
    eps = a.eps or sorted(e for e in VIDEO_NO if os.path.exists(long_file(e)) and os.path.exists(f'episodes/{e}/script.md'))
    for ep in eps:
        p = f'episodes/{ep}/publish.json'
        if os.path.exists(p) and not a.force:
            print('giữ nguyên (đã có, dùng --force để tạo lại):', p); continue
        jsave(p, build_meta(ep)); print('OK', p)


# ───────────────────────── lịch ─────────────────────────
def cmd_plan(a):
    c = cfg(); tz = c['tz']
    eps = sorted((e for e in VIDEO_NO if os.path.exists(f'episodes/{e}/publish.json') and e not in c.get('skip', [])), key=lambda e: int(e[2:]))
    if a.only: eps = [e for e in eps if e in a.only]
    old = jload(QUEUE, {'items': []}); done = {i['id']: i for i in old['items']}
    items = []
    for ep in eps:
        m = jload(f'episodes/{ep}/publish.json')
        items.append({'id': f'{ep}-long', 'ep': ep, 'kind': 'long', **m['long']})
        for k, s in enumerate(m['shorts'], 1):
            items.append({'id': f'{ep}-s{k:02d}', 'ep': ep, 'kind': 'short', **s})
    start = dt.date.fromisoformat(a.start)
    longs = [i for i in items if i['kind'] == 'long']; shorts = [i for i in items if i['kind'] == 'short']
    day = start; sched = {}; li = si = 0; long_day = {}
    while li < len(longs) or si < len(shorts):
        for _ in range(a.longs_per_day if (day - start).days % a.long_every == 0 else 0):
            if li < len(longs):
                sched[longs[li]['id']] = (day, c['long_time']); long_day[longs[li]['ep']] = day; li += 1
        slots = c['short_times'][:a.shorts_per_day]
        for tm in slots:
            if si < len(shorts) and shorts[si]['ep'] in long_day and long_day[shorts[si]['ep']] < day:
                sched[shorts[si]['id']] = (day, tm); si += 1
        day += dt.timedelta(days=1)
        if (day - start).days > 400: break
    for it in items:
        d, tm = sched.get(it['id'], (None, None))
        prev = done.get(it['id'])
        it['publish_at'] = f'{d.isoformat()}T{tm}:00{tz}' if d else None
        it['platforms'] = prev['platforms'] if prev else {}
        if prev and any(v.get('state') == 'uploaded' for v in it['platforms'].values()):
            it['publish_at'] = prev['publish_at']  # đã gửi lên rồi thì giữ nguyên giờ
    jsave(QUEUE, {'generated': dt.datetime.now().isoformat(timespec='seconds'), 'items': items})
    print(f'OK {QUEUE}: {len(longs)} video dài, {len(shorts)} shorts, từ {start} đến {max(d for d, _ in sched.values())}')


def platforms_for(it):
    return ['youtube', 'facebook']  # TikTok: dùng publish_tiktok.py (Buffer)


def cmd_status(a):
    q = jload(QUEUE)
    if not q: print('chưa có hàng đợi: chạy meta rồi plan'); return
    for it in q['items']:
        st = ' '.join(f"{p[:2].upper()}:{it['platforms'].get(p, {}).get('state', '-')}" for p in platforms_for(it))
        print(f"{it['id']:12s} {it['publish_at']}  {st}  {it['title'][:60]}")


# ───────────────────────── khóa ─────────────────────────
def secrets():
    s = jload(SECRETS)
    if not s: sys.exit(f'Chưa có {SECRETS}: xem docs/PUBLISHING.md')
    return s


def save_secrets(s):
    jsave(SECRETS, s)


def yt_cred():
    """khóa YouTube của kênh SAU ĐỒNG TIỀN (mục 'youtube' trong .secrets/publish.json)"""
    return secrets().get('youtube') or sys.exit('Thiếu mục youtube trong .secrets/publish.json (chạy: auth youtube)')


def check_channel():
    """chặn đăng nhầm kênh: tên kênh của token phải khớp EXPECT"""
    tok = yt_token()
    r = requests.get('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', headers={'Authorization': 'Bearer ' + tok}, timeout=60).json()
    name = r['items'][0]['snippet']['title']
    if EXPECT[CHANNEL].lower() not in name.lower() and name.lower() not in EXPECT[CHANNEL].lower():
        sys.exit(f'SAI KÊNH: token đang trỏ tới "{name}", nhánh/kênh {CHANNEL} cần "{EXPECT[CHANNEL]}". Dừng, không đăng.')
    print('Kênh:', name, f'[{CHANNEL}]')


def yt_token():
    s = yt_cred()
    r = requests.post('https://oauth2.googleapis.com/token', data={
        'client_id': s['client_id'], 'client_secret': s['client_secret'],
        'refresh_token': s['refresh_token'], 'grant_type': 'refresh_token'}, timeout=60)
    r.raise_for_status(); return r.json()['access_token']


def cmd_auth(a):
    if a.platform != 'youtube':
        print('Chỉ YouTube có luồng cấp quyền tự động; Facebook/TikTok: dán token vào .secrets/publish.json theo docs/PUBLISHING.md'); return
    s = secrets(); y = s['youtube']
    print(f'Cấp quyền cho kênh [{CHANNEL}]: trong cửa sổ Google hãy CHỌN ĐÚNG KÊNH "{EXPECT[CHANNEL]}"')
    port = 8765; redirect = f'http://127.0.0.1:{port}/'; got = {}
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); got.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            self.wfile.write('Đã nhận quyền. Có thể đóng tab này.'.encode('utf-8'))
        def log_message(self, *a): pass
    url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
        'client_id': y['client_id'], 'redirect_uri': redirect, 'response_type': 'code', 'access_type': 'offline',
        'prompt': 'consent', 'scope': 'https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/youtube.upload'})
    print('Mở trình duyệt để cấp quyền:\n', url); webbrowser.open(url)
    srv = http.server.HTTPServer(('127.0.0.1', port), H)
    while 'code' not in got and 'error' not in got: srv.handle_request()
    if 'error' in got: sys.exit('Lỗi: ' + got['error'])
    r = requests.post('https://oauth2.googleapis.com/token', data={
        'code': got['code'], 'client_id': y['client_id'], 'client_secret': y['client_secret'],
        'redirect_uri': redirect, 'grant_type': 'authorization_code'}, timeout=60)
    r.raise_for_status(); rt = r.json()['refresh_token']
    y['refresh_token'] = rt
    save_secrets(s)
    print('OK: đã lưu refresh_token vào', SECRETS)


# ───────────────────────── tải lên ─────────────────────────
def to_utc_iso(at):
    return dt.datetime.fromisoformat(at).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


VN = dt.timezone(dt.timedelta(hours=7))
SHORT_HOURS = [(8, 0), (9, 30), (11, 0), (12, 30), (14, 0), (16, 0), (18, 0), (20, 0), (21, 30)]  # phần 1..9 của tập (giờ VN)
LONG_TIME = (19, 0)
FIXED_TIMES = False  # --one-ep: dùng giờ hẹn đã đặt sẵn (mỗi ngày 1 tập) thay vì công khai ngay


def yt_day_time(day, it):
    h, m = LONG_TIME if it['kind'] == 'long' else SHORT_HOURS[(int(it['id'].rsplit('-s', 1)[1]) - 1) % len(SHORT_HOURS)]
    return dt.datetime.combine(day, dt.time(h, m), tzinfo=VN)


def soon_iso(minutes=10, step=15):
    """giờ hiện tại + vài phút, làm tròn lên mốc 15 phút (10:30 -> 10:45) để video công khai ngay"""
    n = dt.datetime.now().astimezone() + dt.timedelta(minutes=minutes)
    n = n.replace(second=0, microsecond=0)
    n += dt.timedelta(minutes=(-n.minute) % step)
    return n.isoformat(timespec='seconds')


def thumb_path(ep, item_id=None):
    """video của kênh là dọc 9:16 -> ưu tiên ảnh bìa dọc (thumbnail_v.jpg), không có thì dùng ảnh 16:9.
    Short (id dạng epNN-sKK) dùng ảnh riêng output/<ep>/shorts_thumbs/shortKK.jpg"""
    if item_id and '-s' in item_id:
        sp = f"output/{ep}/shorts_thumbs/short{int(item_id.rsplit('-s', 1)[1]):02d}.jpg"
        return media.ensure(sp)
    for n in ('thumbnail_v.jpg', 'thumbnail.jpg'):
        if media.exists(f'output/{ep}/{n}'): return media.ensure(f'output/{ep}/{n}')
    return None


def set_thumb(tok, vid, path):
    r = requests.post(f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}', data=open(path, 'rb').read(),
                      headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'image/jpeg'}, timeout=120)
    r.raise_for_status()


def cmd_resched(a):
    """đưa các video YouTube đã tải lên (đang hẹn giờ) về mốc công khai gần nhất"""
    q = jload(QUEUE); tok = yt_token(); at = soon_iso(); y = DEFAULT_CONFIG['youtube']
    for it in q['items']:
        st = it['platforms'].get('youtube', {})
        if st.get('state') != 'uploaded' or (a.ep and it['ep'] != a.ep): continue
        r = requests.put('https://www.googleapis.com/youtube/v3/videos?part=status', headers={'Authorization': 'Bearer ' + tok},
                         json={'id': st['id'], 'status': {'privacyStatus': 'private', 'publishAt': to_utc_iso(at),
                               'selfDeclaredMadeForKids': y['made_for_kids']}}, timeout=60)
        print(it['id'], at, r.status_code, '' if r.ok else r.text[:150])
        if r.ok: it['publish_at'] = at
    jsave(QUEUE, q)


def cmd_fixmeta(a):
    """cập nhật tiêu đề/mô tả/thẻ + khai báo nội dung AI cho video đã tải (giữ nguyên chế độ hiển thị/giờ hẹn hiện tại)"""
    q = jload(QUEUE); tok = yt_token(); H = {'Authorization': 'Bearer ' + tok}; y = DEFAULT_CONFIG['youtube']
    long_urls = {i['ep']: i['platforms']['youtube']['url'] for i in q['items'] if i['kind'] == 'long' and i['platforms'].get('youtube', {}).get('url')}
    for it in q['items']:
        st = it['platforms'].get('youtube', {})
        if st.get('state') != 'uploaded' or (a.ep and it['ep'] != a.ep): continue
        cur = requests.get(f"https://www.googleapis.com/youtube/v3/videos?part=status&id={st['id']}", headers=H, timeout=60).json()['items'][0]['status']
        status = {'privacyStatus': cur['privacyStatus'], 'selfDeclaredMadeForKids': y['made_for_kids'], 'containsSyntheticMedia': y['synthetic_disclosure']}
        if cur.get('publishAt'): status['publishAt'] = cur['publishAt']
        desc = it['description'].replace('{long_url}', long_urls.get(it['ep'], '')).strip()
        body = {'id': st['id'], 'snippet': {'title': it['title'], 'description': desc, 'tags': it.get('tags', []), 'categoryId': y['category_id'],
                'defaultLanguage': y['language'], 'defaultAudioLanguage': y['language']}, 'status': status}
        r = requests.put('https://www.googleapis.com/youtube/v3/videos?part=snippet,status', headers=H, json=body, timeout=60)
        print(it['id'], cur['privacyStatus'], r.status_code, '' if r.ok else r.text[:150])


def cmd_thumbs(a):
    """đặt ảnh bìa cho các video dài đã tải lên YouTube (output/<ep>/thumbnail.jpg, tạo bằng studio/tools/make_thumbs.mjs)"""
    q = jload(QUEUE); tok = yt_token()
    for it in q['items']:
        st = it['platforms'].get('youtube', {})
        th = thumb_path(it['ep'], it['id'])
        if st.get('state') != 'uploaded' or (st.get('thumb') and not a.force) or not th: continue
        if a.ep and it['ep'] != a.ep: continue
        print('ẢNH BÌA', it['id'], st['id'])
        try: set_thumb(tok, st['id'], th); st['thumb'] = True; st.pop('thumb_error', None); print('  OK')
        except Exception as e: st['thumb_error'] = str(e)[:200]; print('  LỖI:', e)
        jsave(QUEUE, q)


QOBJ = {}


def yt_find(tok, title):
    """tìm video cùng tiêu đề đã có trên kênh (tránh tải trùng nếu lần chạy trước bị ngắt giữa chừng)"""
    H = {'Authorization': 'Bearer ' + tok}
    up = requests.get('https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true', headers=H, timeout=60).json()['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    pt = ''
    for _ in range(10):
        r = requests.get(f'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={up}{pt}', headers=H, timeout=60).json()
        for i in r.get('items', []):
            if i['snippet']['title'] == title: return i['snippet']['resourceId']['videoId']
        if 'nextPageToken' not in r: break
        pt = '&pageToken=' + r['nextPageToken']
    return None


def up_youtube(it, c, long_urls):
    tok = yt_token(); y = c['youtube']
    ex = yt_find(tok, it['title'])
    if ex:  # đã có trên kênh -> nhận lại, không tải lần nữa
        print('  (đã có trên kênh, bỏ qua tải lại)'); res = {'id': ex, 'url': f'https://youtu.be/{ex}'}
        it['platforms']['youtube'] = {'state': 'uploaded', **res}; jsave(QUEUE, QOBJ['q']); return res
    if not FIXED_TIMES: it['publish_at'] = soon_iso()  # không chờ lịch cũ: công khai ngay mốc 15 phút gần nhất (--one-ep: giữ giờ đã hẹn)
    desc = it['description'].replace('{long_url}', long_urls.get(it['ep'], '')).strip()
    body = {'snippet': {'title': it['title'], 'description': desc, 'tags': it.get('tags', []),
                        'categoryId': y['category_id'], 'defaultLanguage': y['language'], 'defaultAudioLanguage': y['language']},
            'status': {'privacyStatus': 'private', 'publishAt': to_utc_iso(it['publish_at']),
                       'selfDeclaredMadeForKids': y['made_for_kids'], 'containsSyntheticMedia': y['synthetic_disclosure']}}
    size = os.path.getsize(it['file'])
    r = requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
                      headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json; charset=UTF-8',
                               'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)},
                      data=json.dumps(body, ensure_ascii=False).encode('utf-8'), timeout=120)
    r.raise_for_status(); loc = r.headers['Location']
    with open(it['file'], 'rb') as f:
        r = requests.put(loc, data=f, headers={'Content-Type': 'video/mp4', 'Content-Length': str(size)}, timeout=3600)
    r.raise_for_status(); vid = r.json()['id']
    res = {'id': vid, 'url': f'https://youtu.be/{vid}'}
    it['platforms']['youtube'] = {'state': 'uploaded', **res}; jsave(QUEUE, QOBJ['q'])  # ghi ngay, trước cả ảnh bìa
    th = thumb_path(it['ep'], it['id'])
    if th:
        try: set_thumb(tok, vid, th); res['thumb'] = True
        except Exception as e: res['thumb_error'] = str(e)[:200]  # tài khoản chưa xác minh điện thoại sẽ bị từ chối
    return res


def up_facebook(it, c, long_urls):
    f = secrets().get('facebook') or sys.exit('Thiếu mục facebook trong .secrets/publish.json')
    g = 'https://graph.facebook.com/v21.0'; page, tok = f['page_id'], f['page_token']
    when = int(dt.datetime.fromisoformat(it['publish_at']).timestamp())
    now = time.time()
    if not (now + 11 * 60 <= when <= now + c['facebook_horizon_days'] * 86400):
        raise Skip('Facebook chỉ hẹn giờ được từ 10 phút đến ~30 ngày: chưa tới hạn, chạy lại sau')
    size = os.path.getsize(it['file']); desc = it['description'].replace('{long_url}', long_urls.get(it['ep'], '')).strip()
    if it['kind'] == 'short':  # Reels
        r = requests.post(f'{g}/{page}/video_reels', data={'upload_phase': 'start', 'access_token': tok}, timeout=60); r.raise_for_status()
        j = r.json(); vid, up = j['video_id'], j['upload_url']
        with open(it['file'], 'rb') as fh:
            r = requests.post(up, data=fh, headers={'Authorization': 'OAuth ' + tok, 'offset': '0', 'file_size': str(size)}, timeout=3600)
        r.raise_for_status()
        r = requests.post(f'{g}/{page}/video_reels', data={'upload_phase': 'finish', 'video_id': vid, 'video_state': 'SCHEDULED',
                          'scheduled_publish_time': when, 'description': desc, 'access_token': tok}, timeout=120)
        r.raise_for_status(); return {'id': vid, 'url': f'https://facebook.com/{vid}'}
    # video dài: tải lên theo từng đoạn
    r = requests.post(f'{g}/{page}/videos', data={'upload_phase': 'start', 'file_size': size, 'access_token': tok}, timeout=60); r.raise_for_status()
    j = r.json(); sess, vid = j['upload_session_id'], j['video_id']; start, end = int(j['start_offset']), int(j['end_offset'])
    with open(it['file'], 'rb') as fh:
        while start < size:
            fh.seek(start); chunk = fh.read(end - start)
            r = requests.post(f'{g}/{page}/videos', data={'upload_phase': 'transfer', 'upload_session_id': sess, 'start_offset': start, 'access_token': tok},
                              files={'video_file_chunk': ('chunk', chunk)}, timeout=3600)
            r.raise_for_status(); j = r.json(); start, end = int(j['start_offset']), int(j['end_offset'])
    r = requests.post(f'{g}/{page}/videos', data={'upload_phase': 'finish', 'upload_session_id': sess, 'title': it['title'], 'description': desc,
                      'published': 'false', 'scheduled_publish_time': when, 'access_token': tok}, timeout=120)
    r.raise_for_status(); return {'id': vid, 'url': f'https://facebook.com/{vid}'}


def up_tiktok(it, c, long_urls):
    """Chỉ đẩy vào HỘP NHÁP của TikTok (inbox): bạn mở app, dán caption trong publish/tiktok_captions.md rồi bấm đăng."""
    t = secrets().get('tiktok') or sys.exit('Thiếu mục tiktok trong .secrets/publish.json')
    size = os.path.getsize(it['file'])
    chunk = min(size, 64 * 1024 * 1024); n = (size + chunk - 1) // chunk
    r = requests.post('https://open.tiktokapis.com/v2/post/publish/inbox/video/init/',
                      headers={'Authorization': 'Bearer ' + t['access_token'], 'Content-Type': 'application/json; charset=UTF-8'},
                      json={'source_info': {'source': 'FILE_UPLOAD', 'video_size': size, 'chunk_size': chunk, 'total_chunk_count': n}}, timeout=60)
    r.raise_for_status(); d = r.json()['data']
    with open(it['file'], 'rb') as fh:
        for i in range(n):
            b = fh.read(chunk); lo = i * chunk
            rr = requests.put(d['upload_url'], data=b, headers={'Content-Type': 'video/mp4', 'Content-Length': str(len(b)),
                              'Content-Range': f'bytes {lo}-{lo + len(b) - 1}/{size}'}, timeout=3600)
            rr.raise_for_status()
    return {'id': d['publish_id'], 'url': ''}


class Skip(Exception):
    pass


UPLOADERS = {'youtube': up_youtube, 'facebook': up_facebook, 'tiktok': up_tiktok}


def write_tiktok_captions(q):
    L = ['# Caption TikTok (dán khi đăng từ hộp nháp; giờ gợi ý theo lịch)\n']
    for it in q['items']:
        if it['kind'] == 'short' and it['publish_at']:
            L.append(f"- `{it['id']}` {it['publish_at']}: {it.get('caption', it['title'])}")
    open('publish/tiktok_captions.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def cmd_run(a):
    q = jload(QUEUE) or sys.exit('chưa có hàng đợi: chạy meta rồi plan'); c = cfg()
    plats = [a.platform] if a.platform else ['youtube', 'facebook', 'tiktok']
    QOBJ['q'] = q
    if a.go and 'youtube' in plats: check_channel()
    long_urls = {i['ep']: i['platforms']['youtube']['url'] for i in q['items'] if i['kind'] == 'long' and i['platforms'].get('youtube', {}).get('url')}
    n = 0; global FIXED_TIMES
    order = sorted(q['items'], key=lambda i: i['publish_at'] or '9')
    if getattr(a, 'one_ep', False):
        # MỖI NGÀY ĐÚNG 1 TẬP (đăng dồn dập dễ bị coi là bất thường): lấy tập chưa xong nhỏ nhất, hẹn công khai vào NGÀY KẾ TIẾP, trải đều trong ngày
        pend = [i for i in q['items'] if i['publish_at'] and i['platforms'].get('youtube', {}).get('state') != 'uploaded' and 'youtube' in platforms_for(i)]
        if not pend: order = []
        else:
            ep0 = min((i['ep'] for i in pend), key=lambda e: int(e[2:]))
            now = dt.datetime.now(VN); used = [dt.datetime.fromisoformat(i['publish_at']).astimezone(VN).date() for i in q['items']
                                               if i['platforms'].get('youtube', {}).get('state') == 'uploaded' and i['publish_at']]
            day = max([now.date() + dt.timedelta(days=1)] + [d + dt.timedelta(days=1) for d in used if d > now.date()])
            eps = sorted({i['ep'] for i in pend}, key=lambda e: int(e[2:])); take = {ep0}
            if sum(i['ep'] == ep0 for i in pend) <= 3 and len(eps) > 1: take.add(eps[1])  # tập chỉ còn lẻ vài video: gộp chung ngày với tập kế tiếp
            order = sorted((i for i in pend if i['ep'] in take), key=lambda i: (int(i['ep'][2:]), i['kind'] != 'long', i['id']))  # video dài lên trước (các short dẫn link)
            left = [i for i in order if i['ep'] == ep0] if len(take) > 1 else []  # video lẻ của tập cũ: đăng sáng sớm, không trùng giờ tập mới
            for i in order: i['publish_at'] = (dt.datetime.combine(day, dt.time(7, 15 * left.index(i)), tzinfo=VN) if i in left else yt_day_time(day, i)).isoformat(timespec='seconds')
            FIXED_TIMES = a.go; print(f'--one-ep: {"+".join(sorted(take))} -> công khai ngày {day} (giờ VN), {len(order)} video')
    for it in order:
        if a.ep and it['ep'] != a.ep: continue
        if not it['publish_at']: continue
        for p in platforms_for(it):
            if p not in plats: continue
            st = it['platforms'].get(p, {})
            if st.get('state') == 'uploaded': continue
            if not media.exists(it['file']): print('THIẾU FILE', it['file']); continue
            if a.limit and n >= a.limit: break
            n += 1
            if a.go: media.ensure(it['file'])  # trên GitHub Actions: tải từ Release về trước khi đăng
            mb = (os.path.getsize(it['file']) if os.path.exists(it['file']) else media.manifest().get(it['file'], 0)) / 1e6
            print(f"{'GỬI' if a.go else 'CHẠY THỬ'} {it['id']} -> {p}  hẹn {it['publish_at']}  {mb:.0f} MB  {it['title'][:50]}")
            if not a.go: continue
            try:
                res = UPLOADERS[p](it, c, long_urls); it['platforms'][p] = {'state': 'uploaded', **res, 'at': dt.datetime.now().isoformat(timespec='seconds')}
                if p == 'youtube' and it['kind'] == 'long': long_urls[it['ep']] = res['url']
                print('  OK', res.get('url') or res.get('id'))
            except Skip as e:
                print('  BỎ QUA:', e)
            except Exception as e:  # noqa
                it['platforms'][p] = {'state': 'error', 'error': str(e)[:300]}; print('  LỖI:', e)
            jsave(QUEUE, q)
    write_tiktok_captions(q)
    if not a.go: print('\n(chạy thử: chưa gửi gì. Thêm --go để gửi thật.)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    m = sp.add_parser('meta'); m.add_argument('eps', nargs='*'); m.add_argument('--force', action='store_true'); m.set_defaults(f=cmd_meta)
    p = sp.add_parser('plan'); p.add_argument('--start', required=True); p.add_argument('--longs-per-day', type=int, default=1)
    p.add_argument('--shorts-per-day', type=int, default=4); p.add_argument('--long-every', type=int, default=2, help='cứ N ngày một video dài'); p.add_argument('--only', nargs='*'); p.set_defaults(f=cmd_plan)
    sp.add_parser('status').set_defaults(f=cmd_status)
    rs = sp.add_parser('resched'); rs.add_argument('--ep'); rs.set_defaults(f=cmd_resched)
    fm = sp.add_parser('fixmeta'); fm.add_argument('--ep'); fm.set_defaults(f=cmd_fixmeta)
    th = sp.add_parser('thumbs'); th.add_argument('--ep'); th.add_argument('--force', action='store_true'); th.set_defaults(f=cmd_thumbs)
    au = sp.add_parser('auth'); au.add_argument('platform'); au.set_defaults(f=cmd_auth)
    r = sp.add_parser('run'); r.add_argument('--platform', choices=['youtube', 'facebook', 'tiktok']); r.add_argument('--ep')
    r.add_argument('--limit', type=int); r.add_argument('--go', action='store_true')
    r.add_argument('--one-ep', action='store_true', help='chỉ đăng 1 tập (tập chưa xong nhỏ nhất), hẹn công khai ngày kế tiếp'); r.set_defaults(f=cmd_run)
    a = ap.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
