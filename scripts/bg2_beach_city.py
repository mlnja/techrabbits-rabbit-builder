import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
def palm(x,y,h,lean,s=1):
    o='';segs=10;pts=[]
    for i in range(segs+1):
        t=i/segs; pts.append((x+lean*t*t, y-h*t))
    for i in range(segs):
        (x1,y1),(x2,y2)=pts[i],pts[i+1]; w=(16-8*i/segs)*s
        o+=f'<path d="M {x1-w} {y1} L {x2-w+2} {y2} L {x2+w-2} {y2} L {x1+w} {y1} Z" fill="{"#a8743f" if i%2 else "#966532"}" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>'
    tx,ty=pts[-1]
    for dx,dy in [(-190,90),(-160,-10),(-70,-80),(50,-90),(150,-20),(190,80),(-110,140),(90,150)]:
        dx*=s;dy*=s;top=min(dy,0)
        c1=(tx+dx*0.45,ty+top-80*s); c2=(tx+dx*0.5,ty+top-20*s)
        o+=f'<path d="M {tx} {ty} Q {c1[0]:.0f} {c1[1]:.0f} {tx+dx:.0f} {ty+dy:.0f} Q {c2[0]:.0f} {c2[1]:.0f} {tx} {ty+8} Z" fill="#3f9a4a" stroke="#1f4d2a" stroke-width="3" stroke-linejoin="round"/>'
        for k in range(2,11):
            t=k/11; bx=(1-t)**2*tx+2*(1-t)*t*c2[0]+t*t*(tx+dx); by=(1-t)**2*(ty+8)+2*(1-t)*t*c2[1]+t*t*(ty+dy)
            sx=-1 if dx<0 else 1
            o+=f'<path d="M {bx:.0f} {by:.0f} q {sx*6} 14 {sx*2} {26*s*(1-t*0.5):.0f}" fill="none" stroke="#2f7d3a" stroke-width="6" stroke-linecap="round"/>'
        o+=f'<path d="M {tx} {ty+2} Q {(c1[0]+c2[0])/2:.0f} {(c1[1]+c2[1])/2:.0f} {tx+dx*0.95:.0f} {ty+dy*0.95:.0f}" fill="none" stroke="#6cc070" stroke-width="2.5"/>'
    o+=''.join(f'<circle cx="{tx+dx}" cy="{ty+dy}" r="11" fill="#7a4b2c" stroke="{OL}" stroke-width="2.5"/>' for dx,dy in [(-8,10),(8,12),(0,20)])
    return o
def beach():
    R=random.Random(9)
    d='<defs>'+lg('bsky',[(0,'#3fb4ff'),(1,'#c8f0ff')])+lg('bsea',[(0,'#1584c4'),(0.6,'#24b3d6'),(1,'#6fe0e0')])+lg('bsand',[(0,'#f7e0b0'),(1,'#eac78a')])\
      +rg('bsun',[(0,'#fff3a0','0.9'),(1,'#fff3a0','0')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#bsky)"/><circle cx="820" cy="170" r="200" fill="url(#bsun)"/><circle cx="820" cy="170" r="70" fill="#ffe066" stroke="#ffb703" stroke-width="5"/>'
    o+=cloud(160,140,0.8,'#fff','#d4ecfa',None)+cloud(520,90,0.5)+cloud(640,230,0.35)
    for x,y in [(300,240),(340,220),(700,300)]: o+=f'<path d="M {x-14} {y} q 7 -8 14 0 q 7 -8 14 0" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>'
    o+='<rect x="0" y="560" width="1024" height="260" fill="url(#bsea)"/>'
    o+='<path d="M 760 560 C 790 520 860 510 900 530 C 930 520 980 530 1000 560 Z" fill="#7fb38a"/><path d="M 860 528 l 0 -30 m -10 6 q 10 -14 22 -2" stroke="#3f7a4a" stroke-width="3" fill="none"/>'
    o+=f'<g transform="translate(420 548)"><path d="M -40 0 L 40 0 L 30 14 L -30 14 Z" fill="#fff" stroke="{OL}" stroke-width="2.5"/><path d="M 0 0 L 0 -60 L 34 -6 Z" fill="#ff6b6b" stroke="{OL}" stroke-width="2.5"/><path d="M -4 -4 L -4 -50 L -30 -6 Z" fill="#fff" stroke="{OL}" stroke-width="2.5"/></g>'
    for i in range(40):
        x=R.randint(0,1000);y=R.randint(570,780);w=R.randint(20,60)
        o+=f'<path d="M {x} {y} q {w/4} -{w/8} {w/2} 0 q {w/4} {w/8} {w/2} 0" fill="none" stroke="#fff" stroke-width="{2+(y-560)/80:.1f}" opacity="0.55" stroke-linecap="round"/>'
    for i in range(14):
        x=R.randint(560,1000);y=R.randint(580,640); o+=f'<path d="M {x} {y} l 4 -4 l 4 4 l -4 4 Z" fill="#fff" opacity="0.9"/>'
    o+='<path d="M 0 790 C 200 760 420 800 640 776 C 800 760 920 770 1024 760 L 1024 1024 L 0 1024 Z" fill="#e3c28a"/>'
    o+='<path d="M 0 800 C 200 770 420 810 640 786 C 800 770 920 780 1024 770 L 1024 1024 L 0 1024 Z" fill="url(#bsand)"/>'
    o+='<path d="M 0 790 C 200 760 420 800 640 776 C 800 760 920 770 1024 760" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="40 10 20 12" stroke-linecap="round" opacity="0.9"/>'
    for i in range(260):
        x=R.randint(0,1024);y=R.randint(800,1024); o+=f'<circle cx="{x}" cy="{y}" r="{R.uniform(1,2.4):.1f}" fill="{R.choice(["#d6ad6b","#fff3d6"])}"/>'
    o+=palm(130,900,460,80,1.0)
    # umbrella + towel + chair
    o+='<g transform="translate(70 30)">'
    o+=f'<path d="M 880 960 L 840 640" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M 880 960 L 840 640" stroke="{OL}" stroke-width="2" />'
    seg=[(700,700),(745,680),(790,665),(840,660),(890,665),(935,680),(980,700)]
    for i in range(6):
        (x1,y1),(x2,y2)=seg[i],seg[i+1]
        o+=f'<path d="M 840 600 L {x1} {y1} Q {(x1+x2)/2} {(y1+y2)/2-10} {x2} {y2} Z" fill="{"#ff595e" if i%2 else "#fff"}" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>'
    o+=f'<circle cx="840" cy="598" r="7" fill="#ff595e" stroke="{OL}" stroke-width="2.5"/></g>'
    o+=f'<g transform="rotate(-6 820 960)"><rect x="700" y="930" width="240" height="70" rx="6" fill="#4cc9f0" stroke="{OL}" stroke-width="3"/>'+''.join(f'<rect x="{700+i*40}" y="930" width="20" height="70" fill="#fff" opacity="0.8"/>' for i in range(6))+'</g>'
    o+=f'<circle cx="250" cy="960" r="34" fill="#fff" stroke="{OL}" stroke-width="3"/><path d="M 216 960 A 34 34 0 0 1 250 926 L 250 960 Z" fill="#ff595e"/><path d="M 250 926 A 34 34 0 0 1 284 960 L 250 960 Z" fill="#ffca3a"/><path d="M 250 994 A 34 34 0 0 1 216 960 L 250 960 Z" fill="#1982c4"/><circle cx="250" cy="960" r="34" fill="none" stroke="{OL}" stroke-width="3"/><circle cx="240" cy="944" r="7" fill="#fff" opacity="0.6"/>'
    o+=f'<path d="M 330 900 L 380 900 L 372 950 L 338 950 Z" fill="#ffca3a" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/><path d="M 334 902 Q 355 870 376 902" fill="none" stroke="{OL}" stroke-width="3"/><path d="M 390 950 l 30 -50 l 10 6 l -30 50 Z" fill="#8ac926" stroke="{OL}" stroke-width="2.5"/>'
    o+=f'<path d="M 620 970 l 8 -18 l 8 18 l 19 2 l -14 12 l 4 19 l -17 -10 l -17 10 l 4 -19 l -14 -12 Z" fill="#ff924c" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>'
    o+=f'<path d="M 120 1000 q 14 -26 28 0 Z" fill="#ffd6e0" stroke="{OL}" stroke-width="2.5"/><path d="M 134 976 l 0 22 M 126 984 l 4 14 M 142 984 l -4 14" stroke="{OL}" stroke-width="1.5"/>'
    return o
def city():
    R=random.Random(21)
    d='<defs>'+lg('csky',[(0,'#1b1846'),(0.45,'#5b3a8c'),(0.8,'#e0628a'),(1,'#ffb27a')])+rg('cglow',[(0,'#fff3b0','0.7'),(1,'#fff3b0','0')])+rg('csun',[(0,'#ffcf7a','0.8'),(1,'#ffcf7a','0')])+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#csky)"/>'
    for i in range(60): o+=f'<circle cx="{R.randint(0,1024)}" cy="{R.randint(0,330)}" r="{R.uniform(0.8,2.2):.1f}" fill="#fff" opacity="{R.uniform(0.4,1):.2f}"/>'
    o+='<circle cx="830" cy="110" r="38" fill="#fff6d8"/><circle cx="846" cy="100" r="34" fill="#2a1f5a"/>'
    o+='<circle cx="511" cy="620" r="320" fill="url(#csun)"/><circle cx="511" cy="640" r="110" fill="#ffb86b" opacity="0.8"/>'
    o+=cloud(200,300,0.6,'#f08bb0','#b9588a')+cloud(760,260,0.5,'#f08bb0','#b9588a')
    def layer(col,wc,hmin,hmax,y0,lit,detail):
        o='';x=-20
        while x<1050:
            w=R.randint(70,140);h=R.randint(hmin,hmax);top=y0-h
            o+=f'<rect x="{x}" y="{top}" width="{w}" height="{h+60}" fill="{col}"' + (f' stroke="{OL}" stroke-width="2.5"' if detail else '') + '/>'
            r=R.random()
            if r<0.25: o+=f'<rect x="{x+w/2-2}" y="{top-50}" width="4" height="50" fill="{col}"/><circle cx="{x+w/2}" cy="{top-52}" r="4" fill="#ff4d6d"/>'
            elif r<0.45: o+=f'<path d="M {x+10} {top} L {x+w/2} {top-30} L {x+w-10} {top} Z" fill="{col}"/>'
            elif r<0.6 and detail: o+=f'<rect x="{x+14}" y="{top-26}" width="30" height="26" fill="{shade(col,-0.2)}" stroke="{OL}" stroke-width="2"/><path d="M {x+16} {top} l 0 10 M {x+42} {top} l 0 10" stroke="{OL}" stroke-width="2"/>'
            for yy in range(top+16,y0-10,26 if detail else 20):
                for xx in range(x+10,x+w-14,20 if detail else 14):
                    if R.random()<lit: o+=f'<rect x="{xx}" y="{yy}" width="{10 if detail else 6}" height="{14 if detail else 9}" fill="{wc}"/>'
                    elif detail: o+=f'<rect x="{xx}" y="{yy}" width="10" height="14" fill="{shade(col,-0.25)}"/>'
                if detail and R.random()<0.3: o+=f'<rect x="{x+4}" y="{yy+16}" width="{w-8}" height="5" fill="{shade(col,0.15)}" stroke="{OL}" stroke-width="1.5"/>'
            x+=w+R.randint(2,14)
        return o
    o+=layer('#6a4c9c','#c9a7ff',300,460,760,0.3,False)
    o+=layer('#3c2c6a','#ffd36b',220,380,800,0.45,False)
    o+=layer('#2a2048','#ffe08a',140,300,830,0.5,True)
    # street
    o+=f'<rect x="0" y="830" width="1024" height="60" fill="#8a8aa0" stroke="{OL}" stroke-width="3"/>'
    for x in range(0,1024,64): o+=f'<path d="M {x} 830 L {x-10} 890" stroke="#6f6f86" stroke-width="2.5"/>'
    o+=f'<rect x="0" y="888" width="1024" height="12" fill="#b4b4c6" stroke="{OL}" stroke-width="3"/><rect x="0" y="900" width="1024" height="124" fill="#34344a"/>'
    for x in range(-20,1024,150): o+=f'<rect x="{x}" y="966" width="80" height="10" rx="4" fill="#ffd54f"/>'
    # lamps
    for x in (110,912):
        o+=f'<circle cx="{x}" cy="610" r="110" fill="url(#cglow)"/><rect x="{x-6}" y="610" width="12" height="230" fill="#22223a" stroke="{OL}" stroke-width="2"/><rect x="{x-12}" y="826" width="24" height="10" fill="#22223a"/>'
        o+=f'<path d="M {x-18} 610 L {x+18} 610 L {x+10} 580 L {x-10} 580 Z" fill="#22223a" stroke="{OL}" stroke-width="2"/><rect x="{x-10}" y="610" width="20" height="10" fill="#fff3b0"/>'
    # tree in planter, bench, bike, cone
    o+=f'<rect x="210" y="790" width="70" height="44" fill="#9a8c7a" stroke="{OL}" stroke-width="3"/><rect x="240" y="700" width="10" height="92" fill="#6d4329" stroke="{OL}" stroke-width="2"/>'
    for dx,dy,r in [(-30,-10,30),(25,-14,32),(0,-40,36)]: o+=f'<circle cx="{245+dx}" cy="{690+dy}" r="{r+3}" fill="{OL}"/>'
    for dx,dy,r in [(-30,-10,30),(25,-14,32),(0,-40,36)]: o+=f'<circle cx="{245+dx}" cy="{690+dy}" r="{r}" fill="#3f8f5a"/><circle cx="{245+dx-8}" cy="{690+dy-8}" r="{r*0.5}" fill="#58a874"/>'
    o+=f'<rect x="740" y="790" width="130" height="10" rx="3" fill="#c0703a" stroke="{OL}" stroke-width="2.5"/><rect x="740" y="770" width="130" height="10" rx="3" fill="#c0703a" stroke="{OL}" stroke-width="2.5"/><rect x="740" y="806" width="130" height="10" rx="3" fill="#c0703a" stroke="{OL}" stroke-width="2.5"/><path d="M 752 816 L 752 838 M 858 816 L 858 838" stroke="#22223a" stroke-width="6"/>'
    o+=f'<path d="M 960 840 L 970 800 L 984 800 L 994 840 Z" fill="#ff7b2e" stroke="{OL}" stroke-width="2.5"/><rect x="964" y="814" width="26" height="8" fill="#fff"/><rect x="954" y="838" width="46" height="6" fill="#ff7b2e" stroke="{OL}" stroke-width="2"/>'
    o+=f'<g fill="none" stroke="#e5e5f0" stroke-width="4"><circle cx="330" cy="818" r="18"/><circle cx="392" cy="818" r="18"/><path d="M 330 818 L 352 790 L 380 790 L 392 818 M 352 790 L 362 818 L 380 790 M 348 784 L 360 784 M 380 790 L 384 778 L 394 778"/></g>'
    for x,y in [(600,360),(630,345),(660,370)]: o+=f'<path d="M {x-10} {y} q 5 -6 10 0 q 5 -6 10 0" fill="none" stroke="#1b1846" stroke-width="2.5" stroke-linecap="round"/>'
    return o
