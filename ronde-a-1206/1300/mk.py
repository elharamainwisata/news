from PIL import Image,ImageOps
B='/home/khaeruddien/elharamain-news/ronde-a-1206/1300/'
g=ImageOps.exif_transpose(Image.open(B+'raw/g.jpg')).convert('RGB'); s=Image.open(B+'raw/p63690.jpg').convert('RGB')
print(g.size,s.size)
def fit(im,w,h,cx,cy): return ImageOps.fit(im,(w,h),Image.LANCZOS,centering=(cx,cy))
W,H,L=1600,900,940
out=Image.new('RGB',(W,H),'white')
out.paste(fit(g,L,H,0.35,0.5),(0,0))
sw,sh=s.size
c=s.crop((int(sw*0.30),0,int(sw*0.86),sh))
out.paste(fit(c,W-L-8,H,0.5,0.5),(L+8,0))
out.save(B+'jemaah-umrah-masjidil-haram-kartu-sim-ponsel.jpg',quality=82)
p=out.copy();p.thumbnail((1024,1024));p.save(B+'raw/prev.jpg')
