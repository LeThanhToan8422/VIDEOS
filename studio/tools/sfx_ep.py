"""Synthesise drums, horn, sea, fire, pads... for an episode from episodes/<ep>/sfx.json (cues in beat ids) -> build/<ep>/sfx.wav.
usage (repo root): python studio/tools/sfx_ep.py ep01_bd1288
Nothing is downloaded: everything is generated with numpy (deterministic)."""
import json, sys, os, wave
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
EP = sys.argv[1]; SR = 48000
TL = json.load(open(f'build/{EP}/timeline.json', encoding='utf-8')); total = TL['total']
start = {b['id']: b['start'] for b in TL['beats']}; end = {b['id']: b['end'] for b in TL['beats']}
cues = json.load(open(f'episodes/{EP}/sfx.json', encoding='utf-8'))['cues']
N = int(total * SR); out = np.zeros(N, dtype=np.float64); rng = np.random.default_rng(7)
def add(sig, t0, g=1.0):
    i = int(t0 * SR); 
    if i >= N: return
    j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * g
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, fc):  # one-pole low-pass
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s = (1 - a) * v + a * s; y[i] = s
    return y
def lp_fast(x, fc, passes=1):
    from numpy.fft import rfft, irfft
    X = rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / fc) ** 4); return irfft(X, len(x))
def hp_fast(x, fc):
    from numpy.fft import rfft, irfft
    X = rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= (f / fc) ** 2 / (1 + (f / fc) ** 2); return irfft(X, len(x))
def drum(g=1.0):
    t = tt(0.9); f = 46 + 70 * np.exp(-t * 22); ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 5.2); click = lp_fast(rng.standard_normal(len(t)), 900) * np.exp(-t * 60) * 0.9
    return (body + click) * g * 0.9
def knock(g=1.0):
    t = tt(0.25); return (np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28) + lp_fast(rng.standard_normal(len(t)), 2500) * np.exp(-t * 70) * 0.8) * g * 0.7
def horn(dur, g=1.0):
    t = tt(dur); f = 116 * (1 + 0.015 * np.sin(2 * np.pi * 5 * t)) * (0.97 + 0.03 * np.minimum(1, t / 0.6))
    ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k for k in range(1, 9))
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.8) ; return lp_fast(x, 900) * env * g * 0.5
def crash(g=1.0):
    t = tt(1.1); n = rng.standard_normal(len(t)); return (lp_fast(n, 1800) * np.exp(-t * 7) * 1.2 + np.sin(2 * np.pi * 62 * t) * np.exp(-t * 6)) * g * 0.8
def boom(g=1.0):
    t = tt(3.0); f = 40 + 40 * np.exp(-t * 8); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 1.6) + lp_fast(rng.standard_normal(len(t)), 600) * np.exp(-t * 3) * 0.7) * g * 1.0
CH = {'dark': [55, 82.41, 110, 130.81], 'hero': [146.83, 220, 293.66, 369.99, 440]}
def pad(dur, chord, g=1.0, ramp=2.0):
    t = tt(dur); x = np.zeros(len(t))
    for i, f in enumerate(CH[chord]):
        for d in (-0.4, 0.4):
            ph = 2 * np.pi * (f + d) * t + i; x += (np.sin(ph) + 0.3 * np.sin(2 * ph)) / (1 + i * 0.3)
    env = np.minimum(1, t / ramp) * np.minimum(1, (dur - t) / ramp); return x * env * g * 0.07
def sea(dur, g=1.0):
    t = tt(dur); n = lp_fast(rng.standard_normal(len(t)), 700); lfo = 0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * t + 1) * np.sin(2 * np.pi * 0.07 * t)
    return n * lfo * np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.5) * g * 0.35
def crackle(dur, g=1.0):
    t = tt(dur); x = np.zeros(len(t)); k = int(dur * 38)
    for p in rng.uniform(0, dur - 0.05, k):
        i = int(p * SR); L = int(rng.uniform(0.004, 0.02) * SR); x[i:i + L] += rng.standard_normal(L) * np.hanning(L) * rng.uniform(0.3, 1)
    return hp_fast(x, 1500) * np.minimum(1, t / 0.4) * g * 0.5 + lp_fast(rng.standard_normal(len(t)), 500) * 0.04 * g
def swell(dur, g=1.0):
    t = tt(dur); x = np.zeros(len(t))
    for f in CH['hero'] + [f * 2 for f in CH['hero'][:3]]:
        ph = 2 * np.pi * f * t; x += np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
    return x * (t / dur) ** 2.2 * g * 0.05

for c in cues:
    ty = c['type']; g = c.get('gain', 1.0)
    if 'beat' in c:
        t0 = start[c['beat']] + c.get('t', 0)
        if ty == 'knock':
            for k in range(c.get('count', 1)): add(knock(g), t0 + k * c.get('every', 0.75))
        elif ty == 'crash': add(crash(g), t0)
        elif ty == 'boom': add(boom(g), t0)
        elif ty == 'horn': add(horn(c.get('dur', 2.0), g), t0)
    else:
        a, b = start[c['from']], end[c['to']]
        if ty == 'drum':
            t = a
            while t < b: add(drum(g), t); t += c['every']
        elif ty == 'bed': add(pad(b - a, c['chord'], g, c.get('ramp', 2.0)), a)
        elif ty == 'sea': add(sea(b - a, g), a)
        elif ty == 'crackle': add(crackle(b - a, g), a)
        elif ty == 'swell': add(swell(b - a, g), a)
pk = np.max(np.abs(out)) or 1; out = out / pk * 0.85
w = wave.open(f'build/{EP}/sfx.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
print('sfx.wav', round(total, 1), 's')
