#!/usr/bin/env python3
"""Ranking berita sore dan tayang setelah Juragan memilih.

venv/bin/python pagi.py ranking        kumpulkan berita, beri peringkat (tanpa AI), cetak daftarnya
venv/bin/python pagi.py pilih 1 3 5    tulis (Claude, berbayar), perbaiki lint, jadwalkan (>=17.00: besok pagi)
Semua perubahan draf lewat web lokal (server.py harus hidup).
"""
import datetime as dt, json, re, sys, time, urllib.error, urllib.parse, urllib.request

import konfig, riset, terbit

WEB = "http://127.0.0.1:8787"
BANYAK = 15
POKOK = {"Berita Umroh": 50, "Tips Umroh": 40, "Umroh & Haji": 50, "Nusuk": 50, "Media Arab": 35, "Fiqih": 20, "Berita": 15,
         "Dunia Islam": 15, "Wisata Halal": 15, "Sejarah Islam": 10}
PENTING = re.compile(r"(?i)\b(visa|aturan|ketentuan|wajib|larang\w*|penipuan|waspada|pelunasan|jadwal|biaya|kuota|"
                     r"nusuk|raudhah|resmi|2027|umrah|umroh|haji khusus|haji plus|vaksin|paspor|bandara)\b")
SEREMONI = re.compile(r"(?i)\b(sambut\w*|sinergi|silaturahmi|audiensi|wafat|innalill?ah\w*|lantik|dilantik|rapat|rakor|"
                      r"apresiasi|kunjungan|mou|kolaborasi)\b")


class _TanpaAlih(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def kirim(jalur, isian=()):
    r = urllib.request.Request(WEB + jalur, data=urllib.parse.urlencode(list(isian)).encode(),
                               headers={"Origin": WEB, "Content-Type": "application/x-www-form-urlencoded"})
    try:
        urllib.request.build_opener(_TanpaAlih).open(r, timeout=120)
    except urllib.error.HTTPError as e:
        if e.code != 303:
            raise
        pesan = urllib.parse.parse_qs(urllib.parse.urlsplit(e.headers.get("Location", "")).query)
        return " ".join(pesan.get("p", []))
    return ""


def tunggu(ids, sibuk, detik):
    akhir = time.time() + detik
    while time.time() < akhir:
        if not any((konfig.draf(i) or {}).get("status") in sibuk for i in ids):
            return
        time.sleep(5)


TEMA = [("pelunasan", r"pelunasan|lunasi|lunas|bipih|bpih|cicil|biaya haji|biaya pelunasan"),
        ("istithaah", r"istit\w*ah|istitha|kesehatan haji|tim medis"),
        ("fikih", r"fikih|fiqih|fatwa|musyrif|mui\b"),
        ("petugas", r"petugas|ppih|pengawas|seleksi"),
        ("ppiu", r"ppiu|verifikasi|travel umrah|himpuh|amphuri"),
        ("nusuk", r"nusuk"), ("visa", r"visa"), ("bagasi", r"bagasi|bandara|koper"),
        ("dana-haji", r"dana haji|keuangan haji|bpkh|investasi|danantara"),
        ("ekonomi-haji", r"bappenas|produk (lokal|nasional)|ekosistem ekonomi|perlindungan jam")]


def tema(judul):
    j = judul.lower()
    return next((n for n, p in TEMA if re.search(p, j)), None)


def nilai(k, sekarang):
    umur = (sekarang - dt.datetime.fromisoformat(k["waktu"])).total_seconds() / 3600
    n = POKOK.get(k["kategori"], 10) + max(0, 40 - umur / 2)
    n += min(24, 8 * len({m.lower() for m in PENTING.findall(k["judul"])}))
    n += 10 if any(x in k["url"] for x in ("haji.go.id", "bpkh.go.id", "spa.gov.sa", "himpuh.or.id", "amphuri.org")) else 0
    n -= 30 if SEREMONI.search(k["judul"]) else 0
    n -= 10 if k.get("reguler") else 0
    n += 20 if riset.UMRAH.search(k["judul"]) else 0  # umrah diperbanyak, bukan hanya haji
    return n


def peringkat():
    r, draf, sekarang = konfig.muat("riset.json", {"kandidat": []}), konfig.semua_draf(), konfig.kini()
    ditulis = [riset.token(d[x]) for d in draf.values() for x in ("judul_sumber", "judul") if d.get(x)]
    calon = [k for k in r["kandidat"] if k["id"] not in draf
             and not any(riset.sama_topik(riset.token(k["judul"]), t) for t in ditulis)]
    pilih, per = [], {}
    for k in sorted(calon, key=lambda k: -nilai(k, sekarang)):
        if per.get(k["kategori"], 0) >= 8:
            continue
        if any(riset.sama_topik(riset.token(k["judul"]), riset.token(p["judul"])) for p in pilih):
            continue  # satu topik satu berita (Juragan 11 Des 2026)
        if tema(k["judul"]) and tema(k["judul"]) in {tema(p["judul"]) for p in pilih}:
            continue  # satu TEMA satu berita (pelunasan, istithaah, fikih, dst.)
        per[k["kategori"]] = per.get(k["kategori"], 0) + 1
        pilih.append(k)
        if len(pilih) == BANYAK:
            break
    return pilih


def ranking():
    lama = konfig.muat("riset.json", {}).get("waktu")
    kirim("/riset/kumpulkan")
    akhir = time.time() + 600
    while konfig.muat("riset.json", {}).get("waktu") == lama and time.time() < akhir:
        time.sleep(5)
    segar = konfig.muat("riset.json", {}).get("waktu") != lama
    try:  # judul usulan (1 panggilan Claude langganan, token kecil) dan pantau IG travel; gagal tidak menghentikan ranking
        import judul_usulan
        judul_usulan.isi()
        judul_usulan.isi_album()
    except Exception as e:
        print(f"(judul usulan dilewati: {type(e).__name__})")
    try:
        kirim("/travel/perbarui")
    except Exception as e:
        print(f"(IG travel dilewati: {type(e).__name__})")
    daftar = peringkat()
    konfig.simpan("pagi.json", {"tanggal": konfig.kini().date().isoformat(), "daftar": [k["id"] for k in daftar],
                                "dipilih": []})
    print(f"📰 Ranking berita {konfig.kini():%d/%m %H.%M}")
    if not segar:
        print("⚠️ Pengumpulan berita baru gagal; ini daftar lama.")
    for i, k in enumerate(daftar, 1):
        t = dt.datetime.fromisoformat(k["waktu"])
        print(f"\n{i}. {k['judul']}\n   {k['kategori']} · {k['nama']} · {t:%d/%m %H.%M}")
    print("\nBalas: pilih 1 3 5" if daftar else "\nTidak ada berita baru.")


def pilih(nomor):
    p = konfig.muat("pagi.json", {})
    if not terbit.ranking_berlaku(p, konfig.kini().date()):
        sys.exit("Ranking sudah kedaluwarsa. Jalankan: pagi.py ranking")
    if not nomor or any(not 1 <= n <= len(p["daftar"]) for n in nomor):
        sys.exit(f"Nomor harus 1-{len(p['daftar'])}")
    if not terbit.siap():
        sys.exit("Akun WordPress belum diisi di Pengaturan web; belum ada yang ditulis.")
    ids = list(dict.fromkeys(p["daftar"][n - 1] for n in nomor))
    konfig.simpan("pagi.json", {**p, "dipilih": list(dict.fromkeys(p.get("dipilih", []) + ids))})
    kirim("/riset/tulis", [("pilih", i) for i in ids] + [("mode", "langsung")])
    tunggu(ids, ("antre_tulis", "menulis"), 1800)
    siap = [i for i in ids if (konfig.draf(i) or {}).get("status") == "draf"]
    if siap:
        kirim("/redaksi/setuju-semua", [("id", i) for i in siap])
        time.sleep(3)
        tunggu(siap, ("antre_kirim", "mengirim"), 600)
    for did in ids:
        d = konfig.draf(did) or {}
        judul = d.get("judul") or d.get("judul_sumber") or did
        if d.get("status") == "terkirim":
            print(f"✅ {d.get('jadwal', '')[:16].replace('T', ' ')} {judul}\n   {d.get('link', '')}")
            continue
        gagal = [t["pesan"] for t in d.get("lint", []) if t["level"] == "FAIL"]
        sebab = d.get("catatan") or ("lint: " + "; ".join(gagal[:3]) if gagal else "") \
            or ("belum ada foto" if d.get("status") == "draf" and not d.get("foto") else d.get("status", "tidak dikenal"))
        print(f"❌ {judul}\n   Belum tayang: {sebab}\n   https://news.elharamain.id/d/{did}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["ranking"]:
        ranking()
    elif sys.argv[1:2] == ["pilih"]:
        pilih([int(x) for x in re.findall(r"\d+", " ".join(sys.argv[2:]))])
    else:
        sys.exit(__doc__)
