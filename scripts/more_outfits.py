import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from outfit import BODY, BO
OUT='#1f120c'; M='matrix(-1 0 0 1 1022 0)'
def clipped(inner): return (f'<g id="outfit"><defs><clipPath id="bodyClip"><path d="{BODY}"/></clipPath></defs>'
       f'<g clip-path="url(#bodyClip)">{inner}</g><path d="{BODY}" fill="none" stroke="{BO}" stroke-width="5" stroke-linejoin="round"/></g>')
def top(x): return '<g id="outfit-top">'+x+'</g>'
def shirt(col,y0=590):
    return f'<path d="M 200 {y0+20} Q 511 {y0-30} 840 {y0+20} L 840 1000 L 200 1000 Z" fill="{col}"/>'
def collar(col='#ffffff'):
    return (f'<path d="M 511 600 L 470 572 L 452 600 L 496 626 Z" fill="{col}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M 511 600 L 552 572 L 570 600 L 526 626 Z" fill="{col}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>')
def hoodie():
    o=shirt('#5c6bc0')+f'<path d="M 200 610 Q 511 560 840 610" fill="none" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<path d="M 440 586 Q 511 640 582 586 Q 511 616 440 586 Z" fill="#3f51b5" stroke="{OUT}" stroke-width="4"/>'
    o+='<path d="M 488 606 L 484 690 M 534 606 L 538 690" stroke="#f5f5f5" stroke-width="5" stroke-linecap="round"/><circle cx="484" cy="694" r="5" fill="#f5f5f5"/><circle cx="538" cy="694" r="5" fill="#f5f5f5"/>'
    o+=f'<path d="M 420 760 L 602 760 L 630 840 L 392 840 Z" fill="#4e5db0" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+='<path d="M 200 860 Q 511 900 840 860 L 840 1000 L 200 1000 Z" fill="#3f51b5"/>'+''.join(f'<path d="M {x} 872 L {x} 900" stroke="#34449a" stroke-width="4"/>' for x in range(250,800,16))
    o+='<text x="511" y="812" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="22" fill="#fff" text-anchor="middle" opacity="0.9">&lt;/&gt;</text>'
    return clipped(o),''
def tie():
    o=shirt('#ffffff')+collar()+f'<path d="M 200 610 Q 511 560 840 610" fill="none" stroke="#d0d0d0" stroke-width="3"/>'
    o+=f'<path d="M 498 600 L 524 600 L 530 624 L 492 624 Z" fill="#c62828" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<path d="M 494 624 L 528 624 L 548 820 L 511 860 L 474 820 Z" fill="#c62828" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M 480 {y} L 542 {y-24}" stroke="#ffd54f" stroke-width="5"/>' for y in range(680,840,34))
    return clipped(o),''
def bowtie():
    t=(f'<path d="M 511 590 L 468 568 C 458 580 458 604 468 614 Z" fill="#7a5cff" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
       f'<path d="M 511 590 L 554 568 C 564 580 564 604 554 614 Z" fill="#7a5cff" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
       f'<rect x="500" y="580" width="22" height="22" rx="6" fill="#5a3fd1" stroke="{OUT}" stroke-width="4"/>'
       '<circle cx="484" cy="590" r="3" fill="#fff"/><circle cx="538" cy="590" r="3" fill="#fff"/>')
    return '',top(t)
def cape():
    back=(f'<path d="M 300 520 C 200 640 150 820 160 960 Q 511 1000 862 960 C 872 820 822 640 722 520 Z" fill="#d32f2f" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
          '<path d="M 200 900 Q 260 940 320 930 M 700 930 Q 760 940 822 900" fill="none" stroke="#9a1c1c" stroke-width="5"/>')
    t=(f'<path d="M 300 520 Q 400 600 511 596 Q 622 600 722 520" fill="none" stroke="{OUT}" stroke-width="12" stroke-linecap="round"/><path d="M 300 520 Q 400 600 511 596 Q 622 600 722 520" fill="none" stroke="#d32f2f" stroke-width="7" stroke-linecap="round"/>'
       f'<circle cx="511" cy="596" r="14" fill="#ffd54f" stroke="{OUT}" stroke-width="4"/><path d="M 504 596 l 5 5 l 8 -10" fill="none" stroke="{OUT}" stroke-width="3"/>')
    return '',top(t),f'<g id="cape-back">{back}</g>'
def hawaii():
    o=shirt('#00a7b5')+f'<path d="M 200 610 Q 511 560 840 610" fill="none" stroke="{OUT}" stroke-width="5"/>'+collar('#00a7b5')
    import random; R=random.Random(2)
    for i in range(26):
        x=R.randint(220,820);y=R.randint(620,980);c=R.choice(['#ff6f61','#ffd54f','#ffffff','#ff8fb1'])
        o+=''.join(f'<ellipse cx="{x+8*__import__("math").cos(a*1.2566)}" cy="{y+8*__import__("math").sin(a*1.2566)}" rx="7" ry="5" fill="{c}" transform="rotate({a*72} {x} {y})"/>' for a in range(5))+f'<circle cx="{x}" cy="{y}" r="4" fill="#ffb300"/>'
        if i%3==0: o+=f'<path d="M {x+14} {y+6} q 22 -6 34 10 q -20 6 -34 -10 Z" fill="#2e7d32"/>'
    o+=f'<path d="M 511 610 L 511 1000" stroke="{OUT}" stroke-width="3"/>'+''.join(f'<circle cx="520" cy="{y}" r="4" fill="#fff" stroke="{OUT}" stroke-width="1.5"/>' for y in (700,760,820,880))
    return clipped(o),''
def tuxedo():
    o=shirt('#1c1c22')+f'<path d="M 470 600 L 552 600 L 540 1000 L 482 1000 Z" fill="#ffffff"/>'
    o+=f'<path d="M 470 600 L 420 640 L 490 820 L 511 700 Z" fill="#2a2a33" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/><path d="M 552 600 L 602 640 L 532 820 L 511 700 Z" fill="#2a2a33" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+=''.join(f'<circle cx="511" cy="{y}" r="4" fill="{OUT}"/>' for y in (640,670))
    o+=f'<path d="M 511 612 L 480 598 C 474 606 474 620 480 628 Z M 511 612 L 542 598 C 548 606 548 620 542 628 Z" fill="#1c1c22" stroke="{OUT}" stroke-width="3"/><rect x="503" y="604" width="16" height="16" rx="4" fill="#1c1c22"/>'
    o+='<path d="M 610 700 l 30 -4 l -4 14 Z" fill="#fff"/>'
    return clipped(o),''
def apron():
    o=(f'<path d="M 440 600 L 582 600 L 600 700 L 640 1000 L 382 1000 L 422 700 Z" fill="#ffffff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
       f'<path d="M 440 600 Q 420 560 400 520 M 582 600 Q 602 560 622 520" fill="none" stroke="#e0e0e0" stroke-width="8"/>'
       '<path d="M 300 720 L 422 708 M 722 720 L 600 708" stroke="#e0e0e0" stroke-width="8"/>'
       f'<rect x="460" y="780" width="102" height="60" rx="8" fill="#f1f1f1" stroke="{OUT}" stroke-width="4"/>'
       '<path d="M 400 900 Q 511 920 622 900" fill="none" stroke="#ff7043" stroke-width="6"/><path d="M 398 930 Q 511 950 624 930" fill="none" stroke="#ff7043" stroke-width="6"/>'
       '<circle cx="580" cy="660" r="10" fill="#e57373" opacity="0.6"/><circle cx="460" cy="880" r="7" fill="#e57373" opacity="0.5"/>')
    return clipped(o),''
def chain():
    t=''
    import math
    for i in range(23):
        a=math.radians(200+i*6.4); x=511+120*math.cos(a)*-1; y=520+90*math.sin(a)*-1
        t+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="5" fill="none" stroke="#e0a800" stroke-width="5" transform="rotate({i*6.4-60:.0f} {x:.1f} {y:.1f})"/>'
    t+=f'<circle cx="511" cy="636" r="28" fill="#ffc83d" stroke="{OUT}" stroke-width="5"/><text x="511" y="650" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="38" fill="#a86b00" text-anchor="middle">$</text>'
    return '',top(t)
def badge():
    t=(f'<path d="M 420 560 Q 470 720 500 776 M 602 560 Q 552 720 522 776" fill="none" stroke="#ff3f87" stroke-width="10"/>'
       f'<rect x="470" y="772" width="82" height="104" rx="8" fill="#fff" stroke="{OUT}" stroke-width="4"/><rect x="470" y="772" width="82" height="26" rx="8" fill="#7a5cff"/><rect x="470" y="790" width="82" height="8" fill="#7a5cff"/>'
       f'<text x="511" y="790" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="11" fill="#fff" text-anchor="middle">TECHRABBITS</text>'
       '<circle cx="511" cy="822" r="14" fill="#c98a5e"/><path d="M 486 852 L 536 852 M 492 864 L 530 864" stroke="#1f120c" stroke-width="3"/><rect x="500" y="766" width="22" height="10" rx="3" fill="#9aa3ad" stroke="#1f120c" stroke-width="2"/>')
    return '',top(t)
def idf():
    o=shirt('#5b6b3a')+f'<path d="M 200 610 Q 511 560 840 610" fill="none" stroke="{OUT}" stroke-width="5"/>'+collar('#5b6b3a')
    for x in (400,622):
        o+=f'<rect x="{x-50}" y="650" width="100" height="80" rx="6" fill="#56653a" stroke="{OUT}" stroke-width="3"/><path d="M {x-50} 676 L {x+50} 676" stroke="{OUT}" stroke-width="3"/><circle cx="{x}" cy="664" r="4" fill="#3d4727"/>'
    o+=f'<path d="M 511 620 L 511 1000" stroke="{OUT}" stroke-width="3"/>'+''.join(f'<circle cx="520" cy="{y}" r="4" fill="#3d4727"/>' for y in (720,780,840,900))
    o+='<rect x="580" y="610" width="50" height="14" rx="3" fill="#2e3a1f"/><text x="605" y="621" font-family="DejaVu Sans, Arial" font-size="10" fill="#d8c88a" text-anchor="middle">צה״ל</text>'
    return clipped(o),''
MORE_OF=[('hoodie','Худи',hoodie()),('tie','Галстук',tie()),('bowtie','Бабочка',bowtie()),('cape','Плащ героя',cape()),('hawaii','Гавайка',hawaii()),
         ('tuxedo','Смокинг',tuxedo()),('apron','Фартук',apron()),('chain','Золотая цепь',chain()),('badge','Бейдж конференции',badge()),('idf','Форма ЦАХАЛ',idf())]
def parts(v):
    d={}
    if v[0]: d['OUTFIT']=v[0]
    if v[1]: d['TOP']=v[1]
    if len(v)>2: d['BEHIND']=v[2]
    return d
