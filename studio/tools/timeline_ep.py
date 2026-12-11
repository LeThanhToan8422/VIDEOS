"""Build build/<ep>/timeline.json (+ voice.wav when real wavs exist).
usage (from repo root): python studio/tools/timeline_ep.py ep06_hbt40 [wav_dir]
Uses real per-beat wavs (b001.wav ...) if present, otherwise estimated durations."""
import json, sys, os, re, wave, array
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

EP = sys.argv[1] if len(sys.argv) > 1 else sys.exit('usage: timeline_ep.py <ep> [wav_dir]')
WAVD = sys.argv[2] if len(sys.argv) > 2 else f'build/{EP}/wavs'
beats = json.load(open(f'episodes/{EP}/beats.json', encoding='utf-8'))
os.makedirs(f'build/{EP}', exist_ok=True)

GAP_PARA, GAP = 0.60, 0.20
LEAD = 0.5
real = all(os.path.exists(f'{WAVD}/b{b["id"]:03d}.wav') for b in beats)

def trimmed(path):
    w = wave.open(path); sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
    a = array.array('h'); a.frombytes(w.readframes(n)); w.close()
    if ch > 1: a = a[::ch]
    th = 300
    i0 = next((i for i, v in enumerate(a) if abs(v) > th), 0); i1 = next((i for i in range(len(a) - 1, -1, -1) if abs(a[i]) > th), len(a) - 1)
    i0 = max(0, i0 - int(0.04 * sr)); i1 = min(len(a), i1 + int(0.08 * sr))
    return sr, a[i0:i1]

t = LEAD; out = []; pcm = []; SR = 48000
for b in beats:
    if real:
        sr, a = trimmed(f'{WAVD}/b{b["id"]:03d}.wav'); SR = sr; dur = len(a) / sr; pcm.append(('v', a))
    else:
        dur = 0.34 * len(b['text'].split()) + 0.15
    gap = GAP_PARA if b['para_end'] else GAP
    out.append(dict(id=b['id'], part=b['part'], start=round(t, 3), end=round(t + dur + gap, 3), speech_end=round(t + dur, 3)))
    if real: pcm.append(('s', int(gap * SR)))
    t += dur + gap
total = t + 1.2

# parts
parts = []
for b, o in zip(beats, out):
    if not parts or parts[-1]['part'] != b['part']:
        parts.append(dict(part=b['part'], title=b['part_title'].split(':')[0] if b['part'] in (1, 7, 8) and ':' in b['part_title'] else b['part_title'], start=o['start']))
# shorten titles to fit header pill
def short(s): return s if len(s) <= 30 else s[:28].rstrip() + '…'
for p in parts: p['title'] = short(p['title'])

# caption chunks (2-3 words) timed by character weight inside the speech window
chunks = []
for b, o in zip(beats, out):
    words = b['text'].replace('\n', ' ').split()
    groups, i = [], 0
    while i < len(words):
        n = 3 if len(words) - i in (3, 6) or (len(words) - i) % 3 == 0 and len(words) - i > 4 else 2
        if len(words) - i == 4: n = 2
        if len(words) - i <= 3: n = len(words) - i
        groups.append(words[i:i + n]); i += n
    wts = [sum(len(w) + 2 for w in g) for g in groups]; tot = sum(wts); s = o['start']; dur = o['speech_end'] - o['start']
    acc = 0
    for g, w in zip(groups, wts):
        c0 = s + dur * acc / tot; acc += w; c1 = s + dur * acc / tot
        chunks.append(dict(s=round(c0, 3), e=round(c1, 3), text=' '.join(g)))

json.dump(dict(total=round(total, 3), real=real, beats=out, parts=parts, chunks=chunks), open(f'build/{EP}/timeline.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('real audio' if real else 'ESTIMATED', 'total %.1f s = %.1f min' % (total, total / 60), 'beats', len(out), 'chunks', len(chunks))

if real:
    full = array.array('h', [0] * int(LEAD * SR))
    for k, v in pcm:
        if k == 'v': full.extend(v)
        else: full.extend(array.array('h', [0] * v))
    full.extend(array.array('h', [0] * int(1.2 * SR)))
    w = wave.open(f'build/{EP}/voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(full.tobytes()); w.close()
    print('voice.wav', len(full) / SR)
