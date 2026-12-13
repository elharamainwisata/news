import re,urllib.request,concurrent.futures as cf,sys
from PIL import Image,ImageDraw
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
fid,out=sys.argv[1],sys.argv[2]
s=get(f"https://drive.google.com/embeddedfolderview?id={fid}#list").decode()
it=re.findall(r'/(?:file/d|drive/folders)/([\w-]{20,}).*?flip-entry-title">([^<]*)',s,re.S)
imgs=[(i,n) for i,n in it if n.lower().endswith(('.jpg','.jpeg','.png'))]
print(len(it),len(imgs),it[:3])
sel=imgs[::max(1,len(imgs)//24)][:24]
def th(k):
    try: open(f'{out}_{k:02d}.jpg','wb').write(get(f"https://drive.google.com/thumbnail?id={sel[k][0]}&sz=w400"))
    except Exception as e: print(k,e)
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(th,range(len(sel))))
open(out+'.txt','w').write('\n'.join(f'{k} {i} {n}' for k,(i,n) in enumerate(sel)))
W,H=250,190;c=Image.new('RGB',(1000,H*((len(sel)+3)//4) or H),'white');d=ImageDraw.Draw(c)
for k in range(len(sel)):
    try: im=Image.open(f'{out}_{k:02d}.jpg').convert('RGB')
    except Exception: continue
    im.thumbnail((W,H));x,y=(k%4)*W,(k//4)*H;c.paste(im,(x,y));d.rectangle([x,y,x+18,y+13],fill='red');d.text((x+3,y+1),str(k),fill='white')
c.save(out+'.jpg',quality=80)
