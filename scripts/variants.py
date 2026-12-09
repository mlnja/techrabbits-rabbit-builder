from paths import BASE_SVG, PREVIEW
import re, cairosvg
from PIL import Image, ImageDraw, ImageFont
base=open(BASE_SVG).read()
OUT='#1f120c'
m=re.search(r'<g id="glasses">.*?(?=\n?<g id="hands">)',base,re.S); SUN=m.group(0)
m2=re.search(r'<g id="held-item">(.*?)</g>(?=<g id="paw-backing")',base,re.S); MONEY=m2.group(1)

NERD=('<g id="glasses">'
 f'<path d="M 467 478 Q 511 462 555 478" fill="none" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
 + ''.join(f'<circle cx="{cx}" cy="485" r="39" fill="#e8f4ff" fill-opacity="0.18" stroke="{OUT}" stroke-width="8"/>'
           f'<path d="M {cx-24} {470} A 30 30 0 0 1 {cx-6} {458}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
           for cx in (430,592))
 + f'<path d="M 391 478 L 360 470 M 631 478 L 662 470" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
 '</g>')
NONE='<g id="glasses"></g>'
# 3D/hacker-ish VR? keep a third: pixel "deal with it" shades
PIX=['<g id="glasses">']
cells=[(0,0,13),(0,1,13),(1,2,11),(2,3,9)]
px=9; x0,y0=376,459
rows=["111111111111111111111111111111",
      "011111111111100001111111111110",
      "001112211111000000111221111100",
      "000111111110000000011111111000",
      "000011111100000000001111110000"]
for r,row in enumerate(rows):
    for c,ch in enumerate(row):
        if ch!='0': PIX.append(f'<rect x="{x0+c*px}" y="{y0+r*px}" width="{px+0.5}" height="{px+0.5}" fill="{"#111" if ch=="1" else "#ffffff"}"/>')
PIX.append('</g>'); PIX=''.join(PIX)

COFFEE=('<g id="item-coffee">'
 f'<path d="M 476 612 L 546 612 L 538 738 L 484 738 Z" fill="#f4efe6" stroke="{OUT}" stroke-width="4.5" stroke-linejoin="round"/>'
 f'<path d="M 479 650 L 543 650 L 540 700 L 482 700 Z" fill="#b5651d" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
 '<circle cx="511" cy="675" r="13" fill="#f4efe6"/><path d="M 504 680 Q 511 664 518 670" fill="none" stroke="#b5651d" stroke-width="3" stroke-linecap="round"/>'
 f'<rect x="470" y="598" width="82" height="16" rx="6" fill="#fff" stroke="{OUT}" stroke-width="4.5"/>'
 f'<path d="M 482 598 Q 484 586 511 585 Q 538 586 540 598 Z" fill="#fff" stroke="{OUT}" stroke-width="4.5" stroke-linejoin="round"/>'
 '<path d="M 500 575 Q 494 565 502 556 M 516 577 Q 510 566 518 557" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'
 '</g>')
PHONE=('<g id="item-phone">'
 f'<rect x="478" y="580" width="66" height="150" rx="11" fill="#22232a" stroke="{OUT}" stroke-width="4.5"/>'
 '<defs><linearGradient id="scr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6fd3ff"/><stop offset="1" stop-color="#7a5cff"/></linearGradient></defs>'
 '<rect x="484" y="588" width="54" height="134" rx="7" fill="url(#scr)"/>'
 '<rect x="502" y="592" width="18" height="5" rx="2.5" fill="#22232a"/>'
 '<path d="M 492 612 L 498 618 L 492 624 M 502 625 L 514 625" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M 490 600 L 530 640" stroke="#fff" stroke-width="10" opacity="0.15"/>'
 '</g>')
CARROT=('<g id="item-carrot">'
 '<path d="M 511 600 Q 497 572 480 566 Q 500 566 511 586 Q 512 560 526 548 Q 522 570 516 590 Q 530 572 548 572 Q 532 584 516 600 Z" fill="#4caf50" stroke="#1f4d1f" stroke-width="4" stroke-linejoin="round"/>'
 f'<path d="M 488 610 Q 511 588 534 610 Q 534 680 513 742 Q 509 748 505 742 Q 488 680 488 610 Z" fill="#ff8a2a" stroke="{OUT}" stroke-width="4.5" stroke-linejoin="round"/>'
 '<path d="M 494 632 L 506 634 M 517 652 L 529 650 M 495 672 L 505 674 M 513 696 L 523 694" stroke="#c85a12" stroke-width="3.5" stroke-linecap="round"/>'
 '<path d="M 497 620 Q 495 650 500 680" fill="none" stroke="#ffd1a8" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'
 '</g>')
ITEMS=[('пусто',''),('деньги',MONEY),('кофе',COFFEE),('смартфон',PHONE),('морковка',CARROT)]
EYES=[('без очков',NONE),('тёмные очки',SUN),('ботаник',NERD),('пиксельные',PIX)]
