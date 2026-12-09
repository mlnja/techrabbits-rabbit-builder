from paths import BASE_SVG, PREVIEW
import re, sys, math, cairosvg
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
OUT='#1f120c'; BO='#2b120b'
base=open(BASE_SVG).read()
BODY=re.search(r'<path id="body-shape" d="([^"]+)"',base).group(1)
SUN=re.search(r'<g id="glasses">.*?(?=\n?<g id="hands">)',base,re.S).group(0)
def set_glasses(s,g): return s.replace(SUN,g)
def add_outfit(s,inner):
    g=(f'<g id="outfit"><defs><clipPath id="bodyClip"><path d="{BODY}"/></clipPath></defs>'
       f'<g clip-path="url(#bodyClip)">{inner}</g><path d="{BODY}" fill="none" stroke="{BO}" stroke-width="5" stroke-linejoin="round"/></g>')
    return s.replace('<g id="cheeks">',g+'<g id="cheeks">',1)
def add_shoes(s,inner):
    return s.replace('<g id="body">','<g id="shoes">'+inner+'</g><g id="body">',1)
def add_top(s,inner):  # above body outline but under cheeks (e.g. scarf tail outside body)
    return s.replace('<g id="cheeks">','<g id="outfit-top">'+inner+'</g><g id="cheeks">',1)
M='matrix(-1 0 0 1 1022 0)'
# ---------- glasses ----------
LX,RX,EY=430,592,485
def avi():
    d=f'<defs><linearGradient id="aviL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a1a" stop-opacity="0.85"/><stop offset="1" stop-color="#c8833a" stop-opacity="0.55"/></linearGradient></defs>'
    lens=f'M 372 452 C 400 444 450 444 478 452 C 486 456 486 470 482 488 C 476 516 456 534 430 534 C 400 534 378 516 372 492 C 368 474 366 458 372 452 Z'
    o=d+f'<path d="M 478 458 Q 511 446 544 458 M 478 450 Q 511 438 544 450" fill="none" stroke="#c9a23a" stroke-width="5" stroke-linecap="round"/>'
    for t in ('',f' transform="{M}"'):
        o+=f'<g{t}><path d="{lens}" fill="url(#aviL)" stroke="#c9a23a" stroke-width="6" stroke-linejoin="round"/><path d="{lens}" fill="none" stroke="{OUT}" stroke-width="2"/><path d="M 384 470 L 404 458" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.6"/></g>'
    return '<g id="glasses">'+o+'</g>'
def hearts():
    h='M 430 530 C 400 512 370 492 372 466 C 374 446 398 438 414 450 C 422 456 428 462 430 466 C 432 462 438 456 446 450 C 462 438 486 446 488 466 C 490 492 460 512 430 530 Z'
    o=f'<path d="M 486 470 Q 511 460 536 470" fill="none" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
    for t in ('',f' transform="{M}"'):
        o+=f'<g{t}><path d="{h}" fill="#ff4fa0" fill-opacity="0.6" stroke="#d81b75" stroke-width="7" stroke-linejoin="round"/><path d="{h}" fill="none" stroke="{OUT}" stroke-width="2.5"/><path d="M 388 466 Q 392 454 404 454" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/></g>'
    return '<g id="glasses">'+o+'</g>'
def visor():
    d=('<defs><linearGradient id="visG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00f0ff"/><stop offset="0.5" stop-color="#7a5cff"/><stop offset="1" stop-color="#ff3cac"/></linearGradient></defs>')
    p='M 352 470 C 380 452 460 448 511 450 C 562 448 642 452 670 470 C 676 486 670 504 660 510 C 610 520 560 514 511 506 C 462 514 412 520 362 510 C 352 504 346 486 352 470 Z'
    return ('<g id="glasses">'+d+f'<path d="{p}" fill="url(#visG)" fill-opacity="0.85" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M 372 474 C 420 462 470 460 500 462" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
            '<path d="M 380 492 L 640 492" stroke="#fff" stroke-width="1.5" opacity="0.35" stroke-dasharray="6 6"/></g>')
def threed():
    o=f'<path d="M 360 452 L 662 452 L 662 520 L 548 520 Q 532 494 511 494 Q 490 494 474 520 L 360 520 Z" fill="#fafafa" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+='<rect x="378" y="465" width="98" height="44" rx="8" fill="#ff2d2d" fill-opacity="0.65"/><rect x="546" y="465" width="98" height="44" rx="8" fill="#2d8bff" fill-opacity="0.65"/>'
    o+=f'<rect x="378" y="465" width="98" height="44" rx="8" fill="none" stroke="{OUT}" stroke-width="3"/><rect x="546" y="465" width="98" height="44" rx="8" fill="none" stroke="{OUT}" stroke-width="3"/>'
    return '<g id="glasses">'+o+'</g>'
GL=[('авиаторы',avi()),('сердечки',hearts()),('кибер-визор',visor()),('3D-очки',threed())]
# ---------- outfit ----------
def sneakers():
    one=(f'<path d="M 350 924 C 346 888 378 864 418 864 C 458 864 484 884 484 910 L 484 924 C 484 936 472 944 450 944 L 378 944 C 358 944 350 936 350 924 Z" fill="#ffffff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path d="M 351 922 L 483 922 L 483 926 C 483 936 472 944 450 944 L 378 944 C 358 944 351 936 351 926 Z" fill="#ff3b3b" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
         f'<path d="M 366 900 C 392 878 440 878 470 904" fill="none" stroke="#2d6bff" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M 400 870 L 410 886 M 418 868 L 424 884 M 436 870 L 438 886" stroke="#cfd6df" stroke-width="4" stroke-linecap="round"/>'
         '<path d="M 362 906 Q 366 886 384 876" fill="none" stroke="#fff" stroke-width="0"/>')
    return one+f'<g transform="{M}">{one}</g>'
def shorts():
    return (f'<path d="M 200 770 Q 511 738 840 770 L 840 1000 L 200 1000 Z" fill="#3b6fb6"/>'
            f'<path d="M 200 770 Q 511 738 840 770" fill="none" stroke="{OUT}" stroke-width="5"/>'
            f'<path d="M 200 792 Q 511 760 840 792" fill="none" stroke="#2a5291" stroke-width="3"/>'
            f'<path d="M 511 760 L 511 830" stroke="#264a82" stroke-width="3"/>'
            f'<path d="M 511 830 Q 508 870 500 930 M 511 830 Q 514 870 522 930" fill="none" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M 300 780 Q 330 800 322 830 M 722 780 Q 692 800 700 830" fill="none" stroke="#9fc0ec" stroke-width="3" stroke-dasharray="6 5" stroke-linecap="round"/>'
            '<rect x="490" y="776" width="10" height="20" rx="3" fill="#c9a23a"/>')
def towel():
    o='<path d="M 200 760 Q 511 728 840 760 L 840 1000 L 200 1000 Z" fill="#fff6ea"/>'
    for y,c in [(790,'#ff7a59'),(812,'#33b5a5'),(834,'#ff7a59')]:
        o+=f'<path d="M 200 {y} Q 511 {y-32} 840 {y}" fill="none" stroke="{c}" stroke-width="9"/>'
    o+=f'<path d="M 200 760 Q 511 728 840 760" fill="none" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<path d="M 590 752 Q 610 800 596 900 L 640 900 Q 650 800 628 748 Z" fill="#fff6ea" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+='<path d="M 604 790 L 636 788 M 604 812 L 638 810" stroke="#33b5a5" stroke-width="6"/>'
    return o
def scarf():
    return (f'<path d="M 200 592 Q 511 640 840 592 L 840 648 Q 511 700 200 648 Z" fill="#d8323c" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
            + ''.join(f'<path d="M {x} {620+((x-511)/330)**2*(-28)+5} l 0 40" stroke="#f6f0e6" stroke-width="8" opacity="0.0"/>' for x in ())
            + '<path d="M 200 614 Q 511 662 840 614" fill="none" stroke="#f6f0e6" stroke-width="7" opacity="0.9"/>'
            + '<path d="M 200 632 Q 511 680 840 632" fill="none" stroke="#f6f0e6" stroke-width="7" opacity="0.9"/>')
def scarf_tail():
    return (f'<path d="M 640 640 Q 660 700 652 790 L 700 784 Q 704 700 684 632 Z" fill="#d8323c" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M 660 690 L 694 686 M 662 714 L 697 710" stroke="#f6f0e6" stroke-width="7"/>'
            f'<path d="M 654 790 l -2 14 M 666 789 l -1 14 M 678 787 l 0 14 M 690 786 l 1 14" stroke="#d8323c" stroke-width="5" stroke-linecap="round"/>')
def backpack():
    o=''
    for t in ('',f' transform="{M}"'):
        o+=(f'<g{t}><path d="M 250 560 C 300 590 352 640 368 720 L 404 712 C 388 628 330 566 262 524 Z" fill="#2f2f38" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="318" y="616" width="40" height="26" rx="5" fill="#ffb300" stroke="{OUT}" stroke-width="4" transform="rotate(38 338 629)"/>'
            f'<path d="M 268 548 C 316 580 360 626 380 690" fill="none" stroke="#5b5b66" stroke-width="3" stroke-dasharray="7 5"/></g>')
    return o
def backpack_back():  # body of the bag peeking out from behind
    one=f'<path d="M 262 520 C 226 540 214 640 236 720 L 270 730 Z" fill="#ffb300" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    return one+f'<g transform="{M}">{one}</g>'
def build_outfit(s,kind):
    if kind=='sneakers': return add_top(s,sneakers())
    if kind=='shorts': return add_outfit(s,shorts())
    if kind=='towel': return add_outfit(s,towel())
    if kind=='scarf': return add_top(add_outfit(s,scarf()),scarf_tail())
    if kind=='backpack': return add_outfit(s.replace('<g id="body">','<g id="backpack-back">'+backpack_back()+'</g><g id="body">',1),backpack())
OF=[('кроссовки','sneakers'),('шорты','shorts'),('полотенце','towel'),('шарф','scarf'),('рюкзак','backpack')]
def tile(fn,T,TH,crop=(88,28,424,476)):
    cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',output_width=512,output_height=512)
    t=Image.open(fn[:-4]+'.png').convert('RGBA').crop(crop).resize((T-20,TH-20),Image.LANCZOS)
    bg=Image.new('RGBA',t.size,'white');bg.alpha_composite(t);return bg.convert('RGB')
def sheet(items,path):
    T,TH=280,350;font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    img=Image.new('RGB',(len(items)*T,TH+40),'white');d=ImageDraw.Draw(img)
    for i,(n,fn) in enumerate(items):
        d.text((i*T+T//2,10),n,fill='black',font=font,anchor='mt');img.paste(tile(fn,T,TH),(i*T+10,40))
    img.save(path)
if __name__=='__main__':
    O=PREVIEW+'/outfit/'
    g=[]
    for i,(n,gl) in enumerate(GL):
        fn=O+f'glasses-{i}.svg';open(fn,'w').write(set_glasses(base,gl));g.append((n,fn))
    sheet(g,O+'glasses.png')
    o=[]
    for n,k in OF:
        fn=O+f'outfit-{k}.svg';open(fn,'w').write(build_outfit(base,k));o.append((n,fn))
    sheet(o,O+'outfits.png')
