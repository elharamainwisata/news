"""Pengaturan, rahasia, penyimpanan JSON, dan waktu WIB. Dipakai semua modul."""
import datetime as dt
import json
import os
import re
import tempfile
import threading

DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(DIR)
DATA = os.environ.get("RR_DATA") or os.path.join(DIR, "data")
ENV_FILE = os.environ.get("RR_ENV") or os.path.expanduser("~/.config/elharamain-news/api-backup.env")
WIB = dt.timezone(dt.timedelta(hours=7))
KUNCI = ("ANTHROPIC_API_KEY", "GEMINI_API_KEY", "WP_NEWS_USER", "WP_NEWS_PASS", "BATAS_BIAYA_USD")
RAHASIA = ("ANTHROPIC_API_KEY", "GEMINI_API_KEY", "WP_NEWS_PASS", "WP_NEWS_USER")
BATAS_DEFAULT = 30.0

# nama kategori -> (id WordPress, jatah harian). Urutan = urutan tampil.
KATEGORI = {
    "Berita Umroh": (29, 5), "Tips Umroh": (29, 3), "Review Hotel": (29, 2), "Review Tempat": (31, 2), "Umroh & Haji": (29, 12), "Nusuk": (29, 5), "Berita": (23, 5), "Media Arab": (29, 2),
    "Kegiatan": (24, 2), "Fiqih": (26, 3), "Dunia Islam": (25, 1), "Sejarah Islam": (27, 1),
    "Wisata Halal": (31, 1),
}

# Juragan 11 Des 2026: bagian Kegiatan (jatah + saran album) disembunyikan dulu di halaman Riset. True = tampil lagi.
TAMPIL_KEGIATAN = os.environ.get("RR_TAMPIL_KEGIATAN", "0") == "1"

class _KunciAntarProses:
    """RLock antarutas + flock antarproses: beberapa skrip/agen boleh menulis draf.json bersamaan dengan server (12 Des 2026)."""
    def __init__(self, berkas):
        self._r = threading.RLock(); self._d = 0; self._f = None; self._berkas = berkas

    def __enter__(self):
        self._r.acquire()
        try:
            if self._d == 0:
                import fcntl
                self._f = open(self._berkas, "a")
                fcntl.flock(self._f, fcntl.LOCK_EX)
            self._d += 1
        except BaseException:
            self._r.release(); raise
        return self

    def __exit__(self, *a):
        self._d -= 1
        if self._d == 0 and self._f:
            import fcntl
            fcntl.flock(self._f, fcntl.LOCK_UN); self._f.close(); self._f = None
        self._r.release()


kunci_data = _KunciAntarProses(os.path.join(os.path.expanduser("~"), ".redaksi-data.lock"))


def kini():
    return dt.datetime.now(WIB)


def baca_env():
    nilai = {}
    if os.path.exists(ENV_FILE):
        for baris in open(ENV_FILE, encoding="utf-8"):
            baris = baris.strip()
            if baris and not baris.startswith("#") and "=" in baris:
                k, v = baris.split("=", 1)
                nilai[k.strip()] = v.strip()
    return nilai


def batas_biaya():
    try:
        return max(0.0, float(baca_env().get("BATAS_BIAYA_USD") or BATAS_DEFAULT))
    except ValueError:
        return BATAS_DEFAULT


def tulis_env(baru):
    """Gabungkan nilai baru ke berkas env (baris lain dan komentar dipertahankan), chmod 600.
    Nilai kosong = tidak diubah. Berkas ini juga di-`source` oleh cadangan_api.sh, jadi
    karakter yang bermakna bagi shell ditolak."""
    bersih = {}
    for k in KUNCI:
        v = (baru.get(k) or "").strip()
        if not v:
            continue
        if k == "WP_NEWS_PASS":
            v = v.replace(" ", "")  # WordPress mengabaikan spasi di Application Password
        if k == "BATAS_BIAYA_USD" and not re.fullmatch(r"\d{1,5}(\.\d{1,2})?", v):
            raise ValueError("Batas biaya harus angka, misalnya 30")
        if not re.fullmatch(r"[A-Za-z0-9@._+\-=/:]{1,300}", v):
            raise ValueError(f"{k}: ada karakter yang tidak diizinkan (spasi/tanda kutip/simbol shell). "
                             "Untuk pengguna WordPress, pakai email atau username tanpa spasi.")
        bersih[k] = v
    if not bersih:
        return []
    os.makedirs(os.path.dirname(ENV_FILE), mode=0o700, exist_ok=True)
    with kunci_data:
        baris = open(ENV_FILE, encoding="utf-8").read().splitlines() if os.path.exists(ENV_FILE) else []
        sisa = dict(bersih)
        for i, b in enumerate(baris):
            k = b.split("=", 1)[0].strip()
            if not b.lstrip().startswith("#") and k in sisa:
                baris[i] = f"{k}={sisa.pop(k)}"
        baris += [f"{k}={v}" for k, v in sisa.items()]
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ENV_FILE))
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write("\n".join(baris) + "\n")
        os.chmod(tmp, 0o600)
        os.replace(tmp, ENV_FILE)
    return sorted(bersih)


def samarkan(teks):
    """Hapus nilai rahasia dari teks apa pun sebelum ditampilkan atau dicatat."""
    teks = str(teks)
    env = baca_env()
    for k in RAHASIA:
        if len(env.get(k, "")) >= 4:
            teks = teks.replace(env[k], "***")
    return re.sub(r"sk-ant-[A-Za-z0-9_\-]+", "***", teks)


def jalur(*bagian):
    p = os.path.join(DATA, *bagian)
    os.makedirs(os.path.dirname(p), mode=0o700, exist_ok=True)
    return p


def muat(nama, kosong):
    with kunci_data:
        try:
            with open(jalur(nama), encoding="utf-8") as fh:
                return json.load(fh)
        except FileNotFoundError:
            return kosong


def simpan(nama, isi):
    with kunci_data:
        p = jalur(nama)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p))
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(isi, fh, ensure_ascii=False, indent=1)
        os.replace(tmp, p)


_BACA = {}


def muat_baca(nama, kosong):
    """Salinan BACA-SAJA (jangan diubah) dengan cache menurut waktu ubah berkas: halaman Redaksi membaca draf.json (3 MB) puluhan kali."""
    p = jalur(nama)
    try:
        st = os.stat(p)
    except FileNotFoundError:
        return kosong
    sidik = (st.st_mtime_ns, st.st_size)
    c = _BACA.get(p)
    if c and c[0] == sidik:
        return c[1]
    isi = muat(nama, kosong)
    _BACA[p] = (sidik, isi)
    return isi


def semua_draf_baca():
    return muat_baca("draf.json", {})


def semua_draf():
    return muat("draf.json", {})


def draf(did):
    return semua_draf().get(did)


def ubah_draf(did, **isi):
    with kunci_data:
        d = semua_draf()
        d.setdefault(did, {"id": did, "dibuat": kini().isoformat(timespec="seconds")}).update(isi)
        simpan("draf.json", d)
        return d[did]


def klaim_status(did, dari, ke, **isi):
    """Pindahkan status secara atomik; False bila status sekarang bukan salah satu `dari`."""
    with kunci_data:
        d = draf(did)
        if not d or d.get("status") not in dari:
            return False
        ubah_draf(did, status=ke, **isi)
        return True
