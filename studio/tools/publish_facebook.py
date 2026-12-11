"""Đăng video kênh MỘT PHÚT SỬ VIỆT lên fanpage Facebook (Reels) qua Buffer (nhánh histories).
Luồng: video gốc -> GitHub Release (tag tiktok-media) -> Buffer createPost (kênh facebook) -> Reels.
  python -X utf8 studio/tools/publish_facebook.py status
  python -X utf8 studio/tools/publish_facebook.py run [--ep ep06_hbt40] [--limit 10] [--every 15]   # CHẠY THỬ
  python -X utf8 studio/tools/publish_facebook.py run --go ...                                      # gửi thật
Dùng chung khóa .secrets/buffer.json + github.json và caption build/tiktok/<ep>.txt. Trạng thái: publish/facebook_state.json.
"""
import argparse, datetime as dt, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish_tiktok as T

STATE = 'publish/facebook_state.json'
PAGE = 'Một Phút Sử Việt'


def channel():
    org = T.gql('{ account { organizations { id } } }')['account']['organizations'][0]['id']
    for c in T.gql('query($o:OrganizationId!){ channels(input:{organizationId:$o}){ id name service } }', {'o': org})['channels']:
        if c['service'] == 'facebook':
            if c['name'] != PAGE: sys.exit(f'SAI TRANG Facebook: {c["name"]}, cần {PAGE}')
            return c['id']
    sys.exit('Buffer chưa nối Facebook')


def upload(ep, path, name=None, ctype='video/mp4'):
    rid, up = T.release_id(); name = name or f'{ep}_fb.mp4'
    for a in T.gh('GET', f'https://api.github.com/repos/{T.REPO}/releases/{rid}/assets?per_page=100').json():
        if a['name'] == name: return a['browser_download_url']
    with open(path, 'rb') as f:
        r = T.gh('POST', f'{up}?name={name}', data=f, headers={'Content-Type': ctype}, timeout=900)
    r.raise_for_status(); return r.json()['browser_download_url']


def media(ep, f):
    """BẮT BUỘC có ảnh bìa: Buffer không nhận thumbnail riêng cho Facebook -> chèn thumbnail_v.jpg làm 0,2 s đầu video"""
    if not os.path.exists(f'output/{ep}/thumbnail_v.jpg'): sys.exit(f'THIẾU ẢNH BÌA output/{ep}/thumbnail_v.jpg: không đăng video không có thumbnail')
    return upload(ep, T.bake(ep, f), f'{ep}_fbt.mp4')


def assets(url):
    return [{'video': {'url': url}}]


def cmd_status(a):
    st = T.jload(STATE, {})
    for ep in T.episodes():
        s = st.get(ep, {}); print(f"{ep:16} {s.get('state', '-'):9} {str(s.get('dueAt', ''))[:16]:16} {s.get('post', '')}")


def cmd_run(a):
    st = T.jload(STATE, {})
    todo = [e for e in T.episodes() if (not a.ep or e == a.ep) and st.get(e, {}).get('state') != 'queued'][:a.limit]
    when = T.slots(a.start, 2, len(todo), a.every)
    ch = channel() if a.go else None
    for ep, due in zip(todo, when):
        text, _ = T.caption(ep); f = T.video_file(ep)
        print(f"{'GỬI' if a.go else 'CHẠY THỬ'} {ep}  hẹn {due.isoformat(timespec='minutes')}  {os.path.getsize(f) / 1e6:.0f} MB")
        if not a.go: continue
        try:
            url = media(ep, f)
            v = {'channelId': ch, 'text': text, 'assets': assets(url), 'mode': 'customScheduled',
                 'dueAt': due.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'), 'schedulingType': 'automatic',
                 'needsApproval': False, 'aiAssisted': False, 'metadata': {'facebook': {'type': 'reel'}}}
            r = T.gql(T.MUT, {'i': v})['createPost']
            if r['__typename'] != 'PostActionSuccess': raise RuntimeError(r.get('message'))
            st[ep] = {'state': 'queued', 'post': r['post']['id'], 'dueAt': r['post']['dueAt'], 'media': url}; print('  OK', r['post']['id'])
        except Exception as e:  # noqa
            st[ep] = {'state': 'error', 'error': str(e)[:300]}; print('  LỖI:', e)
        T.jsave(STATE, st); time.sleep(1)
    if not a.go: print('\n(chạy thử: chưa gửi gì. Thêm --go để gửi thật.)')


def cmd_fix(a):
    """thay video bằng bản có ảnh bìa cho các bài đã xếp lịch (giữ nguyên giờ)"""
    st = T.jload(STATE, {})
    for ep, s in st.items():
        if s.get('state') != 'queued' or (a.ep and ep != a.ep): continue
        print(f"{'SỬA' if a.go else 'CHẠY THỬ'} {ep} {s['dueAt'][:16]}")
        if not a.go: continue
        try:
            url = media(ep, T.video_file(ep))
            r = T.gql(T.EDIT, {'i': {'id': s['post'], 'assets': assets(url), 'mode': 'customScheduled', 'dueAt': s['dueAt']}})['editPost']
            if r['__typename'] != 'PostActionSuccess': raise RuntimeError(r.get('message'))
            s.update(thumb=True, media=url); print('  OK')
        except Exception as e:  # noqa
            print('  LỖI:', e)
        T.jsave(STATE, st); time.sleep(1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(required=True)
    sp.add_parser('status').set_defaults(f=cmd_status)
    r = sp.add_parser('run'); r.add_argument('--ep'); r.add_argument('--limit', type=int, default=10)
    r.add_argument('--start', default=(dt.datetime.now().astimezone() + dt.timedelta(minutes=10)).isoformat(timespec='minutes'))
    r.add_argument('--every', type=int, default=15); r.add_argument('--go', action='store_true'); r.set_defaults(f=cmd_run)
    x = sp.add_parser('fix'); x.add_argument('--ep'); x.add_argument('--go', action='store_true'); x.set_defaults(f=cmd_fix)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
