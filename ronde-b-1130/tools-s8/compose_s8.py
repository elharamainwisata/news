# usage: compose_s8.py ss.png L T R B rad topflat(0/1) bg.jpg zoom cx cy tx ty phone_h side(L/R) margin out.jpg
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
a=sys.argv
ss=a[1]; L,T,R,B,rad=map(int,a[2:7]); topflat=a[7]=='1'
bgp=a[8]; zoom=float(a[9]); cx,cy,tx,ty=map(float,a[10:14]); ph_h=int(a[14]); side=a[15]; margin=int(a[16]); out=a[17]
W,H=1600,900
src=Image.open(bgp).convert('RGB')
s=zoom*W/src.width
bgs=src.resize((int(src.width*s),int(src.height*s)),Image.LANCZOS)
x0=int(cx*bgs.width-tx*W); y0=int(cy*bgs.height-ty*H)
x0=max(0,min(x0,bgs.width-W)); y0=max(0,min(y0,bgs.height-H))
bg=bgs.crop((x0,y0,x0+W,y0+H))
bg=ImageEnhance.Brightness(bg).enhance(0.92)
grad=Image.new('L',(W,1))
for x in range(W):
    f=(x-W*0.45)/(W*0.55) if side=='R' else ((W*0.55)-x)/(W*0.55)
    grad.putpixel((x,0),int(150*max(0,min(1,f))))
grad=grad.resize((W,H)); dark=Image.new('RGB',(W,H),(8,20,38))
bg=Image.composite(dark,bg,grad)
ph=Image.open(ss).convert('RGB').crop((L,T,R,B))
k=4; m=Image.new('L',(ph.width*k,ph.height*k),0); d=ImageDraw.Draw(m)
top=-rad*k*2 if topflat else 2*k
d.rounded_rectangle((2*k,top,ph.width*k-2*k,ph.height*k-2*k),radius=rad*k,fill=255)
m=m.resize(ph.size,Image.LANCZOS); ph.putalpha(m)
sc=ph_h/ph.height; ph=ph.resize((int(ph.width*sc),ph_h),Image.LANCZOS)
px=W-ph.width-margin if side=='R' else margin
py=0 if topflat else (H-ph_h)//2
sh=Image.new('L',(W,H),0); sh.paste(ph.split()[3].point(lambda v:int(v*0.6)),(px+14,py+20))
sh=sh.filter(ImageFilter.GaussianBlur(24))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
bg.paste(ph,(px,py),ph)
# credit
txt="Tangkapan layar: Aplikasi Nusuk"
font=ImageFont.truetype("DejaVuSans.ttf",15)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
bb=od.textbbox((0,0),txt,font=font); tw,th=bb[2]-bb[0],bb[3]-bb[1]
bx1=W-20; bx0=bx1-tw-12; by1=H-10; by0=by1-th-12
od.rounded_rectangle((bx0,by0,bx1,by1),radius=6,fill=(0,0,0,90))
od.text((bx0+6-bb[0],by0+6-bb[1]),txt,font=font,fill=(255,255,255,220))
bg=Image.alpha_composite(bg.convert('RGBA'),ov).convert('RGB')
bg.save(out,quality=82,optimize=True)
print(out,bg.size,'phone',px,py,ph.size,'bgcrop',x0,y0)
