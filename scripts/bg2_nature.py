import sys,random,math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from bg2_common import *
def pine(x,y,s,c,ol,trunk='#6d4329'):
    o=f'<rect x="{x-7*s}" y="{y-20*s}" width="{14*s}" height="{36*s}" fill="{trunk}" stroke="{ol}" stroke-width="{2.5*s}"/>'
    for i,(w,h) in enumerate([(80,70),(64,62),(46,56)]):
        yy=y-20*s-i*42*s
        o+=f'<path d="M {x-w*s} {yy} Q {x-w*0.4*s} {yy-h*0.3*s} {x} {yy-h*s} Q {x+w*0.4*s} {yy-h*0.3*s} {x+w*s} {yy} Q {x} {yy+12*s} {x-w*s} {yy} Z" fill="{c}" stroke="{ol}" stroke-width="{2.5*s}" stroke-linejoin="round"/>'
        o+=f'<path d="M {x} {yy-h*s+6*s} Q {x+w*0.35*s} {yy-h*0.3*s} {x+w*0.8*s} {yy-2*s} Q {x+w*0.3*s} {yy+4*s} {x} {yy+4*s} Z" fill="{shade(c,-0.2)}"/>'
    return o
def roundtree(x,y,s,c,ol):
    o=f'<path d="M {x-10*s} {y} L {x-6*s} {y-90*s} L {x+6*s} {y-90*s} L {x+10*s} {y} Z" fill="#7a4b2c" stroke="{ol}" stroke-width="{3*s}"/>'
    bl=[(-40,-110,46),(30,-120,50),(0,-160,52),(-50,-150,36),(50,-160,36)]
    o+=''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{r*s+3*s}" fill="{ol}"/>' for dx,dy,r in bl)
    o+=''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{r*s}" fill="{c}"/>' for dx,dy,r in bl)
    o+=''.join(f'<circle cx="{x+(dx-10)*s}" cy="{y+(dy-12)*s}" r="{r*s*0.55}" fill="{shade(c,0.18)}"/>' for dx,dy,r in bl)
    return o
def forest():
    R=random.Random(5)
    d='<defs>'+lg('fsky',[(0,'#8fd3ff'),(0.7,'#e9f7e1'),(1,'#fdf3d0')])+rg('fsun',[(0,'#fff8c4','0.9'),(1,'#fff8c4','0')])\
      +lg('fgr',[(0,'#7cc35b'),(1,'#4f9a3c')])+lg('fbeam',[(0,'#fffbe0','0.45'),(1,'#fffbe0','0')],0,0,0.4,1)+'</defs>'
    o=d+'<rect width="1024" height="1024" fill="url(#fsky)"/><circle cx="800" cy="170" r="190" fill="url(#fsun)"/><circle cx="800" cy="170" r="58" fill="#fff6b8"/>'
    o+=cloud(220,150,0.7)+cloud(560,100,0.45)
    # mountains
    o+='<path d="M 0 560 L 120 420 L 210 500 L 340 360 L 470 520 L 600 400 L 720 500 L 860 380 L 1024 520 L 1024 700 L 0 700 Z" fill="#b8d6e8"/>'
    o+='<path d="M 340 360 L 312 392 L 330 388 L 346 400 L 362 384 L 372 392 Z M 860 380 L 832 412 L 850 406 L 866 418 L 880 404 L 888 410 Z" fill="#fff"/>'
    for layer,(c,y0,sc,n) in enumerate([('#8fbf9a',610,0.55,16),('#5f9e6e',660,0.8,11)]):
        o+=f'<path d="M 0 {y0} C 200 {y0-30} 400 {y0+10} 600 {y0-20} C 800 {y0-40} 900 {y0} 1024 {y0-10} L 1024 1024 L 0 1024 Z" fill="{c}"/>'
        for i in range(n):
            x=R.randint(-20,1040); o+=pine(x,y0+R.randint(0,20),sc*R.uniform(0.8,1.1),shade(c,-0.15),shade(c,-0.5))
    # sun beams
    for x in (560,680,800): o+=f'<path d="M {x} 0 L {x+60} 0 L {x-140} 1024 L {x-260} 1024 Z" fill="url(#fbeam)" opacity="0.6"/>'
    # mid trees
    for x,y,s in [(60,800,1.25),(950,810,1.3),(190,770,0.9)]: o+=pine(x,y,s,'#2f7d45',OL)
    o+=roundtree(820,790,1.0,'#4caf50',OL)
    # meadow
    o+='<path d="M 0 790 C 300 760 700 770 1024 790 L 1024 1024 L 0 1024 Z" fill="url(#fgr)"/>'
    o+=f'<path d="M 0 790 C 300 760 700 770 1024 790" fill="none" stroke="{OL}" stroke-width="3" opacity="0.5"/>'
    # path
    o+='<path d="M 400 1024 C 440 940 480 880 500 790 L 530 790 C 560 880 640 950 700 1024 Z" fill="#d9b98a"/><path d="M 420 1024 C 460 950 490 880 505 800" fill="none" stroke="#c4a06e" stroke-width="4"/>'
    for i in range(30):
        x=R.randint(440,660);y=R.randint(820,1010); o+=f'<ellipse cx="{x}" cy="{y}" rx="{R.randint(3,7)}" ry="{R.randint(2,4)}" fill="#bfa070"/>'
    for i in range(90):
        x=R.randint(0,1024);y=R.randint(800,1024)
        if 400<x<700 and y>840: continue
        o+=tuft(x,y,R.uniform(0.7,1.3),R.choice(['#3d8a32','#5fb24a','#47993a']))
    # rocks, mushrooms, flowers, fern
    o+=f'<path d="M 120 930 C 110 900 140 880 180 884 C 220 886 236 910 228 932 Z" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/><path d="M 140 900 Q 160 890 186 894" fill="none" stroke="#c8d0d8" stroke-width="4" stroke-linecap="round"/>'
    for x,y,s in [(270,900,1.0),(300,915,0.7),(780,940,0.9)]:
        o+=f'<path d="M {x-6*s} {y} L {x-5*s} {y-22*s} L {x+5*s} {y-22*s} L {x+6*s} {y} Z" fill="#f4ead8" stroke="{OL}" stroke-width="2.5"/><path d="M {x-24*s} {y-20*s} Q {x} {y-52*s} {x+24*s} {y-20*s} Z" fill="#e63946" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>'
        o+=''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{3.5*s}" fill="#fff"/>' for dx,dy in [(-10,-28),(4,-36),(12,-26)])
    for i in range(16):
        x=R.choice([R.randint(20,380),R.randint(680,1000)]);y=R.randint(830,1010);c=R.choice(['#ff6b8a','#ffd54f','#ffffff','#b197fc'])
        o+=f'<path d="M {x} {y+14} L {x} {y}" stroke="#2e6b33" stroke-width="2"/>'+''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="5" fill="{c}" stroke="{OL}" stroke-width="1"/>' for dx,dy in [(0,-6),(6,0),(0,6),(-6,0)])+f'<circle cx="{x}" cy="{y}" r="4" fill="#ffb300"/>'
    for bx,by,c in [(330,560,'#ffb3c6'),(720,600,'#a0c4ff')]:
        o+=f'<g transform="translate({bx} {by}) rotate(-15)"><ellipse cx="-8" cy="0" rx="10" ry="7" fill="{c}" stroke="{OL}" stroke-width="2"/><ellipse cx="8" cy="0" rx="10" ry="7" fill="{c}" stroke="{OL}" stroke-width="2"/><rect x="-1.5" y="-7" width="3" height="14" fill="{OL}"/></g>'
    return o
