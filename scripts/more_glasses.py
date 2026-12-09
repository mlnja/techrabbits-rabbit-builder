import math
OUT='#1f120c'; M='matrix(-1 0 0 1 1022 0)'
def G(x): return '<g id="glasses">'+x+'</g>'
def pair(one): return one+f'<g transform="{M}">{one}</g>'
def monocle():
    return G(f'<circle cx="592" cy="485" r="40" fill="#e8f4ff" fill-opacity="0.2" stroke="#c9a23a" stroke-width="7"/><circle cx="592" cy="485" r="40" fill="none" stroke="{OUT}" stroke-width="2"/>'
             f'<path d="M 568 466 A 30 30 0 0 1 590 456" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'
             f'<path d="M 626 506 C 640 560 610 600 650 640" fill="none" stroke="#c9a23a" stroke-width="3" stroke-dasharray="5 3"/>')
def ski():
    d='<defs><linearGradient id="skiL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb347"/><stop offset="0.5" stop-color="#ff3cac"/><stop offset="1" stop-color="#2b86c5"/></linearGradient></defs>'
    return G(d+f'<path d="M 330 478 L 360 470 M 692 478 L 662 470" stroke="#ff7a00" stroke-width="16" stroke-linecap="round"/>'
        f'<path d="M 360 470 C 360 440 450 436 511 444 C 572 436 662 440 662 470 C 666 510 640 530 600 528 C 560 528 540 506 511 506 C 482 506 462 528 422 528 C 382 530 356 510 360 470 Z" fill="#fff" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="M 374 472 C 376 452 450 450 511 456 C 572 450 646 452 648 472 C 650 500 630 514 600 514 C 566 514 546 494 511 494 C 476 494 456 514 422 514 C 392 514 372 500 374 472 Z" fill="url(#skiL)" fill-opacity="0.85"/>'
        '<path d="M 392 470 Q 430 458 470 462" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>')
def stars():
    def star(cx,cy,R,r):
        pts=' '.join(f'{cx+(R if i%2==0 else r)*math.sin(math.pi*i/5):.1f},{cy-(R if i%2==0 else r)*math.cos(math.pi*i/5):.1f}' for i in range(10))
        return f'<polygon points="{pts}" fill="#ffd400" fill-opacity="0.75" stroke="#e08a00" stroke-width="7" stroke-linejoin="round"/><polygon points="{pts}" fill="none" stroke="{OUT}" stroke-width="2.5" stroke-linejoin="round"/>'
    return G(f'<path d="M 476 480 Q 511 468 546 480" fill="none" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'+star(430,488,54,24)+star(592,488,54,24))
def shutter():
    o=f'<path d="M 356 452 L 666 452 L 660 520 Q 600 528 548 516 Q 530 494 511 494 Q 492 494 474 516 Q 422 528 362 520 Z" fill="#ff3cac" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    for y in range(462,516,10): o+=f'<path d="M 364 {y} L 658 {y}" stroke="{OUT}" stroke-width="5"/>'
    return G(o)
def vr():
    return G(f'<path d="M 340 470 L 300 474 M 682 470 L 722 474" stroke="#333" stroke-width="16" stroke-linecap="round"/>'
        f'<rect x="346" y="432" width="330" height="110" rx="34" fill="#f2f2f5" stroke="{OUT}" stroke-width="7"/>'
        f'<rect x="364" y="448" width="294" height="76" rx="22" fill="#20232a"/>'
        '<rect x="376" y="458" width="270" height="20" rx="10" fill="#7a5cff" opacity="0.6"/>'
        '<circle cx="390" cy="508" r="5" fill="#4af626"/><path d="M 600 466 L 630 466" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.5"/>')
def pirate():
    return G(f'<path d="M 340 400 L 700 528" stroke="{OUT}" stroke-width="6"/>'
        f'<path d="M 552 458 C 568 448 618 446 636 462 C 648 494 632 528 594 530 C 558 528 542 496 552 458 Z" fill="#1a1a1a" stroke="{OUT}" stroke-width="4"/>'
        '<path d="M 580 470 l 22 22 M 602 470 l -22 22" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.85"/>')
def swim():
    one=(f'<ellipse cx="430" cy="485" rx="44" ry="38" fill="#4fc3f7" fill-opacity="0.35" stroke="#00a8e8" stroke-width="10"/>'
         f'<ellipse cx="430" cy="485" rx="44" ry="38" fill="none" stroke="{OUT}" stroke-width="2.5"/>'
         '<path d="M 404 470 Q 412 458 426 456" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    return G(f'<path d="M 330 476 L 386 480 M 692 476 L 636 480" stroke="#00a8e8" stroke-width="8" stroke-linecap="round"/><path d="M 474 482 L 548 482" stroke="{OUT}" stroke-width="5"/>'+pair(one))
def cateye():
    one=(f'<path d="M 368 476 C 380 450 450 446 478 462 C 490 474 484 512 450 524 C 414 532 372 512 368 476 C 360 466 348 452 342 436 C 360 446 366 462 368 476 Z" fill="#7a1fa2" fill-opacity="0.35" stroke="#7a1fa2" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="362" cy="452" r="4" fill="#fff"/><circle cx="374" cy="462" r="3" fill="#fff"/>')
    return G(f'<path d="M 478 470 Q 511 460 544 470" fill="none" stroke="#7a1fa2" stroke-width="6" stroke-linecap="round"/>'+pair(one))
def laser():
    d='<defs><linearGradient id="lz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff1a1a"/><stop offset="1" stop-color="#ff1a1a" stop-opacity="0"/></linearGradient></defs>'
    one=(f'<path d="M 430 485 L -20 400 L -20 440 Z" fill="url(#lz)" opacity="0.85"/>'
         '<circle cx="430" cy="485" r="16" fill="#ff1a1a"/><circle cx="430" cy="485" r="28" fill="#ff1a1a" opacity="0.35"/><circle cx="430" cy="485" r="7" fill="#fff"/>')
    return G(d.replace('x1="0" y1="0" x2="1"','x1="1" y1="0" x2="0"')+pair(one))
def sleepmask():
    return G(f'<path d="M 330 470 L 360 468 M 692 470 L 662 468" stroke="#ff8fb1" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M 360 468 C 362 438 470 436 511 450 C 552 436 660 438 662 468 C 664 508 620 530 572 524 C 540 520 526 508 511 508 C 496 508 482 520 450 524 C 402 530 358 508 360 468 Z" fill="#ffb3c8" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        + ''.join(f'<path d="M {cx-24} 482 Q {cx} 500 {cx+24} 482" fill="none" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>'+''.join(f'<path d="M {cx+dx} {494+abs(dx)//6} l {dx//6} 8" stroke="{OUT}" stroke-width="3" stroke-linecap="round"/>' for dx in (-16,0,16)) for cx in (430,592))
        + '<text x="690" y="420" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="30" fill="#7a5cff">z</text><text x="716" y="390" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="40" fill="#7a5cff">Z</text>')
MORE_GL=[('monocle','Монокль',monocle()),('ski','Лыжная маска',ski()),('stars','Звёзды',stars()),('shutter','Жалюзи',shutter()),('vr','VR-шлем',vr()),
         ('pirate','Пират',pirate()),('swim','Для плавания',swim()),('cateye','Кошачьи',cateye()),('laser','Лазерные глаза',laser()),('sleep','Маска для сна',sleepmask())]
