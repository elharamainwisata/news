import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]; T=360; cols=4
rows=(len(fs)+cols-1)//cols
s=Image.new('RGB',(cols*T,rows*(T+20)),'white'); d=ImageDraw.Draw(s)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((T,T))
    x=(i%cols)*T; y=(i//cols)*(T+20)
    s.paste(im,(x,y+20)); d.text((x+4,y+4),f.split('/')[-1],fill='black')
s.save(out,quality=80)
