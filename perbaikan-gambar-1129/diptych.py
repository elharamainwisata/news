import sys,json
from PIL import Image, ImageDraw, ImageFont
L,lb,R,rb,out=sys.argv[1],json.loads(sys.argv[2]),sys.argv[3],json.loads(sys.argv[4]),sys.argv[5]
W,H=1920,1080; g=6; pw=(W-g)//2
cv=Image.new('RGB',(W,H),(255,255,255))
a=Image.open(L).convert('RGB').crop(tuple(lb)).resize((pw,H),Image.LANCZOS)
b=Image.open(R).convert('RGB').crop(tuple(rb)).resize((W-pw-g,H),Image.LANCZOS)
cv.paste(a,(0,0)); cv.paste(b,(pw+g,0))
d=ImageDraw.Draw(cv)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46)
for txt,x in (('HAJI',40),('UMRAH',pw+g+40)):
    tw=d.textlength(txt,font=f); y=H-110
    d.rounded_rectangle((x,y,x+tw+56,y+72),radius=36,fill=(11,45,84))
    d.text((x+28,y+10),txt,font=f,fill=(255,255,255))
cv.save(out,quality=90,subsampling=0); print(out)
