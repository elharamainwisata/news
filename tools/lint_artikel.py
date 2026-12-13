#!/usr/bin/env python3
"""lint_artikel.py - pemeriksa mekanis artikel Elharamain News (tanpa token, pustaka standar saja).

Pemakaian:
  python3 tools/lint_artikel.py ronde-a-1206/0740            # paket slot (final.html + article.json + raw/)
  python3 tools/lint_artikel.py --html naskah.html --meta meta.json [--raw DIR ...]
  python3 tools/lint_artikel.py --post 21108                 # ambil dari WordPress (lihat catatan), cari paket slot dari POSTED.txt
Opsi: --penuh (semua temuan), --json (keluaran mesin), --seri-2115 (izinkan subjudul),
      --raw DIR (tambah folder salinan sumber), --tanpa-salinan (lewati cek 5-gram).
meta.json: {title, excerpt, category (id), tags [id], sources [url], featured_media, posted_media}
Kode keluar: 0 = PASS (boleh ada WARN), 1 = ada FAIL, 2 = galat masukan.

Setiap aturan di bawah mengutip asalnya (prompt_pemred.md bagian E / POLA KESALAHAN, prompt_ronde_*.md
bagian GAYA RUMAH, ATURAN_REDAKSI.md). FAIL = pelanggaran aturan tertulis yang bisa dipastikan mesin.
WARN = penanda heuristik, penulis/Pemred menilai sendiri. Lint TIDAK mengganti verifikasi fakta dan gambar.
"""
import argparse, datetime, glob, html, json, os, re, sys
from html.parser import HTMLParser

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWLIST = os.path.join(REPO, "routine", "allowlist.txt")

# ------------------------------------------------------------------ daftar frasa (dari prompt, bukan karangan baru)
# prompt_ronde_*.md langkah 4 "DILARANG ciri tulisan AI" + prompt_pemred.md bagian E
FRASA_AI = [
    (r"\bdi tengah\b", "pembuka klise 'Di tengah ...' (hanya dicek di kalimat pertama paragraf)"),
    (r"\bdalam era\b", "pembuka klise 'Dalam era ...'"),
    (r"\btak terasa\b", "pembuka klise 'Tak terasa'"),
    (r"\bhal ini menunjukkan\b", "frasa pengisi"),
    (r"\bperlu diketahui\b", "frasa pengisi"),
    (r"\bpenting untuk dicatat\b", "frasa pengisi"),
    (r"\btak hanya itu\b", "frasa pengisi"),
    (r"\btidak hanya\b[^.]{0,120}\btetapi juga\b", "pola 'tidak hanya ... tetapi juga'"),
    (r"\bsecara keseluruhan\b", "frasa pengisi"),
    (r"\bdengan demikian\b", "frasa pengisi"),
    (r"\bpada akhirnya\b", "frasa pengisi"),
    (r"\bmenjadi bukti nyata\b", "frasa pengisi"),
    (r"\bmomen berharga\b", "kata berlebihan"),
    (r"\blangkah strategis\b", "kata berlebihan"),
    (r"\bluar biasa\b", "kata berlebihan"),
    (r"\bsangat penting\b", "kata berlebihan"),
    (r"\btak ternilai\b", "kata berlebihan"),
    (r"\bmari\b", "ajakan 'mari'"),
    (r"\bmenegaskan secara tegas\b", "kata kerja berlebihan"),
]
# kata yang dilarang bila BERULANG (prompt: '"kian", "semakin" berulang')
KATA_ULANG = ["kian", "semakin"]

# prompt_pemred.md POLA KESALAHAN: "Kalimat pengisi di paragraf kehati-hatian"
PENGISI = [
    r"\bdapat berubah\b", r"\bdapat diperbarui\b", r"\bsewaktu-waktu\b",
    r"\bakan bergantung pada keterangan resmi\b", r"\bbergantung pada keterangan resmi berikutnya\b",
    r"\bketentuan (?:juga )?dapat\b", r"\bmasih dapat berkembang\b", r"\bperkembangan lebih lanjut\b",
    r"\bsewaktu waktu\b", r"\bmengikuti perkembangan\b",
]
# POLA KESALAHAN: "Kalimat meta di artikel Kegiatan", "Redaksi sebelumnya", "sumber yang dibaca redaksi"
META = [
    r"\bredaksi\b", r"\bsumber yang (?:dibaca|kami baca|dirujuk) ", r"\bdisusun berdasarkan (?:apa yang|foto|dokumentasi)",
    r"\bmengikuti dokumentasi\b", r"\bapa yang terlihat\b", r"\bterlihat pada foto\b", r"\bdalam dokumentasi\b",
    r"\brangkaian foto\b", r"\bfoto[- ]foto (?:ini|tersebut|itu)\b", r"\bfoto (?:ini|tersebut) memperlihatkan\b",
    r"\bbukan jadwal resmi\b", r"\bdokumentasi (?:tidak|belum) memuat\b", r"\bpada foto\b",
    # POLA KESALAHAN: "Redaksi sebelumnya", tautan internal yang membicarakan liputan sendiri (Pemred 6 Des: 35, 42, 50)
    r"\b(?:sudah|pernah|telah) (?:dimuat|diulas|dibahas|diberitakan)\b", r"\bdimuat (?:dalam|di) liputan\b",
    r"\bsebelumnya (?:dimuat|diulas|dibahas)\b", r"\bpernah (?:juga )?diulas\b", r"\bdiulas lewat\b",
    # Kegiatan: narasi tentang album/foto, bukan tentang kegiatan (Pemred 5-6 Des: 17, 18, 66-74, 106-118)
    r"\balbum\b", r"\bterdokumentasi\b", r"\bterekam\b", r"\bfoto bertanda\b", r"\bdokumentasi bertanda\b",
    r"\b(?:dari|dalam|pada) foto\b", r"\bfoto (?:lain|berikut|bersama) (?:memperlihatkan|menampilkan|memuat)\b",
    r"\b(?:memperlihatkan|menampilkan) (?:puluhan|sejumlah|jemaah|rombongan)\b", r"\bdokumentasi (?:ini|rombongan|tersebut)\b",
]
# prompt_pemred.md B + prompt_ronde ("NAMA TRAVEL LAIN DILARANG"): heuristik bentuk nama travel
TRAVEL = [r"\bPT\.? [A-Z][\w&-]+(?: [A-Z][\w&-]+){0,3}", r"\b[A-Z][\w&-]+ (?:Tour|Tours|Travel)\b",
          r"\bbiro (?:perjalanan|travel) (?:bernama|bernama|\"|“)"]
# prompt A 3a(4): topik tidak boleh politik praktis/militer/SARA; Pemred A + POLA KESALAHAN (drone, Houthi)
TOPIK_TERLARANG = [r"\bdrone\b", r"\bhouthi\b", r"\brudal\b", r"\bserangan (?:udara|militer)\b", r"\bperang\b",
                   r"\bpemilu\b", r"\bpilkada\b", r"\bpartai\b", r"\bgenosida\b", r"\bsyiah\b", r"\bahmadiyah\b"]
# artikel Kegiatan (prompt A 'ARTIKEL KEGIATAN JEMAAH', 11 Nov: tanpa maskapai/kota asal/tanggal berangkat)
KEGIATAN_DILARANG = [r"\bGaruda\b", r"\bSaudia\b", r"\bLion Air\b", r"\bBatik Air\b", r"\bEmirates\b", r"\bQatar Airways\b",
                     r"\bmaskapai\b", r"\bbandara\b", r"\bSoekarno\b", r"\bcheck-?in\b", r"\bberangkat dari\b",
                     r"\bkeberangkatan\b", r"\bHotel\b", r"\bFairmont\b", r"\bRp ?\d"]
NAMA_BERKAS_WA = r"WhatsApp Image|IMG[_-]\d{6,}|\b20\d{6}[_-]\d{4,6}\b"
BULAN = ["januari", "februari", "maret", "april", "mei", "juni", "juli", "agustus", "september", "oktober", "november", "desember"]
HARI = ["senin", "selasa", "rabu", "kamis", "jumat", "sabtu", "minggu"]  # weekday(): Senin=0

# batas jumlah kata per kategori (id kategori WP): prompt 'Panjang' + Pemred brief
BATAS_KATA = {27: (250, 450), 24: (450, 650), 30: (450, 700)}
BATAS_KATA_DEFAULT = (450, 600)
RUN_SALINAN = 9        # kata beruntun identik dengan sumber (hasil kalibrasi, lihat ukur/kalibrasi-lint.md)
RUN_KECIL = 7          # pada kalimat yang seluruhnya salinan berpanjang >= ini, ditandai juga


# ------------------------------------------------------------------ penguraian HTML
class Blok(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paras, self.heads, self.lists, self.links, self.imgs, self.caps, self.iframes = [], [], 0, [], [], [], []
        self._buf, self._tag, self._fig, self._a, self._cap = [], None, 0, None, None
        self.p_html = []
        self.em_cta = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._tag, self._buf = tag, []
        elif tag in ("ul", "ol"):
            self.lists += 1
        elif tag == "figure":
            self._fig += 1
        elif tag == "figcaption":
            self._cap, self._buf = True, []
        elif tag == "p" and not self._fig:
            self._tag, self._buf = "p", []
        elif tag == "a":
            self._a = [a.get("href", ""), []]
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "iframe":
            self.iframes.append(a.get("src", ""))

    def handle_endtag(self, tag):
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._tag == tag:
            self.heads.append("".join(self._buf).strip()); self._tag = None
        elif tag == "figcaption" and self._cap:
            self.caps.append("".join(self._buf).strip()); self._cap = None
        elif tag == "figure":
            self._fig = max(0, self._fig - 1)
        elif tag == "p" and self._tag == "p":
            self.paras.append(re.sub(r"\s+", " ", "".join(self._buf)).strip()); self._tag = None
        elif tag == "a" and self._a:
            self.links.append((self._a[0], "".join(self._a[1]))); self._a = None

    def handle_data(self, data):
        if self._tag or self._cap:
            self._buf.append(data)
        if self._a is not None:
            self._a[1].append(data)


def parse_html(src):
    p = Blok(); p.feed(src); p.close(); return p


def bersih(s):  # normalisasi tanda baca untuk pencocokan
    return (s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
             .replace("\u00a0", " "))


def kata(s):
    return re.findall(r"[^\W_]+(?:[-'][^\W_]+)*", s.lower(), flags=re.UNICODE)


def kalimat(par):
    # pecah di . ! ? diikuti spasi + huruf besar/kutip/angka; jaga singkatan umum
    par = re.sub(r"\b(Dr|Prof|H|Hj|KH|Ir|No|dr|drs|Kh|dll|dsb|tgl|hlm|Rp|St|Sdr|Bpk|Ibu|Mgr)\.", "\\1\u2024", par)
    par = re.sub(r"(\d)\.(\d)", "\\1\u2024\\2", par)
    out = re.split(r"(?<=[.!?])[\"”’]?\s+(?=[A-Z0-9“\"‘(<])", par)
    return [s.replace("\u2024", ".").strip() for s in out if s.strip()]


def tanpa_kutipan(s):
    s = re.sub(r"“[^”]*”", " ", s)
    s = re.sub(r'"[^"]*"', " ", s)
    return s


def muat_allowlist():
    out = []
    try:
        for l in open(ALLOWLIST, encoding="utf-8"):
            l = l.strip().lower()
            if l and not l.startswith("#"):
                out.append(l)
    except OSError:
        pass
    return out


def di_allowlist(host, al):
    host = host.lower().lstrip(".")
    for p in al:
        if p.startswith("*."):
            if host == p[2:] or host.endswith(p[1:]):
                return True
        elif host == p or host.endswith("." + p):
            return True
    return False


# ------------------------------------------------------------------ korpus sumber untuk cek salinan
TEKS_EXT = (".html", ".htm", ".json", ".txt", ".xml", ".md", ".tsv", ".csv")
LEWATI_BERKAS = re.compile(r"^(p\d+\.json|wm\.json|judul_14hari\.txt|terpakai_slug\.txt|PILIHAN\.txt|TUGAS\.txt|pemred\.json|"
                           r"article\.json|BRIEF\.md|LAPORAN\.md|STATUS\.md|KLAIM_TOPIK\.txt|POSTED\.txt|DONE\.json)$", re.I)


def teks_dari_berkas(path):
    try:
        raw = open(path, encoding="utf-8", errors="ignore").read()
    except OSError:
        return ""
    if path.lower().endswith(".json"):
        try:
            obj = json.loads(raw)
        except ValueError:
            return raw
        out = []
        def walk(o):
            if isinstance(o, str):
                out.append(o)
            elif isinstance(o, list):
                for x in o: walk(x)
            elif isinstance(o, dict):
                for x in o.values(): walk(x)
        walk(obj)
        raw = "\n".join(out)
    raw = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return html.unescape(raw)


def korpus(slotdir, tambahan, artikel_kata=None):
    folders = []
    if slotdir:
        folders.append(os.path.join(slotdir, "raw"))
        parent = os.path.dirname(os.path.abspath(slotdir))
        for pat in ("himpuh*", "spa*.txt", "rilis*.txt", "h[0-9]*.html", "nusuk*.txt", "nusuk*.html"):
            folders += glob.glob(os.path.join(parent, pat))
    folders += list(tambahan or [])
    files = []
    for f in folders:
        if os.path.isdir(f):
            for root, _, names in os.walk(f):
                for n in names:
                    if n.lower().endswith(TEKS_EXT) and not LEWATI_BERKAS.match(n):
                        files.append(os.path.join(root, n))
        elif os.path.isfile(f) and not LEWATI_BERKAS.match(os.path.basename(f)):
            files.append(f)
    shingles = {}
    N = 5
    art = {tuple(artikel_kata[i:i + N]) for i in range(len(artikel_kata or []) - N + 1)}
    dipakai = 0
    for f in files:
        w = kata(bersih(teks_dari_berkas(f)))
        base = os.path.relpath(f, REPO) if f.startswith(REPO) else f
        if art:  # berkas yang memuat >50% artikel itu sendiri = salinan/hasil unggah penulis, bukan sumber
            fs = {tuple(w[i:i + N]) for i in range(len(w) - N + 1)}
            if len(art & fs) > 0.5 * len(art):
                continue
        dipakai += 1
        for i in range(len(w) - N + 1):
            shingles.setdefault(tuple(w[i:i + N]), base)
    return shingles, dipakai


def runs_salinan(kal_kata, shingles):
    """kembalikan daftar (panjang_kata, mulai, berkas) untuk rentetan kata identik dengan sumber"""
    N, hasil, i, n = 5, [], 0, len(kal_kata)
    while i <= n - N:
        k = tuple(kal_kata[i:i + N])
        if k in shingles:
            j = i
            while j + 1 <= n - N and tuple(kal_kata[j + 1:j + 1 + N]) in shingles:
                j += 1
            hasil.append((j - i + N, i, shingles[k]))
            i = j + 1
        else:
            i += 1
    return hasil


def kandidat_salinan(body, shingles):
    """Per kalimat (kutipan langsung bertanda petik dibuang dulu, lintas kalimat), cari rentetan kata identik dengan sumber."""
    out = []
    for par in body:
        sisa = tanpa_kutipan(bersih(par))
        for s in kalimat(sisa):
            w = kata(s)
            rs = runs_salinan(w, shingles)
            if not rs:
                continue
            top = max(rs, key=lambda r: r[0])
            run_words = w[top[1]:top[1] + top[0]]
            # rasio kata kapital/angka di rentetan (nama, tempat, angka lazim sama dengan sumber)
            asli = re.findall(r"[^\W_]+(?:[-'][^\W_]+)*", s)
            seg = asli[top[1]:top[1] + top[0]]
            kap = sum(1 for x in seg if x[0].isupper() or x[0].isdigit()) / max(1, len(seg))
            out.append({"kal": s.strip(), "run": top[0], "frac": top[0] / max(1, len(w)), "kap": kap, "file": top[2]})
    return out


# ------------------------------------------------------------------ pemeriksaan
def cek(htmltext, meta, slotdir=None, raw_extra=None, seri_2115=False, salinan=True, live=None):
    T = []  # (kode, level, pesan, kutipan)
    def add(kode, level, pesan, kut=""):
        T.append((kode, level, pesan, (kut or "")[:400]))

    P = parse_html(htmltext)
    cat = meta.get("category")
    if isinstance(cat, list):
        cat = cat[0] if cat else None
    try:
        cat = int(cat) if cat is not None else None
    except (TypeError, ValueError):
        cat = None
    title = html.unescape(meta.get("title") or "")
    excerpt = html.unescape(re.sub(r"<[^>]+>", "", meta.get("excerpt") or "")).strip()
    cta_idx = [i for i, p in enumerate(P.paras) if "6281287292422" in " ".join(h for h, _ in P.links) and "Ingin berangkat" in p]
    body = [p for i, p in enumerate(P.paras) if i not in cta_idx and p]
    teks = "\n".join(body)
    semua_p = "\n".join(P.paras)

    # L01 judul
    n = len(title)
    lo, hi = (35, 65) if cat == 24 else (60, 100)  # Kegiatan: judul ringkas (Juragan 11 Des 2026)
    if not lo <= n <= hi:
        add("L01-JUDUL", "FAIL", f"judul {n} karakter (aturan {lo}-{hi})", title)
    if ":" in title:
        add("L01-JUDUL", "FAIL", "judul memakai titik dua (kentara buatan AI; perintah Juragan 11 Des 2026)", title)
    # L02 excerpt
    ne = len(excerpt)
    sent = [s for s in kalimat(excerpt) if s]
    if not 140 <= ne <= 160:
        add("L02-EXCERPT", "FAIL", f"excerpt {ne} karakter (aturan 140-160)", excerpt)
    if len(sent) != 1:
        add("L02-EXCERPT", "FAIL", f"excerpt {len(sent)} kalimat (aturan 1 kalimat)", excerpt)
    if re.match(r"(?i)\s*elharamain news", excerpt):
        add("L02-EXCERPT", "FAIL", "excerpt berawalan ELHARAMAIN NEWS", excerpt)
    # L03 kata
    lo, hi = BATAS_KATA.get(cat, BATAS_KATA_DEFAULT)
    if meta.get("batas_kata"):  # artikel sendiri / panduan SEO (Juragan 12 Des 2026): batas kata khusus per artikel
        lo, hi = meta["batas_kata"]
    nk = len(re.findall(r"\S+", teks))
    if not lo <= nk <= hi:
        add("L03-KATA", "FAIL", f"{nk} kata (aturan {lo}-{hi}, tanpa paragraf CTA)")
    # L04 pembuka
    first = P.paras[0] if P.paras else ""
    if not re.search(r"<strong>\s*ELHARAMAIN NEWS\s*</strong>\s*(?:–|&#8211;|&ndash;)", htmltext.split("</p>", 1)[0]):
        add("L04-PEMBUKA", "FAIL", "paragraf pertama tidak diawali <strong>ELHARAMAIN NEWS</strong> – ", first)
    # L05 subjudul/bullet
    if P.lists and not seri_2115:  # subjudul H2 BOLEH sejak 11 Des 2026; daftar/bullet tetap dilarang (kecuali panduan SEO)
        add("L05-SUBJUDUL", "FAIL", f"{P.lists} daftar (aturan: tanpa bullet)", "; ".join(P.heads))
    # L06 CTA
    if not cta_idx:
        add("L06-CTA", "FAIL", "paragraf CTA WhatsApp 6281287292422 tidak ada")
    else:
        if not re.search(r"<em>\s*Ingin berangkat umrah", htmltext) or not any("elharamainwisata.com" in h for h, _ in P.links):
            add("L06-CTA", "FAIL", "CTA bukan templat baku (miring + link WhatsApp + link elharamainwisata.com)")
        if cta_idx[-1] != len(P.paras) - 1:
            add("L06-CTA", "WARN", "CTA bukan paragraf terakhir")
    # L07 link keluar
    luar = []
    for h, t in P.links:
        h = html.unescape(h)
        m = re.match(r"https?://([^/\s]+)(/[^\s]*)?", h)
        if not m:
            continue
        host, path = m.group(1).lower(), (m.group(2) or "/")
        if "whatsapp.com" in host or host in ("elharamainwisata.com", "www.elharamainwisata.com", "news.elharamainwisata.com"):
            continue
        luar.append((h, host, path))
        if "utm_source=chatgpt" in h:
            add("L07-LINK", "FAIL", "link berisi utm_source=chatgpt", h)
        if re.search(r"/(tag|category|kategori)/", path):
            add("L07-LINK", "FAIL", "link ke tag/kategori", h)
    uniq = sorted({u[0] for u in luar})
    resmi = re.compile(r"(^|\.)(go\.id|gov\.sa|nusuk\.sa)$", re.I)
    bukan_resmi = [u for u, host, _ in luar if not resmi.search(host)]
    if bukan_resmi:
        add("L07-LINK", "FAIL", "tautan ke situs non-resmi (hanya go.id, gov.sa, nusuk.sa yang boleh; aturan 11 Des 2026)", " | ".join(sorted(set(bukan_resmi))))
    if len(uniq) > 3:
        add("L07-LINK", "FAIL", f"{len(uniq)} link keluar (maksimal 3 tautan resmi)", " | ".join(uniq))
    # L08 allowlist
    al = muat_allowlist()
    hosts = {u[1] for u in luar}
    for s in meta.get("sources") or []:
        m = re.match(r"https?://([^/\s]+)", s)
        if m:
            hosts.add(m.group(1).lower())
    for h in sorted(hosts):
        if al and not di_allowlist(h, al):
            add("L08-ALLOWLIST", "FAIL", f"domain sumber di luar routine/allowlist.txt: {h}")
    # L09 frasa AI
    ket = tanpa_kutipan(bersih(teks))
    kal_all = [s for par in body for s in kalimat(par)]
    for pola, ket_ in FRASA_AI:
        for s in kal_all:
            sn = tanpa_kutipan(bersih(s))
            m = re.search(pola, sn, flags=re.I)
            if not m:
                continue
            if "di tengah" in pola or "dalam era" in pola or "tak terasa" in pola:
                if m.start() > 0:  # pembuka klise hanya bila di awal kalimat
                    continue
            add("L09-GAYA-AI", "FAIL", ket_ + f": '{m.group(0)}'", s)
    for k in KATA_ULANG:
        c = len(re.findall(r"\b%s\b" % k, ket, flags=re.I))
        if c >= 3:
            add("L09-GAYA-AI", "WARN", f"kata '{k}' muncul {c}x (aturan: jangan berulang)")
    for s in kal_all:
        sn = tanpa_kutipan(s)
        if "\u2014" in sn:
            add("L09-GAYA-AI", "FAIL", "tanda pisah panjang (—) di luar kutipan", s)
        if "?" in sn:
            add("L09-GAYA-AI", "FAIL", "kalimat tanya/retoris", s)
    # L10 pengisi, L11 meta
    for s in kal_all:
        sn = tanpa_kutipan(bersih(s))
        for pola in PENGISI:
            if re.search(pola, sn, flags=re.I):
                add("L10-PENGISI", "WARN", "kalimat pengisi/kehati-hatian kosong", s); break
        for pola in META:
            if re.search(pola, sn, flags=re.I):
                add("L11-META", "FAIL", "kalimat meta (membicarakan redaksi/foto/sumber)", s); break
    # L12 tanggal dari nama berkas / tanggal berangkat Kegiatan
    for s in kal_all + P.caps + [i.get("alt", "") for i in P.imgs]:
        if re.search(NAMA_BERKAS_WA, s):
            add("L12-TGL-BERKAS", "FAIL", "teks memuat nama berkas/tanggal dari berkas foto", s)
    if cat == 24:
        for s in kal_all + [title, excerpt] + P.caps + [i.get("alt", "") for i in P.imgs]:
            if re.search(r"(?i)\bgroup\s+\d{1,2}\s+(%s)\b" % "|".join(BULAN), s) or \
               re.search(r"(?i)\b(berangkat|keberangkatan)\b[^.]{0,40}\b\d{1,2}\s+(%s)\b" % "|".join(BULAN), s):
                add("L12-TGL-BERKAS", "FAIL", "tanggal keberangkatan di artikel Kegiatan (dilarang)", s)
        for s in kal_all + [title, excerpt] + P.caps + [i.get("alt", "") for i in P.imgs]:
            m = re.search(r"(?i)\b(%s)\b" % "|".join(BULAN), s)
            if m:
                add("L12-TGL-BERKAS", "FAIL", f"nama bulan '{m.group(0)}' di artikel Kegiatan (dilarang: jangan menyebut bulan keberangkatan)", s)
        for s in kal_all:
            for pola in KEGIATAN_DILARANG:
                if re.search(pola, s, flags=re.I if pola.islower() else 0):
                    add("L12-TGL-BERKAS", "WARN", f"Kegiatan: unsur dilarang/tak terdokumentasi ({pola.strip(chr(92)+'b')})", s); break
    # L13 salinan sumber
    jumlah_files = None
    if salinan:
        shing, jumlah_files = korpus(slotdir, raw_extra, kata(bersih(teks)))
        if shing:
            for c in kandidat_salinan(body, shing):
                if c["run"] >= RUN_SALINAN or (c["run"] >= RUN_KECIL and c["frac"] >= 0.7):
                    add("L13-SALINAN", "FAIL", f"{c['run']} kata beruntun sama dengan sumber ({os.path.basename(c['file'])})", c["kal"])
        else:
            add("L13-SALINAN", "WARN", "salinan sumber (raw/) tidak ditemukan; cek salinan dilewati")
    # L14 kutip lurus
    for p in body:
        if '"' in p:
            add("L14-KUTIP-LURUS", "FAIL", "tanda kutip lurus \" (pakai “ ” lengkung)", p[:120]); break
    # L15 travel lain, L16 topik
    for p in body:
        for pola in TRAVEL:
            for m in re.finditer(pola, p):
                if "elharamain" in m.group(0).lower():
                    continue
                add("L15-TRAVEL-LAIN", "WARN", "mirip nama travel/PT (periksa)", m.group(0)); break
    for p in body:
        for pola in TOPIK_TERLARANG:
            m = re.search(pola, tanpa_kutipan(p), flags=re.I)
            if m:
                add("L16-TOPIK", "WARN", f"kata topik terlarang: '{m.group(0)}'", p[:120]); break
    # L18 gambar
    nsis = len(P.imgs)
    for i in P.imgs:
        alt = (i.get("alt") or "").strip()
        src = i.get("src", "")
        if not alt:
            add("L18-GAMBAR", "FAIL", "gambar tanpa alt", src)
        if re.search(r"(?<![A-Za-z])AI(?![A-Za-z])", alt) or re.search(r"(?i)[-_/]ai[-_.]", os.path.basename(src)):
            add("L18-GAMBAR", "FAIL", "kata 'AI' di alt/nama berkas (dilarang)", alt or src)
    for c in P.caps:
        if re.search(r"(?i)foto ilustrasi", c):
            add("L18-GAMBAR", "FAIL", "caption 'Foto ilustrasi: ...' dilarang (pemilik 12 Nov)", c)
        if re.search(r"(?<![A-Za-z])AI(?![A-Za-z])", c):
            add("L18-GAMBAR", "FAIL", "kata 'AI' di caption (dilarang)", c)
    # L19 tag & kategori
    tags = meta.get("tags")
    if tags is not None and 34 not in [int(t) for t in tags]:
        add("L19-TAG-KATEGORI", "FAIL", "tag 'elharamain wisata' (34) tidak ada")
    if cat == 1:
        add("L19-TAG-KATEGORI", "FAIL", "kategori Paket Umroh (1) dilarang")
    # L20 tanggal-hari konsisten
    pola_hari = r"\b(%s)\b[,\s]*\(?\s*(\d{1,2})(?:/(\d{1,2})/(\d{4})|\s+(%s)\s+(\d{4}))\)?" % ("|".join(HARI), "|".join(BULAN))
    for s in kal_all:
        for m in re.finditer(pola_hari, s, flags=re.I):
            h = HARI.index(m.group(1).lower())
            try:
                if m.group(3):
                    d = datetime.date(int(m.group(4)), int(m.group(3)), int(m.group(2)))
                else:
                    d = datetime.date(int(m.group(6)), BULAN.index(m.group(5).lower()) + 1, int(m.group(2)))
            except ValueError:
                add("L20-TANGGAL", "FAIL", "tanggal tidak valid", m.group(0)); continue
            if d.weekday() != h:
                add("L20-TANGGAL", "FAIL", f"hari tidak cocok dengan tanggal ({m.group(0)} adalah {HARI[d.weekday()]})", s)
    # L17 konsistensi POSTED.txt vs WordPress (hanya bila data WordPress diberikan)
    if live and live.get("featured_media") and meta.get("posted_media"):
        if int(live["featured_media"]) != int(meta["posted_media"]):
            add("L17-POSTED", "FAIL", f"POSTED.txt media {meta['posted_media']} != featured_media WordPress {live['featured_media']} (perbarui POSTED.txt)")
    # L21 rujukan media lain / tautan luar / rujukan sumber (perintah Juragan 11 Des 2026: pimpinan tidak mau
    # ada tulisan sumber karena ketahuan copas). Pelaku pernyataan (pejabat/lembaga) tetap boleh.
    for h in sorted({u[0] for u in luar}):
        add("L21-MEDIA-LAIN", "FAIL", "tautan ke situs luar dilarang (sebut lembaga sebagai teks biasa)", h)
    tb = bersih(teks)
    m = RUJUKAN_MEDIA.search(tb) or RUJUKAN_SUMBER.search(tb) or DOMAIN_TEKS.search(tb)
    if m:
        add("L21-MEDIA-LAIN", "FAIL", f"menyebut media/rujukan sumber: '{m.group(0)}'", tb[max(0, m.start() - 60):m.end() + 60])
    ringkas = {"kata": nk, "gambar": nsis, "link_keluar": len(uniq), "korpus_berkas": jumlah_files}
    return T, ringkas


RUJUKAN_MEDIA = re.compile(
    r"\b(?:Tribun\w*|Republika|Kompas(?:\.com|\.id|iana)?|[Dd]etik(?:com|hikmah|\.com|Hikmah|Travel|News)|[Aa]ntaranews|ANTARA|"
    r"HIMPUHnews|[Hh]impuhnews|NU Online|NU\.or\.id|Arab News|Saudi Gazette|Gulf News|Liputan6|Kumparan|Okezone|CNN Indonesia|BBC|"
    r"Suara\.com|Jawa Pos|Bernama|Al Arabiya|Al Jazeera|Khaleej Times|The National(?! Center)|Sindonews|Merdeka\.com|Beritasatu|JPNN|"
    r"iNews|Media Indonesia|Hidayatullah\.com|Muslim Obsession|Okezone|Gatra|Saudi Press Agency|SPA|Viva\.co\.id|Mediacenter)\b"
    r"|\bRRI\b|(?<=[a-z,] )(?<!Embarkasi )(?<!Haji )(?<!Transit )Antara\b(?! \()|(?<=[a-z,] )Tempo\b")
RUJUKAN_SUMBER = re.compile(
    r"\b(?:[Dd]ilansir|[Dd]ikutip dari|[Ss]eperti dilaporkan|[Ss]ebagaimana (?:dilaporkan|dikutip|tertulis (?:di|pada) (?:laman|situs|portal|unggahan|akun))|[Mm]enurut laporan|"
    r"[Bb]erdasarkan (?:rilis|siaran pers|laman|situs|unggahan|laporan media)|[Dd]ilaporkan (?:oleh )?(?:media|portal)|[Ss]ebagaimana disampaikan dalam|(?:dalam|lewat|melalui) (?:rilis|siaran pers|unggahan)|[Rr]ilis resmi)")
DOMAIN_TEKS = re.compile(r"\b[\w-]+\.(?:com|co\.id|or\.id|go\.id|net|org)\b(?<!elharamainwisata\.com)", re.I)


ATURAN = ["L01-JUDUL", "L02-EXCERPT", "L03-KATA", "L04-PEMBUKA", "L05-SUBJUDUL", "L06-CTA", "L07-LINK", "L08-ALLOWLIST",
          "L09-GAYA-AI", "L10-PENGISI", "L11-META", "L12-TGL-BERKAS", "L13-SALINAN", "L14-KUTIP-LURUS", "L15-TRAVEL-LAIN",
          "L16-TOPIK", "L17-POSTED", "L18-GAMBAR", "L19-TAG-KATEGORI", "L20-TANGGAL", "L21-MEDIA-LAIN"]


# ------------------------------------------------------------------ masukan
def baca_posted(teks):
    """POSTED.txt berformat bebas (6 variasi tercatat 5-6 Des). Kembalikan (post_id, media_utama) atau (None, None)."""
    m = re.search(r"(?i)\bpost(?:ed)?(?:_id|\s+id)?\b[\s=:]*(\d{4,6})", teks)
    pid = int(m.group(1)) if m else None
    m2 = re.search(r"(?i)(?:media_id|media id|media utama|utama|featured)[^\d\n]{0,14}(\d{4,6})", teks)
    return pid, (int(m2.group(1)) if m2 else None)


def baca_slot(slotdir):
    a = json.load(open(os.path.join(slotdir, "article.json"), encoding="utf-8"))
    cf = a.get("content_file") or "content.html"
    fin = os.path.join(slotdir, "final.html")
    path = fin if os.path.exists(fin) else os.path.join(slotdir, cf)
    htmltext = open(path, encoding="utf-8").read()
    meta = dict(a)
    pf = os.path.join(slotdir, "POSTED.txt")
    if os.path.exists(pf):
        pid, pm = baca_posted(open(pf, encoding="utf-8", errors="ignore").read())
        if pid:
            meta["post_id"] = pid
        if pm:
            meta["posted_media"] = pm
    return htmltext, meta


def cari_slot(post_id):
    for f in glob.glob(os.path.join(REPO, "ronde-*", "[0-9][0-9][0-9][0-9]", "POSTED.txt")):
        try:
            if baca_posted(open(f, encoding="utf-8", errors="ignore").read())[0] == int(post_id):
                return os.path.dirname(f)
        except OSError:
            pass
    return None


def ambil_wp(post_id):
    """Baca post dari WordPress REST. Terbit = tanpa kredensial (rendered); future/draft butuh WP_NEWS_USER/PASS."""
    import urllib.request, base64
    auth, ctx = None, "view"
    envf = os.path.expanduser("~/.config/elharamain-news/api-backup.env")
    if os.path.exists(envf):
        env = dict(l.strip().split("=", 1) for l in open(envf) if "=" in l and not l.startswith("#"))
        if env.get("WP_NEWS_USER") and env.get("WP_NEWS_PASS"):
            auth = base64.b64encode(f"{env['WP_NEWS_USER']}:{env['WP_NEWS_PASS']}".encode()).decode(); ctx = "edit"
    url = f"https://news.elharamainwisata.com/wp-json/wp/v2/posts/{int(post_id)}?context={ctx}"
    rq = urllib.request.Request(url, headers={"User-Agent": "lint-artikel"})
    if auth:
        rq.add_header("Authorization", "Basic " + auth)
    try:
        d = json.load(urllib.request.urlopen(rq, timeout=60))
    except Exception as e:
        sys.exit(f"gagal membaca post {post_id}: {e} (post future butuh kredensial atau --html/--meta)")
    g = lambda v: v.get("raw") or v.get("rendered") if isinstance(v, dict) else v
    return g(d["content"]), {"title": g(d["title"]), "excerpt": g(d["excerpt"]), "category": d.get("categories"),
                            "tags": d.get("tags"), "featured_media": d.get("featured_media"), "post_id": d["id"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slot", nargs="?")
    ap.add_argument("--html"); ap.add_argument("--meta"); ap.add_argument("--post", type=int)
    ap.add_argument("--raw", action="append"); ap.add_argument("--penuh", action="store_true")
    ap.add_argument("--json", action="store_true"); ap.add_argument("--seri-2115", action="store_true")
    ap.add_argument("--tanpa-salinan", action="store_true")
    ap.add_argument("--live-media", type=int, help="featured_media WordPress saat ini (untuk L17)")
    a = ap.parse_args()
    slotdir, live = None, None
    if a.slot:
        slotdir = a.slot.rstrip("/")
        htmltext, meta = baca_slot(slotdir)
    elif a.html:
        htmltext = open(a.html, encoding="utf-8").read()
        meta = json.load(open(a.meta, encoding="utf-8")) if a.meta else {}
    elif a.post:
        htmltext, meta = ambil_wp(a.post)
        slotdir = cari_slot(a.post)
        if slotdir:
            _, m2 = baca_slot(slotdir)
            meta.setdefault("sources", m2.get("sources")); meta["posted_media"] = m2.get("posted_media")
        live = {"featured_media": meta.get("featured_media")}
    else:
        ap.error("beri folder slot, --html, atau --post")
    if a.live_media:
        live = {"featured_media": a.live_media}
    T, ring = cek(htmltext, meta, slotdir, a.raw, a.seri_2115, not a.tanpa_salinan, live)
    fails = [t for t in T if t[1] == "FAIL"]
    warns = [t for t in T if t[1] == "WARN"]
    status = "FAIL" if fails else "PASS"
    if a.json:
        print(json.dumps({"status": status, "fail": len(fails), "warn": len(warns), "ringkas": ring,
                          "temuan": [dict(kode=k, level=l, pesan=p, kutipan=q) for k, l, p, q in T]}, ensure_ascii=False))
        sys.exit(1 if fails else 0)
    gagal = {}
    for k, l, p, q in T:
        gagal.setdefault(k, [0, 0]); gagal[k][0 if l == "FAIL" else 1] += 1
    lid = f"{meta.get('post_id') or ''} {slotdir or ''}".strip()
    print(f"LINT {status} {lid} | {ring['kata']} kata, {ring['gambar']} gambar, {ring['link_keluar']} link keluar | {len(fails)} FAIL, {len(warns)} WARN")
    print("PASS: " + " ".join(k.split("-")[0] for k in ATURAN if k not in gagal) +
          ("  | GAGAL/WARN: " + " ".join(f"{k.split('-')[0]}({v[0]}F{v[1]}W)" for k, v in gagal.items()) if gagal else ""))
    batas = 10**6 if a.penuh else 32
    for k, l, p, q in sorted(T, key=lambda t: (t[1] != "FAIL", t[0])):
        if batas <= 0:
            print(f"... +{len(T)} temuan lainnya disembunyikan (--penuh)"); break
        print(f"{l} {k}: {p}" + (f" :: {q[:150]}" if q else "")); batas -= 1
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
