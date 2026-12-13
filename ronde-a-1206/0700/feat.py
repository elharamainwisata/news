import subprocess,io,re
from PIL import Image,ImageDraw
L=[l for l in open('../../judul_14hari.txt') if re.search(r' 2026-(11-29|11-30|12-0\d)T',l)]
urls=[]
for l in L:
    u=l.rsplit('| ',1)[-1].strip()
    if re.search(r'haji|rombongan|ihram|armuzna|mina|jemaah-haji|arafah',u.split('/')[-1]): urls.append((l.split()[0],u))
print(len(urls))
W,H=250,141;cols=4
s=Image.new('RGB',(W*cols,H*((len(urls)+3)//4)),'white');d=ImageDraw.Draw(s)
for n,(i,u) in enumerate(urls):
    b=subprocess.run(['curl','-sL','-m','30',u+'?w=400'],capture_output=True).stdout
    try: s.paste(Image.open(io.BytesIO(b)).convert('RGB').resize((W,H)),((n%4)*W,(n//4)*H))
    except Exception: pass
    d.text(((n%4)*W+3,(n//4)*H+2),i,fill='yellow')
s.save('feat.jpg',quality=75)
