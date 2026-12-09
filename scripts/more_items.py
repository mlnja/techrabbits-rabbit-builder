import math
OUT='#1f120c'
def I(i,x): return f'<g id="item-{i}">{x}</g>'
def laptop():
    o=f'<rect x="388" y="578" width="246" height="156" rx="12" fill="#c9ced6" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<rect x="388" y="722" width="246" height="12" rx="5" fill="#9aa1ab" stroke="{OUT}" stroke-width="4"/>'
    o+='<path d="M 402 594 L 470 594" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>'
    # rabbit logo on the lid
    o+='<ellipse cx="499" cy="628" rx="6" ry="16" fill="#8a929d" transform="rotate(-12 499 628)"/><ellipse cx="523" cy="628" rx="6" ry="16" fill="#8a929d" transform="rotate(12 523 628)"/><circle cx="511" cy="654" r="16" fill="#8a929d"/>'
    o+='<path d="M 560 700 l 30 0" stroke="#fff" stroke-width="0"/>'
    return I('laptop',o)
def duck():
    o=f'<path d="M 450 690 C 440 640 470 620 500 630 C 520 636 560 630 580 610 C 586 640 586 700 560 716 C 530 730 470 730 450 690 Z" fill="#ffd54f" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<circle cx="490" cy="596" r="40" fill="#ffd54f" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<path d="M 452 604 C 432 600 420 610 424 618 C 436 624 452 620 458 614 Z" fill="#ff8f00" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<circle cx="480" cy="586" r="6" fill="{OUT}"/><circle cx="478" cy="584" r="2" fill="#fff"/><path d="M 500 570 Q 512 566 520 576" fill="none" stroke="#fff3b0" stroke-width="5" stroke-linecap="round"/>'
    return I('duck',o)
def falafel():
    o=f'<path d="M 440 640 C 430 590 470 560 511 560 C 552 560 592 590 582 640 L 560 740 L 462 740 Z" fill="#f1d39a" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 446 620 C 470 600 552 600 576 620" fill="none" stroke="#d9b06a" stroke-width="4"/>'
    for x,y in [(476,590),(506,578),(536,592),(492,612),(522,608)]: o+=f'<circle cx="{x}" cy="{y}" r="15" fill="#8a5a22" stroke="{OUT}" stroke-width="3"/><circle cx="{x-4}" cy="{y-4}" r="4" fill="#b27c38"/>'
    o+='<path d="M 462 574 q 10 -16 20 -4 q 8 -14 18 0 M 530 572 q 10 -14 20 0" fill="none" stroke="#4caf50" stroke-width="6" stroke-linecap="round"/>'
    o+='<circle cx="552" cy="578" r="8" fill="#e53935"/><path d="M 450 596 q 30 10 60 2 q 30 -8 62 4" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round"/>'
    return I('falafel',o)
def beer():
    o=f'<path d="M 572 600 C 620 600 620 680 572 680" fill="none" stroke="{OUT}" stroke-width="14"/><path d="M 572 600 C 620 600 620 680 572 680" fill="none" stroke="#e8f1f8" stroke-width="7"/>'
    o+=f'<path d="M 458 590 L 576 590 L 570 740 L 464 740 Z" fill="#ffb300" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 452 596 C 446 570 470 560 486 568 C 494 550 526 550 534 566 C 550 556 584 566 580 596 Z" fill="#fff" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff3b0"/>' for x,y in [(486,640),(520,620),(540,660),(500,690)])+'<path d="M 474 610 L 478 730" stroke="#fff" stroke-width="6" opacity="0.35" stroke-linecap="round"/>'
    return I('beer',o)
def gamepad():
    o=f'<path d="M 430 600 C 400 600 386 660 400 690 C 412 712 440 708 456 686 L 566 686 C 582 708 610 712 622 690 C 636 660 622 600 592 600 Z" fill="#3a3d48" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+='<path d="M 440 628 L 440 660 M 424 644 L 456 644" stroke="#cfd6df" stroke-width="9" stroke-linecap="round"/>'
    for x,y,c in [(582,630,'#4af626'),(600,646,'#ff3f87'),(564,646,'#00b0ff'),(582,662,'#ffd54f')]: o+=f'<circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="{OUT}" stroke-width="2"/>'
    o+='<rect x="496" y="624" width="12" height="6" rx="3" fill="#9aa3ad"/><rect x="516" y="624" width="12" height="6" rx="3" fill="#9aa3ad"/>'
    return I('gamepad','<g transform="translate(0 -12)">'+o+'</g>')
def flag():
    o=f'<rect x="505" y="540" width="9" height="230" fill="#a0703f" stroke="{OUT}" stroke-width="3"/>'
    o+=f'<path d="M 514 544 C 560 534 600 556 660 544 L 660 640 C 600 652 560 630 514 640 Z" fill="#fff" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    o+='<path d="M 514 556 C 560 546 600 568 660 556 L 660 566 C 600 578 560 556 514 566 Z M 514 618 C 560 608 600 630 660 618 L 660 628 C 600 640 560 618 514 628 Z" fill="#0038b8"/>'
    cx,cy,r=587,592,16
    tri=lambda a: ' '.join(f'{cx+r*math.sin(math.radians(a+i*120)):.1f},{cy-r*math.cos(math.radians(a+i*120)):.1f}' for i in range(3))
    o+=f'<polygon points="{tri(0)}" fill="none" stroke="#0038b8" stroke-width="3.5"/><polygon points="{tri(180)}" fill="none" stroke="#0038b8" stroke-width="3.5"/>'
    return I('flag','<g transform="rotate(-22 511 690)">'+o+'</g>')
def mic():
    o=f'<rect x="498" y="620" width="26" height="130" rx="10" fill="#2b2b33" stroke="{OUT}" stroke-width="4"/>'
    o+=f'<circle cx="511" cy="592" r="38" fill="#b0b6c0" stroke="{OUT}" stroke-width="5"/>'
    for i in range(-30,31,10): o+=f'<path d="M {511+i} 558 L {511+i} 626" stroke="#7d8591" stroke-width="2"/><path d="M 477 {592+i} L 545 {592+i}" stroke="#7d8591" stroke-width="2"/>'
    o+=f'<circle cx="511" cy="592" r="38" fill="none" stroke="{OUT}" stroke-width="5"/><rect x="494" y="624" width="34" height="12" rx="4" fill="#ff3f87" stroke="{OUT}" stroke-width="3"/><path d="M 488 572 Q 494 562 506 560" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>'
    return I('mic','<g transform="rotate(28 511 690)">'+o+'</g>')
def pizza():
    o=f'<path d="M 440 570 Q 511 540 582 570 L 518 760 Q 511 770 504 760 Z" fill="#ffcc5c" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 436 566 Q 511 532 586 566 L 582 582 Q 511 552 440 582 Z" fill="#d9822b" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    for x,y in [(490,610),(532,616),(510,660),(498,700),(520,720)]: o+=f'<circle cx="{x}" cy="{y}" r="11" fill="#d84315" stroke="{OUT}" stroke-width="2.5"/>'
    o+='<path d="M 470 640 q 6 20 -2 34 M 548 650 q -4 16 2 26" fill="none" stroke="#ffcc5c" stroke-width="8" stroke-linecap="round"/>'
    return I('pizza',o)
def bitcoin():
    o=f'<circle cx="511" cy="620" r="66" fill="#f7931a" stroke="{OUT}" stroke-width="6"/><circle cx="511" cy="620" r="54" fill="none" stroke="#ffb74d" stroke-width="4"/>'
    B=('M 490 582 L 530 582 C 548 582 557 592 557 604 C 557 612 552 618 544 621 C 556 624 564 632 564 644 C 564 658 552 668 532 668 L 490 668 Z '
       'M 506 596 L 528 596 C 537 596 541 600 541 606 C 541 612 537 616 528 616 L 506 616 Z '
       'M 506 629 L 532 629 C 542 629 547 634 547 641 C 547 649 541 654 532 654 L 506 654 Z')
    o+=f'<g transform="rotate(12 511 625) translate(-16 0)"><path d="{B}" fill="#fff" fill-rule="evenodd"/><path d="M 502 570 L 502 584 M 520 570 L 520 584 M 502 666 L 502 680 M 520 666 L 520 680" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>'
    o+='<path d="M 462 586 Q 474 566 496 560" fill="none" stroke="#ffe0b2" stroke-width="6" stroke-linecap="round"/>'
    return I('bitcoin',o)
def bugjar():
    o=f'<rect x="450" y="580" width="122" height="160" rx="22" fill="#d6f0ff" fill-opacity="0.55" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<rect x="458" y="560" width="106" height="26" rx="6" fill="#e53935" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<g transform="translate(511 650) rotate(-15)"><ellipse cx="0" cy="8" rx="22" ry="28" fill="#2e7d32" stroke="{OUT}" stroke-width="3"/><circle cx="0" cy="-24" r="13" fill="#1b5e20" stroke="{OUT}" stroke-width="3"/><path d="M 0 -20 L 0 36" stroke="{OUT}" stroke-width="2"/>'
    o+=''.join(f'<path d="M {s*20} {y} l {s*16} {d}" stroke="{OUT}" stroke-width="3" stroke-linecap="round"/>' for s in (-1,1) for y,d in [(-4,-10),(10,0),(24,10)])
    o+=f'<path d="M -6 -34 l -8 -14 M 6 -34 l 8 -14" stroke="{OUT}" stroke-width="2.5"/><circle cx="-5" cy="-26" r="3" fill="#fff"/><circle cx="5" cy="-26" r="3" fill="#fff"/></g>'
    o+='<path d="M 466 600 L 466 720" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.6"/><text x="511" y="732" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="14" fill="#1f120c" text-anchor="middle">BUG</text>'
    return I('bugjar',o)
MORE_IT=[('laptop','Ноутбук',laptop()),('duck','Резиновая уточка',duck()),('falafel','Фалафель',falafel()),('beer','Пиво',beer()),('gamepad','Геймпад',gamepad()),
         ('flag','Флаг Израиля',flag()),('mic','Микрофон',mic()),('pizza','Пицца',pizza()),('bitcoin','Биткоин',bitcoin()),('bugjar','Баг в банке',bugjar())]
