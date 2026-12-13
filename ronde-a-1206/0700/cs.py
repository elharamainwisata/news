import sys,subprocess
from PIL import Image,ImageDraw,ImageOps
ids={l.split('\t')[0]:l.split('\t')[1] for l in open('hajidx.tsv')}
ks=sys.argv[2:]; W,H=250,188; cols=4
s=Image.new('RGB',(W*cols,H*((len(ks)+cols-1)//cols)),'white'); d=ImageDraw.Draw(s)
for n,k in enumerate(ks):
    f=f'h{k}.jpg'
    subprocess.run(['curl','-sL','-m','40',f'https://drive.google.com/thumbnail?id={ids[k]}&sz=w800','-o',f])
    try:
        im=Image.open(f).convert('RGB'); t=ImageOps.contain(im,(W,H)); s.paste(t,((n%cols)*W,(n//cols)*H))
    except Exception as e: print(k,e)
    d.rectangle([(n%cols)*W,(n//cols)*H,(n%cols)*W+40,(n//cols)*H+14],fill='black'); d.text(((n%cols)*W+3,(n//cols)*H+2),k,fill='yellow')
s.save(sys.argv[1],quality=80)
