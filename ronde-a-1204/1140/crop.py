from PIL import Image, ImageDraw, ImageFont
import sys
def credit(im, text="Foto: SPA"):
    im=im.convert('RGBA')
    try: f=ImageFont.truetype("DejaVuSans.ttf",15)
    except: f=ImageFont.load_default(size=15)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    bb=d.textbbox((0,0),text,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    pad=6; W,H=im.size
    x1=W-20; y1=H-10; x0=x1-tw-2*pad; y0=y1-th-2*pad
    d.rounded_rectangle([x0,y0,x1,y1],radius=6,fill=(0,0,0,90))
    d.text((x0+pad-bb[0],y0+pad-bb[1]),text,font=f,fill=(255,255,255,220))
    return Image.alpha_composite(im,ov).convert('RGB')
def make(src,box,out):
    im=Image.open(src).crop(box).resize((1600,900),Image.LANCZOS)
    credit(im).save(out,quality=82)
make('raw/M11374350.jpg',(200,40,1600,828),'kejaksaan-kemenhaj-saudi-teken-mou-hak-jemaah.jpg')
make('raw/M11374353.jpg',(200,120,1600,908),'jaksa-agung-dan-menteri-haji-saudi-bertemu.jpg')
