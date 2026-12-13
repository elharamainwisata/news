import sys,os
from PIL import Image,ImageDraw
d=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); out=sys.argv[4]
C=10; S=190
ns=list(range(a,b+1)); R=(len(ns)+C-1)//C
g=Image.new('RGB',(C*S,R*S),'white'); dr=ImageDraw.Draw(g)
for k,n in enumerate(ns):
    p=f"{d}/{n:03d}.jpg"
    try: im=Image.open(p).convert('RGB'); im.thumbnail((S-4,S-4))
    except Exception: continue
    x=(k%C)*S; y=(k//C)*S; g.paste(im,(x+2,y+2))
    dr.rectangle([x+2,y+2,x+40,y+20],fill='yellow'); dr.text((x+5,y+5),str(n),fill='black')
g.save(out,quality=75)
