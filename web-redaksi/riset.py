"""Riset tanpa AI: umpan penerbit + Google News RSS -> kandidat per kategori, pra-centang sesuai komposisi."""
import concurrent.futures as cf
import datetime as dt
import email.utils
import hashlib
import html
import json
import re
import time
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET

import konfig
import sumber

JENDELA_JAM = 96
MAKS_TAMPIL = 40  # kandidat yang diperiksa teksnya per kategori
HARI_TIPS = 365  # tips umrah tidak basi dalam hitungan hari
GOOGLE_TIPS = ["tips umrah", "panduan umrah", "tata cara umrah", "doa umrah", "persiapan umrah", "perlengkapan umrah",
               "tips umrah lansia", "larangan saat ihram"]
_IBADAH = r"(?:umrah|umroh|ihram|miqat|tawaf|thawaf|sa.?i|tahallul|masjidil haram|ka.?bah)"
TOPIK_UMRAH = re.compile(rf"(?i)\b{_IBADAH}\b")
TIPS = re.compile(rf"(?i)(\btips\b|\btata cara\b|\b(?:doa|niat|bacaan|dzikir|zikir)\b[^,:]{{0,35}}\b{_IBADAH}\b|"
                  rf"\b(?:cara|panduan|persiapan|perlengkapan|larangan|rukun|syarat|wajib|sunnah|amalan)\b[^,:]{{0,60}}\b{_IBADAH}\b)")
LEMBAGA = re.compile(r"(?i)\b(kementerian|menteri|komite|kantor|kakanwil|wamen)\w*( [\w.]+)? haji\s*(dan|&|-)\s*umrah\b")
GOSIP = re.compile(r"(?i)\b(jodoh|menikah|nikah|brondong|keturunan|calon suami|calon istri|anak cowok|pacar|"
                   r"artis|aktris|aktor|selebriti|presenter|penyanyi|atta|aurel|nathalie|ivan gunawan|febby|celine)\b")
BUKAN_BERITA_UMRAH = re.compile(r"(?i)\b(hoaks|hoax|hadiah|berhadiah|beasiswa)\b")
WP_PUBLIK = "https://public-api.wordpress.com/wp/v2/sites/257737206"

RSS = {
    "Antara": ["https://www.antaranews.com/rss/top-news.xml", "https://www.antaranews.com/rss/humaniora.xml",
               "https://www.antaranews.com/rss/warta-bumi.xml"],
    "Republika": ["https://www.republika.co.id/rss", "https://www.republika.co.id/rss/khazanah"],
    "Detik": ["https://www.detik.com/hikmah/rss", "https://news.detik.com/berita/rss"],
    "CNN Indonesia": ["https://www.cnnindonesia.com/nasional/rss"],
    "NU Online": ["https://www.nu.or.id/rss.xml"],
    "Muhammadiyah": ["https://muhammadiyah.or.id/feed/"],
    "Arab News": ["https://www.arabnews.com/rss.xml"],
    "Saudi Gazette": ["https://www.saudigazette.com.sa/rssFeed/74"],
    # blog travel umrah/haji sebagai BAHAN saja (Juragan 13 Des 2026); nama travel tidak disebut di artikel, fakta dicek ke sumber resmi
    "Blog travel (bahan)": ["https://almiratravel.co.id/feed/", "https://hanahajiumroh.com/feed/", "https://wafdullah.com/feed/",
                            "https://arrayyan.travel/feed/", "https://rabbanitour.com/feed/"],
}
GOOGLE = ["umrah", '"haji khusus" OR "haji plus"', "nusuk umrah", "BPKH haji", "\"wisata halal\" OR \"ramah muslim\"",
          "sejarah islam", "fikih ibadah", "masjid muslim dunia",
          "haji 2027", "pelunasan haji", "visa umrah", "jemaah umrah", "penipuan umrah", "Kementerian Haji dan Umrah",
          "Masjidil Haram", "Masjid Nabawi", "raudhah", "Arab Saudi jemaah", "kisah sahabat nabi", "hukum dalam Islam",
          "muslim di Eropa", "destinasi wisata religi",
          # umrah diperbanyak (Juragan 8 Des 2026)
          "umroh", "biaya umrah", "keberangkatan jemaah umrah", "umrah Arab Saudi aturan baru", "umrah mandiri",
          "musim umrah 1448", "tips umrah", "doa dan tata cara umrah", "bandara umrah penerbangan", "PPIU penyelenggara umrah",
          "umrah lansia kesehatan", "umrah Ramadhan 2027", "miqat ihram umrah"]
HAJI_API = ["haji.go.id", "dki.haji.go.id", "jabar.haji.go.id", "banten.haji.go.id"]

TERLARANG = re.compile(
    r"(?i)\b(perang|rudal|drone|militer|houthi|israel|gaza|serangan|bom|teror\w*|pemilu|pilkada|capres|parpol|dpr desak|"
    r"korupsi|tersangka|terdakwa|kpk|polisi|ditangkap|vonis|penjara|pembunuhan|tewas|mayat|narkoba|judi|cabul|"
    r"diadili|pengadilan|mbg|makan bergizi|konser|promo|diskon|undian|undi|grand prize|doorprize|"
    r"artis|selebgram|cerai|viral|saham|war|missile|strike\w*|attack\w*|military|ceasefire|killed|arrest\w*)\b")
TRAVEL_LAIN = re.compile(r"\b(PT|CV)\.? [A-Z]\w+|(?i:\b(?!(?:elharamain|izin|legalitas|tertipu|biro|agen|usaha|jasa|pelaku|pilih|memilih|pemilik|perusahaan|oleh|soal|ke|di|dan)\b)\w+ (tour|tours|travel)\b)")
HAJI_UMRAH = re.compile(r"(?i)\b(umrah|umroh|haji|ihram|miqat|tawaf|thawaf|masjidil haram|masjid nabawi|ka.?bah|"
                        r"tanah suci|pihk|ppiu|bpih|bipih|bpkh|raudhah)\b")
UMRAH = re.compile(r"(?i)\b(umrah|umroh|umra|miqat|ppiu)\b")
KHUSUS_UMRAH = re.compile(r"(?i)\b(umrah|umroh|haji khusus|haji plus|pihk|ppiu)\b")
SAUDI_EN = re.compile(r"(?i)\b(hajj|umrah|pilgrims?|grand mosque|prophet.?s mosque|two holy mosques|rawdah|kaaba|nusuk|"
                      r"holy sites|haramain|(makkah|madinah|mecca|medina).*(visitors?|mosques?|worshippers|train|airport))\b")


def _id(url):
    return hashlib.sha1(url.encode()).hexdigest()[:12]


def _waktu(teks):
    if not teks:
        return None
    teks = teks.strip()
    for f in (email.utils.parsedate_to_datetime, lambda t: dt.datetime.fromisoformat(t.replace("Z", "+00:00"))):
        try:
            w = f(teks)
            return w if w.tzinfo else w.replace(tzinfo=konfig.WIB)
        except (ValueError, TypeError, IndexError):
            pass
    return None


def _item(url, judul, nama, waktu, ringkas=""):
    return {"url": url.strip(), "judul": html.unescape(re.sub(r"\s+", " ", judul or "")).strip(), "nama": nama,
            "waktu": waktu, "ringkas": sumber.polos(ringkas)[:400]}


def dari_rss(nama, url):
    akar = ET.fromstring(sumber.ambil(url, cek=lambda u: True).lstrip("\ufeff \r\n\t"))
    return [_item(i.findtext("link") or "", i.findtext("title"), nama, _waktu(i.findtext("pubDate")),
                  i.findtext("description") or "") for i in akar.iter("item")]


def dari_haji(host):
    d = json.loads(sumber.ambil(f"https://{host}/api/news?page=1&limit=20"))["data"]["news"]
    nama = "Kementerian Haji dan Umrah" if host == "haji.go.id" else f"Kemenhaj ({host.split('.')[0].upper()})"
    return [_item(f"https://{host}/berita/{n['slug']}", n["title"], nama,
                  _waktu(n.get("publishDate") or n.get("createdAt")), n.get("content", "")[:600]) for n in d]


def dari_spa(_):
    hasil, batas = [], konfig.kini() - dt.timedelta(hours=JENDELA_JAM)
    for hal in range(1, 21):
        d = json.loads(sumber.ambil(f"https://portalapi.spa.gov.sa/api/v1/news?page={hal}&l=en",
                                    cek=lambda u: True))["data"]
        for n in d:
            w = dt.datetime.fromtimestamp(n["published_at"], konfig.WIB)
            hasil.append(_item(f"https://www.spa.gov.sa/en/{n['uuid']}", n["title"], "Saudi Press Agency", w))
        if not d or hasil[-1]["waktu"] < batas:
            break
    return hasil


def dari_himpuh(_):
    daftar = sumber.ambil("https://himpuh.or.id/blog")
    ids = dict(re.findall(r"himpuh\.or\.id/blog/detail/(\d+)/([a-z0-9-]+)", daftar))
    bulan = ["januari", "februari", "maret", "april", "mei", "juni", "juli", "agustus", "september", "oktober",
             "november", "desember"]
    hasil = []
    for i in sorted(ids, key=int, reverse=True)[:12]:
        url = f"https://himpuh.or.id/blog/detail/{i}/{ids[i]}"
        h = sumber.ambil(url)
        judul = re.search(r"(?is)<title[^>]*>(.*?)</title>", h)
        w = None
        m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', h)
        if m:
            w = _waktu(m.group(1))
        if not w:
            m = re.search(r"(?i)\b(\d{1,2}) (" + "|".join(bulan) + r") (20\d\d)\b", sumber.polos(h))
            if m:
                w = dt.datetime(int(m[3]), bulan.index(m[2].lower()) + 1, int(m[1]), 12, tzinfo=konfig.WIB)
        hasil.append(_item(url, (judul[1] if judul else ids[i]).split(" | ")[0], "HIMPUH", w))
    return hasil


def dari_asphirasi(_):
    """Media ASPHIRASI tanpa RSS: ambil artikel /insight/ terbaru dari sitemap."""
    peta = sumber.ambil("https://mediaasphirasi.org/sitemap.xml")
    baris = []
    for blok in re.findall(r"(?s)<url>(.*?)</url>", peta):
        u = re.search(r"<loc>(https://mediaasphirasi\.org/insight/[a-z0-9-]+)</loc>", blok)
        t = re.search(r"<lastmod>(.*?)</lastmod>", blok)
        if u and t:
            baris.append((t[1], u[1]))
    hasil = []
    for ubah, url in sorted(baris, reverse=True)[:12]:
        h = sumber.ambil(url)
        judul = re.search(r"(?is)<title[^>]*>(.*?)</title>", h)
        m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', h)
        w = _waktu(m[1] if m else ubah)
        if judul:
            hasil.append(_item(url, re.split(r"\s+(?:\||—|–|-)\s+MEDIA ASPHIRASI", html.unescape(judul[1]), flags=re.I)[0].strip(), "ASPHIRASI", w))
    return hasil


def dari_amphuri(kategori):
    """Daftar berita AMPHURI (tanpa RSS); hanya kategori berita, bukan kolom, anggota, atau iklan."""
    h = sumber.ambil("https://amphuri.org/berita?kategori=" + urllib.parse.quote_plus(kategori))
    pola = (r'<a href="(https://amphuri\.org/[a-z0-9-]+)" class="text-decoration-none"><h\d[^>]*>(.*?)</h\d></a>'
            r'.*?([A-Z][a-z]{2} \d\d, \d{4})')
    return [_item(u, html.unescape(j).strip(), "AMPHURI", dt.datetime.strptime(t, "%b %d, %Y").replace(tzinfo=konfig.WIB))
            for u, j, t in re.findall(pola, h, re.S)]


def dari_google(q, hari=4):
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": f"{q} when:{hari}d", "hl": "id", "gl": "ID", "ceid": "ID:id"})
    akar = ET.fromstring(sumber.ambil(url, cek=lambda u: True))
    hasil = []
    for i in akar.iter("item"):
        s = i.find("source")
        if s is None or not sumber.boleh(s.get("url", "")):
            continue
        judul = re.sub(r"\s+-\s+[^-]+$", "", i.findtext("title") or "")
        it = _item(i.findtext("link") or "", judul, s.text or "", _waktu(i.findtext("pubDate")))
        it["google"] = True
        hasil.append(it)
    return hasil


def urai_google(url):
    """Tautan Google News adalah pengalihan; kembalikan URL penerbit atau None."""
    try:
        aid = urllib.parse.urlsplit(url).path.split("/")[-1]
        google = lambda u: (urllib.parse.urlsplit(u).hostname or "").endswith("google.com")
        h = sumber.ambil("https://news.google.com/rss/articles/" + aid, cek=google)
        sg = re.search(r'data-n-a-sg="([^"]+)"', h)[1]
        ts = int(re.search(r'data-n-a-ts="([^"]+)"', h)[1])
        isi = ["garturlreq", [["X", "X", ["X", "X"], None, None, 1, 1, "US:en", None, 1, None, None, None, None, None,
                               0, 1], "X", "X", 1, [1, 1, 1], 1, 1, None, 0, 0, None, 0], aid, ts, sg]
        badan = urllib.parse.urlencode({"f.req": json.dumps([[["Fbv4je", json.dumps(isi), None, "generic"]]])})
        out = sumber.ambil("https://news.google.com/_/DotsSplashUi/data/batchexecute", cek=google,
                           data=badan.encode(),
                           kepala={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
        asli = json.loads(json.loads(out.split("\n\n")[1])[0][2])[1]
        return asli if sumber.boleh(asli) else None
    except Exception:
        return None


# ---------------------------------------------------------------- sortir & kategori
# berita daerah tidak diambil (Juragan 8 Des 2026). Fiqih, Tips, dan Sejarah bukan berita, jadi tidak disaring.
KATEGORI_BERITA = ("Berita Umroh", "Umroh & Haji", "Nusuk", "Berita", "Dunia Islam", "Wisata Halal")
_WILAYAH = (r"aceh|medan|sumatera (?:utara|barat|selatan)|sumut|sumbar|sumsel|riau|pekanbaru|kepri|batam|jambi|bengkulu|"
            r"lampung|bangka|belitung|palembang|padang|banten|serang|tangerang|tangsel|bogor|depok|bekasi|bandung|cirebon|"
            r"tasikmalaya|karawang|sukabumi|garut|cianjur|jawa (?:barat|tengah|timur)|jabar|jateng|jatim|semarang|solo|surakarta|"
            r"karanganyar|boyolali|klaten|sragen|wonogiri|sukoharjo|pekalongan|tegal|brebes|purwokerto|banyumas|cilacap|magelang|"
            r"kudus|jepara|demak|kendal|yogyakarta|jogja|sleman|bantul|surabaya|malang|kediri|madiun|jember|banyuwangi|sidoarjo|"
            r"gresik|lamongan|mojokerto|probolinggo|pasuruan|blitar|tulungagung|ponorogo|madura|bali|denpasar|ntb|ntt|lombok|"
            r"mataram|bima|kupang|kalimantan|kalbar|kalteng|kalsel|kaltim|kaltara|pontianak|banjarmasin|banjarbaru|samarinda|"
            r"balikpapan|palangka ?raya|barito|sulawesi|sulsel|sulbar|sulteng|sultra|sulut|makassar|manado|palu|parimo|kendari|"
            r"gorontalo|maluku|ambon|ternate|papua|jayapura|sorong|yapen|deli serdang|agam|pasaman|dki|kertajati|majalengka|jogokariyan|pramono|dedi mulyadi|khofifah|jakarta (?:selatan|timur|barat|utara|pusat)")
JUDUL_DAERAH = re.compile(rf"(?i)\b({_WILAYAH}|kanwil|kankemenag|kabupaten|kab\.|pemkab|pemkot|pemprov|bupati|wali ?kota|"
                          r"gubernur|dprd|polres|polsek|polda|kecamatan)\b")
SUBDOMAIN_DAERAH = re.compile(r"^(?:(?!www\.|m\.)[a-z0-9-]+\.(?:tribunnews\.com|pikiran-rakyat\.com|haji\.go\.id)|"
                              r"(?:aceh|sumut|sumbar|riau|kepri|jambi|sumsel|babel|bengkulu|lampung|jabar|jateng|jogja|jatim|banten|"
                              r"bali|ntb|ntt|mataram|kalbar|kalteng|kalsel|kaltim|kaltara|sulsel|sulbar|sulteng|sultra|sulut|"
                              r"gorontalo|ambon|maluku|papua|papuabarat|megapolitan|regional|jombang|rejabar|rejogja)\.)")
JALUR_DAERAH = re.compile(r"(?i)^/(jateng|jatim|jabar|jogja|bali|sumut|sumbagsel|sumbar|sulsel|kalimantan|papua|nusra|maluku|daerah|regional)(/|$)")


def daerah(it):
    """True bila berita tingkat daerah (dari judul, nama media, atau alamatnya)."""
    u = urllib.parse.urlsplit(it["url"])
    host = (u.hostname or "").lower()
    return bool(JUDUL_DAERAH.search(it["judul"]) or SUBDOMAIN_DAERAH.search(host) or JALUR_DAERAH.search(u.path)
                or re.search(rf"(?i)\b(antara|nu online|kemenhaj|detik)\b.*\b({_WILAYAH})\b", it.get("nama", "")))


def _klasifikasi(it):
    """Kategori kandidat, atau None bila tidak relevan / tidak lolos sortir."""
    j, url = it["judul"], it["url"].lower()
    semua = f"{j} {it['ringkas']}"
    host = urllib.parse.urlsplit(url).hostname or ""
    if len(j) < 20 or TERLARANG.search(j) or TRAVEL_LAIN.search(j):
        return None
    if re.search(r"(?i)\b(nusuk)\b", semua) or re.search(r"(?i)\b(raudhah|rawdah)\b", j):
        return "Nusuk"
    if host.endswith(("arabnews.com", "spa.gov.sa", "saudigazette.com.sa")):
        return "Media Arab" if SAUDI_EN.search(j) else None
    if re.search(r"(?i)wisata halal|ramah muslim|muslim.friendly|halal tourism|halal travel|wisata religi|wisata muslim", j):
        return "Wisata Halal"
    inti = LEMBAGA.sub(" ", j)  # nama kementerian bukan berita umrah
    if UMRAH.search(inti) and GOSIP.search(j):
        return None
    if TOPIK_UMRAH.search(inti) and TIPS.search(inti) and "hot.detik.com" not in url \
            and not re.search(r"(?i)\b(penipu\w*|gagal|kasus|korban|haji|kisah|momen|prestasi)\b", inti):
        return "Tips Umroh"
    if UMRAH.search(inti):
        return None if BUKAN_BERITA_UMRAH.search(j) or "hot.detik.com" in url else "Berita Umroh"
    fikih = re.search(r"(?i)\b(fikih|fiqih|fiqh|bolehkah|hukumnya|hukum (shalat|salat|puasa|zakat|wudhu|wudu|umrah|"
                      r"haji|memakai|membaca)|tata cara|bacaan niat|bahtsul)\b|^hukum \w+|\bhukum\w* .*\b(islam|syariat|fikih)\b", j) or re.search(r"/(syariah|ubudiyah|fiqih|fikih|bahtsul)", url)
    if fikih:
        return "Fiqih"
    if re.search(r"(?i)\b(sejarah|kisah (nabi|rasul|sahabat|khalifah)|khalifah|peradaban islam|dinasti|"
                 r"zaman (nabi|rasulullah))\b", j):
        return "Sejarah Islam" if re.search(r"(?i)islam|nabi|rasul|sahabat|khalifah|masjid|mekah|makkah|madinah|ka.?bah|dinasti", semua) else None
    if HAJI_UMRAH.search(j) or host.endswith(("haji.go.id", "himpuh.or.id", "amphuri.org", "mediaasphirasi.org", "bpkh.go.id")):
        if not KHUSUS_UMRAH.search(semua):
            # haji reguler tingkat daerah tidak diambil
            if re.match(r"(dki|jabar|banten)\.", host) or re.search(r"(?i)\b(kanwil|kabupaten|kab\.|kankemenag|kemenhaj (kota|kab))", j):
                return None
        return "Umroh & Haji"
    if re.search(r"(?i)\b(muslim|masjid|islam\w*)\b", j) and (
            "/dunia-islam" in url or re.search(r"(?i)\b(amerika|eropa|inggris|jepang|korea|china|tiongkok|rusia|australia|"
                                               r"turki|mesir|malaysia|india|prancis|jerman|spanyol|dunia|brunei|qatar|uea|aljazair|maroko|"
                                               r"pakistan|bangladesh|filipina|thailand|singapura|italia|belanda|kanada|palestina|yordania|uzbekistan|nigeria)\b", j)):
        return "Dunia Islam"
    if re.search(r"(?i)\b(masjid|zakat|wakaf|pesantren|santri|mui|halal|ramadan|ramadhan|muhammadiyah|nahdlatul|islam\w*|"
                 r"kemenag|ulama|quran|qur.an|muslim\w*)\b", j):
        return "Berita"
    return None


RELEVAN = re.compile(HAJI_UMRAH.pattern + r"|(?i:\b(nusuk|hajj|pilgrims?|haramain|makkah|madinah|mekkah|mekah|madinah)\b)")


def relevan(judul):
    """Riset hanya untuk berita umrah dan haji (Juragan 10 Des): judul harus menyebut umrah/haji/Tanah Suci."""
    return bool(RELEVAN.search(judul))


HAJI_REGULER = re.compile(r"(?i)\bhaji\s+reguler\b|\breguler\b.{0,40}\bhaji\b|\bhaji\b.{0,40}\breguler\b")


def haji_dilarang(it):
    """Juragan 12 Des: kurangi haji; HARAM bahas haji reguler. Judul berisi 'haji' tanpa kaitan umrah/haji khusus/plus/PIHK
    dianggap haji reguler (berita pemerintah: pelunasan, istithaah, kuota, daftar tunggu) dan tidak diambil."""
    teks = f"{it['judul']} {it.get('ringkas', '')}"
    if HAJI_REGULER.search(teks):
        return True
    return bool(re.search(r"(?i)\b(haji|hajj)\b", it["judul"]) and not KHUSUS_UMRAH.search(teks))


def klasifikasi(it):
    if haji_dilarang(it):
        return None
    return _klasifikasi(it) if relevan(it["judul"]) else None


def reguler(it):
    teks = f"{it['judul']} {it['ringkas']}"
    return bool(re.search(r"(?i)\bhaji\b", it["judul"]) and not KHUSUS_UMRAH.search(teks))


STOP = set("yang dan di ke dari untuk ini itu dengan pada para akan bisa jadi tak tidak atau oleh sebagai dalam "
           "the of to in for and a on at as with ini saat usai resmi simak begini cara apa saja".split())


SAMAKAN = {"umroh": "umrah", "jamaah": "jemaah", "mekkah": "makkah", "mekah": "makkah"}


def token(judul):
    return {SAMAKAN.get(w, w) for w in re.findall(r"[a-z0-9]+", judul.lower()) if w not in STOP and len(w) > 2}


def mirip(a, b):
    if not a or not b:
        return False
    s = len(a & b)
    return s / len(a | b) >= 0.5 or (min(len(a), len(b)) >= 5 and s / min(len(a), len(b)) >= 0.75)


def sama_topik(a, b):
    """Lebih ketat daripada mirip(): untuk membuang berita yang topiknya sudah pernah ditulis."""
    s = len(a & b)
    return mirip(a, b) or (s >= 5 and s / min(len(a), len(b)) >= 0.65)


class IndeksDraf:
    """Cek cepat: apakah judul/teks sudah satu topik dengan salah satu draf (topik yang sudah dipilih tidak
    ditawarkan lagi di tab mana pun; Juragan 14 Des 2026). Indeks token agar ribuan baris tetap cepat."""

    def __init__(self):
        self.t, self.idx = [], {}
        for d in konfig.semua_draf().values():
            for k in ("judul_sumber", "judul"):
                if d.get(k):
                    i = len(self.t)
                    self.t.append(token(d[k]))
                    for w in self.t[i]:
                        self.idx.setdefault(w, []).append(i)

    def cocok(self, tk):
        if not tk:
            return False
        if len(tk) <= 2:
            return any(sama_topik(tk, x) for x in self.t)
        hit = {}
        for w in tk:
            for i in self.idx.get(w, ()):
                hit[i] = hit.get(i, 0) + 1
        return any(sama_topik(tk, self.t[i]) for i, n in hit.items() if n >= 2)


def terbit_semua():
    """Judul, tautan, dan tautan keluar SEMUA artikel terbit (API publik); disimpan di terbit.json."""
    simpanan = {p["link"]: p for p in konfig.muat("terbit.json", [])}
    syarat = {}
    if simpanan:
        akhir = dt.datetime.fromisoformat(max(p["tanggal"] for p in simpanan.values()))
        syarat["after"] = (akhir - dt.timedelta(days=7)).strftime("%Y-%m-%dT00:00:00")
    for hal in range(1, 200):
        q = urllib.parse.urlencode({"per_page": 100, "page": hal, "_fields": "date,title,link,content", **syarat})
        try:
            data = json.loads(sumber.ambil(f"{WP_PUBLIK}/posts?{q}", cek=lambda u: True, timeout=60, maks=20_000_000))
        except urllib.error.HTTPError as e:
            if e.code == 400 and hal > 1:  # jumlah artikel pas kelipatan 100: tidak ada halaman berikutnya
                break
            raise
        for p in data:
            tautan = re.findall(r'href="(https?://[^"]+)"', p["content"]["rendered"])
            simpanan[p["link"]] = {"judul": html.unescape(p["title"]["rendered"]), "link": p["link"], "tanggal": p["date"],
                                   "keluar": [t.rstrip("/") for t in tautan
                                              if "elharamainwisata.com" not in t and "whatsapp" not in t]}
        if len(data) < 100:
            break
    hasil = sorted(simpanan.values(), key=lambda p: p["tanggal"], reverse=True)
    konfig.simpan("terbit.json", hasil)
    return hasil


def prioritas(it):
    resmi = any(x in it["url"] for x in ("haji.go.id", "bpkh.go.id", "spa.gov.sa", "himpuh.or.id", "amphuri.org"))
    khusus = bool(KHUSUS_UMRAH.search(it["judul"]))
    return (bool(UMRAH.search(it["judul"])) * 4 + khusus * 2 + resmi, it["waktu"])  # umrah tampil paling atas


def pra_centang(kandidat):
    """Centang sesuai jatah, selang-seling domain; haji reguler maksimal 1."""
    n_reguler = 0
    for kat, (_, jatah) in konfig.KATEGORI.items():
        baris = [k for k in kandidat if k["kategori"] == kat]
        for k in baris:
            k["centang"] = False
        dipilih, per_domain = 0, {}
        for batas_domain in (2, 99):
            for k in baris:
                if dipilih >= jatah:
                    break
                d = urllib.parse.urlsplit(k["url"]).hostname
                if k["centang"] or per_domain.get(d, 0) >= batas_domain or (k["reguler"] and n_reguler >= 1):
                    continue
                k["centang"] = True
                dipilih += 1
                per_domain[d] = per_domain.get(d, 0) + 1
                n_reguler += k["reguler"]
    return kandidat


def _coba_dua(f, a):
    try:
        return f(*a)
    except Exception:
        time.sleep(3)
        return f(*a)


def kumpulkan(lapor=lambda s: None):
    tugas = [(dari_rss, (n, u), f"{n} {u.rsplit('/', 1)[-1]}") for n, urls in RSS.items() for u in urls]
    tugas += [(dari_haji, (h,), h) for h in HAJI_API]
    tugas += [(dari_spa, (None,), "SPA"), (dari_himpuh, (None,), "HIMPUH"), (dari_asphirasi, (None,), "ASPHIRASI")]
    tugas += [(dari_amphuri, (k,), f"AMPHURI {k}") for k in ("Hajj & Umrah", "Various News", "Islamic Tourism")]
    tugas += [(dari_google, (q,), f"Google News: {q}") for q in GOOGLE]
    tugas += [(dari_google, (q, HARI_TIPS), f"Google News tips: {q}") for q in GOOGLE_TIPS]
    mentah, galat = [], []
    lapor("Mengambil umpan berita")
    with cf.ThreadPoolExecutor(8) as ex:
        masa = {ex.submit(_coba_dua, f, a): nama for f, a, nama in tugas}
        for m in cf.as_completed(masa):
            try:
                mentah += m.result()
            except Exception as e:
                galat.append(f"{masa[m]}: {type(e).__name__}")
    lapor("Memeriksa semua artikel yang sudah terbit")
    try:
        terbit = terbit_semua()
    except Exception as e:
        raise RuntimeError(f"Daftar artikel terbit tidak bisa dibaca ({type(e).__name__}); riset dibatalkan agar tidak dobel")
    token_terbit = [token(p["judul"]) for p in terbit]
    url_terpakai = {u for p in terbit for u in p["keluar"]}
    url_terpakai |= {d.get("sumber_url", "").rstrip("/") for d in konfig.semua_draf().values()}
    token_terbit += [token(d[k]) for d in konfig.semua_draf().values() for k in ("judul_sumber", "judul") if d.get(k)]

    sekarang = konfig.kini()
    lolos, token_lolos = [], []
    # penerbit langsung didahulukan daripada Google News
    mentah = [i for i in mentah if i["waktu"] and i["url"]]
    mentah.sort(key=lambda i: (bool(i.get("google")), -i["waktu"].timestamp()))
    for it in mentah:
        jam = JENDELA_JAM + (24 if it["nama"] in ("HIMPUH", "AMPHURI") else 0)  # hanya bertanggal, tanpa jam
        it["kategori"] = None if it["nama"] == "detikHOT" else klasifikasi(it)  # berita selebritas dilewati
        if it["kategori"] == "Tips Umroh":
            jam = HARI_TIPS * 24
        if it["kategori"] in KATEGORI_BERITA and daerah(it):
            continue
        if not (-3 <= (sekarang - it["waktu"]).total_seconds() / 3600 <= jam):
            continue
        if not it.get("google") and not sumber.boleh(it["url"]):
            continue
        t = token(it["judul"])
        if (not it["kategori"] or it["url"].rstrip("/") in url_terpakai or any(sama_topik(t, x) for x in token_terbit)
                or any(mirip(t, x) for x in token_lolos)):
            continue
        token_lolos.append(t)
        lolos.append(it)

    for it in lolos:
        it["reguler"] = reguler(it)
    pilih = []
    for kat in konfig.KATEGORI:
        baris = sorted((i for i in lolos if i["kategori"] == kat), key=prioritas, reverse=True)
        pilih += baris[:25 if kat == "Tips Umroh" else MAKS_TAMPIL]

    lapor(f"Menguji teks sumber {len(pilih)} kandidat")

    def uji(it):
        if it.get("google"):
            asli = urai_google(it["url"])
            if not asli or asli.rstrip("/") in url_terpakai:
                return None
            it["url"] = asli
            if it["kategori"] in KATEGORI_BERITA and daerah(it):  # alamat asli baru diketahui di sini
                return None
        try:
            teks = sumber.teks_artikel(it["url"])
        except Exception:
            return None
        if len(teks) < sumber.MIN_TEKS:
            return None
        it["id"] = _id(it["url"])
        with open(konfig.jalur("teks", it["id"] + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(teks)
        it["panjang"] = len(teks)
        it["waktu"] = it["waktu"].astimezone(konfig.WIB).isoformat(timespec="minutes")
        return it

    with cf.ThreadPoolExecutor(6) as ex:
        jadi = [x for x in ex.map(uji, pilih) if x]
    unik = list({x["id"]: x for x in jadi}.values())
    pra_centang(unik)
    # tautan yang ditambahkan manual bertahan 3 hari, tidak hilang saat diperbarui
    batas = (sekarang - dt.timedelta(days=3)).isoformat(timespec="minutes")
    sudah = {x["id"] for x in unik} | set(konfig.semua_draf())
    unik = [k for k in konfig.muat("riset.json", {}).get("kandidat", [])
            if k.get("manual") and k["waktu"] >= batas and k["id"] not in sudah] + unik
    hasil = {"waktu": sekarang.isoformat(timespec="minutes"), "kandidat": unik, "galat": sorted(galat),
             "mentah": len(mentah), "gagal_teks": len(pilih) - len(jadi),
             "internal": [{"judul": p["judul"], "link": p["link"]} for p in terbit
                          if p["tanggal"] >= (sekarang - dt.timedelta(days=30)).strftime("%Y-%m-%d")]}
    konfig.simpan("riset.json", hasil)
    return hasil


def tambah_manual(url, kategori):
    """Juragan menempel tautan sumber sendiri (mengisi kategori yang kurang)."""
    url = url.strip()
    if kategori not in konfig.KATEGORI or kategori == "Kegiatan":
        raise ValueError("Kategori tidak dikenal")
    if not sumber.boleh(url):
        raise ValueError("Domain itu tidak ada di daftar sumber (routine/allowlist.txt)")
    judul = sumber.judul_halaman(url)
    teks = sumber.teks_artikel(url)
    if len(teks) < sumber.MIN_TEKS:
        raise ValueError("Teks artikel di tautan itu tidak bisa diambil")
    kid = _id(url)
    with open(konfig.jalur("teks", kid + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(teks)
    with konfig.kunci_data:
        r = konfig.muat("riset.json", {"waktu": None, "kandidat": [], "internal": []})
        r["kandidat"] = [k for k in r["kandidat"] if k["id"] != kid]
        host = urllib.parse.urlsplit(url).hostname.removeprefix("www.")
        r["kandidat"].insert(0, {"id": kid, "url": url, "judul": judul or url, "nama": host, "kategori": kategori,
                                 "waktu": konfig.kini().isoformat(timespec="minutes"), "ringkas": "",
                                 "panjang": len(teks), "centang": True, "reguler": False, "manual": True})
        konfig.simpan("riset.json", r)
