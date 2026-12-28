# Include everyone pack (IE1 page, IE2 Instagram). Run from design-kit/ after add_shot.py employee-directory-contractors-and-meeting-rooms
import sys; sys.path.insert(0,'.')
import render as r, subprocess
from PIL import Image
from pathlib import Path
im=Image.open('assets/employee-directory-contractors-and-meeting-rooms.png').convert('RGB')
c=im.crop((26,25,481,446)); c.resize((c.width*2,c.height*2),Image.LANCZOS).save('assets/ie-people.png')  # people column only, no meeting rooms
def save(name,s,w,h,title):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{title}</title>{s}</svg>'
    Path(name+'.svg').write_text(svg); subprocess.run(['rsvg-convert','-o',name+'.png',name+'.svg'],check=True)
    Image.open(name+'.png').resize((360,450),Image.LANCZOS).save(name+'-360.png')
w,h=1080,1350
# posts/04-editorial adapted to portrait (same build as XL1/BP1)
s=r.rect(0,0,w,h,r.W)+r.wash(w,h)+r.logo(72,66,260)+r.text(72,206,'Include everyone',32,700)
for i,(t,col) in enumerate([('No Microsoft 365',r.D),('account?',r.D),('Still in the directory.',r.MUTED)]):
    s+=r.text(68,322+i*112,t,96,600,col,-.03)
s+=r.text(72,610,'Contractors and frontline staff can be added',34,400,r.BODY)
s+=r.text(72,656,'as managed profiles in OneDirectory.',34,400,r.BODY)
# product tile
y=704
s+=r.card(48,y,984,560,32)
tw,th=455*1.1,421*1.1
s+=r.rect(540-tw/2-4,y+28,tw+8,th+8,r.EDGE,16)+r.rect(540-tw/2-2,y+30,tw+4,th+4,'#FFFFFF',15)
s+=r.picture('ie-people',540-tw/2,y+32,tw,th)
s+=r.text(540,y+536,'Product view: sample company',24,400,r.MUTED,anchor='middle')
s+=r.stamp(w,h); save('ie1',s,w,h,'No Microsoft 365 account? Still in the directory.')
