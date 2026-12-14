"""Menu Bank: daftar judul konten travel umroh/haji pesaing (web + Instagram) sebagai BAHAN IDE TOPIK.
Hanya judul + tautan; isi, caption, dan gambar mereka tidak boleh disalin. Tanpa AI. Data di data/bank-konten.json."""
import hashlib
import html
import urllib.parse

import konfig
import riset

E_ = html.escape
PER_HAL = 40


def data():
    return konfig.muat("bank-konten.json", {"baris": []})["baris"]


def kid(url):
    return hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]


def status():
    return konfig.muat("bank-status.json", {})


def ubah(id_, aksi):
    """aksi: tambah | buang | baru (batalkan/pulihkan). Hanya id yang ada di bank yang diterima."""
    if aksi not in ("tambah", "buang", "baru") or id_ not in {kid(r["url"]) for r in data()}:
        raise ValueError("Permintaan tidak dikenal")
    with konfig.kunci_data:
        st = status()
        if aksi == "baru":
            st.pop(id_, None)
        else:
            st[id_] = aksi
        konfig.simpan("bank-status.json", st)


SKRIP = """
document.addEventListener('click',function(e){var b=e.target.closest('[data-bank]');if(!b)return;
e.preventDefault();var r=b.closest('.s');r.querySelectorAll('button').forEach(function(x){x.disabled=true});
fetch('/bank/aksi',{method:'POST',redirect:'manual',body:new URLSearchParams({id:b.dataset.id,aksi:b.dataset.bank})}).then(function(h){
if(h.type!=='opaqueredirect'&&!h.ok)throw 0;var a=b.dataset.bank;
if(a==='tambah'){r.querySelector('.aksi').innerHTML='<span class="t g">ditambahkan</span>';}else{r.remove();}
}).catch(function(){r.querySelectorAll('button').forEach(function(x){x.disabled=false});alert('Gagal; coba lagi')});});
"""


def _opsi(nilai, pilihan, semua):
    o = [f'<option value="">{semua}</option>']
    for p in pilihan:
        o.append(f'<option value="{E_(p)}"{" selected" if p == nilai else ""}>{E_(p)}</option>')
    return "".join(o)


def halaman(q):
    baris = data()
    kata = (q.get("q") or "").strip().lower()
    topik, kat, sumber, nama = q.get("topik", ""), q.get("kat", ""), q.get("sumber", ""), q.get("nama", "")
    st_f = q.get("status", "")  # "" = semua kecuali dibuang; tambah; buang
    st = status()
    hal = int(q["hal"]) if q.get("hal", "").isdigit() else 0
    cocok = [r for r in baris
             if ((st.get(kid(r["url"])) == st_f) if st_f else (st.get(kid(r["url"])) != "buang"))
             and (not topik or r["topik"] == topik) and (not kat or r["kategori"] == kat)
             and (not sumber or r["sumber"] == sumber) and (not nama or r["nama"] == nama)
             and (not kata or all(k in (r["judul"] + " " + r["nama"]).lower() for k in kata.split()))]
    tersembunyi = 0
    if st_f != "buang":  # topik yang sudah jadi draf tidak ditawarkan lagi (Juragan 14 Des 2026)
        ix = riset.IndeksDraf()
        sisa = [r for r in cocok if not ix.cocok(riset.token(r["judul"]))]
        tersembunyi, cocok = len(cocok) - len(sisa), sisa
    kats = sorted({r["kategori"] for r in baris})
    namas = sorted({r["nama"] for r in baris}, key=str.lower)
    o = ['<div class="k"><b>Bank Konten</b> <span class="m">%d judul dari travel pesaing · hanya IDE TOPIK, '
         'tulisan dan gambarnya tetap buatan sendiri</span>'
         '<form method="get" action="/bank">'
         '<input type="text" name="q" value="%s" placeholder="Cari judul atau travel">'
         '<select name="topik">%s</select><select name="kat">%s</select>'
         '<select name="sumber">%s</select><select name="nama">%s</select><select name="status">%s</select>'
         '<button class="ya">Cari</button> <a class="b l" href="/bank">Atur ulang</a></form></div>'
         % (len(baris), E_(kata), _opsi(topik, ["umroh", "haji"], "Umroh + haji"), _opsi(kat, kats, "Semua kategori"),
            _opsi(sumber, ["web", "instagram"], "Web + Instagram"), _opsi(nama, namas, "Semua travel/akun"),
            '<option value="">Belum dibuang</option><option value="tambah"%s>Ditambahkan (%d)</option><option value="buang"%s>Dibuang (%d)</option>'
            % (" selected" if st_f == "tambah" else "", sum(v == "tambah" for v in st.values()),
               " selected" if st_f == "buang" else "", sum(v == "buang" for v in st.values())))]
    total = len(cocok)
    awal = hal * PER_HAL
    o.append(f'<div class="m">{total} judul cocok · halaman {hal + 1} dari {max(1, -(-total // PER_HAL))}{f" · {tersembunyi} disembunyikan (topiknya sudah jadi draf)" if tersembunyi else ""}</div><div class="k">')
    for r in cocok[awal:awal + PER_HAL]:
        ig = '<span class="t y">IG</span>' if r["sumber"] == "instagram" else ""
        i = kid(r["url"])
        ada = st.get(i)
        if ada == "buang":
            tombol = f'<button class="l" data-bank="baru" data-id="{i}">Pulihkan</button>'
        elif ada == "tambah":
            tombol = (f'<span class="t g">ditambahkan</span> <button class="l" data-bank="baru" data-id="{i}">Batalkan</button> '
                      f'<button class="no" data-bank="buang" data-id="{i}">Buang</button>')
        else:
            tombol = (f'<button class="ya" data-bank="tambah" data-id="{i}">Tambahkan</button> '
                      f'<button class="no" data-bank="buang" data-id="{i}">Buang</button>')
        o.append(f'<div class="s"><label class="p"><span><a href="{E_(r["url"])}" target="_blank" rel="noopener noreferrer">{E_(r["judul"])}</a><br>'
                 f'<span class="m">{ig}<span class="t">{E_(r["topik"])}</span><span class="t g">{E_(r["kategori"])}</span> {E_(r["nama"])}</span></span></label>'
                 f'<div class="m aksi">{tombol}</div></div>')
    if not total:
        o.append('<span class="m">Tidak ada yang cocok.</span>')
    o.append("</div>")

    def tautan(h, teks):
        p = {k: v for k, v in q.items() if k in ("q", "topik", "kat", "sumber", "nama", "status") and v}
        p["hal"] = h
        return f'<a class="b l" href="/bank?{urllib.parse.urlencode(p)}">{teks}</a>'
    nav = (tautan(hal - 1, "« Sebelumnya") if hal > 0 else "") + (tautan(hal + 1, "Berikutnya »") if awal + PER_HAL < total else "")
    return "".join(o) + (f'<div class="k">{nav}</div>' if nav else ""), 0
