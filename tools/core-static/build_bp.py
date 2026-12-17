import sys; sys.path.insert(0,'.')
import render as r, subprocess
from PIL import Image
from pathlib import Path
im=Image.open('assets/employee-directory-search-entities.png').convert('RGB')
def crop(box,name,k=2):
    c=im.crop(box); c.resize((c.width*k,c.height*k),Image.LANCZOS).save(f'assets/{name}.png'); return c.size
print(crop((56,396,372,592),'bp-dept',3), crop((432,40,752,264),'bp-jobs',3))
def save(name,s,w,h,title):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{title}</title>{s}</svg>'
    Path(name+'.svg').write_text(svg); subprocess.run(['rsvg-convert','-o',name+'.png',name+'.svg'],check=True)
    Image.open(name+'.png').resize((360,450),Image.LANCZOS).save(name+'-360.png')
w,h=1080,1350
# BP1: posts/04-editorial adapted to portrait
s=r.rect(0,0,w,h,r.W)+r.wash(w,h)+r.logo(72,66,260)+r.text(72,206,'Customer story: BPM',32,700)
for i,(t,c) in enumerate([('Six other options.',r.D),('Then OneDirectory.',r.MUTED)]): s+=r.text(68,322+i*116,t,104,600,c,-.03)
s+=r.text(72,512,'What BPM, an accounting and advisory firm, compared.',34,400,r.BODY)
opts=['SharePoint directories','Microsoft 365 on its own','HR system profiles','Internal tools','Spreadsheets','A custom build']
for i,t in enumerate(opts):
    x=48+(i%2)*500; y=562+(i//2)*98
    s+=r.card(x,y,484,84,24)+r.text(x+32,y+54,t,34,500,r.BODY,-.01)
y=876
s+=r.rect(48,y,984,384,'#09D34C',32)+r.rect(52,y+4,976,376,'#FFFFFF',28)
s+=r.text(88,y+92,'What BPM chose',30,600,r.MUTED)+r.text(86,y+160,'OneDirectory',60,600,r.D,-.03)
for i,t in enumerate(['Find people by office,','department, practice','group or expertise.']): s+=r.text(88,y+222+i*42,t,32,400,r.BODY)
s+=r.clipped('p',540,y+4,488,376,28,r.rect(540,y+4,488,376,r.CARD)+r.rect(564,y+32,440,292,r.EDGE,16)+r.rect(566,y+34,436,288,'#FFFFFF',15)+r.picture('bp-dept',584,y+46,400,248))
s+=r.text(784,y+358,'Product view: sample company',24,400,r.MUTED,anchor='middle')
s+=r.stamp(w,h); save('bp1',s,w,h,'Six other options. Then OneDirectory.')
# BP2: posts/03-customer adapted to portrait, type only, no logo or photo
s=r.rect(0,0,w,h,r.W)+r.logo(72,66,260)+r.text(72,206,'Customer story',32,700)
p=r.rect(48,250,984,650,'#008264')
for i,t in enumerate(['“Adoption mattered','just as much as','features.”']): p+=r.text(96,390+i*112,t,100,500,r.W,-.03)
p+=r.text(96,780,'Moe Asgharnia',38,600,r.W)+r.text(96,830,'Chief Information Officer, BPM',32,400,r.W)
s+=r.clipped('q',48,250,984,650,24,p)
s+=r.card(48,924,984,336,24)
s+=r.text(96,1016,'Search by',44,600,r.D,-.02)+r.text(96,1070,'job title',44,600,r.MUTED,-.02)+r.text(96,1200,'OneDirectory, sample company',26,400,r.MUTED)
s+=r.rect(592,948,412,288,r.EDGE,16)+r.rect(594,950,408,284,'#FFFFFF',15)+r.picture('bp-jobs',610,962,376,262)
s+=r.stamp(w,h); save('bp2',s,w,h,'Adoption mattered just as much as features.')
