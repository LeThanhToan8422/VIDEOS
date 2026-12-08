"""Cut shorts from the finished long video, each with a linking intro/outro card.
usage: python make_shorts.py ep02"""
import json, sys, os, subprocess, textwrap, imageio_ffmpeg
EP = sys.argv[1] if len(sys.argv) > 1 else 'ep02'
FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC = f'../output/sau_dong_tien_{EP}.mp4'; OUT = f'../output/shorts_{EP}'; TMP = f'build/{EP}/shorts'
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
def card(name, lines, dur, big=False):
    f = f'{TMP}/{name}.txt'; open(f, 'w', encoding='utf-8').write('\n'.join(lines))
    return f
def mkcard(name, head, body, foot, dur=3.0):
    font = 'C' + chr(92) + ':/Windows/Fonts/seguibl.ttf'
    filt = []
    def lines(txt, y0, size, col, width, step, tag):
        ls = []
        for para in txt.split(chr(10)): ls += textwrap.wrap(para, width)
        for j, l in enumerate(ls):
            p = f'{TMP}/{name}_{tag}{j}.txt'; open(p, 'w', encoding='utf-8').write(l)
            filt.append(f"drawtext=fontfile='{font}':textfile='{p}':fontsize={size}:fontcolor={col}:x=(w-text_w)/2:y={y0 + j*step}")
    lines(head, 520, 44, '0xE8B84A', 40, 60, 'h')
    lines(body, 680, 72, 'white', 20, 100, 'b')
    lines(foot, 1300, 38, '0xB9C6DD', 46, 52, 'f')
    vf = ','.join(filt + [f'fade=t=in:d=0.4,fade=t=out:st={dur-0.4}:d=0.4'])
    out = f'{TMP}/{name}.mp4'
    subprocess.run([FF, '-y', '-f', 'lavfi', '-i', f'color=c=0x0B1D3A:s=1080x1920:r=30:d={dur}', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono:d={dur}', '-vf', vf, '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', out], check=True, capture_output=True)
    return out
N = len(SHORTS)
for i, (title, *_r) in enumerate(SHORTS):
    s, e = span(i); k = i + 1
    head = f'SAU ĐỒNG TIỀN · TẬP 2 · PHẦN {k}/{N}'
    foot = 'Ngân hàng và hệ thống tiền tệ' + (f'\nTrước đó: {SHORTS[i-1][0]}' if i else '\nMở đầu tập 2')
    intro = mkcard(f's{k}_in', head, title, foot)
    if k < N: outro = mkcard(f's{k}_out', f'PHẦN {k}/{N} · HẾT', f'Tiếp theo: {SHORTS[k][0]}', 'Xem phần kế tiếp · Theo dõi SAU ĐỒNG TIỀN')
    else: outro = mkcard(f's{k}_out', 'HẾT TẬP 2 · TẬP 3', 'Điều gì xảy ra nếu hàng triệu người đồng loạt rút tiền khỏi ngân hàng?', 'Theo dõi SAU ĐỒNG TIỀN để xem tập 3')
    seg = f'{TMP}/s{k}_seg.mp4'
    subprocess.run([FF, '-y', '-ss', f'{s:.3f}', '-to', f'{e:.3f}', '-i', SRC, '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '1', seg], check=True, capture_output=True)
    lst = f'{TMP}/s{k}.lst'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(p).replace(chr(92),'/')}'\n" for p in (intro, seg, outro)))
    out = f'{OUT}/ep02_short{k:02d}.mp4'
    subprocess.run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], check=True, capture_output=True)
    print(k, f'{e-s+6:.0f}s', out, flush=True)
