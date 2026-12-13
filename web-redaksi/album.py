"""Album foto rombongan haji/umrah di Google Drive Elharamain (tanpa AI): daftar terbaru yang belum
diberitakan, thumbnail, dan unduhan foto asli untuk artikel Kegiatan."""
import concurrent.futures
import datetime as dt
import glob
import html
import io
import os
import re
import threading

import requests
from PIL import Image

import foto
import konfig

DRIVE = "https://drive.google.com"
POS_PUBLIK = "https://public-api.wordpress.com/wp/v2/sites/257737206/posts"
AKAR = "1cmzsm7NsKxb9LB_DqHzEuigNgm4frkNv"  # folder album foto grup (routine/prompt_ronde_*.md)
KLAIM = os.path.join(konfig.REPO, "kegiatan-*", "klaim.txt")
MAKS_UMRAH = 8
SEGAR_JAM = 3
KIRIM_CLAUDE = 4

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober",
         "November", "Desember"]
_AWALAN = {"JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MEI": 5, "MAY": 5, "JUN": 6, "JUL": 7, "AGU": 8, "AGS": 8, "AUG": 8,
           "SEP": 9, "OKT": 10, "OCT": 10, "NOV": 11, "DES": 12, "DEC": 12}

status = {"jalan": False, "pesan": ""}
_kunci = threading.Lock()


# ---------------------------------------------------------------- nama folder
def paket(teks):
    """Nama paket dari nama folder/judul. Nama bus, maskapai, dan kota asal sengaja dibuang."""
    s = teks.upper()
    for pola, nama in ((r"MESIR", "Umrah Plus Mesir"), (r"TURKI|TURKEY", "Umrah Plus Turki"), (r"AQS|AQSHA", "Umrah Plus Aqsha"),
                       (r"DUBAI", "Umrah Plus Dubai"), (r"CAPPA", "Umrah Plus Cappadocia"), (r"BURSA", "Umrah Plus Bursa"),
                       (r"I.?TIKAF", "I’tikaf")):
        if re.search(pola, s):
            return nama
    bagian = []
    if re.search(r"\bPLAT", s):
        bagian.append("Platinum")
    if re.search(r"\bSIL", s):
        bagian.append("Silver")
    if re.search(r"\bBRONZE", s):
        bagian.append("Bronze")
    if re.search(r"\bPREM", s):
        bagian.append("Premium")
    if re.search(r"\b12\s*H(ARI)?\b", s):
        bagian.append("12 Hari")
    return " ".join(bagian)


def urai(nama):
    """'30 NOVEMBER 2026 SILVER' -> (date, 'Silver'); None bila bukan folder rombongan bertanggal."""
    m = re.match(r"\s*(\d{1,2})\s+([A-Za-z]+)\s*(20\d\d|2\d(?!\s*H))?\s*(.*)$", nama)
    if not m or m[2][:3].upper() not in _AWALAN:
        return None
    if not m[3]:
        return None
    tahun = int(m[3]) if len(m[3]) == 4 else 2000 + int(m[3])
    try:
        return dt.date(tahun, _AWALAN[m[2][:3].upper()], int(m[1])), paket(m[4])
    except ValueError:
        return None


def label_grup(tanggal, nama_paket):
    """Sebutan yang boleh tampil di artikel: bulan + tahun + paket, tanpa tanggal keberangkatan."""
    return f"Group {BULAN[tanggal.month - 1]} {tanggal.year} {nama_paket}".strip()


# ---------------------------------------------------------------- Google Drive
def isi_folder(fid):
    """[(id, nama, folder?)] dari tampilan publik Drive (tanpa login)."""
    r = requests.get(f"{DRIVE}/embeddedfolderview", params={"id": fid}, timeout=60)
    r.raise_for_status()
    hasil = []
    for blok in r.text.split('<div class="flip-entry" id="entry-')[1:]:
        i = blok.split('"', 1)[0]
        n = re.search(r'class="flip-entry-title">(.*?)</div>', blok)
        u = re.search(r'<a href="([^"]+)"', blok)
        if n and u and re.fullmatch(r"[A-Za-z0-9_-]{10,}", i):
            hasil.append((i, html.unescape(n[1]), "/folders/" in u[1]))
    return hasil


def tanggal_berkas(nama):
    m = re.search(r"(20\d\d)-?(0[1-9]|1[0-2])-?([0-2]\d|3[01])", nama)
    return f"{m[1]}-{m[2]}-{m[3]}" if m else ""


def foto_folder(fid, isi=None):
    """Foto JPG/PNG saja (video, HEIC, RAR dilewati). Subfolder dibaca satu tingkat bila fotonya sedikit."""
    isi = isi_folder(fid) if isi is None else isi
    berkas = [(i, n) for i, n, folder in isi if not folder and re.search(r"\.(jpe?g|png)$", n, re.I)]
    if len(berkas) < KIRIM_CLAUDE:
        for i, _, folder in isi[:20]:
            if folder:
                berkas += [(j, n) for j, n, sub in isi_folder(i) if not sub and re.search(r"\.(jpe?g|png)$", n, re.I)]
    return sorted(berkas, key=lambda b: (tanggal_berkas(b[1]), [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", b[1])]))


def sebar(berkas, n, geser=0):
    """n berkas yang tersebar merata dari awal sampai akhir album."""
    if len(berkas) <= n:
        return list(berkas)
    langkah = len(berkas) / n
    return [berkas[(int((i + 0.5) * langkah) + geser) % len(berkas)] for i in range(n)]


def unduh(file_id, lebar):
    r = requests.get(f"{DRIVE}/thumbnail", params={"id": file_id, "sz": f"w{lebar}"}, timeout=60)
    r.raise_for_status()
    if not r.headers.get("Content-Type", "").startswith("image/") or len(r.content) > 15_000_000:
        raise ValueError("Drive tidak memberikan gambar")
    return r.content


# ---------------------------------------------------------------- yang sudah dipakai
def folder_terklaim():
    """{folder: berapa hari dipakai}. Folder pertama pada tiap baris klaim = album yang benar-benar diambil."""
    hasil = {}
    for p in glob.glob(KLAIM):
        with open(p, encoding="utf-8", errors="ignore") as fh:
            for baris in fh:
                m = re.search(r"folder:?\s+([A-Za-z0-9_-]{25,})", baris)
                if m:
                    hasil.setdefault(m[1], set()).add(p)
    return {k: len(v) for k, v in hasil.items()}


def pos_kegiatan():
    """[(tanggal terbit, judul)] seluruh artikel Kegiatan yang sudah terbit."""
    hasil = []
    for hal in range(1, 6):
        r = requests.get(POS_PUBLIK, params={"categories": 24, "per_page": 100, "page": hal, "_fields": "date,title"}, timeout=60)
        r.raise_for_status()
        data = r.json()
        hasil += [(p["date"][:10], html.unescape(p["title"]["rendered"])) for p in data]
        if len(data) < 100:
            break
    return hasil


def pernah_bertanggal(tanggal, nama_paket, pos):
    """Judul pola lama menyebut tanggal keberangkatan ('Group 5 Oktober Bronze ...')."""
    pola = re.compile(rf"\b(?:group|grup|umrah)\s+{tanggal.day}\s+{BULAN[tanggal.month - 1]}\b(.{{0,40}})", re.I)
    batas = str(tanggal - dt.timedelta(days=14))
    for terbit, judul in pos:
        m = pola.search(judul.replace("-", " "))
        if m and terbit >= batas and paket(m[1]) in (nama_paket, ""):
            return True
    return False


def pos_serupa(label, pos):
    """Banyaknya artikel 30 hari terakhir berjudul 'Group <Bulan Tahun> <Paket> ...' yang sama."""
    batas = str(konfig.kini().date() - dt.timedelta(days=30))
    kepala = label.rsplit(" ", len(paket(label).split()))[0] if paket(label) else label  # 'Group November 2026'
    return sum(1 for terbit, j in pos if terbit >= batas and j.lower().startswith(kepala.lower())
               and paket(j.replace("-", " ")[len(kepala):len(kepala) + 25]) == paket(label))


# ---------------------------------------------------------------- daftar
def cache():
    return konfig.muat("album.json", {"waktu": None, "albums": [], "judul60": [], "galat": ""})


def berkas_album(fid):
    if not re.fullmatch(r"[A-Za-z0-9_-]{10,80}", fid or ""):
        return []
    return konfig.muat(f"album/{fid}.json", [])


def _catat(fid, nama, label, jenis, tanggal, berkas, peringatan=""):
    konfig.simpan(f"album/{fid}.json", berkas)
    t = sorted(x for x in (tanggal_berkas(n) for _, n in berkas) if x)
    return {"id": fid, "nama": " ".join(nama.split()), "label": label, "jenis": jenis,
            "berangkat": str(tanggal) if tanggal else "", "jumlah": len(berkas),
            "dari": t[0] if t else "", "sampai": t[-1] if t else "",
            "contoh": mendatar_dulu(fid, berkas, 12)[:4], "peringatan": peringatan}


def _umrah(tahun_hijriah, klaim, pos):
    """Rombongan umrah terbaru yang belum diberitakan, dari folder bulan terbaru ke belakang."""
    # dipakai_label menjelaskan artikel berpola bulan+tahun yang memang berasal dari album terklaim
    hasil, dipakai_label, calon = [], {}, []
    for fid_h, _, _ in tahun_hijriah[:2]:
        bulan = sorted((b for b in isi_folder(fid_h) if b[2]), reverse=True,
                       key=lambda b: int((re.match(r"\s*(\d+)", b[1]) or [0, 0])[1]))
        for fid_b, _, _ in bulan:
            grup = [(g[0], g[1], urai(g[1])) for g in isi_folder(fid_b) if g[2]]
            grup = sorted((g for g in grup if g[2]), key=lambda g: g[2][0], reverse=True)
            for fid, nama, (tanggal, p) in grup:
                label = label_grup(tanggal, p)
                if fid in klaim:
                    dipakai_label[label] = dipakai_label.get(label, 0) + klaim[fid]
                else:
                    calon.append((fid, nama, tanggal, p, label))
            while calon and len(hasil) < MAKS_UMRAH:
                fid, nama, tanggal, p, label = calon.pop(0)
                if tanggal >= konfig.kini().date() or pernah_bertanggal(tanggal, p, pos):
                    continue
                berkas = foto_folder(fid)
                # foto bertanda sebelum/pada hari berangkat biasanya bandara/pelepasan: disingkirkan
                di_lokasi = [b for b in berkas if not tanggal_berkas(b[1]) or tanggal_berkas(b[1]) > str(tanggal)]
                if len(di_lokasi) < KIRIM_CLAUDE:
                    continue
                lebih = pos_serupa(label, pos) > dipakai_label.get(label, 0)
                hasil.append(_catat(fid, nama, label, "umrah", tanggal, di_lokasi,
                                    "judul serupa sudah terbit 30 hari ini, periksa" if lebih else ""))
            if len(hasil) >= MAKS_UMRAH:
                return hasil
    return hasil


def _haji(folder_haji, klaim):
    hasil = []
    if not folder_haji:
        return hasil
    fid_h, nama_h, _ = max(folder_haji, key=lambda f: f[1])
    for fid, nama, folder in isi_folder(fid_h):
        berkas = foto_folder(fid) if folder else []
        if len(berkas) < KIRIM_CLAUDE:
            continue
        m = re.search(r"14\d\d", nama)
        label = f"Haji {m[0]} H" if m else nama_h.title()
        hasil.append(_catat(fid, nama, label, "haji", None, berkas,
                            "sudah pernah ditulis, pilih tema/foto lain" if fid in klaim else ""))
    return hasil


def segarkan():
    """Baca ulang Drive + artikel terbit, simpan ke data/album.json."""
    pos = pos_kegiatan()
    akar = isi_folder(AKAR)
    hijriah = sorted((a for a in akar if a[2] and re.match(r"\s*14\d\d\s*H", a[1])), key=lambda a: a[1], reverse=True)
    if not hijriah:
        raise RuntimeError("Daftar folder album Drive kosong atau berubah bentuk")
    klaim = folder_terklaim()
    albums = _umrah(hijriah, klaim, pos) + _haji([a for a in akar if a[2] and a[1].upper().startswith("HAJI")], klaim)
    batas = str(konfig.kini().date() - dt.timedelta(days=60))
    konfig.simpan("album.json", {"waktu": konfig.kini().isoformat(timespec="seconds"), "albums": albums,
                                 "judul60": [j for t, j in pos if t >= batas], "galat": ""})
    return albums


def _jalan():
    try:
        segarkan()
        status["pesan"] = ""
    except Exception as e:
        status["pesan"] = f"Gagal membaca Drive ({type(e).__name__})"
        c = cache()
        c.update(galat=status["pesan"], dicoba=konfig.kini().isoformat(timespec="seconds"))
        konfig.simpan("album.json", c)
    finally:
        status["jalan"] = False


def segarkan_latar(paksa=False):
    """Mulai penyegaran di belakang bila daftar sudah basi (atau dipaksa)."""
    c = cache()
    terakhir = max(c.get("waktu") or "", c.get("dicoba") or "")
    basi = not terakhir or konfig.kini() - dt.datetime.fromisoformat(terakhir) > dt.timedelta(hours=SEGAR_JAM)
    with _kunci:
        if status["jalan"] or not (paksa or basi):
            return
        status["jalan"] = True
    threading.Thread(target=_jalan, daemon=True).start()


def tersedia():
    """Album di cache yang belum punya draf di web ini (draf yang ditolak tidak dihitung)."""
    ada = {d.get("album") for d in konfig.semua_draf().values() if d.get("status") != "ditolak"}
    return [a for a in cache()["albums"] if a["id"] not in ada]


# ---------------------------------------------------------------- foto untuk draf
def thumbnail(fid, file_id, daftar=None):
    """JPEG kecil; hanya untuk berkas yang tercantum di daftar album (bukan proxy bebas)."""
    if file_id not in {i for i, _ in (daftar or berkas_album(fid))}:
        return None
    tujuan = konfig.jalur("kecil", f"drv-{file_id}.jpg")
    if not os.path.exists(tujuan):
        g = Image.open(io.BytesIO(unduh(file_id, 320))).convert("RGB")
        sementara = f"{tujuan}.{threading.get_ident()}"
        g.save(sementara, "JPEG", quality=75)
        os.replace(sementara, tujuan)
    with open(tujuan, "rb") as fh:
        return fh.read()


def ambil(fid, file_id, label):
    """Unduh satu foto album menjadi foto asli di katalog; kembalikan kuncinya."""
    if file_id not in {i for i, _ in berkas_album(fid)}:
        raise ValueError("Foto itu tidak ada di album ini")
    return foto.unggah(unduh(file_id, 1600), f"{label} (album Drive)", asli=True, album=fid, drive=file_id)


def mendatar_dulu(fid, berkas, n_periksa=24, n=KIRIM_CLAUDE):
    """Id foto dari contoh tersebar, yang mendatar (umumnya foto rombongan/suasana) di depan."""
    def bentuk(file_id):
        try:
            data = thumbnail(fid, file_id, berkas)
            with Image.open(io.BytesIO(data)) as g:
                return file_id, g.width > g.height
        except Exception:
            return file_id, None

    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        hasil = list(pool.map(bentuk, [i for i, _ in sebar(berkas, n_periksa)]))
    datar = [i for i, m in hasil if m]
    pilih = sebar(datar, n)
    return pilih + [i for i in datar if i not in pilih] + [i for i, m in hasil if m is False]


def foto_awal(fid, label, n=KIRIM_CLAUDE):
    """n foto tersebar, mendatar didahulukan: [(kunci, mendatar)]."""
    berkas = berkas_album(fid)
    if not berkas:
        raise RuntimeError("Daftar foto album tidak ada; muat ulang album di halaman Riset")
    pilih = []
    for file_id in mendatar_dulu(fid, berkas, n=n):
        try:
            pilih.append(ambil(fid, file_id, label))
        except (ValueError, requests.RequestException):
            continue  # mis. foto terlalu kecil
        if len(pilih) == n:
            break
    if not pilih:
        raise RuntimeError("Tidak ada foto album yang bisa diunduh")
    return pilih
