import sys
from PIL import Image, ImageDraw, ImageFont
src,out,x0,y0,x1,y1,W,H=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:9])
im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS)
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
try: f=ImageFont.truetype('DejaVuSans.ttf',15)
except: f=ImageFont.load_default(size=15)
t='Foto: SPA'; b=d.textbbox((0,0),t,font=f); tw,th=b[2]-b[0],b[3]-b[1]; p=6
X1=W-20; Y1=H-10; X0=X1-tw-2*p; Y0=Y1-th-2*p
d.rounded_rectangle((X0,Y0,X1,Y1),radius=5,fill=(0,0,0,90))
d.text((X0+p-b[0],Y0+p-b[1]),t,font=f,fill=(255,255,255,220))
Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB').save(out,quality=82)
print(out,im.size)
