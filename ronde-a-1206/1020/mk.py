from PIL import Image,ImageOps,ImageFilter,ImageEnhance,ImageDraw
D='/home/khaeruddien/elharamain-news/ronde-a-1206/1020/'
ph=ImageOps.exif_transpose(Image.open(D+'raw/h.jpg')).convert('RGB')
bg=ImageOps.fit(ph,(1600,900),Image.LANCZOS).filter(ImageFilter.GaussianBlur(24)); bg=ImageEnhance.Brightness(bg).enhance(.6)
left=ImageOps.fit(ph,(640,900),Image.LANCZOS,centering=(0.5,0.5)); bg.paste(left,(0,0))
m=Image.open(D+'raw/m.png').convert('RGB')
parts=[m.crop((0,0,1800,140)),m.crop((0,4500,1800,4850)),m.crop((0,6140,1800,7230))]
c=Image.new('RGB',(1800,sum(p.height for p in parts)),'white'); y=0
for p in parts: c.paste(p,(0,y)); y+=p.height
W=880; H=int(c.height*W/c.width); c=c.resize((W,H),Image.LANCZOS)
x=640+(960-W)//2; y=(900-H)//2
sh=Image.new('L',(1600,900),0); ImageDraw.Draw(sh).rounded_rectangle((x,y+10,x+W,y+H+10),18,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(16))
bg=Image.composite(Image.new('RGB',bg.size,'black'),bg,sh)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,W-1,H-1),18,fill=255)
bg.paste(c,(x,y),mask)
bg.save(D+'laman-paket-umrah-nusuk.jpg',quality=82); bg.resize((1024,576)).save(D+'raw/prev.jpg'); print(H)
