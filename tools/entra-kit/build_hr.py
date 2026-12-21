"""Agent B, Entra campaign, week of 18 Jan 2027: HR feeds Entra (HR2 page image, HR3 Instagram).
Template: posts/01-feature (original feature card) with a diagram tile (no provisioning screenshot exists in shots/).
Built from design-kit/render.py helpers only; masters untouched. Output: media/2027-01/entra/."""
import sys, subprocess
from pathlib import Path
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K
OUT = Path('/home/claude/social/media/2027-01/entra'); OUT.mkdir(parents=True, exist_ok=True)
D, G, W, MUTED, BODY, EDGE = K.D, K.G, K.W, K.MUTED, K.BODY, K.EDGE

def arrow(x, y):
    return (f'<rect x="{x}" y="{y-3}" width="34" height="6" fill="{MUTED}"/>'
            f'<path d="M{x+30} {y-14} L{x+48} {y} L{x+30} {y+14} Z" fill="{MUTED}"/>')

def tile(x, y, w, h, head, field, value, value_col, chip):
    s = K.card(x, y, w, h, 32)
    s += K.text(x + 32, y + 58, head, 30, 600, D, -.02)
    s += K.rect(x + 32, y + 86, w - 64, 2, EDGE)
    s += K.text(x + 32, y + 138, field, 24, 400, MUTED)
    s += K.rect(x + 32, y + 158, w - 64, 64, chip, 16)
    s += K.text(x + 52, y + 200, value, 26, 600, value_col)
    return s

def box(cx, cy):
    return f'<rect x="{cx-16}" y="{cy-16}" width="32" height="32" rx="8" fill="{W}" stroke="{MUTED}" stroke-width="3"/>'

b = K.rect(0, 0, 1080, 1350, W) + K.logo(72, 66, 260)
b += K.text(72, 204, 'Microsoft Entra ID', 32, 700, D) + K.title({'title': ['Cleared in HR.', 'Still in Entra.']}, 68, 321, 103, hero=False, dual=True)
b += K.text(72, 524, 'HR provisioning doesn\u2019t clear values by default.', 34, 400, BODY)
tw, th, ty = 290, 250, 600
xs = [48, 395, 742]
b += tile(xs[0], ty, tw, th, 'HR system', 'Job title', '(blank)', MUTED, '#EEF0F3')
b += arrow(xs[0] + tw + 4, ty + th // 2)
b += tile(xs[1], ty, tw, th, 'Entra ID', 'Job title', 'Old value', D, '#FDECEC')
b += arrow(xs[1] + tw + 4, ty + th // 2)
b += tile(xs[2], ty, tw, th, 'OneDirectory', 'Reads Entra', 'Every hour', D, '#DCF8E4')
# checklist card
cy = 890
b += K.card(48, cy, 984, 230, 32)
b += K.text(88, cy + 64, 'To clear it, turn on \u201cFlow null values\u201d', 32, 600, D, -.02)
b += K.text(88, cy + 104, 'on both settings. Microsoft lists it as a preview.', 26, 400, BODY)
b += box(108, cy + 164) + K.text(144, cy + 174, 'Source attribute', 30, 500, D)
b += box(568, cy + 164) + K.text(604, cy + 174, 'Target mapping', 30, 500, D)
b += K.text(72, 1196, 'Fix the mapping. OneDirectory follows Entra.', 36, 600, D, -.02)
b += K.text(72, 1303, 'onedirectory.com', 26, 400, MUTED)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="1350" viewBox="0 0 1080 1350">{b}</svg>'
p = OUT / 'hr-cleared-in-hr.svg'; p.write_text(svg)
subprocess.run(['rsvg-convert', '-o', str(OUT / 'hr-cleared-in-hr.png'), str(p)], check=True); p.unlink()
print('hr-cleared-in-hr.png | posts/01-feature (original feature card); diagram tile (no provisioning screenshot in shots/)')
