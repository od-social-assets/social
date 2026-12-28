"""Agent B, Entra campaign, week of 25 Jan 2027: Entra gives you the basics (BA1 page image, BA2 Instagram).
Template: posts/01-feature (original feature card) with a diagram tile (no Entra admin center screenshot exists in shots/; no Microsoft UI drawn).
Built from design-kit/render.py helpers only; masters untouched. Output: media/2027-01/entra/."""
import sys, subprocess
from pathlib import Path
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K
OUT = Path('/home/claude/social/media/2027-01/entra'); OUT.mkdir(parents=True, exist_ok=True)
D, W, MUTED, BODY, EDGE = K.D, K.W, K.MUTED, K.BODY, K.EDGE

def chip(x, y, w, label, on):
    fill = '#DCF8E4' if on else '#FFFFFF'
    s = f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="18" fill="{fill}" stroke="{EDGE}" stroke-width="2"/>'
    s += K.text(x + 26, y + 46, label, 28, 600 if on else 500, D if on else BODY)
    return s

b = K.rect(0, 0, 1080, 1350, W) + K.logo(72, 66, 260)
b += K.text(72, 204, 'Microsoft Entra ID', 32, 700, D)
b += K.title({'title': ['Employee type is a field.', 'Is yours filled in?']}, 68, 321, 92, hero=False, dual=True)
b += K.text(72, 516, 'Edit up to 60 users at once in the Entra admin center.', 32, 400, BODY)
# bulk edit card
cy, ch = 572, 470
b += K.card(48, cy, 984, ch, 32)
b += K.text(88, cy + 66, 'Bulk edit: Edit > Edit properties', 32, 600, D, -.02)
b += K.rect(88, cy + 96, 904, 2, EDGE)
cw, gx = 440, 24
rows = [('Employee type', True, 'Employee hire date', True),
        ('Company name', True, 'Job title', False),
        ('Department', False, 'Office location', False)]
for i, (a, ao, c, co) in enumerate(rows):
    y = cy + 128 + i * 90
    b += chip(88, y, cw, a, ao) + chip(88 + cw + gx, y, cw, c, co)
b += K.text(88, cy + 432, '+ 6 address and location fields', 26, 400, MUTED)
# synced note
ny = 1066
b += K.card(48, ny, 984, 112, 32)
b += K.text(88, ny + 50, 'Synced from on-premises Active Directory?', 28, 600, D, -.02)
b += K.text(88, ny + 88, 'Change job and contact details there, then wait for the sync.', 26, 400, BODY)
b += K.text(72, 1240, 'Entra gives you the basics. OneDirectory adds the rest.', 31, 600, D, -.02)
b += K.text(72, 1303, 'onedirectory.com', 26, 400, MUTED)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="1350" viewBox="0 0 1080 1350">{b}</svg>'
p = OUT / 'ba-employee-type-field.svg'; p.write_text(svg)
subprocess.run(['rsvg-convert', '-o', str(OUT / 'ba-employee-type-field.png'), str(p)], check=True); p.unlink()
print('ba-employee-type-field.png | posts/01-feature (original feature card); diagram tile (no admin center screenshot in shots/)')
