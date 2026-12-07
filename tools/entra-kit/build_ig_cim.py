"""Agent B: Instagram versions of D3 and D1 (14 to 18 Dec) and the Connected in minutes image (week of 5 Jan). Design kit helpers only."""
import sys, shutil
from pathlib import Path
sys.argv = [sys.argv[0]]
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import build_entra as B  # re-renders the approved kit set (idempotent) and gives helpers
K = B.K; OUT = Path('/home/claude/social/media/2026-12/entra/instagram'); OUT.mkdir(parents=True, exist_ok=True)
SRC = B.OUT
# D3 for Instagram: slides 1-7 unchanged; slide 8 says "Link in bio" (links don't work in Instagram captions or images)
for i in range(1, 8): shutil.copy(SRC / f'd3-kit-0{i}.png', OUT / f'ig-d3-0{i}.png')
a = {'title': ['See where your', 'Entra data has gaps.']}
b = K.rect(0, 0, 1080, 1350, K.W) + K.wash(1080, 1350) + B.logo()
b += K.text(72, 211, 'Try OneDirectory', 32, 700, K.D) + K.title(a, 68, 347, 90, hero=True, dual=True)
b += K.text(72, 578, 'See how it works. Link in bio.', 34, 400, K.BODY) + K.pill(72, 641, 400, 'See how it works')
b += K.stage('directory-console-overview-completeness', 48, 793, 984, 444, 24) + B.stamp(1080, 1350, 8, 8)
B.OUT = OUT; B.svg(1080, 1350, b, 'ig-d3-08', 'carousel/07-close copy, Instagram CTA (hub via bio link)')
shutil.copy(SRC / 'd1-attribute-mapping-kit.png', OUT / 'ig-d1-attribute-mapping.png')
# Connected in minutes image (page and Instagram), posts/04-editorial composition on the hero wash
J = Path('/home/claude/social/media/2027-01/entra'); J.mkdir(parents=True, exist_ok=True); B.OUT = J
a = {'title': ['Three steps.', 'Nothing to install.']}
b = K.rect(0, 0, 1080, 1350, K.W) + K.wash(1080, 1350) + B.logo()
b += K.text(72, 211, 'Microsoft Entra ID', 32, 700, K.D) + K.title(a, 66, 352, 112, hero=True, dual=True)
steps = ['1  Click Connect Microsoft 365', '2  An admin approves read-only access, once', '3  Your directory fills in']
for i, s in enumerate(steps): b += K.text(72, 560 + i * 54, s, 34, 500 if i == 2 else 400, K.D if i == 2 else K.BODY)
b += K.stage('employee-directory-and-org-chart', 48, 760, 984, 470, 24) + B.stamp(1080, 1350)
B.svg(1080, 1350, b, 'cim-connected-in-minutes', 'posts/04-editorial composition (hero wash) with feature tile; shot employee-directory-and-org-chart')
for n, note in B.LOG[-2:]: print(n, '|', note)
