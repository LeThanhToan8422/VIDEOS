"""Kho media SAU ĐỒNG TIỀN trên GitHub Release (tag sdt-media) để chạy đăng bài trên GitHub Actions (runner không có thư mục output/).

Cách hoạt động:
- publish/media_manifest.json: {đường dẫn file: kích thước} của mọi file đã đưa lên Release (được commit vào repo).
- exists(p): file có ở máy HOẶC có trong manifest  -> các công cụ đăng bài biết file "có thật" mà không phải tải.
- ensure(p): có ở máy thì dùng luôn; không thì tải từ Release về đúng đường dẫn đó (chỉ tải khi sắp dùng).
- Tên file trên Release = đường dẫn với '/' đổi thành '__' (vd output/ep22/shorts/ep22_short01.mp4 -> output__ep22__shorts__ep22_short01.mp4).

Chạy từ gốc repo (cần .secrets/github.json, quyền repo):
  python -X utf8 studio/tools/media.py plan           # liệt kê file còn cần (YouTube + Buffer chưa đăng), tổng dung lượng
  python -X utf8 studio/tools/media.py push           # tải lên Release những file chưa có / sai kích thước, cập nhật manifest (chạy lại được, tiếp tục dở dang)
"""
import json, os, sys, time
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REPO = 'LeThanhToan8422/VIDEOS'
TAG = 'sdt-media'
MANIFEST = os.path.join(ROOT, 'publish', 'media_manifest.json')
_man = None


def _abs(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p)


def _name(p):
    return p.replace('\\', '/').replace('/', '__')


def manifest():
    global _man
    if _man is None:
        _man = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else {}
    return _man


def exists(p):
    return os.path.exists(_abs(p)) or p.replace('\\', '/') in manifest()


def ensure(p):
    """trả về p nếu dùng được (có ở máy hoặc tải về được), None nếu không có ở đâu cả"""
    p = p.replace('\\', '/'); ap = _abs(p)
    if os.path.exists(ap): return p
    size = manifest().get(p)
    if size is None: return None
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    url = f'https://github.com/{REPO}/releases/download/{TAG}/{_name(p)}'; tmp = ap + '.part'
    for attempt in range(4):
        try:
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(tmp, 'wb') as f:
                    for ch in r.iter_content(1 << 20): f.write(ch)
            if os.path.getsize(tmp) != size: raise IOError(f'sai kích thước {os.path.getsize(tmp)} != {size}')
            os.replace(tmp, ap); return p
        except Exception as e:  # noqa
            if os.path.exists(tmp): os.remove(tmp)
            if attempt == 3: raise RuntimeError(f'không tải được {p}: {e}')
            time.sleep(3 * (attempt + 1))


# ───────────────────────── phía máy bạn: tải lên ─────────────────────────
def _token():
    return json.load(open(os.path.join(ROOT, '.secrets', 'github.json'), encoding='utf-8'))['token']


def _gh(method, url, **kw):
    h = {'Authorization': 'Bearer ' + _token(), 'Accept': 'application/vnd.github+json'}; h.update(kw.pop('headers', {}))
    return requests.request(method, url, headers=h, timeout=kw.pop('timeout', 120), **kw)


def _release():
    r = _gh('GET', f'https://api.github.com/repos/{REPO}/releases/tags/{TAG}')
    if r.status_code != 200:
        r = _gh('POST', f'https://api.github.com/repos/{REPO}/releases', json={
            'tag_name': TAG, 'name': 'SDT media', 'prerelease': True, 'body': 'Video/ảnh bìa SAU ĐỒNG TIỀN cho GitHub Actions đăng bài.'})
        r.raise_for_status()
    j = r.json(); return j['id'], j['upload_url'].split('{')[0]


def pending_files():
    """file cần cho các lần đăng sắp tới: YouTube chưa đăng + Buffer (TikTok/Facebook/Instagram) chưa xếp lịch"""
    import importlib.util
    sys.argv = ['x']
    spec = importlib.util.spec_from_file_location('pt', os.path.join(ROOT, 'studio', 'tools', 'publish_tiktok.py'))
    pt = importlib.util.module_from_spec(spec); spec.loader.exec_module(pt)
    os.chdir(ROOT)
    need = set(); q = json.load(open('publish/queue.json', encoding='utf-8'))['items']

    def thumbs(i):
        if i['kind'] == 'long': return [f"output/{i['ep']}/thumbnail_v.jpg", f"output/{i['ep']}/thumbnail.jpg"]
        return [f"output/{i['ep']}/shorts_thumbs/short{int(i['id'].rsplit('-s', 1)[1]):02d}.jpg"]
    for i in q:
        if i['platforms'].get('youtube', {}).get('state') != 'uploaded' and i.get('publish_at'):
            need.add(i['file']); need.update(t for t in thumbs(i) if os.path.exists(t))
    for plat in ('tiktok', 'facebook', 'instagram'):
        pt.SERVICE = plat; st = pt.jload(pt.state_path(plat), {})
        for i in pt.shorts():
            if st.get(i['id'], {}).get('state') != 'queued':
                need.add(i['file']); t = pt.thumb_of(i)
                if t: need.add(t)
    return sorted(p for p in need if os.path.exists(p))


def cmd_plan():
    fs = pending_files(); tot = sum(os.path.getsize(f) for f in fs)
    done = sum(1 for f in fs if f in manifest())
    print(f'{len(fs)} file, {tot / 1e9:.2f} GB; đã có trong manifest: {done}')


def cmd_push():
    os.chdir(ROOT)
    fs = pending_files(); rid, up = _release(); man = manifest()
    have = {}; pg = 1
    while True:
        page = _gh('GET', f'https://api.github.com/repos/{REPO}/releases/{rid}/assets?per_page=100&page={pg}').json()
        if not page: break
        for a in page: have[a['name']] = a
        pg += 1
    n = 0
    for k, f in enumerate(fs, 1):
        name = _name(f); size = os.path.getsize(f); a = have.get(name)
        if a and a['size'] == size:
            man[f] = size; continue
        if a: _gh('DELETE', f"https://api.github.com/repos/{REPO}/releases/assets/{a['id']}")
        ctype = 'video/mp4' if f.endswith('.mp4') else 'image/jpeg'
        for attempt in range(4):
            try:
                with open(f, 'rb') as fh:
                    r = _gh('POST', f'{up}?name={name}', data=fh, headers={'Content-Type': ctype}, timeout=1800)
                if r.status_code == 422:  # trùng tên (bản dở dang): xóa rồi tải lại
                    for x in _gh('GET', f'https://api.github.com/repos/{REPO}/releases/{rid}/assets?per_page=100').json():
                        if x['name'] == name: _gh('DELETE', f"https://api.github.com/repos/{REPO}/releases/assets/{x['id']}")
                    continue
                r.raise_for_status()
                if r.json()['size'] != size: raise IOError('sai kích thước sau khi tải')
                break
            except Exception as e:  # noqa
                print('  thử lại', name, str(e)[:100], flush=True)
                if attempt == 3: raise
                time.sleep(5 * (attempt + 1))
        man[f] = size; n += 1
        print(f'[{k}/{len(fs)}] {f} {size / 1e6:.0f} MB', flush=True)
        if n % 10 == 0: json.dump(man, open(MANIFEST, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    json.dump(man, open(MANIFEST, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('xong: đã tải lên', n, 'file; manifest', len(man), 'mục')


if __name__ == '__main__':
    {'plan': cmd_plan, 'push': cmd_push}.get(sys.argv[1] if len(sys.argv) > 1 else '', lambda: sys.exit(__doc__))()
