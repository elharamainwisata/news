import sys,urllib.request,io,os,re
from PIL import Image,ImageDraw
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
rows=[r for r in rows if r[0] in sys.argv[3].split(',') and re.search(r'\.(jpe?g|heic|png)$',r[1],re.I)]
step=max(1,len(rows)//int(sys.argv[4])); rows=rows[::step][:int(sys.argv[4])]
W,H=256,200; s=Image.new('RGB',(W*4,H*((len(rows)+3)//4)),'white')
for k,r in enumerate(rows):
    try:
        im=Image.open(io.BytesIO(urllib.request.urlopen(f"https://drive.google.com/thumbnail?id={r[2]}&sz=w400",timeout=30).read())).convert('RGB')
    except Exception as e: continue
    im.thumbnail((W,H-14)); x,y=(k%4)*W,(k//4)*H; s.paste(im,(x,y)); ImageDraw.Draw(s).text((x+2,y+H-13),f"{k} {r[0]} {r[1]}",fill='black')
    print(k,r[0],r[1],r[2])
s.save(sys.argv[2],quality=80)
