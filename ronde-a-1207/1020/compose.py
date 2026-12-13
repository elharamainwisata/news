from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageFont
W,H=1600,900; NAVY=(11,45,84)
canvas=Image.new('RGB',(W,H),NAVY)
ph=Image.open('raw/big_1545.jpg').convert('RGB')  # 1280x960
rx=700; rw=W-rx; ratio=rw/H
ch=960; cw=int(ch*ratio)
x0=230; reg=ph.crop((x0,0,x0+cw,ch)).resize((rw,H),Image.LANCZOS)
blur=ph.resize((W,int(ph.height*W/ph.width)),Image.LANCZOS)
yy=max(0,(blur.height-H)//2); blur=blur.crop((0,yy,W,yy+H)).filter(ImageFilter.GaussianBlur(30))
blur=Image.blend(blur,Image.new('RGB',(W,H),NAVY),0.55)
canvas.paste(blur,(0,0))
m=Image.new('L',(rw,H),255); md=ImageDraw.Draw(m)
for i in range(120): md.line([(i,0),(i,H)],fill=int(255*i/120))
canvas.paste(reg,(rx,0),m)
card=Image.open('raw/us12.jpg').convert('RGB')
hh=800; sc=hh/card.height; card=card.resize((int(card.width*sc),hh),Image.LANCZOS)
s=4; mk=Image.new('L',(card.width*s,card.height*s),0)
ImageDraw.Draw(mk).rounded_rectangle((0,0,card.width*s-1,card.height*s-1),radius=40*s,fill=255)
mk=mk.resize(card.size,Image.LANCZOS)
cx=60; cy=(H-hh)//2
sh=Image.new('L',(W,H),0); sh.paste(mk.point(lambda v:int(v*0.6)),(cx+12,cy+16))
canvas=Image.composite(Image.new('RGB',(W,H),(0,0,0)),canvas,sh.filter(ImageFilter.GaussianBlur(20)))
canvas.paste(card,(cx,cy),mk)
d=ImageDraw.Draw(canvas,'RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15); t='Tangkapan layar: Aplikasi Nusuk'
bb=d.textbbox((0,0),t,font=f); tw,tht=bb[2]-bb[0],bb[3]-bb[1]
x1=W-20-tw-12; y1=H-10-tht-12
d.rounded_rectangle((x1,y1,W-20,H-10),radius=6,fill=(0,0,0,90)); d.text((x1+6,y1+6-bb[1]),t,font=f,fill=(255,255,255,220))
canvas.save('nusuk-akun-data-layar-resmi-masjid-nabawi.jpg',quality=82); print(canvas.size)
