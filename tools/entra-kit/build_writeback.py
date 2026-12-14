"""Agent B, Entra campaign, week of 12 Jan 2027: write-back / field sources image (WB1 page, WB2 Instagram).
Template: posts/01-feature (original feature card) with a diagram tile (no Fields screenshot exists in shots/).
Built from design-kit/render.py helpers only; masters untouched. Output: media/2027-01/entra/."""
import sys, subprocess
from pathlib import Path
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K
OUT = Path('/home/claude/social/media/2027-01/entra'); OUT.mkdir(parents=True, exist_ok=True)
D, G, W, MUTED, BODY, EDGE = K.D, K.G, K.W, K.MUTED, K.BODY, K.EDGE

def lock(cx, cy, col):
    return (f'<rect x="{cx-15}" y="{cy-4}" width="30" height="24" rx="5" fill="{col}"/>'
            f'<path d="M{cx-9} {cy-4} V{cy-12} a9 9 0 0 1 18 0 V{cy-4}" fill="none" stroke="{col}" stroke-width="5"/>')
def pencil(cx, cy, col):
    return (f'<path d="M{cx-14} {cy+14} L{cx-10} {cy+2} L{cx+6} {cy-14} L{cx+14} {cy-6} L{cx-2} {cy+10} Z" fill="{col}"/>')

def group(x, y, w, head, sub, items, chip_bg, icon, icon_col):
    rh = 74; h = 130 + rh * len(items) + 24
    s = K.card(x, y, w, h, 32)
    s += K.text(x + 40, y + 62, head, 36, 600, D, -.02) + K.text(x + 40, y + 104, sub, 26, 400, BODY)
    for i, it in enumerate(items):
        ry = y + 130 + i * rh
        s += K.rect(x + 40, ry, w - 80, 2, EDGE)
        s += K.rect(x + 40, ry + 14, 48, 48, chip_bg, 14) + icon(x + 64, ry + 40, icon_col)
        s += K.text(x + 112, ry + 50, it, 32, 500, D)
    return s, h

b = K.rect(0, 0, 1080, 1350, W) + K.logo(72, 66, 260)
b += K.text(72, 204, 'Microsoft Entra ID', 32, 700, D) + K.title({'title': ['Every field', 'has an owner.']}, 68, 321, 103, hero=False, dual=True)
b += K.text(72, 524, 'Sync it from Entra, or manage it in OneDirectory.', 34, 400, BODY)
g1, h1 = group(48, 599, 480, 'From Entra ID', 'Locked to Microsoft 365', ['Job title', 'Department', 'Manager', 'Region'], '#EEF0F3', lock, MUTED)
g2, h2 = group(552, 599, 480, 'In OneDirectory', 'Employees can edit', ['Mobile phone', 'Photo', 'Skills'], '#DCF8E4', pencil, G)
b += g1 + g2 + K.text(72, 1130, 'Every field starts locked.', 40, 600, D, -.02) + K.text(72, 1182, 'You choose what people can edit.', 34, 400, BODY) + K.text(72, 1303, 'onedirectory.com', 26, 400, MUTED)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="1350" viewBox="0 0 1080 1350">{b}</svg>'
p = OUT / 'wb-field-sources.svg'; p.write_text(svg)
subprocess.run(['rsvg-convert', '-o', str(OUT / 'wb-field-sources.png'), str(p)], check=True); p.unlink()
print('wb-field-sources.png | posts/01-feature (original feature card); diagram tile of the hub example (no Fields screenshot in shots/)')
