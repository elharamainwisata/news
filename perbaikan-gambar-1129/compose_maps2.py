import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
# args: ss1 ss2 bg out phone_height
ss1, ss2, bgp, out, th = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
STATUS = 42  # potong bilah status HP saja (indikator rekam, jam, sinyal, baterai)
W, H = 1920, 1080
bg = Image.open(bgp).convert('RGB')
ch = int(bg.width * 9 / 16); y0 = int((bg.height - ch) * 0.55)
bg = bg.crop((0, y0, bg.width, y0 + ch)).resize((W, H), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg).enhance(0.85)
# gelapkan tipis bagian tengah agar layar menonjol
grad = Image.new('L', (W, 1))
for x in range(W):
    d = abs(x - W / 2) / (W / 2)
    grad.putpixel((x, 0), int(120 * max(0, 1 - d * 1.1)))
grad = grad.resize((W, H)); dark = Image.new('RGB', (W, H), (8, 20, 38))
bg = Image.composite(dark, bg, grad)

def phone(p):
    im = Image.open(p).convert('RGB')
    im = im.crop((0, STATUS, im.width, im.height))
    sc = th / im.height
    im = im.resize((round(im.width * sc), th), Image.LANCZOS)
    s = 4; rad = 34
    m = Image.new('L', (im.width * s, im.height * s), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width * s - 1, im.height * s - 1), radius=rad * s, fill=255)
    im.putalpha(m.resize(im.size, Image.LANCZOS))
    return im

p1, p2 = phone(ss1), phone(ss2)
gap = 70
tot = p1.width + gap + p2.width
x1 = (W - tot) // 2; x2 = x1 + p1.width + gap
py = (H - th) // 2
for ph, px in ((p1, x1), (p2, x2)):
    sh = Image.new('L', (W, H), 0); sh.paste(ph.split()[3].point(lambda v: int(v * 0.65)), (px + 16, py + 22))
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, sh)
for ph, px in ((p1, x1), (p2, x2)):
    # bingkai tipis putih agar tepi layar jelas
    fr = Image.new('L', (ph.width + 8, ph.height + 8), 0)
    ImageDraw.Draw(fr).rounded_rectangle((0, 0, ph.width + 7, ph.height + 7), radius=38, fill=255)
    bg.paste(Image.new('RGB', fr.size, (235, 238, 242)), (px - 4, py - 4), fr)
    bg.paste(ph, (px, py), ph)
d = ImageDraw.Draw(bg)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
LINES = [t for t in ['Tangkapan layar: Aplikasi Nusuk', (sys.argv[6] if len(sys.argv) > 6 else '')] if t]
for i, t in enumerate(LINES):
    tw = d.textlength(t, font=f)
    d.text((W - tw - 22, H - 36 - (len(LINES) - 1 - i) * 30), t, font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
bg.save(out, quality=92, subsampling=0)
print(out, bg.size, 'phones', (x1, py, p1.size), (x2, py, p2.size))
