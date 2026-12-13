#!/usr/bin/env python3
"""Gerbang berkata sandi di depan Web Ruang Redaksi untuk akses lewat internet (Cloudflare Tunnel).

:8788  pintu publik (tujuan tunnel). Wajib masuk; menyimpan di /pengaturan wajib sandi diulang.
:8789  hanya untuk mengatur kata sandi, dibuka di komputer server; TIDAK pernah diarahkan ke tunnel.
Keduanya hanya mendengarkan di 127.0.0.1.
"""
import hashlib, hmac, html, http.client, json, os, re, secrets, threading, time, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DOMAIN = os.environ.get("RR_DOMAIN", "news.elharamain.id")
APP = ("127.0.0.1", int(os.environ.get("RR_PORT") or 8787))
PUBLIK, ATUR = 8788, 8789
DIR = Path.home() / ".config/elharamain-news"
SANDI, SESI = DIR / "redaksi-sandi.json", DIR / "redaksi-sesi.json"
UMUR = 30 * 86400
kunci = threading.Lock()
gagal = {}  # ip -> [waktu]


def tulis_rahasia(p, data):
    DIR.mkdir(parents=True, exist_ok=True)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(data, f)


def baca(p):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return {}


def acak(sandi, garam):
    return hashlib.scrypt(sandi.encode(), salt=bytes.fromhex(garam), n=2**14, r=8, p=1).hex()


def cocok(sandi):
    d = baca(SANDI)
    return bool(d) and hmac.compare_digest(acak(sandi, d["garam"]), d["hash"])


def sesi_sah(token):
    return bool(token) and baca(SESI).get(hashlib.sha256(token.encode()).hexdigest(), 0) > time.time()


def sesi_baru():
    token = secrets.token_urlsafe(32)
    with kunci:
        d = {k: v for k, v in baca(SESI).items() if v > time.time()}
        d[hashlib.sha256(token.encode()).hexdigest()] = time.time() + UMUR
        tulis_rahasia(SESI, d)
    return token


def terlalu_sering(ip):
    kini = time.time()
    with kunci:
        for k in list(gagal):
            gagal[k] = [t for t in gagal[k] if kini - t < 900]
            if not gagal[k]:
                del gagal[k]
        return len(gagal.get(ip, [])) >= 5 or sum(map(len, gagal.values())) >= 30


def lembar(judul, isi):
    return (f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<meta name=robots content=noindex><title>{judul}</title><style>body{{font:16px system-ui;background:#0d2a5c;margin:0;padding:24px}}"
            "main{max-width:360px;margin:8vh auto;background:#fff;border-radius:16px;padding:24px;color:#16233b}"
            "input,button{width:100%;box-sizing:border-box;font:inherit;padding:12px;margin-top:10px;border-radius:10px;border:1px solid #bbc}"
            f"button{{background:#0f8b8d;color:#fff;border:0;font-weight:700}}</style><main><h2>{judul}</h2>{isi}</main>")


class Dasar(BaseHTTPRequestHandler):
    timeout = 60

    def log_message(self, *a):
        pass

    def balas(self, kode, isi=b"", jenis="text/html; charset=utf-8", lain=()):
        isi = isi.encode() if isinstance(isi, str) else isi
        self.send_response(kode)
        for k, v in (("Content-Type", jenis), ("Content-Length", str(len(isi))), ("Cache-Control", "no-store"),
                     ("X-Frame-Options", "DENY"), ("X-Content-Type-Options", "nosniff"),
                     ("X-Robots-Tag", "noindex, nofollow"), *lain):
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(isi)

    def badan(self, batas):
        te = (self.headers.get("Transfer-Encoding") or "").strip().lower()
        if te:
            # Cloudflare Tunnel bisa mengirim tombol tanpa isian sebagai "chunked".
            if te != "chunked" or self.headers.get("Content-Length") is not None:
                return None
            self.close_connection = True
            return self.potongan(batas)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return None
        if not 0 <= n <= batas:
            return None
        return self.rfile.read(n)

    def potongan(self, batas):
        isi = bytearray()
        while True:
            baris = self.rfile.readline(1024)
            ukuran = baris.split(b";")[0].strip()
            if not baris.endswith(b"\n") or not re.fullmatch(rb"[0-9a-fA-F]{1,8}", ukuran):
                return None
            n = int(ukuran, 16)
            if n == 0:
                break
            if len(isi) + n > batas:
                return None
            data = self.rfile.read(n)
            if len(data) != n or self.rfile.read(2) != b"\r\n":
                return None
            isi += data
        for _ in range(50):  # lewati trailer
            baris = self.rfile.readline(1024)
            if baris in (b"\r\n", b"\n"):
                return bytes(isi)
            if not baris:
                break
        return None


class Publik(Dasar):
    def ip(self):
        return self.headers.get("Cf-Connecting-Ip") or self.client_address[0]

    def token(self):
        for c in (self.headers.get("Cookie") or "").split(";"):
            k, _, v = c.strip().partition("=")
            if k == "rr":
                return v
        return ""

    def host_sah(self):
        return self.headers.get("Host") in (DOMAIN, f"127.0.0.1:{PUBLIK}")

    def asal_sah(self):
        h = self.headers.get("Host")
        return self.headers.get("Origin") == (f"https://{h}" if h == DOMAIN else f"http://{h}")

    def form_masuk(self, pesan="", kode=200):
        if not baca(SANDI):
            return self.balas(503, lembar("Belum aktif", "<p>Kata sandi belum diatur di komputer server.</p>"))
        self.balas(kode, lembar("Ruang Redaksi", f"<p>{pesan}</p><form method=post action=/masuk>"
                                "<input type=password name=sandi placeholder='Kata sandi' autocomplete=current-password required>"
                                "<button>Masuk</button></form>"))

    def do_GET(self):
        if not self.host_sah():
            return self.balas(421, "Host tidak dikenal", "text/plain")
        if urllib.parse.urlsplit(self.path).path == "/masuk" or not sesi_sah(self.token()):
            return self.form_masuk()
        self.teruskan(None)

    do_HEAD = do_GET

    def do_POST(self):
        if not self.host_sah() or not self.asal_sah():
            self.close_connection = True
            return self.balas(403, "Ditolak", "text/plain")
        jalur = urllib.parse.urlsplit(self.path).path
        if jalur == "/masuk":
            if terlalu_sering(self.ip()):
                self.close_connection = True
                return self.balas(429, lembar("Tunggu dulu", "<p>Terlalu banyak percobaan. Coba lagi 15 menit.</p>"))
            isi = self.badan(2000)
            sandi = dict(urllib.parse.parse_qsl((isi or b"").decode(errors="replace"))).get("sandi", "")
            if not cocok(sandi):
                with kunci:
                    gagal.setdefault(self.ip(), []).append(time.time())
                return self.form_masuk("Kata sandi salah.", 401)
            aman = "; Secure" if self.headers.get("Host") == DOMAIN else ""
            return self.balas(303, lain=(("Location", "/riset"),
                                         ("Set-Cookie", f"rr={sesi_baru()}; Path=/; Max-Age={UMUR}; HttpOnly; SameSite=Lax{aman}")))
        if not sesi_sah(self.token()):
            self.close_connection = True
            return self.balas(401, "Silakan masuk dulu", "text/plain")
        isi = self.badan(21_000_000)
        if isi is None:
            self.close_connection = True
            return self.balas(413, "Terlalu besar", "text/plain")
        self.teruskan(isi)

    def teruskan(self, isi):
        jalur = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path).lower()
        asli = urllib.parse.urlsplit(self.path).path
        if not self.path.startswith("/") or ("pengaturan" in jalur and asli != "/pengaturan"):
            return self.balas(403, "Ditolak", "text/plain")
        if asli == "/pengaturan" and isi is not None:
            # Menyimpan kunci dari luar wajib mengetik sandi web sekali lagi.
            if not self.headers.get("Content-Type", "").startswith("application/x-www-form-urlencoded"):
                return self.balas(403, "Ditolak", "text/plain")
            f = urllib.parse.parse_qsl(isi.decode(errors="replace"), keep_blank_values=True)
            if terlalu_sering(self.ip()):
                return self.balas(429, lembar("Tunggu dulu", "<p>Terlalu banyak percobaan. Coba lagi 15 menit.</p>"))
            if not cocok(dict(f).get("sandi_ulang", "")):
                with kunci:
                    gagal.setdefault(self.ip(), []).append(time.time())
                return self.balas(401, lembar("Belum tersimpan", "<p>Sandi web salah.</p><p><a href=/pengaturan>Kembali</a></p>"))
            isi = urllib.parse.urlencode([(k, v) for k, v in f if k != "sandi_ulang"]).encode()
        tuan = f"{APP[0]}:{APP[1]}"
        # X-Forwarded-For membuat aplikasi menganggap permintaan ini BUKAN lokal.
        kepala = {"Host": tuan, "X-Forwarded-For": self.ip(), "X-Redaksi-Gerbang": "1"}
        if isi is not None:
            kepala.update({"Origin": f"http://{tuan}", "Content-Length": str(len(isi)),
                           "Content-Type": self.headers.get("Content-Type", "")})
        try:
            c = http.client.HTTPConnection(*APP, timeout=120)
            c.request(self.command, self.path, body=isi, headers=kepala)
            r = c.getresponse()
            data = r.read()
        except OSError:
            return self.balas(502, "Web redaksi sedang mati", "text/plain; charset=utf-8")
        lain = tuple((k, r.getheader(k)) for k in ("Location", "Content-Security-Policy", "Referrer-Policy") if r.getheader(k))
        self.balas(r.status, data, r.getheader("Content-Type") or "text/plain", lain)


class Atur(Dasar):
    def sah(self):
        return (self.headers.get("Host") in (f"127.0.0.1:{ATUR}", f"localhost:{ATUR}")
                and not any(k.lower().startswith(("cf-", "x-forwarded")) for k in self.headers.keys()))

    def form(self, pesan=""):
        self.balas(200, lembar("Kata sandi akses luar", f"<p>{html.escape(pesan)}</p><p>Minimal 10 karakter. Dipakai untuk masuk di "
                               f"https://{DOMAIN}</p><form method=post><input type=password name=a placeholder='Kata sandi baru' required>"
                               "<input type=password name=b placeholder='Ulangi' required><button>Simpan</button></form>"))

    def do_GET(self):
        if not self.sah():
            return self.balas(403, "Hanya di komputer server", "text/plain")
        self.form("Kata sandi sudah diatur; mengisi lagi akan menggantinya." if baca(SANDI) else "")

    def do_POST(self):
        if not self.sah() or self.headers.get("Origin") != f"http://{self.headers.get('Host')}":
            self.close_connection = True
            return self.balas(403, "Ditolak", "text/plain")
        f = dict(urllib.parse.parse_qsl((self.badan(2000) or b"").decode(errors="replace")))
        a = f.get("a", "")
        if len(a) < 10 or a != f.get("b"):
            return self.form("Belum tersimpan: minimal 10 karakter dan kedua isian harus sama.")
        garam = secrets.token_hex(16)
        tulis_rahasia(SANDI, {"garam": garam, "hash": acak(a, garam)})
        tulis_rahasia(SESI, {})
        self.form("Tersimpan. Sudah bisa masuk dari internet.")


if __name__ == "__main__":
    atur = ThreadingHTTPServer(("127.0.0.1", ATUR), Atur)
    threading.Thread(target=atur.serve_forever, daemon=True).start()
    ThreadingHTTPServer(("127.0.0.1", PUBLIK), Publik).serve_forever()
