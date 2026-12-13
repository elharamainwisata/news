from PIL import Image, ImageDraw, ImageFont
def credit(im, text="Foto: SPA", size=15):
    im = im.convert("RGBA")
    try: f = ImageFont.truetype("DejaVuSans.ttf", size)
    except Exception: f = ImageFont.load_default(size=size)
    ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    l,t,r,b = d.textbbox((0,0), text, font=f); tw, th = r-l, b-t; pad = 6
    x1 = im.width-20; y1 = im.height-10; x0 = x1-tw-2*pad; y0 = y1-th-2*pad
    d.rounded_rectangle((x0,y0,x1,y1), radius=6, fill=(0,0,0,90))
    d.text((x0+pad-l, y0+pad-t), text, font=f, fill=(255,255,255,220))
    return Image.alpha_composite(im, ov).convert("RGB")
R='raw/'
a=Image.open(R+'M11363300.jpeg').convert('RGB').crop((0,500,1600,1400))
credit(a).save('kopi-almond-makkah-teko-cangkir-meja.jpg','JPEG',quality=82)
b=Image.open(R+'M11363298.jpeg').convert('RGB').crop((174,0,1212,1298))
b=b.resize((960,1200),Image.LANCZOS)
credit(b).save('kopi-almond-makkah-dua-cangkir-taburan-almond.jpg','JPEG',quality=82)
print(a.size,b.size)
