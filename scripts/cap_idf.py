import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from caps_brands import capA, CX, CY
def idf_logo():
    # olive branch + sword simplified emblem + Hebrew abbreviation
    leaves=''.join(f'<ellipse cx="{CX-14+i*6}" cy="{CY+2-i*5}" rx="5" ry="2.6" fill="#f2e6b8" transform="rotate({-40-i*6} {CX-14+i*6} {CY+2-i*5})"/>' for i in range(4))
    leaves+=''.join(f'<ellipse cx="{CX-4+i*6}" cy="{CY+8-i*5}" rx="5" ry="2.6" fill="#f2e6b8" transform="rotate({30-i*6} {CX-4+i*6} {CY+8-i*5})"/>' for i in range(3))
    sword=(f'<path d="M {CX+2} {CY-24} L {CX+6} {CY-18} L {CX+5} {CY+4} L {CX-1} {CY+4} L {CX-2} {CY-18} Z" fill="#f2e6b8"/>'
           f'<rect x="{CX-8}" y="{CY+4}" width="18" height="3.5" rx="1.5" fill="#f2e6b8"/><rect x="{CX}" y="{CY+7}" width="4" height="8" fill="#f2e6b8"/>')
    txt=f'<text x="{CX+2}" y="{CY+30}" font-family="DejaVu Sans, Arial, sans-serif" font-weight="bold" font-size="15" fill="#f2e6b8" text-anchor="middle">צה״ל</text>'
    return f'<g transform="translate(0 -8)">{sword}{leaves}{txt}</g>'
def idf_cap(): return capA('#5b6b3a', idf_logo(), 'idf', '#47552c')
