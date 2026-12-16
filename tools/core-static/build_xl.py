import sys; sys.path.insert(0,'.')
import render as r, subprocess
from PIL import Image
from pathlib import Path
im=Image.open('assets/directory-console-overview.png').convert('RGB')
im.crop((1294,232,1844,506)).resize((1650,822),Image.LANCZOS).save('assets/sync-crop.png')
XL='#4B5563'
def head(w,h,label,lines,size,top=206,y0=322,lh=1.12):
    s=r.rect(0,0,w,h,r.W)+r.wash(w,h)+r.logo(72,66,260)+r.text(72,top,label,32,700)
    for i,(t,c) in enumerate(lines): s+=r.text(68,y0+i*size*lh,t,size,600,c,-.03)
    return s
def fileicon(x,y):
    return r.rect(x,y,64,64,'#E9ECF0',14)+r.rect(x+15,y+15,34,34,'none',4).replace('fill="none"',f'fill="none" stroke="{XL}" stroke-width="4"')+r.path(f'M{x+15} {y+27} H{x+49} M{x+15} {y+38} H{x+49} M{x+29} {y+15} V{y+49}',XL,3)
def save(name,s,w,h,title):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{title}</title>{s}</svg>'
    Path(name+'.svg').write_text(svg); subprocess.run(['rsvg-convert','-o',name+'.png',name+'.svg'],check=True)
# XL1
w,h=1080,1350
s=head(w,h,'Spreadsheet or directory?',[('Four staff lists.',r.D),('Which one is right?',r.MUTED)],104)
s+=r.text(72,524,'OneDirectory keeps one, synced from Microsoft 365.',34,400,r.BODY)
files=[('Staff list','HR, saved in October'),('Staff list v2','IT, shared folder'),('Staff list FINAL','Operations, emailed'),('Phone list (new)','Front desk, printed')]
for i,(a,b) in enumerate(files):
    x=48+(i%2)*500; y=584+(i//2)*146
    s+=r.card(x,y,484,130,28)+fileicon(x+28,y+33)+r.text(x+114,y+60,a,34,600,r.D,-.01)+r.text(x+114,y+99,b,26,400,r.MUTED)
s+=r.text(72,932,'OneDirectory, sample company',30,700)
# product card
s+=r.rect(48,958,984,300,'#FFFFFF',32).replace('/>','  stroke="#09D34C" stroke-width="4"/>')
s+=r.clipped('sync',52,962,976,292,28,r.picture('sync-crop',432,972,572,264)+r.text(84,1088,'One list,',52,600,r.D,-.02)+r.text(84,1150,'kept in sync.',52,600,r.MUTED,-.02))
s+=r.stamp(w,h)
save('xl1',s,w,h,'Four staff lists. Which one is right?')
# XL2
s=head(w,h,'Spreadsheet or directory?',[('She left on Friday.',r.D),('The spreadsheet',r.MUTED),('didn’t notice.',r.MUTED)],104,lh=1.1)
s+=r.text(72,622,'Disable her Entra ID account and she’s out of OneDirectory.',34,400,r.BODY)
x0,y0,W,rowh=48,676,984,92
s+=r.rect(x0,y0,W,566,EDGE:='#D5DAE1',28)
inner=r.rect(x0+2,y0+2,W-4,562,'#FFFFFF',0)
inner+=r.rect(x0,y0,W,64,r.D)+r.text(x0+32,y0+43,'Staff list.xlsx',30,600,'#FFFFFF')
cols=[(72,'',0),(300,'A'),(330,'B'),(282,'C')]
inner+=r.rect(x0,y0+64,W,42,'#F1F3F5')
cx=[x0+72,x0+392,x0+722]
for c,l in zip(cx,'ABC'): inner+=r.text(c+150,y0+94,l,24,500,r.MUTED,anchor='middle')
rows=[('Name','Job title','Phone'),('Maya Lind','Payroll Manager','ext. 204'),('Nina Cole','Office Manager','ext. 211'),('Omar Reyes','Buyer','ext. 198'),('Priya Shah','IT Support','ext. 230')]
for i,row in enumerate(rows):
    y=y0+106+i*rowh
    if i==2: inner+=r.rect(x0,y,W,rowh,'#FDECEC')
    inner+=r.text(x0+36,y+57,str(i+1),24,500,r.MUTED,anchor='middle')
    for c,t in zip(cx,row): inner+=r.text(c+22,y+58,t,34,700 if i==0 else (600 if i==2 else 400),'#B42318' if i==2 else r.D)
    inner+=r.path(f'M{x0} {y} H{x0+W}','#E4E7EB',2)
for c in cx: inner+=r.path(f'M{c} {y0+64} V{y0+566}','#E4E7EB',2)
s+=r.clipped('sheet',x0+2,y0+2,W-4,562,26,inner)
s+=r.stamp(w,h)
save('xl2',s,w,h,'She left on Friday. The spreadsheet didn’t notice.')
