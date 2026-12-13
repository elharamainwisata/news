import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src,out,box,text=sys.argv[1],sys.argv[2],[int(v) for v in sys.argv[3].split(',')],sys.argv[4]
im=Image.open(src).convert('RGB').crop(box)
fg=im.resize((int(im.width*900/im.height),900),Image.LANCZOS)
bg=im.resize((1600,int(im.height*1600/im.width)),Image.LANCZOS)
t=(bg.height-900)//2; bg=bg.crop((0,t,1600,t+900)).filter(ImageFilter.GaussianBlur(30)); bg=ImageEnhance.Brightness(bg).enhance(0.7)
bg.paste(fg,((1600-fg.width)//2,0)); im=bg.convert('RGBA')
try: f=ImageFont.truetype('DejaVuSans.ttf',15)
except Exception: f=ImageFont.load_default(size=15)
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
l,tt,r,b=d.textbbox((0,0),text,font=f); w,h=r-l,b-tt; p=6
x1=1580; y1=890; x0=x1-w-2*p; y0=y1-h-2*p
d.rounded_rectangle((x0,y0,x1,y1),radius=5,fill=(0,0,0,90))
d.text((x0+p-l,y0+p-tt),text,font=f,fill=(255,255,255,220))
Image.alpha_composite(im,ov).convert('RGB').save(out,'JPEG',quality=82)
