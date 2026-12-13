import sys
from PIL import Image
src,out,ratio,yf=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
im=Image.open(src).convert('RGB'); W,H=im.size
a,b=map(int,ratio.split(':')); r=a/b
if W/H>r: nw=int(H*r); x=int((W-nw)*yf); box=(x,0,x+nw,H)
else: nh=int(W/r); y=int((H-nh)*yf); box=(0,y,W,y+nh)
c=im.crop(box)
tw=1600 if a>b else 1080
if c.width>tw: c=c.resize((tw,int(c.height*tw/c.width)),Image.LANCZOS)
c.save(out,quality=82); print(out,c.size)
