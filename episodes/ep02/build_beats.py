import re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # run from anywhere
txt = open('script.md', encoding='utf-8').read()
parts = []; cur = None
for raw in txt.split('\n'):
    ln = raw.strip()
    if ln.startswith('## PHẦN'):
        m = re.match(r'## PHẦN (\d+) \| (.*)', ln); cur = {'part': int(m[1]), 'title': m[2], 'paras': []}; parts.append(cur)
    elif ln and not ln.startswith('#') and cur is not None:
        cur['paras'].append(ln)
def nw(s): return len(s.split())
def split_sentences(p):
    p = p.replace('“', '"').replace('”', '"')
    out = re.split(r'(?<=[\.\?\!])\s+(?=[A-ZÀ-Ỹ"])', p)
    return [s.strip() for s in out if s.strip()]
def chop(s, mx=30):
    if nw(s) <= mx: return [s]
    # split at a comma/semicolon nearest the middle
    idx = [m.end() for m in re.finditer(r'[,;:]\s', s)]
    if not idx: return [s]
    mid = len(s) / 2; k = min(idx, key=lambda i: abs(i - mid))
    a, b = s[:k].strip(), s[k:].strip()
    return chop(a, mx) + chop(b, mx)
NUM = [("100 triệu", "một trăm triệu"), ("1 tỷ", "một tỷ"), ("năm 2014", "năm hai nghìn không trăm mười bốn")]
def tts_text(s):
    for a, b in NUM: s = s.replace(a, b)
    s = s.replace('"', '').replace('…', '.')
    s = re.sub(r'\s+', ' ', s)
    return s
beats = []; bid = 0
for P in parts:
    for pi, para in enumerate(P['paras']):
        sents = []
        for s in split_sentences(para): sents += chop(s)
        # merge very short beats into the next one
        merged = []
        i = 0
        while i < len(sents):
            s = sents[i]
            if nw(s) < 4 and i + 1 < len(sents): sents[i + 1] = s + ' ' + sents[i + 1]; i += 1; continue
            merged.append(s); i += 1
        for j, s in enumerate(merged):
            bid += 1
            beats.append({'id': bid, 'part': P['part'], 'part_title': P['title'], 'para': pi, 'para_end': j == len(merged) - 1, 'text': s, 'tts': tts_text(s), 'words': nw(s)})
json.dump(beats, open('beats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(b['words'] for b in beats)
print('beats', len(beats), 'words', tot, 'est min @3.4w/s + pauses', round((tot / 3.4 + len(beats) * 0.35) / 60, 1))
for P in parts:
    w = sum(b['words'] for b in beats if b['part'] == P['part']); print(' part', P['part'], 'beats', sum(1 for b in beats if b['part'] == P['part']), 'words', w, 'est s', round(w / 3.4 + sum(1 for b in beats if b['part'] == P['part']) * 0.35))
