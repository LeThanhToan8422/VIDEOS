"""Narration on this machine (CPU, VieNeu "Hải Đăng"), same output as the Kaggle job: build/<ep>/wavs/bNNN.wav, then timeline.
usage (from repo root): python -X utf8 studio/tools/tts_local.py ep33 ep34 ...   Existing wavs are skipped (resumable)."""
import json, sys, os, re, ctypes, subprocess, pathlib
from vieneu import Vieneu

os.chdir(pathlib.Path(__file__).resolve().parents[2])
if os.name == 'nt':   # below-normal priority so a running render keeps the CPU
    k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p; k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)
v = Vieneu()
for ep in sys.argv[1:]:
    run = open(f'episodes/{ep}/voice/run.py', encoding='utf-8').read()
    lines = json.loads(re.search(r'^LINES = (.*)$', run, re.M)[1])   # same text the Kaggle job reads
    out = pathlib.Path(f'build/{ep}/wavs'); out.mkdir(parents=True, exist_ok=True)
    for i, t in enumerate(lines, 1):
        p = out/f'b{i:03d}.wav'
        if p.exists(): continue
        for attempt in range(3):
            try:
                a = v.infer(t, voice='Hải Đăng'); break
            except Exception as e:
                print('retry', ep, i, repr(e)[:120], flush=True)
        else:
            sys.exit(f'{ep}: line {i} failed')
        tmp = out/f'_b{i:03d}.wav'; v.save(a, str(tmp)); os.replace(tmp, p)
        if i % 20 == 0: print(ep, i, '/', len(lines), flush=True)
    subprocess.run([sys.executable, '-X', 'utf8', 'studio/tools/timeline_ep.py', ep], check=True)
    print('OK', ep, flush=True)
