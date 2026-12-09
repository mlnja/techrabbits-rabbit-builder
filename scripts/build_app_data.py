from paths import BASE_SVG, PREVIEW
import sys, re, json, io, base64, cairosvg
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from PIL import Image
base=open(BASE_SVG).read()
# pull fragments from variants.py without running its rendering part
src=open(__import__('os').path.join(__import__('paths').HERE,'variants.py')).read()
ns={}; exec(src,ns)
from outfit import GL, sneakers, shorts, towel, scarf, scarf_tail, backpack, backpack_back, BODY, BO
from shoes import geta, crocs
from caps_brands import capA, BR
from caps_brands2 import BR2
from bg2_office import office
from bg2_nature import forest
from bg2_beach_city import beach, city
from bg3_telaviv import telaviv
from bg3_tahana import tahana
from item_sign import sign
from item_uzi import uzi
from cap_idf import idf_cap
from bg3_ashkelon import ashkelon
from cap_noob import noob_cap
from more_glasses import MORE_GL
from more_hats import MORE_HD
from more_items import MORE_IT
from more_outfits import MORE_OF, parts as of_parts
from more_shoes import MORE_SH
from more_bgs import MORE_BG as _MB
from bg3_negev import negev as negev3
MORE_BG=[(k,n,(negev3 if k=='negev' else f)) for k,n,f in _MB if k!='deadsea']
from backgrounds import SH
SUN=ns['SUN']
t=base.replace(SUN,'<!--GLASSES-->')
t=re.sub(r'<g id="held-item">.*?</g>(?=<g id="paw-backing")','<g id="held-item"><!--ITEM--></g>',t,count=1,flags=re.S)
t=t.replace('<g id="hands">','<!--HEAD--><g id="hands">',1)
t=t.replace('<g id="cheeks">','<!--OUTFIT--><!--TOP--><!--SHOES--><g id="cheeks">',1)
t=t.replace('<g id="body">','<!--BEHIND--><g id="body">',1)
i=t.index('>',t.index('<svg'))+1; t=t[:i]+'<!--BG-->'+t[i:]
t=t.replace('<g id="paw-left">','<g id="paw-left" transform="translate(__PDXL__ 0)">',1)
t=t.replace('<g id="paw-right" transform="matrix(-1 0 0 1 1022 0)">','<g id="paw-right" transform="translate(__PDXR__ 0) matrix(-1 0 0 1 1022 0)">',1)
_i=t.index('<g id="paw-backing"'); _j=t.index('<path',_i); t=t[:_j]+'<path transform="translate(__PDXL__ 0)"'+t[_j+5:]
_j=t.index('<path',_j+30); t=t[:_j]+'<path transform="translate(__PDXR__ 0)"'+t[_j+5:]
for m in ['GLASSES','ITEM','HEAD','OUTFIT','TOP','SHOES','BEHIND','BG']: assert f'<!--{m}-->' in t, m
assert t.count('__PDXL__')==2 and t.count('__PDXR__')==2
def clipped(inner): return (f'<g id="outfit"><defs><clipPath id="bodyClip"><path d="{BODY}"/></clipPath></defs>'
       f'<g clip-path="url(#bodyClip)">{inner}</g><path d="{BODY}" fill="none" stroke="{BO}" stroke-width="5" stroke-linejoin="round"/></g>')
def gl_inner(g): return g  # already full <g id="glasses">
SLOTS=[
 ('bg','Фон',[('none','Без фона',{})]+[(k,n,{'BG':f'<g id="background">{f()}{SH}</g>'}) for k,n,f in [('office','Офис',office),('forest','Лес',forest),('beach','Пляж',beach),('city','Город',city),('telaviv','Тель-Авив',telaviv),('tahana','Тахана',tahana),('ashkelon','Ашкелон',ashkelon)]+MORE_BG], (0,0,1024,1024)),
 ('gl','Очки',[('none','Без очков',{'GLASSES':'<g id="glasses"></g>'}),('sun','Тёмные',{'GLASSES':SUN}),('nerd','Ботаник',{'GLASSES':ns['NERD']}),('pixel','Пиксельные',{'GLASSES':ns['PIX']})]
   +[(k,n,{'GLASSES':g}) for (n,g),k in zip(GL,['aviator','hearts','visor','3d'])]+[(k,n,{'GLASSES':g}) for k,n,g in MORE_GL], (330,410,694,570)),
 ('hd','На голове',[('none','Без кепки',{}),('idf','ЦАХАЛ',{'HEAD':idf_cap()}),('noob','Новичок',{'HEAD':noob_cap()})]+[(n.lower().replace('.',''),n,{'HEAD':capA(c,lg,n.lower().replace('.',''),v)}) for n,c,lg,v in BR+BR2]+[(k,n,{'HEAD':g}) for k,n,g in MORE_HD], (390,190,690,420)),
 ('it','В лапах',[('none','Пусто',{}),('money','Деньги',{'ITEM':ns['MONEY']}),('coffee','Кофе',{'ITEM':ns['COFFEE']}),('phone','Смартфон',{'ITEM':ns['PHONE']}),('carrot','Морковка',{'ITEM':ns['CARROT']}),('sign','Табличка',{'ITEM':sign()}),('uzi','Узи',{'ITEM':uzi()})]+[(k,n,dict({'ITEM':g},**({'PAWDX':{'laptop':'24','gamepad':'34'}[k]} if k in ('laptop','gamepad') else {}))) for k,n,g in MORE_IT], (400,540,622,762)),
 ('of','Одежда',[('none','Без одежды',{}),('shorts','Шорты',{'OUTFIT':clipped(shorts())}),('towel','Полотенце',{'OUTFIT':clipped(towel())}),
    ('scarf','Шарф',{'OUTFIT':clipped(scarf()),'TOP':'<g id="outfit-top">'+scarf_tail()+'</g>'}),('backpack','Рюкзак',{'OUTFIT':clipped(backpack()),'BEHIND':'<g id="backpack-back">'+backpack_back()+'</g>'})]+[(k,n,of_parts(v)) for k,n,v in MORE_OF], (190,470,834,1000)),
 ('sh','Обувь',[('none','Босиком',{}),('sneakers','Кроссовки',{'SHOES':'<g id="shoes">'+sneakers()+'</g>'}),('geta','Гэта',{'SHOES':'<g id="shoes">'+geta()+'</g>'}),('crocs','Кроксы',{'SHOES':'<g id="shoes">'+crocs()+'</g>'})]+[(k,n,{'SHOES':g}) for k,n,g in MORE_SH], (320,800,702,960)),
]
DEFAULT={'gl':'sun','it':'money'}
def compose(sel):
    s=t
    parts={}
    for key,_,opts,_ in SLOTS:
        o=dict((k,v) for k,_,v in opts)[sel.get(key,'none')]
        for m,frag in o.items(): parts[m]=parts.get(m,'')+frag
    for m in ['GLASSES','ITEM','HEAD','OUTFIT','TOP','SHOES','BEHIND','BG']:
        s=s.replace(f'<!--{m}-->',parts.get(m,'<g id="glasses"></g>' if m=='GLASSES' else ''))
    dx=parts.get('PAWDX','0') if isinstance(parts.get('PAWDX','0'),str) else '0'
    s=s.replace('__PDXL__',str(-int(dx))).replace('__PDXR__',str(int(dx)))
    return s
def thumb(svg,box,bg=False):
    png=cairosvg.svg2png(bytestring=svg.encode(),output_width=1024,output_height=1024)
    im=Image.open(io.BytesIO(png)).convert('RGBA').crop(box)
    w,h=im.size; sz=max(w,h); can=Image.new('RGBA',(sz,sz),(0,0,0,0)); can.alpha_composite(im,((sz-w)//2,(sz-h)//2))
    can=can.resize((176,176),Image.LANCZOS)
    b=io.BytesIO(); can.save(b,'WEBP',quality=82); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
out={'template':t,'slots':[],'defaults':DEFAULT}
for key,label,opts,box in SLOTS:
    so={'key':key,'label':label,'options':[]}
    for k,n,frag in opts:
        if key=='bg':
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{frag.get("BG","")}</svg>' if frag else None
            th=thumb(svg,box) if svg else None
        else:
            sel={key:k}
            if key!='gl': sel['gl']='none'
            th=thumb(compose(sel),box)
        so['options'].append({'id':k,'name':n,'parts':frag,'thumb':th})
    out['slots'].append(so)
json.dump(out,open(__import__('os').path.join(__import__('paths').PUBLIC,'data.json'),'w'),ensure_ascii=False)
print(len(json.dumps(out,ensure_ascii=False))//1024,'KB')
