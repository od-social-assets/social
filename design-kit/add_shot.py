"""Copy a screenshot from ../shots/ into assets/ as PNG so render.py can use it.
Usage: python3 -I add_shot.py microsoft-teams-app-org-chart [more stems...]"""
from pathlib import Path
import sys
from PIL import Image
P=Path(__file__).resolve().parent
for stem in sys.argv[1:]:
    src=next((f for f in (P.parent/'shots').glob(stem+'.*')),None)
    if not src: sys.exit(f'not in shots/: {stem}')
    Image.open(src).convert('RGBA').save(P/'assets'/f'{stem}.png')
    print('assets/'+stem+'.png')
