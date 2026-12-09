import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
def office():
    R=random.Random(11)
    d='<defs>'+lg('owall',[(0,'#e9e4f2'),(1,'#d8d2e8')])+lg('ofl',[(0,'#c79a6c'),(1,'#a97a4e')])+lg('osky',[(0,'#7fc4ff'),(1,'#d9f0ff')])\
      +rg('olight',[(0,'#fff6d8','0.55'),(1,'#fff6d8','0')])+lg('omon',[(0,'#1d2333'),(1,'#2b3350')])+lg('oglass',[(0,'#ffffff','0.35'),(1,'#ffffff','0')],0,0,1,1)+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#owall)"/>'
    # wainscot
    o+=f'<rect x="0" y="640" width="1024" height="180" fill="#cfc6e0"/><path d="M 0 640 L 1024 640" stroke="{OL}" stroke-width="3" opacity="0.5"/>'
    for x in range(30,1024,120): o+=f'<rect x="{x}" y="660" width="96" height="140" rx="6" fill="none" stroke="#b9afcf" stroke-width="3"/>'
    # window with skyline + blinds
    wx,wy,ww,wh=60,90,330,400
    o+=f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#osky)"/>'
    o+=cloud(150,170,0.45)+cloud(310,140,0.35)
    x=wx
    while x<wx+ww:
        w=R.randint(30,55);h=R.randint(90,220)
        o+=f'<rect x="{x}" y="{wy+wh-h}" width="{w}" height="{h}" fill="{mix("#9fb3cf","#c7d6ea",R.random())}"/>'
        for yy in range(wy+wh-h+10,wy+wh-8,16):
            for xx in range(x+6,x+w-8,11): o+=f'<rect x="{xx}" y="{yy}" width="6" height="8" fill="#e8f1fb" opacity="0.8"/>'
        x+=w+R.randint(0,6)
    for i in range(9): o+=f'<rect x="{wx}" y="{wy+i*22}" width="{ww}" height="12" fill="#f4f1fa" opacity="0.92" stroke="#cfc6e0" stroke-width="1.5"/>'
    o+=f'<path d="M {wx+40} {wy} L {wx+40} {wy+200} M {wx+ww-40} {wy} L {wx+ww-40} {wy+200}" stroke="#9a92ad" stroke-width="2"/>'
    o+=f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#oglass)"/>'
    o+=f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#f7f5fb" stroke-width="16"/><rect x="{wx-8}" y="{wy-8}" width="{ww+16}" height="{wh+16}" fill="none" stroke="{OL}" stroke-width="3"/>'
    o+=f'<path d="M {wx+ww/2} {wy+200} L {wx+ww/2} {wy+wh} M {wx} {wy+300} L {wx+ww} {wy+300}" stroke="#f7f5fb" stroke-width="10"/>'
    o+=f'<rect x="{wx-20}" y="{wy+wh+4}" width="{ww+40}" height="14" rx="3" fill="#f7f5fb" stroke="{OL}" stroke-width="3"/>'
    # cactus on sill
    o+=f'<path d="M 340 {wy+wh-26} q 0 -30 12 -30 q 12 0 12 30 Z" fill="#5cae6a" stroke="{OL}" stroke-width="3"/><rect x="334" y="{wy+wh-28}" width="36" height="30" rx="4" fill="#e07a5f" stroke="{OL}" stroke-width="3"/>'
    # shelf with books
    sx,sy=640,220
    for k in range(2):
        yy=sy+k*130
        x=sx+10
        while x<sx+330:
            w=R.randint(14,26);h=R.randint(70,104);c=R.choice(['#e76f51','#2a9d8f','#e9c46a','#264653','#8e7cc3','#f4a261','#5c7cfa','#ef476f'])
            if R.random()<0.12:
                o+=f'<rect x="{x}" y="{yy-h+16}" width="{h}" height="{w}" fill="{c}" stroke="{OL}" stroke-width="2.5" transform="rotate(-90 {x} {yy})" opacity="0"/>'
            tilt = -8 if R.random()<0.1 else 0
            o+=f'<g transform="rotate({tilt} {x} {yy})"><rect x="{x}" y="{yy-h}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="2.5"/><rect x="{x+3}" y="{yy-h+10}" width="{w-6}" height="5" fill="{shade(c,0.4)}"/><rect x="{x+3}" y="{yy-24}" width="{w-6}" height="4" fill="{shade(c,-0.3)}"/></g>'
            x+=w+R.randint(1,4)
            if R.random()<0.08: x+=30
        o+=f'<rect x="{sx}" y="{yy}" width="350" height="14" rx="3" fill="#8b5e3c" stroke="{OL}" stroke-width="3"/>'
        o+=f'<path d="M {sx+20} {yy+14} l 0 14 l 18 0 M {sx+330} {yy+14} l 0 14 l -18 0" fill="none" stroke="#6b6b7a" stroke-width="4"/>'
    # small plant on shelf + mug of pens
    o+=f'<rect x="{sx+290}" y="{sy+130-36}" width="34" height="36" rx="5" fill="#fff" stroke="{OL}" stroke-width="3"/>'
    for i,a in enumerate((-30,-10,10,30)): o+=f'<path d="M {sx+307} {sy+94} q {a*0.6} -24 {a} -36 q {-a*0.2} 18 {-a*0.4} 36" fill="#4caf50" stroke="#2e6b33" stroke-width="2"/>'
    # wall clock
    o+=f'<circle cx="520" cy="130" r="48" fill="#fff" stroke="{OL}" stroke-width="6"/><circle cx="520" cy="130" r="40" fill="none" stroke="#e9e4f2" stroke-width="2"/>'
    for i in range(12):
        a=math.radians(i*30); o+=f'<line x1="{520+34*math.sin(a):.1f}" y1="{130-34*math.cos(a):.1f}" x2="{520+40*math.sin(a):.1f}" y2="{130-40*math.cos(a):.1f}" stroke="{OL}" stroke-width="{4 if i%3==0 else 2}"/>'
    o+=f'<line x1="520" y1="130" x2="520" y2="100" stroke="{OL}" stroke-width="5" stroke-linecap="round"/><line x1="520" y1="130" x2="545" y2="142" stroke="{OL}" stroke-width="4" stroke-linecap="round"/><circle cx="520" cy="130" r="5" fill="#e76f51"/>'
    # sticky-note board
    o+=f'<rect x="440" y="420" width="0" height="0"/>'
    # floor
    o+=f'<rect x="0" y="820" width="1024" height="204" fill="url(#ofl)"/>'
    for i,y in enumerate(range(820,1024,34)):
        o+=f'<path d="M 0 {y} L 1024 {y}" stroke="#8f6340" stroke-width="2.5"/>'
        off=(i*97)%180
        for x in range(off,1024,180): o+=f'<path d="M {x} {y} L {x} {y+34}" stroke="#8f6340" stroke-width="2.5"/>'
        for k in range(5):
            gx=R.randint(0,1000); o+=f'<path d="M {gx} {y+10+R.randint(0,14)} q 30 -4 60 0" fill="none" stroke="#d6ac7e" stroke-width="2" opacity="0.6"/>'
    o+=f'<path d="M 0 820 L 1024 820" stroke="{OL}" stroke-width="4"/><rect x="0" y="806" width="1024" height="14" fill="#f7f5fb" stroke="{OL}" stroke-width="3"/>'
    # rug
    o+=f'<ellipse cx="511" cy="930" rx="330" ry="60" fill="#5c7cfa" stroke="{OL}" stroke-width="4"/><ellipse cx="511" cy="930" rx="290" ry="46" fill="none" stroke="#ffd166" stroke-width="5" stroke-dasharray="14 10"/><ellipse cx="511" cy="930" rx="240" ry="34" fill="#748ffc"/>'
    # desk left with monitor showing code
    o+=f'<rect x="20" y="640" width="250" height="18" rx="4" fill="#f2f2f2" stroke="{OL}" stroke-width="3"/>'
    o+=f'<rect x="36" y="658" width="12" height="160" fill="#6b6b7a" stroke="{OL}" stroke-width="2.5"/><rect x="242" y="658" width="12" height="160" fill="#6b6b7a" stroke="{OL}" stroke-width="2.5"/>'
    o+=f'<rect x="170" y="658" width="80" height="100" fill="#e0e0e0" stroke="{OL}" stroke-width="3"/><path d="M 178 690 L 242 690 M 178 724 L 242 724" stroke="{OL}" stroke-width="2"/><circle cx="210" cy="676" r="3" fill="{OL}"/><circle cx="210" cy="708" r="3" fill="{OL}"/><circle cx="210" cy="742" r="3" fill="{OL}"/>'
    o+=f'<rect x="40" y="520" width="170" height="108" rx="8" fill="url(#omon)" stroke="{OL}" stroke-width="4"/><rect x="112" y="628" width="26" height="12" fill="#555" stroke="{OL}" stroke-width="2.5"/>'
    for i in range(8):
        ind=R.choice([0,0,10,20]);ln=R.randint(30,100)
        o+=f'<rect x="{54+ind}" y="{534+i*11}" width="{ln}" height="5" rx="2" fill="{R.choice(["#7ee787","#79c0ff","#ff7b72","#d2a8ff","#ffa657"])}"/>'
    o+=f'<rect x="60" y="626" width="90" height="10" rx="3" fill="#ddd" stroke="{OL}" stroke-width="2"/>'
    o+=f'<path d="M 226 640 L 226 600 Q 226 594 232 594 L 250 594 Q 256 594 256 600 L 256 640 Z" fill="#ffd166" stroke="{OL}" stroke-width="3"/><path d="M 256 606 q 14 2 0 22" fill="none" stroke="{OL}" stroke-width="3"/>'
    o+='<path d="M 232 586 q -4 -10 2 -18 M 244 586 q -4 -10 2 -18" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>'
    # monstera plant right
    px,py=900,820
    o+=f'<path d="M {px-50} {py-110} L {px+50} {py-110} L {px+40} {py} L {px-40} {py} Z" fill="#f4f1ea" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/><path d="M {px-48} {py-90} L {px+48} {py-90}" stroke="#d8d2c4" stroke-width="4"/>'
    for ang,ln,c in [(-60,150,'#2f8f4e'),(-25,190,'#3aa35b'),(5,200,'#2f8f4e'),(35,170,'#3aa35b'),(70,130,'#2f8f4e'),(-90,110,'#46b86a')]:
        a=math.radians(ang); ex=px+ln*math.sin(a); ey=py-110-ln*math.cos(a)
        o+=f'<path d="M {px} {py-110} Q {px+ln*0.3*math.sin(a)} {py-110-ln*0.6} {ex:.0f} {ey:.0f}" fill="none" stroke="#2e6b33" stroke-width="4"/>'
        o+=f'<g transform="translate({ex:.0f} {ey:.0f}) rotate({ang})"><path d="M 0 30 C -50 10 -46 -50 0 -54 C 46 -50 50 10 0 30 Z" fill="{c}" stroke="#1f4d2a" stroke-width="3"/>'
        o+='<path d="M 0 26 L 0 -48" stroke="#1f4d2a" stroke-width="2"/>'
        for s in (-1,1):
            for yy in (-30,-10,8): o+=f'<path d="M {s*34} {yy-2} Q {s*20} {yy+2} {s*4} {yy+8}" fill="none" stroke="#1f4d2a" stroke-width="2"/>'
        o+='</g>'
    # ceiling lamp light pool
    o+=f'<path d="M 511 0 L 511 30" stroke="{OL}" stroke-width="3"/><path d="M 480 30 L 542 30 L 560 60 L 462 60 Z" fill="#ffd166" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>'
    o+=f'<ellipse cx="511" cy="380" rx="420" ry="360" fill="url(#olight)"/>'
    return o
