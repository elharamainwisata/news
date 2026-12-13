"""Mengambil halaman sumber (hanya domain allowlist) dan mengekstrak teks artikel. Tanpa AI."""
import html
import json
import os
import re
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

import konfig

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
# ada di allowlist untuk keperluan lain (gerbang WA, gambar, alat), bukan sumber berita
BUKAN_SUMBER = ("cloudwa.my.id", "balaschat.my.id", "drive.google.com", "googleusercontent.com", "pypi.org",
                "pythonhosted.org", "canva.com", "higgsfield.ai", "pexels.com", "unsplash.com", "wikimedia.org",
                "wp.com", "public-api.wordpress.com", "elharamainwisata.com")
MIN_TEKS = 500


def _allowlist():
    with open(os.path.join(konfig.REPO, "routine", "allowlist.txt"), encoding="utf-8") as fh:
        return [b.strip().lower() for b in fh if b.strip() and not b.startswith("#")]


def _cocok(host, pola):
    pola = pola.lstrip("*.")
    return host == pola or host.endswith("." + pola)


def boleh(url):
    """True bila url http(s) berada di domain allowlist dan layak jadi sumber berita."""
    try:
        u = urllib.parse.urlsplit(url)
        port = u.port
    except ValueError:
        return False
    host = (u.hostname or "").lower()
    if u.scheme not in ("http", "https") or port not in (None, 80, 443) or u.username:
        return False
    if any(_cocok(host, b) for b in BUKAN_SUMBER):
        return False
    return any(_cocok(host, p) if p.startswith("*.") else host in (p, "www." + p) for p in _allowlist())


class _Pengalih(urllib.request.HTTPRedirectHandler):
    def __init__(self, cek):
        self.cek = cek

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not self.cek(newurl):
            raise urllib.error.URLError("pengalihan ke domain di luar allowlist")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def ambil(url, cek=boleh, data=None, kepala=None, timeout=20, maks=4_000_000):
    if not cek(url):
        raise ValueError("URL di luar domain yang diizinkan")
    # Arab News menolak klien Python (403) tetapi melayani curl biasa
    if (urllib.parse.urlsplit(url).hostname or "").endswith("arabnews.com") and data is None:
        return _curl(url, timeout, maks)
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, "Accept-Language": "id,en", **(kepala or {})})
    with urllib.request.build_opener(_Pengalih(cek)).open(req, timeout=timeout) as r:
        return r.read(maks).decode(r.headers.get_content_charset() or "utf-8", "replace")


def _curl(url, timeout, maks):
    """curl bawaan sistem dengan identitasnya sendiri; pengalihan tidak diikuti."""
    p = subprocess.run(["curl", "-sS", "--fail", "--max-time", str(timeout), "--max-filesize", str(maks), "--", url],
                       capture_output=True, timeout=timeout + 5)
    if p.returncode:
        raise urllib.error.URLError(f"curl gagal ({p.returncode})")
    return p.stdout.decode("utf-8", "replace")


def polos(s):
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", s or "")
    s = re.sub(r"(?i)</(p|div|li|h\d)>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return "\n".join(x for x in (re.sub(r"[ \t\xa0]+", " ", b).strip() for b in s.split("\n")) if x)


class _Paragraf(HTMLParser):
    """Kumpulkan <p> beserta wadah induknya; wadah dengan teks <p> terbanyak = badan artikel."""
    ABAIKAN = {"script", "style", "nav", "header", "footer", "aside", "form", "noscript", "figure"}
    KOSONG = {"br", "img", "meta", "link", "input", "hr", "source", "area", "base", "col", "embed", "wbr"}

    def __init__(self):
        super().__init__()
        self.tumpuk, self.n, self.wadah, self.buf, self.diam = [], 0, {}, None, 0

    def handle_starttag(self, tag, attrs):
        if tag in self.KOSONG:
            if tag == "br" and self.buf is not None:
                self.buf.append(" ")
            return
        if tag == "p":
            self._tutup_p()
            self.buf = []
        self.n += 1
        self.tumpuk.append((tag, self.n))
        if tag in self.ABAIKAN:
            self.diam += 1

    def handle_endtag(self, tag):
        if tag == "p":
            self._tutup_p()
        for i in range(len(self.tumpuk) - 1, -1, -1):
            if self.tumpuk[i][0] == tag:
                self.diam -= sum(1 for t, _ in self.tumpuk[i:] if t in self.ABAIKAN)
                del self.tumpuk[i:]
                break

    def _tutup_p(self):
        if self.buf is None:
            return
        teks = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = None
        if len(teks) < 30 or self.diam or re.match(r"(?i)(baca juga|simak|lihat juga|copyright|pewarta|editor)\b", teks):
            return
        induk = [n for t, n in self.tumpuk if t != "p"]
        self.wadah.setdefault(induk[-1] if induk else 0, []).append(teks)

    def handle_data(self, data):
        if self.buf is not None and not self.diam:
            self.buf.append(data)


def teks_html(halaman):
    kandidat = []
    for blok in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', halaman):
        for m in re.finditer(r'"articleBody"\s*:\s*("(?:[^"\\]|\\.)*")', blok):
            try:
                kandidat.append(polos(json.loads(m.group(1), strict=False)))
            except ValueError:
                pass
    p = _Paragraf()
    p.feed(halaman)
    if p.wadah:
        kandidat.append("\n".join(max(p.wadah.values(), key=lambda x: sum(map(len, x)))))
    return max(kandidat, key=len, default="")


def teks_artikel(url):
    """Teks artikel dari URL sumber. haji.go.id dan SPA lewat API resminya."""
    u = urllib.parse.urlsplit(url)
    host = (u.hostname or "").lower()
    if host.endswith("haji.go.id") and u.path.startswith("/berita/"):
        slug = u.path.rstrip("/").split("/")[-1]
        d = json.loads(ambil(f"https://{host}/api/news/{urllib.parse.quote(slug)}"))["data"]
        d = d.get("news", d)
        return polos(d.get("content"))
    if host.endswith("spa.gov.sa"):
        m = re.search(r"(N\d{5,9})", url)
        if m:
            d = json.loads(ambil(f"https://portalapi.spa.gov.sa/api/v1/news/{m.group(1)}?l=en", cek=lambda x: True))
            return polos(d["data"].get("content"))
    return teks_html(ambil(url))


def judul_halaman(url):
    h = ambil(url)
    m = (re.search(r'(?is)<meta[^>]+property=["\']og:title["\'][^>]+content=(["\'])(.*?)\1', h)
         or re.search(r"(?is)<title[^>]*>()(.*?)</title>", h))
    return html.unescape(re.sub(r"\s+", " ", m.group(2))).strip() if m else ""
