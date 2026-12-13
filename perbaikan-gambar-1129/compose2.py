import sys,json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
# args: ss crop(L,T,R,B) radius bg out height side(right/center) ycrop(0..1) [credit]
ss,crop,rad,bgp,out,th,side,yc=sys.argv[1],json.loads(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],int(sys.argv[6]),sys.argv[7],float(sys.argv[8])
credit=sys.argv[9] if len(sys.argv)>9 else 'Tangkapan layar: Aplikasi Nusuk'
W,H=1920,1080
bg=Image.open(bgp).convert('RGB')
r=W/H
if bg.width/bg.height>r:
    cw=int(bg.height*r); x0=(bg.width-cw)//2; bg=bg.crop((x0,0,x0+cw,bg.height))
else:
    ch=int(bg.width/r); y0=int((bg.height-ch)*yc); bg=bg.crop((0,y0,bg.width,y0+ch))
bg=bg.resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.88)
grad=Image.new('L',(W,1))
for x in range(W):
    if side=='right': v=int(160*max(0,(x-W*0.40)/(W*0.60)))
    elif side=='left': v=int(160*max(0,(W*0.60-x)/(W*0.60)))
    else: v=110
    grad.putpixel((x,0),v)
grad=grad.resize((W,H)); dark=Image.new('RGB',(W,H),(8,20,38))
bg=Image.composite(dark,bg,grad)
ph=Image.open(ss).convert('RGB').crop(tuple(crop))
s=4; m=Image.new('L',(ph.width*s,ph.height*s),0)
ImageDraw.Draw(m).rounded_rectangle((3*s,3*s,ph.width*s-3*s,ph.height*s-3*s),radius=rad*s,fill=255)
m=m.resize(ph.size,Image.LANCZOS); ph.putalpha(m)
sc=th/ph.height; ph=ph.resize((int(ph.width*sc),th),Image.LANCZOS)
if ph.width>W-120:
    sc=(W-120)/ph.width; ph=ph.resize((W-120,int(ph.height*sc)),Image.LANCZOS)
px=W-ph.width-200 if side=='right' else (200 if side=='left' else (W-ph.width)//2)
py=(H-ph.height)//2
sh=Image.new('L',(W,H),0); sh.paste(ph.split()[3].point(lambda v:int(v*0.6)),(px+18,py+24))
sh=sh.filter(ImageFilter.GaussianBlur(28))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
bg.paste(ph,(px,py),ph)
d=ImageDraw.Draw(bg)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
tw=d.textlength(credit,font=f)
d.text((W-tw-22,H-38),credit,font=f,fill=(255,255,255,255),stroke_width=2,stroke_fill=(0,0,0))
bg.save(out,quality=90,subsampling=0)
print(out,bg.size,'shot',px,py,ph.size)
