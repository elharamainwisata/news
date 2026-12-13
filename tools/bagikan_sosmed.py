#!/usr/bin/env python3
"""Bagikan artikel News yang BARU TAYANG ke sosmed lewat Tebar (tanpa AI), perintah Juragan 12 Des 2026:
"share ke sosmed diaktifkan lagi, gambar bawaan saja, pakai topik; trafik news jeblok, harus digenjot".
- Threads (2 akun): gambar bawaan artikel + teks unik per akun + topic_tag.
- Facebook Page News Elharamain Wisata (+ Page Elharamain Haji untuk artikel haji): teks + kartu tautan (gambar bawaan dari OG).
- Setiap artikel dibagikan sekali (ledger). Jendela: tayang dalam JENDELA_MENIT terakhir.
Pakai: bagikan_sosmed.py [--kering] [--maks N] [--jendela MENIT]"""
import argparse, subprocess, datetime as dt, html, json, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tebar_mcp import Tebar

SITUS = "https://public-api.wordpress.com/wp/v2/sites/257737206/posts"
LEDGER = os.path.expanduser("~/.openclaw/workspace-threads/sosmed-ledger.json")
TH_A, TH_B = "dc02f2af-b254-472e-bc37-183852dff7bc", "107e6490-6f1d-4629-8ef5-1330c587ff7e"   # elharamainnews, newselharamainwisata
IG_NEWS = "3727641a-1c01-4431-b91c-1c0cb934e3f3"  # instagram elharamainnews (3,3 rb); IG tak punya tautan klik: hanya konten NON-haji berfoto (Dhiyaa 12 Des: IG jangan haji saja)
IG_MAKS_HARI = 4
FB_NEWS, FB_HAJI = "1a0a725c-7843-4f41-a8d0-71c5fa0513eb", "7c6bc60a-41b2-47a0-aa11-29ec9b93c20f"
WIB = dt.timezone(dt.timedelta(hours=7))

def bersih(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def topik(judul):
    j = judul.lower()
    if "nusuk" in j: return "Nusuk"
    if re.search(r"turki|mesir|piramida|petra|yordania|dubai|aqsa|kubah|wisata religi|sungai nil|museum|cappadocia|bursa", j): return "Wisata Halal"
    if re.search(r"fikih|fiqih|hukum |dam |fidyah|rukun|wajib umrah|larangan ihram", j): return "Fikih Haji dan Umrah"
    if "haji" in j: return "Haji 2027" if "2027" in j or "1448" in j else "Haji"
    return "Umroh"

def ambil_artikel(jendela):
    sejak = (dt.datetime.now(WIB) - dt.timedelta(minutes=jendela)).strftime("%Y-%m-%dT%H:%M:%S")
    u = SITUS + "?" + urllib.parse.urlencode({"after": sejak, "per_page": 30, "orderby": "date", "order": "asc",
        "_fields": "id,date,link,title,excerpt,content,jetpack_featured_media_url,status"})
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
    return [p for p in d if p.get("status") == "publish"]

def muat():
    try: return json.load(open(LEDGER))
    except Exception: return {"dibagikan": {}}

def simpan(l):
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    tmp = LEDGER + ".tmp"; json.dump(l, open(tmp, "w"), ensure_ascii=False, indent=1); os.replace(tmp, LEDGER)

def gambar_isi(p, maks=6):
    urut = []
    for u in [p.get("jetpack_featured_media_url") or ""] + re.findall(r'<img[^>]+src="([^"]+)"', p.get("content", {}).get("rendered", "")):
        u = u.split("?")[0]
        if u and u not in urut and re.search(r"\.(jpe?g|png|webp)$", u, re.I): urut.append(u)
    return urut[:maks]

def tagar(judul, tag):
    j = judul.lower(); t = ["#umroh", "#elharamainwisata", "#elharamainnews"]
    if tag == "Wisata Halal": t += ["#wisatahalal", "#wisataislami"]
    for k, h in (("turki", "#turki"), ("mesir", "#mesir"), ("dubai", "#dubai"), ("aqsa", "#aqsa"), ("yordania", "#yordania"), ("madinah", "#madinah"), ("makkah", "#makkah"), ("nabawi", "#masjidnabawi"), ("quba", "#masjidquba"), ("ihram", "#ihram")):
        if k in j: t.append(h)
    return " ".join(t + ["#travelumroh", "#umrohsesuaisunnah"])[:300]

def teks(p):
    judul = bersih(p["title"]["rendered"]); ex = bersih(p["excerpt"]["rendered"]).replace("[…]", "").replace("[&hellip;]", "").strip()
    if len(ex) > 220: ex = ex[:217].rsplit(" ", 1)[0] + "..."
    link = p["link"]
    a = f"{judul}\n\n{ex}\n\n{link}"
    b = f"{ex}\n\nSelengkapnya di Elharamain News: {judul}\n{link}"
    f = f"{judul}\n\n{ex}"
    return judul, ex, link, a[:500], b[:500], f

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--kering", action="store_true"); ap.add_argument("--maks", type=int, default=4); ap.add_argument("--jendela", type=int, default=150)
    o = ap.parse_args()
    if not o.kering:  # sebar ulang foto bawaan artikel terjadwal agar tidak berulang berdekatan (foto_sebar.py)
        try:
            subprocess.run(["/home/khaeruddien/elharamain-news/web-redaksi/venv/bin/python", os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto_sebar.py"), "--terap"], timeout=240, capture_output=True)
        except Exception as e:
            print("foto_sebar gagal:", str(e)[:120], flush=True)
    ledger = muat(); baru = [p for p in ambil_artikel(o.jendela) if str(p["id"]) not in ledger["dibagikan"]][:o.maks]
    print(f"{dt.datetime.now(WIB):%H:%M} artikel baru belum dibagikan: {len(baru)}", flush=True)
    if not baru: return
    t = None if o.kering else Tebar()
    sisa = {}
    if t:
        for akun in (TH_A, TH_B, FB_NEWS, FB_HAJI, IG_NEWS):
            try:
                m = re.search(r"(\d+)/(\d+)", str(t.panggil("get_publishing_limits", account_id=akun)))
                sisa[akun] = int(m[2]) - int(m[1]) if m else 99
            except Exception:
                sisa[akun] = 99
        print("sisa kuota 24 jam:", {k[:4]: v for k, v in sisa.items()}, flush=True)
    for p in baru:
        judul, ex, link, ta, tb, tf = teks(p); tag = topik(judul); gambar = (p.get("jetpack_featured_media_url") or "").split("?")[0]
        haji = "haji" in judul.lower()
        # Juragan 12 Des: haram bahas haji reguler, kurangi haji: bagikan hanya haji khusus/plus atau yang terkait umrah
        if re.search(r"(?i)haji\s+reguler|reguler", judul + " " + ex) or (
                haji and not re.search(r"(?i)umr[ao]h|haji khusus|haji plus|pihk|ppiu", judul + " " + ex)):
            print(f"- {p['id']} DILEWATI (haji reguler/umum): {judul[:60]}", flush=True)
            continue
        print(f"- {p['id']} [{tag}] {judul[:70]} | gambar: {'ada' if gambar else 'TIDAK ADA'} | haji:{haji}")
        if o.kering: continue
        # Juragan 12 Des: gambar jangan kembar berurutan. Bila gambar bawaan sama dengan 8 posting terakhir, pakai gambar lain dari isi artikel, atau tanpa gambar.
        terakhir = [v.get("gambar") for v in sorted(ledger["dibagikan"].values(), key=lambda v: v.get("waktu", ""))[-8:]]
        if gambar and gambar in terakhir:
            alt = [u for u in gambar_isi(p) if u not in terakhir]
            print(f"  gambar kembar dengan posting terakhir -> {'ganti: ' + alt[0].split('/')[-1] if alt else 'tanpa gambar'}", flush=True)
            gambar = alt[0] if alt else ""
        hasil = {"waktu": dt.datetime.now(WIB).isoformat(timespec="seconds"), "judul": judul, "topik": tag, "gambar": gambar}
        try:  # Threads akun utama langsung (gambar bawaan + topik)
            arg = dict(account_ids=[TH_A], text=ta, threads={"topic_tag": tag})
            if gambar: arg["media_urls"] = [gambar]; arg["media_alt_texts"] = [judul[:300]]
            hasil["threads_a"] = t.panggil("create_post", **arg)
        except Exception as e:
            hasil["threads_a_galat"] = str(e)[:300]; print("  Threads A gagal:", str(e)[:200], flush=True)
        try:  # akun kedua dijadwalkan +150 menit: Jetpack sudah memposting judul saja ke akun ini saat tayang, jangan kembar berdekatan
            arg = dict(account_ids=[TH_B], text=tb, threads={"topic_tag": tag},
                       scheduled_at=(dt.datetime.now(WIB) + dt.timedelta(minutes=150)).strftime("%Y-%m-%dT%H:%M:%S+07:00"))
            if gambar: arg["media_urls"] = [gambar]; arg["media_alt_texts"] = [judul[:300]]
            hasil["threads_b"] = t.panggil("create_post", **arg)
        except Exception as e:
            hasil["threads_b_galat"] = str(e)[:300]; print("  Threads B gagal:", str(e)[:200], flush=True)
        for akun in ([FB_NEWS] + ([FB_HAJI] if haji else [])):
            if t and sisa.get(akun, 99) < 2:
                hasil['fb_lewati_' + akun[:4]] = 'kuota harian hampir habis'; continue
            try:
                hasil["fb_" + akun[:4]] = t.panggil("create_post", account_ids=[akun], text=tf, facebook={"link": link})
            except Exception as e:
                hasil["fb_galat_" + akun[:4]] = str(e)[:300]; print("  Facebook gagal:", str(e)[:200], flush=True)
        gal = gambar_isi(p)
        ig_hari = sum(1 for v in ledger["dibagikan"].values() if v.get("waktu", "")[:10] == dt.datetime.now(WIB).strftime("%Y-%m-%d") and "ig" in v)
        if not haji and len(gal) >= 1 and ig_hari < IG_MAKS_HARI and sisa.get(IG_NEWS, 99) >= 2:
            try:
                kap = f"{judul}\n\n{ex}\n\nBaca selengkapnya di news.elharamainwisata.com (link di bio).\n\n{tagar(judul, tag)}"
                hasil["ig"] = t.panggil("create_post", account_ids=[IG_NEWS], text=kap[:2200], media_urls=gal,
                                        media_alt_texts=[judul[:300]] * len(gal), instagram={"format": "feed"})
            except Exception as e:
                hasil["ig_galat"] = str(e)[:300]; print("  Instagram gagal:", str(e)[:200], flush=True)
        ledger["dibagikan"][str(p["id"])] = hasil; simpan(ledger); time.sleep(3)

if __name__ == "__main__":
    main()
