import sys,os
from PIL import Image,ImageDraw
d=sys.argv[1]; out=sys.argv[2]
fs=sorted(os.listdir(d)); W,H=320,240; C=5
for k in range(0,len(fs),20):
  ch=fs[k:k+20]; R=(len(ch)+C-1)//C
  s=Image.new('RGB',(C*W,R*H),'white'); dr=ImageDraw.Draw(s)
  for i,f in enumerate(ch):
    im=Image.open(os.path.join(d,f)).convert('RGB'); im.thumbnail((W,H-4))
    x,y=(i%C)*W,(i//C)*H; s.paste(im,(x,y)); dr.rectangle([x,y,x+40,y+18],fill='yellow'); dr.text((x+3,y+3),str(k+i),fill='black')
  s.save(f"{out}_{k//20}.jpg",quality=75)
for i,f in enumerate(fs): print(i,f)
