"""script.md -> beats.json (+ voice/run.py with the normalised TTS lines). Run: python -X utf8 episodes/ep09/build_beats.py"""
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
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
    idx = [m.end() for m in re.finditer(r'[,;:]\s', s)]
    if not idx: return [s]
    mid = len(s) / 2; k = min(idx, key=lambda i: abs(i - mid))
    return chop(s[:k].strip(), mx) + chop(s[k:].strip(), mx)

# ---- Vietnamese number reading
D = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín']
def r3(n, full):
    h, t, u = n // 100, n // 10 % 10, n % 10; o = []
    if h or full: o.append(D[h] + ' trăm')
    if t > 1:
        o.append(D[t] + ' mươi')
        if u == 1: o.append('mốt')
        elif u == 5: o.append('lăm')
        elif u: o.append(D[u])
    elif t == 1:
        o.append('mười')
        if u == 5: o.append('lăm')
        elif u: o.append(D[u])
    elif u: o.append(('linh ' if (h or full) else '') + D[u])
    return ' '.join(o)
def num(n):
    if n == 0: return 'không'
    gs = []; 
    while n: gs.append(n % 1000); n //= 1000
    U = ['', 'nghìn', 'triệu', 'tỷ']; o = []
    for i in range(len(gs) - 1, -1, -1):
        if gs[i] == 0: continue
        o.append((r3(gs[i], i != len(gs) - 1) + ' ' + U[i]).strip())
    return ' '.join(o)
def tok(m):
    s = m.group(0)
    if ',' in s:
        a, b = s.split(','); return num(int(a)) + ' phẩy ' + ' '.join(D[int(c)] for c in b)
    if len(s) > 1 and s[0] == '0': return ' '.join(D[int(c)] for c in s)
    return num(int(s))
def tts_text(s):
    s = s.replace('"', '').replace('…', '.')
    s = s.replace('111/2025/QH15', 'một trăm mười một năm hai nghìn không trăm hai mươi lăm Quốc hội khóa mười lăm')
    s = s.replace('05/2026/TT-NHNN', 'số không năm năm hai nghìn không trăm hai mươi sáu của Ngân hàng Nhà nước')
    for a, b in [('G hai mươi','G hai mươi'),('SWIFT', 'Sờ-uýp'), ('BIC', 'bi ai xi'), ('IBAN', 'ai-ban'), ('gpi', 'gi pi ai'), ('CIPS', 'xi ai pi ét'), ('SPFS', 'ét pi ép ét'), ('nostro', 'nốt-sờ-rô'), ('vostro', 'vốt-sờ-rô'), ('Brúc-xen', 'Brúc-xen'), ('Brazil', 'Bra-din'), ('Belarus', 'Bê-la-rút'), ('Napas', 'Na-pát'), ('Vietcombank', 'Việt-com-banh'), ('B F T V V N V X', 'bê ép tê vê vê en vê ếch'), ('V N', 'vê en'), ('QR', 'kiu a'), ('Business Identifier Code', 'Bi-dơ-nịt Ai-đen-ti-phai-ơ Cốt'), ('International Bank Account Number', 'In-tơ-nát-sơ-nồ Banh Ơ-cao Năm-bơ'), ('Cross-Border Interbank Payment System', 'Crót Boóc-đơ In-tơ-banh Pây-mần Sít-tơm'), ('correspondent banking', 'co-rét-spon-đần banh-king'), ('polymer', 'pô li mơ'), ('cotton', 'cốt tơn'), ('Bretton Woods', 'Brét-tơn Út'), ('Zimbabwe', 'Dim-ba-bu-ê'), ('Richard Nixon', 'Ri-chớt Níc-xơn'), ('ATM', 'ây ti em'), ('Bác Hồ', 'Bác Hồ'), ('Silicon Valley Bank', 'Si-li-côn Va-li Banh'), ('SVB', 'ét vê bê'), ('Bank Run', 'Banh Răn'), ('Lender of Last Resort', 'Len-đờ óp Lát Rét-zợt'), ('Northern Rock', 'Nó-then Rốc'), ('USD', 'đô la Mỹ'), ('%', ' phần trăm'), ('California', 'Ca-li-phoóc-ni-a')]:
        s = s.replace(a, b)
    s = re.sub(r'\d+(?:,\d+)?', tok, s)
    return re.sub(r'\s+', ' ', s).strip()

beats = []; bid = 0
for P in parts:
    for pi, para in enumerate(P['paras']):
        sents = []
        for s in split_sentences(para): sents += chop(s)
        merged = []; i = 0
        while i < len(sents):
            s = sents[i]
            if nw(s) < 4 and i + 1 < len(sents): sents[i + 1] = s + ' ' + sents[i + 1]; i += 1; continue
            merged.append(s); i += 1
        for j, s in enumerate(merged):
            bid += 1
            beats.append({'id': bid, 'part': P['part'], 'part_title': P['title'], 'para': pi, 'para_end': j == len(merged) - 1, 'text': s.replace('“', '').replace('”', ''), 'tts': tts_text(s), 'words': nw(s)})
json.dump(beats, open('beats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# Kaggle voice job: LINES embedded (re-run this script after any script change)
tpl = open('../ep02/voice/run.py', encoding='utf-8').read()
tpl = re.sub(r'^LINES = .*$', lambda m: 'LINES = ' + json.dumps([b['tts'] for b in beats], ensure_ascii=False), tpl, count=1, flags=re.M)
open('voice/run.py', 'w', encoding='utf-8').write(tpl)
json.dump({"id": "minchill/sdt-ep09-voice", "title": "sdt ep09 voice", "code_file": "run.py", "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True}, open('voice/kernel-metadata.json', 'w'))
tot = sum(b['words'] for b in beats)
print('beats', len(beats), 'words', tot, 'est min', round((tot / 3.4 + len(beats) * 0.35) / 60, 1))
for P in parts: print(' part', P['part'], 'beats', [b['id'] for b in beats if b['part'] == P['part']][0], '-', [b['id'] for b in beats if b['part'] == P['part']][-1])
