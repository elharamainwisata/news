import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
scr,bgp,out,cx,credit=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5]
W,H=1600,900
bg=Image.open(bgp).convert('RGB')
cw=bg.width; ch=int(cw*9/16); yf=float(sys.argv[6]) if len(sys.argv)>6 else 0.5; y0=int((bg.height-ch)*yf)
bg=bg.crop((0,y0,cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.92)
# navy gradient behind card side
grad=Image.new('L',(W,1))
for x in range(W):
    d=abs(x-W*cx)/(W*0.45)
    grad.putpixel((x,0),int(140*max(0,1-d)))
grad=grad.resize((W,H)); bg=Image.composite(Image.new('RGB',(W,H),(11,45,84)),bg,grad)
s=Image.open(scr).convert('RGB')
th=int(H*0.90); sc=th/s.height; s=s.resize((int(s.width*sc),th),Image.LANCZOS)
m=Image.new('L',s.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,s.width-1,s.height-1),radius=28,fill=255)
px=int(W*cx)-s.width//2; py=(H-th)//2
sh=Image.new('L',(W,H),0); sh.paste(m.point(lambda v:int(v*0.6)),(px+12,py+16))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh.filter(ImageFilter.GaussianBlur(20)))
bg.paste(s,(px,py),m)
d=ImageDraw.Draw(bg,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15)
bb=d.textbbox((0,0),credit,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),credit,font=f,fill=(255,255,255,220))
bg.save(out,quality=82); print(out,bg.size)
