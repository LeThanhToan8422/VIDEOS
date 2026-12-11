"""Đăng video kênh MỘT PHÚT SỬ VIỆT lên TikTok qua Buffer (nhánh histories).
Luồng: video -> GitHub Release (repo public, link trực tiếp) -> Buffer createPost (kênh TikTok) -> TikTok.
Chạy từ gốc repo:
  python -X utf8 studio/tools/publish_tiktok.py status
  python -X utf8 studio/tools/publish_tiktok.py run [--ep ep06_hbt40] [--limit 10] [--per-day 2]   # --start mặc định = bây giờ+10 phút, tự lấy mốc 12:00/20:00 gần nhất   # CHẠY THỬ
  python -X utf8 studio/tools/publish_tiktok.py run --go ...                                                                        # gửi thật
Khóa (git bỏ qua): .secrets/buffer.json {"token"}, .secrets/github.json {"token"} (quyền repo).
Caption lấy từ build/tiktok/<ep>.txt (dòng đầu = tiêu đề). Gói Buffer free: tối đa 10 bài đang chờ mỗi kênh -> --limit 10.
Ảnh bìa: TikTok không nhận ảnh bìa riêng -> chèn thumbnail_v.jpg làm 0,2 s đầu video (bản build/tiktok_video/) + thumbnailOffset. Lệnh fix: đặt lại giờ+ảnh bìa cho bài đã xếp lịch.
Quy tắc: chỉ --go khi người dùng yêu cầu. Trạng thái: publish/tiktok_state.json.
"""
import argparse, datetime as dt, json, os, sys, time
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
STATE = 'publish/tiktok_state.json'
REPO = 'LeThanhToan8422/VIDEOS'
TAG = 'tiktok-media'
BUF = 'https://api.buffer.com'
EXPECT = 'motphutsuvietnam'


def jload(p, d=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d


def jsave(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def secret(name):
    return (jload(f'.secrets/{name}.json') or sys.exit(f'Chưa có .secrets/{name}.json'))['token']


def video_file(ep):
    d = f'output/{ep}'
    f = sorted(x for x in os.listdir(d) if x.endswith('.mp4')) if os.path.isdir(d) else []
    return f'{d}/{f[0]}' if f else None


def episodes():
    out = []
    for f in sorted(os.listdir('build/tiktok')) if os.path.isdir('build/tiktok') else []:
        ep = f[:-4]
        if f.endswith('.txt') and video_file(ep): out.append(ep)
    return out


def gql(query, variables=None):
    r = requests.post(BUF, json={'query': query, 'variables': variables or {}},
                      headers={'Authorization': 'Bearer ' + secret('buffer')}, timeout=60)
    r.raise_for_status(); d = r.json()
    if d.get('errors'): raise RuntimeError(json.dumps(d['errors'], ensure_ascii=False)[:400])
    return d['data']


def channel():
    org = gql('{ account { organizations { id } } }')['account']['organizations'][0]['id']
    for c in gql('query($o:OrganizationId!){ channels(input:{organizationId:$o}){ id name service } }', {'o': org})['channels']:
        if c['service'] == 'tiktok':
            if c['name'].lower() != EXPECT: sys.exit(f'SAI KÊNH TikTok: {c["name"]}, cần {EXPECT}')
            return org, c['id']
    sys.exit('Buffer chưa nối kênh TikTok')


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


def bake(ep, path):
    """bản riêng cho TikTok: chèn ảnh bìa (thumbnail_v.jpg) làm 0,2 s đầu để làm khung hình bìa (API không nhận ảnh bìa tùy chỉnh)"""
    import subprocess
    th = f'output/{ep}/thumbnail_v.jpg'; out = f'build/tiktok_video/{ep}.mp4'
    if os.path.exists(out) and os.path.getmtime(out) >= max(os.path.getmtime(path), os.path.getmtime(th) if os.path.exists(th) else 0): return out
    if not os.path.exists(th): return path
    os.makedirs('build/tiktok_video', exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', th, '-i', path,
                    '-f', 'lavfi', '-t', '0.2', '-i', 'anullsrc=r=48000:cl=mono',
                    '-filter_complex', '[0:v]format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][2:a][b][1:a]concat=n=2:v=1:a=1[v][au]',
                    '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-r', '30',
                    '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    return out


def upload_media(ep, path):
    rid, up = release_id()
    path = bake(ep, path); name = f'{ep}_tt.mp4'
    for a in gh('GET', f'https://api.github.com/repos/{REPO}/releases/{rid}/assets?per_page=100').json():
        if a['name'] == name: return a['browser_download_url']
    with open(path, 'rb') as f:
        r = gh('POST', f'{up}?name={name}', data=f, headers={'Content-Type': 'video/mp4'}, timeout=900)
    r.raise_for_status(); return r.json()['browser_download_url']


def video_asset(url):
    return [{'video': {'url': url, 'metadata': {'thumbnailOffset': 100}}}]  # khung ở 0,1 s = ảnh bìa đã chèn


def caption(ep):
    t = open(f'build/tiktok/{ep}.txt', encoding='utf-8').read().strip()
    return t, t.splitlines()[0][:90]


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


MUT = '''mutation($i: CreatePostInput!){ createPost(input:$i){ __typename
  ... on PostActionSuccess { post { id status dueAt } }
  ... on MutationError { message } } }'''


def cmd_status(a):
    st = jload(STATE, {})
    for ep in episodes():
        s = st.get(ep, {})
        print(f"{ep:16} {s.get('state', '-'):9} {str(s.get('dueAt', ''))[:16]:16} {s.get('post', '')}")


def cmd_run(a):
    st = jload(STATE, {})
    todo = [e for e in episodes() if (not a.ep or e == a.ep) and st.get(e, {}).get('state') != 'queued']
    if a.limit: todo = todo[:a.limit]
    when = slots(a.start, a.per_day, len(todo), a.every)
    org = ch = None
    if a.go: org, ch = channel(); print('Kênh TikTok:', EXPECT)
    for ep, due in zip(todo, when):
        text, title = caption(ep); f = video_file(ep)
        print(f"{'GỬI' if a.go else 'CHẠY THỬ'} {ep}  hẹn {due.isoformat(timespec='minutes')}  {os.path.getsize(f) / 1e6:.0f} MB  {title[:55]}")
        if not a.go: continue
        try:
            url = upload_media(ep, f); thumb = True
            v = {'channelId': ch, 'text': text, 'assets': video_asset(url), 'mode': 'customScheduled',
                 'dueAt': due.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'), 'schedulingType': 'automatic',
                 'needsApproval': False, 'aiAssisted': False,
                 'metadata': {'tiktok': {'title': title, 'isAiGenerated': True}}}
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
    eps = [e for e in episodes() if st.get(e, {}).get('state') == 'queued' and (not a.ep or e == a.ep)]
    when = slots(a.start, a.per_day, len(eps), a.every)
    for ep, due in zip(eps, when):
        s = st[ep]; url = upload_media(ep, video_file(ep)); thumb = True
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


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(required=True)
    sp.add_parser('status').set_defaults(f=cmd_status)
    r = sp.add_parser('run'); r.add_argument('--ep'); r.add_argument('--limit', type=int, default=10)
    r.add_argument('--start', default=(dt.datetime.now().astimezone() + dt.timedelta(minutes=10)).isoformat(timespec='minutes'))
    r.add_argument('--per-day', type=int, default=2); r.add_argument('--every', type=int, default=15, help='đăng liên tiếp cách nhau N phút (bỏ qua --per-day)'); r.add_argument('--go', action='store_true'); r.set_defaults(f=cmd_run)
    x = sp.add_parser('fix'); x.add_argument('--ep'); x.add_argument('--per-day', type=int, default=2); x.add_argument('--every', type=int, default=15); x.add_argument('--go', action='store_true')
    x.add_argument('--start', default=(dt.datetime.now().astimezone() + dt.timedelta(minutes=10)).isoformat(timespec='minutes')); x.set_defaults(f=cmd_fix)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
