import sys
from PIL import Image,ImageDraw,ImageFont
d,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); cols=10; S=180
f=ImageFont.load_default(size=20)
ids=list(range(a,b+1)); rows=(len(ids)+cols-1)//cols
s=Image.new('RGB',(cols*S,rows*S),'white'); dr=ImageDraw.Draw(s)
for k,i in enumerate(ids):
    try: im=Image.open(f'{d}/{i}.jpg').convert('RGB')
    except Exception: continue
    im.thumbnail((S-4,S-4)); x=(k%cols)*S; y=(k//cols)*S; s.paste(im,(x+2,y+2))
    dr.rectangle([x+2,y+2,x+46,y+24],fill='black'); dr.text((x+4,y+2),str(i),fill='yellow',font=f)
s.save(out,quality=80)
