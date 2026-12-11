"""Đăng video kênh MỘT PHÚT SỬ VIỆT lên YouTube (nhánh histories). Chỉ YouTube, chỉ kênh này.
Chạy từ gốc repo:
  python -X utf8 studio/tools/publish.py status                      # xem hàng đợi publish/queue_histories.json
  python -X utf8 studio/tools/publish.py add ep06_hbt40 --title "..." --desc-file mo_ta.txt --tags "a,b,c" [--at 2026-12-12T20:00:00+07:00]
  python -X utf8 studio/tools/publish.py run [--ep ep06_hbt40] [--limit N]          # CHẠY THỬ: chỉ liệt kê, không gửi gì
  python -X utf8 studio/tools/publish.py run --go [--ep ep06_hbt40] [--limit N]      # gửi thật (kiểm tên kênh trước)
  python -X utf8 studio/tools/publish.py thumbs [--ep ep06_hbt40] [--force]          # đặt lại ảnh bìa cho video đã tải
  python -X utf8 studio/tools/publish.py auth                                    # cấp quyền lại nếu token hết hạn (CHỌN ĐÚNG KÊNH)
Khóa: .secrets/publish.json (git bỏ qua) = {"youtube": {client_id, client_secret, refresh_token}}.
Quy tắc: không đăng khi chưa cho người dùng xem video + ảnh bìa + tiêu đề/mô tả; chỉ --go khi người dùng yêu cầu.
"""
import argparse, datetime as dt, http.server, json, os, sys, urllib.parse, webbrowser
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
SECRETS = '.secrets/publish.json'
QUEUE = 'publish/queue_histories.json'
EXPECT = 'Một Phút Sử Việt'  # tên kênh của token phải khớp, sai là dừng
YT = {'category_id': '27', 'language': 'vi', 'made_for_kids': False, 'synthetic_disclosure': True}


def jload(p, default=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def jsave(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def cred():
    y = (jload(SECRETS) or sys.exit(f'Chưa có {SECRETS}')).get('youtube') or sys.exit('Thiếu mục youtube trong ' + SECRETS)
    return y


def token():
    s = cred()
    r = requests.post('https://oauth2.googleapis.com/token', data={
        'client_id': s['client_id'], 'client_secret': s['client_secret'],
        'refresh_token': s['refresh_token'], 'grant_type': 'refresh_token'}, timeout=60)
    r.raise_for_status(); return r.json()['access_token']


def check_channel(tok):
    r = requests.get('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', headers={'Authorization': 'Bearer ' + tok}, timeout=60).json()
    name = r['items'][0]['snippet']['title']
    if EXPECT.lower() not in name.lower() and name.lower() not in EXPECT.lower():
        sys.exit(f'SAI KÊNH: token đang trỏ tới "{name}", cần "{EXPECT}". Dừng, không đăng.')
    print('Kênh:', name)


def to_utc(at):
    return dt.datetime.fromisoformat(at).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def soon_iso(minutes=10, step=15):
    """bây giờ + vài phút, làm tròn lên mốc 15 phút"""
    n = (dt.datetime.now().astimezone() + dt.timedelta(minutes=minutes)).replace(second=0, microsecond=0)
    n += dt.timedelta(minutes=(-n.minute) % step)
    return n.isoformat(timespec='seconds')


def video_file(ep):
    d = f'output/{ep}'
    f = sorted(x for x in os.listdir(d) if x.endswith('.mp4')) if os.path.isdir(d) else []
    return f'{d}/{f[0]}' if f else None


def thumb_path(ep):
    p = f'output/{ep}/thumbnail_v.jpg'
    return p if os.path.exists(p) else None


def wait_processed(tok, vid, timeout=900):
    """Chờ YouTube xử lý xong video. Đặt ảnh bìa TRƯỚC lúc này sẽ bị đè bằng khung hình tự động (nhất là video dọc/Shorts)."""
    import time
    t0 = time.time()
    while time.time() - t0 < timeout:
        r = requests.get(f'https://www.googleapis.com/youtube/v3/videos?part=processingDetails&id={vid}', headers={'Authorization': 'Bearer ' + tok}, timeout=60).json()
        st = ((r.get('items') or [{}])[0].get('processingDetails') or {}).get('processingStatus')
        if st in ('succeeded', 'failed', 'terminated'): return st
        time.sleep(15)
    return 'timeout'


def set_thumb(tok, vid, path):
    st = wait_processed(tok, vid)
    if st != 'succeeded': print(f'  (cảnh báo: xử lý video = {st}; ảnh bìa có thể bị đè, chạy lại `thumbs --force` sau)')
    r = requests.post(f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}', data=open(path, 'rb').read(),
                      headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'image/jpeg'}, timeout=120)
    r.raise_for_status()


def yt_find(tok, title):
    """video cùng tiêu đề đã có trên kênh (tránh tải trùng khi lần chạy trước bị ngắt giữa chừng)"""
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


def upload(it, tok):
    ex = yt_find(tok, it['title'])
    if ex:
        print('  (đã có trên kênh, bỏ qua tải lại)'); return {'id': ex, 'url': f'https://youtu.be/{ex}'}
    at = it.get('publish_at') or soon_iso()
    if dt.datetime.fromisoformat(at) < dt.datetime.now().astimezone(): at = soon_iso()  # lịch đã qua -> công khai sớm nhất
    it['publish_at'] = at
    body = {'snippet': {'title': it['title'], 'description': it['description'].strip(), 'tags': it.get('tags', []),
                        'categoryId': YT['category_id'], 'defaultLanguage': YT['language'], 'defaultAudioLanguage': YT['language']},
            'status': {'privacyStatus': 'private', 'publishAt': to_utc(at),
                       'selfDeclaredMadeForKids': YT['made_for_kids'], 'containsSyntheticMedia': YT['synthetic_disclosure']}}
    size = os.path.getsize(it['file'])
    r = requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
                      headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json; charset=UTF-8',
                               'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)},
                      data=json.dumps(body, ensure_ascii=False).encode('utf-8'), timeout=120)
    r.raise_for_status(); loc = r.headers['Location']
    with open(it['file'], 'rb') as f:
        r = requests.put(loc, data=f, headers={'Content-Type': 'video/mp4', 'Content-Length': str(size)}, timeout=3600)
    r.raise_for_status(); vid = r.json()['id']
    return {'id': vid, 'url': f'https://youtu.be/{vid}'}


def cmd_status(a):
    q = jload(QUEUE, {'items': []})
    for it in q['items']:
        st = it['platforms'].get('youtube', {})
        print(f"{it['id']:10} {str(it.get('publish_at'))[:16]:16} {st.get('state', '-'):9} {st.get('url', ''):28} {it['title'][:60]}")
    print(f"{len(q['items'])} mục")


def cmd_add(a):
    q = jload(QUEUE, {'items': []})
    f = video_file(a.ep) or sys.exit(f'Chưa có video trong output/{a.ep}/')
    desc = open(a.desc_file, encoding='utf-8').read() if a.desc_file else (a.desc or sys.exit('Cần --desc hoặc --desc-file'))
    it = {'id': a.ep, 'ep': a.ep, 'kind': 'short', 'title': a.title, 'description': desc,
          'tags': [t.strip() for t in a.tags.split(',') if t.strip()] if a.tags else [],
          'file': f, 'publish_at': a.at, 'platforms': {}}
    if len(it['title']) > 100: sys.exit(f"Tiêu đề dài {len(it['title'])} ký tự (tối đa 100)")
    q['items'] = [x for x in q['items'] if x['id'] != a.ep] + [it]
    jsave(QUEUE, q); print('Đã thêm/ghi đè', a.ep, '->', QUEUE)


def cmd_run(a):
    q = jload(QUEUE) or sys.exit(f'chưa có {QUEUE}')
    tok = None
    if a.go: tok = token(); check_channel(tok)
    n = 0
    for it in sorted(q['items'], key=lambda i: i.get('publish_at') or '9'):
        if a.ep and it['ep'] != a.ep: continue
        if it['platforms'].get('youtube', {}).get('state') == 'uploaded': continue
        if not os.path.exists(it['file']): print('THIẾU FILE', it['file']); continue
        if a.limit and n >= a.limit: break
        n += 1
        print(f"{'GỬI' if a.go else 'CHẠY THỬ'} {it['id']}  hẹn {it.get('publish_at') or '(sớm nhất)'}  {os.path.getsize(it['file']) / 1e6:.0f} MB  ảnh bìa: {'có' if thumb_path(it['ep']) else 'KHÔNG'}  {it['title'][:50]}")
        if not a.go: continue
        try:
            res = upload(it, tok)
            it['platforms']['youtube'] = {'state': 'uploaded', **res, 'at': dt.datetime.now().isoformat(timespec='seconds')}
            jsave(QUEUE, q)  # ghi ngay, trước cả ảnh bìa
            print('  OK', res['url'], '(ảnh bìa sẽ đặt sau khi cả lô tải xong và YouTube xử lý xong)')
        except Exception as e:  # noqa
            it['platforms']['youtube'] = {'state': 'error', 'error': str(e)[:300]}; print('  LỖI:', e)
        jsave(QUEUE, q)
    if a.go:  # ảnh bìa đặt SAU CÙNG, khi YouTube đã xử lý xong từng video
        for it in q['items']:
            st = it['platforms'].get('youtube', {}); th = thumb_path(it['ep'])
            if st.get('state') != 'uploaded' or st.get('thumb') or not th or (a.ep and it['ep'] != a.ep): continue
            print('ảnh bìa', it['id'], end=' ')
            try: set_thumb(tok, st['id'], th); st['thumb'] = True; print('OK')
            except Exception as e: st['thumb_error'] = str(e)[:200]; print('LỖI:', e)
            jsave(QUEUE, q)
    if not a.go: print('\n(chạy thử: chưa gửi gì. Thêm --go để gửi thật.)')


def cmd_thumbs(a):
    q = jload(QUEUE) or sys.exit(f'chưa có {QUEUE}'); tok = token(); check_channel(tok)
    for it in q['items']:
        st = it['platforms'].get('youtube', {}); th = thumb_path(it['ep'])
        if (a.ep and it['ep'] != a.ep) or st.get('state') != 'uploaded' or (st.get('thumb') and not a.force) or not th: continue
        print('ảnh bìa', it['id'], end=' ')
        try: set_thumb(tok, st['id'], th); st['thumb'] = True; st.pop('thumb_error', None); print('OK')
        except Exception as e: st['thumb_error'] = str(e)[:200]; print('LỖI:', e)
        jsave(QUEUE, q)


def cmd_auth(a):
    s = jload(SECRETS) or sys.exit(f'Chưa có {SECRETS}'); y = s['youtube']
    port = 8765; redirect = f'http://127.0.0.1:{port}/'; got = {}
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            got.update({k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).items()})
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            self.wfile.write('Đã nhận quyền. Có thể đóng tab này.'.encode('utf-8'))
        def log_message(self, *x): pass
    url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
        'client_id': y['client_id'], 'redirect_uri': redirect, 'response_type': 'code', 'access_type': 'offline', 'prompt': 'consent',
        'scope': 'https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/youtube.upload'})
    print(f'Cấp quyền: trong cửa sổ Google hãy CHỌN ĐÚNG KÊNH "{EXPECT}"\n', url); webbrowser.open(url)
    srv = http.server.HTTPServer(('127.0.0.1', port), H)
    while 'code' not in got and 'error' not in got: srv.handle_request()
    if 'error' in got: sys.exit('Lỗi: ' + got['error'])
    r = requests.post('https://oauth2.googleapis.com/token', data={'code': got['code'], 'client_id': y['client_id'], 'client_secret': y['client_secret'],
                                                                   'redirect_uri': redirect, 'grant_type': 'authorization_code'}, timeout=60)
    r.raise_for_status(); y['refresh_token'] = r.json()['refresh_token']; jsave(SECRETS, s)
    check_channel(token()); print('OK: đã lưu refresh_token vào', SECRETS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(required=True)
    sp.add_parser('status').set_defaults(f=cmd_status)
    ad = sp.add_parser('add'); ad.add_argument('ep'); ad.add_argument('--title', required=True); ad.add_argument('--desc'); ad.add_argument('--desc-file')
    ad.add_argument('--tags'); ad.add_argument('--at'); ad.set_defaults(f=cmd_add)
    r = sp.add_parser('run'); r.add_argument('--ep'); r.add_argument('--limit', type=int); r.add_argument('--go', action='store_true'); r.set_defaults(f=cmd_run)
    t = sp.add_parser('thumbs'); t.add_argument('--ep'); t.add_argument('--force', action='store_true'); t.set_defaults(f=cmd_thumbs)
    sp.add_parser('auth').set_defaults(f=cmd_auth)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
