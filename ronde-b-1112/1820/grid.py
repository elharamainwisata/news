import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]; S=300; C=4
R=(len(fs)+C-1)//C; s=Image.new('RGB',(C*S,R*S),'white'); d=ImageDraw.Draw(s)
for k,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((S-4,S-4))
    x,y=(k%C)*S,(k//C)*S; s.paste(im,(x+2,y+2)); d.rectangle([x,y,x+34,y+20],fill='black'); d.text((x+4,y+4),f.split('/')[-1][:-4],fill='yellow')
s.save(out,quality=80)
