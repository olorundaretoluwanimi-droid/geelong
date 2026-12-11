#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 3, "The Last 11 Days of Ford Australia's First Factory" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code; E-flat major / C minor, 72 BPM; one score at a time): one short tune in each era's colour —
  1920s dance band for the wool store, clarinet for the letter, a far horn in minor for 1943, flute and harp for Norlane, a piano pulse for the
  engines, sparse minor piano for 2013, solo piano for the last day, horn and strings for now, piano under the credits.
Sound marks (synthesised): split-flap clatter with a soft tick; a time clock punching the card; a very quiet engine-line hum under the countdown
  that thins each chapter and stops dead at the last engines; the Works Town ident; shutter, paper, stamp; room tone.
Balance: narration lines levelled alike; score evened (−4/+3 dB) and ducked under the voice; nothing jumps out."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
from scipy.signal import fftconvolve
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(55); np.random.seed(55)
BPM = 72; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'Eb': ('Eb2', ['G3', 'Bb3', 'Eb4']), 'Cm': ('C2', ['G3', 'C4', 'Eb4']), 'Ab': ('Ab1', ['Ab3', 'C4', 'Eb4']), 'Bb': ('Bb1', ['F3', 'Bb3', 'D4']),
      'Fm': ('F1', ['F3', 'Ab3', 'C4']), 'G': ('G1', ['G3', 'B3', 'D4'])}
TUNE = [(0, 'Eb4', 1), (1, 'G4', 1), (2, 'Bb4', 2), (4, 'C5', 1), (5, 'Bb4', 1), (6, 'G4', 2), (8, 'Ab4', 1), (9, 'G4', 1), (10, 'F4', 2), (12, 'Eb4', 3)]
TUNE_MIN = [(0, 'C4', 1), (1, 'Eb4', 1), (2, 'G4', 2), (4, 'Ab4', 1), (5, 'G4', 1), (6, 'Eb4', 2), (8, 'F4', 1), (9, 'Eb4', 1), (10, 'D4', 2), (12, 'C4', 3)]
TUNE_CH = ['Eb', 'Cm', 'Bb', 'Eb']; TUNE_CH_MIN = ['Cm', 'Ab', 'Bb', 'Cm']
OV = {}; GRID = [0.0]; REC = [False]
def C_(t, ch): k = int(round(t * 10)); return OV.get(k, OV.get(k - 1, OV.get(k + 1, ch)))
def EE(*a, **k):
    if REC[0]: E(*a, **k)
def tune(t0, inst, v=.45, g=.2, pan=0, tr=0, minor=False):
    g0 = GRID[0]; kb = max(0, int(np.ceil((t0 - g0 - .05) / BAR))); t0 = g0 + kb * BAR
    for j, ch in enumerate(TUNE_CH_MIN if minor else TUNE_CH): OV[int(round((t0 + j * BAR) * 10))] = ch
    for b, p, n in (TUNE_MIN if minor else TUNE): EE(t0 + b * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g)
    return t0
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; NAMES = ['wad', 'd11', 'd10', 'd8', 'd7', 'd5', 'd3', 'd0', 'now']
spans = [('hook', 0.0, title['t0'])] + [(NAMES[i], s['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else DUR) for i, s in enumerate(tags)]
PROG = ['Eb', 'Cm', 'Ab', 'Bb']; PROG_M = ['Cm', 'Ab', 'Fm', 'G']
def band(a, b):   # a light 1920s dance band: tuba two-beat, banjo-like piano offbeats
    for t, i in bars_in(a, b):
        ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
        EE(t, 'tuba_stac', low(bb), BEAT * .6, .36, 0, .13); EE(t + 2 * BEAT, 'tuba_stac', oc(cc[0], -1), BEAT * .6, .32, 0, .11)
        for k in (1, 3): [EE(t + k * BEAT, 'piano', p, BEAT * .35, .2, .15, .05) for p in cc]
def pads(a, b, prog, inst='cellos', v=.26, g=.085, piano=True):
    for t, i in bars_in(a, b):
        ch = C_(t, prog[i % len(prog)]); bb, cc = CH[ch]; EE(t, inst, low(bb), BAR + .3, v, -.2, g, attack=1.0)
        if piano: EE(t, 'piano', low(bb)[:-1] + '2', BAR, .22, 0, .08); EE(t + 2 * BEAT, 'piano', cc[2], BEAT * 1.6, .18, .2, .06)
VW = lambda i: VO[i]['t']
HUM = []   # (start, end, level) of the very quiet engine-line hum
for PASS in (0, 1):
  REC[0] = bool(PASS); ev.clear(); HUM.clear()
  for idx, (name, a, b) in enumerate(spans):
    m0 = a + 3.2 if name != 'hook' else VW('h01') + .2
    GRID[0] = m0
    if name == 'hook':
        pads(m0, VW('h04') - .2, PROG_M, piano=False)
        GRID[0] = VW('h05') - .1; pads(GRID[0], title['t0'] - .8, PROG_M)
        HUM.append((0.0, VW('h03') + 2.4, 1.0))
    elif name == 'wad':
        for t, i in bars_in(m0, b - .5):
            EE(t, 'contrabass', 'C2', BAR + .3, .26, 0, .08, attack=1.2); EE(t, 'cellos', 'G2', BAR + .3, .22, -.2, .07, attack=1.2)
            for k, p in enumerate(['C3', 'G3', 'D4', 'Eb4'] if i % 2 == 0 else ['C3', 'G3', 'C4', 'D4']): EE(t + k * BEAT * .75, 'harp', p, BEAT * 3, .28, .2, .09)
    elif name == 'd11':   # light 1920s brass for the wool store
        band(m0, b - .5); tune(m0 + BAR, 'trumpet_mute', v=.46, g=.14, pan=.1); tune(m0 + BAR * 6, 'clarinet', v=.4, g=.12, pan=-.1)
    elif name == 'd10':   # the letter: clarinet and piano, warm
        pads(m0, b - .5, PROG, inst='violas', v=.2, g=.05); tune(m0 + BAR * 2, 'clarinet', v=.4, g=.13); tune(m0 + BAR * 8, 'flute', v=.36, g=.1)
    elif name == 'd8':    # 1943: held low strings, a horn far off
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Cm', 'Ab', 'Cm', 'G'][i % 4]); bb, cc = CH[ch]
            EE(t, 'contrabass', low(bb), BAR + .3, .26, 0, .08, attack=1.0); EE(t, 'cellos', cc[0][:-1] + '3', BAR + .3, .24, -.2, .07, attack=1.0)
        tune(m0 + BAR * 2, 'horn', v=.34, g=.1, tr=-1, minor=True)
    elif name == 'd7':    # Norlane: warmer strings and harp
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            for k, p in enumerate([low(bb)[:-1] + '3'] + cc): EE(t + k * BEAT * .5, 'harp', p, BEAT * 2.5, .26, .2, .08)
            EE(t, 'violas', cc[1], BAR + .3, .2, -.2, .05, attack=1.0); EE(t, 'cellos', low(bb), BAR + .3, .22, -.25, .06, attack=1.0)
        tune(m0 + BAR * 2, 'flute', v=.38, g=.11, pan=-.1); tune(m0 + BAR * 10, 'violas', v=.34, g=.08, pan=.1)
    elif name == 'd5':    # the heart stays: a steady piano pulse
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            for k in range(8): EE(t + k * BEAT / 2, 'piano', cc[k % 3], BEAT * .4, .17, .15, .045)
            EE(t, 'cellos', low(bb), BAR + .3, .24, -.2, .07, attack=.8)
        tune(m0 + BAR * 4, 'horn', v=.36, g=.1, tr=-1)
    elif name == 'd3':    # 2013: sparse piano and cellos, minor
        pads(m0, b - .5, PROG_M); tune(m0 + BAR * 4, 'clarinet', v=.32, g=.09, minor=True)
    elif name == 'd0':    # the last day: solo piano; it stops at the last engines, comes back for the screen
        f3, f4 = VW('f03'), VW('f04')
        for t, i in bars_in(m0, f3 - .3):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]; EE(t, 'piano', low(bb)[:-1] + '2', BAR * 1.3, .22, 0, .08)
            if i % 2 == 0: EE(t + 2 * BEAT, 'piano', cc[2], BEAT * 2.5, .18, .15, .06)
        GRID[0] = f4 - .2; pads(GRID[0], b - .5, PROG_M, inst='violas', v=.2, g=.05)
        tune(VW('f06'), 'piano', v=.3, g=.11, minor=True)
        HUM.append((a + 1.0, f3 + .9, .35))   # thinner each chapter; stops dead at the last engines
    elif name == 'now':
        GRID[0] = m0; pads(m0, VW('z01') - .6, PROG, inst='cellos', v=.24, g=.07)
        tune(VW('m06') - .5, 'horn', v=.38, g=.12, tr=-1)
        GRID[0] = VW('z01') - .3
        for t, i in bars_in(GRID[0], endcard['t0'] - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]; EE(t, 'piano', low(bb)[:-1] + '2', BAR, .22, 0, .08); EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 1.5, .18, .2, .06)
        tune(VW('z02'), 'clarinet', v=.36, g=.11)
        te = endcard['t0'] + 2.0; GRID[0] = te; tune(te, 'piano', v=.34, g=.14)
        for p in ('Eb2', 'Bb3', 'Eb4', 'G4'): EE(te + 16 * BEAT, 'piano', p, 7, .28, .1, .1)
    if name in ('d11', 'd10', 'd8', 'd7', 'd5', 'd3'): HUM.append((a + .3, b - .3, [1, .85, .7, .6, .5, .42][['d11', 'd10', 'd8', 'd7', 'd5', 'd3'].index(name)]))

bounds = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in bounds:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0           # the cold open's music stops dead at the title
for s in tags:                                                                           # each chapter: the music breathes out into the tag
    i0, i1 = int((s['t0'] - 1.2) * SR), int((s['t0'] - .05) * SR)
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]

# ── sound marks and foley ──
fx = np.zeros((N, 2), np.float32)
def distance(y, wet=.5):
    ir = np.zeros(int(SR * 2.4)); ir[0] = 1
    for d, g in [(.03, .45), (.061, .32), (.1, .25), (.55, .14), (1.1, .08)]: ir[int(d * SR)] += g
    r = np.random.default_rng(3); ir[int(.2 * SR):] += .04 * r.standard_normal(len(ir) - int(.2 * SR)) * np.exp(-np.arange(len(ir) - int(.2 * SR)) / SR / .6)
    return lp(fftconvolve(y, ir)[:len(y) + int(SR * 2.4)], 1800)
def ship_horn(d=3.2):   # a liner's horn far off across the water: two low tones, a beat between them
    t = np.arange(int(d * SR)) / SR; e = np.clip(t / .25, 0, 1) * np.clip((d - .6 - t) / .5, 0, 1)
    y = sum(a * np.sign(np.sin(2 * np.pi * f * t)) * .3 + a * np.sin(2 * np.pi * f * t) for f, a in [(98, 1), (123.5, .7)])
    z = distance(lp(y, 700) * e); return (z / np.abs(z).max() * .3).astype(np.float32)
def siren(d=6.0):   # the works siren winding up and down, far off
    t = np.arange(int(d * SR)) / SR; up = 1 - np.exp(-t / .7); dn = np.where(t < 3.0, 1, np.cos(np.clip((t - 3.0) / 2.6, 0, 1) * np.pi / 2) ** 2)
    f0 = 110 + 260 * up * dn; ph = 2 * np.pi * np.cumsum(f0) / SR; y = sum((1 / k) * np.sin(k * ph) for k in range(1, 7)) * up * dn
    z = distance(lp(y, 1300)); return (z / np.abs(z).max() * .25).astype(np.float32)
def clink(v=1.0):   # the brass tag catching on its nail
    n = int(1.2 * SR); tt = np.arange(n) / SR; r = np.random.default_rng(7); s = np.zeros(n)
    for f, a, dc in [(1870, 1.0, .5), (3240, .7, .34), (4960, .5, .24), (6710, .3, .16), (2410, .35, .4)]: s += a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt / dc)
    s += 1.4 * hp(r.standard_normal(n), 3000) * np.exp(-tt / .004); return (s / np.abs(s).max() * v).astype(np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def flaps(n=6, v=1.0):   # split-flap cells turning: a run of small dry clacks
    d = n * .055 + .2; y = np.zeros(int(d * SR)); r = np.random.default_rng(5)
    for k in range(n):
        c = hp(noise(.03), 1800) * env_exp(.03, .004) * (.6 + .4 * r.random()); i0 = int((k * .055 + r.random() * .01) * SR); y[i0:i0 + len(c)] += c[:len(y) - i0]
    return (y / (np.abs(y).max() + 1e-9) * v).astype(np.float32)
def punch(v=1.0):   # a time clock stamping a card: a soft mechanical ka-chunk
    a_ = thump(.35, 120); b_ = hp(noise(.04), 1500) * env_exp(.04, .006); y = np.zeros(int(.5 * SR)); y[:len(a_)] += a_[:len(y)] * .8; i0 = int(.06 * SR); y[i0:i0 + len(b_)] += b_ * .5
    return (y / (np.abs(y).max() + 1e-9) * v).astype(np.float32)
def hum(d, lev):   # the engine line, very far off and very quiet: a low steady tone with a slow pulse (kept well under everything)
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * tt) for f, a in [(55, 1), (110, .35), (165, .12)]) * (.8 + .2 * np.sin(2 * np.pi * .45 * tt))
    y = lp(y + .15 * lp(brown(d)[:n], 200), 400); fade = np.minimum(1, np.minimum(tt / 2.0, (d - tt) / 1.5)); fade[-int(.06 * SR):] = 0
    return (y / (np.abs(y).max() + 1e-9) * fade * lev).astype(np.float32)
for a_, b_, lv in HUM:
    if b_ - a_ > 3: hh = hum(b_ - a_, lv); add(fx, hh, a_, .022, -.1); add(fx, hh, a_, .022, .1)
for c in CU['cues']:
    if c['k'] == 'flap': add(fx, flaps(7, .5), c['t'], .07, .15); add(fx, clink(.3), c['t'] + .45, .015, 0)   # the countdown flips, a soft tick
    elif c['k'] == 'punch': add(fx, punch(.6), c['t'], .1, .1)
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
out = mus * 14.0 + fx * .7 + voc
if os.environ.get('STEM'): sf.write(os.path.join(D, 'out/stem_bed.wav'), (mus * 14.0 + fx * .7).astype(np.float32), SR)
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * 14)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
