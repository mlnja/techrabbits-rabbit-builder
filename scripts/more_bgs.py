import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
OLB='#2e2622'
def ground(y,c1,c2,id):
    return lg(id,[(0,c1),(1,c2)]),f'<rect y="{y}" width="1024" height="{1024-y}" fill="url(#{id})"/><path d="M 0 {y} L 1024 {y}" stroke="{OLB}" stroke-width="3"/>'
def server():
    R=random.Random(1)
    d='<defs>'+lg('srW',[(0,'#141a2a'),(1,'#1f2840')])+rg('srG',[(0,'#38bdf8','0.35'),(1,'#38bdf8','0')])+lg('srF',[(0,'#2a3350'),(1,'#141a2a')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#srW)"/><ellipse cx="511" cy="520" rx="420" ry="380" fill="url(#srG)"/>'
    o+='<rect y="800" width="1024" height="224" fill="url(#srF)"/>'+''.join(f'<path d="M {x} 800 L {511+(x-511)*2.2} 1024" stroke="#38bdf8" stroke-width="1.5" opacity="0.25"/>' for x in range(0,1025,64))+''.join(f'<path d="M 0 {y} L 1024 {y}" stroke="#38bdf8" stroke-width="1.5" opacity="0.2"/>' for y in (840,890,950))
    def rack(x,w):
        r=f'<rect x="{x}" y="120" width="{w}" height="690" rx="6" fill="#20263a" stroke="{OLB}" stroke-width="4"/>'
        for y in range(140,790,34):
            r+=f'<rect x="{x+12}" y="{y}" width="{w-24}" height="26" rx="3" fill="#2c3550" stroke="#0e1322" stroke-width="2"/>'
            for k in range(R.randint(2,5)): r+=f'<circle cx="{x+24+k*12}" cy="{y+13}" r="3.5" fill="{R.choice(["#4af626","#4af626","#38bdf8","#ffb300","#ff3f87"])}"/>'
            r+=''.join(f'<rect x="{x+w-70+k*8}" y="{y+8}" width="4" height="10" fill="#151b2c"/>' for k in range(6))
        return r
    o+=rack(-20,200)+rack(190,120)+rack(714,120)+rack(844,200)
    o+=f'<path d="M 310 130 C 400 90 620 90 714 130" fill="none" stroke="#ff3f87" stroke-width="6"/><path d="M 310 150 C 400 110 620 110 714 150" fill="none" stroke="#38bdf8" stroke-width="6"/><path d="M 310 170 C 420 140 600 140 714 170" fill="none" stroke="#ffb300" stroke-width="6"/>'
    return o
def space():
    R=random.Random(2)
    d='<defs>'+rg('spB',[(0,'#3b1e6e'),(1,'#0b0820')],0.5,0.4,0.8)+rg('spN',[(0,'#ff3cac','0.45'),(1,'#ff3cac','0')])+rg('spN2',[(0,'#38bdf8','0.4'),(1,'#38bdf8','0')])+lg('spP',[(0,'#ffb86b'),(1,'#e2557a')],0,0,1,1)+lg('spM',[(0,'#cfd6df'),(1,'#7d8591')],0,0,1,1)+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#spB)"/><ellipse cx="220" cy="300" rx="320" ry="220" fill="url(#spN)"/><ellipse cx="820" cy="700" rx="300" ry="240" fill="url(#spN2)"/>'
    for i in range(160): o+=f'<circle cx="{R.randint(0,1024)}" cy="{R.randint(0,1024)}" r="{R.uniform(0.6,2.4):.1f}" fill="#fff" opacity="{R.uniform(0.4,1):.2f}"/>'
    for x,y in [(120,140),(880,120),(940,420)]: o+=f'<path d="M {x} {y-10} L {x+2} {y-2} L {x+10} {y} L {x+2} {y+2} L {x} {y+10} L {x-2} {y+2} L {x-10} {y} L {x-2} {y-2} Z" fill="#fff"/>'
    o+=f'<circle cx="880" cy="230" r="110" fill="url(#spP)" stroke="{OLB}" stroke-width="4"/><path d="M 790 200 Q 880 170 970 220 M 776 250 Q 880 230 986 270" fill="none" stroke="#c94a6a" stroke-width="8" opacity="0.6"/>'
    o+=f'<ellipse cx="880" cy="240" rx="180" ry="34" fill="none" stroke="#ffd9a8" stroke-width="10" transform="rotate(-14 880 240)"/>'
    o+=f'<circle cx="130" cy="760" r="90" fill="url(#spM)" stroke="{OLB}" stroke-width="4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9aa3ad" stroke="#6b737d" stroke-width="2"/>' for x,y,r in [(100,730,16),(160,790,22),(140,700,9),(90,800,10)])
    o+=(f'<g transform="translate(170 330) rotate(35)"><path d="M 0 -70 C 24 -40 24 30 16 50 L -16 50 C -24 30 -24 -40 0 -70 Z" fill="#f4f4f4" stroke="{OLB}" stroke-width="4"/><circle cx="0" cy="-10" r="10" fill="#38bdf8" stroke="{OLB}" stroke-width="3"/>'
        f'<path d="M -16 30 L -34 62 L -14 50 Z M 16 30 L 34 62 L 14 50 Z" fill="#ff3f87" stroke="{OLB}" stroke-width="3"/><path d="M -10 52 Q 0 96 10 52 Z" fill="#ffb300"/></g>')
    o+=f'<path d="M 360 1024 C 420 960 600 950 680 1024 Z" fill="#5b4a7a" opacity="0.0"/>'
    return o
def matrix():
    R=random.Random(3)
    d='<defs>'+lg('mxF',[(0,'#000'),(1,'#03140a')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#mxF)"/>'
    chars='0101010123456789ABCDEFXZ#$%{}'
    for col in range(0,1024,26):
        L=R.randint(8,30);y0=R.randint(-300,600)
        for k in range(L):
            y=y0+k*26
            if 0<y<1024:
                c='#d8ffd8' if k==L-1 else '#22c55e'; op=0.15+0.85*k/L
                o+=f'<text x="{col}" y="{y}" font-family="DejaVu Sans Mono, monospace" font-size="20" fill="{c}" opacity="{op:.2f}">{R.choice(chars)}</text>'
    o+='<rect y="860" width="1024" height="164" fill="#000" opacity="0.6"/><path d="M 0 860 L 1024 860" stroke="#22c55e" stroke-width="2" opacity="0.6"/>'
    return o
def stage():
    d='<defs>'+lg('stW',[(0,'#1b1030'),(1,'#2b1a44')])+lg('stS',[(0,'#fff6c8','0.55'),(1,'#fff6c8','0')])+lg('stF',[(0,'#3a2a55'),(1,'#1f1530')])+lg('stScr',[(0,'#7a5cff'),(1,'#ff3f87')],0,0,1,1)+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#stW)"/>'
    o+=f'<rect x="230" y="90" width="564" height="320" rx="10" fill="url(#stScr)" stroke="{OLB}" stroke-width="5"/><text x="512" y="200" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="54" fill="#fff" text-anchor="middle">TechRabbits</text><text x="512" y="260" font-family="DejaVu Sans, Arial" font-size="28" fill="#fff" text-anchor="middle" opacity="0.85">Meetup · Tel Aviv</text>'
    o+='<rect x="230" y="410" width="564" height="10" fill="#111"/>'
    for x,a in [(120,20),(904,-20),(380,8),(640,-8)]: o+=f'<path d="M {x} 0 L {x+70} 0 L {x+a*14+220} 900 L {x+a*14-150} 900 Z" fill="url(#stS)" opacity="0.6"/>'
    o+=''.join(f'<circle cx="{x}" cy="30" r="22" fill="#2a2a33" stroke="{OLB}" stroke-width="3"/><circle cx="{x}" cy="38" r="12" fill="#fff6c8"/>' for x in (155,415,675,939))
    for x in (0,824):
        o+=f'<rect x="{x}" y="0" width="200" height="900" fill="#7a1d3a" stroke="{OLB}" stroke-width="4"/>'+''.join(f'<path d="M {x+k} 0 Q {x+k+16} 450 {x+k} 900" fill="none" stroke="#5a1029" stroke-width="5"/>' for k in range(20,200,34))
    o+=f'<rect y="800" width="1024" height="224" fill="url(#stF)"/><rect y="800" width="1024" height="16" fill="#5a4a7a" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<rect x="150" y="700" width="90" height="110" rx="6" fill="#2b2b33" stroke="{OLB}" stroke-width="4"/><circle cx="195" cy="740" r="24" fill="#111" stroke="#555" stroke-width="5"/><circle cx="195" cy="788" r="10" fill="#111"/>'
    o+=f'<rect x="784" y="700" width="90" height="110" rx="6" fill="#2b2b33" stroke="{OLB}" stroke-width="4"/><circle cx="829" cy="740" r="24" fill="#111" stroke="#555" stroke-width="5"/><circle cx="829" cy="788" r="10" fill="#111"/>'
    R=random.Random(4)
    for i in range(26):
        x=R.randint(0,1024);y=R.randint(930,1030); o+=f'<circle cx="{x}" cy="{y}" r="{R.randint(24,34)}" fill="#120b1e"/>'
    return o
def jerusalem():
    R=random.Random(5)
    d='<defs>'+lg('jsS',[(0,'#7fb7e6'),(1,'#f6e3c0')])+lg('jsW',[(0,'#e8cf9a'),(1,'#cfb07a')])+lg('jsG',[(0,'#ffe08a'),(1,'#c9962a')],0,0,1,1)+lg('jsP',[(0,'#d8c7a6'),(1,'#b9a27a')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#jsS)"/>'+cloud(520,120,0.5,'#fff','#e6edf3')
    o+='<path d="M 300 640 C 400 600 640 600 740 640 L 740 700 L 300 700 Z" fill="#c9b58e"/>'
    o+=f'<rect x="470" y="560" width="90" height="60" fill="#3fa0a8" stroke="{OLB}" stroke-width="3" opacity="0.0"/>'
    # Dome of the rock far center-left low (small) behind
    o+=f'<rect x="300" y="600" width="120" height="40" fill="#5a8fc4" stroke="{OLB}" stroke-width="3"/><path d="M 316 600 C 316 556 404 556 404 600 Z" fill="url(#jsG)" stroke="{OLB}" stroke-width="3"/>'
    # walls on both edges with crenellations
    def wall(x,w,top):
        s=f'<rect x="{x}" y="{top}" width="{w}" height="{900-top}" fill="url(#jsW)" stroke="{OLB}" stroke-width="4"/>'
        s+=''.join(f'<rect x="{xx}" y="{top-24}" width="22" height="26" fill="url(#jsW)" stroke="{OLB}" stroke-width="3"/>' for xx in range(x+6,x+w-10,34))
        for y in range(top+20,900,28):
            off=(y//28)%2*20
            s+=f'<path d="M {x} {y} L {x+w} {y}" stroke="#b59a68" stroke-width="2"/>'+''.join(f'<path d="M {xx} {y-28} L {xx} {y}" stroke="#b59a68" stroke-width="2"/>' for xx in range(x+off,x+w,40))
        return s
    o+=wall(-10,250,480)+wall(780,260,500)
    # Tower of David on the right
    o+=f'<rect x="840" y="250" width="130" height="260" fill="url(#jsW)" stroke="{OLB}" stroke-width="4"/>'+''.join(f'<rect x="{xx}" y="228" width="20" height="24" fill="url(#jsW)" stroke="{OLB}" stroke-width="3"/>' for xx in range(846,960,30))
    o+=f'<rect x="880" y="160" width="50" height="90" fill="url(#jsW)" stroke="{OLB}" stroke-width="4"/><path d="M 876 160 Q 905 110 934 160 Z" fill="#7a8a6a" stroke="{OLB}" stroke-width="3"/>'
    o+=''.join(f'<path d="M {x} {y} l 0 -18 q 8 -12 16 0 l 0 18 Z" fill="#3a2e22"/>' for x,y in [(870,320),(934,320),(898,210),(870,420),(934,420)])
    # Jaffa-gate-like arch on left wall
    o+=f'<path d="M 70 900 L 70 700 Q 125 630 180 700 L 180 900 Z" fill="#3a2e22" stroke="{OLB}" stroke-width="4"/>'
    o+=''.join(f'<path d="M {x} 470 q -10 -40 0 -80 q 10 40 0 80 Z" fill="#4f7a3a"/>' for x in (300,330,720,750))
    o+=f'<rect y="880" width="1024" height="144" fill="url(#jsP)"/><path d="M 0 880 L 1024 880" stroke="{OLB}" stroke-width="3"/>'
    for i,y in enumerate(range(890,1024,24)): o+=''.join(f'<rect x="{x+(i%2)*24}" y="{y}" width="44" height="20" rx="4" fill="#cdbb95" stroke="#a8946e" stroke-width="1.5"/>' for x in range(-24,1024,48))
    return o
def deadsea():
    R=random.Random(6)
    d='<defs>'+lg('dsS',[(0,'#9fc9e8'),(1,'#f5e2c8')])+lg('dsM',[(0,'#d9a77a'),(1,'#b98058')])+lg('dsW',[(0,'#6fc2c9'),(1,'#a9e3df')])+lg('dsSalt',[(0,'#ffffff'),(1,'#e6e6e0')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#dsS)"/><circle cx="820" cy="180" r="60" fill="#fff4c4"/>'
    o+='<path d="M 0 520 L 120 430 L 230 480 L 360 400 L 520 470 L 660 410 L 800 460 L 920 400 L 1024 450 L 1024 600 L 0 600 Z" fill="#d9b896" opacity="0.8"/>'
    o+='<rect y="590" width="1024" height="190" fill="url(#dsW)"/><path d="M 0 590 L 1024 590" stroke="#4fa3ab" stroke-width="2"/>'
    for i in range(16): x=R.randint(0,1000);y=R.randint(600,770); o+=f'<path d="M {x} {y} l {R.randint(16,36)} 0" stroke="#fff" stroke-width="2.5" opacity="0.6" stroke-linecap="round"/>'
    o+=f'<path d="M -10 340 L 140 330 L 220 400 L 260 600 L 300 820 L -10 820 Z" fill="url(#dsM)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M {x} {y} l 30 80" stroke="#a46f48" stroke-width="3"/>' for x,y in [(40,380),(90,420),(150,470),(200,560),(60,560)])
    o+=f'<path d="M 1034 300 L 880 320 L 820 420 L 780 600 L 760 820 L 1034 820 Z" fill="url(#dsM)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    # salt formations in water
    for x,y,s in [(330,720,1),(700,730,0.8),(160,770,1.2),(880,780,1.1)]:
        o+=f'<path d="M {x-40*s} {y} C {x-40*s} {y-30*s} {x-20*s} {y-50*s} {x} {y-46*s} C {x+24*s} {y-56*s} {x+44*s} {y-30*s} {x+40*s} {y} Z" fill="url(#dsSalt)" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<rect y="790" width="1024" height="234" fill="#e9dccb"/><path d="M 0 790 Q 512 770 1024 790" fill="none" stroke="#fff" stroke-width="8"/>'
    for i in range(80): o+=f'<circle cx="{R.randint(0,1024)}" cy="{R.randint(800,1024)}" r="{R.uniform(1.5,4):.1f}" fill="#fff"/>'
    # floating guy with newspaper (tiny, right)
    o+=f'<g transform="translate(900 650)"><ellipse cx="0" cy="0" rx="40" ry="10" fill="#c98a5e" stroke="{OLB}" stroke-width="2.5"/><circle cx="-42" cy="-6" r="10" fill="#c98a5e" stroke="{OLB}" stroke-width="2.5"/><rect x="-36" y="-30" width="34" height="22" fill="#fff" stroke="{OLB}" stroke-width="2" transform="rotate(-10 -20 -20)"/></g>'
    return o
def negev():
    R=random.Random(7)
    d='<defs>'+lg('ngS',[(0,'#5aa0d8'),(1,'#ffd9a0')])+lg('ngD1',[(0,'#e8b071'),(1,'#d1914e')])+lg('ngD2',[(0,'#f2c58a'),(1,'#e0a564')])+lg('ngG',[(0,'#f6d7a0'),(1,'#e7bd7c')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#ngS)"/><circle cx="210" cy="190" r="70" fill="#fff1b8"/><circle cx="210" cy="190" r="110" fill="#fff1b8" opacity="0.25"/>'
    o+='<path d="M 0 600 L 140 470 L 260 540 L 420 440 L 560 530 L 720 450 L 880 540 L 1024 470 L 1024 700 L 0 700 Z" fill="#c9875a" opacity="0.7"/>'
    o+='<path d="M 0 640 C 200 580 380 660 560 620 C 740 580 880 640 1024 610 L 1024 820 L 0 820 Z" fill="url(#ngD1)"/>'
    o+='<path d="M 0 760 C 260 700 520 780 760 740 C 880 720 960 740 1024 730 L 1024 1024 L 0 1024 Z" fill="url(#ngG)"/>'
    o+=''.join(f'<path d="M {x} {y} q 30 -8 60 0" fill="none" stroke="#d9a56a" stroke-width="3"/>' for x,y in [(80,860),(700,900),(820,960),(160,960),(600,1000)])
    # camel on the right
    o+=(f'<g transform="translate(860 760)"><path d="M -80 0 C -84 -50 -50 -90 -20 -70 C 0 -110 40 -100 50 -60 C 70 -80 90 -100 96 -140 L 118 -150 L 128 -134 L 108 -126 C 104 -90 90 -40 70 -10 L 70 0 Z" fill="#c8915a" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M -64 -6 L -66 70 M -40 -6 L -38 70 M 40 -6 L 38 70 M 62 -6 L 66 70" stroke="{OLB}" stroke-width="13" stroke-linecap="round"/><path d="M -64 -6 L -66 70 M -40 -6 L -38 70 M 40 -6 L 38 70 M 62 -6 L 66 70" stroke="#c8915a" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="112" cy="-140" r="3" fill="{OLB}"/><path d="M -60 -40 Q -30 -60 -10 -46" fill="none" stroke="#e8b37a" stroke-width="4"/><path d="M -20 -70 L -10 -60 L 30 -70" fill="#d84315" stroke="{OLB}" stroke-width="0"/><rect x="-30" y="-74" width="50" height="14" rx="4" fill="#d84315" stroke="{OLB}" stroke-width="3"/></g>')
    # cactus / acacia left
    o+=f'<path d="M 120 860 C 116 760 124 700 140 640 C 160 700 160 760 156 860 Z" fill="#7a5a3a" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<path d="M 30 640 C 60 600 220 590 260 630 C 220 650 80 660 30 640 Z" fill="#6f8f3a" stroke="{OLB}" stroke-width="4"/><path d="M 60 630 C 90 610 200 606 230 624" fill="none" stroke="#8fb04f" stroke-width="5"/>'
    o+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.6}" fill="#b08a6a" stroke="{OLB}" stroke-width="2.5"/>' for x,y,r in [(260,900,20),(300,930,12),(760,980,16)])
    return o
def underwater():
    R=random.Random(8)
    d='<defs>'+lg('uwB',[(0,'#4fc3f7'),(1,'#0b3d6e')])+lg('uwL',[(0,'#ffffff','0.35'),(1,'#ffffff','0')])+lg('uwS',[(0,'#f2d9a4'),(1,'#d9b77a')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#uwB)"/>'
    for x,a in [(200,10),(420,-6),(640,8),(860,-10)]: o+=f'<path d="M {x} 0 L {x+60} 0 L {x+a*20+120} 800 L {x+a*20-40} 800 Z" fill="url(#uwL)"/>'
    for i in range(40): x=R.randint(0,1024);y=R.randint(0,800); o+=f'<circle cx="{x}" cy="{y}" r="{R.uniform(3,9):.1f}" fill="none" stroke="#e0f7ff" stroke-width="2" opacity="0.7"/>'
    o+=f'<path d="M 0 820 C 300 790 700 800 1024 820 L 1024 1024 L 0 1024 Z" fill="url(#uwS)"/>'
    def coral(x,y,c,s=1):
        r=''
        for a,L in [(-30,120),(0,160),(25,130),(-55,80),(50,90)]:
            ax=math.radians(a);ex=x+L*s*math.sin(ax);ey=y-L*s*math.cos(ax)
            r+=f'<path d="M {x} {y} Q {x+L*0.3*s*math.sin(ax)} {y-L*0.6*s} {ex:.0f} {ey:.0f}" fill="none" stroke="{OLB}" stroke-width="{20*s}" stroke-linecap="round"/><path d="M {x} {y} Q {x+L*0.3*s*math.sin(ax)} {y-L*0.6*s} {ex:.0f} {ey:.0f}" fill="none" stroke="{c}" stroke-width="{14*s}" stroke-linecap="round"/>'
        return r
    o+=coral(110,860,'#ff6f91',1.2)+coral(220,880,'#ffb347',0.8)+coral(900,860,'#b388ff',1.2)+coral(800,880,'#ff6f91',0.7)
    for x in (40,980,330,700):
        o+=f'<path d="M {x} 1000 C {x-20} 900 {x+20} 820 {x} 720 C {x+16} 820 {x+30} 900 {x+12} 1000 Z" fill="#2e8b57" opacity="0.8"/>'
    def fish(x,y,c,s=1,flip=1):
        return (f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path d="M -40 0 C -20 -26 30 -26 40 0 C 30 26 -20 26 -40 0 Z" fill="{c}" stroke="{OLB}" stroke-width="3"/>'
                f'<path d="M -40 0 L -64 -18 L -60 0 L -64 18 Z" fill="{c}" stroke="{OLB}" stroke-width="3"/><circle cx="22" cy="-6" r="5" fill="#fff"/><circle cx="23" cy="-6" r="2.5" fill="#111"/><path d="M -4 -20 L 0 20 M 10 -20 L 12 20" stroke="#fff" stroke-width="5" opacity="0.8"/></g>')
    o+=fish(140,300,'#ff8f00')+fish(880,240,'#ffd54f',0.9,-1)+fish(900,560,'#29b6f6',0.7,-1)+fish(120,560,'#ff8f00',0.6)
    o+=f'<g transform="translate(860 920)"><path d="M 0 -30 L 9 -9 L 30 -9 L 13 4 L 19 26 L 0 13 L -19 26 L -13 4 L -30 -9 L -9 -9 Z" fill="#ff7043" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/></g>'
    return o
def shuk():
    R=random.Random(9)
    d='<defs>'+lg('skS',[(0,'#8ec5f0'),(1,'#fff0d0')])+lg('skG',[(0,'#bba98c'),(1,'#9c8a6e')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#skS)"/>'
    o+='<rect x="250" y="420" width="524" height="380" fill="#e8dcc6"/>'+''.join(f'<rect x="{x}" y="{y}" width="40" height="50" fill="#7c9cba" opacity="0.6"/>' for x in range(280,760,90) for y in (460,560))
    def stall(x,w,awn,goods):
        s=f'<rect x="{x}" y="380" width="{w}" height="440" fill="#8a5a34" stroke="{OLB}" stroke-width="4"/>'
        s+=f'<path d="M {x-20} 380 L {x+w+20} 380 L {x+w} 300 L {x} 300 Z" fill="{awn[0]}" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
        s+=''.join(f'<path d="M {x+k} 300 L {x-20+k*(w+40)/w} 380 L {x-20+(k+20)*(w+40)/w} 380 L {x+k+20} 300 Z" fill="{awn[1]}"/>' for k in range(0,w,40))
        s+=f'<path d="M {x-20} 380 L {x+w+20} 380" stroke="{OLB}" stroke-width="4"/>'+''.join(f'<path d="M {x-20+k} 380 q 10 16 20 0" fill="{awn[0]}" stroke="{OLB}" stroke-width="2"/>' for k in range(0,w+40,20))
        for row,yy in enumerate((520,640,760)):
            s+=f'<rect x="{x+8}" y="{yy}" width="{w-16}" height="12" fill="#6b4226"/>'
            for k in range(x+20,x+w-14,22):
                c=R.choice(goods); s+=f'<circle cx="{k}" cy="{yy-12}" r="12" fill="{c}" stroke="{OLB}" stroke-width="2"/><circle cx="{k-4}" cy="{yy-16}" r="3" fill="#fff" opacity="0.5"/>'
        return s
    o+=stall(-10,250,('#e53935','#fff'),['#ff7043','#e53935','#ffd54f','#ff8f00'])+stall(784,250,('#1e88e5','#fff'),['#7cb342','#43a047','#8e24aa','#ffd54f'])
    # spice sacks
    for x,c in [(40,'#d84315'),(110,'#fbc02d'),(180,'#6d4c41'),(850,'#c62828'),(920,'#f9a825'),(990,'#8d6e63')]:
        o+=f'<path d="M {x-30} 900 C {x-34} 850 {x-26} 830 {x-20} 826 L {x+20} 826 C {x+26} 830 {x+34} 850 {x+30} 900 Z" fill="#d9c49a" stroke="{OLB}" stroke-width="3"/><ellipse cx="{x}" cy="828" rx="22" ry="8" fill="{c}"/>'
    o+=f'<rect y="880" width="1024" height="144" fill="url(#skG)"/><path d="M 0 880 L 1024 880" stroke="{OLB}" stroke-width="3"/>'
    o+=''.join(f'<path d="M {x} 130 q 30 30 60 0" fill="none" stroke="#555" stroke-width="2"/>' for x in range(250,770,60))+''.join(f'<path d="M {x+30} 145 l -8 14 l 16 0 Z" fill="{R.choice(["#ff3f87","#ffd54f","#38bdf8","#4af626"])}"/>' for x in range(250,770,60))
    return o
def hermon():
    R=random.Random(10)
    d='<defs>'+lg('hmS',[(0,'#6aa9e0'),(1,'#e6f2fb')])+lg('hmM',[(0,'#ffffff'),(1,'#cfe0ee')])+lg('hmG',[(0,'#f4f9fd'),(1,'#d9e7f2')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#hmS)"/>'+cloud(250,140,0.6)+cloud(800,100,0.5)
    o+=f'<path d="M -10 640 L 200 360 L 300 440 L 511 220 L 720 440 L 820 360 L 1034 640 Z" fill="#9fb3c8" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/>'
    o+=f'<path d="M 120 470 L 200 360 L 300 440 L 400 330 L 511 220 L 620 330 L 720 440 L 820 360 L 900 470 L 840 450 L 780 480 L 700 460 L 620 500 L 540 450 L 460 500 L 380 460 L 300 500 L 220 460 Z" fill="url(#hmM)" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/>'
    o+='<path d="M 0 700 C 300 640 700 660 1024 700 L 1024 1024 L 0 1024 Z" fill="url(#hmG)"/>'
    def ptree(x,y,s):
        r=f'<rect x="{x-6*s}" y="{y-10*s}" width="{12*s}" height="24" fill="#6d4329"/>'
        for i,(w,h) in enumerate([(70,60),(56,54),(40,50)]):
            yy=y-10*s-i*38*s
            r+=f'<path d="M {x-w*s} {yy} L {x} {yy-h*s} L {x+w*s} {yy} Z" fill="#2f6f4a" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/><path d="M {x-w*s*0.8} {yy-4} Q {x} {yy-h*s*0.4} {x+w*s*0.8} {yy-4} L {x+w*s} {yy} L {x-w*s} {yy} Z" fill="#fff"/>'
        return r
    for x,y,s in [(70,780,1.2),(180,760,0.9),(860,770,1.1),(960,790,1.3)]: o+=ptree(x,y,s)
    # ski lift on the right
    o+=f'<path d="M 680 300 L 1034 560" stroke="#333" stroke-width="3"/><rect x="1000" y="520" width="14" height="200" fill="#555"/>'
    for t in (0.3,0.6,0.85):
        x=680+354*t;y=300+260*t; o+=f'<path d="M {x} {y} l 0 30" stroke="#333" stroke-width="3"/><rect x="{x-16}" y="{y+28}" width="32" height="10" rx="3" fill="#e53935" stroke="{OLB}" stroke-width="2"/>'
    # snowman left
    o+=f'<circle cx="250" cy="880" r="44" fill="#fff" stroke="{OLB}" stroke-width="4"/><circle cx="250" cy="812" r="30" fill="#fff" stroke="{OLB}" stroke-width="4"/><path d="M 250 814 l 26 4 l -26 4 Z" fill="#ff8f00"/><circle cx="242" cy="804" r="3" fill="{OLB}"/><circle cx="258" cy="804" r="3" fill="{OLB}"/><path d="M 226 836 Q 250 846 274 836" stroke="#e53935" stroke-width="8" fill="none"/>'
    for i in range(70): o+=f'<circle cx="{R.randint(0,1024)}" cy="{R.randint(0,1000)}" r="{R.uniform(2,5):.1f}" fill="#fff" opacity="0.9"/>'
    return o
MORE_BG=[('server','Серверная',server),('space','Космос',space),('matrix','Матрица',matrix),('stage','Сцена митапа',stage),('jerusalem','Иерусалим',jerusalem),
         ('deadsea','Мёртвое море',deadsea),('negev','Негев',negev),('underwater','Под водой',underwater),('shuk','Шук',shuk),('hermon','Хермон',hermon)]
