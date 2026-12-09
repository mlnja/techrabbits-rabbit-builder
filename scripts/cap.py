from paths import BASE_SVG, PREVIEW
import re, cairosvg, sys
from PIL import Image
OUT='#1f120c'
def cap(c1,c2,c3,name='cap'):
    return (f'<g id="headwear"><g id="hat-{name}">'
     f'<defs><radialGradient id="capG" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
     # crown
     f'<path d="M 438 352 C 436 304 466 270 511 270 C 556 270 586 304 584 352 Q 511 338 438 352 Z" fill="url(#capG)" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
     # panel seams
     f'<path d="M 511 272 C 492 288 480 312 477 345 M 511 272 C 530 288 542 312 545 345" fill="none" stroke="{c3}" stroke-width="3" stroke-linecap="round"/>'
     # glare
     '<path d="M 456 318 C 460 300 472 288 486 283" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.45"/>'
     # visor
     f'<path d="M 428 350 Q 511 334 594 350 C 604 356 602 370 590 373 Q 511 394 432 373 C 420 370 418 356 428 350 Z" fill="{c3}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
     f'<path d="M 440 358 Q 511 346 582 358" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.25"/>'
     # button
     f'<circle cx="511" cy="270" r="7" fill="{c2}" stroke="{OUT}" stroke-width="4"/>'
     '</g></g>')
CAPS={'red':cap('#ff5a4f','#d32f2f','#9e1c1c','red'),'blue':cap('#5aa9ff','#1e6fd9','#124a96','blue')}
def add(svg,hw):
    svg=re.sub(r'<g id="headwear">.*?</g></g></g>','',svg,flags=re.S)
    return svg.replace('<g id="hands">',hw+'<g id="hands">',1)
if __name__=='__main__':
    base=open(BASE_SVG).read()
    for k,v in CAPS.items():
        fn=fPREVIEW+'/cap/rabbit-cap-{k}.svg'; open(fn,'w').write(add(base,v))
        cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',output_width=1024,output_height=1024)
