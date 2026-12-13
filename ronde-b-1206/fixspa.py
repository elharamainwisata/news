import glob,sys,subprocess
from PIL import Image,ImageChops,ImageStat
def norm(p):
    im=Image.open(p).convert('RGB'); return im.resize((1600,round(1600*im.height/im.width)),Image.LANCZOS)
def match(final,cands):
    F=Image.open(final).convert('L'); H=F.height
    f=F.crop((300,200,1300,H-150)).resize((80,50)); best=[]
    for p in cands:
        im=norm(p).convert('L')
        for dy in range(0,max(1,im.height-H+1),5):
            best.append((ImageStat.Stat(ImageChops.difference(f,im.crop((300,200+dy,1300,H-150+dy)).resize((80,50)))).mean[0],dy,p,im.height))
    return sorted(best)[0]
for k,fin in [('1940-1','1940/sumur-ghars-madinah-mulut-sumur-batu.jpg'),('1940-2','1940/gerbang-masuk-sumur-ghars-madinah.jpg'),('1940-3','1940/bagian-dalam-sumur-ghars-dari-atas.jpg')]:
    print(k,match(fin,glob.glob('1940/raw/N*_*.jpg')+glob.glob('1940/raw/w*_*.jpg')))
