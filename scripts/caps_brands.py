from paths import BASE_SVG, PREVIEW
import sys, math, cairosvg
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cap import add
from PIL import Image, ImageDraw, ImageFont
OUT='#1f120c'
def shade(h,f):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    if f>0: r,g,b=[int(c+(255-c)*f) for c in (r,g,b)]
    else: r,g,b=[int(c*(1+f)) for c in (r,g,b)]
    return f'#{r:02x}{g:02x}{b:02x}'
def capA(base, logo, idn, visor=None):
    c1,c2,c3=shade(base,0.25),base,(visor or shade(base,-0.35))
    seam=shade(base,-0.25)
    return (f'<g id="headwear"><g id="hat-cap-{idn}">'
     f'<defs><radialGradient id="capG-{idn}" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
     f'<path d="M 438 352 C 436 304 466 270 511 270 C 556 270 586 304 584 352 Q 511 338 438 352 Z" fill="url(#capG-{idn})" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
     f'<path d="M 511 272 C 516 290 508 315 506 344 M 511 272 C 548 290 564 314 570 343 M 511 272 C 480 290 466 314 460 343" fill="none" stroke="{seam}" stroke-width="3" stroke-linecap="round"/>'
     f'<g id="logo-{idn}">{logo}</g>'
     '<path d="M 452 324 C 455 304 466 290 480 284" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.4"/>'
     f'<path d="M 470 346 Q 540 336 584 348 C 612 350 646 356 660 368 C 668 376 656 384 640 384 C 600 386 545 378 500 368 C 480 364 466 356 470 346 Z" fill="{c3}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
     '<path d="M 500 354 Q 580 350 642 370" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.25"/>'
     f'<circle cx="511" cy="270" r="7" fill="{c2}" stroke="{OUT}" stroke-width="4"/>'
     '</g></g>')
CX,CY=518,312  # logo centre on cap front
F='font-family="DejaVu Sans, Arial, sans-serif" font-weight="bold"'
def tf():  # Terraform: 4 parallelograms
    s=7;g=[(0,0),(1.15,0.65),(1.15,-0.65),(0,1.3)]
    out=''
    for dx,dy in [(-12,-14),(0,-7),(12,-14),(0,9)]:
        pass
    # draw: col1 (x-14) one block at y, col2 (x) two blocks, col3 (x+14) one block
    def blk(x,y): return f'<path d="M {x} {y} l 11 6.5 l 0 13 l -11 -6.5 Z" fill="#fff"/>'
    return blk(CX-20,CY-22)+blk(CX-7,CY-15)+blk(CX-7,CY+1)+blk(CX+6,CY-22)
def docker():
    o=''
    for (c,r) in [(0,0),(1,0),(2,0),(3,0),(4,0),(1,-1),(2,-1),(3,-1),(3,-2)]:
        o+=f'<rect x="{CX-26+c*10}" y="{CY-2+r*9}" width="8.5" height="7.5" fill="#fff"/>'
    o+=f'<path d="M {CX-30} {CY+8} L {CX+26} {CY+8} Q {CX+30} {CY-2} {CX+36} {CY+2} Q {CX+30} {CY+24} {CX} {CY+26} Q {CX-24} {CY+26} {CX-30} {CY+8} Z" fill="#fff"/>'
    return o
def k8s():
    R=22;pts=[(CX+R*math.sin(2*math.pi*i/7),CY-R*math.cos(2*math.pi*i/7)) for i in range(7)]
    o=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<circle cx="{CX}" cy="{CY}" r="11" fill="none" stroke="#326CE5" stroke-width="3.5"/><circle cx="{CX}" cy="{CY}" r="3.5" fill="#326CE5"/>'
    for i in range(7):
        a=2*math.pi*i/7; o+=f'<line x1="{CX+4*math.sin(a):.1f}" y1="{CY-4*math.cos(a):.1f}" x2="{CX+18*math.sin(a):.1f}" y2="{CY-18*math.cos(a):.1f}" stroke="#326CE5" stroke-width="3" stroke-linecap="round"/>'
    return o
def react():
    o=''.join(f'<ellipse cx="{CX}" cy="{CY}" rx="25" ry="9.5" fill="none" stroke="#61DAFB" stroke-width="3.5" transform="rotate({a} {CX} {CY})"/>' for a in (0,60,120))
    return o+f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="#61DAFB"/>'
def aws():
    return (f'<text x="{CX}" y="{CY+4}" {F} font-size="24" fill="#fff" text-anchor="middle">aws</text>'
            f'<path d="M {CX-20} {CY+12} Q {CX} {CY+22} {CX+20} {CY+11}" fill="none" stroke="#FF9900" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M {CX+13} {CY+8} L {CX+22} {CY+10} L {CX+19} {CY+18}" fill="none" stroke="#FF9900" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
def git():
    o=f'<rect x="{CX-17}" y="{CY-17}" width="34" height="34" rx="6" fill="#fff" transform="rotate(45 {CX} {CY})"/>'
    c='#F05032'
    o+=f'<path d="M {CX-7} {CY-13} L {CX-7} {CY+9} M {CX-7} {CY-6} Q {CX+7} {CY-6} {CX+7} {CY+2}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/>'
    for x,y in [(CX-7,CY-12),(CX-7,CY+10),(CX+7,CY+3)]: o+=f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>'
    return o
def python():
    b,y='#3776AB','#FFD43B'
    o=f'<path d="M {CX-2} {CY-22} C {CX-16} {CY-22} {CX-16} {CY-16} {CX-16} {CY-8} L {CX-16} {CY-4} L {CX} {CY-4} L {CX} {CY-1} L {CX-20} {CY-1} C {CX-26} {CY-1} {CX-26} {CY+14} {CX-20} {CY+14} L {CX-12} {CY+14} L {CX-12} {CY+6} C {CX-12} {CY+2} {CX-8} {CY+2} {CX-4} {CY+2} L {CX+8} {CY+2} C {CX+12} {CY+2} {CX+14} {CY} {CX+14} {CY-4} L {CX+14} {CY-14} C {CX+14} {CY-20} {CX+8} {CY-22} {CX-2} {CY-22} Z" fill="{b}" stroke="#fff" stroke-width="1.5"/>'
    o+=f'<g transform="rotate(180 {CX} {CY})"><path d="M {CX-2} {CY-22} C {CX-16} {CY-22} {CX-16} {CY-16} {CX-16} {CY-8} L {CX-16} {CY-4} L {CX} {CY-4} L {CX} {CY-1} L {CX-20} {CY-1} C {CX-26} {CY-1} {CX-26} {CY+14} {CX-20} {CY+14} L {CX-12} {CY+14} L {CX-12} {CY+6} C {CX-12} {CY+2} {CX-8} {CY+2} {CX-4} {CY+2} L {CX+8} {CY+2} C {CX+12} {CY+2} {CX+14} {CY} {CX+14} {CY-4} L {CX+14} {CY-14} C {CX+14} {CY-20} {CX+8} {CY-22} {CX-2} {CY-22} Z" fill="{y}" stroke="#fff" stroke-width="1.5"/></g>'
    o+=f'<circle cx="{CX-8}" cy="{CY-15}" r="2.5" fill="#fff"/><circle cx="{CX+8}" cy="{CY+15}" r="2.5" fill="#fff"/>'
    return o
def rust():
    o=''
    for i in range(16):
        a=2*math.pi*i/16; o+=f'<rect x="{CX-3}" y="{CY-25}" width="6" height="8" fill="#fff" transform="rotate({i*22.5} {CX} {CY})"/>'
    o+=f'<circle cx="{CX}" cy="{CY}" r="19" fill="#fff"/><text x="{CX}" y="{CY+9}" {F} font-size="26" fill="#000" text-anchor="middle">R</text>'
    return o
def golang():
    return (f'<text x="{CX+2}" y="{CY+10}" {F} font-style="italic" font-size="30" fill="#fff" text-anchor="middle">GO</text>'
            f'<path d="M {CX-34} {CY-6} L {CX-22} {CY-6} M {CX-38} {CY+1} L {CX-24} {CY+1} M {CX-34} {CY+8} L {CX-26} {CY+8}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
def ubuntu():
    o=f'<circle cx="{CX}" cy="{CY}" r="15" fill="none" stroke="#fff" stroke-width="6"/>'
    for a in (0,120,240):
        r=math.radians(a-90); x=CX+19*math.cos(r); y=CY+19*math.sin(r)
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#E95420" /><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#fff"/>'
    return o
def bash():
    return (f'<path d="M {CX-20} {CY-10} L {CX-8} {CY} L {CX-20} {CY+10}" fill="none" stroke="#4AF626" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M {CX-2} {CY+11} L {CX+18} {CY+11}" stroke="#4AF626" stroke-width="5" stroke-linecap="round"/>')
BR=[('Terraform','#7B42BC',tf(),None),('Docker','#2496ED',docker(),None),('Kubernetes','#326CE5',k8s(),None),
    ('React','#20232A',react(),None),('AWS','#232F3E',aws(),'#FF9900'),('Git','#F05032',git(),None),
    ('Python','#2b5b84',python(),'#FFD43B'),('Rust','#1a1a1a',rust(),'#CE422B'),('Go','#00ADD8',golang(),None),
    ('Ubuntu','#E95420',ubuntu(),None)]
if __name__=='__main__':
    base=open(BASE_SVG).read()
    T=300;TH=330;img=Image.new('RGB',(5*T,2*TH+20),'white');d=ImageDraw.Draw(img)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for i,(n,col,lg,vis) in enumerate(BR):
        idn=n.lower()
        fn=fPREVIEW+'/cap/brand/rabbit-cap-{idn}.svg'; open(fn,'w').write(add(base,capA(col,lg,idn,vis)))
        cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',output_width=1024,output_height=1024)
        im=Image.open(fn[:-4]+'.png').convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im)
        t=bg.crop((290,110,730,560)).resize((T-10,TH-40),Image.LANCZOS).convert('RGB')
        x,y=(i%5)*T,(i//5)*(TH+10); img.paste(t,(x+5,y+30)); d.text((x+T//2,y+6),n,fill='black',font=font,anchor='mt')
    img.save(PREVIEW+'/cap/brand/caps-10.png')
