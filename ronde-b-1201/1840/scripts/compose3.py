import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
a=sys.argv; ph_src=a[1]; L,T,R,B,rad=map(int,a[2:7]); bgp=a[7]; ytop=float(a[8]); out=a[9]; pxf=float(a[10]); th=int(a[11])
W,H=1600,900
bg=Image.open(bgp).convert('RGB')
cw=bg.width; ch=int(cw*9/16); y0=int((bg.height-ch)*ytop)
bg=bg.crop((0,y0,cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.92)
grad=Image.new('L',(W,1))
for x in range(W): grad.putpixel((x,0),int(150*max(0,(x-W*0.45)/(W*0.55))))
grad=grad.resize((W,H)); bg=Image.composite(Image.new('RGB',(W,H),(11,45,84)),bg,grad)
ph=Image.open(ph_src).convert('RGB').crop((L,T,R,B))
s=4; m=Image.new('L',(ph.width*s,ph.height*s),0)
# top edge open (phone continues beyond frame), bottom corners rounded
ImageDraw.Draw(m).rounded_rectangle((2*s,-rad*2*s,ph.width*s-2*s,ph.height*s-2*s),radius=rad*s,fill=255)
ph.putalpha(m.resize(ph.size,Image.LANCZOS))
sc=th/ph.height; ph=ph.resize((int(ph.width*sc),th),Image.LANCZOS)
px=int(W*pxf)-ph.width//2; py=0
sh=Image.new('L',(W,H),0); sh.paste(ph.split()[3].point(lambda v:int(v*0.55)),(px+14,py+18))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh.filter(ImageFilter.GaussianBlur(22)))
bg.paste(ph,(px,py),ph)
d=ImageDraw.Draw(bg,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15); t='Tangkapan layar: Aplikasi Nusuk'
bb=d.textbbox((0,0),t,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),t,font=f,fill=(255,255,255,220))
bg.save(out,quality=82); print(out,bg.size,px,py,ph.size)
