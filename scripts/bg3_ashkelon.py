import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
OLB='#2e2a26'
HEART='M 0 40 C -30 10 -120 -20 -120 -90 C -120 -150 -50 -165 0 -105 C 50 -165 120 -150 120 -90 C 120 -20 30 10 0 40 Z'
def sculpture(x,y):
    d=('<defs>'+lg('steel',[(0,'#f4f6f8'),(0.35,'#9aa3ad'),(0.55,'#ffffff'),(0.8,'#7d8791'),(1,'#d9dee3')],0,0,1,1)
       +lg('bronze',[(0,'#8fb3a3'),(0.5,'#5f8b7a'),(1,'#456b5d')],0,0,1,0)+lg('base',[(0,'#ffffff'),(1,'#dfe3e6')])+'</defs>')
    o=d
    # base block (front + top)
    o+=f'<path d="M {x-150} {y-30} L {x+170} {y-30} L {x+190} {y-12} L {x-130} {y-12} Z" fill="#f4f6f7" stroke="{OLB}" stroke-width="3.5" stroke-linejoin="round"/>'
    o+=f'<rect x="{x-150}" y="{y-12}" width="340" height="70" fill="url(#base)" stroke="{OLB}" stroke-width="3.5"/>'
    o+=f'<text x="{x+20}" y="{y+40}" font-family="Arial Narrow, DejaVu Sans Condensed, Arial, sans-serif" font-stretch="condensed" font-weight="bold" font-size="34" fill="#6f9a8a" stroke="#3f6457" stroke-width="1.2" text-anchor="middle" textLength="316" lengthAdjust="spacingAndGlyphs">I LOVE ASHKELON</text>'
    o+=f'<ellipse cx="{x+30}" cy="{y-22}" rx="48" ry="8" fill="#b5654a" stroke="{OLB}" stroke-width="2.5"/>'
    o+=f'<g transform="translate({x+60} 0) scale(-1 1) translate({-x} 0)">'
    # heart (polished steel ring)
    hx,hy=x-10,y-170
    tr=f'translate({hx} {hy}) rotate(-12) scale(0.95)'
    o+=f'<path d="{HEART}" transform="{tr}" fill="none" stroke="{OLB}" stroke-width="40" stroke-linejoin="round"/>'
    o+=f'<path d="{HEART}" transform="{tr}" fill="none" stroke="url(#steel)" stroke-width="33" stroke-linejoin="round"/>'
    o+=f'<path d="{HEART}" transform="{tr}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" opacity="0.8" stroke-dasharray="60 40 20 80"/>'
    o+=f'<path d="{HEART}" transform="{tr} scale(0.86)" fill="none" stroke="#5f6a75" stroke-width="3" opacity="0.6"/>'
    # bronze figures (two entwined ribbons rising through the heart)
    b=f'stroke="{OLB}" stroke-width="3.5" stroke-linejoin="round"'
    o+=f'<path d="M {x+20} {y-24} C {x+10} {y-120} {x+70} {y-200} {x+60} {y-300} C {x+56} {y-340} {x+40} {y-370} {x+30} {y-400} C {x+52} {y-372} {x+76} {y-330} {x+80} {y-290} C {x+86} {y-200} {x+40} {y-110} {x+48} {y-24} Z" fill="url(#bronze)" {b}/>'
    o+=f'<path d="M {x+40} {y-24} C {x+70} {y-140} {x+110} {y-230} {x+82} {y-330} C {x+76} {y-356} {x+90} {y-380} {x+100} {y-400} C {x+104} {y-370} {x+100} {y-350} {x+104} {y-330} C {x+120} {y-240} {x+90} {y-140} {x+62} {y-24} Z" fill="#6f9a8a" {b}/>'
    o+=f'<path d="M {x+60} {y-300} C {x+20} {y-290} {x-20} {y-300} {x-50} {y-280}" fill="none" stroke="{OLB}" stroke-width="13" stroke-linecap="round"/><path d="M {x+60} {y-300} C {x+20} {y-290} {x-20} {y-300} {x-50} {y-280}" fill="none" stroke="#6f9a8a" stroke-width="8" stroke-linecap="round"/>'
    o+=f'<circle cx="{x-54}" cy="{y-292}" r="10" fill="#6f9a8a" {b}/><circle cx="{x+20}" cy="{y-330}" r="11" fill="#6f9a8a" {b}/>'
    o+=f'<path d="M {x+50} {y-60} C {x+48} {y-130} {x+80} {y-200} {x+76} {y-260}" fill="none" stroke="#a9c9bb" stroke-width="3" opacity="0.7"/>'
    o+='</g>'
    # dog lying on the base (right end)
    dx,dy=x+128,y-36
    o+=(f'<g transform="translate({dx} {dy}) scale(1.35)">'
        f'<ellipse cx="18" cy="-12" rx="40" ry="20" fill="#9a5a2c" stroke="{OLB}" stroke-width="3"/>'
        f'<path d="M 46 -16 Q 66 -8 60 6" fill="none" stroke="{OLB}" stroke-width="6" stroke-linecap="round"/><path d="M 46 -16 Q 66 -8 60 6" fill="none" stroke="#9a5a2c" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M -30 2 L -2 2" stroke="{OLB}" stroke-width="12" stroke-linecap="round"/><path d="M -30 2 L -2 2" stroke="#b06b36" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M -20 8 L 10 8" stroke="{OLB}" stroke-width="12" stroke-linecap="round"/><path d="M -20 8 L 10 8" stroke="#b06b36" stroke-width="7" stroke-linecap="round"/>'
        f'<circle cx="-14" cy="-34" r="22" fill="#9a5a2c" stroke="{OLB}" stroke-width="3"/>'
        f'<path d="M -32 -48 Q -40 -36 -30 -28 L -26 -46 Z M 2 -50 Q 10 -38 2 -30 L -4 -48 Z" fill="#5a3218" stroke="{OLB}" stroke-width="2.5" stroke-linejoin="round"/>'
        f'<ellipse cx="-14" cy="-24" rx="14" ry="11" fill="#2b1a12"/>'
        f'<path d="M -18 -18 Q -18 -2 -12 -2 Q -6 -2 -8 -18 Z" fill="#ff7aa2" stroke="{OLB}" stroke-width="2"/>'
        f'<circle cx="-22" cy="-38" r="3" fill="#1a1a1a"/><circle cx="-6" cy="-38" r="3" fill="#1a1a1a"/><circle cx="-21" cy="-39" r="1" fill="#fff"/><circle cx="-5" cy="-39" r="1" fill="#fff"/>'
        f'<ellipse cx="-14" cy="-29" rx="4" ry="3" fill="#111"/>'
        f'<path d="M -4 -18 Q 4 -10 14 -14" fill="none" stroke="#3a3a3a" stroke-width="3"/>'
        '</g>')
    return o
def ashkelon():
    R=random.Random(17)
    d='<defs>'+lg('asky',[(0,'#4f86c9'),(0.6,'#a9cdee'),(1,'#e8f2fa')])+lg('asea',[(0,'#2f6fa6'),(1,'#5aa4cc')])+lg('adune',[(0,'#e6cf9e'),(1,'#d2b57d')])\
      +lg('aroad',[(0,'#55575c'),(1,'#3f4146')])+lg('apave',[(0,'#b7b2aa'),(1,'#8f8a83')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#asky)"/>'
    o+=cloud(160,150,0.9,'#ffffff','#d5e2ef')+cloud(520,110,0.6,'#ffffff','#d5e2ef')+cloud(860,200,0.7,'#ffffff','#d5e2ef')+cloud(360,260,0.45,'#ffffff','#dbe6f1')
    # sea
    o+='<rect y="560" width="1024" height="70" fill="url(#asea)"/><path d="M 0 560 L 1024 560" stroke="#2a5d8c" stroke-width="2"/>'
    for i in range(18): x=R.randint(0,1000);y=R.randint(570,620); o+=f'<path d="M {x} {y} l {R.randint(12,30)} 0" stroke="#fff" stroke-width="2" opacity="0.5" stroke-linecap="round"/>'
    # dunes / grass strip
    o+='<path d="M 0 604 C 200 592 420 610 620 598 C 800 590 920 604 1024 598 L 1024 680 L 0 680 Z" fill="url(#adune)"/>'
    for i in range(50): o+=tuft(R.randint(0,1024),R.randint(612,676),R.uniform(0.6,1.1),R.choice(['#7a9a4a','#8fae58','#6b8a3e']))
    # lamp posts along the promenade (small, far)
    for x in (30,110,190,860,940,1010):
        o+=f'<rect x="{x-2}" y="540" width="4" height="70" fill="#3d5a4a"/><path d="M {x-10} 542 L {x+10} 542" stroke="#3d5a4a" stroke-width="4" stroke-linecap="round"/><circle cx="{x-10}" cy="546" r="4" fill="#fff"/><circle cx="{x+10}" cy="546" r="4" fill="#fff"/>'
    # road with red-white curb
    o+=f'<path d="M 0 680 L 1024 680 L 1024 760 L 0 760 Z" fill="url(#aroad)"/>'
    o+=f'<rect y="676" width="1024" height="8" fill="#fff"/>'+''.join(f'<rect x="{x}" y="676" width="30" height="8" fill="#d94040"/>' for x in range(0,1024,60))
    for x in range(-20,1024,110): o+=f'<rect x="{x}" y="718" width="56" height="5" fill="#f2f2f2" opacity="0.85"/>'
    o+=f'<rect y="756" width="1024" height="10" fill="#fff" stroke="{OLB}" stroke-width="2"/>'+''.join(f'<rect x="{x}" y="757" width="30" height="8" fill="#d94040"/>' for x in range(30,1024,60))
    # paved plaza
    o+=f'<rect y="766" width="1024" height="258" fill="url(#apave)"/>'
    for i,y in enumerate(range(770,1024,18)):
        o+=f'<path d="M 0 {y} L 1024 {y}" stroke="#7d786f" stroke-width="1.2" opacity="0.6"/>'
        for x in range((i%2)*18,1024,36): o+=f'<path d="M {x} {y} L {x} {y+18}" stroke="#7d786f" stroke-width="1.2" opacity="0.6"/>'
    o+=f'<path d="M 0 780 C 300 800 700 800 1024 780" fill="none" stroke="#d9cfa8" stroke-width="10" opacity="0.7"/>'
    # pampas grass clump on the left
    for i in range(16):
        a=-1.0+i*0.13; L=R.randint(130,190); bx=110
        ex=bx+L*math.sin(a); ey=860-L*math.cos(a)
        o+=f'<path d="M {bx} 860 Q {bx+L*0.3*math.sin(a)} {860-L*0.6} {ex:.0f} {ey:.0f}" fill="none" stroke="#6f8a40" stroke-width="4" stroke-linecap="round"/>'
        if i%2==0: o+=f'<ellipse cx="{ex:.0f}" cy="{ey-14:.0f}" rx="9" ry="28" fill="#efe3c0" stroke="#c9b98a" stroke-width="2" transform="rotate({math.degrees(a):.0f} {ex:.0f} {ey-14:.0f})"/>'
    o+=f'<ellipse cx="110" cy="862" rx="70" ry="12" fill="#5f7a34"/>'
    o+='<g transform="translate(818 884) scale(0.98)">'+sculpture(0,0)+'</g>'
    return o
