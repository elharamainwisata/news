import sys
sys.argv=['x','raw/bawean.jpg','/dev/null','0,0,1280,720']
from PIL import Image, ImageDraw, ImageFont
src=open('../tools/spa_credit.py').read().split('src, out, box')[0]
exec(src)
im=Image.open('raw/bawean.jpg').convert('RGB').crop((0,80,1280,800)).resize((1600,900),Image.LANCZOS)
out='peluncuran-baznas-ultra-mikro-masjid-bawean.jpg'
credit(im,"Foto: BAZNAS").save(out,'JPEG',quality=82)
im2=Image.open(out); im2.resize((1024,576)).save('raw/prev2.jpg')
