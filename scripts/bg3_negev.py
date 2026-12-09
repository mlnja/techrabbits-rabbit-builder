import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
OLB='#3a2418'
def negev():
    R=random.Random(21)
    d=('<defs>'+lg('nsky',[(0,'#3f6fb6'),(0.45,'#9fb9d8'),(0.75,'#ffd3a0'),(1,'#ffb37a')])+rg('nsun',[(0,'#fff3c8','1'),(0.25,'#ffe2a0','0.6'),(1,'#ffcf8a','0')])
       +lg('nfar',[(0,'#d9a27e'),(1,'#e8b994')])+lg('nmid',[(0,'#c27a50'),(1,'#d79568')])
       +lg('cliffL',[(0,'#a85a34'),(0.6,'#c8784a'),(1,'#e8a46a')],0,0,1,0)+lg('cliffTop',[(0,'#f0b57a'),(1,'#d68c56')])
       +lg('sand',[(0,'#f2c88e'),(1,'#e2a866')])+lg('sandS',[(0,'#d99858','0.0'),(1,'#c98448','0.6')])
       +lg('trunk',[(0,'#5a3a24'),(1,'#8a5a36')],0,0,1,0)+lg('canopy',[(0,'#8fa858'),(1,'#5f7a34')])
       +lg('camel',[(0,'#e3b07a'),(1,'#c08650')],0,0,0,1)+'</defs>')
    o=d+'<rect width="1024" height="1024" fill="url(#nsky)"/>'
    # sun low over the crater, glow
    o+='<circle cx="560" cy="470" r="300" fill="url(#nsun)"/><circle cx="560" cy="470" r="46" fill="#fff6d8"/>'
    # wispy clouds
    for x,y,w in [(180,150,220),(720,110,260),(420,230,160),(860,260,140)]:
        o+=f'<path d="M {x} {y} q {w*0.25} -14 {w*0.5} -2 q {w*0.25} 10 {w*0.5} -4" fill="none" stroke="#ffe7d0" stroke-width="7" stroke-linecap="round" opacity="0.8"/>'
    # far crater rim: flat mesas with haze
    o+='<path d="M 0 522 C 50 522 84 516 110 504 C 150 488 270 490 312 506 C 352 520 440 518 482 502 C 526 486 670 486 712 504 C 750 518 860 516 902 500 C 940 486 996 488 1024 492 L 1024 620 L 0 620 Z" fill="url(#nfar)"/>'
    for y in (530,548,566): o+=f'<path d="M 0 {y} Q 512 {y-6} 1024 {y}" stroke="#c98f6c" stroke-width="2" fill="none" opacity="0.5"/>'
    o+='<rect y="490" width="1024" height="140" fill="#ffd9b0" opacity="0.25"/>'
    # mid layer: crater floor hills, darker
    o+='<path d="M 0 610 C 120 580 220 600 330 588 C 450 574 560 600 680 586 C 800 572 900 596 1024 584 L 1024 720 L 0 720 Z" fill="url(#nmid)"/>'
    o+='<path d="M 380 600 C 420 570 470 566 510 590 L 380 600 Z" fill="#8c5a3c" opacity="0.6"/>'  # small dark volcanic hill
    o+='<path d="M 600 598 C 640 560 700 560 740 592 Z" fill="#7a4a32" opacity="0.55"/>'
    # LEFT: big layered crater wall (cliff) with strata + ibex
    cliff='M -10 300 C 40 284 150 286 196 304 C 226 316 234 344 238 384 C 242 428 256 452 264 498 C 274 566 300 618 312 700 C 322 770 330 820 334 880 L -10 880 Z'
    o+=f'<path d="{cliff}" fill="url(#cliffL)" stroke="{OLB}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M -10 300 C 40 284 150 286 196 304 C 214 312 210 322 190 326 C 140 320 60 318 -10 328 Z" fill="url(#cliffTop)"/>'
    for i,(y,c,w) in enumerate([(360,'#e7b07a',10),(400,'#9c4e2e',6),(440,'#f0c48c',8),(486,'#b8643a',12),(530,'#e0a070',6),(580,'#8f472a',8),(640,'#e9b884',10),(700,'#a9583a',7),(770,'#e3aa76',9)]):
        xr=230+ (y-300)*0.15 if y<470 else 262+(y-470)*0.2
        o+=f'<path d="M -10 {y} C 60 {y-8} 140 {y+10} {xr:.0f} {y-4}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="0.85"/>'
    for i in range(14):
        x=R.randint(10,230);y=R.randint(340,840); o+=f'<path d="M {x} {y} l {R.randint(-6,6)} {R.randint(20,50)}" stroke="#7a3e22" stroke-width="2.5" opacity="0.6"/>'
    o+=f'<path d="M 238 384 C 242 428 256 452 264 498 C 274 566 300 618 312 700 C 322 770 330 820 334 880 L 300 880 C 296 820 288 770 280 700 C 268 620 248 566 240 498 C 236 460 232 430 238 384 Z" fill="#7a3e22" opacity="0.35"/>'
    # ibex on the cliff top
    ix,iy=150,296
    o+=(f'<g transform="translate({ix} {iy})">'
        f'<path d="M -34 -28 C -36 -46 -10 -50 18 -46 C 30 -46 38 -40 40 -30 L 38 -22 C 30 -18 -20 -16 -30 -20 Z" fill="#b98a5c" stroke="{OLB}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<path d="M -28 -22 L -30 0 M -18 -20 L -16 0 M 22 -22 L 24 0 M 32 -24 L 36 0" stroke="{OLB}" stroke-width="6" stroke-linecap="round"/><path d="M -28 -22 L -30 0 M -18 -20 L -16 0 M 22 -22 L 24 0 M 32 -24 L 36 0" stroke="#a87a4e" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M 34 -40 C 40 -54 48 -60 56 -58 C 62 -56 62 -48 58 -42 C 52 -36 44 -32 38 -30 Z" fill="#b98a5c" stroke="{OLB}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<path d="M 48 -58 C 40 -80 22 -92 4 -86" fill="none" stroke="{OLB}" stroke-width="8" stroke-linecap="round"/><path d="M 48 -58 C 40 -80 22 -92 4 -86" fill="none" stroke="#8a7254" stroke-width="5" stroke-linecap="round"/>'
        + ''.join(f'<path d="M {x} {y} l 4 4" stroke="{OLB}" stroke-width="1.5"/>' for x,y in [(40,-72),(32,-81),(22,-86),(12,-88)]) +
        f'<path d="M 56 -46 l 2 10" stroke="#3a2a1e" stroke-width="3" stroke-linecap="round"/><circle cx="52" cy="-50" r="2" fill="{OLB}"/>'
        f'<path d="M -34 -28 C -40 -30 -44 -26 -42 -22" fill="none" stroke="{OLB}" stroke-width="3"/><path d="M -20 -40 C 0 -46 20 -44 34 -38" fill="none" stroke="#d8b07e" stroke-width="3" opacity="0.8"/>'
        '</g>')
    # foreground dunes with ripples
    o+='<path d="M 0 820 C 160 780 360 800 520 790 C 700 778 860 800 1024 786 L 1024 1024 L 0 1024 Z" fill="url(#sand)"/>'
    o+='<path d="M 0 900 C 220 860 420 900 640 880 C 820 864 940 890 1024 880 L 1024 1024 L 0 1024 Z" fill="#ecb878"/>'
    o+='<path d="M 0 900 C 220 860 420 900 640 880 C 820 864 940 890 1024 880 L 1024 1024 L 0 1024 Z" fill="url(#sandS)"/>'
    o+=f'<path d="M 0 820 C 160 780 360 800 520 790 C 700 778 860 800 1024 786" fill="none" stroke="#fbe0b4" stroke-width="5" opacity="0.8"/>'
    for k in range(9):
        y=920+k*12; x0=R.randint(-60,40)
        o+=f'<path d="M {x0} {y} C {x0+160} {y-10} {x0+320} {y+8} {x0+480} {y-4} S {x0+800} {y+6} {x0+1100} {y-4}" fill="none" stroke="#d29454" stroke-width="2.5" opacity="0.55"/>'
    for k in range(5):
        y=830+k*14; o+=f'<path d="M 340 {y} C 420 {y-8} 520 {y+6} 660 {y-4}" fill="none" stroke="#e0a466" stroke-width="2" opacity="0.5"/>'
    # RIGHT: acacia tree + resting camel
    tx=880
    o+=f'<path d="M {tx-14} 896 C {tx-10} 780 {tx-30} 700 {tx-70} 610 L {tx-58} 604 C {tx-24} 680 {tx-4} 720 {tx+2} 700 C {tx+10} 660 {tx+40} 620 {tx+70} 592 L {tx+80} 600 C {tx+46} 640 {tx+22} 690 {tx+16} 760 L {tx+18} 860 Z" fill="url(#trunk)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<path d="M {tx-40} 660 L {tx-110} 610 M {tx+30} 640 L {tx+120} 600" stroke="{OLB}" stroke-width="10" stroke-linecap="round"/><path d="M {tx-40} 660 L {tx-110} 610 M {tx+30} 640 L {tx+120} 600" stroke="#6b4429" stroke-width="6" stroke-linecap="round"/>'
    can=[(-150,600,90,26),(-40,580,130,32),(90,588,120,28),(-90,560,100,24),(40,556,110,26),(160,604,70,20)]
    for dx,y,rx,ry in can: o+=f'<ellipse cx="{tx+dx}" cy="{y}" rx="{rx+4}" ry="{ry+4}" fill="{OLB}"/>'
    for dx,y,rx,ry in can: o+=f'<ellipse cx="{tx+dx}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#canopy)"/>'
    for dx,y,rx,ry in can: o+=f'<ellipse cx="{tx+dx-10}" cy="{y-ry*0.35}" rx="{rx*0.75}" ry="{ry*0.45}" fill="#a9c06a" opacity="0.8"/>'
    for i in range(40):
        dx,y,rx,ry=R.choice(can); x=tx+dx+R.uniform(-rx*0.8,rx*0.8); yy=y+R.uniform(-ry*0.6,ry*0.6)
        o+=f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{R.uniform(2,4):.1f}" fill="#4f6a2a" opacity="0.6"/>'
    o+=f'<ellipse cx="{tx-10}" cy="900" rx="200" ry="20" fill="#b97a44" opacity="0.4"/>'
    # camel lying (kushed) under the tree
    cx,cy=912,900
    o+=(f'<g transform="translate({cx} {cy})">'
        f'<path d="M -110 0 C -116 -40 -90 -70 -60 -70 C -46 -110 -6 -114 8 -84 C 20 -104 50 -104 60 -76 C 76 -70 86 -50 84 -20 L 84 0 Z" fill="url(#camel)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M -50 -64 C -30 -74 -6 -74 10 -68 L 12 -40 C -10 -32 -36 -34 -54 -40 Z" fill="#b83a2e" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/>'
        + ''.join(f'<path d="M {x} -64 l 6 8 l 6 -8" fill="none" stroke="#ffd36b" stroke-width="2.5"/>' for x in range(-46,8,12)) +
        f'<path d="M -50 -40 L -52 -30 M -30 -36 L -30 -26 M -10 -36 L -8 -26 M 8 -40 L 10 -30" stroke="#ffd36b" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M -104 -10 C -130 -20 -140 -60 -136 -96 C -134 -112 -120 -120 -108 -116 C -100 -114 -96 -104 -100 -96 C -104 -70 -98 -40 -84 -24 Z" fill="url(#camel)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M -136 -100 C -150 -104 -160 -98 -158 -88 C -156 -80 -144 -78 -134 -84 Z" fill="#d9a46e" stroke="{OLB}" stroke-width="3.5" stroke-linejoin="round"/>'
        f'<circle cx="-126" cy="-104" r="2.5" fill="{OLB}"/><path d="M -116 -116 l 4 -8 l 4 8" fill="#c08650" stroke="{OLB}" stroke-width="2"/><path d="M -156 -90 l 4 2" stroke="{OLB}" stroke-width="2"/>'
        f'<path d="M -90 0 L -60 0 M 30 0 L 70 0" stroke="{OLB}" stroke-width="14" stroke-linecap="round"/><path d="M -90 0 L -60 0 M 30 0 L 70 0" stroke="#c99060" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M 84 -30 C 96 -26 100 -14 94 -4" fill="none" stroke="{OLB}" stroke-width="4"/><path d="M -60 -96 Q -40 -104 -20 -94" fill="none" stroke="#f2c894" stroke-width="4" stroke-linecap="round"/>'
        '</g>')
    # stones & desert shrubs
    for x,y,r in [(360,900,14),(388,910,8),(690,930,12),(80,950,18),(120,962,9),(980,960,14)]:
        o+=f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.62:.0f}" fill="#9a7058" stroke="{OLB}" stroke-width="2.5"/><ellipse cx="{x-r*0.3:.0f}" cy="{y-r*0.25:.0f}" rx="{r*0.4:.0f}" ry="{r*0.2:.0f}" fill="#c49a7c"/>'
    for x,y in [(200,880),(250,960),(740,890),(610,980)]:
        o+=''.join(f'<path d="M {x} {y} q {a*0.4:.0f} -18 {a} -28" fill="none" stroke="#6d7a3a" stroke-width="3" stroke-linecap="round"/>' for a in (-22,-10,0,12,24))
        o+=''.join(f'<circle cx="{x+a}" cy="{y-28}" r="3" fill="#b5c26a"/>' for a in (-22,0,24))
    # birds
    for x,y in [(460,330),(492,316),(520,338)]: o+=f'<path d="M {x-10} {y} q 5 -6 10 0 q 5 -6 10 0" fill="none" stroke="#5a3a2a" stroke-width="2.5" stroke-linecap="round"/>'
    return o
