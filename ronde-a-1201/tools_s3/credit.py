import sys
from PIL import Image, ImageDraw, ImageFont
src,out,box,text=sys.argv[1],sys.argv[2],[int(v) for v in sys.argv[3].split(',')],sys.argv[4]
im=Image.open(src).convert('RGB').crop(box).resize((1600,900),Image.LANCZOS).convert('RGBA')
try: f=ImageFont.truetype('DejaVuSans.ttf',15)
except Exception: f=ImageFont.load_default(size=15)
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
l,t,r,b=d.textbbox((0,0),text,font=f); w,h=r-l,b-t; p=6
x1=1600-20; y1=900-10; x0=x1-w-2*p; y0=y1-h-2*p
d.rounded_rectangle((x0,y0,x1,y1),radius=5,fill=(0,0,0,90))
d.text((x0+p-l,y0+p-t),text,font=f,fill=(255,255,255,220))
Image.alpha_composite(im,ov).convert('RGB').save(out,'JPEG',quality=82)
