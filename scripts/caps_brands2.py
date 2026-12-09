from paths import BASE_SVG, PREVIEW
import sys, math, cairosvg
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cap import add
from caps_brands import capA, CX, CY, F, BR
from PIL import Image, ImageDraw, ImageFont
def jetbrains():
    return (f'<rect x="{CX-20}" y="{CY-20}" width="40" height="40" fill="#000" stroke="#fff" stroke-width="2"/>'
            f'<text x="{CX-14}" y="{CY+4}" {F} font-size="17" fill="#fff">JB</text>'
            f'<rect x="{CX-14}" y="{CY+10}" width="15" height="3.5" fill="#fff"/>')
def linux():
    return (f'<ellipse cx="{CX}" cy="{CY+2}" rx="17" ry="21" fill="#111" stroke="#fff" stroke-width="2"/>'
            f'<ellipse cx="{CX}" cy="{CY+8}" rx="11" ry="13" fill="#fff"/>'
            f'<circle cx="{CX-6}" cy="{CY-8}" r="4.5" fill="#fff"/><circle cx="{CX+6}" cy="{CY-8}" r="4.5" fill="#fff"/>'
            f'<circle cx="{CX-5}" cy="{CY-7.5}" r="2" fill="#111"/><circle cx="{CX+5}" cy="{CY-7.5}" r="2" fill="#111"/>'
            f'<path d="M {CX-7} {CY-1} Q {CX} {CY-5} {CX+7} {CY-1} Q {CX} {CY+6} {CX-7} {CY-1} Z" fill="#FCC624" stroke="#c08a00" stroke-width="1"/>')
def kafka():
    pts=[(CX,CY-18),(CX,CY),(CX,CY+18),(CX+15,CY-9),(CX+15,CY+9)]
    o=''.join(f'<line x1="{CX}" y1="{CY}" x2="{x}" y2="{y}" stroke="#fff" stroke-width="3"/>' for x,y in pts)
    o+=f'<line x1="{CX}" y1="{CY-18}" x2="{CX}" y2="{CY+18}" stroke="#fff" stroke-width="3"/>'
    for i,(x,y) in enumerate(pts):
        r=7 if i==1 else 5
        o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="3"/>'
    return o
def grafana():
    o=''
    for i in range(10):
        o+=f'<path d="M {CX-4} {CY-24} L {CX} {CY-31} L {CX+4} {CY-24} Z" fill="#FBCA0A" transform="rotate({i*36} {CX} {CY})"/>'
    o+=f'<circle cx="{CX}" cy="{CY}" r="20" fill="#FBCA0A"/>'
    o+=f'<circle cx="{CX}" cy="{CY}" r="11" fill="none" stroke="#F46800" stroke-width="5"/>'
    o+=f'<path d="M {CX+11} {CY} L {CX+18} {CY}" stroke="#F46800" stroke-width="5" stroke-linecap="round"/>'
    return o
def node():
    R=22;pts=[(CX+R*math.cos(math.radians(a)),CY+R*math.sin(math.radians(a))) for a in range(-90,270,60)]
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="#fff" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
            f'<text x="{CX}" y="{CY+7}" {F} font-size="19" fill="#339933" text-anchor="middle">JS</text>')
def kotlin():
    return ('<defs><linearGradient id="ktG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#E44857"/><stop offset="0.5" stop-color="#C711E1"/><stop offset="1" stop-color="#7F52FF"/></linearGradient></defs>'
            f'<path d="M {CX-20} {CY-20} L {CX+20} {CY-20} L {CX} {CY} L {CX+20} {CY+20} L {CX-20} {CY+20} Z" fill="url(#ktG)" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
BR2=[('JetBrains','#1a1a1a',jetbrains(),'#FC31FE'),('Linux','#2b2b2b',linux(),'#FCC624'),('Kafka','#231F20',kafka(),'#d9d9d9'),
     ('Grafana','#F46800',grafana(),None),('Node.js','#339933',node(),None),('Kotlin','#7F52FF',kotlin(),'#E44857')]
def grid(brs,path,cols):
    base=open(BASE_SVG).read()
    T=300;TH=330;rows=(len(brs)+cols-1)//cols
    img=Image.new('RGB',(cols*T,rows*(TH+10)),'white');d=ImageDraw.Draw(img)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for i,(n,col,lg,vis) in enumerate(brs):
        idn=n.lower().replace('.','')
        fn=fPREVIEW+'/cap/brand/rabbit-cap-{idn}.svg'; open(fn,'w').write(add(base,capA(col,lg,idn,vis)))
        cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',output_width=1024,output_height=1024)
        im=Image.open(fn[:-4]+'.png').convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im)
        t=bg.crop((290,110,730,560)).resize((T-10,TH-40),Image.LANCZOS).convert('RGB')
        x,y=(i%cols)*T,(i//cols)*(TH+10); img.paste(t,(x+5,y+30)); d.text((x+T//2,y+6),n,fill='black',font=font,anchor='mt')
    img.save(path)
if __name__=='__main__':
    grid(BR2,PREVIEW+'/cap/brand/caps-new6.png',3)
    grid(BR+BR2,PREVIEW+'/cap/brand/caps-all16.png',4)
