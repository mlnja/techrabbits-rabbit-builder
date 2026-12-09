OUT='#1f120c'; M='matrix(-1 0 0 1 1022 0)'
def S(one): return '<g id="shoes">'+one+f'<g transform="{M}">{one}</g></g>'
FOOT=f'<path d="M 362 902 C 358 878 386 866 416 866 C 448 866 470 880 470 902 C 470 920 454 930 416 930 C 380 930 364 920 362 902 Z" fill="#763520" stroke="#2b120b" stroke-width="5"/>'
def flipflops():
    return S(f'<path d="M 350 930 C 346 904 380 896 418 896 C 458 896 488 904 486 930 C 484 944 460 948 418 948 C 376 948 352 944 350 930 Z" fill="#00bcd4" stroke="{OUT}" stroke-width="5"/>'
             +FOOT+'<path d="M 384 912 Q 418 880 452 912" fill="none" stroke="#1f120c" stroke-width="11" stroke-linecap="round"/><path d="M 384 912 Q 418 880 452 912" fill="none" stroke="#ffd54f" stroke-width="6" stroke-linecap="round"/><circle cx="418" cy="894" r="5" fill="#ffd54f" stroke="#1f120c" stroke-width="2"/>')
def slippers():
    o=f'<path d="M 344 926 C 336 880 380 860 418 860 C 458 860 494 880 490 924 C 488 944 462 950 418 950 C 372 950 346 944 344 926 Z" fill="#ffb3c8" stroke="{OUT}" stroke-width="5"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ffc8d8"/>' for x,y in [(370,880),(394,866),(420,862),(446,866),(470,880),(482,900),(356,900)])
    o+=f'<circle cx="400" cy="896" r="5" fill="{OUT}"/><circle cx="436" cy="896" r="5" fill="{OUT}"/><ellipse cx="418" cy="910" rx="7" ry="5" fill="#ff5f8f"/>'
    o+=f'<path d="M 400 870 C 392 840 396 826 404 828 C 410 834 410 852 408 870 Z M 436 870 C 444 840 440 826 432 828 C 426 834 426 852 428 870 Z" fill="#ffb3c8" stroke="{OUT}" stroke-width="3.5" stroke-linejoin="round"/>'
    return S(o)
def rollers():
    o=f'<path d="M 350 912 C 346 878 380 860 418 860 C 458 860 486 878 486 906 L 486 918 L 350 918 Z" fill="#7a5cff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<rect x="346" y="914" width="144" height="12" rx="5" fill="#2b2b33" stroke="{OUT}" stroke-width="3"/>'
    o+=''.join(f'<circle cx="{x}" cy="940" r="13" fill="#ffeb3b" stroke="{OUT}" stroke-width="4"/><circle cx="{x}" cy="940" r="4" fill="#9aa3ad"/>' for x in (366,404,436,470))
    o+='<path d="M 380 884 L 454 884 M 384 898 L 456 898" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
    return S(o)
def dress():
    o=f'<path d="M 350 926 C 346 892 380 870 420 868 C 462 866 490 888 488 920 C 488 940 466 948 430 948 L 380 948 C 360 948 352 940 350 926 Z" fill="#3e2114" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<path d="M 352 930 Q 420 942 488 928 L 488 936 Q 420 950 352 938 Z" fill="#1a0e08"/>'
    o+='<path d="M 372 888 Q 392 874 414 872" fill="none" stroke="#a0623a" stroke-width="5" stroke-linecap="round"/><path d="M 404 884 L 436 884 M 402 894 L 438 894" stroke="#1a0e08" stroke-width="3"/>'
    return S(o)
def sandals():
    return S(f'<path d="M 350 930 C 346 904 380 896 418 896 C 458 896 488 904 486 930 C 484 944 460 948 418 948 C 376 948 352 944 350 930 Z" fill="#8d6e4a" stroke="{OUT}" stroke-width="5"/>'
             +FOOT+f'<rect x="364" y="884" width="104" height="14" rx="6" fill="#4e342e" stroke="{OUT}" stroke-width="3"/><rect x="372" y="908" width="90" height="14" rx="6" fill="#4e342e" stroke="{OUT}" stroke-width="3"/>'
             f'<rect x="440" y="882" width="14" height="18" rx="3" fill="#c9a23a" stroke="{OUT}" stroke-width="2"/>')
def clogs():
    o=f'<path d="M 348 932 C 342 890 376 862 418 862 C 462 862 494 892 488 932 C 486 946 462 950 418 950 C 374 950 350 946 348 932 Z" fill="#f2c14e" stroke="{OUT}" stroke-width="5"/>'
    o+='<path d="M 372 880 Q 418 868 464 880" fill="none" stroke="#e53935" stroke-width="5"/><circle cx="400" cy="900" r="6" fill="#e53935"/><circle cx="436" cy="900" r="6" fill="#1e88e5"/><circle cx="418" cy="912" r="6" fill="#43a047"/>'
    o+='<path d="M 366 890 Q 372 874 388 868" fill="none" stroke="#fff3c4" stroke-width="5" stroke-linecap="round"/>'
    return S(o)
def iceskates():
    o=f'<path d="M 350 906 C 346 874 380 858 418 858 C 458 858 486 876 486 900 L 486 914 L 350 914 Z" fill="#ffffff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<rect x="346" y="912" width="144" height="10" rx="4" fill="#9aa3ad" stroke="{OUT}" stroke-width="3"/><path d="M 360 922 L 360 934 M 470 922 L 470 934" stroke="{OUT}" stroke-width="4"/>'
    o+=f'<path d="M 340 936 L 486 936 Q 500 936 498 926" fill="none" stroke="#cfd6df" stroke-width="7" stroke-linecap="round"/><path d="M 340 936 L 486 936 Q 500 936 498 926" fill="none" stroke="{OUT}" stroke-width="2"/>'
    o+='<path d="M 392 876 L 444 876 M 396 890 L 442 890" stroke="#e53935" stroke-width="3" stroke-linecap="round"/>'
    return S(o)
def cleats():
    o=f'<path d="M 350 918 C 346 884 380 864 418 864 C 458 864 486 882 486 910 L 486 922 L 350 922 Z" fill="#111" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 366 892 C 392 880 444 880 472 900" fill="none" stroke="#4af626" stroke-width="8" stroke-linecap="round"/>'
    o+=f'<rect x="346" y="918" width="144" height="10" rx="4" fill="#4af626" stroke="{OUT}" stroke-width="3"/>'+''.join(f'<rect x="{x}" y="928" width="10" height="12" rx="2" fill="#ddd" stroke="{OUT}" stroke-width="2"/>' for x in (358,388,420,452,474))
    return S(o)
def socks():
    o=f'<path d="M 352 924 C 348 888 378 866 418 866 C 458 866 486 888 484 922 C 482 942 458 948 418 948 C 376 948 354 942 352 924 Z" fill="#ffffff" stroke="{OUT}" stroke-width="5"/>'
    o+=''.join(f'<path d="M {x} 868 L {x-12} 946" stroke="{c}" stroke-width="10"/>' for x,c in [(384,'#ff3f87'),(410,'#ffd54f'),(436,'#00bcd4'),(462,'#7a5cff')])
    o+=f'<path d="M 352 924 C 348 888 378 866 418 866 C 458 866 486 888 484 922 C 482 942 458 948 418 948 C 376 948 354 942 352 924 Z" fill="none" stroke="{OUT}" stroke-width="5"/>'
    return S(o)
def goldkicks():
    o='<defs><linearGradient id="gk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2a8"/><stop offset="0.5" stop-color="#ffc83d"/><stop offset="1" stop-color="#b37b00"/></linearGradient></defs>'
    o+=f'<path d="M 350 924 C 346 888 378 864 418 864 C 458 864 484 884 484 910 L 484 924 C 484 936 472 944 450 944 L 378 944 C 358 944 350 936 350 924 Z" fill="url(#gk)" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 351 922 L 483 922 L 483 926 C 483 936 472 944 450 944 L 378 944 C 358 944 351 936 351 926 Z" fill="#fff" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+='<path d="M 400 870 L 410 886 M 418 868 L 424 884 M 436 870 L 438 886" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M 372 896 l 4 -8 l 4 8 l -4 8 Z M 462 900 l 3 -6 l 3 6 l -3 6 Z" fill="#fff"/>'
    return S(o)
MORE_SH=[('flipflops','Шлёпки',flipflops()),('slippers','Тапки-зайцы',slippers()),('rollers','Ролики',rollers()),('dress','Туфли',dress()),('sandals','Сандалии',sandals()),
         ('clogs','Сабо',clogs()),('iceskates','Коньки',iceskates()),('cleats','Бутсы',cleats()),('socks','Носки',socks()),('goldkicks','Золотые кеды',goldkicks())]
