#!/usr/bin/env python3
"""Arsip sumber artikel Elharamain News (perintah Juragan 11 Des 2026: sumber tidak ditulis di web, tapi disimpan lokal
supaya bila ada yang bertanya kita punya buktinya).

  python3 tools/arsip_sumber.py bangun            kumpulkan semua sumber ke arsip-sumber/sumber.json (aman diulang)
  python3 tools/arsip_sumber.py cari <id|kata>    tampilkan sumber satu artikel (ID WordPress) atau cari kata di judul/sumber

Isi per artikel (kunci = ID post WordPress):
  judul, tanggal, url_web, sumber[] (url/nama/judul), rujukan_asli[] (kalimat asli yang menyebut media/sumber sebelum
  dirapikan), tautan_asli[] (tautan keluar asli), dari[] (asal data).
Asal data: web-redaksi/data/draf.json (artikel web redaksi), */article.json + POSTED.txt (ronde lama),
cadangan ~/.openclaw/backup-rapikan-20261211/ dan rewrite-1211/ (isi asli sebelum dirapikan).
"""
import glob, html, json, os, re, sys, urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KELUAR = os.path.join(REPO, "arsip-sumber", "sumber.json")
CAD = os.path.expanduser("~/.openclaw/backup-rapikan-20261211")
sys.path.insert(0, os.path.join(REPO, "tools"))
import lint_artikel as L

DALAM = re.compile(r"elharamainwisata|whatsapp|wa\.me|wp\.com|wordpress|gravatar", re.I)
LUAR = re.compile(r'<a\b[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', re.S | re.I)


def teks(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def semua_post():
    """id -> (judul, tanggal, link) dari REST publik; aman bila gagal."""
    out = {}
    try:
        for pg in range(1, 40):
            u = f"https://news.elharamainwisata.com/wp-json/wp/v2/posts?per_page=100&page={pg}&_fields=id,date,title,link"
            j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
            for p in j:
                out[p["id"]] = (html.unescape(p["title"]["rendered"]), p["date"][:16], p["link"])
            if len(j) < 100:
                break
    except Exception as e:
        print("judul web tidak lengkap:", e, file=sys.stderr)
    return out


def rec(arsip, pid):
    return arsip.setdefault(str(pid), {"judul": "", "tanggal": "", "url_web": "", "sumber": [], "rujukan_asli": [],
                                       "tautan_asli": [], "dari": []})


def tambah(r, kunci, item, asal):
    if item and item not in r[kunci]:
        r[kunci].append(item)
    if asal not in r["dari"]:
        r["dari"].append(asal)


def dari_draf(arsip):
    d = json.load(open(os.path.join(REPO, "web-redaksi", "data", "draf.json")))
    for v in d.values():
        if not v.get("post_id") and v.get("status") not in ("draf", "antre_tulis"):
            continue
        r = rec(arsip, v.get("post_id") or "draf-" + v["id"])
        r["judul"] = r["judul"] or v.get("judul", "")
        if v.get("sumber_url"):
            tambah(r, "sumber", {"url": v["sumber_url"], "nama": v.get("sumber_nama", ""), "judul": v.get("judul_sumber", ""),
                                 "waktu": v.get("waktu_sumber", "")}, "draf.json")
        for u in v.get("sumber_tambahan") or []:
            tambah(r, "sumber", {"url": u, "nama": "sumber tambahan (riset)"}, "draf.json/riset-tambahan")


def dari_slot(arsip):
    for pos in glob.glob(os.path.join(REPO, "*", "*", "POSTED.txt")):
        m = re.search(r"post (\d+)", open(pos, errors="ignore").read())
        art = os.path.join(os.path.dirname(pos), "article.json")
        if not m or not os.path.exists(art):
            continue
        try:
            a = json.load(open(art))
        except ValueError:
            continue
        src = a.get("sources") or []
        if isinstance(src, str):
            src = re.findall(r"https?://\S+", src)
        r = rec(arsip, m.group(1))
        r["judul"] = r["judul"] or a.get("title", "")
        for u in src:
            tambah(r, "sumber", {"url": u if isinstance(u, str) else json.dumps(u, ensure_ascii=False)},
                   os.path.relpath(art, REPO))
        if a.get("haji_go_id") and "http" in str(a["haji_go_id"]):
            for u in re.findall(r"https?://\S+", str(a["haji_go_id"])):
                tambah(r, "sumber", {"url": u.rstrip(".,;)")}, os.path.relpath(art, REPO))


def dari_cadangan(arsip):
    berkas = glob.glob(os.path.join(CAD, "post-*.json")) + glob.glob(os.path.join(REPO, "rewrite-1211", "backup-*.json"))
    for f in berkas:
        try:
            o = json.load(open(f))
        except ValueError:
            continue
        c = o.get("content") or o.get("raw") or ""
        if isinstance(c, dict):
            c = c.get("raw") or c.get("rendered") or ""
        pid = o.get("id")
        if not pid or not c:
            continue
        r = rec(arsip, pid)
        asal = "cadangan-sebelum-dirapikan"
        for h, t in LUAR.findall(c):
            if not DALAM.search(h):
                tambah(r, "tautan_asli", {"url": html.unescape(h), "teks": teks(t)[:120]}, asal)
        for k in re.split(r"(?<=[.!?”\"])\s+", teks(c)):
            if L.RUJUKAN_MEDIA.search(k) or L.RUJUKAN_SUMBER.search(k) or L.DOMAIN_TEKS.search(k):
                tambah(r, "rujukan_asli", k[:400], asal)


def bangun():
    arsip = {}
    if os.path.exists(KELUAR):
        arsip = json.load(open(KELUAR))
    dari_draf(arsip); dari_slot(arsip); dari_cadangan(arsip)
    info = semua_post()
    for pid, r in arsip.items():
        if pid.isdigit() and int(pid) in info:
            r["judul"] = r["judul"] or info[int(pid)][0]
            r["tanggal"], r["url_web"] = info[int(pid)][1], info[int(pid)][2]
    os.makedirs(os.path.dirname(KELUAR), exist_ok=True)
    json.dump(arsip, open(KELUAR, "w"), ensure_ascii=False, indent=1, sort_keys=True)
    ada = lambda r: r["sumber"] or r["tautan_asli"] or r["rujukan_asli"]
    print(f"{len(arsip)} artikel diarsipkan; ada sumber/rujukan: {sum(1 for r in arsip.values() if ada(r))}; "
          f"dengan sumber utama: {sum(1 for r in arsip.values() if r['sumber'])}; -> {KELUAR}")


def cari(q):
    arsip = json.load(open(KELUAR))
    hasil = [(k, r) for k, r in arsip.items() if q == k or q.lower() in json.dumps(r, ensure_ascii=False).lower()]
    for k, r in hasil[:10]:
        print(f"\n#{k} {r['judul']} ({r['tanggal']}) {r['url_web']}")
        for s in r["sumber"]:
            print("  sumber:", s.get("url"), "|", s.get("nama", ""), "|", s.get("judul", ""))
        for t in r["tautan_asli"]:
            print("  tautan asli:", t["url"], "|", t["teks"])
        for k2 in r["rujukan_asli"][:5]:
            print("  rujukan asli:", k2[:200])
    print(f"\n{len(hasil)} hasil")


if __name__ == "__main__":
    if sys.argv[1:2] == ["bangun"]:
        bangun()
    elif sys.argv[1:2] == ["cari"] and len(sys.argv) > 2:
        cari(" ".join(sys.argv[2:]))
    else:
        sys.exit(__doc__)
