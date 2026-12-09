OUT='#1f120c'
CROWN='M 438 352 C 436 304 466 270 511 270 C 556 270 586 304 584 352 Q 511 338 438 352 Z'
def noob_cap():
    cols=['#e53935','#fdd835','#1e88e5','#43a047','#e53935','#fdd835']
    xs=[420,452,486,522,556,590,620]
    sect=''.join(f'<path d="M 511 270 L {xs[i]} 360 L {xs[i+1]} 360 Z" fill="{c}"/>' for i,c in enumerate(cols))
    o=('<g id="headwear"><g id="hat-cap-noob">'
       f'<defs><clipPath id="noobClip"><path d="{CROWN}"/></clipPath><radialGradient id="noobShade" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="0.6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.25"/></radialGradient></defs>'
       f'<g clip-path="url(#noobClip)">{sect}<path d="{CROWN}" fill="url(#noobShade)"/></g>'
       + ''.join(f'<path d="M 511 272 L {x} 352" stroke="{OUT}" stroke-width="2.5" opacity="0.55"/>' for x in xs[1:-1]) +
       f'<path d="{CROWN}" fill="none" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
       # visor (turned, like variant A)
       f'<path d="M 470 346 Q 540 336 584 348 C 612 350 646 356 660 368 C 668 376 656 384 640 384 C 600 386 545 378 500 368 C 480 364 466 356 470 346 Z" fill="#1e88e5" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
       '<path d="M 500 354 Q 580 350 642 370" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.3"/>'
       # propeller: stem + hub + two blades
       f'<rect x="507" y="236" width="8" height="36" rx="3" fill="#9e9e9e" stroke="{OUT}" stroke-width="3"/>'
       f'<path d="M 511 236 C 480 222 446 224 440 234 C 446 244 482 244 511 236 Z" fill="#e53935" stroke="{OUT}" stroke-width="3.5" stroke-linejoin="round"/>'
       f'<path d="M 511 236 C 542 250 576 248 582 238 C 576 228 540 228 511 236 Z" fill="#fdd835" stroke="{OUT}" stroke-width="3.5" stroke-linejoin="round"/>'
       '<path d="M 452 232 Q 470 228 488 231" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity="0.6"/>'
       f'<circle cx="511" cy="236" r="7" fill="#43a047" stroke="{OUT}" stroke-width="3"/>'
       '<path d="M 456 214 q 8 -6 16 -2 M 560 258 q 10 4 18 -2" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>'
       '<path d="M 452 324 C 455 304 466 290 480 284" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0.4"/>'
       '</g></g>')
    return o
