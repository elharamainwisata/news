from PIL import Image, ImageDraw, ImageFilter, ImageFont
SRC = '/home/khaeruddien/.openclaw/workspace/konten-haji-2027/gambar/konten-06.jpeg'
im = Image.open(SRC).convert('RGB')
W, H = im.size  # 1792x2400
px = im.load()
d = ImageDraw.Draw(im)
NAVY = (11, 45, 84)
FB = '/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf'
FM = '/usr/share/fonts/truetype/ubuntu/Ubuntu-M.ttf'
FR = '/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf'
VF='/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf'
def f(p, s):
    ft = ImageFont.truetype(VF, s)
    ft.set_variation_by_name({FB:'ExtraBold', FM:'SemiBold', FR:'Medium'}[p])
    return ft

# 1) hapus judul lama: isi per baris dengan interpolasi warna langit kiri-kanan
x0, x1, y0, y1 = 400, 1390, 100, 520
for y in range(y0, y1):
    cr = px[x1 + 5, y]; cl = px[x0 - 5, y] if y < 330 else cr
    for x in range(x0, x1):
        t = (x - x0) / (x1 - x0)
        px[x, y] = tuple(int(cl[i] * (1 - t) + cr[i] * t) for i in range(3))
# lembutkan tepi tambalan
patch = im.crop((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).filter(ImageFilter.GaussianBlur(6))
mask = Image.new('L', patch.size, 0)
ImageDraw.Draw(mask).rectangle((20, 20, patch.size[0] - 20, patch.size[1] - 20), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(10))
im.paste(patch, (x0 - 20, y0 - 20), mask)

# 2) latar badan: gradien kolom kiri (bebas kotak) dari bawah bar sampai dasar
BODY = 712
col = [px[8, y] for y in range(H)]
for y in range(BODY, H):
    c = col[y]
    d.line([(0, y), (W, y)], fill=c)

def ctext(txt, cx, y, font, fill=NAVY):
    w = d.textlength(txt, font=font)
    d.text((cx - w / 2, y), txt, font=font, fill=fill)

def wrap(txt, font, maxw):
    if '\n' in txt:
        return [l for part in txt.split('\n') for l in wrap(part, font, maxw)]
    words, lines, cur = txt.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

# 3) judul baru
ft = f(FB, 112)
ctext('Haji Khusus vs', 896, 140, ft)
ctext('Haji Reguler 2027', 896, 270, ft)
# bar navy (tulis ulang teks)
d.rounded_rectangle((149, 585, 1643, 698), 22, fill=NAVY)
ctext('Sama-sama ibadah haji resmi yang diatur Kemenhaj', 896, 615, f(FB, 50), (255, 255, 255))

# 4) tabel perbandingan
L, R = 70, 1722
LBLW = 430
CW = (R - L - LBLW - 30) // 2
cx1 = L + LBLW + 15; cx2 = cx1 + CW + 15
TEAL_H, TEAL_B = (98, 184, 165), (222, 243, 237)
BLUE_H, BLUE_B = (120, 190, 230), (226, 242, 251)
y = 775
d.rounded_rectangle((cx1, y, cx1 + CW, y + 100), 20, fill=TEAL_H, outline=NAVY, width=4)
d.rounded_rectangle((cx2, y, cx2 + CW, y + 100), 20, fill=BLUE_H, outline=NAVY, width=4)
ctext('HAJI KHUSUS', cx1 + CW / 2, y + 22, f(FB, 54))
ctext('HAJI REGULER', cx2 + CW / 2, y + 22, f(FB, 54))
y += 125
rows = [
    ('Penyelenggara', 'PIHK berizin resmi dari pemerintah; daftar, lunas, dan layanan lewat PIHK', 'Diselenggarakan langsung oleh pemerintah'),
    ('Jadwal pelunasan\ntahap 1', '6 November –\n5 Desember 2026', '10 November –\n10 Desember 2026'),
    ('Asumsi kuota 2027', '17.680 jemaah', '203.320 jemaah, termasuk petugas haji daerah dan pembimbing KBIHU'),
]
flbl, fcell = f(FB, 44), f(FM, 43)
for lbl, a, b in rows:
    la = wrap(a, fcell, CW - 60); lb = wrap(b, fcell, CW - 60); ll = wrap(lbl, flbl, LBLW - 50)
    n = max(len(la), len(lb), len(ll)); h = 40 + n * 54
    d.rounded_rectangle((L, y, L + LBLW, y + h), 20, fill=NAVY)
    ty = y + (h - len(ll) * 54) / 2 + 2
    for i, s in enumerate(ll): ctext(s, L + LBLW / 2, ty + i * 54, flbl, (255, 255, 255))
    for cx, lines, bg in ((cx1, la, TEAL_B), (cx2, lb, BLUE_B)):
        d.rounded_rectangle((cx, y, cx + CW, y + h), 20, fill=bg, outline=NAVY, width=4)
        ty = y + (h - len(lines) * 54) / 2
        for i, s in enumerate(lines): ctext(s, cx + CW / 2, ty + i * 54, fcell)
    y += h + 30
# total kuota
d.rounded_rectangle((L, y, R, y + 96), 20, fill=NAVY)
ctext('Asumsi total kuota haji Indonesia 2027: 221.000 jemaah', 896, y + 22, f(FB, 50), (255, 255, 255))
y += 140
# kesamaan
d.rounded_rectangle((L, y, R, y + 190), 26, fill=(255, 255, 255), outline=NAVY, width=4)
ctext('Kesamaannya: sama-sama memakai nomor porsi,', 896, y + 30, f(FB, 52))
ctext('tetap antre, dan mengikuti aturan Kemenhaj', 896, y + 100, f(FB, 52))
y += 240
# tips (balon bicara)
tip = 'Sebelum mendaftar: cek legalitas PIHK, minta penjelasan tertulis soal layanan, dan simpan setiap bukti pembayaran.'
lt = wrap(tip, f(FM, 48), R - L - 120)
h = 50 + len(lt) * 62
d.rounded_rectangle((L, y, R, y + h), 30, fill=(255, 255, 255), outline=NAVY, width=4)
d.polygon([(L + 90, y + h - 4), (L + 60, y + h + 50), (L + 170, y + h - 4)], fill=(255, 255, 255), outline=NAVY)
d.line([(L + 94, y + h - 2), (L + 166, y + h - 2)], fill=(255, 255, 255), width=6)
for i, s in enumerate(lt): ctext(s, 896, y + 28 + i * 62, f(FM, 48))
y += h + 80
print('akhir y', y, 'H', H)
ctext('Janji "berangkat tanpa antre" tidak sesuai aturan.', 896, y, f(FB, 54), (255, 255, 255))
d.text((L, H - 60), 'Sumber: Kemenhaj, haji.go.id', font=f(FR, 32), fill=(235, 245, 245))
im.save('/tmp/ig2/haji-khusus-vs-reguler-2027-perbandingan-full.jpg', quality=92)
out = im.resize((1080, int(H * 1080 / W)), Image.LANCZOS)
out.save('/tmp/ig2/haji-khusus-vs-reguler-2027-perbandingan.jpg', quality=88, optimize=True)
out.resize((540, out.height // 2)).save('/tmp/ig2/prev.jpg', quality=85)
