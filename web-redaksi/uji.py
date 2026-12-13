#!/usr/bin/env python3
"""Uji alur lengkap tanpa biaya dan tanpa menyentuh WordPress asli: API Claude dan REST WordPress
ditiru server lokal; SDK anthropic dan backup/wp.py yang asli tetap dipakai.
Jalankan: venv/bin/python uji.py"""
import base64, datetime as dt, io, json, os, re, stat, sys, tempfile, threading, time, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TMP = tempfile.mkdtemp(prefix="rr-uji-")
os.environ["RR_JURI"] = "0"  # juri gambar (API) dimatikan di uji
os.environ["RR_TANPA_PERBAIKI"] = "1"
os.environ["RR_JAM_BESOK"] = "0"  # uji slot memakai jadwal besok
os.environ["RR_PENULIS"] = "api"  # uji memakai tiruan API
os.environ["RR_TAMPIL_KEGIATAN"] = "1"  # uji bagian Kegiatan (di produksi disembunyikan)
os.environ["RR_DATA"], os.environ["RR_ENV"] = TMP + "/data", TMP + "/uji.env"
open(os.environ["RR_ENV"], "w").write("# komentar dipertahankan\nANTHROPIC_API_KEY=\nBATAS_BIAYA_USD=30\n")

import anthropic, requests
from PIL import Image
import album, konfig, foto, riset, server, terbit, tulis

RAHASIA_API, RAHASIA_WP = "sk-ant-uji-RAHASIA123456", "abcdEFGHijklMNOP"
panggilan, wp_post, wp_tulis, mode_claude, batch_req = [], [], [], {"v": "normal"}, {}
gagal_setelah_buat = {"v": False}
PARAGRAF = ['ELHARAMAIN NEWS – [[Kementerian Haji dan Umrah]] menyampaikan ketentuan baru bagi jemaah umrah di Jakarta.',
            'Pejabat itu berkata "jemaah diminta teliti" <script>alert(1)</script> <a href="https://jahat.example">klik</a>.',
            'Bagi jemaah, pastikan dokumen perjalanan diperiksa sebelum berangkat.']


# --- Drive & artikel terbit tiruan
HARI = konfig.kini().date()
POLA_LAMA = "Pagi Teduh di Quba Bersama Rombongan Umrah Elharamain Wisata dari Madinah"
JUDUL_PILIHAN = [POLA_LAMA, "Langkah Putih di Bawah Payung Raksasa: Siang Rombongan di Pelataran Masjid",
                 "Senja di Atas Kereta Gantung, Cerita Rombongan Menyusuri Perbukitan Batu"]
POHON, POS_TERBIT = {}, []


def grup(mundur, paket, nama_berkas=None):
    t = HARI - dt.timedelta(days=mundur)
    fid = f"grup-{mundur:02d}-{paket.lower()}-xxxxxxxxxxxxxxxxxxxx"
    esok = t + dt.timedelta(days=1)
    isi = nama_berkas or ([f"WhatsApp Image {t} at 08.00.00.jpeg", "video.mp4", "foto.HEIC", "semua.rar"]
                          + [f"WhatsApp Image {esok} at 10.00.{i:02d}.jpeg" for i in range(6)])
    POHON[fid] = [(f"f{mundur:02d}-{i:02d}-xxxxxxxxxxxx", n, False) for i, n in enumerate(isi)]
    return fid, f"{t.day} {album.BULAN[t.month - 1].upper()} {t.year} {paket}", True


G = [grup(8, "SILVER"), grup(9, "BRONZE"), grup(10, "PLATINUM"), grup(11, "SILVER"), grup(12, "PREMIUM"),
     grup(13, "12HARI", ["a.mp4", "b.HEIC"])]
H = grup(200, "X", [f"{i}.jpeg" for i in range(1, 9)])[0]
POHON.update({album.AKAR: [("hijriah-1448-xxxxx", "1448 H", True), ("haji-2026-xxxxxxxxx", "HAJI 2026", True)],
              "hijriah-1448-xxxxx": [("bulan-nov-xxxxxxxx", "6.NOVEMBER", True)], "bulan-nov-xxxxxxxx": G,
              "haji-2026-xxxxxxxxx": [(H, "FOTO ALBUM HAJJ 1447 H", True)]})
t12 = HARI - dt.timedelta(days=12)
POS_TERBIT += [{"date": f"{HARI - dt.timedelta(days=3)}T10:00:00",
                "title": {"rendered": f"Group {t12.day} {album.BULAN[t12.month - 1]} Premium Ziarah Quba dan Uhud"}},
               {"date": f"{HARI - dt.timedelta(days=5)}T10:00:00", "title": {"rendered": POLA_LAMA}}]
album.KLAIM = TMP + "/klaim*.txt"
open(TMP + "/klaim.txt", "w").write(f"RONDE A: dipilih X | folder {G[3][0]} | slot 11:00 | cadangan ({G[0][0]})\n")


def pesan_kegiatan():
    isi = {"layak": True, "alasan": "", "judul_pilihan": JUDUL_PILIHAN,
           "excerpt": "Rombongan jemaah umrah Elharamain Wisata menikmati kegiatan bersama di Tanah Suci dengan tertib, berseragam rapi, dan saling menjaga selama perjalanan.",
           "paragraf": [f"Paragraf {i} tentang rombongan yang berkumpul bersama di pelataran." for i in range(1, 7)],
           "tag": ["umrah"], "foto_utama": 2, "foto_hindari": [3]}
    return {"id": f"msg_k{len(panggilan)}", "type": "message", "role": "assistant", "model": "claude-sonnet-5-5",
            "stop_reason": "end_turn", "stop_sequence": None, "content": [{"type": "text", "text": json.dumps(isi)}],
            "usage": {"input_tokens": 6000, "output_tokens": 2000, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}}


def untuk_kegiatan(params):
    return "judul_pilihan" in params["output_config"]["format"]["schema"]["required"]


def pesan(model="claude-sonnet-5-5", judul="Ketentuan Baru Umrah, Jemaah Diminta Memeriksa Dokumen Sebelum Berangkat"):
    isi = {"layak": mode_claude["v"] != "tak_layak", "alasan": "contoh", "judul": judul,
           "excerpt": "Jemaah umrah diminta memeriksa kembali paspor, visa, dan jadwal keberangkatan sebelum bertolak ke Tanah Suci agar perjalanan ibadah berjalan lancar.",
           "paragraf": PARAGRAF, "tag": ["umrah", "jemaah"]}
    stop = {"tolak": "refusal", "potong": "max_tokens"}.get(mode_claude["v"], "end_turn")
    return {"id": f"msg_{len(panggilan)}", "type": "message", "role": "assistant", "model": model,
            "stop_reason": stop, "stop_sequence": None,
            "content": [] if stop == "refusal" else [{"type": "text", "text": json.dumps(isi)}],
            "usage": {"input_tokens": 3000, "output_tokens": 2000, "cache_creation_input_tokens": 1500, "cache_read_input_tokens": 0}}


class Tiruan(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def j(self, o, kode=200, teks=None):
        b = (teks if teks is not None else json.dumps(o)).encode()
        self.send_response(kode)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def batch(self, bid):
        return {"id": bid, "type": "message_batch", "processing_status": "ended", "created_at": "2026-12-07T00:00:00Z",
                "expires_at": "2026-12-08T00:00:00Z", "ended_at": "2026-12-07T00:10:00Z", "archived_at": None,
                "cancel_initiated_at": None, "results_url": f"{BASE}/v1/messages/batches/{bid}/results",
                "request_counts": {"processing": 0, "succeeded": len(batch_req[bid]), "errored": 0, "canceled": 0, "expired": 0}}

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/publik": return self.j(POS_TERBIT)
        if u.path == "/drive/embeddedfolderview":
            return self.j(None, teks="".join(
                f'<div class="flip-entry" id="entry-{i}"><a href="https://drive.google.com/{"drive/folders" if d else "file/d"}/{i}">'
                f'<div class="flip-entry-title">{n}</div></a></div>' for i, n, d in POHON.get(q["id"], [])))
        if u.path == "/drive/thumbnail":
            lebar = int(q["sz"][1:]); warna = tuple(__import__("hashlib").sha1(q["id"].encode()).digest()[:3])
            b = io.BytesIO(); Image.new("RGB", (lebar, lebar * 3 // 4), warna).save(b, "JPEG")
            self.send_response(200); self.send_header("Content-Type", "image/jpeg")
            self.send_header("Content-Length", str(len(b.getvalue()))); self.end_headers()
            return self.wfile.write(b.getvalue())
        if u.path.startswith("/v1/messages/batches/"):
            bag = u.path.split("/")
            if bag[-1] == "results":
                return self.j(None, teks="\n".join(json.dumps({"custom_id": r["custom_id"], "result": {"type": "succeeded", "message": pesan_kegiatan() if untuk_kegiatan(r["params"]) else pesan(judul=f"Artikel Antrean Nomor {i}: Jemaah Umrah Diminta Memeriksa Dokumen Perjalanan")}}) for i, r in enumerate(batch_req[bag[-2]])))
            return self.j(self.batch(bag[-1]))
        if not self.wp_auth(): return
        if u.path == "/wp/posts":
            hasil = [p for p in wp_post if p["status"] in q.get("status", "publish").split(",")]
            if "search" in q: hasil = [p for p in hasil if q["search"].lower() in p["title"].lower()]
            if "after" in q: hasil = [p for p in hasil if q["after"] < p["date"] < q["before"]]
            return self.j(hasil)
        if u.path == "/wp/tags": return self.j([{"id": 7, "name": "umrah", "slug": "umrah"}] if q.get("search") == "umrah" else [])
        self.j({}, 404)

    def wp_auth(self):
        if self.headers.get("Authorization") != "Basic " + base64.b64encode(f"uji@example.com:{RAHASIA_WP}".encode()).decode():
            self.j({"message": "bad auth"}, 401); return False
        return True

    def do_POST(self):
        badan = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path.startswith("/v1/"):
            r = json.loads(badan)
            panggilan.append((self.path, dict(self.headers), r))
            if self.path.startswith("/v1/messages/batches"):
                bid = f"msgbatch_{len(batch_req) + 1}"; batch_req[bid] = r["requests"]
                return self.j(self.batch(bid))
            return self.j(pesan_kegiatan() if untuk_kegiatan(r) else pesan())
        if not self.wp_auth(): return
        wp_tulis.append(self.path)
        if self.path == "/wp/media": return self.j({"id": 900 + len(wp_tulis), "source_url": "x"}, 201)
        if self.path.startswith("/wp/media/"): return self.j({"id": int(self.path.split("/")[-1]), "source_url": "x"})
        if self.path == "/wp/tags": return self.j({"id": 800, "name": json.loads(badan)["name"]}, 201)
        if self.path == "/wp/posts":
            p = json.loads(badan); p.update(id=5000 + len(wp_post), link=f"https://contoh/{len(wp_post)}")
            wp_post.append(p)
            if gagal_setelah_buat["v"]:
                gagal_setelah_buat["v"] = False
                return self.j({"message": "gateway timeout"}, 504)
            return self.j(p, 201)
        self.j({}, 404)


mock = ThreadingHTTPServer(("127.0.0.1", 0), Tiruan)
BASE = f"http://127.0.0.1:{mock.server_port}"
threading.Thread(target=mock.serve_forever, daemon=True).start()
terbit.wp.BASE = BASE + "/wp"
album.DRIVE, album.POS_PUBLIK = BASE + "/drive", BASE + "/publik"
tulis.klien = lambda: anthropic.Anthropic(api_key=RAHASIA_API, base_url=BASE, max_retries=0)

import socket
s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
srv, _, _ = server.siapkan_server(port, tailscale=False)
log = io.StringIO()
asli_stdout = sys.stdout
for f in (server.pekerja_tulis, server.pekerja_kirim):
    threading.Thread(target=f, daemon=True).start()
threading.Thread(target=srv[0].serve_forever, daemon=True).start()
sys.stdout = log
WEB, ASAL = f"http://127.0.0.1:{port}", {"Origin": f"http://127.0.0.1:{port}"}
lulus, gagal, halaman = [], [], []


def cek(nama, syarat):
    (lulus if syarat else gagal).append(nama)
    asli_stdout.write(("  ok    " if syarat else "  GAGAL ") + nama + "\n")


def get(p, **kw):
    r = requests.get(WEB + p, timeout=30, **kw); halaman.append(r.text if "image" not in r.headers.get("Content-Type", "") else ""); return r


def post(p, data=None, **kw):
    r = requests.post(WEB + p, data=data, headers={**ASAL, **kw.pop("headers", {})}, timeout=60, allow_redirects=False, **kw)
    return r, urllib.parse.unquote_plus(r.headers.get("Location", ""))


def tunggu(did, *status):
    for _ in range(300):
        d = konfig.draf(did)
        if d and d.get("status") in status: return d
        time.sleep(0.05)
    return konfig.draf(did) or {}


def kandidat(i, kat="Umroh & Haji"):
    kid = f"aaaa{i:08d}"
    open(konfig.jalur("teks", kid + ".txt"), "w").write("Kementerian menjelaskan ketentuan umrah terbaru untuk jemaah. " * 20)
    return {"id": kid, "url": f"https://haji.go.id/berita/contoh-{i}", "judul": f"Contoh berita umrah nomor {i}", "nama": "Kementerian Haji dan Umrah",
            "kategori": kat, "waktu": "2026-12-07T10:00", "ringkas": "", "panjang": 1200, "centang": True, "reguler": False}


K = [kandidat(i) for i in range(12)]
konfig.simpan("riset.json", {"waktu": "2026-12-07T10:00", "kandidat": K, "internal": []})
ids = [k["id"] for k in K]

# --- keamanan HTTP
cek("POST tanpa Origin ditolak", requests.post(WEB + "/riset/tulis", timeout=10).status_code == 403)
cek("POST Origin asing ditolak", requests.post(WEB + "/riset/tulis", headers={"Origin": "http://jahat.example"}, timeout=10).status_code == 403)
cek("Host asing ditolak (DNS rebinding)", requests.get(WEB + "/riset", headers={"Host": "jahat.example"}, timeout=10).status_code == 421)
cek("Pengaturan ditolak lewat proxy", get("/pengaturan", headers={"X-Forwarded-For": "100.1.2.3"}).status_code == 403)
cek("Halaman Riset/Draf/Redaksi/Kegiatan 200", all(get(p).status_code == 200 for p in ("/riset", "/draf", "/redaksi", "/kegiatan", "/app.js")))
cek("Foto di luar katalog 404", get("/foto?k=stok:../../.config/x").status_code == 404)

# --- tanpa kunci: tidak ada panggilan
_, ke = post("/riset/tulis", {"pilih": ids[0], "mode": "langsung"})
cek("Tanpa kunci API: ditolak, tidak ada panggilan", "belum diisi" in ke and not panggilan)

# --- pengaturan
r, ke = post("/pengaturan", {"ANTHROPIC_API_KEY": RAHASIA_API, "WP_NEWS_USER": "", "WP_NEWS_PASS": ""})
isi_env = open(konfig.ENV_FILE).read()
cek("Pengaturan menyimpan, komentar utuh, izin 600", RAHASIA_API in isi_env and "# komentar" in isi_env and stat.S_IMODE(os.stat(konfig.ENV_FILE).st_mode) == 0o600)
_, ke = post("/pengaturan", {"WP_NEWS_USER": "a$(id)"})
cek("Nilai berkarakter shell ditolak", "tidak diizinkan" in ke and "$(id)" not in open(konfig.ENV_FILE).read())

# --- tulis langsung
post("/riset/tulis", {"pilih": ids[0], "mode": "langsung"})
d = tunggu(ids[0], "draf", "gagal")
cek("Tulis langsung menghasilkan draf", d.get("status") == "draf")
jalur, kepala, req = panggilan[-1]
cek("Permintaan: Sonnet 5.5, effort rendah, skema JSON, cache", req["model"] == "claude-sonnet-5-5" and req["output_config"]["effort"] == "low"
    and req["output_config"]["format"]["type"] == "json_schema" and req["system"][0]["cache_control"] == {"type": "ephemeral"})
cek("Permintaan: cadangan penolakan hanya Sonnet", req["fallbacks"] == [{"model": "claude-sonnet-5"}] and "server-side-fallback" in kepala.get("anthropic-beta", ""))
isi = " ".join(d.get("paragraf", []))
cek("Pembuka rumah sekali, 1 tautan RESMI (aturan 11 Des 15:34), kutip lengkung", isi.startswith("<strong>ELHARAMAIN NEWS</strong> – ") and isi.count("ELHARAMAIN NEWS") == 1
    and isi.count("<a href=") == 1 and "haji.go.id/berita/contoh-0" in isi and "“jemaah diminta teliti”" in isi)
cek("Skrip dan tautan dari model dibuang", "<script" not in isi and "jahat.example" not in isi)
cek("Lint dijalankan dan temuannya tampil", d.get("lint") and any(t["kode"] == "L03-KATA" for t in d["lint"]) and "Pemeriksaan lint" in get(f"/d/{ids[0]}").text)
biaya1 = tulis.baris_biaya()[-1]["usd"]
cek("Biaya langsung = $0,02975", abs(biaya1 - (3000 * 2 + 2000 * 10 + 1500 * 2.5) / 1e6) < 1e-9)
n = len(panggilan); post("/riset/tulis", {"pilih": ids[0], "mode": "langsung"}); time.sleep(0.5)
cek("Artikel yang sudah ditulis tidak ditulis ulang", len(panggilan) == n)

# --- antrean
post("/riset/tulis", {"pilih": ids[1:6], "mode": "antrean"})
for i in ids[1:6]: tunggu(i, "antre_batch")
for _ in range(100):
    if konfig.muat("antrean.json", []): break
    time.sleep(0.05)
cek("Antrean: 1 batch 5 permintaan, cache 1 jam, tanpa fallbacks", len(batch_req) == 1 and len(batch_req["msgbatch_1"]) == 5
    and batch_req["msgbatch_1"][0]["params"]["system"][0]["cache_control"]["ttl"] == "1h" and "fallbacks" not in batch_req["msgbatch_1"][0]["params"])
cek("Biaya antrean dipesan sebelum selesai", tulis.dipesan() > 0)
post("/draf/cek"); post("/draf/cek")
cek("Hasil antrean jadi 5 draf", all(konfig.draf(i)["status"] == "draf" for i in ids[1:6]))
b = [x for x in tulis.baris_biaya() if x["mode"] == "antrean"]
cek("Biaya antrean setengah harga dan tidak tercatat dua kali", len(b) == 5 and abs(b[0]["usd"] - biaya1 / 2) < 1e-9 and tulis.dipesan() == 0)

# --- penolakan
for mode, i, status in (("tolak", 6, "ditolak_ai"), ("tak_layak", 7, "ditolak_ai"), ("potong", 8, "gagal")):
    mode_claude["v"] = mode
    post("/riset/tulis", {"pilih": ids[i], "mode": "langsung"})
    cek(f"Balasan '{mode}' -> {status}", tunggu(ids[i], "draf", "gagal", "ditolak_ai").get("status") == status)
mode_claude["v"] = "normal"

# --- batas biaya
konfig.tulis_env({"BATAS_BIAYA_USD": "0.20"})
n = len(panggilan); _, ke = post("/riset/tulis", {"pilih": ids[9], "mode": "langsung"}); d9 = tunggu(ids[9], "draf", "gagal")
cek("Batas biaya menghentikan sebelum memanggil", len(panggilan) == n and ("Berhenti" in ke or "Berhenti" in d9.get("catatan", "")))
konfig.tulis_env({"BATAS_BIAYA_USD": "30"})

# --- edit
a = ids[0]
form = {"judul": "Judul Hasil Suntingan: Jemaah Umrah Diminta Memeriksa Dokumen Perjalanan", "excerpt": konfig.draf(a)["excerpt"],
        "kategori": "Umroh & Haji", "isi": "<strong>ELHARAMAIN NEWS</strong> – Isi suntingan <img src=x onerror=1>.\n\nBagi jemaah, periksa paspor."}
post(f"/d/{a}/simpan", form)
cek("Edit tersimpan dan disaring", konfig.draf(a)["judul"] == form["judul"] and "<img" not in " ".join(konfig.draf(a)["paragraf"]))

# --- setuju
cek("Sebelum Setuju tidak ada tulisan ke WordPress", not wp_tulis and not wp_post)
konfig.ubah_draf(a, foto=None)
_, ke = post(f"/d/{a}/setuju", form)
cek("Tanpa foto tidak bisa disetujui", "belum ada foto" in ke and konfig.draf(a)["status"] == "draf")
stok = next(k for k in foto.katalog() if k.startswith("stok:envato/") and "haji-armuzna" not in k and k not in foto.baru_dipakai(a))  # tidak dipakai draf lain (aturan 7 hari)
post(f"/d/{a}/foto", {"k": stok})
cek("Foto stok terpasang, pratinjau kecil tampil", konfig.draf(a)["foto"] == stok and get("/foto?k=" + urllib.parse.quote(stok)).headers["Content-Type"] == "image/jpeg")
_, ke = post(f"/d/{a}/setuju", form)
cek("Tanpa akun WordPress tidak ada yang dikirim", "belum diisi" in ke and not wp_tulis)
post("/pengaturan", {"WP_NEWS_USER": "uji@example.com", "WP_NEWS_PASS": "abcd EFGH ijkl MNOP"})
besok = (konfig.kini() + dt.timedelta(days=1)).date()
wp_post.extend({"id": 1 + i, "status": "future", "date": f"{besok}T{t}", "title": f"lama {i}"} for i, t in enumerate(("07:00:00", "07:40:00", "09:10:00")))
r1, _ = post(f"/d/{a}/setuju", form); r2, ke2 = post(f"/d/{a}/setuju", form)
d = tunggu(a, "terkirim")
baru = [p for p in wp_post if p["id"] >= 5000]
cek("Setuju -> 1 post future (klik dua kali tidak dobel)", d.get("status") == "terkirim" and len(baru) == 1 and baru[0]["status"] == "future" and "sudah" in ke2.lower() + d["status"].replace("terkirim", "sudah"))
cek("Slot = besok 08:20 (07:00 dan 07:40 terisi)", baru and baru[0]["date"] == f"{besok}T08:20:00")
cek("Kategori, tag 34, foto, CTA, blok Gutenberg ikut", baru and baru[0]["categories"] == [29] and baru[0]["tags"][0] == 34 and 7 in baru[0]["tags"]
    and baru[0]["featured_media"] > 900 and "6281287292422" in baru[0]["content"] and "<!-- wp:paragraph -->" in baru[0]["content"])

# --- respons hilang setelah post dibuat
b1 = ids[1]
STOK_LAIN = [k for k in foto.katalog() if k.startswith("stok:envato/") and k != stok and "haji-armuzna" not in k and k not in foto.baru_dipakai(None)]  # satu foto = satu artikel (aturan 7 hari)
konfig.ubah_draf(b1, foto=STOK_LAIN[0], lint=[])
gagal_setelah_buat["v"] = True
n = len(wp_post); server.setujui(b1); d = tunggu(b1, "draf", "terkirim")
cek("Gagal kirim dikembalikan ke draf dengan catatan", d["status"] == "draf" and "Gagal kirim" in d["catatan"])
server.setujui(b1); d = tunggu(b1, "terkirim")
cek("Setuju ulang memakai post yang sudah ada (tidak dobel)", d["status"] == "terkirim" and len(wp_post) == n + 1)

# --- setuju semua
for j, i in enumerate(ids[2:6]):
    konfig.ubah_draf(i, foto=STOK_LAIN[1 + j] if j < 3 else None, lint=[] if j != 2 else [{"kode": "X", "level": "FAIL", "pesan": "x", "kutipan": ""}])
_, ke = post("/redaksi/setuju-semua", [("id", i) for i in ids[2:6]])
for i in ids[2:4]: tunggu(i, "terkirim")
jam = sorted(p["date"][11:16] for p in wp_post if p["id"] >= 5000)
cek("Setuju semua: 2 dikirim, tanpa foto & lint gagal dilewati", "2 artikel" in ke and "2 dilewati" in ke and konfig.draf(ids[4])["status"] == konfig.draf(ids[5])["status"] == "draf")
cek("Slot berurutan, 09:00 dilewati karena ada post 09:10", jam == ["08:20", "09:40", "10:20", "11:00"])
slot = terbit.slot_hari(besok)
cek("25 slot 07:00-23:00 tiap 40 menit; penuh -> tidak ada", len(slot) == 25 and slot[0].strftime("%H:%M") == "07:00" and slot[-1].strftime("%H:%M") == "23:00"
    and all((y - x).seconds == 2400 for x, y in zip(slot, slot[1:])) and terbit.slot_kosong(besok, slot) is None)
post(f"/d/{ids[4]}/tolak")
cek("Tolak", konfig.draf(ids[4])["status"] == "ditolak")

# --- gerbang foto kembar (13 Des 2026: foto utama sama dalam 7 hari ditahan)
kembar_id = ids[5]
konfig.ubah_draf(kembar_id, foto=STOK_LAIN[1], lint=[], status="draf", foto_saran=False)  # sama dengan draf yang sudah terkirim
cek("Foto utama kembar dalam 7 hari ditahan", "mirip dengan artikel lain" in (foto.alasan_tak_boleh(konfig.draf(kembar_id)) or ""))
konfig.ubah_draf(kembar_id, foto=STOK_LAIN[5])
cek("Foto berbeda lolos gerbang kembar", not foto.alasan_tak_boleh(konfig.draf(kembar_id)))
konfig.ubah_draf(kembar_id, status="ditolak", foto=None)

# --- kegiatan
teks = "Jemaah Elharamain Wisata mengikuti manasik di Jakarta.\n\nBagi jemaah, manasik membantu persiapan."
j = io.BytesIO(); g = Image.new("RGB", (1200, 800), (20, 90, 90)); ex = Image.Exif(); ex[0x010F] = "KameraRahasia"; g.save(j, "JPEG", exif=ex)
r, ke = post("/kegiatan", {"judul": "Manasik Jemaah Elharamain Wisata di Jakarta Berlangsung Tertib dan Khidmat", "isi": teks, "mode": "sendiri"})
did = ke.split("/d/")[1].split("?")[0]
post(f"/d/{did}/foto", {"k": stok}); _, ke = post(f"/d/{did}/setuju", {"judul": konfig.draf(did)["judul"], "isi": "\n\n".join(konfig.draf(did)["paragraf"]), "excerpt": ""})
cek("Kegiatan dengan foto stok ditolak", "foto asli" in ke and konfig.draf(did)["status"] == "draf")
post(f"/d/{did}/unggah", {"hak": "1", "keterangan": "manasik"}, files={"foto": ("a.jpg", j.getvalue(), "image/jpeg")})
k = konfig.draf(did)["foto"]
cek("Kegiatan dengan 1 gambar ditolak (minimal 3)", "minimal 3 gambar" in (foto.alasan_tak_boleh(konfig.draf(did)) or ""))
konfig.ubah_draf(did, sisipan=[k, k])
cek("Unggah foto asli diterima, metadata EXIF dibuang", k.startswith("unggah:") and foto.alasan_tak_boleh(konfig.draf(did)) is None and b"KameraRahasia" not in foto.siapkan(k))
_, ke = post(f"/d/{did}/unggah", {"hak": "1"}, files={"foto": ("a.jpg", b"bukan gambar", "image/jpeg")})
cek("Berkas bukan gambar ditolak", "bukan gambar" in ke)

# --- kegiatan otomatis dari album Drive
cek("Nama folder: bus/kota/maskapai dibuang, tanggal tidak ikut label",
    album.urai("15 NOVEMBER 26 12 HARI BUS 1") == (dt.date(2026, 11, 15), "12 Hari") and album.urai("29 JULI 2026 QATAR")[1] == ""
    and album.urai("29 NOVEMBER 2026 PLAT-SIL")[1] == "Platinum Silver" and album.urai("7 DESEMBER SILVER BUS 1") is None
    and album.label_grup(dt.date(2026, 11, 27), "Umrah Plus Mesir") == "Group November 2026 Umrah Plus Mesir")
album.segarkan_latar(paksa=True)
for _ in range(200):
    if not album.status["jalan"]: break
    time.sleep(0.1)
ada = [a["id"] for a in album.tersedia()]
cek("Daftar album: terbaru dulu; terklaim, sudah terbit, dan video/HEIC saja dilewati; haji ikut", ada == [G[0][0], G[1][0], G[2][0], H])
cek("Foto hari berangkat, video, HEIC, RAR tidak masuk daftar foto", len(album.berkas_album(G[0][0])) == 6)
cek("Jatah sudah terisi sebagian -> hanya sisanya yang dipra-centang", get("/riset").text.count(' data-saran=1 autocomplete="off"><span style="flex:1">') == 1)
konfig.ubah_draf(did, status="ditolak")
teks = get("/riset").text
cek("Riset menampilkan album + thumbnail, 2 pra-centang, form manual tetap ada",
    teks.count('value="album:') == 4 and teks.count(' data-saran=1 autocomplete="off"><span style="flex:1">') == 2
    and "/album-foto?a=" in teks and 'href="/kegiatan"' in teks)
contoh = album.cache()["albums"][0]["contoh"][0]
cek("Thumbnail album hanya untuk berkas terdaftar",
    get(f"/album-foto?a={G[0][0]}&id={contoh}").headers["Content-Type"] == "image/jpeg"
    and get(f"/album-foto?a={G[0][0]}&id=berkas-lain-xxxxxxxx").status_code == 404 and get(f"/album-foto?a=../draf&id={contoh}").status_code == 404)
n = len(panggilan)
post("/riset/tulis", {"pilih": "album:" + G[0][0], "mode": "langsung"})
g1 = next(i for i, d in konfig.semua_draf().items() if d.get("album") == G[0][0])
d = tunggu(g1, "draf", "gagal")
req = panggilan[-1][2]; isi = req["messages"][0]["content"]
foto_req = [Image.open(io.BytesIO(base64.b64decode(b["source"]["data"]))) for b in isi if b["type"] == "image"]
tulisan = " ".join(b.get("text", "") for b in isi)
cek("Claude menerima keterangan + maks 4 foto <= 1024 px", d.get("status") == "draf" and len(panggilan) == n + 1
    and len(foto_req) == 4 and max(max(x.size) for x in foto_req) <= 1024)
cek("Tanggal berangkat tidak dikirim; judul 60 hari dikirim", re.sub(r"(?i)\b(?:bulan\s+)?(?:januari|februari|maret|april|mei|juni|juli|agustus|september|oktober|november|desember)\b(?:\s+\d{4})?", "", d["judul_sumber"]) in tulisan and G[0][1] not in tulisan
    and str(HARI) not in tulisan and f"{HARI:%d/%m/%Y}" not in tulisan and POLA_LAMA in tulisan)
cek("Judul mirip dilewati, 3 pilihan tersimpan", d["judul"] == JUDUL_PILIHAN[1] and d["judul_pilihan"] == JUDUL_PILIHAN)
cek("Foto utama + 2 sisipan; foto yang disarankan dihindari tidak dipasang",
    d["foto"] == d["foto_kirim"][1] and d["sisipan"] == [d["foto_kirim"][0], d["foto_kirim"][3]] and foto.alasan_tak_boleh(d) is None)
cek("Album yang sudah punya draf hilang dari daftar dan tidak ditulis dua kali",
    G[0][0] not in [a["id"] for a in album.tersedia()] and server.mulai_tulis(["album:" + G[0][0]], "langsung") == 0)
teks = get(f"/d/{g1}").text
cek("Halaman edit: 3 pilihan judul, panel foto album, pratinjau sisipan", teks.count('name="judul_pilihan"') == 3 and "Foto album:" in teks
    and teks.count(tulis.KETERANGAN_FOTO) == 2)
cek("Foto album tidak muncul di pemilih foto artikel lain", "album Drive" not in get(f"/d/{ids[5]}").text)
form = {"judul": d["judul"], "judul_pilihan": JUDUL_PILIHAN[2], "excerpt": d["excerpt"], "kategori": "Kegiatan", "isi": "\n\n".join(d["paragraf"])}
post(f"/d/{g1}/simpan", form)
cek("Pilihan judul dipakai saat disimpan", konfig.draf(g1)["judul"] == JUDUL_PILIHAN[2])
berkas = [i for i, _ in album.berkas_album(G[0][0])]
terpakai = {foto.katalog()[k]["drive"] for k in [konfig.draf(g1)["foto"], *konfig.draf(g1)["sisipan"]]}
lain = [i for i in berkas if i not in terpakai]
lepas = konfig.draf(g1)["sisipan"][0]
post(f"/d/{g1}/lepas", {"k": lepas})
post(f"/d/{g1}/album", {"id": lain[0], "sebagai": "sisip"})
post(f"/d/{g1}/album", {"id": lain[1], "sebagai": "utama"})
d = konfig.draf(g1)
cek("Ganti utama, lepas, dan sisipkan dari album yang sama", lepas not in d["sisipan"] and foto.katalog()[d["foto"]]["drive"] == lain[1]
    and len(d["sisipan"]) == 2 and d["foto"] not in d["sisipan"])
_, ke = post(f"/d/{g1}/album", {"id": "berkas-lain-xxxxxxxx", "sebagai": "utama"})
cek("Foto di luar album ditolak", "tidak ada di album" in ke and konfig.draf(g1)["foto"] == d["foto"])
konfig.ubah_draf(g1, lint=[])
n = len(wp_post); form["judul"], form["judul_pilihan"] = konfig.draf(g1)["judul"], ""
post(f"/d/{g1}/setuju", form); d = tunggu(g1, "terkirim")
p = wp_post[-1]
cek("Setuju Kegiatan: kategori 24, foto utama + 2 blok gambar berketerangan", d["status"] == "terkirim" and len(wp_post) == n + 1
    and p["categories"] == [24] and p["featured_media"] > 900 and p["content"].count("<!-- wp:image ") == 2
    and p["content"].count(tulis.KETERANGAN_FOTO) == 2 and p["content"].rstrip().endswith("<!-- /wp:paragraph -->"))
post("/riset/tulis", {"pilih": ["album:" + G[1][0], "album:" + H], "mode": "antrean"})
for _ in range(200):
    if sum(len(a["pesanan"]) for a in konfig.muat("antrean.json", []) if a["status"] == "jalan") == 2: break
    time.sleep(0.05)
post("/draf/cek")
baru = [d for d in konfig.semua_draf().values() if d.get("album") in (G[1][0], H)]
cek("Antrean Kegiatan jadi 2 draf berfoto", len(baru) == 2 and all(d["status"] == "draf" and d["foto"] and d["sisipan"] for d in baru))

# --- Gemini tiruan (tanpa biaya)
import gemini
buf = io.BytesIO(); Image.new("RGB", (1600, 900), (11, 45, 84)).save(buf, "JPEG"); JPG = base64.b64encode(buf.getvalue()).decode()
baca_gambar = []


class GeminiTiruan:
    RequestException = requests.RequestException

    @staticmethod
    def post(url, timeout, json, headers):
        if json["model"] == gemini.MODEL_GAMBAR:
            isi = {"type": "image", "mime_type": "image/jpeg", "data": JPG}
        elif len(json["input"]) == 2:
            isi = {"type": "text", "text": baca_gambar.pop(0)}
        else:
            isi = {"type": "text", "text": '{"judul": "Aturan Umrah Baru", "poin": ["Periksa dokumen", "Biaya 999 juta", "Teliti visa"]}'}
        r = type("R", (), {"status_code": 200, "text": "", "json": lambda s: {"steps": [{"type": "model_output", "content": [isi]}]}})
        return r()


gemini.requests = GeminiTiruan
konfig.tulis_env({"GEMINI_API_KEY": "AIzaUJI-rahasia-gemini"})
dg = {"id": "gm1", "judul": "Aturan Umrah Baru", "excerpt": "Ringkas", "paragraf": ["Periksa dokumen dan visa."], "kategori": "Berita"}
konfig.ubah_draf("gm1", status="draf", **{k: v for k, v in dg.items() if k != "id"})
baca_gambar[:] = ["Aturan Umroh Baru 1 Periksa dokumen 2 Teliti visa", "Aturan Umrah Baru 1 Periksa dokumen 2 Teliti visa"]
kunci, salah = gemini.buat(konfig.draf("gm1"))
cek("Gemini: salah eja dibuat ulang, angka karangan dibuang", salah == "" and not baca_gambar and foto.buatan_ai(kunci))
server.pasang_gambar("gm1", kunci, salah)
cek("Gemini: non-haji jadi gambar utama", konfig.draf("gm1")["foto"] == kunci and not foto.alasan_tak_boleh(konfig.draf("gm1")))
konfig.ubah_draf("gm1", judul="Kuota Haji Khusus", foto=None)
server.pasang_gambar("gm1", kunci, "x")
d = konfig.draf("gm1")
cek("Gemini: haji hanya di badan artikel", d["sisipan"] == [kunci] and not d["foto"])
cek("Gemini: haji tidak boleh gambar AI sebagai utama", "foto asli" in foto.alasan_tak_boleh({**d, "foto": kunci}))
cek("Gemini: tanpa keterangan Dokumentasi", tulis.KETERANGAN_FOTO not in tulis.blok(["a", "b"], [{"id": 1, "url": "u", "alt": "a", "ai": True}])
    and tulis.KETERANGAN_FOTO in tulis.blok(["a", "b"], [{"id": 1, "url": "u", "alt": "a"}]))
cek("Gemini: kunci tersamar", konfig.samarkan("x AIzaUJI-rahasia-gemini") == "x ***")
get("/d/gm1"); get("/pengaturan")
cek("Gemini: tombol tampil", "Buat gambar (Gemini)" in halaman[-2] and "Kunci API Gemini" in halaman[-1])

# --- kutipan
import kutipan
Q = {"id": "VrIcXRnASac-1234", "pejabat": "Pejabat Uji", "jabatan": "Menteri", "sumber": "DPR RI", "acara": "Raker",
     "tanggal": "2026-11-30", "topik": ["pelunasan", "haji khusus"], "kutipan": "Ucapan <script>x</script> asli.",
     "video": "https://www.youtube.com/watch?v=VrIcXRnASac", "mulai": 1234.4, "selesai": 1251.5, "dicek": False}
Q2 = {**Q, "id": "VrIcXRnASac-9", "pejabat": "Wakil Uji", "topik": ["kesehatan"], "tanggal": "2026-12-01", "kutipan": "Istithaah dulu."}
n = kutipan.impor([Q, Q2, {"id": "rusak"}, {**Q, "id": "jahat", "video": "javascript:alert(1)"}])
cek("Kutipan: impor menolak data rusak", n == {"baru": 2, "diperbarui": 0, "tetap": 0, "rusak": 2})
cek("Kutipan: impor ulang tidak dobel", kutipan.impor([Q, Q2])["tetap"] == 2 and len(kutipan.semua()) == 2)
h = get("/kutipan?grup=semua").text
cek("Kutipan: terbaru di atas, tautan ke detik, teks aman", h.index("Istithaah") < h.index("asli.")
    and "watch?v=VrIcXRnASac&amp;t=1234s" in h and "<script>x" not in h and "data-salin" in h)
cek("Kutipan: filter topik, pejabat, kata", "Istithaah" not in get("/kutipan?topik=pelunasan").text
    and "asli." not in get("/kutipan?pejabat=Wakil+Uji").text and "1 kutipan ·" in get("/kutipan?cari=istithaah").text)
kutipan.impor([{**Q, "id": f"hal-{i}", "topik": ["umrah"], "kutipan": f"Ucapan umrah ke-{i}", "tanggal": "2026-11-29"} for i in range(12)])
h0 = get("/kutipan").text
cek("Kutipan: awal hanya topik umrah/umum, haji lewat filter", "Istithaah" in h0 and "asli." not in h0 and "asli." in get("/kutipan?grup=haji").text)
cek("Kutipan: 10 per halaman, ada halaman berikutnya", get("/kutipan?hal=0").text.count(">“Ucapan umrah ke-") == 9 and "Berikutnya (" in get("/kutipan?hal=0").text
    and get("/kutipan?hal=1").text.count(">“Ucapan umrah ke-") == 3)
r_, ke_ = post("/kutipan/hal-0/lewat", {"balik": "grup=semua&hal=0"})
cek("Kutipan: Lewati menyembunyikan, kembali ke filter yang sama", kutipan.semua()["hal-0"]["status"] == "lewat"
    and ke_ == "/kutipan?grup=semua&hal=0" and "ke-0<" not in get("/kutipan?hal=1").text and "ke-0" in get("/kutipan?status=lewat").text)
r_, ke_ = post("/kutipan/hal-0/layak", {"balik": "http://jahat.example/"})
cek("Kutipan: Layak, alamat kembali jahat ditolak", kutipan.semua()["hal-0"]["status"] == "layak" and ke_ == "/kutipan")
post("/kutipan/hal-0/baru", {})
post("/kutipan/VrIcXRnASac-1234/cek", {"nilai": "1"}); post("/kutipan/VrIcXRnASac-1234/dipakai", {"video_no": "12"})
kutipan.impor([{**Q, "kutipan": "Ditimpa"}, {**Q2, "kutipan": "Istithaah diperbaiki."}])
d = kutipan.semua()
cek("Kutipan: tanda web tidak ditimpa, yang belum disentuh diperbarui", d[Q["id"]]["dicek"] and d[Q["id"]]["video_no"] == "12"
    and d[Q["id"]]["kutipan"] != "Ditimpa" and d[Q2["id"]]["kutipan"] == "Istithaah diperbaiki.")
post("/kutipan/VrIcXRnASac-9/hapus"); kutipan.impor([Q2])
cek("Kutipan: yang dihapus tidak muncul lagi", "Istithaah" not in get("/kutipan").text)
r, ke = post("/kutipan/baru/simpan", {"kutipan": "Dari formulir", "pejabat": "P", "topik": "A, b", "video": "https://youtu.be/abcdefghijk", "mulai": "20:34"})
d = kutipan.semua().get("abcdefghijk-1234", {})
cek("Kutipan: tambah lewat formulir", d.get("topik") == ["a", "b"] and kutipan.tautan(d) == "https://youtu.be/abcdefghijk?t=1234s")
post("/kutipan/abcdefghijk-1234/simpan", {"kutipan": "Sudah diubah", "pejabat": "P", "dicek": "1"})
cek("Kutipan: ubah", kutipan.semua()["abcdefghijk-1234"]["kutipan"] == "Sudah diubah" and get("/kutipan/abcdefghijk-1234").status_code == 200
    and get("/kutipan/baru").status_code == 200)
PANJANG = " ".join(["Jemaah umrah diminta memeriksa paspor dan visa sebelum berangkat."] * 12)
kutipan.impor([{**Q, "id": "art-1", "topik": ["umrah"], "kutipan": PANJANG, "dicek": True}, {**Q, "id": "art-2", "kutipan": PANJANG}])
_, ke = post("/kutipan/artikel", {"pilih": ["art-2"]})
cek("Kutipan: belum dicek tidak boleh jadi artikel", "belum dicek" in ke)
_, ke = post("/kutipan/artikel", {"pilih": ["art-1"]})
did = kutipan.bahan_artikel(["art-1"])[0]
d = tunggu(did, "draf", "gagal", "ditolak_ai")
cek("Kutipan: jadi draf, belum terkirim", ke.startswith("/draf") and d.get("status") == "draf" and d["kategori"] == "Berita Umroh"
    and "t=1234s" in d["sumber_url"] and not any("allowlist" in t["pesan"] for t in d["lint"]))
_, ke = post("/kutipan/artikel", {"pilih": ["art-1"]})
cek("Kutipan: tidak dibuat dua kali", "sudah pernah" in ke)
_, ke = post("/kutipan/artikel", {"pilih": ["art-2"], "belum_dicek": "1"})
did = kutipan.bahan_artikel(["art-2"], False)[0]
d = tunggu(did, "draf", "gagal", "ditolak_ai")
cek("Kutipan: draf belum dicek ditandai", d.get("status") == "draf" and d.get("belum_dicek") and "belum dicek" in get(f"/d/{did}").text)
konfig.ubah_draf(did, lint=[])
pesan_semua = server.setujui_semua([did])
cek("Kutipan: belum dicek tidak ikut Setuju semua", pesan_semua.startswith("0 artikel") and konfig.draf(did)["status"] == "draf")
cek("Kutipan: POST tanpa Origin ditolak", requests.post(WEB + "/kutipan/impor", timeout=10).status_code == 403)

# --- tab video
import video
LINK = video.SITUS + "contoh-artikel-umrah/"
video.artikel_terbaru = lambda n=30: [{"judul": "Jemaah Umrah Diminta Memeriksa Paspor", "link": LINK}]
video.ambil_artikel = lambda link: {"judul": "Jemaah Umrah Diminta Memeriksa Paspor dan Visa", "link": link, "teks": "Jemaah diminta teliti."}
video.penulis = lambda teks: {"judul_layar": "Periksa Paspor", "caption": "Periksa dokumen.",
                              "segmen": [{"narasi": "Jemaah umrah diminta <b>teliti</b>.", "footage": "jemaah memegang paspor"}] * 6}
cek("Video: halaman menawarkan artikel tayang", "Jemaah Umrah Diminta" in get("/video").text)
_, ke = post("/video/tambah", {"pilih": [LINK], "link": ""}); _, ke2 = post("/video/tambah", {"link": LINK})
vid = next(iter(video.semua()))
cek("Video: ditambah sekali saja", len(video.semua()) == 1 and "Sudah ada" in ke2)
post(f"/video/{vid}/naskah")
for _ in range(100):
    if not video.semua()[vid].get("proses"): break
    time.sleep(0.05)
h = get("/video").text
cek("Video: naskah, salin, teks aman", video.semua()[vid]["naskah"].count("\n") == 5 and "Salin naskah" in h and "<b>teliti</b>" not in h)
post(f"/video/{vid}/simpan", {"status": "disetujui", "nomor": "150", "naskah": "Baris baru.", "caption": "C", "footage": "F", "judul_layar": "J"})
cek("Video: status dan nomor tersimpan", video.semua()[vid]["status"] == "disetujui" and video.semua()[vid]["nomor"] == "150")
cek("Video: POST tanpa Origin ditolak", requests.post(WEB + "/video/tambah", timeout=10).status_code == 403)
post(f"/video/{vid}/hapus")
cek("Video: hapus", "Baris baru." not in get("/video").text)

# --- tombol Setujui & Buang di daftar Redaksi
contoh = {"kategori": "Berita Umroh", "judul": "Draf Tombol Uji", "excerpt": "x", "paragraf": ["Isi uji tombol."], "tag": ["umrah"],
          "foto": foto.sarankan({"id": "tb1", "kategori": "Berita", "judul": "umrah"}), "lint": []}
konfig.ubah_draf("tb1", status="draf", **contoh); konfig.ubah_draf("tb2", status="draf", **{**contoh, "judul": "Draf Buang Uji"})
h = get("/redaksi").text
cek("Redaksi: tombol Setujui dan Buang di kartu", 'action="/d/tb1/setuju"' in h and 'action="/d/tb2/tolak"' in h)
_, ke = post("/d/tb2/tolak")
cek("Redaksi: Buang dari daftar", konfig.draf("tb2")["status"] == "ditolak")
_, ke = post("/d/tb1/setuju")
d = tunggu("tb1", "terkirim", "draf")
cek("Redaksi: Setujui dari daftar tidak mengubah isi", d["paragraf"] == ["Isi uji tombol."] and d["judul"] == "Draf Tombol Uji" and "Disetujui" in ke)


# --- travel (Instagram tiruan, tanpa jaringan)
import travel
def _ig(akun):
    if akun == "kecil.akun": return [{**m, "_pengikut": 19999} for m in _ig("abc.travel")]
    if akun == "rusak.akun": raise ValueError("halaman embed tidak memuat data")
    mk = lambda kode, suka, kom, cap, tipe="GraphVideo": {"shortcode": kode, "__typename": tipe, "display_url": "https://jahat.example/x.jpg",
        "edge_media_to_caption": {"edges": [{"node": {"text": cap}}]}, "edge_liked_by": {"count": suka},
        "edge_media_to_comment": {"count": kom}, "taken_at_timestamp": int(time.time()) - 3600, "_pengikut": 25000}
    return [mk(akun[:3] + "AAAAA", 100, 3, "Tips <script>x</script> tawaf Rukun Yamani"), mk(akun[:3] + "BBBBB", 120, 2, "Promo paket umrah Rp 30 juta DP ringan"),
            mk(akun[:3] + "CCCCC", 110, 1, "Doa di Multazam"), mk(akun[:3] + "DDDDD", 900, 80, "Seri tips muthawif viral", "GraphSidecar")]
konfig.simpan("travel.json", {"akun": ["abc.travel", "rusak.akun"], "berita": [], "posting": {}, "gagal": {}})
baru, gagal_t = travel.perbarui(ambil=_ig, jeda=0)
dt_ = travel.data()
cek("Travel: ambil, gagal satu akun tidak menggagalkan yang lain", baru == 4 and "rusak.akun" in gagal_t and len(dt_["posting"]) == 4)
cek("Travel: gambar jahat ditolak (host bukan Instagram)", not any(p.get("ada_gambar") for p in dt_["posting"].values()))
h = get("/travel").text
cek("Travel: paling viral di atas, XSS aman", h.index("Seri tips muthawif") < h.index("Doa di Multazam") and "<script>x" not in h and "viral 7.8" in h)
cek("Travel: awal hanya tips & berita, promo disembunyikan", "Promo paket umrah" not in h and "Doa di Multazam" in h)
cek("Travel: promo diberi tanda, filter Promo", '>promo</span>' in get("/travel?isi=semua").text and "Promo paket umrah" in get("/travel?isi=promo").text and "Doa di Multazam" not in get("/travel?isi=promo").text)
cek("Travel: topik umrah/haji (nama lembaga tak dihitung)", [travel.topik_isi(x) for x in ("Tips tawaf dan doa di Multazam", "Komitmen Kementerian Haji dan Umrah: penetapan BIPIH, tarif embarkasi turun", "Wamenhaj: pagu termurah umrah Rp29,6 juta", "Kuota haji 2027 dan pelunasan", "Kabar terbaru dari suasana kota")] == ["umrah", "haji", "umrah", "haji", "umum"])
cek("Travel: awal hanya topik umrah, haji lewat filter", "Doa di Multazam" in get("/travel").text)
cek("Travel: klasifikasi isi", [travel.jenis_isi(x) for x in ("Tips tawaf: jangan lupa doa", "Arab Saudi umumkan aturan visa terbaru", "Promo umrah 27 juta, hubungi WhatsApp", "Testimoni kepulangan jemaah", "Keberangkatan Jamaah Umrah X, doa tawaf")] == ["tips", "berita", "promo", "lain", "lain"])
post("/travel/abcAAAAA/bahan", {}); post("/travel/abcBBBBB/lewat", {}); post("/travel/abcCCCCC/catat", {"catatan": "ide reel doa"})
d_ = travel.data()["posting"]
cek("Travel: status dan catatan", d_["abcAAAAA"]["status"] == "bahan" and d_["abcBBBBB"]["status"] == "lewat" and d_["abcCCCCC"]["catatan"] == "ide reel doa")
travel.perbarui(ambil=_ig, jeda=0)
cek("Travel: pembaruan ulang tidak menimpa status/dobel", len(travel.data()["posting"]) == 4 and travel.data()["posting"]["abcAAAAA"]["status"] == "bahan")
cek("Travel: yang dilewati tersembunyi, bisa dicari", "Promo paket umrah" not in get("/travel").text and "Promo paket umrah" in get("/travel?status=lewat&isi=semua").text)
konfig.simpan("travel.json", {**travel.data(), "akun": ["abc.travel", "kecil.akun"]})
travel.perbarui(ambil=_ig, jeda=0)
cek("Travel: akun di bawah 20 rb tidak ditampilkan", all(p["akun"] != "kecil.akun" for p in travel.data()["posting"].values())
    and travel.data()["pengikut"]["kecil.akun"] == 19999 and travel.data()["pengikut"]["abc.travel"] == 25000 and "25 rb" in get("/travel").text)
konfig.simpan("travel.json", {**travel.data(), "akun": ["abc.travel", "rusak.akun"]})
post("/travel/akun", {"akun": "https://www.instagram.com/Akun.Baru/?hl=id"}); post("/travel/akun", {"akun": "x y;z"})
cek("Travel: tambah akun, nama jahat ditolak", "akun.baru" in travel.data()["akun"] and len(travel.data()["akun"]) == 3)
post("/travel/akun", {"akun": "akun.baru", "hapus": "1"})
konfig.simpan("travel.json", {**travel.data(), "akun": ["abc.travel"], "berita": ["ber.kecil"]})
def _ig2(a):
    return [{**m, "_pengikut": 300} for m in _ig("ber.kecil-x")] if a == "ber.kecil" else _ig(a)
travel.perbarui(ambil=_ig2, jeda=0)
ber = [p for p in travel.data()["posting"].values() if p.get("kelompok") == "berita"]
cek("Travel: akun berita kecil tetap diambil (tanpa batas 20 rb), kelompok tersimpan", len(ber) == 4 and all(p["akun"] == "ber.kecil" for p in ber)
    and travel.data()["pengikut"]["ber.kecil"] == 300)
cek("Travel: filter kelompok berita, urut terbaru, akun berita terlihat", "Seri tips muthawif" in get("/travel?kelompok=berita").text
    and "@abc.travel" not in get("/travel?kelompok=berita").text.split("Akun yang dipantau")[1].split("</form>")[-1] and "@ber.kecil" in get("/travel?kelompok=berita").text)
post("/travel/akun", {"akun": "ber.lain", "kelompok": "berita"})
cek("Travel: tambah akun ke kelompok berita", "ber.lain" in travel.data()["berita"] and "ber.lain" not in travel.data()["akun"])
cek("Travel: hapus akun", "akun.baru" not in travel.data()["akun"])
r_, ke_ = post("/travel/../x/bahan", {})
cek("Travel: kode jahat ditolak", travel.gambar("../../etc/passwd") is None and travel.gambar("tidakada1") is None)

# --- berita daerah disaring
D_ = lambda j, u="https://news.detik.com/berita/x", n="Detik": riset.daerah({"judul": j, "url": u, "nama": n})
cek("Daerah: disaring", all((D_("Kasus Penipuan Umrah Karanganyar Dilaporkan"), D_("Bupati berangkatkan umrah juara MTQ"),
    D_("Jemaah Diminta Teliti", "https://kalteng.antaranews.com/berita/1"), D_("Jemaah Diminta Teliti", "https://solo.tribunnews.com/1"),
    D_("Jemaah Diminta Teliti", "https://www.detik.com/jatim/berita/d-1"), D_("Kemenhaj Kepri Awasi PIHK"))))
cek("Daerah: nasional dan Saudi tetap lolos", not any((D_("Kemenhaj Tetapkan Referensi Biaya Umrah"), D_("Kuota Haji Khusus 2027 di Jakarta"),
    D_("Hujan Guyur Makkah dan Madinah, Jemaah Umrah Diimbau"), D_("Saudi Terbitkan Aturan Umrah", "https://www.tribunnews.com/haji/1"))))

# --- pemulihan & rahasia
konfig.ubah_draf(ids[10], status="mengirim", kategori="Berita", judul="x", paragraf=["x"])
n = len(wp_tulis); server.pulihkan(); time.sleep(0.3)
cek("Restart tidak mengirim ulang otomatis", konfig.draf(ids[10])["status"] == "draf" and len(wp_tulis) == n)
for p in ("/riset", "/draf", "/redaksi", "/pengaturan", f"/d/{a}"):
    get(p)
semua = "".join(halaman) + log.getvalue() + "".join(open(os.path.join(r, f), errors="ignore").read() for r, _, fs in os.walk(konfig.DATA) for f in fs if f.endswith((".json", ".jsonl", ".txt")))
cek("Rahasia tidak muncul di halaman, log, atau data", not any(x in semua for x in (RAHASIA_API, RAHASIA_WP, "uji@example.com")))
cek("Samaran galat", konfig.samarkan(f"x {RAHASIA_API} {RAHASIA_WP}") == "x *** ***")

sys.stdout = asli_stdout
print(f"\n{len(lulus)} lulus, {len(gagal)} gagal; berkas uji di {TMP}")
sys.exit(1 if gagal else 0)
