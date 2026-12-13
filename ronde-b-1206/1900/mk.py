import sys
sys.path.insert(0,'/home/khaeruddien/elharamain-news/ronde-b-1206/tools')
from PIL import Image, ImageDraw, ImageFilter, ImageFont
def credit(im,text="Foto: SPA"):
    im=im.convert('RGBA'); f=ImageFont.truetype('DejaVuSans.ttf',15)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    l,t,r,b=d.textbbox((0,0),text,font=f); tw,th=r-l,b-t
    x1,y1=im.width-20,im.height-10; x0,y0=x1-tw-12,y1-th-12
    d.rounded_rectangle((x0,y0,x1,y1),radius=6,fill=(0,0,0,90)); d.text((x0+6-l,y0+6-t),text,font=f,fill=(255,255,255,220))
    return Image.alpha_composite(im,ov).convert('RGB')
bg=Image.open('raw/adahi_pack.jpg').convert('RGB').crop((200,215,1600,1003)).resize((1600,900),Image.LANCZOS)
shot=Image.open('raw/appstore_hi.png').convert('RGB'); k=shot.width/705
card=shot.crop((0,0,int(690*k),int(438*k)))
cw=500; ch=round(card.height*cw/card.width); card=card.resize((cw,ch),Image.LANCZOS)
x,y=1600-cw-32,28
m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=26,fill=255)
sh=Image.new('L',bg.size,0); sh.paste(m.point(lambda v:int(v*0.6)),(x+6,y+10))
bg=Image.composite(Image.new('RGB',bg.size,(0,0,0)),bg,sh.filter(ImageFilter.GaussianBlur(16)))
bg.paste(card,(x,y),m)
credit(bg).save('layanan-adahi-aplikasi-nusuk-pengemasan-daging.jpg','JPEG',quality=82)
ln=Image.open('raw/adahi_line.jpg').convert('RGB').crop((200,167,1600,955)).resize((1600,900),Image.LANCZOS)
credit(ln).save('proyek-adahi-jalur-pengolahan-pembekuan-cepat.jpg','JPEG',quality=82)
for f,o in [('layanan-adahi-aplikasi-nusuk-pengemasan-daging.jpg','raw/pv1.jpg'),('proyek-adahi-jalur-pengolahan-pembekuan-cepat.jpg','raw/pv2.jpg')]:
    Image.open(f).resize((1024,576),Image.LANCZOS).save(o)
print(shot.size)
