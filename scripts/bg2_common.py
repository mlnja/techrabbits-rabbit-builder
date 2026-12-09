import random, math
OL='#3a2418'   # softer outline for backgrounds
def lg(id,stops,x1=0,y1=0,x2=0,y2=1):
    s=''.join(f'<stop offset="{o}" stop-color="{c}"{"" if len(t)<1 else f" stop-opacity=\"{t[0]}\""}/>' for o,c,*t in stops)
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'
def rg(id,stops,cx=0.5,cy=0.5,r=0.5):
    s=''.join(f'<stop offset="{o}" stop-color="{c}"{"" if len(t)<1 else f" stop-opacity=\"{t[0]}\""}/>' for o,c,*t in stops)
    return f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'
def shade(h,f):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    if f>0: r,g,b=[int(c+(255-c)*f) for c in (r,g,b)]
    else: r,g,b=[int(c*(1+f)) for c in (r,g,b)]
    return f'#{r:02x}{g:02x}{b:02x}'
def mix(a,b,t):
    a=a.lstrip('#');b=b.lstrip('#')
    ca=[int(a[i:i+2],16) for i in (0,2,4)];cb=[int(b[i:i+2],16) for i in (0,2,4)]
    return '#'+''.join(f'{int(x+(y-x)*t):02x}' for x,y in zip(ca,cb))
def cloud(x,y,s,c='#ffffff',sh='#d9e6f2',ol=None):
    bl=[(-60,10,34),(-25,-12,42),(20,-20,46),(60,0,36),(85,18,24),(-85,20,22)]
    o=''
    if ol: o+=''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{r*s+3}" fill="{ol}"/>' for dx,dy,r in bl)
    o+=''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{r*s}" fill="{sh}"/>' for dx,dy,r in bl)
    o+=''.join(f'<circle cx="{x+dx*s-4*s}" cy="{y+dy*s-6*s}" r="{r*s*0.92}" fill="{c}"/>' for dx,dy,r in bl)
    o+=f'<rect x="{x-90*s}" y="{y+18*s}" width="{180*s}" height="{18*s}" fill="{sh}"/>'
    return o
def tuft(x,y,s,c):
    return f'<path d="M {x-8*s} {y} Q {x-10*s} {y-14*s} {x-14*s} {y-20*s} Q {x-4*s} {y-12*s} {x-2*s} {y} M {x-2*s} {y} Q {x} {y-20*s} {x+2*s} {y-28*s} Q {x+6*s} {y-16*s} {x+5*s} {y} M {x+4*s} {y} Q {x+10*s} {y-12*s} {x+16*s} {y-18*s} Q {x+12*s} {y-8*s} {x+10*s} {y} Z" fill="{c}"/>'
