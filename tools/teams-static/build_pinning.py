"""Agent A, Teams campaign: pinning pack (hub section 6, Deployment), week of 18 Jan 2027.
PN1 LinkedIn page carousel (7 slides, 1080x1350) + PDF (also the SlideShare PDF); PN2 Instagram uses the same slides.
Built only from design-kit/render.py helpers (imported, masters untouched), after tools/entra-kit/build_entra.py.
Output: media/2027-01/teams/pin/. Template or variation per slide is printed."""
import sys, subprocess, textwrap
from pathlib import Path
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K  # helpers only; K.render() is never called (it writes masters)
OUT = Path('/home/claude/social/media/2027-01/teams/pin'); OUT.mkdir(parents=True, exist_ok=True)
D, G, W, MUTED, BODY, EDGE = K.D, K.G, K.W, K.MUTED, K.BODY, K.EDGE
LOG = []
subprocess.run(['python3', '-I', str(KIT / 'add_shot.py'), 'microsoft-teams-app', 'microsoft-teams-app-group-actions'],
               check=True, stdout=subprocess.DEVNULL)

def svg(w, h, body, name, note):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    p = OUT / f'{name}.svg'; p.write_text(s)
    subprocess.run(['rsvg-convert', '-o', str(OUT / f'{name}.png'), str(p)], check=True)
    p.unlink(); LOG.append((name, note))

def lines(x, y, txt, size, color, width, gap=1.3, weight=400):
    ws = textwrap.wrap(txt, width)
    return ''.join(K.text(x, y + i * size * gap, ln, size, weight, color) for i, ln in enumerate(ws)), len(ws)

def head(a, x, y, size, dark=False):
    t = K.title(a, x, y, size, hero=False, dual=True)
    if dark: t = t.replace(f'fill="{D}"', f'fill="{W}"').replace(f'fill="{MUTED}"', 'fill="#9CA3AF"')
    return t

def logo(dark=False):
    l = K.logo(72, 66, 260)
    return l.replace('#2d2e34', W) if dark else l

def stamp(w, h, page=None, total=7, dark=False):
    col = '#9CA3AF' if dark else MUTED
    return K.text(72, h - 47, 'onedirectory.com', 26, 400, col) + (K.text(w - 72, h - 47, f'{page} / {total}', 26, 500, col, anchor='end') if page else '')

def check(cx, cy, s=26, col=G):
    return f'<path d="M{cx-s*.5} {cy} L{cx-s*.14} {cy+s*.36} L{cx+s*.56} {cy-s*.4}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'

def cross(cx, cy, s=20, col='#6B7280'):
    return (f'<path d="M{cx-s*.6} {cy-s*.6} L{cx+s*.6} {cy+s*.6} M{cx+s*.6} {cy-s*.6} L{cx-s*.6} {cy+s*.6}" '
            f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')

def rows_tile(x, y, w, rows, rh=150):
    """Kit diagram tile: #F6F7F9 card, one row per item (ok=True green check chip, False grey cross chip)."""
    h = rh * len(rows) + 40
    s = K.card(x, y, w, h, 32)
    for i, (t1, t2, ok) in enumerate(rows):
        ry = y + 20 + i * rh
        if i: s += K.rect(x + 40, ry, w - 80, 2, EDGE)
        top = ry + (rh - 66) / 2
        s += K.rect(x + 40, top, 66, 66, '#DCF8E4' if ok else '#E5E7EB', 18)
        s += check(x + 73, top + 34) if ok else cross(x + 73, top + 33)
        s += K.text(x + 134, top + 28, t1, 40, 600, D, -.02) + K.text(x + 134, top + 70, t2, 28, 400, BODY)
    return s, h

N = 7
# 1: type-led opener variation (carousel/01-cover copy on Console)
b = K.console(1080, 1350) + logo(True) + K.text(72, 290, 'Microsoft Teams admins', 32, 700, W)
for i, (s_, c) in enumerate([('Pinned for', W), ('everyone.', W), ('Missing for', G), ('some.', G)]):
    b += K.text(66, 470 + i * 140, s_, 136, 700, c, -.05)
b += K.text(72, 1150, 'Three reasons a setup policy skips people.', 36, 400, '#D1D5DB') + stamp(1080, 1350, 1, N, True)
svg(1080, 1350, b, 'pn-01', 'Variation: type-led opener on Console (carousel/01-cover copy)')

def step(n, label, title, detail, tile=None, image=None, dark=True, note=''):
    a = {'title': title}
    b = (K.console(1080, 1350) if dark else K.rect(0, 0, 1080, 1350, W)) + logo(dark)
    b += K.text(72, 204, label, 32, 700, W if dark else D) + head(a, 68, 321, 103, dark=dark)
    off = 0 if len(title) > 1 else -111
    dt, nl = lines(72, 524 + off, detail, 34, '#D1D5DB' if dark else BODY, 50)
    b += dt; top = 599 + off + (nl - 1) * 46
    if tile: t, _ = rows_tile(48, top + 20, 984, tile); b += t
    if image: b += K.stage(image, 48, top, 984, 1235 - top, 28)
    b += stamp(1080, 1350, n, N, dark)
    svg(1080, 1350, b, f'pn-0{n}', note)

step(2, 'Reason 1: custom setup policies', ['A custom policy', 'overrides Global.'],
     'Pin the app in Global (Org-wide default), then in every custom setup policy you assign.',
     tile=[('Global (Org-wide default)', 'Everyone without a custom policy', True),
           ('Custom setup policy', 'Replaces Global for its users and groups', True),
           ('App pinned in Global only', 'Not pinned for custom policy users', False)],
     note='carousel/03-skill (step) copy on Console (admin content); diagram tile')
step(3, 'Reason 2: Teams on iOS and Android', ['Mobile needs', 'two pins.'],
     'If a policy pins fewer than two apps, Teams mobile keeps its existing setup.',
     tile=[('Two or more pinned apps', 'Teams mobile follows the policy', True),
           ('Fewer than two', 'Teams mobile ignores the policy', False)],
     note='carousel/03-skill (step) copy on Console; diagram tile')
step(4, 'Reason 3: timing', ['Test it', 'tomorrow.'],
     'Microsoft says a policy change can take a few hours to show. A rollback takes a few hours too.',
     tile=[('Edit or assign a policy', 'A few hours to take effect', True),
           ('Roll the policy back', 'Also a few hours', True)],
     note='carousel/03-skill (step) copy on Console; diagram tile')
step(5, 'Before you save', ['User pinning off?', 'Pins disappear.'],
     'Turn User pinning off, and people lose the apps they pinned themselves.',
     tile=[('User pinning on', 'People keep their own pins', True),
           ('User pinning off', 'Only apps pinned by admins stay', False)],
     note='carousel/03-skill (step) copy on Console; diagram tile')
step(6, 'OneDirectory in Teams', ['Pin the directory.', 'Open any department.'],
     'Admins can pin OneDirectory in Teams for the whole company or chosen groups.',
     image='microsoft-teams-app', dark=False,
     note='carousel/06-profile copy (white); shot microsoft-teams-app (OneDirectory pinned in the Teams sidebar, Marketing department)')
# 7: carousel/07-close copy
a = {'title': ['Who works', 'in Finance?']}
b = K.rect(0, 0, 1080, 1350, W) + K.wash(1080, 1350) + logo()
b += K.text(72, 211, 'Open the department page', 32, 700, D) + K.title(a, 68, 347, 90, hero=True, dual=True)
b += K.text(72, 578, 'onedirectory.com/integrations/microsoft-teams', 34, 400, BODY) + K.pill(72, 641, 300, 'Book a demo')
b += K.stage('microsoft-teams-app-group-actions', 48, 793, 984, 444, 24) + stamp(1080, 1350, 7, N)
svg(1080, 1350, b, 'pn-07', 'carousel/07-close copy; shot microsoft-teams-app-group-actions (Finance department page in Teams)')

from PIL import Image
pages = [Image.open(OUT / f'pn-0{i}.png').convert('RGB') for i in range(1, N + 1)]
pages[0].save(OUT / 'od-teams-pinning-carousel.pdf', save_all=True, append_images=pages[1:], resolution=144, quality=95,
              title='Pinned for everyone in Teams, missing for some', author='OneDirectory')
for i, p in enumerate(pages, 1):
    p.resize((360, 450)).save(Path('/tmp/claude-0/-home-claude-social/fbbe58c3-1b66-5763-b3f1-6510da61feb3/scratchpad') / f'pn-0{i}-360.png')
for n, note in LOG: print(n, '|', note)
