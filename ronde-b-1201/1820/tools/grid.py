import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]; C=4; T=300
rows=(len(fs)+C-1)//C
s=Image.new('RGB',(C*T,rows*T),'white'); d=ImageDraw.Draw(s)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((T-4,T-4))
    x=(i%C)*T; y=(i//C)*T; s.paste(im,(x+2,y+2))
    lab=f.split('/')[-1][:3]; d.rectangle([x+2,y+2,x+40,y+20],fill='yellow'); d.text((x+5,y+5),lab,fill='black')
s.save(out,quality=80)
