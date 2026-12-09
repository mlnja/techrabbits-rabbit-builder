import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
OLB='#3b2a24'
def bauhaus():
    o='<defs>'+lg('bhCorner',[(0,'#fbf7ee'),(0.45,'#ffffff'),(1,'#d9cfbd')],0,0,1,0)+lg('bhFace',[(0,'#efe7d8'),(1,'#f6f0e4')],0,0,1,0)\
      +lg('bhGlass',[(0,'#4f6f8f'),(0.5,'#7fa3c4'),(1,'#3e5c7a')],0,0,0,1)+lg('bhShadow',[(0,'#000','0.22'),(1,'#000','0')])+'</defs>'
    L,Rx,top,bot=-20,250,250,860   # flat facade from L..Rx, rounded corner Rx..Rx+90
    C=90
    # main body
    o+=f'<path d="M {L} {top} L {Rx} {top} A {C} 30 0 0 1 {Rx+C} {top+30} L {Rx+C} {bot} L {L} {bot} Z" fill="url(#bhFace)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<path d="M {Rx} {top} A {C} 30 0 0 1 {Rx+C} {top+30} L {Rx+C} {bot} L {Rx} {bot} Z" fill="url(#bhCorner)"/>'
    o+=f'<path d="M {Rx} {top} A {C} 30 0 0 1 {Rx+C} {top+30} L {Rx+C} {bot}" fill="none" stroke="{OLB}" stroke-width="4"/>'
    # roof parapet + solar heater
    o+=f'<rect x="{L}" y="{top-16}" width="{Rx-L}" height="16" fill="#fbf8f2" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<path d="M 60 {top-16} L 74 {top-50} L 120 {top-50} L 106 {top-16} Z" fill="#3c5675" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/><path d="M 78 {top-44} L 114 {top-44}" stroke="#7ea0c4" stroke-width="2"/>'
    o+=f'<rect x="64" y="{top-74}" width="58" height="22" rx="11" fill="#e8e8e8" stroke="{OLB}" stroke-width="3"/><path d="M 70 {top-68} L 116 {top-68}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    # floors
    for k in range(4):
        y=top+40+k*125
        # window strip recessed (glass with frames + occasional shutters)
        o+=f'<path d="M {L} {y} L {Rx} {y} A {C-12} 26 0 0 1 {Rx+C-12} {y+26} L {Rx+C-12} {y+58} L {L} {y+58} Z" fill="url(#bhGlass)" stroke="{OLB}" stroke-width="3"/>'
        for xx in range(20,Rx,46): o+=f'<path d="M {xx} {y+4} L {xx} {y+58}" stroke="#efe7d8" stroke-width="5"/>'
        for xx in (Rx+28,Rx+58): o+=f'<path d="M {xx} {y+8+ (xx-Rx)*0.25:.0f} L {xx} {y+58}" stroke="#efe7d8" stroke-width="5"/>'
        o+=f'<path d="M {L+10} {y+46} L 90 {y+8}" stroke="#fff" stroke-width="6" opacity="0.18"/><path d="M 120 {y+50} L 190 {y+12}" stroke="#fff" stroke-width="10" opacity="0.15"/>'
        if k in (0,2):  # shutter (trisim)
            sx=66 if k==0 else 158
            o+=f'<rect x="{sx}" y="{y+3}" width="40" height="38" fill="#e0b26a" stroke="{OLB}" stroke-width="2"/>'+''.join(f'<path d="M {sx+2} {y+8+i*6} L {sx+38} {y+8+i*6}" stroke="#b98a44" stroke-width="2"/>' for i in range(6))
        # shadow below slab onto glass
        o+=f'<path d="M {L} {y} L {Rx} {y} A {C-12} 26 0 0 1 {Rx+C-12} {y+26} L {Rx+C-12} {y+40} A {C-12} 26 0 0 0 {Rx} {y+14} L {L} {y+14} Z" fill="#1d2b3a" opacity="0.35"/>'
        # balcony band wrapping the corner, protruding
        b0=y+58; bh=40
        o+=f'<path d="M {L} {b0+bh+10} L {Rx} {b0+bh+10} A {C+14} 34 0 0 0 {Rx+C+14} {b0+bh-16} " fill="none"/>'
        o+=f'<path d="M {L} {b0} L {Rx} {b0} A {C+16} 32 0 0 1 {Rx+C+16} {b0+28} L {Rx+C+16} {b0+bh+28} A {C+16} 32 0 0 0 {Rx} {b0+bh} L {L} {b0+bh} Z" fill="#ffffff" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
        o+=f'<path d="M {Rx} {b0} A {C+16} 32 0 0 1 {Rx+C+16} {b0+28} L {Rx+C+16} {b0+bh+28} A {C+16} 32 0 0 0 {Rx} {b0+bh} Z" fill="url(#bhCorner)" opacity="0.9"/>'
        o+=f'<path d="M {L} {b0} L {Rx} {b0} A {C+16} 32 0 0 1 {Rx+C+16} {b0+28}" fill="none" stroke="{OLB}" stroke-width="4"/>'
        o+=f'<path d="M {L} {b0+7} L {Rx} {b0+7} A {C+10} 30 0 0 1 {Rx+C+10} {b0+34}" fill="none" stroke="#e8dfcf" stroke-width="3"/>'
        # cast shadow of balcony on wall below
        o+=f'<path d="M {L} {b0+bh} L {Rx} {b0+bh} A {C+16} 32 0 0 1 {Rx+C} {b0+bh+30} L {Rx+C} {b0+bh+50} A {C} 30 0 0 0 {Rx} {b0+bh+20} L {L} {b0+bh+20} Z" fill="#000" opacity="0.08"/>'
        # plants on balcony
        if k in (1,3):
            px=40+k*40
            o+=f'<path d="M {px} {b0} C {px-20} {b0-30} {px-4} {b0-44} {px+10} {b0-24} C {px+16} {b0-50} {px+40} {b0-40} {px+30} {b0}" fill="#5aa469" stroke="#2e6b3e" stroke-width="2.5"/>'
    # ground floor: pilotis
    gy=top+40+4*125-10
    o+=f'<rect x="{L}" y="{gy}" width="{Rx+C-L}" height="{bot-gy}" fill="#cbbfa9" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<rect x="{L}" y="{gy}" width="{Rx+C-L}" height="18" fill="#000" opacity="0.15"/>'
    for xx in (40,140,240,318): o+=f'<rect x="{xx-9}" y="{gy}" width="18" height="{bot-gy}" fill="#f6f1e6" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<rect x="170" y="{gy+26}" width="44" height="{bot-gy-26}" fill="#6b4a32" stroke="{OLB}" stroke-width="3"/><circle cx="206" cy="{gy+70}" r="3" fill="#e0b26a"/>'
    o+=f'<rect x="164" y="{gy+6}" width="56" height="14" rx="3" fill="#2c4a6b"/><text x="192" y="{gy+17}" font-family="DejaVu Sans" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">12</text>'
    # bougainvillea cascading from 2nd balcony on corner
    R=random.Random(4)
    for i in range(55):
        t=R.random(); x=Rx+20+R.randint(-30,70); y=top+40+125+100+t*220
        o+=f'<circle cx="{x}" cy="{y:.0f}" r="{R.randint(5,10)}" fill="{R.choice(["#d81b72","#ec4f97","#b0125c","#f47ab3"])}" opacity="0.95"/>'
    for i in range(18):
        x=Rx+20+R.randint(-30,70); y=top+300+R.random()*200; o+=f'<ellipse cx="{x}" cy="{y:.0f}" rx="7" ry="4" fill="#3f8f4a" transform="rotate({R.randint(0,180)} {x} {y:.0f})"/>'
    return o
def azrieli():
    o='<defs>'+lg('azL',[(0,'#cfe5f5'),(1,'#9cc0de')])+lg('azR',[(0,'#7fa6c9'),(1,'#5b84aa')])+lg('azC',[(0,'#6e97bd'),(0.3,'#d6ebf8'),(0.55,'#a9cbe6'),(1,'#56809f')],0,0,1,0)\
      +lg('azHaze',[(0,'#ffe7c8','0'),(1,'#ffe7c8','0.55')])+'</defs>'
    base=760
    def grid(x1,x2,ytop,step=12,op=0.5):
        return ''.join(f'<path d="M {x1+2} {y} L {x2-2} {y}" stroke="#ffffff" stroke-width="1.4" opacity="{op}"/>' for y in range(int(ytop)+10,base,step))
    # square tower (back, right)
    x0=968
    o+=f'<path d="M {x0} {base} L {x0} 230 L {x0+50} 218 L {x0+50} {base} Z" fill="url(#azL)" stroke="{OLB}" stroke-width="3"/><path d="M {x0+50} {base} L {x0+50} 218 L {x0+110} 232 L {x0+110} {base} Z" fill="url(#azR)" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<path d="M {x0} 230 L {x0+50} 218 L {x0+110} 232 L {x0+58} 244 Z" fill="#e6f2fb" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/>'
    o+=grid(x0,x0+50,230)+grid(x0+50,x0+110,232,12,0.35)
    # triangle tower (left)
    x0=790
    o+=f'<path d="M {x0} {base} L {x0} 196 L {x0+56} 212 L {x0+56} {base} Z" fill="url(#azL)" stroke="{OLB}" stroke-width="3"/><path d="M {x0+56} {base} L {x0+56} 212 L {x0+104} 186 L {x0+104} {base} Z" fill="url(#azR)" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<path d="M {x0} 196 L {x0+56} 212 L {x0+104} 186 L {x0+40} 180 Z" fill="#e6f2fb" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/>'
    o+=grid(x0,x0+56,212)+grid(x0+56,x0+104,212,12,0.35)
    o+=f'<path d="M {x0+10} 260 L {x0+40} 230 L {x0+40} 300 L {x0+10} 330 Z" fill="#fff" opacity="0.25"/>'
    # round tower (front, middle-right, tallest)
    cx,r=922,52
    o+=f'<path d="M {cx-r} {base} L {cx-r} 140 A {r} 14 0 0 0 {cx+r} 140 L {cx+r} {base} Z" fill="url(#azC)" stroke="{OLB}" stroke-width="3"/>'
    for y in range(156,base,12): o+=f'<path d="M {cx-r+2} {y} A {r-2} 14 0 0 0 {cx+r-2} {y}" fill="none" stroke="#fff" stroke-width="1.4" opacity="0.45"/>'
    o+=f'<ellipse cx="{cx}" cy="140" rx="{r}" ry="14" fill="#e6f2fb" stroke="{OLB}" stroke-width="3"/><ellipse cx="{cx}" cy="140" rx="{r-12}" ry="9" fill="none" stroke="#9cc0de" stroke-width="2"/>'
    o+=f'<rect x="{cx-3}" y="92" width="6" height="40" fill="{OLB}"/><rect x="{cx-14}" y="118" width="28" height="12" fill="#c8d8e6" stroke="{OLB}" stroke-width="2"/><circle cx="{cx}" cy="90" r="4" fill="#ff4d6d"/>'
    o+=f'<path d="M {cx-30} 170 L {cx-14} 170 L {cx-14} {base} L {cx-30} {base} Z" fill="#fff" opacity="0.22"/>'
    # haze at the bottom
    o+=f'<rect x="780" y="420" width="244" height="{base-420}" fill="url(#azHaze)"/>'
    return o
def telaviv():
    R=random.Random(8)
    d='<defs>'+lg('tvsky',[(0,'#7db9e8'),(0.6,'#cfe0ef'),(1,'#ffe2bd')])+rg('tvsun',[(0,'#fff2c8','0.9'),(1,'#fff2c8','0')])+lg('tvwalk',[(0,'#e6dccb'),(1,'#cfc2ab')])+lg('tvroad',[(0,'#5d5a66'),(1,'#45434d')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#tvsky)"/><circle cx="560" cy="520" r="360" fill="url(#tvsun)"/>'
    o+=cloud(560,140,0.55,'#ffffff','#e3ecf5')+cloud(400,230,0.35,'#ffffff','#e3ecf5')
    # distant low city silhouette across the middle (single soft layer)
    x=300
    while x<720:
        w=R.randint(40,80);h=R.randint(60,150)
        o+=f'<rect x="{x}" y="{760-h}" width="{w}" height="{h}" fill="#d9cbd6"/>'
        if R.random()<0.5: o+=f'<rect x="{x+10}" y="{760-h-10}" width="16" height="10" fill="#d9cbd6"/>'
        x+=w+R.randint(0,10)
    o+=azrieli()
    # ficus tree tops along the street (mid)
    for cx,cy,r in [(300,780,56),(420,770,62),(540,762,70),(660,772,58),(800,776,62),(940,780,60),(1030,776,50)]:
        o+=f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="{OLB}" opacity="0.0"/>'
        o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.7}" fill="#5f9a62"/><ellipse cx="{cx-r*0.25}" cy="{cy-r*0.25}" rx="{r*0.55}" ry="{r*0.35}" fill="#78b378"/>'
    o+='<g transform="translate(-105 0)">'+bauhaus()+'</g>'
    # sidewalk + road
    o+=f'<rect x="0" y="840" width="1024" height="110" fill="url(#tvwalk)"/><path d="M 0 840 L 1024 840" stroke="{OLB}" stroke-width="3"/>'
    for i,y in enumerate(range(840,950,22)):
        o+=f'<path d="M 0 {y} L 1024 {y}" stroke="#bfb19a" stroke-width="1.5"/>'
        for xx in range((i%2)*22,1024,44): o+=f'<path d="M {xx} {y} L {xx} {y+22}" stroke="#bfb19a" stroke-width="1.5"/>'
    o+=f'<rect x="0" y="948" width="1024" height="14" fill="#f2efe8" stroke="{OLB}" stroke-width="3"/>'+''.join(f'<rect x="{x}" y="949" width="40" height="12" fill="#e94b4b"/>' for x in range(0,1024,80))
    o+=f'<rect x="0" y="962" width="1024" height="62" fill="url(#tvroad)"/>'
    return o
