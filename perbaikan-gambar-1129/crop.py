import sys,json
from PIL import Image, ImageDraw, ImageFont
src,box,out=sys.argv[1],json.loads(sys.argv[2]),sys.argv[3]
credit=sys.argv[4] if len(sys.argv)>4 else ''
im=Image.open(src).convert('RGB').crop(tuple(box))
W=1920 if im.width>=1920 else (1600 if im.width>=1600 else im.width)
H=round(W*9/16)
im=im.resize((W,H),Image.LANCZOS)
if credit:
    d=ImageDraw.Draw(im); fs=max(16,round(W*0.0115))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',fs)
    tw=d.textlength(credit,font=f)
    d.text((W-tw-fs,H-fs*1.8),credit,font=f,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
im.save(out,quality=90,subsampling=0); print(out,im.size)
