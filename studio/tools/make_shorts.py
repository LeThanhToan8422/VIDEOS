"""Cut shorts from the finished long video, each with a linking intro/outro card.
usage (from repo root): python -X utf8 studio/tools/make_shorts.py ep02"""
import json, sys, os, subprocess, imageio_ffmpeg
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand   # thẻ mở/kết cùng nhận diện với intro/outro kênh
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
EP = sys.argv[1] if len(sys.argv) > 1 else 'ep02'
FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC = f'output/{EP}/sau_dong_tien_{EP}.mp4'; OUT = f'output/{EP}/shorts'; TMP = f'build/{EP}/shorts'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
tl = json.load(open(f'build/{EP}/timeline.json', encoding='utf-8'))
B = {b['id']: b for b in tl['beats']}; total = tl['total']
# (title shown on cards, first beat id, last beat id)
SHORTS = [
 ('Một khoản vay có thể tạo ra tiền mới?', 1, None, 2),
 ('Ngân hàng không đơn giản lấy tiền gửi rồi cho vay', 2, None, 3),
 ('Theo dõi một tỷ đồng được tạo ra như thế nào', 3, None, 4),
 ('Tiền mới được tạo ra, nhưng giàu có có tăng lên không?', 4, None, 5),
 ('Điều gì ngăn ngân hàng tạo ra tiền vô hạn? (1/2)', 5, 118, None),
 ('Điều gì ngăn ngân hàng tạo ra tiền vô hạn? (2/2)', 5, 118, None),
 ('Khi bạn trả nợ, tiền cũng có thể biến mất', 6, None, 7),
 ('Kết luận: ngân hàng còn tham gia tạo ra tiền', 7, None, None),
]
first = {}
for b in tl['beats']: first.setdefault(b['part'], b['id'])
def span(i):
    t, part, split, _ = SHORTS[i]
    last_of = max(b['id'] for b in tl['beats'] if b['part'] == part)
    if part == 5 and i == 4: a, e = first[5], split - 1
    elif part == 5: a, e = split, last_of
    elif part == 7: a, e = first[7], 195
    else: a, e = first[part], last_of
    return B[a]['start'], (B[e]['end'] if e != 195 else total)
CFG = json.load(open(f'episodes/{EP}/shorts.json', encoding='utf-8')) if os.path.exists(f'episodes/{EP}/shorts.json') else None
SERIES = CFG['series'] if CFG else 'NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ'
if CFG and 'groups' in CFG:
    # "act out the content" episodes: a short = consecutive parts, cut from the storyboard raw video (starts 0.3 s before beat 1)
    SRC = f'output/{EP}/sau_dong_tien_{EP}_dien_raw.mp4'
    SHORTS = [(t, g, None, None) for t, g in zip(CFG['titles'], CFG['groups'])]
    T0 = B[tl['beats'][0]['id']]['start'] - .3
    def span(i):
        g = SHORTS[i][1]
        s = B[first[g[0]]]['start'] - T0 - (.15 if i else .3)
        e = max(b['id'] for b in tl['beats'] if b['part'] == g[-1])
        return max(0, s), B[e]['end'] - T0
    TAG, NEXT = CFG['tag'], CFG['next']
elif EP == 'ep03' or CFG:
    # one short per part (cut from the raw video, timeline-aligned; no channel intro inside); the last also keeps the CTA part
    SRC = f'output/{EP}/sau_dong_tien_{EP}_raw.mp4'
    TITLES = CFG['titles'] if CFG else ['Điều gì xảy ra nếu hàng triệu người cùng rút tiền?', 'Ngân hàng không giữ toàn bộ tiền gửi trong kho',
              'Khi niềm tin biến thành cuộc đua rút tiền', 'Mất thanh khoản không giống với phá sản',
              'Silicon Valley Bank sụp đổ nhanh đến mức nào?', 'Ngân hàng trung ương có cứu được ngân hàng bị rút tiền?',
              'Ngân hàng sụp đổ, tiền gửi được bảo vệ đến đâu?', 'Một cuộc bank run không chỉ là chuyện của một ngân hàng',
              'Kết luận: thứ ngân hàng cần nhất không chỉ là tiền']
    SHORTS = [(t, p, None, None) for p, t in enumerate(TITLES, 1)]
    parts = {p['part']: p for p in tl['parts']}
    def span(i):
        p = i + 1
        s = B[first[p]]['start']
        return s, (total if p == len(TITLES) else B[first[p + 1] - 1]['end'])
    TAG, NEXT = (CFG['tag'], CFG['next']) if CFG else ('TẬP 3 · ', 'Điều gì thực sự quyết định giá trị của đồng tiền mà chúng ta đang sử dụng mỗi ngày?')
else:
    TAG, NEXT = 'TẬP 2 · ', 'Điều gì xảy ra nếu hàng triệu người đồng loạt rút tiền khỏi ngân hàng?'
N = len(SHORTS)
for i, (title, *_r) in enumerate(SHORTS):
    s, e = span(i); k = i + 1
    nxt = SHORTS[k][0] if k < N else NEXT
    intro, outro = brand.short_cards(TMP, k, N, title, nxt, SERIES, TAG, SHORTS[i-1][0] if i else '')
    seg = f'{TMP}/s{k}_seg.mp4'
    subprocess.run([FF, '-y', '-ss', f'{s:.3f}', '-to', f'{e:.3f}', '-i', SRC, '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '1', seg], check=True, capture_output=True)
    lst = f'{TMP}/s{k}.lst'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(p).replace(chr(92),'/')}'\n" for p in (intro, seg, outro)))
    out = f'{OUT}/{EP}_short{k:02d}.mp4'
    subprocess.run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], check=True, capture_output=True)
    dur = e-s+9
    print(k, f'{dur:.0f}s' + ('  QUÁ 3 PHÚT' if dur > 180 else ''), out, flush=True)
