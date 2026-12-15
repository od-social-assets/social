"""Score and SFX for the Teams/Outlook/Copilot Short, synced to cues.json, mixed under the voiceover. WORK holds vo.mp3; writes WORK/mix.wav."""
import os, json, subprocess
D = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ['WORK']
src = open(os.path.join(D, '..', 'entra-short', 'audio.py')).read()
cwd = os.getcwd(); os.chdir(D); exec(src[:src.index('music = np.zeros')]); os.chdir(cwd)   # shared instruments
music = np.zeros((N, 2)); sfx = np.zeros((N, 2)); K, S, Hh, Ho, CR = kick(), snare(), hat(), hat(True), crash()
E8 = .25; riff = ['E2', 'E2', 'G2', 'E2', 'A2', 'E2', 'G2', 'D2']
def band(t0, t1, mode):
    i, t = 0, t0
    while t < t1 - .05:
        p = i % 16; r = riff[(i // 2) % 8]
        if mode == 'intro':
            if p % 2 == 0: place(music, guitar(note(r), E8 * .9, mute=True), t, .5); place(music, Hh, t, .5)
            if p % 8 == 0: place(music, K, t, .6)
        else:
            m = p % 4 != 0; place(music, guitar(note(r), E8 * (.9 if m else 1.9), mute=m), t, .8)
            if p % 2 == 0: place(music, bass(note(r), E8 * 1.8), t, .8)
            if p % 4 == 0: place(music, K, t, .9)
            if p % 8 == 4: place(music, S, t, .8)
            place(music, Hh, t, .45 if p % 2 else .6)
        i += 1; t += E8
band(0, C['b1'], 'intro'); band(C['b1'], C['b2'], 'full')            # stop time under the question
place(music, riser(1.2), C['c1'] - 1.2, 1); place(music, CR, C['c1'], 1); band(C['c1'], C['f1'], 'full')
place(music, CR, C['e1'], .7)
for q in ('E2', 'E3'): place(music, guitar(note(q), 4.5), C['f1'], .9)
place(music, K, C['f1'], 1); place(music, CR, C['f1'], 1); place(music, bass(note('E1'), 3), C['f1'], 1)
for k in ('a1', 'a2', 'a3'): place(sfx, whoosh(.25), max(0, C[k] - .12), .5); place(sfx, click(), C[k] + .3, 1)
for k in ('b1', 'b2', 'c2', 'e5'): place(sfx, whoosh(.25), C[k] - .15, .5); place(sfx, pop(), C[k], .5)
for i in range(11): place(sfx, tickfx(), C['b3'] + i * .068, .5)
for k in ('c1', 'e1'): place(sfx, impact(), C[k], .8)
for t in (C['d1'], C['d2'], C['d3'] + .45): place(sfx, swipe(), t, .8); place(sfx, ding(), t + .3, 1)
for k in ('e2', 'e3', 'e4'): place(sfx, whoosh(.3), C[k] - .2, .6); place(sfx, pop(), C[k] + .1, .6)
place(sfx, shimmer(), C['f1'], 1)
def wav(n, x):
    x = np.clip(x, -1, 1); w = wave.open(f'{WORK}/{n}', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
fade = np.ones(N); n = int(1.6 * SR); fade[-n:] = np.linspace(1, 0, n) ** 1.5
wav('music.wav', (music / np.abs(music).max() * .8) * fade[:, None]); wav('sfx.wav', sfx / np.abs(sfx).max() * .7 * fade[:, None])
f = (f"[0:a]adelay={int(C['O']*1000)}:all=1,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,apad,atrim=0:{DUR},asplit[v][k];"
     "[1:a]volume=0.30[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=260[md];[2:a]volume=0.32[s];"
     f"[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.85[x];[x]loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,atrim=0:{DUR}[o]")
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', WORK + '/vo.mp3', '-i', WORK + '/music.wav', '-i', WORK + '/sfx.wav', '-filter_complex', f, '-map', '[o]', WORK + '/mix.wav'], check=True)
