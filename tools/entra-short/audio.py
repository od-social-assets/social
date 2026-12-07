"""Original score + SFX for the Entra permissions Short, synced to cues.json. Mix with Juniper VO, music ducked, -14 LUFS."""
import json, wave, subprocess
import numpy as np
SR = 48000
C = json.load(open('cues.json')); DUR = C['END']; N = int(DUR * SR)
rng = np.random.default_rng(7)
tt = lambda n: np.arange(n) / SR
def note(n):
    names = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
    return 440 * 2 ** ((names[n[:-1]] + 12 * (int(n[-1]) + 1) - 69) / 12)
def place(buf, sig, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(sig) <= 0: return
    s = sig if sig.ndim == 2 else np.stack([sig, sig], 1)
    j = min(len(buf), i + len(s)); buf[max(i, 0):j] += s[max(0, -i):j - i] * g
def lp(x, fc):  # one-pole lowpass
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)
def hp(x, fc): return x - lp(x, fc)
def noise(n): return rng.standard_normal(n)

# ---------- instruments ----------
def guitar(freq, dur, mute=False):
    n = int(dur * SR); t = tt(n); x = np.zeros(n)
    for f in (freq, freq * 1.4983, freq * 2):  # power chord: root, fifth, octave
        for d in (-0.006, 0.006):
            ph = (t * f * (1 + d)) % 1; x += 2 * ph - 1
    x = np.tanh(x * (3.5 if not mute else 2.5)) ; x = lp(x, 2600 if not mute else 900); x = hp(x, 90)
    env = np.minimum(1, t / 0.004) * (np.exp(-t / 0.09) if mute else np.clip(1 - t / (dur + 0.02), 0, 1) ** 0.4)
    return x * env * 0.32
def bass(freq, dur):
    n = int(dur * SR); t = tt(n); x = np.tanh(2 * np.sin(2 * np.pi * freq * t) + 0.5 * (2 * ((t * freq) % 1) - 1))
    return lp(x, 500) * np.minimum(1, t / .005) * np.exp(-t / 0.5) * 0.5
def kick():
    n = int(.45 * SR); t = tt(n); f = 48 + 120 * np.exp(-t / .028)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16) + .25 * noise(n) * np.exp(-t / .004)) * .9
def snare():
    n = int(.35 * SR); t = tt(n)
    return (hp(noise(n), 1200) * np.exp(-t / .09) * .55 + np.sin(2 * np.pi * 190 * t) * np.exp(-t / .05) * .5) * .8
def hat(o=False):
    n = int((.2 if o else .05) * SR); return hp(noise(n), 7000) * np.exp(-tt(n) / (.06 if o else .012)) * .25
def crash():
    n = int(2.2 * SR); return hp(noise(n), 4000) * np.exp(-tt(n) / .7) * .35

# ---------- SFX ----------
def whoosh(d=.35, up=True):
    n = int(d * SR); t = tt(n); x = noise(n); env = np.sin(np.pi * t / d) ** 2
    from scipy.signal import lfilter
    out = np.zeros(n); seg = 480
    for i in range(0, n, seg):
        fc = 300 + 5000 * ((i / n) if up else 1 - i / n); out[i:i + seg] = lp(x[i:i + seg], fc)
    return hp(out, 150) * env * .5
def impact():
    n = int(1.4 * SR); t = tt(n); f = 40 + 90 * np.exp(-t / .05)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .45) * .9 + lp(noise(n), 2500) * np.exp(-t / .12) * .5
def riser(d):
    n = int(d * SR); t = tt(n); f = 200 + 1400 * (t / d) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .15 + hp(noise(n), 2000) * .12) * (t / d) ** 2
def tickfx():
    n = int(.06 * SR); t = tt(n); return np.sin(2 * np.pi * 2400 * t) * np.exp(-t / .012) * .4
def ding():
    n = int(.6 * SR); t = tt(n); return (np.sin(2 * np.pi * 1568 * t) + .5 * np.sin(2 * np.pi * 2349 * t)) * np.exp(-t / .18) * .18
def pop():
    n = int(.12 * SR); t = tt(n); f = 900 * np.exp(-t / .03) + 200; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .04) * .35
def click():
    n = int(.05 * SR); return hp(noise(n), 3000) * np.exp(-tt(n) / .006) * .6
def swipe():
    n = int(.22 * SR); t = tt(n); return hp(noise(n), 2500) * np.sin(np.pi * t / .22) * .22
def shimmer():
    n = int(2.5 * SR); t = tt(n); x = sum(np.sin(2 * np.pi * note(p) * t) for p in ['E5', 'B5', 'E6', 'G#6'])
    return x * np.minimum(1, t / .05) * np.exp(-t / .8) * .06

music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
K, S, Hh, Ho = kick(), snare(), hat(), hat(True)
BPM = 120; B = 60 / BPM; E = B / 2
riff = ['E2', 'E2', 'G2', 'E2', 'A2', 'E2', 'G2', 'D2']  # 8th-note chug pattern root per bar position
def band(t0, t1, half=False, intro=False):
    i = 0; t = t0
    while t < t1 - 1e-6:
        pos = i % 16; r = riff[(i // 2) % 8]
        if intro:
            place(music, guitar(note(r), E * .9, mute=True), t, .55 * min(1, (t - t0 + .5) / (t1 - t0)))
            if pos % 2 == 0: place(music, Hh, t, .5)
        else:
            mute = (pos % 4) != 0
            place(music, guitar(note(r), E * (0.9 if mute else 1.9), mute=mute), t, .8)
            if pos % 2 == 0: place(music, bass(note(r) / 2 * 2, E * 1.8), t, .8)
            if not half:
                if pos % 4 == 0: place(music, K, t, .9)
                if pos % 8 == 4: place(music, S, t, .85)
                if pos in (14,): place(music, K, t, .7)
                place(music, Hh, t, .45 if pos % 2 else .6)
            else:
                if pos % 8 == 0: place(music, K, t, .8)
                if pos % 16 == 8: place(music, S, t, .8)
                if pos % 4 == 2: place(music, Ho, t, .35)
        i += 1; t += E

band(0.0, C['l3read'], intro=True)
place(music, riser(1.6), C['l3read'] - 1.6, 1)
band(C['l3read'], C['l6'] - 0.1)
place(music, crash(), C['l3read'], 1)
band(C['l6ro'], C['l8'])
place(music, crash(), C['l6ro'], 1)
band(C['l8'], C['l9'], half=True)
place(music, crash(), C['l8'], .7)
# final hit: big chord ring-out
for p in ('E2', 'E3'): place(music, guitar(note(p), 3.5), C['l9'], .9)
place(music, K, C['l9'], 1); place(music, crash(), C['l9'], 1.1); place(music, bass(note('E1'), 3), C['l9'], 1)

# SFX
for h in (C['l3read'], C['l4four'], C['l6ro']): place(sfx, impact(), h, .8)
place(sfx, riser(0.9), C['l6ro'] - 0.9, .9)
for t in (C['l1'] + .75, C['l1b'], C['l1b'] + .35, C['l2'], C['l2'] + .3, C['l2'] + .65, C['l3'], C['l6'], C['l7'], C['l7'] + .55, C['l8'], C['l8'] + .3):
    place(sfx, whoosh(.25), t - .18, .55); place(sfx, pop(), t, .5)
for k in range(4): place(sfx, tickfx(), C['l4four'] - .6 + k * .15, .9)
for t in (C['p1'], C['p2'], C['p3'], C['p4']):
    place(sfx, whoosh(.3), t - .2, .7); place(sfx, ding(), t + .2, 1)
for k in ('w_email', 'w_files', 'w_cal', 'w_teams'): place(sfx, pop(), C[k] - .05, .4); place(sfx, swipe(), C[k] + .2, .9)
place(sfx, whoosh(.4), C['l8b'] - .3, .6); place(sfx, whoosh(.3, False), C['l7b'] - .2, .5)
place(sfx, click(), C['w_rev2'], 1); place(sfx, ding(), C['w_rev2'] + .1, .8)
place(sfx, shimmer(), C['l9'], 1); place(sfx, pop(), C['l9t'], .6)
place(sfx, whoosh(.5), 0.05, .5)

def wav(name, x):
    x = np.clip(x, -1, 1); w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
m = music / (np.abs(music).max() + 1e-9) * .8; s = sfx / (np.abs(sfx).max() + 1e-9) * .7
wav('music.wav', m); wav('sfx.wav', s)
print('ok', DUR)
