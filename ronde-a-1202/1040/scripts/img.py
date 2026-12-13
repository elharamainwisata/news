import sys
from PIL import Image, ImageDraw, ImageFont
def credit(im,t='Foto: Kemenhaj Saudi'):
    W,H=im.size; d=ImageDraw.Draw(im,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15)
    bb=d.textbbox((0,0),t,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    x1=W-20-tw-12; y1=H-10-th-12
    d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),t,font=f,fill=(255,255,255,220))
    return im
def crop169(src,out,yfrac,W=1600):
    im=Image.open(src).convert('RGB'); w,h=im.size; ch=int(w*9/16)
    if ch>h: cw=int(h*16/9); x0=(w-cw)//2; im=im.crop((x0,0,x0+cw,h))
    else: y0=int((h-ch)*yfrac); im=im.crop((0,y0,w,y0+ch))
    im=im.resize((W,int(W*9/16)),Image.LANCZOS)
    credit(im).save(out,quality=82); print(out,im.size)
crop169('raw/hg_Madinah-Airport.jpg','bandara-madinah-pangeran-mohammed-bin-abdulaziz.jpg',0.35)
crop169('raw/hg_Harmain-Train.jpg','kereta-haramain-jemaah-umrah-peron.jpg',0.5,W=1200)
crop169('raw/hg_Madinah-Buses.jpg','bus-kota-madinah.jpg',0.6,W=1200)
