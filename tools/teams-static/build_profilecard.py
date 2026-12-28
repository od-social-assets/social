"""Agent A, Teams campaign: profile card pack (hub section 1, Find and connect, second spoke), week of 25 Jan 2027.
PC1 LinkedIn page image and PC2 Instagram image (same 1080x1350 file).
Variation: posts/04-editorial layout on plain white, with a kit diagram tile (#F6F7F9 card, rows with chips).
No Microsoft interface is drawn: the tile lists profile card section names and Microsoft's dates only.
Built only from design-kit/render.py helpers (imported; masters untouched). Output: media/2027-01/teams/profilecard/."""
import sys, subprocess
from pathlib import Path
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K
OUT = Path('/home/claude/social/media/2027-01/teams/profilecard'); OUT.mkdir(parents=True, exist_ok=True)
D, MUTED, BODY, EDGE = K.D, K.MUTED, K.BODY, K.EDGE

def cross(cx, cy, s=20, col='#6B7280'):
    return (f'<path d="M{cx-s*.6} {cy-s*.6} L{cx+s*.6} {cy+s*.6} M{cx+s*.6} {cy-s*.6} L{cx-s*.6} {cy+s*.6}" '
            f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')

w, h = 1080, 1350
s = K.rect(0, 0, w, h, '#FFFFFF') + K.logo(72, 66, 260)
s += K.text(72, 250, 'Microsoft 365 profile card', 32, 700, D)
s += K.title({'title': ['The profile card', 'is getting shorter.']}, 69, 360, 92)
rows = [('LinkedIn section', 'Removed December 17, 2026'),
        ('Files and Messages', 'Leaving from early April 2027'),
        ('Highlights', 'Leaving from early April 2027')]
x, y, W, rh = 72, 560, 936, 170
s += K.card(x, y, W, rh * len(rows) + 40, 32)
for i, (a, b) in enumerate(rows):
    ry = y + 20 + i * rh
    if i: s += K.rect(x + 40, ry, W - 80, 2, EDGE)
    top = ry + (rh - 72) / 2
    s += K.rect(x + 40, top, 72, 72, '#E5E7EB', 20) + cross(x + 76, top + 36)
    s += K.text(x + 144, top + 30, a, 44, 600, D, -.02) + K.text(x + 144, top + 74, b, 30, 400, BODY)
s += K.text(72, 1160, 'Source: Microsoft 365 Message Center,', 26, 400, MUTED)
s += K.text(72, 1198, 'MC1597155 and MC1596381', 26, 400, MUTED)
s += K.text(72, h - 47, 'onedirectory.com', 26, 400, MUTED)
n = 'pc-profile-card-shorter'
p = OUT / f'{n}.svg'
p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>The profile card is getting shorter.</title>{s}</svg>')
subprocess.run(['rsvg-convert', '-o', str(OUT / f'{n}.png'), str(p)], check=True)
p.unlink()
print(OUT / f'{n}.png')
