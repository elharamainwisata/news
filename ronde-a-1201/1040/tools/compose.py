import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
ss,bgp,out,y0=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
W,H=1600,900
bg=Image.open(bgp).convert('RGB')
cw=bg.width; ch=int(cw*9/16)
bg=bg.crop((0,y0,cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.95)
grad=Image.new('L',(W,1))
for x in range(W): grad.putpixel((x,0),int(160*max(0,(W*0.5-x)/(W*0.5))))
grad=grad.resize((W,H)); dark=Image.new('RGB',(W,H),(8,20,38))
bg=Image.composite(dark,bg,grad)
L,T,R,B=404,940,996,2198; rad=118
ph=Image.open(ss).convert('RGB').crop((L,T,R,B))
s=4; m=Image.new('L',(ph.width*s,ph.height*s),0)
ImageDraw.Draw(m).rounded_rectangle((3*s,3*s,ph.width*s-3*s,ph.height*s-3*s),radius=rad*s,fill=255)
m=m.resize(ph.size,Image.LANCZOS); ph.putalpha(m)
th=int(H*0.9); sc=th/ph.height; ph=ph.resize((int(ph.width*sc),th),Image.LANCZOS)
px=200; py=(H-th)//2
sh=Image.new('L',(W,H),0); sh.paste(ph.split()[3].point(lambda v:int(v*0.6)),(px+16,py+20))
sh=sh.filter(ImageFilter.GaussianBlur(24))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
bg.paste(ph,(px,py),ph)
# credit
txt='Tangkapan layar: Aplikasi Nusuk'
f=ImageFont.truetype('DejaVuSans.ttf',15)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
bb=d.textbbox((0,0),txt,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90))
d.text((x1+6-bb[0],y1+6-bb[1]),txt,font=f,fill=(255,255,255,220))
bg=Image.alpha_composite(bg.convert('RGBA'),ov).convert('RGB')
bg.save(out,quality=82)
print(out,bg.size,px,py,ph.size)
