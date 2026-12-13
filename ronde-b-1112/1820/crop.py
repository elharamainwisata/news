import sys
from PIL import Image
src,out,ratio,cy,cx=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5])
im=Image.open(src).convert('RGB'); W,H=im.size
rw,rh=map(int,ratio.split(':'))
if W/H>rw/rh: h=H; w=int(H*rw/rh)
else: w=W; h=int(W*rh/rw)
x=int(min(max(cx*W-w/2,0),W-w)); y=int(min(max(cy*H-h/2,0),H-h))
im=im.crop((x,y,x+w,y+h))
tw=1600 if rw>rh else 1080
im=im.resize((tw,int(tw*rh/rw)),Image.LANCZOS); im.save(out,quality=82,optimize=True); print(out,im.size)
