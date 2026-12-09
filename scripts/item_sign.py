OUT='#1f120c'
def sign():
    car=('<g transform="translate(590 604) rotate(30) scale(1.35)">'
         '<path d="M -6 -18 Q -14 -30 -22 -32 Q -10 -30 -4 -22 Q -2 -34 6 -38 Q 4 -26 2 -18 Z" fill="#4caf50" stroke="#1f4d1f" stroke-width="2.5" stroke-linejoin="round"/>'
         f'<path d="M -10 -18 Q 0 -26 10 -18 Q 8 10 1 30 Q 0 33 -1 30 Q -8 10 -10 -18 Z" fill="#ff8a2a" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
         '<path d="M -6 -6 L -1 -5 M 2 6 L 7 5 M -5 14 L -1 15" stroke="#c85a12" stroke-width="2.2" stroke-linecap="round"/></g>')
    return ('<g id="item-sign">'
        f'<rect x="505" y="660" width="12" height="110" fill="#a0703f" stroke="{OUT}" stroke-width="3.5"/>'
        '<g transform="rotate(-4 511 610)">'
        f'<path d="M 390 542 L 632 538 L 636 680 L 394 686 Z" fill="#d6a86a" stroke="{OUT}" stroke-width="4.5" stroke-linejoin="round"/>'
        '<path d="M 396 548 L 626 544" stroke="#e8c48e" stroke-width="4" stroke-linecap="round"/>'
        '<path d="M 410 664 Q 470 650 520 662" fill="none" stroke="#b5864a" stroke-width="3"/>'
        '<path d="M 600 554 l 22 6 l -6 14 Z" fill="#c4945a"/>'
        f'<text x="486" y="622" font-family="Comic Sans MS, Chalkboard SE, Marker Felt, DejaVu Sans, sans-serif" font-weight="bold" font-size="42" fill="#1d1d2b" text-anchor="middle" transform="rotate(-2 486 608)">C++ =</text>'
        + car +
        '</g></g>')
