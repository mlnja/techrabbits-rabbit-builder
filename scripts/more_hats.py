import math
OUT='#1f120c'
def H(i,x): return f'<g id="headwear"><g id="hat-{i}">{x}</g></g>'
def crown():
    p='M 440 350 L 432 270 L 470 304 L 490 250 L 511 296 L 532 250 L 552 304 L 590 270 L 582 350 Z'
    o=f'<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2a8"/><stop offset="0.5" stop-color="#ffc83d"/><stop offset="1" stop-color="#c98a00"/></linearGradient></defs>'
    o+=f'<path d="{p}" fill="url(#gold)" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/><rect x="440" y="326" width="142" height="24" fill="#e0a800" stroke="{OUT}" stroke-width="4"/>'
    for x,c in [(466,'#e53935'),(511,'#1e88e5'),(556,'#43a047')]: o+=f'<ellipse cx="{x}" cy="338" rx="9" ry="7" fill="{c}" stroke="{OUT}" stroke-width="2.5"/>'
    for x,y in [(432,270),(490,250),(532,250),(590,270)]: o+=f'<circle cx="{x}" cy="{y}" r="7" fill="#fff6c8" stroke="{OUT}" stroke-width="3"/>'
    return H('crown',o)
def kippah():
    o=f'<path d="M 462 336 C 466 306 490 296 511 296 C 532 296 556 306 560 336 Q 511 322 462 336 Z" fill="#1e3a8a" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+='<path d="M 470 326 Q 511 312 552 326" fill="none" stroke="#f5f5f5" stroke-width="4"/><path d="M 476 316 Q 511 302 546 316" fill="none" stroke="#9ec5ff" stroke-width="2.5"/>'
    return H('kippah',o)
def chef():
    o=f'<rect x="452" y="300" width="118" height="52" rx="6" fill="#fff" stroke="{OUT}" stroke-width="5"/>'
    for cx,cy,r in [(462,272,32),(500,248,38),(540,252,36),(566,280,28)]: o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{OUT}" stroke-width="5"/>'
    o+=f'<path d="M 440 300 Q 511 330 582 300 L 582 286 Q 511 316 440 286 Z" fill="#fff"/>'
    o+=f'<rect x="454" y="296" width="114" height="20" fill="#fff"/>'+''.join(f'<path d="M {x} 312 L {x} 350" stroke="#dcdcdc" stroke-width="3"/>' for x in (480,511,542))
    o+=f'<path d="M 452 300 L 452 352 L 570 352 L 570 300" fill="none" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    return H('chef',o)
def cowboy():
    o=f'<path d="M 360 346 C 380 372 460 372 511 366 C 562 372 642 372 662 346 C 676 330 660 318 640 334 C 600 352 422 352 382 334 C 362 318 346 330 360 346 Z" fill="#a0652e" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=f'<path d="M 446 344 C 440 300 456 264 480 262 C 496 262 504 276 511 276 C 518 276 526 262 542 262 C 566 264 582 300 576 344 Z" fill="#b8763a" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=f'<path d="M 448 326 Q 511 340 574 326 L 576 342 Q 511 356 446 342 Z" fill="#3b2314"/>'
    o+='<path d="M 470 290 Q 474 276 486 272" fill="none" stroke="#e0a466" stroke-width="4" stroke-linecap="round"/>'
    return H('cowboy',o)
def tophat():
    o=f'<ellipse cx="511" cy="348" rx="96" ry="16" fill="#1c1c22" stroke="{OUT}" stroke-width="6"/>'
    o+=f'<path d="M 458 344 L 462 214 L 560 214 L 564 344 Z" fill="#26262e" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=f'<ellipse cx="511" cy="214" rx="49" ry="10" fill="#3a3a44" stroke="{OUT}" stroke-width="5"/>'
    o+='<path d="M 459 312 L 563 312 L 564 334 L 458 334 Z" fill="#c62828"/><path d="M 474 230 L 474 300" stroke="#4a4a56" stroke-width="6" stroke-linecap="round"/>'
    return H('tophat',o)
def viking():
    o=f'<path d="M 450 316 C 420 300 400 260 408 220 C 418 250 436 270 460 284 Z" fill="#f4ead8" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 572 316 C 602 300 622 260 614 220 C 604 250 586 270 562 284 Z" fill="#f4ead8" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 440 352 C 436 304 466 268 511 268 C 556 268 586 304 582 352 Z" fill="#9aa3ad" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=f'<path d="M 440 340 L 582 340 L 582 356 L 440 356 Z" fill="#7d6b4a" stroke="{OUT}" stroke-width="4"/><path d="M 511 270 L 511 340" stroke="#7d6b4a" stroke-width="12"/><path d="M 511 270 L 511 340" stroke="{OUT}" stroke-width="2"/>'
    o+=''.join(f'<circle cx="{x}" cy="348" r="3" fill="#e0c890"/>' for x in range(452,580,16))+'<path d="M 458 320 Q 462 296 480 284" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.5"/>'
    return H('viking',o)
def headphones():
    o=f'<path d="M 432 318 C 440 262 582 262 590 318" fill="none" stroke="{OUT}" stroke-width="20" stroke-linecap="round"/>'
    o+=f'<path d="M 432 318 C 440 262 582 262 590 318" fill="none" stroke="#ff3f87" stroke-width="12" stroke-linecap="round"/>'
    for x,a in ((428,-22),(594,22)):
        o+=f'<g transform="rotate({a} {x} 330)"><rect x="{x-34}" y="306" width="68" height="50" rx="22" fill="#2b2b33" stroke="{OUT}" stroke-width="5"/><rect x="{x-24}" y="314" width="48" height="34" rx="15" fill="#ff3f87"/><path d="M {x-14} 320 L {x+6} 320" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.6"/></g>'
    return H('headphones',o)
def beanie():
    o=f'<path d="M 436 352 C 430 296 460 262 511 262 C 562 262 592 296 586 352 Z" fill="#e53935" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M {x} 300 L {x} 330" stroke="#c62828" stroke-width="4"/>' for x in range(456,580,14))
    o+=f'<rect x="430" y="326" width="162" height="32" rx="10" fill="#f5f5f5" stroke="{OUT}" stroke-width="5"/>'+''.join(f'<path d="M {x} 330 L {x} 354" stroke="#dcdcdc" stroke-width="4"/>' for x in range(442,590,12))
    o+=f'<circle cx="511" cy="252" r="22" fill="#fff" stroke="{OUT}" stroke-width="5"/><path d="M 500 246 q 6 -8 14 -4" fill="none" stroke="#ddd" stroke-width="3"/>'
    return H('beanie',o)
def party():
    o=f'<path d="M 470 348 L 520 200 L 562 348 Q 516 360 470 348 Z" fill="#7a5cff" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+='<path d="M 488 300 L 548 300 M 478 330 L 556 330 M 500 260 L 536 260" stroke="#ffd54f" stroke-width="7"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>' for x,y,c in [(506,280,'#ff3f87'),(528,316,'#4af626'),(496,318,'#00e5ff')])
    o+=f'<circle cx="520" cy="198" r="14" fill="#ff3f87" stroke="{OUT}" stroke-width="4"/><path d="M 470 348 L 430 380 M 562 348 L 600 380" stroke="#fff" stroke-width="0"/>'
    return H('party',o)
def hardhat():
    o=f'<path d="M 440 342 C 436 296 466 266 511 266 C 556 266 586 296 582 342 Z" fill="#ffc107" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    o+=f'<path d="M 420 344 L 602 344 C 610 344 612 358 602 360 L 420 360 C 410 358 412 344 420 344 Z" fill="#ffb300" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M 496 268 L 498 342 M 526 268 L 524 342" stroke="#e0a000" stroke-width="8"/><rect x="478" y="300" width="66" height="22" rx="4" fill="#fff" stroke="{OUT}" stroke-width="3"/><text x="511" y="317" font-family="DejaVu Sans, Arial" font-weight="bold" font-size="14" fill="#1f120c" text-anchor="middle">DEV</text>'
    o+='<path d="M 456 320 Q 460 296 478 284" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.5"/>'
    return H('hardhat',o)
MORE_HD=[('crown','Корона',crown()),('kippah','Кипа',kippah()),('chef','Колпак повара',chef()),('cowboy','Ковбойская',cowboy()),('tophat','Цилиндр',tophat()),
         ('viking','Викинг',viking()),('headphones','Наушники',headphones()),('beanie','Шапка с помпоном',beanie()),('party','Праздничный колпак',party()),('hardhat','Каска',hardhat())]
