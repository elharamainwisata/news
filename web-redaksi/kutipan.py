"""Menu Kutipan: ucapan asli pejabat resmi haji dan umrah, bahan artikel dan video reel. Tanpa AI.
Data di data/kutipan.json. Impor dari kutipan/kutipan.json di repo vidioeditor (git pull)."""
import datetime as dt
import hashlib
import html
import json
import os
import re
import secrets
import subprocess
import urllib.parse

import konfig
import travel

REPO = os.environ.get("RR_KUTIPAN_REPO") or os.path.expanduser("~/vidioeditor")
TEKS = ("pejabat", "jabatan", "sumber", "acara", "tanggal", "kutipan", "video")
E_ = html.escape


def semua():
    return konfig.muat("kutipan.json", {})


def _detik(v):
    """Angka detik, atau "jj:mm:dd" / "mm:dd". Kosong = None."""
    if v is None or str(v).strip() == "":
        return None
    try:
        n = 0.0
        for bagian in str(v).strip().split(":"):
            n = n * 60 + float(bagian)
    except ValueError:
        raise ValueError("Waktu harus detik (1234) atau menit:detik (20:34)")
    if not 0 <= n < 360_000:
        raise ValueError("Waktu di luar batas")
    return n


def _bersih(x):
    """Rapikan satu kutipan dari berkas atau formulir; ValueError bila tidak sah."""
    r = {k: str(x.get(k) or "").strip() for k in TEKS}
    if not r["kutipan"] or not r["pejabat"]:
        raise ValueError("Isi ucapan dan nama pejabat wajib diisi")
    if r["video"] and not re.match(r"https?://[^\s\"'<>]+$", r["video"]):
        raise ValueError("Tautan video harus diawali https://")
    if r["tanggal"]:
        try:
            dt.date.fromisoformat(r["tanggal"])
        except ValueError:
            raise ValueError("Tanggal harus berbentuk 2026-11-30")
    topik = x.get("topik") or []
    if isinstance(topik, str):
        topik = topik.split(",")
    r["topik"] = list(dict.fromkeys(t.strip().lower() for t in map(str, topik) if t.strip()))
    r["mulai"], r["selesai"] = _detik(x.get("mulai")), _detik(x.get("selesai"))
    return r


def impor(daftar):
    """Gabungkan berdasarkan id. Yang sudah disentuh di web (diubah, ditandai, dihapus) tidak ditimpa."""
    if not isinstance(daftar, list):
        raise ValueError("kutipan.json harus berupa daftar")
    n = {"baru": 0, "diperbarui": 0, "tetap": 0, "rusak": 0}
    with konfig.kunci_data:
        data = semua()
        for x in daftar:
            try:
                kid = str(x["id"])
                if not re.fullmatch(r"[A-Za-z0-9_\-]{1,80}", kid) or kid == "baru":
                    raise ValueError("id")
                r = {**_bersih(x), "dicek": x.get("dicek") is True}
            except (ValueError, KeyError, TypeError, AttributeError):
                n["rusak"] += 1
                continue
            lama = data.get(kid)
            if not lama:
                data[kid] = {**r, "video_no": ""}
                n["baru"] += 1
            elif lama.get("web") or all(lama.get(k) == v for k, v in r.items()):
                n["tetap"] += 1
            else:
                lama.update(r)
                n["diperbarui"] += 1
        konfig.simpan("kutipan.json", data)
    return n


def impor_repo():
    if not os.path.isdir(os.path.join(REPO, ".git")):
        raise ValueError(f"Repo belum ada di {REPO}")
    p = subprocess.run(["git", "-C", REPO, "pull", "--ff-only", "-q"], capture_output=True, text=True, timeout=60,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if p.returncode:
        raise ValueError("git pull gagal: " + p.stderr.strip()[-200:])
    try:
        with open(os.path.join(REPO, "kutipan", "kutipan.json"), encoding="utf-8") as fh:
            daftar = json.load(fh)
    except FileNotFoundError:
        return "Belum ada kutipan/kutipan.json di repo; tidak ada yang diimpor"
    except json.JSONDecodeError as e:
        raise ValueError(f"kutipan.json rusak di baris {e.lineno}")
    n = impor(daftar)
    return (f"Impor: {n['baru']} baru, {n['diperbarui']} diperbarui, {n['tetap']} tidak diubah"
            + (f", {n['rusak']} dilewati karena datanya tidak lengkap" if n["rusak"] else ""))


def aksi(kid, nama, f):
    """simpan | cek | dipakai | layak | lewat | baru | hapus. kid 'baru' hanya untuk simpan. Mengembalikan id."""
    with konfig.kunci_data:
        data = semua()
        if kid == "baru":
            if nama != "simpan":
                raise ValueError("Kutipan tidak ditemukan")
            r = _bersih(f)
            v = re.search(r"(?:v=|youtu\.be/)([A-Za-z0-9_\-]{11})", r["video"])
            kid = f"{v[1]}-{int(r['mulai'] or 0)}" if v else "w-" + secrets.token_hex(6)
            if kid in data and not data[kid].get("dihapus"):
                raise ValueError("Sudah ada kutipan pada video dan detik yang sama")
            data[kid] = {**r, "dicek": False, "video_no": ""}
        elif kid not in data or data[kid].get("dihapus"):
            raise ValueError("Kutipan tidak ditemukan")
        d = data[kid]
        d["web"] = True
        if nama == "simpan":
            d.update(_bersih(f))
            d.update(dicek=f.get("dicek") == "1", video_no=f.get("video_no", "").strip()[:40])
        elif nama == "cek":
            d["dicek"] = f.get("nilai") == "1"
        elif nama == "dipakai":
            d["video_no"] = f.get("video_no", "").strip()[:40]
        elif nama in ("layak", "lewat", "baru"):
            d["status"] = nama
        elif nama == "hapus":
            d["dihapus"] = True  # disimpan agar impor ulang tidak memunculkannya lagi
        konfig.simpan("kutipan.json", data)
    return kid


MIN_KATA_ARTIKEL = 100


def bahan_artikel(ids, wajib_cek=True):
    """Kutipan terpilih -> (id draf, teks bahan, data draf). Hanya yang sudah dicek, urut waktu."""
    data = semua()
    pilih = [data[i] for i in dict.fromkeys(ids) if i in data and not data[i].get("dihapus")]
    if not pilih:
        raise ValueError("Centang dulu kutipan yang mau dijadikan artikel")
    if wajib_cek and not all(d["dicek"] for d in pilih):
        raise ValueError("Ada kutipan yang belum dicek; cocokkan dengan videonya lalu tandai sudah dicek")
    kata = sum(len(d["kutipan"].split()) for d in pilih)
    if kata < MIN_KATA_ARTIKEL:
        raise ValueError(f"Ucapannya baru {kata} kata; centang lebih banyak (minimal {MIN_KATA_ARTIKEL}) agar tidak dikarang")
    pilih.sort(key=lambda d: (d["tanggal"], d["mulai"] or 0))
    blok = ["Bahan berupa ucapan pejabat dari siaran resmi. Tulis berita berdasarkan ucapan ini saja; "
            "kutipan langsung harus persis, konteksnya tidak boleh diubah."]
    for d in pilih:
        blok.append("\n".join(filter(None, (
            f"Acara: {d['acara']}" if d["acara"] else "", f"Tanggal acara: {d['tanggal']}" if d["tanggal"] else "",
            f"Disiarkan oleh: {d['sumber']}" if d["sumber"] else "",
            f"{d['pejabat']}{', ' + d['jabatan'] if d['jabatan'] else ''}, berkata:", f"\"{d['kutipan']}\""))))
    a = pilih[0]
    did = "kt" + hashlib.sha1(" ".join(sorted(ids)).encode()).hexdigest()[:10]
    umrah = any("umrah" in t or "umroh" in t for d in pilih for t in d["topik"])
    dasar = {"kategori": "Berita Umroh" if umrah else "Umroh & Haji", "sumber_url": tautan(a),
             "sumber_nama": a["sumber"] or a["pejabat"], "waktu_sumber": a["tanggal"], "dari_kutipan": True,
             "belum_dicek": not all(d["dicek"] for d in pilih),
             "judul_sumber": " - ".join(filter(None, (a["acara"], "ucapan " + a["pejabat"])))}
    return did, "\n\n".join(blok), dasar


def tautan(d):
    if not d.get("video"):
        return ""
    if d.get("mulai") is None:
        return d["video"]
    return f"{d['video']}{'&' if '?' in d['video'] else '?'}t={round(d['mulai'])}s"


def _jam(n):
    if n is None:
        return ""
    n = round(n)
    return f"{n // 3600}:{n % 3600 // 60:02d}:{n % 60:02d}" if n >= 3600 else f"{n // 60}:{n % 60:02d}"


def _opsi(nilai, pilih, kosong):
    return f'<option value="">{kosong}</option>' + "".join(
        f'<option{" selected" if v == pilih else ""}>{E_(v)}</option>' for v in nilai)


PER_HAL = 10
STATUS = {"baru": "belum dinilai", "layak": "layak", "lewat": "dilewati"}


def _grup(d):
    """umrah | haji | umum, dari ucapan + label topik (kata kunci, tanpa AI)."""
    return travel.topik_isi(" ".join(d["topik"]) + ". " + d["kutipan"])


def hal_daftar(q):
    data = {k: d for k, d in semua().items() if not d.get("dihapus")}
    topik, pejabat, cari = q.get("topik", ""), q.get("pejabat", ""), q.get("cari", "").strip()
    # awal: topik UMRAH (Juragan 9 Des 2026: kriteria news lebih ke umroh); bila memfilter sendiri, tampilkan semua topik
    grup = q.get("grup") or ("semua" if (topik or pejabat or cari) else "umrah")
    st = q.get("status", "")
    kata = cari.lower().split()
    hal = int(q["hal"]) if q.get("hal", "").isdigit() else 0
    hitung = {"baru": 0, "layak": 0, "lewat": 0}
    baris = []
    for kid, d in data.items():
        teks = " ".join([d["kutipan"], d["pejabat"], d["jabatan"], d["acara"], d["sumber"], *d["topik"]]).lower()
        g = _grup(d)
        if (topik and topik not in d["topik"]) or (pejabat and d["pejabat"] != pejabat) or not all(k in teks for k in kata):
            continue
        if not (grup == "semua" or g == grup or (grup == "umrah" and g == "umum")):
            continue
        s_ = d.get("status", "baru")
        hitung[s_] += 1
        if (st and s_ != st) or (not st and s_ == "lewat"):
            continue
        baris.append((kid, d, g))
    baris.sort(key=lambda b: (b[1].get("status", "baru") != "baru", -int(b[1]["tanggal"].replace("-", "") or 0), b[1]["mulai"] or 0))
    total = len(baris)
    baris = baris[hal * PER_HAL:(hal + 1) * PER_HAL]
    asal = urllib.parse.urlencode({k: v for k, v in (*q.items(), ("hal", hal)) if v and k in ("grup", "status", "topik", "pejabat", "cari", "hal")})
    o = ['<div class="k"><a class="b" href="/kutipan/baru">Tambah kutipan</a>'
         '<form method="post" action="/kutipan/impor" style="display:inline"><button class="l">Impor dari repo</button></form></div>'
         '<form class="k" id="artikel" method="post" action="/kutipan/artikel"><b><span id="n">0</span> dicentang</b> '
         '<button class="ya" data-tanya="Tulis artikel dari kutipan yang dicentang?">Jadikan artikel</button>'
         '<div class="m">Hanya kutipan yang sudah dicek (buka "Lainnya") bisa dicentang. Hasilnya masuk Draf, tidak langsung tayang.</div></form>'
         '<form class="k" method="get" action="/kutipan">'
         f'<select name="grup">{_opsi_kv([("umrah", "Topik umrah"), ("haji", "Topik haji"), ("semua", "Umrah + haji")], grup)}</select>'
         f'<select name="status">{_opsi_kv([("", "Belum dilewati"), ("baru", "Belum dinilai"), ("layak", "Layak"), ("lewat", "Dilewati")], st)}</select>'
         f'<select name="pejabat">{_opsi(sorted({d["pejabat"] for d in data.values()}), pejabat, "Semua pejabat")}</select>'
         f'<input type="text" name="cari" value="{E_(cari)}" placeholder="Cari kata">'
         '<button class="ya">Tampilkan</button> <a href="/kutipan">Reset</a>'
         f'<div class="m">{total} kutipan · belum dinilai {hitung["baru"]} · layak {hitung["layak"]} · dilewati {hitung["lewat"]}'
         + (f' · hanya label <b>{E_(topik)}</b>' if topik else "") + '</div></form>']
    # ide artikel: dilipat agar daftar langsung terlihat
    for berkas, nama in (("ide_umrah.json", "ide artikel UMRAH"), ("ide_kutipan.json", "ide artikel haji & lainnya")):
        ide = konfig.muat(berkas, [])
        if not ide or topik or pejabat or cari or hal:
            continue
        o.append(f'<details class="k"><summary><b>{len(ide)} {nama}</b></summary>' + "".join(
            f'<p><a href="/kutipan?{urllib.parse.urlencode({"topik": x.get("topik") or "ide %02d %s" % (x["no"], x["label"].lower())})}">'
            f'{x["no"]}. {E_(x["judul"])}</a>' + (' <span class="t y">mirip sudah terbit</span>' if x.get("sudah_terbit") else "")
            + (f'<br><span class="m">{E_(x["catatan"])}</span>' if x["catatan"] else "") + "</p>"
            for x in ide) + "</details>")
    for kid, d, g in baris:
        url = tautan(d)
        s_ = d.get("status", "baru")
        salin = f"“{d['kutipan']}”\n— {d['pejabat']}" + (f", {d['jabatan']}" if d["jabatan"] else "") + "".join(
            f"\n{x}" for x in (" · ".join(filter(None, (d["acara"], d["tanggal"]))), url) if x)
        teks = d["kutipan"]
        pendek = E_(teks[:260]) + ("…" if len(teks) > 260 else "")
        tombol = "".join(
            f'<button class="{"ya" if n == "layak" else "l"}" formaction="/kutipan/{kid}/{n}">{t}</button>'
            for n, t in (("layak", "Layak"), ("lewat", "Lewati"), ("baru", "Kembalikan")) if n != s_)
        o.append('<div class="k">'
                 + f'<span class="t {"g" if s_ == "layak" else "y" if s_ == "baru" else ""}">{STATUS[s_]}</span>'
                 + f'<span class="t {"g" if g == "umrah" else ""}">{travel.TOPIK[g]}</span>'
                 + ('<span class="t g">sudah dicek</span>' if d["dicek"] else "")
                 + (f'<span class="t">dipakai di video {E_(d["video_no"])}</span>' if d.get("video_no") else "")
                 + "".join(f'<span class="t">{E_(t)}</span>' for t in d["topik"][:3])
                 + f'<div class="m"><b>{E_(d["pejabat"])}</b>{", " + E_(d["jabatan"]) if d["jabatan"] else ""} · {E_(d["tanggal"])}'
                 + (f' · <a href="{E_(url)}" target="_blank" rel="noopener noreferrer">tonton{(" " + _jam(d["mulai"])) if d["mulai"] is not None else ""}</a>' if url else "")
                 + f'</div><p style="white-space:pre-wrap">“{pendek}”</p>'
                 + (f'<details><summary class="m">Ucapan lengkap</summary><p style="white-space:pre-wrap">{E_(teks)}</p></details>' if len(teks) > 260 else "")
                 + f'<form method="post" action="/kutipan/{kid}/catat"><input type="hidden" name="balik" value="{E_(asal)}">{tombol}</form>'
                 + f'<details><summary class="m">Lainnya (salin, cek video, ubah, jadikan artikel)</summary>'
                 + (f'<label class="p"><input type="checkbox" name="pilih" value="{kid}" form="artikel" autocomplete="off">'
                    '<span>Pakai untuk artikel</span></label>' if d["dicek"] else "")
                 + f'<div class="m">{E_(" · ".join(filter(None, (d["acara"], d["sumber"]))))}</div>'
                 + f'<button type="button" class="ya" data-salin="{E_(salin)}">Salin</button>'
                 f'<form method="post" action="/kutipan/{kid}/cek" style="display:inline"><input type="hidden" name="balik" value="{E_(asal)}">'
                 f'<input type="hidden" name="nilai" value="{"0" if d["dicek"] else "1"}">'
                 f'<button class="l">{"Batalkan cek" if d["dicek"] else "Tandai sudah dicek"}</button></form>'
                 f'<a class="b" href="/kutipan/{kid}">Ubah</a>'
                 f'<form method="post" action="/kutipan/{kid}/dipakai" style="display:flex;gap:6px;align-items:center">'
                 f'<input type="hidden" name="balik" value="{E_(asal)}">'
                 f'<input type="text" name="video_no" value="{E_(d.get("video_no", ""))}" placeholder="Dipakai di video nomor…" maxlength="40">'
                 '<button class="l">Simpan</button></form></details></div>')
    if not baris:
        o.append('<div class="k m">Belum ada kutipan.</div>' if not data else '<div class="k m">Tidak ada yang cocok.</div>')
    sisa = total - (hal + 1) * PER_HAL
    nav = []
    base = {k: v for k, v in q.items() if v and k in ("grup", "status", "topik", "pejabat", "cari")}
    if hal:
        nav.append(f'<a class="b" href="/kutipan?{urllib.parse.urlencode({**base, "hal": hal - 1})}">← Sebelumnya</a>')
    if sisa > 0:
        nav.append(f'<a class="b" href="/kutipan?{urllib.parse.urlencode({**base, "hal": hal + 1})}">Berikutnya ({sisa} lagi) →</a>')
    if nav:
        o.append('<div class="k">' + " ".join(nav) + "</div>")
    return "".join(o)


def _opsi_kv(pilihan, aktif):
    return "".join(f'<option value="{E_(k)}"{" selected" if k == aktif else ""}>{E_(v)}</option>' for k, v in pilihan)


def hal_formulir(kid):
    d = {} if kid == "baru" else semua().get(kid)
    if d is None or d.get("dihapus"):
        return '<div class="k">Kutipan tidak ditemukan. <a href="/kutipan">Kembali</a></div>'

    def isian(nama, label, nilai=None, wajib=False):
        v = d.get(nama, "") if nilai is None else nilai
        return f'<label>{label}<input type="text" name="{nama}" value="{E_(str(v or ""))}"{" required" if wajib else ""}></label>'

    o = [f'<h2>{"Tambah" if kid == "baru" else "Ubah"} kutipan</h2><form class="k" method="post" action="/kutipan/{kid}/simpan">',
         f'<label>Isi ucapan apa adanya<textarea class="isi" name="kutipan" required>{E_(d.get("kutipan", ""))}</textarea></label>',
         isian("pejabat", "Nama pejabat", wajib=True), isian("jabatan", "Jabatan"),
         isian("sumber", "Sumber (kanal resmi)"), isian("acara", "Acara"), isian("tanggal", "Tanggal (2026-11-30)"),
         isian("topik", "Topik (pisahkan dengan koma)", ", ".join(d.get("topik", []))),
         isian("video", "Tautan video"),
         isian("mulai", "Mulai (detik atau menit:detik)", _jam(d.get("mulai"))),
         isian("selesai", "Selesai (detik atau menit:detik)", _jam(d.get("selesai"))),
         f'<label class="p"><input type="checkbox" name="dicek" value="1"{" checked" if d.get("dicek") else ""}><span>Sudah dicek</span></label>',
         isian("video_no", "Sudah dipakai di video nomor (kosong = belum)"),
         '<button class="ya">Simpan</button> <a href="/kutipan">Kembali</a>']
    if kid != "baru":
        o.append(f'<button class="no" formaction="/kutipan/{kid}/hapus" formnovalidate data-tanya="Hapus kutipan ini?">Hapus</button>')
    o.append("</form>")
    return "".join(o)
