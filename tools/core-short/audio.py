"""WP3 Short sound: one ElevenLabs Music v2.5 bed (hard rock, 120 BPM) arranged with gain and filter moves, plus synced SFX. WORK holds bed.mp3 (ElevenLabs flow O0Dh4JAhl359GvaPPezW); writes WORK/mix.wav."""
import os, json, subprocess
D = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ['WORK']
src = open(os.path.join(D, '..', 'entra-short', 'audio.py')).read()
cwd = os.getcwd(); os.chdir(D); exec(src[:src.index('music = np.zeros')]); os.chdir(cwd)   # shared instruments
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', WORK + '/bed.mp3', '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', WORK + '/bed.wav'], check=True)
w = wave.open(WORK + '/bed.wav'); bed = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768
m = np.zeros((N, 2)); n = min(N, len(bed)); m[:n] = bed[:n]
muf = np.stack([lp(lp(m[:, i], 1100), 1600) for i in (0, 1)], 1) * 1.5
tt_ = np.arange(N) / SR
def curve(pts):  # piecewise linear automation
    return np.interp(tt_, [p[0] for p in pts], [p[1] for p in pts])[:, None]
e = .012
gate = [(0, 0), (.012, .8), (.2, 1)]
for a, b in ((.45, .98), (1.95, 2.48), (3.45, 3.98), (19.45, 19.98), (26.45, 26.98)): gate += [(a, 1), (a + e, 0), (b, 0), (b + e, 1)]  # stop-time holes
wet = curve([(0, 0), (3.98, 0), (4, 1), (11.9, 1), (12, .6), (15.5, .4), (15.98, 0), (DUR, 0)])   # muffled under the staff list, opens up at 16 s
level = curve([(0, .95), (4, .8), (15.9, .85), (16, 1), (27, 1), (27.4, .8), (43.3, .8), (43.5, 1), (DUR, 1)])
music = (m * (1 - wet) + muf * wet) * curve(gate) * level
sfx = np.zeros((N, 2)); K, CR = kick(), crash()
place(sfx, impact(), .03, .3)
for t in (C['a2'], C['e1'], C['f1'], C['g2'], C['j1']): place(sfx, impact(), t, .8)
for k in ('b1', 'c1', 'd1', 'g1', 'h1', 'i1', 'i2', 'j1'): place(sfx, whoosh(.3), C[k] - .18, .7)
place(sfx, swipe(), C['a2'] + .5, 1); place(sfx, pop(), C['a2'] + .55, .6)
for i in range(7): place(sfx, tickfx(), C['b1'] + .55 + i * .07, .7)
for i in range(4): place(sfx, pop(), C['c1'] + .25 + i * .5, .9); place(sfx, whoosh(.18), C['c1'] + .15 + i * .5, .4)
place(sfx, ding(), C['d2'] + .2, 1.6); place(sfx, swipe(), C['e1'] + .95, 1)
for k in ('w1', 'w2', 'w3', 'w4'): place(sfx, swipe(), C[k], .9); place(sfx, pop(), C[k] + .3, .9)
place(sfx, riser(1.3), C['e1'] - 1.3, 1); place(sfx, riser(1.3), C['g1'] - 1.3, 1); place(sfx, CR, C['e1'], .6); place(sfx, CR, C['g1'], .6)
for i in range(6): place(sfx, tickfx(), C['h2'] + i * .35, 1)
place(sfx, click(), C['i2'] + .6, 1.4); place(sfx, whoosh(.35, False), C['i2'] + 1.15, .9); place(sfx, shimmer(), C['j1'], 1.2)
def wav(nm, x):
    x = np.clip(x, -1, 1); o = wave.open(f'{WORK}/{nm}', 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype(np.int16).tobytes()); o.close()
fade = np.ones(N); k = int(.8 * SR); fade[-k:] = np.linspace(1, 0, k) ** 1.5
wav('music.wav', music / np.abs(music).max() * .8 * fade[:, None]); wav('sfx.wav', sfx / np.abs(sfx).max() * .7 * fade[:, None])
f = (f"[0:a]volume=0.75[m];[1:a]volume=0.5[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.7[x];[x]loudnorm=I=-14.3:TP=-2.5:LRA=11,aresample=48000,alimiter=limit=0.72:level=0,atrim=0:{DUR}[o]")
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', WORK + '/music.wav', '-i', WORK + '/sfx.wav', '-filter_complex', f, '-map', '[o]', WORK + '/mix.wav'], check=True)
