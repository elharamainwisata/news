import sys,subprocess,concurrent.futures as cf
from PIL import Image,ImageDraw,ImageOps
base='/home/khaeruddien/elharamain-news/ronde-b-1206/1500/raw/'
rows=[l.rstrip('\n').split('\t') for l in open(base+'album.tsv')]
ids=[int(x) for x in sys.argv[2].split(',')]
def g(i):
    p=base+f'th/{i}.jpg'
    subprocess.run(['curl','-sL','-m','40','-o',p,f'https://drive.google.com/thumbnail?id={rows[i][1]}&sz=w320'])
with cf.ThreadPoolExecutor(8) as e: list(e.map(g,ids))
W,H=204,170; cols=5
s=Image.new('RGB',(W*cols,H*((len(ids)+cols-1)//cols)),'white'); d=ImageDraw.Draw(s)
for k,i in enumerate(ids):
    x,y=(k%cols)*W,(k//cols)*H
    try:
        im=ImageOps.exif_transpose(Image.open(base+f'th/{i}.jpg')).convert('RGB'); im.thumbnail((W-4,H-4)); s.paste(im,(x+2,y+2))
    except Exception as ex: pass
    d.rectangle([x,y,x+34,y+13],fill='black'); d.text((x+3,y+1),str(i),fill='yellow')
s.save(base+sys.argv[1],quality=80)
