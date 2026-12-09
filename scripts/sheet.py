import sys,cairosvg,io
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
def sheet(svgs,path,crop=(260,150,764,980),cols=5,T=220):
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    w=crop[2]-crop[0];h=crop[3]-crop[1];TH=int(T*h/w)
    rows=(len(svgs)+cols-1)//cols
    img=Image.new('RGB',(cols*T,rows*(TH+26)),'white');d=ImageDraw.Draw(img)
    for i,(n,s) in enumerate(svgs):
        png=cairosvg.svg2png(bytestring=s.encode(),output_width=1024,output_height=1024)
        im=Image.open(io.BytesIO(png)).convert('RGBA').crop(crop).resize((T,TH),Image.LANCZOS)
        bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im)
        x,y=(i%cols)*T,(i//cols)*(TH+26);img.paste(bg.convert('RGB'),(x,y+24));d.text((x+T//2,y+4),n,fill='black',font=font,anchor='mt')
    img.save(path)
