"""Sebar ulang foto bawaan stok agar tak berulang berdekatan dan sesuai topik (Juragan 12 Des). Pakai: foto_sebar.py [--terap]"""
import os,re,sys,tempfile,json
sys.path.insert(0,"/home/khaeruddien/elharamain-news/web-redaksi")
import konfig,foto,terbit
TERAP="--terap" in sys.argv
JARAK=10  # foto sama tidak boleh muncul dalam 10 artikel berurutan
d=konfig.semua_draf()
kini=konfig.kini().strftime("%Y-%m-%dT%H:%M")
baris=sorted([x for x in d.values() if x['status']=='terkirim' and x.get('jadwal') and x.get('jadwal')>='2026-12-11T12:00'],key=lambda x:x['jadwal'])
semua=[k for k in foto.katalog() if k.startswith("stok:envato")]
def haji_murni(x):
    t=f"{x.get('judul','')} {x.get('excerpt','')}".lower()
    return bool(re.search(r"\bhaji\b",t)) and x['kategori']!="Tips Umroh" and not re.search(r"\bumrah\b|\bumroh\b|masjidil haram|ka.?bah|\bnabawi\b|\bmadinah\b|\bmakkah\b|\bmekah\b|\braudhah\b",t)
def kandidat(x):
    t=f"{x.get('judul','')} {x.get('excerpt','')}".lower()
    if haji_murni(x): pola=[foto.ARMUZNA]
    else:
        pola=[]
        for p,f in foto.SARAN:
            if re.search(p,t): pola.append(f)
        pola.append(foto.UMUM)
    out=[]
    for grup in pola:
        for c in grup:
            for k in semua:
                if os.path.basename(k).startswith(c) and k not in out: out.append(k)
    if not haji_murni(x):
        out+= [k for k in semua if 'haji-armuzna' not in k and k not in out and not k.endswith('ditolak')]
    return [k for k in out if '/ditolak/' not in k]
hasil=[]
for i,x in enumerate(baris):
    f=x.get('foto') or ''
    hasil.append(f)
ubah={}
for i,x in enumerate(baris):
    if x['kategori']=="Kegiatan" or not (x.get('foto') or '').startswith("stok:envato"): continue
    if x['jadwal']<=kini: continue  # yang sudah tayang tak disentuh
    tetangga=set(hasil[max(0,i-JARAK):i]+hasil[i+1:i+1+JARAK])
    if hasil[i] in tetangga or (haji_murni(x)==False and 'haji-armuzna' in hasil[i]):
        for k in kandidat(x):
            if k not in tetangga:
                hasil[i]=k; ubah[x['id']]=k; break
print("diubah:",len(ubah))
for did,k in ubah.items():
    x=d[did]; print(did,x['jadwal'][5:16],x['judul'][:55],"|",(x['foto'] or '').split('/')[-1],"->",k.split('/')[-1])
if TERAP:
    cache={}
    for y in d.values():
        if y.get('media_id') and y.get('media_foto'): cache[y['media_foto']]=y['media_id']
    for did,k in ubah.items():
        x=d[did]
        if k not in cache:
            with tempfile.TemporaryDirectory() as tmp:
                b=os.path.join(tmp,"foto.jpg"); open(b,"wb").write(foto.siapkan(k))
                cache[k]=terbit._panggil("media.create",{"file":b,"title":x['judul'],"alt_text":x['judul']})["data"]["id"]
        terbit._panggil("posts.update",{"id":int(x['post_id']),"featured_media":cache[k]})
        with konfig.kunci_data:
            dd=konfig.semua_draf(); dd[did].update(foto=k,media_id=cache[k],media_foto=k); konfig.simpan("draf.json",dd)
    print("terapan")
