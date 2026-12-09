OUT='#1f120c'
def uzi():
    m='#3a3d44'; hl='#6b707b'; dk='#23252a'
    return ('<g id="item-uzi"><g transform="rotate(-8 511 630)">'
      # magazine (through the grip), sticks down between paws
      f'<path d="M 498 640 L 524 640 L 528 760 L 502 760 Z" fill="{dk}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
      f'<path d="M 504 650 L 506 750" stroke="{hl}" stroke-width="3" stroke-linecap="round"/>'
      # folded stock on top
      f'<path d="M 420 586 L 560 586 L 560 596 L 420 596 Z" fill="{dk}" stroke="{OUT}" stroke-width="3.5"/>'
      f'<circle cx="560" cy="591" r="7" fill="{m}" stroke="{OUT}" stroke-width="3"/>'
      # receiver body
      f'<rect x="410" y="596" width="196" height="50" rx="8" fill="{m}" stroke="{OUT}" stroke-width="4.5"/>'
      f'<path d="M 418 606 L 596 606" stroke="{hl}" stroke-width="4" stroke-linecap="round"/>'
      f'<path d="M 430 628 L 590 628" stroke="{dk}" stroke-width="3"/>'
      + ''.join(f'<rect x="{x}" y="616" width="10" height="5" rx="2" fill="{dk}"/>' for x in (446,462,478))+
      # front sight + rear sight
      f'<path d="M 590 596 L 594 584 L 602 584 L 604 596 Z" fill="{m}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
      f'<rect x="420" y="586" width="16" height="10" fill="{m}" stroke="{OUT}" stroke-width="2.5" opacity="0"/>'
      # barrel + nut
      f'<rect x="604" y="608" width="30" height="20" rx="4" fill="{dk}" stroke="{OUT}" stroke-width="4"/>'
      f'<rect x="632" y="612" width="14" height="12" rx="3" fill="{m}" stroke="{OUT}" stroke-width="3.5"/>'
      # cocking knob on top
      f'<circle cx="480" cy="596" r="6" fill="{hl}" stroke="{OUT}" stroke-width="3"/>'
      # trigger guard
      f'<path d="M 470 646 Q 470 672 494 672 L 498 672" fill="none" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>'
      f'<path d="M 470 646 Q 470 672 494 672" fill="none" stroke="{m}" stroke-width="2.5" stroke-linecap="round"/>'
      '<path d="M 418 640 L 410 640" stroke="#fff" stroke-width="0"/>'
      '<path d="M 418 600 L 440 600" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.5"/>'
      '</g></g>')
