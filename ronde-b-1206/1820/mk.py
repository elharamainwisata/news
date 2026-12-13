import sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
B="/home/khaeruddien/elharamain-news/ronde-b-1206/1820/raw"
R=[l.split(' ',2) for l in open(B+"/ls_1GgOhE.txt").read().splitlines()]
open(B+"/idx.tsv","w").write("".join(f"{i:04d}\t{x[1]}\t{x[2]}\n" for i,x in enumerate(R,1)))
def get(i):
    p=f"{B}/th/{i:04d}.jpg"
    if not os.path.exists(p) or os.path.getsize(p)<1000:
        subprocess.run(["curl","-sL","-m","40","-o",p,f"https://drive.google.com/thumbnail?id={R[i-1][1]}&sz=w320"])
def sheet(name,ids,cols=8,w=160,h=140):
    with ThreadPoolExecutor(12) as e: list(e.map(get,ids))
    rows=(len(ids)+cols-1)//cols
    s=Image.new('RGB',(cols*w,rows*h),'white'); d=ImageDraw.Draw(s)
    for k,i in enumerate(ids):
        try: im=Image.open(f"{B}/th/{i:04d}.jpg").convert('RGB')
        except Exception: continue
        im.thumbnail((w,h)); x,y=(k%cols)*w,(k//cols)*h
        s.paste(im,(x,y)); d.rectangle([x,y,x+30,y+12],fill='black'); d.text((x+2,y+1),str(i),fill='yellow')
    s.save(f"{B}/{name}.jpg",quality=80); print(name,len(ids),s.size)
