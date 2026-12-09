from paths import BASE_SVG, PREVIEW
import re, random, cairosvg
from PIL import Image, ImageDraw, ImageFont
OUT='#1f120c'
base=open(BASE_SVG).read()
def lg(id,c1,c2,x2=0,y2=1): return f'<linearGradient id="{id}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
SH=f'<ellipse cx="511" cy="935" rx="210" ry="26" fill="#000" opacity="0.18"/>'
def office():
    o='<defs>'+lg('ofW','#eef2f7','#dfe6ef')+lg('ofS','#9fd8ff','#e6f6ff')+'</defs>'
    o+='<rect width="1024" height="1024" fill="url(#ofW)"/>'
    o+=f'<rect x="80" y="120" width="300" height="360" rx="10" fill="url(#ofS)" stroke="#6b7a8c" stroke-width="10"/><path d="M 230 120 L 230 480 M 80 300 L 380 300" stroke="#6b7a8c" stroke-width="8"/>'
    o+='<path d="M 100 470 L 150 380 L 190 430 L 240 350 L 300 440 L 360 400 L 360 470 Z" fill="#b8c6d6" opacity="0.8"/>'
    o+=f'<rect x="700" y="150" width="250" height="160" rx="8" fill="#fff" stroke="#6b7a8c" stroke-width="8"/>'
    for i,(c,h) in enumerate([('#ff7a59',60),('#33b5a5',100),('#7a5cff',80),('#ffb300',120)]):
        o+=f'<rect x="{730+i*52}" y="{290-h}" width="34" height="{h}" fill="{c}"/>'
    o+=f'<path d="M 860 230 L 900 230" stroke="#6b7a8c" stroke-width="0"/>'
    o+='<rect x="0" y="820" width="1024" height="204" fill="#c9a27a"/><path d="M 0 820 L 1024 820" stroke="#a98159" stroke-width="6"/>'
    for x in range(0,1024,128): o+=f'<path d="M {x} 820 L {x-40} 1024" stroke="#b58d65" stroke-width="3"/>'
    o+=(f'<path d="M 830 820 L 840 700 L 900 700 L 910 820 Z" fill="#e8e1d6" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M 870 700 C 830 640 820 600 850 590 C 860 630 866 660 870 700 C 880 640 900 600 930 600 C 920 640 890 680 870 700 C 860 650 870 560 890 550 C 896 600 884 660 870 700 Z" fill="#4caf50" stroke="#1f4d1f" stroke-width="4" stroke-linejoin="round"/>')
    o+=f'<g opacity="0.9"><rect x="90" y="700" width="200" height="16" rx="4" fill="#5a4636"/><rect x="110" y="716" width="12" height="104" fill="#5a4636"/><rect x="258" y="716" width="12" height="104" fill="#5a4636"/><rect x="130" y="620" width="110" height="74" rx="6" fill="#2b2f38" stroke="{OUT}" stroke-width="4"/><rect x="138" y="628" width="94" height="56" rx="3" fill="#6fd3ff"/><rect x="175" y="694" width="20" height="8" fill="#2b2f38"/><rect x="250" y="672" width="22" height="28" rx="4" fill="#fff" stroke="{OUT}" stroke-width="3"/></g>'
    return o
def forest():
    o='<defs>'+lg('foS','#bfe8ff','#eaf8e6')+lg('foG','#7cc35b','#4d9a3a')+'</defs><rect width="1024" height="1024" fill="url(#foS)"/>'
    o+='<circle cx="830" cy="170" r="70" fill="#fff3b0"/>'
    o+='<path d="M 0 700 C 200 600 400 640 560 680 C 720 620 900 600 1024 660 L 1024 1024 L 0 1024 Z" fill="#a8d88a"/>'
    random.seed(3)
    def tree(x,y,s,c1,c2):
        return (f'<rect x="{x-8*s}" y="{y-10*s}" width="{16*s}" height="{60*s}" rx="{4*s}" fill="#7a4a2a" stroke="{OUT}" stroke-width="{3*s}"/>'
                f'<path d="M {x} {y-190*s} L {x+70*s} {y-60*s} L {x+40*s} {y-60*s} L {x+90*s} {y+10*s} L {x-90*s} {y+10*s} L {x-40*s} {y-60*s} L {x-70*s} {y-60*s} Z" fill="{c1}" stroke="{c2}" stroke-width="{5*s}" stroke-linejoin="round"/>')
    for x,y,s in [(90,720,1.1),(250,700,0.8),(780,700,0.85),(940,730,1.2),(400,690,0.6),(640,690,0.6)]:
        o+=tree(x,y,s,'#3f8f4a','#255c2e')
    o+='<path d="M 0 820 C 300 790 700 790 1024 820 L 1024 1024 L 0 1024 Z" fill="url(#foG)"/>'
    for x,y,c in [(160,900,'#ff6b8a'),(840,910,'#ffd54f'),(260,960,'#fff'),(760,970,'#ff6b8a')]:
        o+=''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="7" fill="{c}"/>' for dx,dy in [(0,-9),(9,0),(0,9),(-9,0)])+f'<circle cx="{x}" cy="{y}" r="6" fill="#ffb300"/>'
    o+=f'<path d="M 120 840 Q 140 800 160 840 Z" fill="#c0392b" stroke="{OUT}" stroke-width="0"/>'
    return o
def beach():
    o='<defs>'+lg('beS','#5ec8ff','#c9efff')+lg('beW','#1fa3d6','#58d0e6')+'</defs><rect width="1024" height="1024" fill="url(#beS)"/>'
    o+='<circle cx="820" cy="190" r="80" fill="#ffd54f"/><circle cx="820" cy="190" r="104" fill="#ffd54f" opacity="0.25"/>'
    o+='<path d="M 120 220 q 30 -30 60 0 q 30 -20 50 10 l -110 0 z M 420 150 q 30 -30 60 0 q 30 -20 50 10 l -110 0 z" fill="#fff"/>'
    o+='<rect x="0" y="640" width="1024" height="200" fill="url(#beW)"/>'
    for y in (680,730,780): o+=f'<path d="M 40 {y} q 20 -10 40 0 M 300 {y+12} q 20 -10 40 0 M 640 {y} q 20 -10 40 0 M 880 {y+10} q 20 -10 40 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
    o+='<path d="M 0 800 C 250 770 500 790 1024 770 L 1024 1024 L 0 1024 Z" fill="#f3d9a4"/>'
    o+='<path d="M 0 800 C 250 770 500 790 1024 770" fill="none" stroke="#fff" stroke-width="10" opacity="0.8"/>'
    o+=(f'<path d="M 130 880 C 140 760 170 620 220 520 L 236 528 C 196 630 170 760 160 880 Z" fill="#a0703f" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>')
    for a,(dx,dy) in enumerate([(-110,40),(-90,-40),(20,-80),(110,-20),(100,60)]):
        o+=f'<path d="M 228 524 Q {228+dx*0.5} {524+dy-40} {228+dx} {524+dy} Q {228+dx*0.5} {524+dy*0.4} 228 524 Z" fill="#3f9a4a" stroke="#1f4d1f" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<circle cx="236" cy="540" r="10" fill="#7a4a2a"/><circle cx="220" cy="544" r="10" fill="#7a4a2a"/>'
    o+=f'<path d="M 800 900 L 850 640" stroke="#fff" stroke-width="8"/><path d="M 700 680 Q 850 560 1000 680 Z" fill="#ff5a4f" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/><path d="M 800 680 Q 850 570 900 680" fill="#fff" stroke="{OUT}" stroke-width="3"/>'
    return o
def city():
    o='<defs>'+lg('ciS','#2a2a6e','#ff8a6b')+'</defs><rect width="1024" height="1024" fill="url(#ciS)"/>'
    o+='<circle cx="760" cy="330" r="70" fill="#ffcf6b" opacity="0.9"/>'
    random.seed(7)
    for layer,(col,wcol,hmin,hmax,y0) in enumerate([('#4b3f7a','#8e7cc3',250,460,820),('#2b2350','#ffd36b',180,380,840)]):
        x=-20
        while x<1040:
            w=random.randint(70,130); h=random.randint(hmin,hmax)
            o+=f'<rect x="{x}" y="{y0-h}" width="{w}" height="{h+30}" fill="{col}"/>'
            if layer==1:
                for wy in range(y0-h+20,y0-20,28):
                    for wx in range(x+12,x+w-14,22):
                        if random.random()<0.45: o+=f'<rect x="{wx}" y="{wy}" width="10" height="14" fill="{wcol}"/>'
            x+=w+random.randint(4,18)
    o+='<rect x="0" y="830" width="1024" height="194" fill="#3d3d4a"/><rect x="0" y="830" width="1024" height="20" fill="#5a5a6a"/>'
    for x in range(20,1024,140): o+=f'<rect x="{x}" y="950" width="70" height="10" rx="4" fill="#ffd54f"/>'
    for x in (120,900):
        o+=f'<rect x="{x-5}" y="620" width="10" height="220" fill="#22222e"/><path d="M {x} 625 Q {x} 600 {x+40} 600" fill="none" stroke="#22222e" stroke-width="8"/><circle cx="{x+44}" cy="608" r="12" fill="#fff3b0"/><circle cx="{x+44}" cy="608" r="30" fill="#fff3b0" opacity="0.25"/>'
    return o
BG=[('офис',office()),('лес',forest()),('пляж',beach()),('город',city())]
def with_bg(svg,bg):
    i=svg.index('>',svg.index('<svg'))+1
    return svg[:i]+f'<g id="background">{bg}{SH}</g>'+svg[i:]
if __name__=='__main__':
    import sys
    srcs=sys.argv[1:] or [BASE_SVG]
    tiles=[]
    for k,(n,bg) in enumerate(BG):
        fn=fPREVIEW+'/bg/bg-{k}.svg'; open(fn,'w').write(with_bg(open(srcs[k%len(srcs)]).read(),bg))
        cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',output_width=600,output_height=600); tiles.append((n,fn[:-4]+'.png'))
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
    img=Image.new('RGB',(2*610,2*640),'white');d=ImageDraw.Draw(img)
    for i,(n,p) in enumerate(tiles):
        x,y=(i%2)*610,(i//2)*640; d.text((x+300,y+8),n,fill='black',font=font,anchor='mt'); img.paste(Image.open(p).convert('RGB'),(x+5,y+36))
    img.save(PREVIEW+'/bg/backgrounds.png')
