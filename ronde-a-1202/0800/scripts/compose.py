import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
scr,bgp,out=sys.argv[1:4]
W,H=1600,900
bg=Image.open(bgp).convert('RGB')
cw=bg.width; ch=int(cw*9/16); y0=int((bg.height-ch)*0.55)
bg=bg.crop((0,y0,cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.9)
grad=Image.new('L',(W,1))
for x in range(W): grad.putpixel((x,0),int(150*max(0,(x-W*0.45)/(W*0.55))))
grad=grad.resize((W,H)); bg=Image.composite(Image.new('RGB',(W,H),(11,45,84)),bg,grad)
s=Image.open(scr).convert('RGB')
th=int(H*0.90); bez=18
sh_=th-2*bez; sc=sh_/s.height; s=s.resize((int(s.width*sc),sh_),Image.LANCZOS)
pw=s.width+2*bez
phone=Image.new('RGBA',(pw,th),(0,0,0,0))
d=ImageDraw.Draw(phone); d.rounded_rectangle((0,0,pw-1,th-1),radius=58,fill=(18,18,20,255))
m=Image.new('L',s.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,s.width-1,s.height-1),radius=42,fill=255)
phone.paste(s,(bez,bez),m)
px=int(W*0.74)-pw//2; py=(H-th)//2
sh=Image.new('L',(W,H),0); sh.paste(phone.split()[3].point(lambda v:int(v*0.55)),(px+14,py+18))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh.filter(ImageFilter.GaussianBlur(22)))
bg.paste(phone,(px,py),phone)
d=ImageDraw.Draw(bg,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15); t='Tangkapan layar: Nusuk Hajj'
bb=d.textbbox((0,0),t,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),t,font=f,fill=(255,255,255,220))
bg.save(out,quality=82); print(out,bg.size)
