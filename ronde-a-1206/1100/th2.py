import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
rows={int(l.split('\t')[0]):l.rstrip('\n').split('\t') for l in open('raw/idx.tsv')}
sel=[int(a) for a in sys.argv[2:]]
def get(n):
    subprocess.run(['curl','-sL','-m','40','-o',f'raw/th/{n}.jpg',f'https://drive.google.com/thumbnail?id={rows[n][1]}&sz=w800'])
list(ThreadPoolExecutor(8).map(get,sel))
W,H,C=341,260,3
s=Image.new('RGB',(W*C,H*((len(sel)+C-1)//C)),'white'); d=ImageDraw.Draw(s)
for i,n in enumerate(sel):
    im=Image.open(f'raw/th/{n}.jpg').convert('RGB'); im.thumbnail((W-4,H-4)); x,y=(i%C)*W,(i//C)*H; s.paste(im,(x+2,y+2)); d.rectangle([x,y,x+34,y+14],fill='black'); d.text((x+3,y+2),str(n),fill='yellow')
s.save(sys.argv[1],quality=82)
