"""Directory Intelligence edition 1 cover. Run from a working copy of design-kit/:
python3 /path/to/build_newsletter1.py  -> od-teams-newsletter-1-cover.svg/.png (1920x1080)
Adapted from posts/06-link: type left, kit tile right. No Microsoft interface is drawn."""
import sys; sys.path.insert(0,'.')
import render as r, subprocess
from pathlib import Path
w,h=1280,720
s=r.rect(0,0,w,h,'#FFFFFF')+r.logo(72,74,260)
s+=r.text(72,244,'Directory Intelligence',28,700)
s+=r.text(69,344,'Can’t find them',58,600,r.D,-.03)+r.text(69,411,'in Microsoft Teams?',58,600,r.MUTED,-.03)
s+=r.text(72,500,'Where to look first',31,400,r.BODY)
s+=r.text(72,634,'onedirectory.com',26,400,r.MUTED)
x,y,W,H=640,88,568,544
s+=r.card(x,y,W,H,32)
rows=[('Missing from search','Hidden account','Microsoft 365 admin center'),
      ('Missing from the org chart','Manager field','Microsoft Entra ID'),
      ('You don’t have a name','Their office page','OneDirectory in Teams')]
for i,(a,b,c) in enumerate(rows):
    yy=y+24+i*168
    s+=r.rect(x+24,yy,W-48,160,'#FFFFFF',20).replace('/>',' stroke="#EEF0F3" stroke-width="2"/>')
    s+=r.text(x+52,yy+44,a,26,500,r.MUTED)+r.text(x+52,yy+90,b,38,600,r.D,-.02)+r.text(x+52,yy+130,c,26,400,r.BODY)
n="od-teams-newsletter-1-cover-v2"
Path(n+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>Can’t find them in Microsoft Teams? Where to look first.</title>{s}</svg>')
subprocess.run(['rsvg-convert','-w','1920','-o',n+'.png',n+'.svg'],check=True)
