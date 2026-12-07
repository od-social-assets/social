"""Rebuild editable SVG masters from content.json. Optional --png uses Inkscape."""
from pathlib import Path
from base64 import b64encode
from xml.sax.saxutils import escape
import json, sys, subprocess, textwrap
from concurrent.futures import ThreadPoolExecutor
P=Path(__file__).resolve().parent
D='#1E222D'; G='#09D34C'; W='#FFFFFF'; M='#DCF8E4'; SOFT='#F2F5F3'
def rect(x,y,w,h,fill,rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
def path(d,c,stroke=3):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{stroke}" stroke-linejoin="round" stroke-linecap="round"/>'
def circle(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def picture(name,x,y,w,h,fit='meet'):
    encoded=b64encode((P/'assets'/f'{name}.png').read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid {fit}" xlink:href="data:image/png;base64,{encoded}"/>'
CARD='#F6F7F9'; EDGE='#EEF0F3'; MUTED='#6B7280'; BODY='#4B5563'
def text(x,y,value,size=32,weight=400,color=D,track=0,anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Roboto, Arial, sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="{size*track:.2f}" fill="{color}">{escape(value)}</text>'
def title(a,x,y,size,hero=False,dual=True,center=False):
    return ''.join(text(x,y+i*size*(1.08 if hero else 1.15),s,size,700 if hero else 600,MUTED if i and dual else D,-.05 if hero else -.03,'middle' if center else 'start') for i,s in enumerate(a['title']))
def logo(x,y,width=203):
    return (P/'assets/wordmark.svg').read_text().replace('<svg ',f'<svg x="{x}" y="{y}" width="{width}" height="{width*94.32/631.78}" ',1)
def card(x,y,w,h,r=40):
    return rect(x,y,w,h,EDGE,r)+rect(x+2,y+2,w-4,h-4,CARD,r-2)
def clipped(id,x,y,w,h,r,inner):
    return f'<defs><clipPath id="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs><g clip-path="url(#{id})">{inner}</g>'
def wash(w,h):
    gradients=''; surface=rect(0,0,w,h,W)
    for i,(cx,cy,rx,ry,col,op) in enumerate([(0,.22,.60,.45,G,.21),(1,.44,.55,.42,'#0096FF',.25),(.5,.32,.50,.35,'#14B8A6',.12)]):
        gradients+=f'<radialGradient id="wash{i}"><stop stop-color="{col}" stop-opacity="{op}"/><stop offset=".7" stop-color="{col}" stop-opacity="0"/></radialGradient>'
        surface+=f'<ellipse cx="{cx*w}" cy="{cy*h}" rx="{rx*w}" ry="{ry*h}" fill="url(#wash{i})"/>'
    gradient='<linearGradient id="curves"><stop stop-color="white"/><stop offset=".5" stop-color="white" stop-opacity=".45"/><stop offset="1" stop-color="white"/></linearGradient>'
    curves=''.join(f'<path d="{a["d"]}" fill="none" stroke="url(#curves)" stroke-width="{2 if a["class"]=="strong" else 1.5}" opacity="{1 if a["class"]=="strong" else .7}"/>' for a in json.loads((P/'hero-curves.json').read_text()))
    return f'<defs>{gradients}{gradient}</defs>{surface}<g transform="scale({w/1440} {h/1100})">{curves}</g>'
def console(w,h):
    defs='<defs><radialGradient id="glow"><stop stop-color="#09D34C" stop-opacity=".4"/><stop offset=".7" stop-color="#09D34C" stop-opacity="0"/></radialGradient><pattern id="dots" width="33" height="33" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.8" fill="white" opacity=".11"/></pattern></defs>'
    return defs+rect(0,0,w,h,D)+f'<ellipse cx="{w*.5}" cy="{h*.66}" rx="{w*.7}" ry="{h*.42}" fill="url(#glow)"/>'+rect(0,0,w,h,'url(#dots)')
def pill(x,y,w,label):
    return rect(x,y,w,76,'#323846',38)+text(x+w/2,y+49,label,30,700,W,anchor='middle')
def stamp(w,h,page=None,dark=False):
    col='#9CA3AF' if dark else MUTED
    return text(72,h-47,'onedirectory.com',26,400,col)+ (text(w-72,h-47,f'{page} / 7',26,500,col,anchor='end') if page else '')
def stage(name,x,y,w,h,pad=30):
    return card(x,y,w,h,32)+picture(name,x+pad,y+pad,w-pad*2,h-pad*2)
def render(key,a):
    l=a['layout'];theme=a.get('theme')
    page=int(key.split('/')[1][:2]) if key.startswith('carousel/') else None
    w,h=(1200,627) if l=='link' or theme=='hero' else (1080,1350 if page or l in ['feature','office','background'] else 1080)
    dark=l=='step' and a.get('image')=='org-chart-reporting-line'
    s=console(w,h) if dark else rect(0,0,w,h,W)
    if l in ['cover','close','editorial']:s+=wash(w,h)
    if l!='background':s+=logo(72,66,260).replace('#2d2e34', W if dark else '#2d2e34')
    if l in ['feature','step','profile']:
        s+=text(72,204,a['label'],32,700,W if dark else D)
        s+=title(a,68,321,103,dual=True).replace(D,W if dark else D).replace(MUTED,'#9CA3AF' if dark else MUTED)
        s+=text(72,524,a['detail'],34,400,'#D1D5DB' if dark else BODY)
        # Preserve the product demonstration with a contained, proportional image.
        s+=stage(a['image'],48,599,984,636,28)
    elif l=='office':
        s+=text(72,206,a['label'],32,700)+title(a,68,326,105)
        s+=text(72,530,a['detail'],34,400,BODY)
        s+=stage(a['image'],48,641,984,555,28)
    elif l=='cover':
        s+=text(72,211,a['label'],32,700)
        s+=title(a,68,347,109,hero=True,dual=True)
        s+=text(72,568,a['detail'],34,400,BODY)
        s+=picture(a['image'],48,688,984,545)
    elif l=='editorial':
        s+=text(72,211,a['label'],32,700)
        s+=title(a,66,352,133,hero=True,dual=True)
        s+=text(72,579,a['detail'],34,400,BODY)
        s+=picture(a['image'],254,660,772,351)
    elif l=='close':
        s+=text(72,211,a['label'],32,700)
        s+=title(a,68,347,126,hero=True,dual=True)
        s+=text(72,578,a['detail'],34,400,BODY)
        s+=pill(72,641,383,a['action'])
        s+=stage(a['image'],48,793,984,444,24)
    elif l=='metric':
        s+=text(72,207,a['label'],32,700)
        s+=text(59,505,a['value'],290,700,D,-.05)
        s+=title(a,72,626,73,dual=False)
        # One cell per percentage point, in ten readable rows and columns.
        for i in range(100):
            s+=rect(736+i%10*25,307+i//10*25,18,18,G if i<a['filled'] else '#E4E7EB',4)
        s+=path('M72 804 H1008',EDGE,2)
        for i,line in enumerate(textwrap.wrap(a['detail'],width=38)):
            s+=text(72,870+i*48,line,34,400,BODY)
        s+=text(72,995,a['source'],25,500,MUTED)
    elif l=='quote':
        s+=text(72,206,a['label'],32,700)
        panel=rect(48,265,984,718,'#008264')+picture(a['image'],658,265,374,718,'slice')+picture(a['customer_logo'],96,316,230,100)
        for i,line in enumerate(a['title']):panel+=text(96,548+i*82,line,69,500,W,-.03)
        panel+=text(96,844,a['detail'],32,500,W)+text(96,893,a['note'],25,400,W)
        s+=clipped('quote',48,265,984,718,24,panel)
    elif l=='link':
        s+=text(72,220,a['label'],28,700)+title(a,69,324,74)
        s+=text(72,510,a['detail'],31,400,BODY)
        s+=stage(a['image'],680,88,472,451,16)
    elif l=='question':
        s+=text(72,207,a['label'],32,700)+title(a,68,334,100)
        for i,(item,img) in enumerate(zip(a['items'],a['images'])):
            y=441+i*266
            s+=card(48,y,984,230,32)+text(88,y+128,item,51,600,D,-.02)
            s+=clipped('row'+str(i),719,y+24,281,182,16,picture(img,719,y+24,281,182,'slice'))
    elif l=='background':
        if theme=='console':s+=console(w,h)
        elif theme=='hero':s+=wash(w,h)
        else:s+=card(48,599,984,636,32)
    if l not in ['background','metric']:s+=stamp(w,h,page,dark)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{escape(" ".join(a.get("title",[])) or key)}</title>{s}</svg>'
    master=P/'templates'/(key+'.svg');master.parent.mkdir(parents=True,exist_ok=True);master.write_text(svg)
    if '--png' in sys.argv:
        dest=P/'examples'/(key+'.png');dest.parent.mkdir(parents=True,exist_ok=True)
        import shutil
        if shutil.which('inkscape'):
            subprocess.run(['inkscape',str(master),'--export-filename='+str(dest)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        else:
            # Cloud agents: rsvg-convert is installed; Roboto must be in ~/.fonts (see setup_fonts.sh).
            subprocess.run(['rsvg-convert','-o',str(dest),str(master)],check=True)
if __name__=='__main__':
    data=json.loads((P/'content.json').read_text())
    with ThreadPoolExecutor(4) as pool:list(pool.map(lambda item:render(*item),data.items()))
