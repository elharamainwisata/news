import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
ss, bgp, out, ytop = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
W,H=1920,1080
# background: real photo, 16:9 crop
bg=Image.open(bgp).convert('RGB')
cw=bg.width; ch=int(cw*9/16); y0=int((bg.height-ch)*ytop)
bg=bg.crop((0,y0,cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Brightness(bg).enhance(0.9)
# gentle darkening toward right where phone sits
grad=Image.new('L',(W,1))
for x in range(W): grad.putpixel((x,0),int(150*max(0,(x-W*0.45)/(W*0.55))))
grad=grad.resize((W,H)); dark=Image.new('RGB',(W,H),(8,20,38))
bg=Image.composite(dark,bg,grad)
# phone cut-out with rounded mask (supersampled)
L,T,R,B=421,953,1036,2228; rad=128
ph=Image.open(ss).convert('RGB').crop((L,T,R,B))
s=4; m=Image.new('L',(ph.width*s,ph.height*s),0)
ImageDraw.Draw(m).rounded_rectangle((3*s,3*s,ph.width*s-3*s,ph.height*s-3*s),radius=rad*s,fill=255)
m=m.resize(ph.size,Image.LANCZOS)
ph.putalpha(m)
th=1000; sc=th/ph.height; ph=ph.resize((int(ph.width*sc),th),Image.LANCZOS)
px=W-ph.width-230; py=(H-th)//2
sh=Image.new('L',(W,H),0); sh.paste(ph.split()[3].point(lambda v:int(v*0.6)),(px+18,py+24))
sh=sh.filter(ImageFilter.GaussianBlur(28))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
bg.paste(ph,(px,py),ph)
bg.save(out,quality=90,subsampling=0)
print(out,bg.size,'phone',px,py,ph.size)
