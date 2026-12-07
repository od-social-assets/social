"""Agent B, Entra campaign: kit versions of D1, D2, D3 and the S1 end card / thumbnail.
Built only from design-kit/render.py helpers (imported, masters untouched). Output: media/2026-12/entra/kit/.
Template or variation per piece is logged in LOG below and printed."""
import sys, subprocess, textwrap
from pathlib import Path
from xml.sax.saxutils import escape
KIT = Path('/home/claude/social/design-kit'); sys.path.insert(0, str(KIT))
import render as K  # helpers only; K.render() is never called (it writes masters)
OUT = Path('/home/claude/social/media/2026-12/entra/kit'); OUT.mkdir(parents=True, exist_ok=True)
D, G, W, MUTED, BODY, CARD, EDGE = K.D, K.G, K.W, K.MUTED, K.BODY, K.CARD, K.EDGE
LOG = []

# Inputs: shots/ captures brought in with the kit's add_shot.py, plus three crops of the Console overview.
from PIL import Image as _I
subprocess.run(['python3', '-I', str(KIT / 'add_shot.py'), 'directory-console-overview', 'employee-directory-home'], check=True, stdout=subprocess.DEVNULL)
_c = _I.open(KIT / 'assets' / 'directory-console-overview.png')
for _n, _b in {'sync': (1270, 212, 1868, 532), 'profiles': (1270, 532, 1868, 1040), 'completeness': (396, 532, 1270, 1010)}.items():
    _c.crop(_b).save(KIT / 'assets' / f'directory-console-overview-{_n}.png')

def svg(w, h, body, name, note):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
    p = OUT / f'{name}.svg'; p.write_text(s)
    subprocess.run(['rsvg-convert', '-o', str(OUT / f'{name}.png'), str(p)], check=True)
    p.unlink(); LOG.append((name, note))

def lines(x, y, txt, size, color, width, gap=1.3, weight=400, anchor='start'):
    out = ''
    for i, ln in enumerate(textwrap.wrap(txt, width)):
        out += K.text(x, y + i * size * gap, ln, size, weight, color, anchor=anchor)
    return out, len(textwrap.wrap(txt, width))

def head(a, x, y, size, dark=False, hero=False, second=None):
    """Kit title: first phrase ink (or white), rest muted (or the given colour)."""
    t = K.title(a, x, y, size, hero=hero, dual=True)
    if dark: t = t.replace(f'fill="{D}"', f'fill="{W}"').replace(f'fill="{MUTED}"', f'fill="{second or "#9CA3AF"}"')
    return t

def logo(dark=False):
    l = K.logo(72, 66, 260)
    return l.replace('#2d2e34', W) if dark else l

def stamp(w, h, page=None, total=8, dark=False):
    col = '#9CA3AF' if dark else MUTED
    return K.text(72, h - 47, 'onedirectory.com', 26, 400, col) + (K.text(w - 72, h - 47, f'{page} / {total}', 26, 500, col, anchor='end') if page else '')

def check(cx, cy, s=26, col=G):
    return f'<path d="M{cx-s*.5} {cy} L{cx-s*.14} {cy+s*.36} L{cx+s*.56} {cy-s*.4}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'

def rows_tile(x, y, w, rows, rh=118, dark_card=False):
    rh = max(rh, 150) if len(rows) == 3 else rh
    """Diagram tile in kit style: #F6F7F9 card, one row per item, title + one line, green check chip."""
    h = rh * len(rows) + 40
    s = K.card(x, y, w, h, 32)
    for i, (t1, t2) in enumerate(rows):
        ry = y + 20 + i * rh
        if i: s += K.rect(x + 40, ry, w - 80, 2, EDGE)
        s += K.rect(x + 40, ry + 26, 66, 66, '#DCF8E4', 18) + check(x + 73, ry + 60)
        s += K.text(x + 134, ry + 56, t1, 40, 600, D, -.02) + K.text(x + 134, ry + 96, t2, 28, 400, BODY)
    return s, h

# ---------- D1: posts/01-feature (original feature card), EMEA region shot ----------
a = {'title': ['Every region', 'gets its own page.']}
b = K.rect(0, 0, 1080, 1350, W) + logo()
b += K.text(72, 204, 'Microsoft Entra ID', 32, 700, D) + head(a, 68, 321, 103)
b += K.text(72, 524, 'Map an extension attribute, and EMEA becomes an org unit.', 34, 400, BODY)
b += K.stage('employee-directory-business-units', 48, 599, 984, 636, 28) + stamp(1080, 1350)
svg(1080, 1350, b, 'd1-attribute-mapping-kit', 'posts/01-feature (original feature card); shot employee-directory-business-units')

# ---------- D2: dark Console announcement variation (copy of posts/01-feature on backgrounds/01-console) ----------
a = {'title': ['Four permissions.', 'All read-only.']}
b = K.console(1080, 1350) + logo(True)
b += K.text(72, 204, 'Microsoft Graph permissions', 32, 700, W) + head(a, 68, 321, 103, dark=True)
b += K.text(72, 524, 'Exactly what OneDirectory asks Microsoft for, and why.', 34, 400, '#D1D5DB')
t, _ = rows_tile(48, 599, 984, [('User.Read', 'Sign in with Microsoft 365'), ('User.Read.All', 'Profile fields for the directory'),
                               ('Organization.Read.All', 'Your organization name and domain'), ('GroupMember.Read.All', 'Groups, for filtering rules')], rh=140)
b += t + stamp(1080, 1350, dark=True)
svg(1080, 1350, b, 'd2-permissions-kit', 'Variation: dark Console announcement (posts/01-feature copy on backgrounds/01-console); diagram tile, no screenshot exists for permissions')

# ---------- D3 carousel, 8 slides ----------
N = 8
# 1: type-led opener variation (carousel/01-cover copy on Console)
b = K.console(1080, 1350) + logo(True) + K.text(72, 290, 'Microsoft Entra ID', 32, 700, W)
for i, (s_, c) in enumerate([('Choose who', W), ('shows up', W), ('in your', G), ('directory.', G)]):
    b += K.text(66, 470 + i * 140, s_, 136, 700, c, -.05)
b += K.text(72, 1150, 'Service accounts. Guests. Leavers. Gaps.', 36, 400, '#D1D5DB') + stamp(1080, 1350, 1, N, True)
svg(1080, 1350, b, 'd3-kit-01', 'Variation: type-led opener on Console (carousel/01-cover copy)')

def step(n, label, title, detail, image=None, tile=None, dark=False, name=None, note=''):
    a = {'title': title}
    b = (K.console(1080, 1350) if dark else K.rect(0, 0, 1080, 1350, W)) + logo(dark)
    b += K.text(72, 204, label, 32, 700, W if dark else D) + head(a, 68, 321, 103, dark=dark)
    off = 0 if len(title) > 1 else -111
    dt, nl = lines(72, 524 + off, detail, 34, '#D1D5DB' if dark else BODY, 50)
    b += dt; top = 599 + off + (nl - 1) * 46
    if image: b += K.stage(image, 48, top, 984, 1235 - top, 28)
    if tile: t, _ = rows_tile(48, top, 984, tile); b += t
    b += stamp(1080, 1350, n, N, dark)
    svg(1080, 1350, b, name or f'd3-kit-0{n}', note)

step(2, 'Service accounts', ['Keep service', 'accounts out.'], 'A built-in rules engine finds them.',
     image='directory-console-overview-profiles', note='carousel/03-skill (step) copy; crop of shots/directory-console-overview (Profiles card)')
step(3, 'Guests', ['Keep guests out.'], 'Hide guests, or limit the directory to your own email domains.',
     tile=[('Guests', 'Hide them from the directory'), ('Your email domains', 'Limit the directory to them'), ('Anyone', 'Show or hide them by hand')],
     note='carousel/03-skill (step) copy; diagram tile')
step(4, 'Remove leavers', ['Leavers go when', 'their account goes.'], 'Disable someone in Entra, and OneDirectory removes them from search, profiles and the org chart.',
     tile=[('Account disabled', 'In Microsoft Entra ID'), ('Removed from search', 'And from profiles'), ('Removed from the org chart', 'When the account is disabled')],
     note='carousel/03-skill (step) copy; diagram tile')
step(5, 'See the gaps', ['Gaps are', 'visible.'], 'The Directory Console shows how many profiles have each field filled in, from photo and job title to manager and mobile phone.',
     image='directory-console-overview', dark=True, note='carousel/05-chart (dark step) copy on Console; shot directory-console-overview')
step(6, 'Fix it at the source', ['Fix it once,', 'in Entra.'], "Fill missing data in Microsoft Entra, and it's fixed in OneDirectory, Outlook and Teams too.",
     image='employee-directory-profile', note='carousel/06-profile copy; shot employee-directory-profile')
step(7, 'Stay in sync', ['Your directory', 'follows.'], 'OneDirectory checks Entra every hour, with a full sync every day.',
     image='directory-console-overview-sync', note='carousel/03-skill (step) copy; crop of shots/directory-console-overview (Sync Status card)')
# 8: carousel/07-close
a = {'title': ['See where your', 'Entra data has gaps.']}
b = K.rect(0, 0, 1080, 1350, W) + K.wash(1080, 1350) + logo()
b += K.text(72, 211, 'Try OneDirectory', 32, 700, D) + K.title(a, 68, 347, 90, hero=True, dual=True)
b += K.text(72, 578, 'Start at onedirectory.com/trial', 34, 400, BODY) + K.pill(72, 641, 300, 'Try it free')
b += K.stage('directory-console-overview-completeness', 48, 793, 984, 444, 24) + stamp(1080, 1350, 8, N)
svg(1080, 1350, b, 'd3-kit-08', 'carousel/07-close copy; crop of shots/directory-console-overview (Profile Completeness)')

# ---------- S1: end card and thumbnail, 1080x1920 (kit has no 9:16 master: adapted from carousel/07-close and the D2 Console variation) ----------
a = {'title': ['Four permissions.', 'All read-only.']}
b = K.rect(0, 0, 1080, 1920, W) + K.wash(1080, 1920) + K.logo(72, 66, 260)
b += K.text(72, 640, 'OneDirectory', 34, 700, D) + K.title(a, 66, 780, 110, hero=True, dual=True)
b += K.text(72, 1010, 'Employee directory software for Microsoft 365', 36, 400, BODY)
b += K.pill(72, 1090, 300, 'Try it free') + K.text(72, 1290, 'onedirectory.com', 40, 600, D)
svg(1080, 1920, b, 's1-end-card-kit', 'Adapted carousel/07-close close card on the hero wash, 1080x1920')
b = K.console(1080, 1920) + logo(True) + K.text(72, 420, 'Microsoft Graph permissions', 36, 700, W) + head(a, 66, 560, 108, dark=True)
t, _ = rows_tile(48, 860, 984, [('User.Read', 'Sign in with Microsoft 365'), ('User.Read.All', 'Profile fields for the directory'),
                               ('Organization.Read.All', 'Your organization name and domain'), ('GroupMember.Read.All', 'Groups, for filtering rules')], rh=150)
b += t + stamp(1080, 1920, dark=True)
svg(1080, 1920, b, 's1-thumbnail-kit', 'Variation: dark Console announcement adapted to 1080x1920')

from PIL import Image
pages = [Image.open(OUT / f'd3-kit-0{i}.png').convert('RGB') for i in range(1, 9)]
pages[0].save(OUT / 'd3-entra-controls-carousel-kit.pdf', save_all=True, append_images=pages[1:], resolution=144, quality=95, title='Choose who shows up in your directory', author='OneDirectory')
for n, note in LOG: print(n, '|', note)
