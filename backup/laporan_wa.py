#!/usr/bin/env python3
"""Laporan WA harian Elharamain News (pengganti routine cloud, 2026-11-09).

Mengambil post TERBIT kemarin (WIB) dari API publik WordPress.com situs 257737206,
menyusun pesan per kategori, lalu mengirim ke grup WA redaksi lewat OneSender.
Kredensial: ~/.config/elharamain-news/onesender.env (ONESENDER_URL, ONESENDER_KEY, ONESENDER_GROUP).

Pakai: laporan_wa.py [--tanggal YYYY-MM-DD] [--kirim]   (tanpa --kirim = hanya tampilkan)
"""
import argparse, datetime as dt, html, json, os, sys, urllib.request, urllib.parse

SITE = "257737206"
API = f"https://public-api.wordpress.com/wp/v2/sites/{SITE}"
WIB = dt.timezone(dt.timedelta(hours=7))
UA = {"User-Agent": "elharamain-news-laporan/1.0"}
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus",
         "September", "Oktober", "November", "Desember"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BATAS = 3500


def env():
    p = os.path.expanduser("~/.config/elharamain-news/onesender.env")
    d = {}
    for line in open(p):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            d[k.strip()] = v.strip()
    return d


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def ambil(tgl):
    awal = dt.datetime.combine(tgl, dt.time(0, 0), WIB)
    akhir = awal + dt.timedelta(days=1)
    q = urllib.parse.urlencode({
        "after": awal.isoformat(), "before": akhir.isoformat(), "per_page": 100,
        "orderby": "date", "order": "asc", "status": "publish",
        "_fields": "id,title,link,categories,date"})
    posts = get(f"{API}/posts?{q}")
    kat = {c["id"]: html.unescape(c["name"]) for c in get(f"{API}/categories?per_page=100&_fields=id,name")}
    return posts, kat


def susun(tgl, posts, kat):
    judul_tgl = f"{HARI[tgl.weekday()]}, {tgl.day} {BULAN[tgl.month - 1]} {tgl.year}"
    kepala = ["Assalamu'alaikum warahmatullahi wabarakatuh", "", "🌐 Update", "*ELHARAMAIN NEWS*", judul_tgl]
    grup = {}
    for p in posts:
        c = (p.get("categories") or [0])[0]
        grup.setdefault(kat.get(c, "Lainnya"), []).append(p)
    badan, n = [], 0
    for nama, isi in grup.items():
        badan.append("")
        badan.append(f"*{nama}*")
        for p in isi:
            n += 1
            badan.append(f"{n}. {html.unescape(p['title']['rendered'])}")
            badan.append(p["link"])
    return "\n".join(kepala + badan), n


def pecah(teks):
    if len(teks) <= BATAS:
        return [teks]
    bagian, cur = [], ""
    for blok in teks.split("\n"):
        if len(cur) + len(blok) + 1 > BATAS:
            bagian.append(cur.rstrip())
            cur = ""
        cur += blok + "\n"
    if cur.strip():
        bagian.append(cur.rstrip())
    return bagian


def kirim(cfg, teks):
    body = json.dumps({"recipient_type": "group", "to": cfg["ONESENDER_GROUP"], "type": "text",
                       "text": {"body": teks}}).encode()
    req = urllib.request.Request(cfg["ONESENDER_URL"], data=body, method="POST", headers={
        **UA, "Content-Type": "application/json", "Authorization": f"Bearer {cfg['ONESENDER_KEY']}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    ok = res.get("code") == 200 and (res.get("messages") or [{}])[0].get("id")
    return bool(ok), res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tanggal")
    ap.add_argument("--kirim", action="store_true")
    a = ap.parse_args()
    tgl = dt.date.fromisoformat(a.tanggal) if a.tanggal else (dt.datetime.now(WIB).date() - dt.timedelta(days=1))
    posts, kat = ambil(tgl)
    if not posts:
        print(f"Tidak ada post terbit pada {tgl}; laporan tidak dikirim.")
        return 0
    teks, n = susun(tgl, posts, kat)
    if not a.kirim:
        print(teks)
        print(f"\n[uji] {n} post, tidak dikirim")
        return 0
    cfg = env()
    gagal = 0
    for i, b in enumerate(pecah(teks), 1):
        ok, res = kirim(cfg, b)
        mid = (res.get("messages") or [{}])[0].get("id")
        print(f"bagian {i}: {'TERKIRIM' if ok else 'GAGAL'} id={mid} code={res.get('code')}")
        gagal += 0 if ok else 1
    print(f"Laporan WA {tgl}: {n} post, {'sukses' if not gagal else str(gagal) + ' bagian gagal'}")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
