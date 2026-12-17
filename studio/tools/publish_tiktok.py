"""Đăng SHORTS kênh SAU ĐỒNG TIỀN lên TikTok qua Buffer (nhánh master; tham khảo bản nhánh histories).
Luồng: short -> GitHub Release (repo public, link trực tiếp) -> Buffer createPost (kênh TikTok) -> TikTok tự đăng đúng giờ.
Chạy từ gốc repo:
  python -X utf8 studio/tools/publish_tiktok.py channels                       # liệt kê kênh Buffer (để chọn channel_name)
  python -X utf8 studio/tools/publish_tiktok.py status
  python -X utf8 studio/tools/publish_tiktok.py run [--ep ep04] [--limit 10] [--every 15]   # CHẠY THỬ
  python -X utf8 studio/tools/publish_tiktok.py run --go ...                                # gửi thật
  python -X utf8 studio/tools/publish_tiktok.py fix --go                                    # đặt lại giờ cho bài đã xếp lịch
Khóa (git bỏ qua): .secrets/buffer.json {"token", "channel_name"}, .secrets/github.json {"token"} (quyền repo).
Nguồn: publish/queue.json (các mục kind=short: file, caption). Caption đã có hashtag.
Gói Buffer free: tối đa 10 bài chờ mỗi kênh -> --limit 10. Ảnh bìa: chèn output/<ep>/shorts_thumbs/shortKK.jpg làm 0,2 s đầu.
Quy tắc: chỉ --go khi người dùng yêu cầu. Trạng thái: publish/tiktok_state.json (khóa = id short, vd ep04-s01).
"""
import argparse, datetime as dt, json, os, sys, time
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import media  # kho video trên GitHub Release (chạy được trên GitHub Actions không có thư mục output/)

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
STATE = 'publish/tiktok_state.json'
SERVICE = 'tiktok'  # hoặc 'facebook' (--platform facebook): cùng luồng, đăng dạng reel, trạng thái publish/facebook_state.json
REPO = 'LeThanhToan8422/VIDEOS'
TAG = 'tiktok-media-sdt'
BUF = 'https://api.buffer.com'


def state_path(plat):
    return f'publish/{plat}_state.json'


def jload(p, d=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d


def jsave(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def secret(name):
    return (jload(f'.secrets/{name}.json') or sys.exit(f'Chưa có .secrets/{name}.json'))['token']


def shorts():
    """danh sách short theo thứ tự hàng đợi; chỉ lấy short có file và caption"""
    q = (jload('publish/queue.json') or sys.exit('chưa có publish/queue.json'))['items']
    out = [i for i in q if i['kind'] == 'short' and media.exists(i['file']) and i.get('caption')]
    if SERVICE in ('instagram', 'facebook'):  # ep02/ep03 đã đăng YouTube nên không nằm trong queue.json; Instagram đăng từ ep02
        extra = []
        for ep in ('ep02', 'ep03'):
            for k, sh in enumerate((jload(f'episodes/{ep}/publish.json') or {}).get('shorts', []), 1):
                extra.append({'id': f'{ep}-s{k:02d}', 'ep': ep, 'kind': 'short', 'file': sh['file'], 'title': sh['title'],
                              'description': sh['description'], 'caption': sh['caption']})
        out = [i for i in extra if media.exists(i['file'])] + out
    xl = []
    if SERVICE == 'facebook':  # video đầy đủ ep02/ep03 (không nằm trong queue.json)
        for ep in ('ep02', 'ep03'):
            lg = (jload(f'episodes/{ep}/publish.json') or {}).get('long')
            if lg: xl.append({'id': f'{ep}-long', 'ep': ep, 'kind': 'long', 'file': lg['file'], 'title': lg['title'], 'description': lg['description'], 'tags': lg.get('tags', [])})
    for l in (xl + q if SERVICE == 'facebook' else []):  # TikTok/Instagram chỉ nhận short (video dài > 10' bị Buffer từ chối)
        # mỗi tập: 9 short rồi video hoàn chỉnh = 10 bài (đủ 1 lô Buffer free), xong tập này mới sang tập khác
        if l['kind'] == 'long' and media.exists(l['file']):
            n = max([k for k, i in enumerate(out) if i['ep'] == l['ep']] or [-1])
            if n >= 0: out.insert(n + 1, l)
    return out


def thumb_of(it):
    if it['kind'] == 'long':
        p = f"output/{it['ep']}/thumbnail_v.jpg"; return p if media.exists(p) else None
    p = f"output/{it['ep']}/shorts_thumbs/short{int(it['id'].rsplit('-s', 1)[1]):02d}.jpg"
    return p if media.exists(p) else None


def gql(query, variables=None):
    r = requests.post(BUF, json={'query': query, 'variables': variables or {}},
                      headers={'Authorization': 'Bearer ' + secret('buffer')}, timeout=60)
    r.raise_for_status(); d = r.json()
    if d.get('errors'): raise RuntimeError(json.dumps(d['errors'], ensure_ascii=False)[:400])
    return d['data']


_CH = {}


def channel():
    if SERVICE in _CH: return _CH[SERVICE]  # Buffer API chỉ 600 request/24 giờ -> không hỏi lại mỗi lần
    _CH[SERVICE] = _channel(); return _CH[SERVICE]


def _channel():
    org = gql('{ account { organizations { id } } }')['account']['organizations'][0]['id']
    tt = [c for c in gql('query($o:OrganizationId!){ channels(input:{organizationId:$o}){ id name service } }', {'o': org})['channels']
          if c['service'] == SERVICE]
    want = (jload('.secrets/buffer.json') or {}).get({'tiktok': 'channel_name'}.get(SERVICE, SERVICE + '_channel_name'), '').lower()
    if not want: sys.exit(f'Thiếu tên kênh {SERVICE} trong .secrets/buffer.json. Kênh có: ' + ', '.join(c['name'] for c in tt))
    for c in tt:
        if c['name'].lower() == want: return org, c['id']
    sys.exit(f'SAI KÊNH: cần {want}, Buffer có: ' + ', '.join(c['name'] for c in tt))


def gh(method, url, **kw):
    h = {'Authorization': 'Bearer ' + secret('github'), 'Accept': 'application/vnd.github+json'}
    h.update(kw.pop('headers', {}))
    return requests.request(method, url, headers=h, timeout=kw.pop('timeout', 120), **kw)


def release_id():
    r = gh('GET', f'https://api.github.com/repos/{REPO}/releases/tags/{TAG}')
    if r.status_code == 200: return r.json()['id'], r.json()['upload_url'].split('{')[0]
    r = gh('POST', f'https://api.github.com/repos/{REPO}/releases', json={
        'tag_name': TAG, 'name': 'TikTok media', 'body': 'Video công khai để Buffer tải về đăng TikTok.', 'prerelease': True})
    r.raise_for_status(); return r.json()['id'], r.json()['upload_url'].split('{')[0]


def bake(it):
    """bản riêng cho TikTok: chèn ảnh bìa làm 0,2 s đầu (API không nhận ảnh bìa tùy chỉnh)"""
    import subprocess
    path = media.ensure(it['file']) or sys.exit('thiếu file ' + it['file']); th = thumb_of(it); out = f"build/tiktok_video/{it['id']}.mp4"
    if not th: return path
    th = media.ensure(th) or sys.exit('thiếu ảnh bìa ' + th)
    if os.path.exists(out) and os.path.getmtime(out) >= max(os.path.getmtime(path), os.path.getmtime(th)): return out
    os.makedirs('build/tiktok_video', exist_ok=True)
    w, h = (int(x) for x in subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                                      '-of', 'csv=p=0', path], text=True, stdin=subprocess.DEVNULL, timeout=120).strip().split(',')[:2])
    tmp = out + '.part.mp4'; cover = out + '.cover.mp4'
    run = lambda cmd, t: subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL, timeout=t)  # từng treo vô hạn trên runner Linux -> luôn có timeout
    try:
        # 1) đoạn bìa 0,2 s: giới hạn thời gian ở ĐẦU RA (-t sau -i), nguồn ảnh lặp vô hạn nên giới hạn ở đầu vào từng làm ffmpeg Linux treo
        run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-loop', '1', '-framerate', '30', '-i', th, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono',
             '-vf', f'scale={w}:{h},format=yuv420p,setsar=1', '-t', '0.2', '-shortest', '-r', '30', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
             '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '1', cover], 300)
        # 2) ghép bìa + video
        run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-i', cover, '-i', path,
             '-filter_complex', '[1:v]format=yuv420p,setsar=1[b];[0:v][0:a][b][1:a]concat=n=2:v=1:a=1[v][au]',  # KHÔNG thêm setpts/fps: từng làm mất vài giây cuối
             '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-r', '30',
             '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmp], 900)
    except BaseException:  # đầy ổ đĩa/ngắt/quá giờ: không để lại file dở dang (lần sau sẽ bị dùng lại như file tốt)
        if os.path.exists(tmp): os.remove(tmp)
        raise
    finally:
        if os.path.exists(cover): os.remove(cover)
    os.replace(tmp, out)
    return out


def upload_media(it):
    rid, up = release_id()
    path = bake(it); name = f"{it['id']}_{'ig' if SERVICE == 'instagram' else 'tt'}.mp4"  # tên riêng: Buffer cache ảnh xem trước theo URL
    pg = 1
    while True:  # GitHub trả 100 file/trang; file cùng tên đã có nhưng sai kích thước (tải dở) thì xóa tải lại
        page = gh('GET', f'https://api.github.com/repos/{REPO}/releases/{rid}/assets?per_page=100&page={pg}').json()
        if not page: break
        for a in page:
            if a['name'] == name:
                if a['size'] == os.path.getsize(path): return a['browser_download_url']
                gh('DELETE', f"https://api.github.com/repos/{REPO}/releases/assets/{a['id']}")
        pg += 1
    with open(path, 'rb') as f:
        r = gh('POST', f'{up}?name={name}', data=f, headers={'Content-Type': 'video/mp4'}, timeout=900)
    r.raise_for_status(); return r.json()['browser_download_url']


def video_asset(url):
    return [{'video': {'url': url, 'metadata': {'thumbnailOffset': 100}}}]  # khung ở 0,1 s = ảnh bìa đã chèn


def caption(it):
    """kiểu caption như bên histories: tiêu đề / 1-2 câu giới thiệu / hashtag + #fyp"""
    import re
    if it['kind'] == 'long':
        ep = int(it['ep'][2:]); bullets = [l for l in it['description'].split('\n') if l.startswith('🔹')]
        title = re.sub(r'([?.!] )(\w)', lambda m: m.group(1) + m.group(2).upper(), it['title'].strip().capitalize()) if it['title'].isupper() else it['title']
        tags = [w for w in it['description'].split() if w.startswith('#')] + ['#fyp', '#TikTokHocTap']
        body = (f"{title} (Tập {ep} đầy đủ)\n\nTrong tập này, SAU ĐỒNG TIỀN sẽ cùng bạn đi qua:\n" + '\n'.join(bullets) +
                "\n\nNội dung giáo dục, không phải lời khuyên đầu tư. Giọng đọc AI.\n\n" + ' '.join(dict.fromkeys(tags)))
        return body, title[:90]
    c = it['caption'].strip(); head, _, tags = c.partition(' #'); tags = ('#' + tags).split() if tags else []
    d = it.get('description', '').split('\n\n')
    m = re.match(r'\*\*\[(Tập \d+) – Phần (\d+/\d+)\]', d[0]) if d else None
    intro = d[1].replace('Đây là phần', 'Phần').strip() if len(d) > 1 else ''
    intro = intro.split('\n')[0].strip()
    tag = f' ({m.group(1)} – phần {m.group(2)})' if m else ''
    for t in ('#fyp', '#TikTokHocTap'):
        if t not in tags: tags.append(t)
    body = f"{head}{tag}\n\n{intro}\nXem đủ các phần trên kênh SAU ĐỒNG TIỀN.\nNội dung giáo dục, không phải lời khuyên đầu tư. Giọng đọc AI.\n\n{' '.join(tags)}"
    return body, head[:90]


def slots(start, per_day, n, every=0):
    """per_day mốc/ngày: 12:00 và 20:00 (giờ VN) nếu 2, 19:00 nếu 1"""
    if every:  # cách nhau every phút, bắt đầu từ mốc 15 phút gần nhất kể từ start
        t = dt.datetime.fromisoformat(start).replace(second=0, microsecond=0)
        t += dt.timedelta(minutes=(-t.minute) % 15)
        return [t + dt.timedelta(minutes=every * i) for i in range(n)]
    hours = {1: [19], 2: [12, 20], 3: [8, 13, 20]}.get(per_day, [19])
    t0 = dt.datetime.fromisoformat(start)
    day, i, out = t0.replace(hour=0, minute=0, second=0, microsecond=0), 0, []
    while len(out) < n:
        for h in hours:
            s = day.replace(hour=h)
            if s >= t0 and len(out) < n: out.append(s)
        day += dt.timedelta(days=1)
    return out


VN = dt.timezone(dt.timedelta(hours=7))  # mọi mốc giờ tính theo giờ Việt Nam (runner GitHub chạy giờ UTC)
SHORT_HOURS = [(8, 0), (9, 30), (11, 0), (12, 30), (14, 0), (16, 0), (18, 0), (20, 0), (21, 30)]  # phần 1..9 của tập
LONG_TIME = (19, 0)  # video đầy đủ (Facebook)


def cal_time(day, it):
    """MỖI NGÀY ĐÚNG 1 TẬP (đăng dồn dập dễ bị mạng xã hội coi là tài khoản bất thường): các phần trải đều trong ngày"""
    if it['kind'] == 'long': h, m = LONG_TIME
    else: h, m = SHORT_HOURS[(int(it['id'].rsplit('-s', 1)[1]) - 1) % len(SHORT_HOURS)]
    return dt.datetime.combine(day, dt.time(h, m), tzinfo=VN)


def vn_date(x):
    return (parse_t(x) if isinstance(x, str) else x).astimezone(VN).date()


def ep_days(st):
    """tập -> ngày (giờ VN) của các bài đã xếp lịch; ngày muộn nhất = ngày của tập mới nhất"""
    out = {}
    for k, v in st.items():
        if v.get('state') == 'queued' and v.get('dueAt'): out[k.split('-')[0]] = max(out.get(k.split('-')[0], dt.date.min), vn_date(v['dueAt']))
    return out


def next_free_day(st):
    now = dt.datetime.now(VN); last = max(ep_days(st).values(), default=dt.date.min)
    base = now.date() if now.hour < (21 if SERVICE == 'facebook' else 7) else now.date() + dt.timedelta(days=1)  # Facebook: tập mới được đăng ngay trong ngày
    return max(last + dt.timedelta(days=1), base)


def plan_due(todo, st):
    """giờ hẹn cho các bài sắp đẩy: tập đang dở giữ ngày cũ, tập mới lấy ngày kế tiếp (mỗi ngày 1 tập)"""
    days = ep_days(st); nxt = next_free_day(st); out = []; floor = dt.datetime.now(VN) + dt.timedelta(minutes=10)
    prev = {}
    for it in todo:
        if it['ep'] not in days: days[it['ep']] = nxt; nxt += dt.timedelta(days=1)
        t = max(cal_time(days[it['ep']], it), floor)
        if it['ep'] in prev and t <= prev[it['ep']]: t = prev[it['ep']] + dt.timedelta(minutes=15)  # phần đã quá giờ: nối nhau cách 15', không dồn một phút
        prev[it['ep']] = t; out.append(t)
    return out


MUT = '''mutation($i: CreatePostInput!){ createPost(input:$i){ __typename
  ... on PostActionSuccess { post { id status dueAt } }
  ... on MutationError { message } } }'''


def cmd_channels(a):
    org = gql('{ account { organizations { id } } }')['account']['organizations'][0]['id']
    for c in gql('query($o:OrganizationId!){ channels(input:{organizationId:$o}){ id name service } }', {'o': org})['channels']:
        print(c['service'], c['name'], c['id'])


def cmd_status(a):
    st = jload(STATE, {})
    for it in shorts():
        ep = it['id']; s = st.get(ep, {})
        print(f"{ep:10} {s.get('state', '-'):9} {str(s.get('dueAt', ''))[:16]:16} {s.get('post', '')}")


def cmd_run(a):
    st = jload(STATE, {})
    allp = [i for i in shorts() if st.get(i['id'], {}).get('state') != 'queued']
    ep0 = a.ep or (allp[0]['ep'] if allp else None)  # chỉ 1 tập mỗi lần (watch: lấp slot trống theo thứ tự, qua tập kế nếu cần)
    todo = [i for i in allp if i['ep'] == ep0 or (getattr(a, 'fill', False) and not a.ep)]
    if a.limit: todo = todo[:a.limit]
    org = ch = None
    if a.go: org, ch = channel(); print('Kênh OK:', SERVICE)
    when = plan_due(todo, st)  # lịch theo ngày của tập (bỏ qua --start/--every)
    for it, due in zip(todo, when):
        ep = it['id']; text, title = caption(it); f = media.ensure(it['file']) or it['file']
        print(f"{'GỬI' if a.go else 'CHẠY THỬ'} {ep}  hẹn {due.isoformat(timespec='minutes')}  {os.path.getsize(f) / 1e6:.0f} MB  {title[:55]}")
        if not a.go: continue
        try:
            url = upload_media(it); thumb = bool(thumb_of(it))
            v = {'channelId': ch, 'text': text, 'assets': video_asset(url), 'mode': 'customScheduled',
                 'dueAt': due.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'), 'schedulingType': 'automatic',
                 'needsApproval': False, 'aiAssisted': False,
                 'metadata': ({'tiktok': {'title': title, 'isAiGenerated': True}} if SERVICE == 'tiktok' else
                          {'instagram': {'type': 'reel', 'shouldShareToFeed': True}} if SERVICE == 'instagram' else
                          {'facebook': {'type': 'post' if it['kind'] == 'long' else 'reel'}})}
            r = gql(MUT, {'i': v})['createPost']
            if r['__typename'] != 'PostActionSuccess': raise RuntimeError(r.get('message'))
            st[ep] = {'state': 'queued', 'post': r['post']['id'], 'dueAt': r['post']['dueAt'], 'media': url, 'thumb': thumb}
            print('  OK', r['post']['id'])
        except Exception as e:  # noqa
            st[ep] = {'state': 'error', 'error': str(e)[:300]}; print('  LỖI:', e)
        jsave(STATE, st); time.sleep(1)
    if not a.go: print('\n(chạy thử: chưa gửi gì. Thêm --go để gửi thật.)')


EDIT = '''mutation($i: EditPostInput!){ editPost(input:$i){ __typename
  ... on PostActionSuccess { post { id status dueAt } }
  ... on MutationError { message } } }'''


def cmd_fix(a):
    """đặt lại giờ (mốc gần nhất từ bây giờ) + ảnh bìa cho các bài đã xếp lịch, chưa đăng"""
    st = jload(STATE, {})
    its = [i for i in shorts() if st.get(i['id'], {}).get('state') == 'queued' and (not a.ep or i['ep'] == a.ep)]
    when = slots(a.start, a.per_day, len(its), a.every)
    for it, due in zip(its, when):
        ep = it['id']; s = st[ep]; url = upload_media(it); thumb = bool(thumb_of(it))
        print(f"{'SỬA' if a.go else 'CHẠY THỬ'} {ep}  {str(s.get('dueAt'))[:16]} -> {due.isoformat(timespec='minutes')}  ảnh bìa: {'có' if thumb else 'KHÔNG'}")
        if not a.go: continue
        v = {'id': s['post'], 'assets': video_asset(url), 'mode': 'customScheduled',
             'dueAt': due.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')}
        try:
            r = gql(EDIT, {'i': v})['editPost']
            if r['__typename'] != 'PostActionSuccess': raise RuntimeError(r.get('message'))
            s.update({'dueAt': r['post']['dueAt'], 'thumb': thumb, 'media': url}); print('  OK')
        except Exception as e:  # noqa
            print('  LỖI:', e)
        jsave(STATE, st); time.sleep(1)


DEFER_FLAG = 'publish/buffer_defer.json'  # kênh cần dời bài hôm nay sang ngày mai sau khi hết hạn mức (watch --once)
RETRY_429 = 90  # phút chờ giữa các lần thử lại khi Buffer báo hết hạn mức
TT_DAILY = 15  # TikTok chặn 15 video/ngày/kênh, đếm theo 24 giờ trượt (lúc đăng: vượt thì bài báo lỗi) và theo ngày giờ VN (lúc xếp lịch: Buffer từ chối)


def channel_posts(statuses):
    org, ch = channel()
    d = gql('query($i:PostsInput!){ posts(first:100,input:$i){ edges{ node{ id dueAt error{ message } } } } }',
            {'i': {'organizationId': org, 'filter': {'status': statuses, 'channelIds': [ch]}}})
    return [e['node'] for e in d['posts']['edges']]


def parse_t(x):
    return dt.datetime.fromisoformat(x.replace('Z', '+00:00'))


def reconcile():
    """bài bị Buffer báo lỗi (vd vượt giới hạn ngày) -> xóa khỏi Buffer + bỏ trạng thái queued để đẩy lại sau"""
    st = jload(STATE, {}); errs = channel_posts(['error']); bad = {p['id'] for p in errs}
    for p in errs: print('  LỖI Buffer:', (p.get('error') or {}).get('message'), '| due', p['dueAt'], flush=True)
    for k, v in list(st.items()):
        if v.get('post') in bad:
            gql('mutation($i:DeletePostInput!){ deletePost(input:$i){ __typename } }', {'i': {'id': v['post']}})
            del st[k]; print('  dọn bài lỗi', k, flush=True)
    jsave(STATE, st)


def tt_slots(start, n, skip_ids=()):
    """TikTok: n mốc 15' gần nhất từ start, mỗi ngày UTC <= 15 bài (tính cả bài đã đăng/đang chờ, trừ skip_ids)"""
    ex = [parse_t(p['dueAt']).astimezone(dt.timezone.utc) for p in channel_posts(['scheduled', 'sending', 'sent']) if p['id'] not in skip_ids]
    t0 = dt.datetime.fromisoformat(start).replace(second=0, microsecond=0)
    t0 += dt.timedelta(minutes=(-t0.minute) % 15)
    out, d1 = [], dt.timedelta(hours=24)
    while len(out) < n:
        c = t0.astimezone(dt.timezone.utc); allp = ex + out; loc = lambda x: x.astimezone().date()
        # đã thấy: lúc xếp lịch Buffer đếm theo ngày giờ VN; lúc đăng TikTok đếm theo 24 giờ trượt (15 bài đã đăng -> các bài sau báo lỗi "daily posting limit")
        if (sum(loc(x) == loc(c) for x in allp) < TT_DAILY and sum(c - d1 < x <= c for x in allp) < TT_DAILY
                and sum(c <= x < c + d1 for x in allp) < TT_DAILY): out.append(c)
        t0 += dt.timedelta(minutes=15)
    return [x.astimezone() for x in out]


def cmd_resched(a):
    """xếp lại TOÀN BỘ bài đang chờ theo lịch mỗi ngày 1 tập, bắt đầu từ --start-day (mặc định: ngày mai, giờ VN)"""
    st = jload(STATE, {}); by_post = {v['post']: k for k, v in st.items() if v.get('state') == 'queued' and v.get('post')}
    order = {it['id']: n for n, it in enumerate(shorts())}; items = {it['id']: it for it in shorts()}
    posts = [p for p in channel_posts(['scheduled']) if p['id'] in by_post and by_post[p['id']] in order]
    posts.sort(key=lambda p: order[by_post[p['id']]])
    day = dt.date.fromisoformat(a.start_day) if a.start_day else dt.datetime.now(VN).date() + dt.timedelta(days=1)
    cur = None
    for p in posts:
        k = by_post[p['id']]; it = items[k]
        if cur is not None and it['ep'] != cur: day += dt.timedelta(days=1)
        cur = it['ep']; due = cal_time(day, it)
        print(SERVICE, k, p['dueAt'][:16], '->', due.isoformat(timespec='minutes'), flush=True)
        if not a.go: continue
        r = gql(EDIT, {'i': {'id': p['id'], 'mode': 'customScheduled', 'dueAt': due.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')}})['editPost']
        if r['__typename'] == 'PostActionSuccess': st[k]['dueAt'] = r['post']['dueAt']
        else: print('  LỖI:', r.get('message'))
        jsave(STATE, st); time.sleep(1)
    if not a.go: print('(chạy thử: thêm --go để xếp lại thật)')


def cmd_defer(a):
    """hết hạn mức/hỏng hôm nay: nếu còn bài hẹn trong hôm nay (giờ VN) thì dời cả lịch xuống 1 ngày (vẫn mỗi ngày 1 tập)"""
    import types
    today = dt.datetime.now(VN).date()
    if not any(vn_date(p['dueAt']) <= today for p in channel_posts(['scheduled'])):
        print(SERVICE, 'không có bài nào hẹn trong hôm nay'); return
    cmd_resched(types.SimpleNamespace(go=a.go, start_day=(today + dt.timedelta(days=1)).isoformat()))


def buffer_state():
    """(số bài đang chờ, giờ hẹn muộn nhất) của kênh hiện tại trên Buffer"""
    org, ch = channel()
    d = gql('query($i:PostsInput!){ posts(first:100,input:$i){ edges{ node{ id dueAt } } } }',
            {'i': {'organizationId': org, 'filter': {'status': ['scheduled', 'sending'], 'channelIds': [ch]}}})
    due = [e['node']['dueAt'] for e in d['posts']['edges']]
    return len(due), max(due) if due else None


def cmd_watch(a):
    """theo dõi Buffer: kênh nào còn slot trống (<10 bài chờ) thì đẩy tiếp video kế tiếp, nối liền sau bài cuối"""
    global SERVICE, STATE
    import types
    print('Chạy 1 vòng rồi thoát (GitHub Actions).' if a.once else f'Theo dõi Buffer mỗi {a.interval} phút. Ctrl+C để dừng.', flush=True)
    need_defer = set(jload(DEFER_FLAG, []))  # --once: nhớ giữa các lần chạy (file được commit lại)
    while True:
        for plat in a.platforms:
            SERVICE = plat; STATE = state_path(plat)
            try:
                reconcile(); n, last = buffer_state(); free = 10 - n
                st = jload(STATE, {}); pend = [i for i in shorts() if st.get(i['id'], {}).get('state') != 'queued']
                if free <= 0 or not pend:
                    print(dt.datetime.now().strftime('%H:%M'), plat, f'chờ {n}/10', '' if pend else '(hết video)', flush=True); continue
                start = dt.datetime.now().astimezone() + dt.timedelta(minutes=10)
                if last: start = max(start, dt.datetime.fromisoformat(last.replace('Z', '+00:00')).astimezone() + dt.timedelta(minutes=15))
                print(dt.datetime.now().strftime('%H:%M'), plat, f'trống {free} slot -> đẩy', flush=True)
                cmd_run(types.SimpleNamespace(go=True, ep=None, limit=free, fill=True, every=15, per_day=2,
                                              start=start.isoformat(timespec='minutes')))
            except Exception as e:  # noqa
                print(dt.datetime.now().strftime('%H:%M'), plat, 'LỖI watch:', str(e)[:200], flush=True)
                if '429' in str(e):  # hết hạn mức API 24 giờ: không gõ thêm (mỗi lần gõ cũng bị tính), chờ rồi thử lại cả vòng
                    print('Hết hạn mức Buffer API (600 request/24 giờ). Chờ', RETRY_429, 'phút rồi thử lại; sau khi hồi sẽ dời bài kẹt hôm nay sang ngày mai.', flush=True)
                    need_defer = set(a.platforms); limited = True; break
        else: limited = False
        if limited:
            if a.once: jsave(DEFER_FLAG, sorted(need_defer)); return
            time.sleep(RETRY_429 * 60); continue
        for plat in sorted(need_defer):  # vừa hồi sau 429: dời các bài còn hẹn trong hôm nay sang ngày mai
            SERVICE = plat; STATE = state_path(plat)
            try: cmd_defer(types.SimpleNamespace(go=True)); need_defer.discard(plat)
            except Exception as e:  # noqa
                print(plat, 'LỖI defer:', str(e)[:200], flush=True)
                if '429' in str(e): break
        if a.once: jsave(DEFER_FLAG, sorted(need_defer)); return
        time.sleep(a.interval * 60)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(required=True)
    sp.add_parser('status').set_defaults(f=cmd_status)
    sp.add_parser('channels').set_defaults(f=cmd_channels)
    r = sp.add_parser('run'); r.add_argument('--ep'); r.add_argument('--limit', type=int, default=10)
    r.add_argument('--start', default=(dt.datetime.now().astimezone() + dt.timedelta(minutes=10)).isoformat(timespec='minutes'))
    r.add_argument('--per-day', type=int, default=2); r.add_argument('--every', type=int, default=15, help='đăng liên tiếp cách nhau N phút (bỏ qua --per-day)'); r.add_argument('--go', action='store_true'); r.set_defaults(f=cmd_run)
    w = sp.add_parser('watch'); w.add_argument('--interval', type=int, default=30); w.add_argument('--once', action='store_true', help='chạy 1 vòng rồi thoát (cho GitHub Actions)'); w.add_argument('--platforms', nargs='+', default=['tiktok', 'facebook']); w.set_defaults(f=cmd_watch)
    r2 = sp.add_parser('resched'); r2.add_argument('--go', action='store_true'); r2.add_argument('--start-day', help='YYYY-MM-DD (giờ VN) ngày của tập đầu tiên; mặc định ngày mai'); r2.set_defaults(f=cmd_resched)
    d = sp.add_parser('defer'); d.add_argument('--go', action='store_true'); d.set_defaults(f=cmd_defer)
    x = sp.add_parser('fix'); x.add_argument('--ep'); x.add_argument('--per-day', type=int, default=2); x.add_argument('--every', type=int, default=15); x.add_argument('--go', action='store_true')
    x.add_argument('--start', default=(dt.datetime.now().astimezone() + dt.timedelta(minutes=10)).isoformat(timespec='minutes')); x.set_defaults(f=cmd_fix)
    for q in (p, *sp.choices.values()): q.add_argument('--platform', choices=['tiktok', 'facebook', 'instagram'], default='tiktok')
    a = p.parse_args()
    global SERVICE, STATE
    SERVICE = a.platform
    STATE = state_path(SERVICE)
    a.f(a)


if __name__ == '__main__':
    main()
