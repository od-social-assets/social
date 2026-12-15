"""Render the Short: python3 render.py snap 1 2 3  |  python3 render.py out.mp4 (silent). Set WORK to a scratch folder holding end.png."""
import os, sys, json, base64, io, subprocess, asyncio
from PIL import Image
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..'); WORK = os.environ['WORK']; FPS = 30
cues = json.load(open(os.path.join(D, 'cues.json')))
def uri(p):
    b = io.BytesIO(); Image.open(p).convert('RGBA').save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
subprocess.run(['rsvg-convert', '-w', '900', os.path.join(R, 'design-kit/assets/wordmark.svg'), '-o', WORK + '/wm.png'], check=True)
imgs = {'logo': uri(WORK + '/wm.png'), 'end': uri(WORK + '/end.png'), **{k: uri(os.path.join(R, 'shots', f + '.webp')) for k, f in {'teams': 'microsoft-teams-app', 'offices': 'employee-directory-offices', 'search': 'employee-directory-search-entities'}.items()}}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.add_init_script(f"window.CUES={json.dumps(cues)};window.IMGS={json.dumps(imgs)};"); await pg.goto('file://' + D + '/short.html'); await pg.evaluate('window.ready.then(()=>1)')
        async def fr(t, q): return base64.b64decode((await pg.evaluate(f"(draw({t}),document.getElementById('c').toDataURL('image/jpeg',{q}))")).split(',')[1])
        if sys.argv[1] == 'snap':
            for t in sys.argv[2:]: open(f'{WORK}/s_{float(t):05.2f}.jpg', 'wb').write(await fr(float(t), .9))
        else:
            ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
            for i in range(round(cues['END'] * FPS)): ff.stdin.write(await fr(i / FPS, .95))
            ff.stdin.close(); assert ff.wait() == 0
        await b.close()
asyncio.run(main())
