from paths import BASE_SVG, PREVIEW
import sys, cairosvg
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from outfit import base, add_top, sheet, M, OUT
def pair(one): return one+f'<g transform="{M}">{one}</g>'
def geta():
    return pair(f'<rect x="352" y="912" width="132" height="16" rx="4" fill="#c99a5e" stroke="{OUT}" stroke-width="5"/>'
        f'<rect x="364" y="926" width="22" height="22" fill="#a8783e" stroke="{OUT}" stroke-width="4"/><rect x="450" y="926" width="22" height="22" fill="#a8783e" stroke="{OUT}" stroke-width="4"/>'
        '<path d="M 366 916 Q 368 870 418 868 Q 468 870 470 916" fill="none" stroke="#1f120c" stroke-width="15" stroke-linecap="round"/>'
        '<path d="M 366 916 Q 368 870 418 868 Q 468 870 470 916" fill="none" stroke="#d8323c" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M 418 868 L 418 900" stroke="#1f120c" stroke-width="13" stroke-linecap="round"/><path d="M 418 868 L 418 900" stroke="#d8323c" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M 384 880 Q 400 870 412 870" fill="none" stroke="#ff9aa2" stroke-width="2.5" stroke-linecap="round"/>')
def uggs():
    return pair(f'<path d="M 362 780 L 470 780 L 476 900 C 486 910 488 924 482 936 C 476 946 460 948 440 948 L 386 948 C 362 948 350 940 352 924 C 354 910 360 904 360 890 Z" fill="#c8915a" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        '<path d="M 356 780 C 352 760 370 752 384 760 C 394 748 414 750 420 760 C 430 748 452 750 458 762 C 472 752 486 764 478 782 C 470 796 368 796 356 780 Z" fill="#f4e6cf" stroke="#1f120c" stroke-width="5" stroke-linejoin="round"/>'
        '<path d="M 370 812 Q 376 870 372 910 M 452 812 Q 460 860 462 900" fill="none" stroke="#a8743f" stroke-width="3" stroke-dasharray="6 5"/>'
        '<path d="M 354 930 Q 420 940 484 928" fill="none" stroke="#8a5a2c" stroke-width="4"/>')
def crocs():
    holes=''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#2e8b3a"/>' for x,y in [(384,890),(402,882),(420,880),(438,882),(456,890),(392,906),(412,900),(432,900),(450,906)])
    return pair(f'<path d="M 350 926 C 346 884 380 862 418 862 C 456 862 486 884 484 922 C 484 940 470 946 450 946 L 380 946 C 360 946 350 940 350 926 Z" fill="#5fd35f" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        +holes+f'<path d="M 352 928 Q 418 936 484 926" fill="none" stroke="#2e8b3a" stroke-width="4"/>'
        f'<circle cx="374" cy="918" r="9" fill="#ffd54f" stroke="{OUT}" stroke-width="3"/><path d="M 370 916 l 2 2 M 377 916 l 2 2 M 370 922 Q 374 925 378 922" stroke="{OUT}" stroke-width="2" fill="none" stroke-linecap="round"/>'
        f'<path d="M 360 896 C 340 900 340 924 354 926" fill="none" stroke="#5fd35f" stroke-width="9" stroke-linecap="round"/><path d="M 360 896 C 340 900 340 924 354 926" fill="none" stroke="{OUT}" stroke-width="2.5"/>')
def socks_sandals():
    stripes=''.join(f'<path d="M 364 {y} L 472 {y}" stroke="{c}" stroke-width="7"/>' for y,c in [(822,'#d8323c'),(836,'#2d6bff')])
    return pair(f'<path d="M 364 800 L 472 800 L 474 900 C 482 910 486 924 482 934 C 476 944 460 944 440 944 L 386 944 C 362 944 352 936 352 922 C 352 906 362 898 362 886 Z" fill="#ffffff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        +stripes+f'<path d="M 364 800 L 472 800" stroke="{OUT}" stroke-width="5"/>'
        f'<rect x="346" y="930" width="144" height="16" rx="7" fill="#6b4a2e" stroke="{OUT}" stroke-width="4"/>'
        f'<path d="M 356 906 L 482 906 M 358 922 L 484 922" stroke="#6b4a2e" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M 400 900 L 400 912 M 440 900 L 440 912" stroke="#c9a23a" stroke-width="4"/>')
def clown():
    return pair(f'<path d="M 300 930 C 270 912 270 880 300 870 C 330 858 380 870 410 866 C 450 860 486 876 486 912 C 486 936 470 948 440 948 L 330 948 C 312 948 304 940 300 930 Z" fill="#e53935" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M 296 934 Q 390 950 486 930" fill="none" stroke="#ffd54f" stroke-width="8"/>'
        f'<path d="M 300 884 Q 304 874 318 872" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.6"/>'
        f'<circle cx="420" cy="872" r="10" fill="#2d6bff" stroke="{OUT}" stroke-width="3"/><path d="M 410 872 Q 396 860 392 874 Q 396 884 410 872 M 430 872 Q 444 860 448 874 Q 444 884 430 872" fill="#2d6bff" stroke="{OUT}" stroke-width="3"/>')
SH=[('гэта',geta()),('угги',uggs()),('кроксы',crocs()),('носки + сандалии',socks_sandals()),('клоунские',clown())]
if __name__=='__main__':
    items=[]
    for i,(n,g) in enumerate(SH):
        fn=fPREVIEW+'/outfit/shoes-{i}.svg'; open(fn,'w').write(add_top(base,f'<g id="shoes">{g}</g>')); items.append((n,fn))
    sheet(items,PREVIEW+'/outfit/shoes.png')
