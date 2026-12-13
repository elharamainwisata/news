import sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
rows=[l.rstrip('\n').split('\t') for l in open('raw/idx.tsv')]
sel=[r for r in rows if r[2].lower().endswith(('jpeg','jpg','png'))]
step=int(sys.argv[1]); os.makedirs('raw/th',exist_ok=True)
sel=sel[::step]
def get(r):
    p=f'raw/th/{r[0]}.jpg'
    if not os.path.exists(p): subprocess.run(['curl','-sL','-m','40','-o',p,f'https://drive.google.com/thumbnail?id={r[1]}&sz=w400'])
list(ThreadPoolExecutor(8).map(get,sel))
from PIL import Image,ImageDraw
W,H,C=204,170,5
ok=[]
for r in sel:
    try: im=Image.open(f'raw/th/{r[0]}.jpg').convert('RGB'); ok.append((r[0],im))
    except Exception: pass
per=30
for k in range(0,len(ok),per):
    ch=ok[k:k+per]; s=Image.new('RGB',(W*C,H*((len(ch)+C-1)//C)),'white'); d=ImageDraw.Draw(s)
    for i,(n,im) in enumerate(ch):
        im.thumbnail((W-4,H-4)); x,y=(i%C)*W,(i//C)*H; s.paste(im,(x+2,y+2)); d.rectangle([x,y,x+34,y+14],fill='black'); d.text((x+3,y+2),n,fill='yellow')
    s.save(f'raw/g{k//per+1}.jpg',quality=80)
print(len(sel),len(ok),(len(ok)+per-1)//per)
