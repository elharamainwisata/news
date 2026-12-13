import sys, os
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; ids=sys.argv[2:]
W=420; cells=[]
for i in ids:
    p=f"/tmp/fix1129/work/prev/{i}.jpg"
    try:
        im=Image.open(p).convert("RGB"); im.thumbnail((W,W)); cells.append((i,im))
    except Exception as e: print("fail",i,e)
cols=4; rows=(len(cells)+cols-1)//cols
S=Image.new("RGB",(cols*W,rows*(W+20)),"white"); d=ImageDraw.Draw(S)
for k,(i,im) in enumerate(cells):
    x=(k%cols)*W; y=(k//cols)*(W+20)
    S.paste(im,(x,y+20)); d.text((x+4,y+3),i,fill="red")
S.save(out,quality=80)
