import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
OLB='#2e2622'
def tahana():
    R=random.Random(13)
    d='<defs>'+lg('thsky',[(0,'#b9b49a'),(1,'#e6dcb8')])+lg('thcon',[(0,'#9b958a'),(1,'#7f796f')])+lg('thconD',[(0,'#6d675e'),(1,'#57524b')])\
      +lg('thgr',[(0,'#77716a'),(1,'#5c5751')])+lg('thbag',[(0,'#3a3a40'),(1,'#16161a')],0,0,1,1)+rg('thlamp',[(0,'#fff1b0','0.55'),(1,'#fff1b0','0')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#thsky)"/>'
    # smog band
    o+='<rect y="120" width="1024" height="160" fill="#d8cfae" opacity="0.6"/>'
    # massive brutalist facade
    o+=f'<rect x="-10" y="170" width="1044" height="620" fill="url(#thcon)" stroke="{OLB}" stroke-width="4"/>'
    for k,y in enumerate(range(200,760,92)):
        o+=f'<rect x="-10" y="{y}" width="1044" height="26" fill="#aaa498" stroke="{OLB}" stroke-width="3"/>'
        o+=f'<rect x="-10" y="{y+26}" width="1044" height="10" fill="#000" opacity="0.18"/>'
        # dark window/openings row
        for x in range(10,1024,86):
            if R.random()<0.85:
                o+=f'<rect x="{x}" y="{y+40}" width="62" height="40" fill="#2f2c29" stroke="{OLB}" stroke-width="2"/>'
                if R.random()<0.3: o+=f'<rect x="{x+4}" y="{y+44}" width="{R.randint(16,40)}" height="32" fill="#8c7f5c" opacity="0.8"/>'
                if R.random()<0.2: o+=f'<path d="M {x+4} {y+46} L {x+58} {y+74} M {x+30} {y+42} L {x+20} {y+78}" stroke="#bdb6a6" stroke-width="2"/>'
    # rust/water streaks
    for i in range(26):
        x=R.randint(0,1024);y=R.choice(range(226,760,92));h=R.randint(30,120)
        o+=f'<path d="M {x} {y} q {R.randint(-4,4)} {h/2} {R.randint(-6,6)} {h}" stroke="{R.choice(["#5d4a35","#3f3a33","#6b5636"])}" stroke-width="{R.randint(3,8)}" opacity="0.35" stroke-linecap="round" fill="none"/>'
    # sign on concrete
    o+=f'<rect x="740" y="182" width="270" height="56" rx="4" fill="#1f4f8a" stroke="{OLB}" stroke-width="4"/><text x="875" y="222" font-family="DejaVu Sans, Arial, sans-serif" font-weight="bold" font-size="28" fill="#fff" text-anchor="middle">תחנה מרכזית</text>'
    o+=f'<path d="M 680 186 L 720 234" stroke="#fff" stroke-width="0"/><rect x="560" y="186" width="40" height="48" fill="#1f4f8a" opacity="0.0"/>'
    # bus ramp on the right with a bus
    o+=f'<path d="M 700 600 L 1034 430 L 1034 480 L 700 650 Z" fill="url(#thconD)" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<path d="M 700 600 L 1034 430" stroke="#b9b2a4" stroke-width="6"/>'
    for x in (760,880,1000): o+=f'<rect x="{x-14}" y="{650-(x-700)*0.51:.0f}" width="28" height="{200+(x-700)*0.51:.0f}" fill="url(#thconD)" stroke="{OLB}" stroke-width="3"/>'
    o+=f'<g transform="translate(860 520) rotate(-27)"><rect x="-90" y="-62" width="200" height="66" rx="10" fill="#4caf50" stroke="{OLB}" stroke-width="4"/><rect x="-90" y="-62" width="200" height="16" rx="8" fill="#e8e8e8" stroke="{OLB}" stroke-width="3"/>'+''.join(f'<rect x="{-80+i*34}" y="-42" width="26" height="22" fill="#2b3a44" stroke="{OLB}" stroke-width="2"/>' for i in range(6))+f'<circle cx="-50" cy="6" r="12" fill="#222" stroke="{OLB}" stroke-width="3"/><circle cx="70" cy="6" r="12" fill="#222" stroke="{OLB}" stroke-width="3"/></g>'
    # left pillar with graffiti
    o+=f'<rect x="60" y="300" width="150" height="560" fill="url(#thconD)" stroke="{OLB}" stroke-width="4"/><rect x="60" y="300" width="22" height="560" fill="#000" opacity="0.15"/>'
    o+=f'<path d="M 80 560 C 100 520 140 530 130 560 C 122 590 160 600 186 570" fill="none" stroke="#ff3f87" stroke-width="10" stroke-linecap="round"/><path d="M 84 620 C 110 600 130 640 160 610 C 176 596 190 620 196 640" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linecap="round"/><path d="M 96 680 l 20 -30 l 10 30 l 20 -30 l 10 30" fill="none" stroke="#facc15" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    # flickering lamp
    o+=f'<circle cx="230" cy="360" r="120" fill="url(#thlamp)"/><rect x="210" y="350" width="40" height="10" fill="#fff6c8" stroke="{OLB}" stroke-width="3"/>'
    # ground: stained asphalt/sidewalk
    o+=f'<rect x="0" y="790" width="1024" height="234" fill="url(#thgr)"/><path d="M 0 790 L 1024 790" stroke="{OLB}" stroke-width="4"/>'
    for i in range(14):
        x=R.randint(0,1000);y=R.randint(820,1010); o+=f'<ellipse cx="{x}" cy="{y}" rx="{R.randint(20,60)}" ry="{R.randint(6,14)}" fill="#3e3a35" opacity="0.35"/>'
    for i in range(40): o+=f'<circle cx="{R.randint(0,1024)}" cy="{R.randint(800,1020)}" r="{R.uniform(1.5,3.5):.1f}" fill="#4a4640" opacity="0.7"/>'
    o+=f'<path d="M 280 860 l 30 20 l -10 30 l 40 24 M 300 880 l 26 -8" fill="none" stroke="#3a3632" stroke-width="3"/><path d="M 760 980 l 40 -20 l 20 16 l 36 -30" fill="none" stroke="#3a3632" stroke-width="3"/>'
    o+=f'<ellipse cx="640" cy="960" rx="70" ry="14" fill="#8fa3b0" opacity="0.55"/><ellipse cx="626" cy="956" rx="24" ry="4" fill="#fff" opacity="0.4"/>'
    # mattresses left: one leaning, one lying
    o+=f'<g transform="rotate(-8 140 780)"><rect x="30" y="610" width="170" height="250" rx="22" fill="#e9dcc0" stroke="{OLB}" stroke-width="4"/>'
    for yy in range(640,850,36):
        for xx in range(56,190,40): o+=f'<circle cx="{xx}" cy="{yy}" r="3" fill="#b3a27e"/>'
    o+=f'<path d="M 50 630 L 180 630" stroke="#cfbf9c" stroke-width="3"/><ellipse cx="120" cy="720" rx="44" ry="30" fill="#b9935a" opacity="0.6"/><ellipse cx="80" cy="800" rx="24" ry="16" fill="#8f7a52" opacity="0.5"/><path d="M 160 840 q 10 -20 30 -10" fill="none" stroke="#7a5a2a" stroke-width="4"/></g>'
    o+=f'<path d="M -10 880 L 250 870 Q 270 870 270 890 L 270 920 Q 270 940 250 940 L -10 950 Z" fill="#c7b8d6" stroke="{OLB}" stroke-width="4" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M {x} 878 l 0 64" stroke="#a796b8" stroke-width="3"/>' for x in range(30,260,46))+'<ellipse cx="160" cy="910" rx="40" ry="14" fill="#8f7a52" opacity="0.45"/>'
    # cardboard boxes near mattress
    o+=f'<path d="M 230 820 L 300 812 L 306 870 L 236 878 Z" fill="#c69a63" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/><path d="M 230 820 L 252 800 L 318 794 L 300 812" fill="#d9ae75" stroke="{OLB}" stroke-width="3" stroke-linejoin="round"/><path d="M 244 840 l 40 -4" stroke="#8a6a3e" stroke-width="3"/>'
    # garbage bags pile right
    for (x,y,r) in [(830,900,56),(900,880,62),(960,910,54),(870,940,50),(1000,870,48)]:
        o+=f'<path d="M {x-r} {y+r*0.6} C {x-r*1.1} {y-r*0.4} {x-r*0.4} {y-r} {x} {y-r*0.9} C {x+r*0.5} {y-r} {x+r*1.1} {y-r*0.3} {x+r} {y+r*0.6} Z" fill="url(#thbag)" stroke="{OLB}" stroke-width="3"/>'
        o+=f'<path d="M {x-6} {y-r*0.9} l -8 -14 M {x+4} {y-r*0.9} l 8 -14" stroke="#16161a" stroke-width="5" stroke-linecap="round"/><path d="M {x-r*0.5} {y-r*0.3} q 10 -14 24 -14" fill="none" stroke="#6b6b75" stroke-width="3" stroke-linecap="round"/>'
    # shopping cart with junk
    o+=f'<g transform="translate(700 860)"><path d="M -60 -70 L 50 -70 L 40 -10 L -50 -10 Z" fill="none" stroke="#b8bcc4" stroke-width="5" stroke-linejoin="round"/>'+''.join(f'<path d="M {x} -70 L {x+2} -10" stroke="#b8bcc4" stroke-width="2.5"/>' for x in range(-46,46,14))+'<path d="M 50 -70 L 66 -90" stroke="#b8bcc4" stroke-width="5" stroke-linecap="round"/><path d="M -50 -10 L -44 10 L 36 10" fill="none" stroke="#b8bcc4" stroke-width="4"/><circle cx="-38" cy="18" r="7" fill="#333"/><circle cx="30" cy="18" r="7" fill="#333"/>'
    o+=f'<path d="M -50 -70 L -40 -100 L 0 -96 L -4 -70 Z" fill="#c69a63" stroke="{OLB}" stroke-width="3"/><rect x="0" y="-92" width="30" height="22" fill="#3b82f6" stroke="{OLB}" stroke-width="3" transform="rotate(12 15 -80)"/></g>'
    # litter: cans, bottle, paper, pigeons
    for x,y,c,a in [(380,930,'#e63946',20),(560,990,'#38bdf8',-60),(470,1005,'#a3e635',80)]:
        o+=f'<rect x="{x}" y="{y}" width="14" height="24" rx="3" fill="{c}" stroke="{OLB}" stroke-width="2" transform="rotate({a} {x+7} {y+12})"/>'
    o+=f'<path d="M 330 990 l 40 -8 l 4 12 l -40 8 Z" fill="#f1f1e6" stroke="{OLB}" stroke-width="2"/><path d="M 760 1000 l 46 -14 l 0 10 l -46 14 Z" fill="#7cb342" opacity="0.6" stroke="{OLB}" stroke-width="2"/>'
    for x,y,s in [(420,880,1),(590,870,-1)]:
        o+=f'<g transform="translate({x} {y}) scale({s} 1)"><ellipse cx="0" cy="0" rx="20" ry="13" fill="#8d93a0" stroke="{OLB}" stroke-width="2.5"/><circle cx="16" cy="-10" r="8" fill="#6f7685" stroke="{OLB}" stroke-width="2.5"/><path d="M 23 -10 l 7 2 l -7 2" fill="#e0a030"/><circle cx="18" cy="-12" r="1.6" fill="#ff7b2e"/><path d="M -6 12 l -2 8 M 4 12 l 2 8" stroke="#e07a5f" stroke-width="2"/><path d="M -12 -2 q 8 -6 18 0" fill="none" stroke="#5f6675" stroke-width="2.5"/></g>'
    return o
