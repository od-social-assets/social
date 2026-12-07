"""Agent B (Entra ID campaign) graphics, week of 8 Dec 2026. Uses the v2 design system from render4.py.
Facts on every graphic come from https://www.onedirectory.com/integrations/microsoft-entra-id (read 7 Dec 2026)."""
import os
from PIL import Image, ImageDraw
from render4 import canvas, finish, logo, card, bar, pill, para, tracked, tw, F, NAVY, SUB, MUTED, GREEN, SS, M

OUT = '../media/2026-12/entra'
os.makedirs(OUT, exist_ok=True)
MINT = (219, 253, 230)
MONO_GREY = (236, 240, 244)


def chip(d, x, y, text, size=30, bg=MINT, fg=NAVY, weight='SemiBold'):
    f = F(size, weight); w = tw(d, text, f, -0.01) / SS
    h = size * 1.9
    d.rounded_rectangle((x * SS, y * SS, (x + w + size * 1.4) * SS, (y + h) * SS), radius=int(h * SS / 2), fill=bg)
    tracked(d, ((x + size * 0.7) * SS, (y + (h - size * 1.17) / 2) * SS), text, f, fg, -0.01)
    return x + w + size * 1.4


def arrow_down(d, cx, y0, y1):
    d.line((cx * SS, y0 * SS, cx * SS, y1 * SS), fill=GREEN, width=6 * SS)
    d.polygon([((cx - 22) * SS, (y1 - 6) * SS), ((cx + 22) * SS, (y1 - 6) * SS), (cx * SS, (y1 + 26) * SS)], fill=GREEN)


def d1_attribute_mapping():
    """D1: an Entra attribute becomes an org unit page."""
    W, H = 1080, 1350
    img = canvas(W, H); d = ImageDraw.Draw(img)
    logo(img, M, 92, 280)
    y = para(d, M * SS, 220 * SS, "Your regions are already in Entra ID.", F(80, 'ExtraBold'), NAVY, (W - 2 * M) * SS, 1.1)
    y = para(d, M * SS, y + 20 * SS, "Map the attribute, and every value gets its own page.", F(40, 'Regular'), SUB, (W - 2 * M) * SS, 1.3, -0.005)
    top = y / SS + 56
    # Entra card
    card(img, (M, top, W - M, top + 210)); d = ImageDraw.Draw(img)
    tracked(d, ((M + 40) * SS, (top + 34) * SS), "Microsoft Entra ID", F(28, 'SemiBold'), MUTED, 0)
    d.rounded_rectangle(((M + 40) * SS, (top + 88) * SS, (W - M - 40) * SS, (top + 170) * SS), radius=12 * SS, fill=MONO_GREY)
    tracked(d, ((M + 68) * SS, (top + 108) * SS), "extensionAttribute3", F(36, 'Medium'), SUB, 0)
    v = "EMEA"; fv = F(36, 'Bold')
    tracked(d, ((W - M - 68) * SS - tw(d, v, fv, 0), (top + 108) * SS), v, fv, NAVY, 0)
    arrow_down(d, W / 2, top + 228, top + 300)
    # OneDirectory card
    t2 = top + 340
    card(img, (M, t2, W - M, t2 + 300)); d = ImageDraw.Draw(img)
    tracked(d, ((M + 40) * SS, (t2 + 34) * SS), "OneDirectory", F(28, 'SemiBold'), MUTED, 0)
    tracked(d, ((M + 40) * SS, (t2 + 84) * SS), "Region: EMEA", F(64, 'ExtraBold'), NAVY, -0.03)
    x = M + 40
    for c in ["Own page", "Filters", "Search", "People count"]:
        x = chip(d, x, t2 + 190, c, 28) + 14
    foot = "Works with extension attributes 1 to 15 and directory extensions."
    para(d, M * SS, (t2 + 300 + 44) * SS, foot, F(30, 'Regular'), MUTED, (W - 2 * M) * SS, 1.3, 0)
    finish(img, f'{OUT}/d1-attribute-mapping.png')


def d2_permissions():
    """D2: the four read-only Microsoft Graph permissions."""
    W, H = 1080, 1350
    img = canvas(W, H); d = ImageDraw.Draw(img)
    logo(img, M, 92, 280)
    y = para(d, M * SS, 200 * SS, "Four permissions.", F(80, 'ExtraBold'), NAVY, (W - 2 * M) * SS, 1.1)
    y = para(d, M * SS, y, "All read-only.", F(80, 'ExtraBold'), GREEN, (W - 2 * M) * SS, 1.1)
    y = para(d, M * SS, y + 16 * SS, "Exactly what OneDirectory asks Microsoft Graph for, and why.", F(38, 'Regular'), SUB, (W - 2 * M) * SS, 1.3, -0.005)
    rows = [("User.Read", "Sign in with Microsoft 365, no separate password"),
            ("User.Read.All", "Profile fields: job title, department, office, manager, photo"),
            ("Organization.Read.All", "Your organization's name and verified domain"),
            ("GroupMember.Read.All", "Group names and membership, for filtering rules")]
    top = y / SS + 36; ch = 150; gap = 16
    for i, (p, why) in enumerate(rows):
        y0 = top + i * (ch + gap)
        card(img, (M, y0, W - M, y0 + ch)); d = ImageDraw.Draw(img)
        tracked(d, ((M + 36) * SS, (y0 + 28) * SS), p, F(40, 'Bold'), NAVY, -0.01)
        rx = chip(d, W - M - 36 - 190, y0 + 28, "Read-only", 24, MINT, (6, 120, 50))
        para(d, (M + 36) * SS, (y0 + 88) * SS, why, F(30, 'Regular'), SUB, (W - 2 * M - 72) * SS, 1.25, 0)
    foot = "None can change anything in Microsoft 365. Revoke access in the Microsoft Entra admin center, under Enterprise applications."
    para(d, M * SS, (top + 4 * (ch + gap) + 24) * SS, foot, F(30, 'Regular'), MUTED, (W - 2 * M) * SS, 1.3, 0)
    finish(img, f'{OUT}/d2-permissions.png')


def d3_carousel():
    """D3: Before-After-Bridge carousel, 8 slides."""
    W, H = 1080, 1350
    slides_txt = [
        ("before", "Choose who shows up in your directory.", "Service accounts. Guests. Leavers. Gaps."),
        ("after", "Keep service accounts out.", "A built-in rules engine finds them."),
        ("after", "Keep guests out.", "Hide guests, or limit the directory to your own email domains."),
        ("after", "Leavers go when their account goes.", "Disable someone in Entra, and OneDirectory removes them from search, profiles and the org chart."),
        ("after", "Gaps are visible.", "The Directory Console shows how many profiles have each field filled in, from photo and job title to manager and mobile phone."),
        ("bridge", "Fix it once, in Entra.", "Fill missing data in Microsoft Entra, and it's fixed in OneDirectory, Outlook and Teams too."),
        ("bridge", "Your directory follows.", "OneDirectory checks Entra every hour, with a full sync every day."),
        ("cta", "See where your Entra data has gaps.", "Try it free at onedirectory.com/trial"),
    ]
    labels = {"before": "The problem", "after": "After", "bridge": "How", "cta": ""}
    n = len(slides_txt); out = []
    for i, (kind, head, sub) in enumerate(slides_txt, 1):
        img = canvas(W, H); d = ImageDraw.Draw(img)
        logo(img, M, 100, 240)
        cnt = f"{i} / {n}"; fc = F(30, 'Medium')
        tracked(d, ((W - M) * SS - tw(d, cnt, fc, 0), 106 * SS), cnt, fc, MUTED, 0)
        if kind == 'cta':
            bar(d, M, 380)
            y = para(d, M * SS, 430 * SS, head, F(96, 'ExtraBold'), NAVY, (W - 2 * M) * SS, 1.1)
            pill(d, M, y / SS + 70, "Try it free", 40, GREEN, NAVY)
            para(d, M * SS, y + 230 * SS, "onedirectory.com/trial", F(42, 'Regular'), SUB, (W - 2 * M) * SS, 1.3, 0)
        else:
            lab = labels[kind]
            pill(d, M, 260, lab, 34, NAVY if kind == 'before' else GREEN, (255, 255, 255) if kind == 'before' else NAVY)
            size = 100 if i == 1 else 92
            y = para(d, M * SS, 420 * SS, head, F(size, 'ExtraBold'), NAVY, (W - 2 * M) * SS, 1.08)
            bar(d, M, y / SS + 34)
            para(d, M * SS, y + 100 * SS, sub, F(46, 'Regular'), SUB, (W - 2 * M - 20) * SS, 1.4, -0.005)
            if i == 1:
                pill(d, M, H - 220, "Swipe to see what you control", 34)
        p = f'{OUT}/d3-carousel-{i:02d}.png'; finish(img, p); out.append(Image.open(p).convert('RGB'))
    out[0].save(f'{OUT}/d3-entra-controls-carousel.pdf', save_all=True, append_images=out[1:], resolution=150)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    d1_attribute_mapping(); d2_permissions(); d3_carousel()
    print('done')
