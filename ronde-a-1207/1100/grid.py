import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]; C=5; W=240; H=300
rows=(len(ids)+C-1)//C
s=Image.new('RGB',(C*W,rows*H),'white'); d=ImageDraw.Draw(s)
for k,i in enumerate(ids):
    im=Image.open(f'raw/full/{i}.jpg').convert('RGB'); im.thumbnail((W,H-14))
    x=(k%C)*W; y=(k//C)*H
    s.paste(im,(x,y+14)); d.rectangle((x,y,x+60,y+13),fill='black'); d.text((x+2,y+1),i,fill='yellow')
s.save(out,quality=80)
