from PIL import Image,ImageDraw,ImageFont,ImageOps
def credit(im,text,size=13,ta=180,ba=70,pad=4):
    im=im.convert('RGBA');ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
    b=d.textbbox((0,0),text,font=f);w,h=b[2]-b[0],b[3]-b[1]
    x1=im.width-20;y1=im.height-10;x0=x1-w-2*pad;y0=y1-h-2*pad
    d.rounded_rectangle((x0,y0,x1,y1),radius=4,fill=(0,0,0,ba))
    d.text((x0+pad-b[0],y0+pad-b[1]),text,font=f,fill=(255,255,255,ta))
    return Image.alpha_composite(im,ov).convert('RGB')
def crop169(src,yfrac):
    im=ImageOps.exif_transpose(Image.open(src));W,H=im.size;h=int(W*9/16)
    y=int((H-h)*yfrac);return im.crop((0,y,W,y+h)).resize((1600,900),Image.LANCZOS)
a=crop169('raw/ab6.jpg',0.15);credit(a,'Foto: Mutaz/CC BY-SA').save('utama-masjid-abu-bakar-madinah.jpg',quality=82)
b=crop169('raw/ab2.jpg',0.5);credit(b,'Foto: Richard/CC BY').save('sisipan-prasasti-masjid-abu-bakar.jpg',quality=82)
