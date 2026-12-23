"""Foto: hanya stok repo yang jelas haknya (Envato berlisensi, paspor milik Juragan) dan unggahan Juragan."""
import collections
import datetime as dt
import hashlib
import io
import os
import re

from PIL import Image, ImageOps

import konfig

STOK = os.path.join(konfig.REPO, "stok")
Image.MAX_IMAGE_PIXELS = 60_000_000

# (pola pada judul+excerpt, berkas stok yang subjeknya cocok)
SARAN = [
    # stok sebar (Drive/IG/FB milik sendiri + Pexels/Unsplash/Pixabay), dicocokkan lewat kolom "subjek" katalog
    (r"\bmesir\b|piramida|\bnil\b|kairo|giza", ["mesir-"]),
    (r"turki|istanbul|cappadocia|kapadokia|bursa|\bbalon\b", ["turki-"]),
    (r"dubai|emirat", ["dubai-"]),
    (r"aqsa|aqsha|yerusalem|palestina|laut mati|yordania|\bpetra\b", ["aqsa-", "laut-mati"]),
    (r"kereta|haramain express|bandara|pesawat|penerbangan|maskapai|transit", ["kereta-haramain", "bandara-"]),
    (r"\bhotel\b|penginapan|akomodasi|\blobi\b", ["hotel-"]),
    (r"tha.?if|jabal nur|gua hira|jeddah|jedah", ["thaif-", "makkah-"]),
    (r"paspor|\bvisa\b|dokumen", ["paspor", "koper-paspor"]),
    (r"\bhalal\b|kuliner|makanan|restoran", ["halal-", "kurma-"]),
    (r"\briyal\b|\bkurs\b|uang saku", ["riyal-saudi"]),
    (r"\bzakat\b", ["zakat-fitrah"]),
    (r"\binfak\b|\bsedekah\b|\bwakaf\b", ["pemuda-peci", "keluarga-indonesia"]),
    (r"\bkurma\b", ["kurma-hitam", "kurma-"]),
    (r"\bquba\b", ["masjid-quba"]),
    (r"\buhud\b", ["bukit-pemanah", "uhud-"]),
    (r"\bkiswah\b|pintu ka.?bah|hajar aswad", ["kabah-dekat"]),
    (r"\bkoper\b|\bbagasi\b|barang bawaan|perlengkapan", ["perempuan-hijab-mengemas", "pasangan-ihram"]),
    (r"\blansia\b|kursi roda|disabilitas", ["nabawi-jemaah-kursi-roda", "lansia-mukena"]),
    (r"\braudhah\b|\bnabawi\b|\bmadinah\b", ["nabawi-kubah-hijau", "nabawi-dalam"]),
    (r"\btawaf\b|masjidil haram|ka.?bah", ["kabah-tawaf", "masjidil-haram-malam"]),
    (r"\bmakkah\b|\bmekah\b", ["makkah-menara-jam", "masjidil-haram-malam"]),
    (r"\bihram\b|\bmiqat\b|\bdoa\b|\bmanasik\b", ["jemaah-ihram-buku-doa"]),
    (r"\bsha?lat\b|\bsujud\b|\btahajud\b", ["sujud-karpet"]),
    (r"\bquran\b|qur.an|\btadarus\b", ["jemaah-mengaji", "alquran-rehal", "alquran-"]),
    (r"\bumrah\b|\bumroh\b", ["kabah-tawaf", "masjidil-haram-malam", "pasangan-ihram"]),
]
ARMUZNA = ["jabal-rahmah", "tenda-mina"]
TOPIK_MANASIK = re.compile(r"manasik")  # Elharamain punya manasik sendiri: foto manasik Elharamain boleh (Juragan 13 Des 2026)
ELHARAMAIN = re.compile(r"elharamain")  # haji menyangkut Elharamain -> gambar haji Elharamain (Juragan 13 Des 17:5x)
TOPIK_ARMUZNA = re.compile(r"arafah|wukuf|armuzna|\bmina\b|muzdalifah|jumrah|mabit|tenda haji|puncak haji")
UMUM = ["masjidil-haram-malam", "kabah-tawaf", "nabawi-kubah-hijau", "makkah-menara-jam", "nabawi-dalam",
        "jemaah-ihram-buku-doa", "sujud-karpet", "jemaah-mengaji", "alquran-rehal", "pemuda-indonesia",
        "jemaah-perempuan-abaya", "masjidil-haram-", "masjid-nabawi-"]


_KAT = {"sidik": None, "isi": None}


def _sidik_katalog():
    out = []
    for j in (os.path.join(STOK, "envato", "MANIFEST.md"), konfig.jalur("foto.json")):
        try:
            out.append(os.path.getmtime(j))
        except OSError:
            out.append(None)
    return tuple(out)


def katalog():
    """Katalog dengan cache (dibangun ulang hanya bila foto.json/MANIFEST berubah): halaman Redaksi memanggilnya ribuan kali."""
    sidik = _sidik_katalog()
    if _KAT["sidik"] != sidik or _KAT["isi"] is None:
        _KAT["isi"], _KAT["sidik"] = _bangun_katalog(), sidik
    return _KAT["isi"]


def _bangun_katalog():
    """{kunci: {judul, saran}} dari stok repo dan unggahan."""
    hasil = {}
    try:
        with open(os.path.join(STOK, "envato", "MANIFEST.md"), encoding="utf-8") as fh:
            for baris in fh:
                k = [x.strip() for x in baris.strip().strip("|").split("|")]
                if len(k) >= 9 and k[0].isdigit() and os.path.isfile(os.path.join(STOK, "envato", k[1])):
                    hasil[f"stok:envato/{k[1]}"] = {"judul": k[6], "saran": k[8]}
    except FileNotFoundError:
        pass
    nama = "paspor/paspor-republik-indonesia-halaman-dalam-terbuka.jpg"
    if os.path.isfile(os.path.join(STOK, nama)):
        hasil[f"stok:{nama}"] = {"judul": "Paspor RI halaman dalam terbuka (milik Elharamain)",
                                 "saran": "Pelengkap artikel paspor/visa/dokumen; bukan gambar utama artikel haji"}
    for u in konfig.muat("foto.json", []):
        if u.get("tolak"):  # dicabut (mis. sumber acuan dari kompetitor): tidak muncul di katalog, berkas dibiarkan
            continue
        hasil[f"unggah:{u['berkas']}"] = {"judul": u["keterangan"],
                                        "saran": u.get("saran") or ("Album Drive" if u.get("album") else "Unggahan Anda"),
                                        "asli": u.get("asli"), "ai": u.get("ai"), "album": u.get("album"), "drive": u.get("drive"),
                                        "stok": bool(u.get("stok")), "subjek": u.get("subjek") or "", "kredit": u.get("kredit")}
    return hasil


def berkas(kunci):
    """Jalur berkas untuk kunci yang ada di katalog; None bila tidak dikenal."""
    if kunci not in katalog():
        return None
    jenis, nama = kunci.split(":", 1)
    return os.path.join(STOK, nama) if jenis == "stok" else konfig.jalur("foto", nama)


_HASH = {}
_JALUR_HASH = {}


def _dhash(kunci):
    """Sidik visual 64-bit (dHash) agar foto yang TAMPAK sama (adegan sama, berkas beda) dikenali; None bila tak terbaca."""
    j = _JALUR_HASH.get(kunci)
    if j is None:
        jenis, _, nama = kunci.partition(":")
        j = os.path.join(STOK, nama) if jenis == "stok" else konfig.jalur("foto", nama) if jenis == "unggah" else ""
        _JALUR_HASH[kunci] = j  # konfig.jalur membuat folder tiap panggilan: jangan ulang ribuan kali
    if not j:
        return None
    try:
        t = os.path.getmtime(j)
        if _HASH.get(kunci, (None,))[0] == t:
            return _HASH[kunci][1]
        g = Image.open(j)
        g.draft("L", (128, 128))
        g = ImageOps.exif_transpose(g).convert("L").resize((9, 8))
        px = list(g.getdata())
        h = 0
        for y in range(8):
            for x in range(8):
                h = (h << 1) | (px[y * 9 + x] > px[y * 9 + x + 1])
        _HASH[kunci] = (t, h)
        return h
    except Exception:
        return None


def _keluarga(kunci, kat):
    """Keluarga adegan dari 'subjek' katalog (3 kata pertama), mis. nabawi-kubah-hijau-senja(-ungu/-tiang) = satu adegan."""
    sub = (kat.get(kunci) or {}).get("subjek") or ""
    return "-".join(sub.split("-")[:4]) if sub.count("-") >= 3 else ""


def mirip(a, b, jarak=14, kat=None):
    """True bila dua foto tampak sama: kunci sama, satu keluarga adegan (subjek), atau sidik visual dHash dekat."""
    if a == b:
        return True
    kat = kat if kat is not None else katalog()
    ka, kb = _keluarga(a, kat), _keluarga(b, kat)
    if ka and ka == kb:
        return True
    ha, hb = _dhash(a), _dhash(b)
    if ha is None or hb is None:
        return False
    if any(bin(h).count("1") < 8 for h in (ha, hb)):  # gambar polos/datar: sidik tak bermakna
        return False
    return bin(ha ^ hb).count("1") <= jarak


def baru_dipakai(kecuali=None):
    batas = konfig.kini() - dt.timedelta(days=7)
    return {d["foto"] for i, d in konfig.semua_draf_baca().items()
            if i != kecuali and d.get("foto") and d.get("status") not in ("ditolak", "ditolak_ai", "gagal")
            and dt.datetime.fromisoformat(d["dibuat"]) > batas}


def sarankan(d):
    """Saran foto: subjek yang cocok, lalu foto umum; bila semua sudah dipakai < 7 hari: None (tidak ada pemakaian ulang)."""
    if d["kategori"] == "Kegiatan":
        return None
    teks = f"{d.get('judul', '')} {d.get('excerpt', '')}".lower()
    kat = katalog()
    # foto asli Elharamain (rombongan/kegiatan sendiri) hanya untuk artikel yang menyangkut Elharamain (Juragan: non-Elharamain pakai foto Makkah/Madinah umum)
    semua = [k for k, v in kat.items() if (k.startswith("stok:") or v.get("stok")) and not ai_lama(k, kat) and (ELHARAMAIN.search(teks) or (TOPIK_MANASIK.search(teks) and "manasik" in (v.get("subjek") or "")) or (not v.get("asli") and "rombongan" not in (v.get("subjek") or "")))]

    def cocok(k, c):
        return os.path.basename(k).startswith(c) or (kat[k].get("subjek") or "").startswith(c)
    if (re.search(r"\bhaji\b", teks) and d["kategori"] != "Tips Umroh" and (ELHARAMAIN.search(teks) or TOPIK_ARMUZNA.search(teks))):
        # Juragan 13 Des 17:5x: gambar haji (Armuzna) HANYA untuk artikel haji Elharamain atau topik Armuzna;
        # artikel haji non-Elharamain cukup foto Makkah/Madinah lewat jalur umum di bawah
        urutan = [ARMUZNA]
    else:
        # artikel haji non-Elharamain: langsung foto Makkah/Madinah (UMUM), tanpa mencari foto topikal (Juragan 13 Des 17:5x)
        haji = bool(re.search(r"\bhaji\b", teks)) and d["kategori"] != "Tips Umroh"
        urutan = [[] if haji else next((f for pola, f in SARAN if re.search(pola, teks)), []), UMUM]
    kelompok = [list(dict.fromkeys(k for c in calon for k in semua if cocok(k, c))) for calon in urutan]
    if urutan != [ARMUZNA]:
        # stok lepas dicocokkan lewat kata pemicu (kolom 'saran', dipisah koma): foto asli lebih dulu, buatan AI setelah stok Envato;
        # buatan AI tidak pernah disarankan untuk topik haji (gambar utama haji wajib foto asli)
        asli, buatan = [], []
        for k, v in kat.items():
            if k.startswith("unggah:") and v.get("stok") and v.get("saran"):
                cocok_kata = [len(w.strip()) for w in v["saran"].split(",")
                              if w.strip() and re.search(r"\b" + re.escape(w.strip().lower()) + r"\b", teks)]
                if cocok_kata and not ai_lama(k, kat):  # kata pemicu terpanjang = paling spesifik (nama hotel/maskapai) didahulukan
                    (buatan if v.get("ai") else asli).append((-max(cocok_kata), k))
        asli, buatan = [k for _, k in sorted(asli)], [k for _, k in sorted(buatan)]
        if re.search(r"\bhaji\b", teks):
            buatan = []
        kelompok = [asli] + kelompok[:1] + [buatan] + kelompok[1:]
    terpakai = baru_dipakai(d.get("id"))
    pakai = collections.Counter(x.get("foto") for x in konfig.semua_draf().values()
                                if x.get("status") not in ("ditolak", "ditolak_ai", "gagal"))
    layak = []
    for calon in kelompok:  # yang paling jarang dipakai dulu; seri dipecah acak-tetap per draf agar gambar tidak berulang
        for kunci in sorted(calon, key=lambda k: (pakai[k], hashlib.md5(f"{d.get('id')}{k}".encode()).hexdigest())):
            if kunci not in terpakai and kunci not in layak and not any(mirip(kunci, t, kat=kat) for t in terpakai):
                layak.append(kunci)
        if len(layak) >= 6:
            break
    if layak:
        # Juri Claude (API) MELIHAT gambar dan memilih yang paling cocok dengan judul; gagal/tanpa kunci = pilihan pertama
        try:
            import juri
            return juri.pilih(d, layak)
        except Exception:
            return layak[0]
    return None  # semua calon sudah dipakai dalam 7 hari: JANGAN pakai ulang (aturan gambar 2); draf menunggu foto dari redaksi


def dokumentasi(kunci):
    """True hanya untuk foto asli Elharamain; stok Pexels/Envato dan ilustrasi TIDAK boleh diberi 'Dokumentasi Elharamain Wisata'."""
    return bool(katalog().get(kunci, {}).get("asli"))


def kredit(kunci):
    """Teks kredit foto berlisensi/media ('KONTAN/Avanty Nurdiana'); None bila tak ada."""
    return katalog().get(kunci, {}).get("kredit") or None


def buatan_ai(kunci):
    return bool(katalog().get(kunci, {}).get("ai"))


def ai_lama(kunci, kat=None):
    """True bila gambar buatan AI yang BUKAN remake dari foto asli dan bukan infografis (Juragan 13 Des 2026 18:1x:
    'jangan pakai AI lama; kalau pakai AI harus remake'). Penanda remake: kata 'remake' di keterangan."""
    v = (kat if kat is not None else katalog()).get(kunci) or {}
    if not v.get("ai"):
        return False
    t = (v.get("judul") or "").lower()
    return "remake" not in t and "infografis" not in t


def topik_haji(d):
    return bool(re.search(r"\bhaji\b", f"{d.get('judul', '')} {d.get('excerpt', '')}".lower()))


def _kembar(d):
    """Judul singkat artikel lain (bukan ditolak/gagal/ditarik) dalam 7 hari yang memakai foto utama sama; None bila tak ada."""
    batas = konfig.kini() - dt.timedelta(days=7)
    kat = katalog()
    for i, x in konfig.semua_draf_baca().items():
        if (i != d.get("id") and x.get("foto")
                and x.get("status") not in ("ditolak", "ditolak_ai", "gagal", "ditarik")
                and dt.datetime.fromisoformat(x["dibuat"]) > batas
                and mirip(x["foto"], d.get("foto"), kat=kat)):
            return (x.get("judul") or i)[:40]
    return None


def alasan_tak_boleh(d):
    """None bila foto draf sah untuk disetujui."""
    kunci = d.get("foto")
    if not kunci or not berkas(kunci):
        return "belum ada foto"
    if d["kategori"] == "Kegiatan" and not katalog()[kunci].get("asli"):
        return "Kegiatan wajib foto asli jemaah Elharamain (unggah foto)"
    kat_ = katalog()
    if ai_lama(kunci, kat_) or any(ai_lama(k, kat_) for k in d.get("sisipan") or []):
        return "gambar AI lama (bukan remake dari foto asli); ganti foto nyata atau remake"
    if topik_haji(d) and buatan_ai(kunci) and ai_lama(kunci, kat_):  # remake dari foto asli boleh (Juragan 13-15 Des 2026); AI lama tetap dilarang
        return "gambar utama haji wajib foto asli (infografis hanya di badan artikel)"
    if d.get("foto_saran") and os.path.basename(kunci).startswith(tuple(ARMUZNA)) and not (TOPIK_ARMUZNA.search(f"{d.get('judul', '')} {d.get('excerpt', '')}".lower()) or ELHARAMAIN.search(f"{d.get('judul', '')} {d.get('excerpt', '')}".lower())):
        return "foto Armuzna (Arafah/Mina) hanya untuk artikel haji Elharamain/topik Armuzna; artikel haji lain cukup foto Makkah/Madinah"
    kembar = _kembar(d)
    if kembar:
        return f"foto utama sama/mirip dengan artikel lain dalam 7 hari ({kembar}); satu foto = satu artikel"
    if any(not berkas(k) for k in d.get("sisipan") or []):
        return "foto sisipan tidak ditemukan"
    if d["kategori"] == "Kegiatan" and 1 + len(d.get("sisipan") or []) < 3:
        return "Kegiatan minimal 3 gambar (foto utama + 2 sisipan; makin banyak makin baik)"
    return None


def _buka(data):
    g = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
    return g.convert("RGB")


def stempel(g, teks):
    """Tulis kredit kecil di pojok kanan bawah GAMBAR (perintah Juragan 12 Des: kredit di gambar, bukan di teks/keterangan)."""
    from PIL import ImageDraw, ImageFont
    g = g.convert("RGBA")
    w, h = g.size
    ukuran = max(12, int(w * 0.015))
    try:
        huruf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", ukuran)
    except OSError:
        huruf = ImageFont.load_default()
    lapis = Image.new("RGBA", g.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lapis)
    kotak = d.textbbox((0, 0), teks, font=huruf)
    tw, th = kotak[2] - kotak[0], kotak[3] - kotak[1]
    pad = max(4, ukuran // 3)
    x1, y1 = w - tw - 2 * pad - pad, h - th - 2 * pad - pad
    d.rounded_rectangle((x1, y1, w - pad, h - pad), radius=pad, fill=(0, 0, 0, 120))
    d.text((x1 + pad, y1 + pad - kotak[1]), teks, font=huruf, fill=(255, 255, 255, 235))
    return Image.alpha_composite(g, lapis).convert("RGB")


def siapkan(kunci, lebar=1600, mutu=85):
    """JPEG siap unggah: diputar sesuai EXIF, diperkecil, metadata (termasuk GPS) dibuang; kredit (bila ada) distempel kecil di gambar."""
    with open(berkas(kunci), "rb") as fh:
        g = _buka(fh.read())
    g.thumbnail((lebar, lebar))
    if lebar >= 800 and kredit(kunci):
        g = stempel(g, f"Foto: {kredit(kunci)}")
    out = io.BytesIO()
    g.save(out, "JPEG", quality=mutu)
    return out.getvalue()


def kecil(kunci):
    cache = konfig.jalur("kecil", hashlib.sha1(kunci.encode()).hexdigest() + ".jpg")
    if not os.path.exists(cache):
        isi = siapkan(kunci, 480, 70)
        with open(cache, "wb") as fh:
            fh.write(isi)
    with open(cache, "rb") as fh:
        return fh.read()


def unggah(data, keterangan, asli, album=None, drive=None, ai=None, stok=None, subjek=None, saran=None, lebar_min=800, kredit=None):
    try:
        g = _buka(data)
    except Exception:
        raise ValueError("Berkas bukan gambar JPG/PNG yang bisa dibaca")
    if g.width < lebar_min:
        raise ValueError(f"Foto terlalu kecil (lebar minimal {lebar_min} piksel)")
    g.thumbnail((2400, 2400))
    nama = hashlib.sha1(data).hexdigest()[:16] + ".jpg"
    g.save(konfig.jalur("foto", nama), "JPEG", quality=90)
    with konfig.kunci_data:
        daftar = [u for u in konfig.muat("foto.json", []) if u["berkas"] != nama]
        daftar.append({"berkas": nama, "keterangan": keterangan.strip()[:150] or "Unggahan", "asli": bool(asli),
                       **({"ai": ai} if ai else {}),
                       **({"kredit": kredit.strip()[:100]} if kredit else {}),
                       **({"album": album, "drive": drive} if album else {}),
                       # stok sebar: foto lepas (bukan album/draf tertentu) untuk gambar utama artikel non-Kegiatan
                       **({"stok": True, "subjek": subjek or "", "saran": (saran or "")[:150],
                           **({"drive": drive} if drive and not album else {})} if stok else {})})
        konfig.simpan("foto.json", daftar)
    return f"unggah:{nama}"
