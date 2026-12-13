import sys,re,html,subprocess,os,concurrent.futures as cf
from PIL import Image,ImageDraw
def ls(fid):
    t=subprocess.run(["curl","-sL","-m","40",f"https://drive.google.com/embeddedfolderview?id={fid}#list"],capture_output=True,text=True).stdout
    r=re.findall(r'<a href="([^"]+)".*?flip-entry-title">(.*?)</div>',t,re.S)
    out=[]
    for u,n in r:
        if '/folders/' in u: out+=ls(u.split('/folders/')[-1].split('?')[0])
        else: out.append((u.split('/')[-2],html.unescape(n)))
    return out
tag=sys.argv[1]; items=[]
for fid in sys.argv[2:]:
    l=[x for x in ls(fid) if x[1].lower().endswith(('jpg','jpeg','png','heic'))]
    l=sorted(l,key=lambda x:x[1]); s_=l[-120:]; items+=s_[::5]; items+=l[:48:3]
    print(fid,len(l))
def dl(x):
    i,(fid,n)=x; p=f"raw/th/{tag}_{i}.jpg"
    subprocess.run(["curl","-sL","-m","30","-o",p,f"https://drive.google.com/thumbnail?id={fid}&sz=w320"]); return p
os.makedirs("raw/th",exist_ok=True)
with cf.ThreadPoolExecutor(8) as ex: ps=list(ex.map(dl,enumerate(items)))
cell=(170,128); cols=6; rows=(len(items)+cols-1)//cols
s=Image.new('RGB',(cols*cell[0],rows*cell[1]),'white'); d=ImageDraw.Draw(s)
for i,p in enumerate(ps):
    try: im=Image.open(p).convert('RGB')
    except Exception: continue
    im.thumbnail(cell); x,y=(i%cols)*cell[0],(i//cols)*cell[1]; s.paste(im,(x,y)); d.rectangle([x,y,x+28,y+12],fill='black'); d.text((x+2,y),str(i),fill='yellow')
s.save(f"raw/{tag}.jpg",quality=75)
open(f"raw/{tag}.tsv","w").write("".join(f"{i}\t{f}\t{n}\n" for i,(f,n) in enumerate(items)))
