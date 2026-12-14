"""Menu Travel: postingan terbaru akun Instagram travel umrah/haji, diurutkan yang paling viral, untuk diperiksa
satu per satu sebagai bahan ide video News. Tanpa AI, tanpa login: memakai halaman embed publik Instagram
(instagram.com/<akun>/embed/), yang memuat ±6 postingan terbaru beserta jumlah suka dan komentar.
Yang diambil hanya jadi IDE TOPIK; isi/caption/gambar travel lain tidak untuk disalin.
Data di data/travel.json, gambar mini di data/travel/."""
import datetime as dt
import html
import io
import json
import re
import statistics
import threading
import time
import unicodedata
import urllib.parse
import urllib.request

import konfig
import riset

E_ = html.escape
UA = "Mozilla/5.0"  # UA Chrome lengkap membuat Instagram memberi halaman tanpa data embed
# hanya akun dengan pengikut >= MIN_PENGIKUT (Juragan 9 Des 2026: minimal 20 rb), dicek 9 Des
AKUN_AWAL = ["wipatour", "jejakimani", "hamdantour", "dreamtour.official", "moslemtravel.id", "rawdaumroh", "rahmahtravel.id",
             "ventour_travel", "rabbanitour", "paiumrohtravel", "maktour.id", "fandiegotravel", "almiratravelofficial",
             "hisarglobalindonesia", "arkhanatour", "ebadwisataindonesia", "dewangga.umroh"]
MIN_PENGIKUT = 20_000
# akun travel/komunitas yang isinya KHUSUS BERITA (Juragan 9 Des 2026, contoh nabawigroup): kecil, jadi tanpa batas pengikut;
# jumlah suka kecil/tersembunyi, jadi urutkan "terbaru". Dipilih dari yang aktif dan benar-benar berita (dicek 9 Des).
AKUN_BERITA = ["nabawigroup", "jnews.official", "haji.update"]
POLA_AKUN = re.compile(r"[A-Za-z0-9._]{1,30}")
POLA_KODE = re.compile(r"[A-Za-z0-9_-]{5,20}")
STATUS = {"baru": "belum dicek", "bahan": "layak jadi bahan", "lewat": "dilewati"}
# Klasifikasi isi dari kata kunci (tanpa AI; hanya saran, Juragan yang memutuskan)
KONTAK = re.compile(r"(?i)(hotline|wa\.me|whatsapp|\bwa\b|hubungi|booking|rp ?\d|\bdp\b|cicil|harga|promo|diskon|early ?bird|seat|"
                    r"pendaftaran|daftar (sekarang|di|via)|link (di )?bio|flash sale)")
JUAL = re.compile(r"(?i)(paket|juta|\bjt\b|start (jakarta|dari)|keberangkatan|berangkat (bulan|tgl|tanggal|\d)|"
                  r"jadwal (umroh|umrah|keberangkatan)|kuota (terbatas|tersisa)|(umroh|umrah) \d+ ?hari|hemat|murah|gratis|tiket)")
KEGIATAN = re.compile(r"(?i)(testimoni|keberangkatan jam[a']?ah|jam[a']?ah \w+ (kembali|tiba|berangkat|dapat)|kedatangan tamu|"
                      r"tahun perjalanan|city tour|expo|seminar|wrapped|terima ?kasih atas|sambutan hangat)")
TIPS = re.compile(r"(?i)\b(tips|jangan|cara|panduan|persiapan|persiapkan|siapkan|wajib|sunnah|sunah|doa|zikir|dzikir|larangan|hukum|"
                  r"bolehkah|tahukah|faktanya|ternyata|kesalahan|sebelum|setelah|syarat|bekal|perlengkapan|kesehatan|obat|pakaian|"
                  r"ihram|tawaf|thawaf|multazam|hajar aswad|rukun|adab|keutamaan|fakta|mitos|simak|catat|hikmah|sejarah|kisah|"
                  r"pertama kali|alur)\b")
BERITA = re.compile(r"(?i)\b(aturan|resmi|kementerian|kemenhaj|pemerintah|arab saudi|saudi|ditutup|dibuka|terbaru|kabar|info|"
                    r"informasi|pengumuman|penerbangan|bandara|visa|cuaca|musim dingin|haji 2027|kuota haji|pelunasan|imbauan|"
                    r"diumumkan|ramai dibicarakan|nusuk|biaya (haji|umrah|umroh)|mulai berlaku|sk )\b")
# Topik: Juragan 9 Des 2026 "kriteria news lebih banyak ke umroh"; haji murni (BIPIH, embarkasi, kuota...) tidak jadi bahan awal
NAMA_LEMBAGA = re.compile(r"(?i)(kementerian haji (dan|&) umr[oa]h|kemenhaj|wamenhaj|menhaj|haji (dan|&) umr[oa]h)")
UMRAH = re.compile(r"(?i)(umr[oa]h|tawaf|thawaf|ihram|miqat|masjidil haram|masjid nabawi|madinah|makkah|mekkah|mekah|raudhah|"
                   r"hajar aswad|multazam|hijr ismail|ziarah|muthawif|ppiu|bank garansi|saudia|musim dingin|nusuk)")
HAJI = re.compile(r"(?i)(\bhaji\b|bipih|bpih|embarkasi|pelunasan|arafah|\bmina\b|muzdalifah|wukuf|petugas haji|jemaah haji|jamaah haji)")
TOPIK = {"umrah": "umrah", "haji": "haji", "umum": "umum (Tanah Suci)"}


def _bersih(t):
    """Huruf tebal Unicode jadi biasa (NFKC), tanpa hashtag dan nama lembaga."""
    t = re.sub(r"#\S+", " ", unicodedata.normalize("NFKC", t))
    return NAMA_LEMBAGA.sub(" ", t)


def topik_isi(t):
    """umrah | haji | umum. Kalimat pembuka (160 huruf pertama) menentukan; bila seri, isi keseluruhan."""
    t = _bersih(t)
    hu, hh = len(UMRAH.findall(t[:160])), len(HAJI.findall(t[:160]))
    if hu != hh:
        return "umrah" if hu > hh else "haji"
    u, h = len(UMRAH.findall(t)), len(HAJI.findall(t))
    if u and u >= h:
        return "umrah"
    return "haji" if h else "umum"


ISI = {"tips": "tips", "berita": "berita", "promo": "promo", "lain": "lainnya/kegiatan"}


def jenis_isi(t):
    """tips | berita | promo | lain (testimoni, dokumentasi kegiatan travel, motivasi umum)."""
    t = unicodedata.normalize("NFKC", t)
    k = len({m.group(0).lower() for m in KONTAK.finditer(t)})
    j = len({m.group(0).lower() for m in JUAL.finditer(t)})
    ti, be, ke = len(TIPS.findall(t)), len(BERITA.findall(t)), len(KEGIATAN.findall(t))
    if be >= 2 and be > ti and k <= 2:
        return "berita"
    if k >= 2 or (k >= 1 and j >= 1) or j >= 3:
        return "promo"
    if ke and be < 2:
        return "lain"
    if be and be >= ti:
        return "berita"
    if ti:
        return "tips"
    return "promo" if (k or j) else "lain"


SIMPAN_HARI = 45
status_ambil = {"jalan": False, "pesan": ""}


def data():
    d = konfig.muat("travel.json", {})
    d.setdefault("akun", list(AKUN_AWAL))
    d.setdefault("posting", {})
    d.setdefault("gagal", {})
    d.setdefault("berita", list(AKUN_BERITA))
    d.setdefault("pengikut", {})
    return d


def _lepas(s):
    return s if isinstance(s, str) else ""


def _embed(akun):
    """Postingan dari halaman embed publik. Kembalikan daftar dict mentah."""
    req = urllib.request.Request(f"https://www.instagram.com/{akun}/embed/", headers={"User-Agent": UA, "Accept-Language": "id"})
    with urllib.request.urlopen(req, timeout=40) as r:
        h = r.read(6_000_000).decode("utf-8", "replace")
    m = re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"', h)
    if not m:
        raise ValueError("halaman embed tidak memuat data (akun privat/tidak ada?)")
    j = json.loads(json.loads('"' + m.group(1) + '"'))
    pengikut = j["context"].get("followers_count")
    return [{**g["shortcode_media"], "_pengikut": pengikut if pengikut is not None else _pengikut(h)}
            for g in j["context"].get("graphql_media", []) if g.get("shortcode_media")]


def _pengikut(h):
    m = re.search(r'followers_count\\?":(\d+)', h)
    return int(m.group(1)) if m else None


def _gambar_mini(kode, url):
    """Simpan gambar mini lokal (tautan Instagram kedaluwarsa). Gagal = tanpa gambar."""
    try:
        u = urllib.parse.urlsplit(url)
        host = (u.hostname or "").lower()
        if u.scheme != "https" or not (host.endswith(".fbcdn.net") or host.endswith(".cdninstagram.com")):
            return False
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            mentah = r.read(4_000_000)
        try:
            from PIL import Image
            g = Image.open(io.BytesIO(mentah)).convert("RGB")
            g.thumbnail((420, 420))
            b = io.BytesIO()
            g.save(b, "JPEG", quality=72)
            mentah = b.getvalue()
        except Exception:
            pass
        with open(konfig.jalur("travel", kode + ".jpg"), "wb") as fh:
            fh.write(mentah)
        return True
    except Exception:
        return False


def _rapikan(akun, s, kelompok="travel"):
    cap = ((s.get("edge_media_to_caption") or {}).get("edges") or [{}])[0].get("node", {}).get("text", "")
    kode = str(s.get("shortcode") or "")
    if not POLA_KODE.fullmatch(kode):
        return None
    jenis = {"GraphVideo": "video", "GraphSidecar": "carousel"}.get(s.get("__typename"), "foto")
    return {"akun": akun, "kelompok": kelompok, "kode": kode, "jenis": jenis, "teks": _lepas(cap).strip(),
            "suka": int((s.get("edge_liked_by") or {}).get("count") or 0),
            "komentar": int((s.get("edge_media_to_comment") or {}).get("count") or 0),
            "waktu": int(s.get("taken_at_timestamp") or 0), "gambar": s.get("display_url") or "", "pengikut": s.get("_pengikut")}


def perbarui(ambil=_embed, jeda=2.0):
    """Ambil ulang semua akun. Status/catatan per postingan dipertahankan. Kembali: (jumlah postingan baru, gagal)."""
    baru = 0
    d0 = data()
    hasil, gagal, pengikut = {}, {}, {}
    for i, (akun, kel) in enumerate([(a, "travel") for a in d0["akun"]] + [(a, "berita") for a in d0["berita"]]):
        if i and jeda:
            time.sleep(jeda)
        try:
            for s in ambil(akun):
                p = _rapikan(akun, s, kel)
                if p:
                    hasil[p["kode"]] = p
                    if p["pengikut"] is not None:
                        pengikut[akun] = p["pengikut"]
        except Exception as e:
            gagal[akun] = konfig.samarkan(e)[:120]
    hasil = {k: p for k, p in hasil.items() if p["kelompok"] == "berita" or pengikut.get(p["akun"], MIN_PENGIKUT) >= MIN_PENGIKUT}  # pengikut tak terbaca = dipertahankan
    for kode, p in hasil.items():
        if not data()["posting"].get(kode) and p["gambar"]:
            p["ada_gambar"] = _gambar_mini(kode, p["gambar"])
        p.pop("gambar", None)
        p.pop("pengikut", None)
    batas = time.time() - SIMPAN_HARI * 86400
    with konfig.kunci_data:
        d = data()
        for kode, p in hasil.items():
            lama = d["posting"].get(kode)
            if lama:
                lama.update({k: p[k] for k in ("teks", "suka", "komentar", "jenis", "kelompok")})
            else:
                d["posting"][kode] = {**p, "ada_gambar": p.get("ada_gambar", False), "status": "baru", "catatan": ""}
                baru += 1
        d["posting"] = {k: v for k, v in d["posting"].items() if v["status"] == "bahan" or v["waktu"] >= batas}
        d["gagal"] = {**gagal, **{a: f"pengikut {n:,} < {MIN_PENGIKUT:,}; tidak ditampilkan" for a, n in pengikut.items() if n < MIN_PENGIKUT and a in d0["akun"]}}
        d["pengikut"].update(pengikut)
        d["diperbarui"] = konfig.kini().isoformat(timespec="seconds")
        konfig.simpan("travel.json", d)
    return baru, gagal


def _latar():
    try:
        baru, gagal = perbarui()
        status_ambil["pesan"] = f"{baru} postingan baru" + (f"; gagal: {', '.join(gagal)}" if gagal else "")
    except Exception as e:
        status_ambil["pesan"] = "Gagal: " + konfig.samarkan(e)[:150]
    finally:
        status_ambil["jalan"] = False


def mulai_perbarui():
    with konfig.kunci_data:
        if status_ambil["jalan"]:
            raise ValueError("Pembaruan sedang berjalan")
        status_ambil.update(jalan=True, pesan="")
    threading.Thread(target=_latar, daemon=True).start()


def aksi_akun(f):
    nama = (f.get("akun") or "").strip().lstrip("@").lower()
    nama = re.sub(r"^https?://(www\.)?instagram\.com/", "", nama).split("/")[0].split("?")[0]
    if not POLA_AKUN.fullmatch(nama):
        raise ValueError("Nama akun Instagram tidak sah")
    with konfig.kunci_data:
        d = data()
        if f.get("hapus") == "1":
            d["akun"] = [a for a in d["akun"] if a != nama]
            d["berita"] = [a for a in d["berita"] if a != nama]
            d["posting"] = {k: v for k, v in d["posting"].items() if v["akun"] != nama or v["status"] == "bahan"}
        elif nama not in d["akun"] + d["berita"]:
            d["berita" if f.get("kelompok") == "berita" else "akun"].append(nama)
        konfig.simpan("travel.json", d)
    return nama


def aksi(kode, nama, f):
    if not POLA_KODE.fullmatch(kode):
        raise ValueError("Postingan tidak dikenal")
    with konfig.kunci_data:
        d = data()
        p = d["posting"].get(kode)
        if not p:
            raise ValueError("Postingan tidak ditemukan")
        if nama in STATUS:
            p["status"] = nama
        if "catatan" in f:
            p["catatan"] = f["catatan"].replace("\r\n", "\n").strip()[:500]
        konfig.simpan("travel.json", d)


def gambar(kode):
    if not POLA_KODE.fullmatch(kode):
        return None
    try:
        with open(konfig.jalur("travel", kode + ".jpg"), "rb") as fh:
            return fh.read()
    except FileNotFoundError:
        return None


def _skor(posting):
    """Rasio suka terhadap median suka akunnya (butuh ≥3 postingan; selain itu 1.0)."""
    per = {}
    for p in posting.values():
        per.setdefault(p["akun"], []).append(p["suka"])
    med = {a: statistics.median(v) for a, v in per.items() if len(v) >= 3}
    return {k: round(p["suka"] / med[p["akun"]], 1) if med.get(p["akun"]) else 1.0 for k, p in posting.items()}


def _sudah_terbit(p, token_terbit):
    """token_terbit: token judul artikel terbit, dihitung SEKALI per halaman (dulu diurai ulang per postingan: 4,7 dtk)."""
    t = riset.token(p["teks"][:300])
    return any(riset.mirip(t, x) for x in token_terbit) if len(t) >= 4 else False


def _topik_cocok(t, pilih):
    return pilih == "semua" or t == pilih or (pilih == "umrah" and t == "umum")


def _isi_cocok(j, pilih):
    return pilih == "semua" or j == pilih or (pilih == "tb" and j in ("tips", "berita"))


def _rb(n):
    if not n:
        return ""
    return f' <span class="m">{n} pengikut</span>' if n < 1000 else f' <span class="m">{n / 1000:.1f} rb</span>' if n < 10000 else f' <span class="m">{n / 1000:.0f} rb</span>'


def _opsi(pilihan, aktif, semua):
    o = f'<option value="">{E_(semua)}</option>' if semua else ""
    return o + "".join(f'<option value="{E_(k)}"{" selected" if k == aktif else ""}>{E_(v)}</option>' for k, v in pilihan)


def halaman(q):
    """(isi, detik segar otomatis)"""
    d = data()
    skor = _skor(d["posting"])
    st, akun, jenis, urut = q.get("status", ""), q.get("akun", ""), q.get("jenis", ""), q.get("urut", "")
    kelompok = q.get("kelompok", "")
    urut = urut or ("baru" if kelompok == "berita" else "viral")
    isi = q.get("isi") or "tb"
    topik = q.get("topik") or "umrah"  # awal: umrah (+umum); haji murni disembunyikan  # tb = tips + berita (awal), atau tips/berita/promo/lain/semua
    terbit = [riset.token(x["judul"]) for x in konfig.muat("terbit.json", [])]
    baris, tersembunyi, ix = [], 0, riset.IndeksDraf()
    for k, p in d["posting"].items():
        kel = p.get("kelompok", "travel")
        if kelompok and kel != kelompok:
            continue
        if kel == "travel" and d["pengikut"].get(p["akun"], MIN_PENGIKUT) < MIN_PENGIKUT:
            continue
        if (st and p["status"] != st) or (not st and p["status"] == "lewat") or (akun and p["akun"] != akun) \
                or (jenis and p["jenis"] != jenis) or not _isi_cocok(jenis_isi(p["teks"]), isi) \
                or not _topik_cocok(topik_isi(p["teks"]), topik):
            continue
        if ix.cocok(riset.token(p["teks"][:300])):  # topiknya sudah jadi draf: jangan ditawarkan lagi (Juragan 14 Des 2026)
            tersembunyi += 1
            continue
        baris.append((k, p))
    baris.sort(key=lambda b: (-skor[b[0]], -b[1]["suka"]) if urut == "viral" else
               (-b[1]["suka"],) if urut == "suka" else (-b[1]["waktu"],))
    jalan = status_ambil["jalan"]
    tgl = d.get("diperbarui", "")[:16].replace("T", " ") or "belum pernah"
    o = ['<div class="k"><form method="post" action="/travel/perbarui" style="display:inline">'
         f'<button class="ya"{" disabled" if jalan else ""}>{"Sedang mengambil (±1 menit)…" if jalan else "Perbarui sekarang"}</button></form>'
         f'<span class="m"> Terakhir: {E_(tgl)} WIB · {len(d["posting"])} postingan dari {len(d["akun"])} travel (pengikut minimal {MIN_PENGIKUT // 1000} rb) + {len(d["berita"])} akun berita</span>'
         + (f'<p class="m">{E_(status_ambil["pesan"])}</p>' if status_ambil["pesan"] else "")
         + ("".join(f'<p class="m">@{E_(a)}: {E_(e)}</p>' for a, e in d["gagal"].items()))
         + '<div class="m">Sumber: halaman publik Instagram, tanpa login; hanya ±6 postingan terbaru per akun. '
           'Jadikan IDE topik saja, jangan salin caption atau gambar travel lain.'
         + (f' {tersembunyi} postingan disembunyikan karena topiknya sudah jadi draf.' if tersembunyi else '') + '</div></div>']
    def _chip(a):
        return (f'<form method="post" action="/travel/akun" style="display:inline"><input type="hidden" name="akun" value="{E_(a)}">'
                f'<input type="hidden" name="hapus" value="1"><a href="https://www.instagram.com/{E_(a)}/" target="_blank" '
                f'rel="noopener noreferrer">@{E_(a)}</a>{_rb(d["pengikut"].get(a))}<button class="l" data-tanya="Berhenti memantau @{E_(a)}?">×</button></form> ')
    o.append('<details class="k"><summary><b>Akun yang dipantau</b></summary><p class="m">Travel (pengikut minimal 20 rb)</p>'
             + "".join(_chip(a) for a in d["akun"])
             + '<p class="m">Akun berita (khusus berita, tanpa batas pengikut; suka kecil, urutkan Terbaru)</p>'
             + "".join(_chip(a) for a in d["berita"])
             + '<form method="post" action="/travel/akun"><input type="text" name="akun" placeholder="Tambah akun: @nama atau tautan Instagram">'
               '<select name="kelompok"><option value="">Kelompok travel (min 20 rb)</option><option value="berita">Kelompok akun berita</option></select>'
               '<button class="ya">Tambah</button></form></details>')
    o.append('<form class="k" method="get" action="/travel">'
             f'<select name="status">{_opsi([(k, v) for k, v in STATUS.items()], st, "Belum dilewati")}</select>'
             f'<select name="kelompok">{_opsi([("travel", "Travel besar"), ("berita", "Akun berita")], kelompok, "Semua kelompok")}</select>'
             f'<select name="akun">{_opsi([(a, "@" + a) for a in d["akun"] + d["berita"]], akun, "Semua akun")}</select>'
             f'<select name="jenis">{_opsi([("video", "Video/Reel"), ("carousel", "Carousel"), ("foto", "Foto")], jenis, "Semua jenis")}</select>'
             f'<select name="urut">{_opsi([("viral", "Paling viral (vs rata-rata akun)"), ("suka", "Suka terbanyak"), ("baru", "Terbaru")], urut, "")}</select>'
             f'<select name="topik">{_opsi([("umrah", "Topik umrah"), ("haji", "Topik haji"), ("semua", "Umrah + haji")], topik, "")}</select>'
             f'<select name="isi">{_opsi([("tb", "Tips & berita"), ("tips", "Tips saja"), ("berita", "Berita saja"), ("promo", "Promo"), ("lain", "Lainnya/kegiatan"), ("semua", "Semua isi")], isi, "")}</select>'
             f'<button class="ya">Tampilkan</button> <a href="/travel">Reset</a><div class="m">{len(baris)} postingan</div></form>')
    for k, p in baris:
        r = skor[k]
        tz = konfig.kini().tzinfo
        waktu = dt.datetime.fromtimestamp(p["waktu"], tz).strftime("%d/%m %H:%M") if p["waktu"] else ""
        url = f"https://www.instagram.com/p/{k}/"
        ada = _sudah_terbit(p, terbit)
        gbr = f'<a href="{url}" target="_blank" rel="noopener noreferrer"><img src="/travel-gambar?k={k}" alt="" loading="lazy" style="width:110px;height:110px;object-fit:cover"></a>' if p.get("ada_gambar") else ""
        teks = p["teks"] or "(tanpa teks)"
        pendek = E_(teks[:260]) + ("…" if len(teks) > 260 else "")
        o.append('<div class="k"><div class="baris">' + gbr + '<div>'
                 f'<span class="t {"g" if p["status"] == "bahan" else "y" if p["status"] == "baru" else ""}">{STATUS[p["status"]]}</span>'
                 + ('<span class="t g">akun berita</span>' if p.get("kelompok") == "berita"
                    else f'<span class="t r">viral {r}×</span>' if r >= 2 else f'<span class="t">{r}× rata-rata</span>')
                 + f'<span class="t">{E_(p["jenis"])}</span>'
                 + f'<span class="t {"g" if topik_isi(p["teks"]) == "umrah" else ""}">{TOPIK[topik_isi(p["teks"])]}</span>'
                 + f'<span class="t {"g" if jenis_isi(p["teks"]) in ("tips", "berita") else ""}">{ISI[jenis_isi(p["teks"])]}</span>'
                 + ('<span class="t y">topik mirip sudah terbit</span>' if ada else "")
                 + f'<div class="m"><b>@{E_(p["akun"])}</b>{_rb(d["pengikut"].get(p["akun"]))} · {waktu} · {p["suka"]:,} suka · {p["komentar"]:,} komentar · '
                   f'<a href="{url}" target="_blank" rel="noopener noreferrer">buka di Instagram</a></div></div></div>'
                 + f'<p>{pendek}</p>'
                 + (f'<details><summary class="m">Caption lengkap</summary><p>{E_(teks).replace(chr(10), "<br>")}</p></details>' if len(teks) > 260 else "")
                 + f'<form method="post" action="/travel/{k}/catat"><input type="text" name="catatan" value="{E_(p["catatan"])}" '
                   'placeholder="Catatan ide video (opsional)" maxlength="500">'
                 + "".join(f'<button class="{"ya" if n == "bahan" else "l"}" formaction="/travel/{k}/{n}">{t}</button>'
                           for n, t in (("bahan", "Layak jadi bahan"), ("lewat", "Lewati"), ("baru", "Kembalikan")) if n != p["status"])
                 + '<button class="l">Simpan catatan</button></form></div>')
    if not baris:
        o.append('<div class="k m">Belum ada postingan. Tekan "Perbarui sekarang".</div>')
    return "".join(o), 8 if jalan else 0
