import os
import json, sys, base64, subprocess, asyncio
from playwright.async_api import async_playwright
FPS = 30
cues = json.load(open('cues.json')); END = cues['END']
logo = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logo.png'), 'rb').read()).decode()
async def main(out, times=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        end=os.environ.get('ENDCARD'); endj=('data:image/png;base64,'+base64.b64encode(open(end,'rb').read()).decode()) if end else ''
        await pg.add_init_script(f"window.CUES={json.dumps(cues)};window.LOGO='{logo}';window.END='{endj}';")
        await pg.goto('file://' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'short.html')); await pg.evaluate('window.ready')
        if times:
            for t in times:
                d = await pg.evaluate(f"(draw({t}),document.getElementById('c').toDataURL('image/jpeg',0.9))")
                open(f'snap_{t:05.2f}.jpg', 'wb').write(base64.b64decode(d.split(',')[1]))
        else:
            tmp = out + '.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
            for i in range(int(END * FPS)):
                d = await pg.evaluate(f"(draw({i / FPS}),document.getElementById('c').toDataURL('image/jpeg',0.93))")
                ff.stdin.write(base64.b64decode(d.split(',')[1]))
            ff.stdin.close(); assert ff.wait() == 0
            os.rename(tmp, out)
        await b.close()
if sys.argv[1] == 'snap': asyncio.run(main(None, [float(v) for v in sys.argv[2:]]))
else: asyncio.run(main(sys.argv[1]))
