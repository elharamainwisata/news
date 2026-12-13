import sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageFont
# args: shot1 shot2  photo  out  photo_crop_y0_frac
a=sys.argv
shots=[a[1],a[2]]; photo=a[3]; out=a[4]; yfrac=float(a[5])
W,H=1600,900; NAVY=(11,45,84)
canvas=Image.new('RGB',(W,H),NAVY)
ph=ImageOps.exif_transpose(Image.open(photo)).convert('RGB')
# right region
rx=820; rw=W-rx
ratio=rw/H
cw=ph.width; ch=int(cw/ratio)
if ch>ph.height: ch=ph.height; cw=int(ch*ratio)
x0=(ph.width-cw)//2; y0=int((ph.height-ch)*yfrac)
reg=ph.crop((x0,y0,x0+cw,y0+ch)).resize((rw,H),Image.LANCZOS)
# left: blurred darkened fill from photo
blur=ph.resize((W, int(ph.height*W/ph.width)),Image.LANCZOS)
yy=max(0,(blur.height-H)//2); blur=blur.crop((0,yy,W,yy+H)).filter(ImageFilter.GaussianBlur(30))
blur=Image.blend(blur,Image.new('RGB',(W,H),NAVY),0.55)
canvas.paste(blur,(0,0))
m=Image.new('L',(rw,H),255); md=ImageDraw.Draw(m)
fe=140
for i in range(fe): md.line([(i,0),(i,H)],fill=int(255*i/fe))
canvas.paste(reg,(rx,0),m)
# two cards
boxes=[(238,430,1006,2092,52,820),(238,422,1006,2084,448,820)]
for shot,(l,t,r,bt,cx,hh) in zip(shots,boxes):
    card=Image.open(shot).convert('RGB').crop((l,t,r,bt))
    sc=hh/card.height; card=card.resize((int(card.width*sc),hh),Image.LANCZOS)
    s=4; mk=Image.new('L',(card.width*s,card.height*s),0)
    ImageDraw.Draw(mk).rounded_rectangle((0,0,card.width*s-1,card.height*s-1),radius=56*s*hh//810,fill=255)
    mk=mk.resize(card.size,Image.LANCZOS)
    cy=(H-hh)//2
    sh=Image.new('L',(W,H),0); sh.paste(mk.point(lambda v:int(v*0.6)),(cx+12,cy+16))
    canvas=Image.composite(Image.new('RGB',(W,H),(0,0,0)),canvas,sh.filter(ImageFilter.GaussianBlur(20)))
    canvas.paste(card,(cx,cy),mk)
d=ImageDraw.Draw(canvas,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15); t='Tangkapan layar: Aplikasi Nusuk'
bb=d.textbbox((0,0),t,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),t,font=f,fill=(255,255,255,220))
canvas.save(out,quality=82); print(out,canvas.size)
