from PIL import Image, ImageOps, ImageFilter, ImageDraw
im=Image.open('raw/M11349345.jpg').convert('RGB')
# tutup logo SPA di pojok kiri atas dengan latar polos di sebelahnya
patch=ImageOps.mirror(im.crop((215,0,455,170)))
m=Image.new("L",(240,170),0); ImageDraw.Draw(m).rectangle((0,0,220,150),fill=255); m=m.filter(ImageFilter.GaussianBlur(8))
d=ImageDraw.Draw(m); d.rectangle((0,0,205,140),fill=255)
im.paste(patch,(0,0),m)
im=im.crop((0,78,1600,1086)); H=im.height; W=round(H*16/9); p=(W-1600)//2; c=Image.new('RGB',(W,H))
c.paste(ImageOps.mirror(im.crop((0,0,p,H))),(0,0))
c.paste(ImageOps.mirror(im.crop((1600-(W-1600-p),0,1600,H))),(p+1600,0))
c.paste(im,(p,0)); c.save('raw/main_pad.jpg',quality=95); open('raw/box','w').write(f"0,0,{W},{H}")
