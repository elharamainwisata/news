#!/usr/bin/env python3
"""Web Ruang Redaksi Elharamain News. Jalankan: venv/bin/python server.py
Hanya mendengarkan di 127.0.0.1 dan IP Tailscale mesin ini."""
import email.parser
import email.policy
import fcntl
import html
import json
import os
import queue
import re
import secrets
import subprocess
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import album
import bank
import foto
import gemini
import konfig
import kutipan
import revisi
import terbit_hari
import riset
import terbit
import safar
import travel
import tulis
import video

PORT = int(os.environ.get("RR_PORT") or 8787)
HOST_SAH, HOST_LOKAL = set(), set()
E_ = html.escape

# ---------------------------------------------------------------- pekerja latar
antre_tulis, antre_kirim, antre_gambar = queue.Queue(), queue.Queue(), queue.Queue()
status_riset = {"jalan": False, "pesan": ""}


def pekerja_tulis():
    while True:
        mode, ids = antre_tulis.get()
        try:
            if mode == "langsung":
                for did in ids:
                    tulis.tulis_langsung(did)
            else:
                tulis.kirim_antrean(ids)
        except Exception as e:
            print("pekerja_tulis:", konfig.samarkan(e), flush=True)


def pekerja_kirim():
    while True:  # satu per satu supaya slot tidak bertabrakan
        did = antre_kirim.get()
        try:
            terbit.kirim(did)
        except Exception as e:
            print("pekerja_kirim:", konfig.samarkan(e), flush=True)


def pasang_gambar(did, kunci, salah):
    """Haji: infografis masuk badan artikel; lainnya jadi gambar utama."""
    with konfig.kunci_data:
        d = konfig.draf(did)
        if not d or d.get("status") != "draf":
            return
        sisip = [k for k in d.get("sisipan") or [] if not foto.buatan_ai(k)]
        if foto.topik_haji(d):
            isi, tempat = {"sisipan": sisip + [kunci]}, "di badan artikel"
            if foto.buatan_ai(d.get("foto")):
                isi["foto"] = None
        else:
            isi, tempat = {"sisipan": sisip, "foto": kunci, "foto_saran": False}, "sebagai gambar utama"
        catatan = f"PERIKSA tulisan di gambar: {salah}" if salah else "tulisan lolos pemeriksaan otomatis, tetap lihat"
        konfig.ubah_draf(did, gambar_status="", gambar_catatan=f"Infografis dipasang {tempat}; {catatan}", **isi)


def pekerja_gambar():
    while True:
        did = antre_gambar.get()
        try:
            pasang_gambar(did, *gemini.buat(konfig.draf(did)))
        except Exception as e:
            print("pekerja_gambar:", type(e).__name__, konfig.samarkan(e), flush=True)
            pesan = konfig.samarkan(e) if isinstance(e, (RuntimeError, ValueError, tulis.BatasBiaya)) else type(e).__name__
            konfig.ubah_draf(did, gambar_status="", gambar_catatan="Gambar gagal: " + pesan)


def minta_gambar(did, d):
    if d["kategori"] == "Kegiatan":
        raise ValueError("Artikel Kegiatan wajib foto asli; tidak boleh gambar AI")
    if not gemini.siap():
        raise ValueError("Kunci API Gemini belum diisi di Pengaturan")
    with konfig.kunci_data:
        if konfig.draf(did).get("gambar_status"):
            raise ValueError("Gambar sedang dibuat")
        konfig.ubah_draf(did, gambar_status="membuat", gambar_catatan="")
    antre_gambar.put(did)


def pemantau_antrean():
    while True:
        time.sleep(120)
        try:
            if any(a["status"] == "jalan" for a in konfig.muat("antrean.json", [])):
                tulis.cek_antrean()
        except Exception as e:
            print("pemantau_antrean:", konfig.samarkan(e), flush=True)


def jalankan_riset():
    try:
        h = riset.kumpulkan(lambda s: status_riset.update(pesan=s))
        status_riset.update(pesan=f"Selesai: {len(h['kandidat'])} kandidat")
    except Exception as e:
        status_riset.update(pesan="Gagal: " + konfig.samarkan(e)[:200])
    finally:
        status_riset["jalan"] = False


def pulihkan():
    """Setelah server mati: tidak ada yang dikirim ulang otomatis."""
    antre = {i for a in konfig.muat("antrean.json", []) if a["status"] == "jalan" for i in a["pesanan"]}
    lanjut = []  # topik yang SUDAH disetujui Juragan tapi terputus: ditulis ulang otomatis (12 Des 2026: "yang saya setujui kamu buat")
    for did, d in konfig.semua_draf().items():
        s = d.get("status")
        if d.get("gambar_status"):
            konfig.ubah_draf(did, gambar_status="", gambar_catatan="Pembuatan gambar terputus; tekan lagi")
        if s in ("antre_tulis", "menulis") or (s == "antre_batch" and did not in antre):
            konfig.ubah_draf(did, status="gagal", catatan="Terputus saat server dimatikan; ditulis ulang otomatis")
            lanjut.append(did)
        elif s in ("antre_kirim", "mengirim"):
            konfig.ubah_draf(did, status="draf", catatan="Pengiriman terputus; periksa lalu tekan Setuju lagi")
    if lanjut:
        try:
            mulai_tulis(lanjut, "langsung")
        except Exception as e:
            print("pulihkan: gagal menulis ulang otomatis:", konfig.samarkan(e), flush=True)


# ---------------------------------------------------------------- aksi
def mulai_tulis(ids, mode):
    if tulis.pakai_news():
        mode = "langsung"
    elif not konfig.baca_env().get("ANTHROPIC_API_KEY"):
        raise ValueError("ANTHROPIC_API_KEY belum diisi. Isi dulu di Pengaturan (dibuka di komputer server).")
    tulis.cek_batas(0.01)
    siap = []
    r = konfig.muat("riset.json", {"kandidat": []})
    kandidat = {k["id"]: k for k in r["kandidat"]}
    for kid in ids:
        if kid.startswith("album:"):
            kid = draf_album(kid[6:])
            if not kid:
                continue
        d = konfig.draf(kid)
        if d and d.get("status") not in ("gagal", "ditolak_ai"):
            continue  # sudah ditulis / sedang ditulis / sudah terkirim
        if not d:
            k = kandidat.get(kid)
            if not k:
                continue
            konfig.ubah_draf(kid, kategori=k["kategori"], sumber_url=k["url"], sumber_nama=k["nama"],
                             judul_sumber=k["judul"], waktu_sumber=k["waktu"])
        konfig.ubah_draf(kid, status="antre_tulis", catatan="")
        siap.append(kid)
    if siap:
        antre_tulis.put((mode, siap))
    return len(siap)


def artikel_kutipan(ids, wajib_cek=True):
    """Artikel dari ucapan pejabat (menu Kutipan); ditulis News ringan, masuk Draf."""
    did, teks, dasar = kutipan.bahan_artikel(ids, wajib_cek)
    lama = konfig.draf(did)
    if lama and lama.get("status") not in ("gagal", "ditolak_ai", "ditolak"):
        raise ValueError("Kutipan itu sudah pernah dijadikan artikel; lihat Draf atau Redaksi")
    with open(konfig.jalur("teks", did + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(teks)
    konfig.ubah_draf(did, status="gagal", terkait=None, **dasar)
    if not mulai_tulis([did], "langsung"):
        raise ValueError("Artikel gagal diantrekan")
    return did


def draf_album(fid):
    """Buat draf Kegiatan dari satu album Drive; None bila album sudah punya draf atau tidak dikenal."""
    a = next((a for a in album.tersedia() if a["id"] == fid), None)
    if not a:
        return None
    did = "g" + secrets.token_hex(6)
    if a["jenis"] == "haji":
        ket = f"Rombongan: jemaah haji Elharamain Wisata\nMusim: {a['label']}\nJenis ibadah: haji"
    else:
        t = a["berangkat"]
        ket = (f"Rombongan: {a['label']} (jemaah umrah Elharamain Wisata)\n"
               f"Bulan keberangkatan: {album.BULAN[int(t[5:7]) - 1]} {t[:4]}\nJenis ibadah: umrah")
    with open(konfig.jalur("teks", did + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(ket + "\nTidak ada catatan lain. Kegiatan, tempat, dan suasana hanya boleh diambil dari foto terlampir.")
    konfig.ubah_draf(did, status="gagal", kategori="Kegiatan", album=fid, album_nama=a["nama"], judul_sumber=a["label"],
                     sumber_url="", sumber_nama="Album Drive Elharamain", foto=None, sisipan=[], terkait=[])
    return did


def simpan_edit(did, f):
    d = konfig.draf(did)
    if not d or d.get("status") != "draf":
        raise ValueError("Draf ini tidak bisa diubah lagi")
    paragraf = [tulis.saring(re.sub(r"\s*\n\s*", " ", p), tautan=True)
                for p in re.split(r"\n\s*\n", f.get("isi", "").replace("\r", ""))]
    isi = {"judul": " ".join(f.get("judul", "").split()), "excerpt": " ".join(f.get("excerpt", "").split()),
           "paragraf": [p for p in paragraf if p]}
    # pilihan judul dipakai bila kolom judul tidak diketik ulang
    p = " ".join(f.get("judul_pilihan", "").split())
    if p in d.get("judul_pilihan", []) and isi["judul"] == d.get("judul"):
        isi["judul"] = p
    if f.get("kategori") in konfig.KATEGORI:
        isi["kategori"] = f["kategori"]
    if not isi["judul"] or not isi["paragraf"]:
        raise ValueError("Judul dan isi tidak boleh kosong")
    if any(isi[k] != d.get(k) for k in isi):
        isi["lint"] = tulis.lint({**d, **isi})
        konfig.ubah_draf(did, **isi)


def setujui(did):
    d = konfig.draf(did)
    if not d or d.get("status") != "draf":
        raise ValueError("Draf ini sudah diproses")
    alasan = foto.alasan_tak_boleh(d)
    if alasan:
        raise ValueError("Tidak bisa disetujui: " + alasan)
    if not terbit.siap():
        raise ValueError("Akun WordPress belum diisi di Pengaturan; belum ada yang dikirim.")
    if konfig.klaim_status(did, ("draf",), "antre_kirim", catatan=""):  # tombol dobel berhenti di sini
        antre_kirim.put(did)


def gagal_lint(d):
    return any(t["level"] == "FAIL" for t in d.get("lint", []))


def selang_seling(ids):
    """Urutkan bergiliran antar kategori agar jadwal tidak menumpuk satu kategori."""
    kelompok = {}
    for i in ids:
        kelompok.setdefault((konfig.draf(i) or {}).get("kategori"), []).append(i)
    hasil = []
    while any(kelompok.values()):
        hasil += [k.pop(0) for k in kelompok.values() if k]
    return hasil


def setujui_semua(ids):
    kirim, lewati = 0, 0
    for did in selang_seling(ids):
        d = konfig.draf(did)
        if not d or d.get("status") != "draf":
            continue
        if gagal_lint(d) or foto.alasan_tak_boleh(d) or d.get("belum_dicek"):
            lewati += 1
            continue
        setujui(did)
        kirim += 1
    return f"{kirim} artikel masuk antrean kirim" + (f"; {lewati} dilewati (tanpa foto / lint gagal / ucapan belum dicek)" if lewati else "")


def buat_kegiatan(f, berkas):
    judul, isi = " ".join(f.get("judul", "").split()), f.get("isi", "").replace("\r", "").strip()
    if not judul or not isi:
        raise ValueError("Judul dan isi/catatan wajib diisi")
    kunci = None
    if berkas.get("foto"):
        if not f.get("hak"):
            raise ValueError("Centang pernyataan foto asli sebelum mengunggah")
        kunci = foto.unggah(berkas["foto"], judul, asli=True)
    did = "k" + secrets.token_hex(6)
    dasar = {"kategori": "Kegiatan", "sumber_url": "", "sumber_nama": "Catatan Elharamain", "judul_sumber": judul,
             "foto": kunci, "terkait": []}
    with open(konfig.jalur("teks", did + ".txt"), "w", encoding="utf-8") as fh:
        fh.write(f"{judul}\n{isi}")
    if f.get("mode") == "ai":
        konfig.ubah_draf(did, status="gagal", **dasar)
        mulai_tulis([did], "langsung")
        return did
    paragraf = tulis.rapikan(dasar, re.split(r"\n\s*\n", isi))
    ringkas = " ".join(f.get("excerpt", "").split()) or re.sub(r"<[^>]+>", "", paragraf[0]).split("– ", 1)[-1][:160]
    d = {**dasar, "id": did, "judul": judul, "excerpt": html.unescape(ringkas), "paragraf": paragraf, "tag": ["umrah"]}
    konfig.ubah_draf(did, status="draf", lint=tulis.lint(d), **{k: v for k, v in d.items() if k != "id"})
    return did


# ---------------------------------------------------------------- tampilan
CSS = """
*{box-sizing:border-box}body{margin:0;font:16px/1.5 -apple-system,system-ui,sans-serif;background:#f3f5f8;color:#14213d}
header{background:#0b2545;color:#fff;padding:10px 12px;position:sticky;top:0;z-index:2}
header small{opacity:.85}nav{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
nav a{flex:1 0 auto;text-align:center;color:#fff;text-decoration:none;padding:8px 2px;border-radius:8px;background:#ffffff1a;font-size:14px}
nav a.on{background:#0f8b8d;font-weight:600}main{max-width:760px;margin:auto;padding:12px}
.k{background:#fff;border-radius:12px;padding:12px;margin:10px 0;box-shadow:0 1px 2px #0002;overflow-wrap:anywhere}
h2{font-size:18px;margin:18px 0 6px}h3{margin:0 0 4px;font-size:16px}a{color:#0b6e70}
.m{color:#667;font-size:13px}label.p{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-top:1px solid #eee}
input[type=checkbox],input[type=radio]{width:22px;height:22px;flex:none;margin:0}
input[type=text],input[type=url],input[type=password],select,textarea{width:100%;font:inherit;padding:10px;border:1px solid #bcc;border-radius:8px;margin:4px 0 8px;background:#fff;color:inherit}
textarea{min-height:90px}textarea.isi{min-height:420px}
button,.b{font:inherit;font-weight:600;border:0;border-radius:10px;padding:12px 16px;background:#0b2545;color:#fff;margin:4px 4px 4px 0;text-decoration:none;display:inline-block}
button.ya{background:#0f8b8d}button.no{background:#a4343a}button.l{background:#e4e9f0;color:#14213d}
.t{display:inline-block;font-size:12px;border-radius:6px;padding:1px 7px;margin-right:4px;background:#e4e9f0}
.t.r{background:#f7d7d9;color:#7d1f25}.t.g{background:#d3efe3;color:#14633f}.t.y{background:#fdecc0;color:#6d5200}
.pesan{background:#fdecc0;border-radius:10px;padding:10px 12px}
.foto{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.foto figure{margin:0;font-size:12px}
img{max-width:100%;border-radius:8px}.th{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:4px 0}
.th img{width:100%;aspect-ratio:1;object-fit:cover}.baris{display:flex;gap:10px}.baris>img{width:96px;height:72px;object-fit:cover}
"""
JS = """document.addEventListener('submit',function(e){var b=e.submitter;
if(b&&b.dataset.tanya&&!confirm(b.dataset.tanya)){e.preventDefault();}});
document.addEventListener('click',function(e){var b=e.target.closest('[data-centang]');if(!b)return;
document.querySelectorAll('input[name=pilih]').forEach(function(c){c.checked=b.dataset.centang==='awal'&&!!c.dataset.saran});hitung();});
function hitung(){var n=document.getElementById('n');if(n)n.textContent=document.querySelectorAll('input[name=pilih]:checked').length}
document.addEventListener('click',function(e){var b=e.target.closest('[data-satu]');if(!b)return;
e.preventDefault();if(b.dataset.tanya&&!confirm(b.dataset.tanya))return;
var r=b.closest('.s,.k'),buang=b.formAction.indexOf('/buang')>0||b.formAction.indexOf('/tolak')>0||b.formAction.indexOf('/setuju')>0;
r.querySelectorAll('button').forEach(function(x){x.disabled=true});
fetch(b.formAction,{method:'POST',redirect:'manual',body:new URLSearchParams({satu:b.value})}).then(function(h){
if(h.type!=='opaqueredirect'&&!h.ok)throw 0;
if(buang)r.remove();else r.querySelector('.m:last-child').innerHTML=b.formAction.indexOf('/ranking/')>0?'<b>Masuk antrean; ditulis dan dijadwalkan otomatis (cek Redaksi)</b>':'<b>Sedang ditulis; hasilnya muncul di Draf</b>';hitung();
}).catch(function(){r.querySelectorAll('button').forEach(function(x){x.disabled=false});alert('Gagal; coba lagi')});});
document.addEventListener('change',function(e){if(e.target.name==='judul_pilihan')
document.querySelector('input[name=judul]').value=e.target.value;});
document.addEventListener('change',hitung);hitung();
document.addEventListener('click',function(e){var b=e.target.closest('[data-salin]');if(!b)return;
var t=b.dataset.salin,ok=function(){b.textContent='Tersalin';setTimeout(function(){b.textContent='Salin'},1500)};
var lama=function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();
if(document.execCommand('copy'))ok();a.remove()};
if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(ok,lama);else lama();});"""
JS += bank.SKRIP

LABEL = {"antre_tulis": "menunggu ditulis", "menulis": "sedang ditulis", "antre_batch": "di antrean (hemat 50%)",
         "draf": "siap diperiksa", "gagal": "gagal", "ditolak_ai": "ditolak sortir", "ditolak": "ditolak",
         "antre_kirim": "menunggu dikirim", "mengirim": "sedang dikirim", "terkirim": "terjadwal"}


def halaman(judul, isi, aktif, lokal, pesan="", segar=0):
    menu = [("/ranking", "Ranking"), ("/riset", "Riset"), ("/riset?s=kemenhaj", "Kemenhaj"), ("/riset?s=asosiasi", "Asosiasi"),
            ("/riset?s=media", "Media"), ("/riset?s=travel", "Web Travel"), ("/travel", "IG Travel"), ("/riset?s=kegiatan", "Kegiatan"), ("/safar", "Safar Makkah"), ("/video", "Video Editor"),
            ("/bank", "Bank"), ("/draf", "Draf"), ("/redaksi", "Redaksi"), ("/revisi", "Revisi"), ("/terbit", "Terbit")] + ([("/pengaturan", "Pengaturan")] if lokal else [])
    nav = "".join(f'<a href="{u}"{" class=on" if u == aktif else ""}>{n}</a>' for u, n in menu)
    antre = tulis.dipesan()
    biaya = f"AI bulan ini ${tulis.biaya_bulan_ini():.3f}" + (f" + antre ≤${antre:.2f}" if antre else "") + f" / ${konfig.batas_biaya():.0f}"
    # Segarkan otomatis hanya bila Juragan tidak sedang memilih/mengetik (meta refresh dulu menghapus centang)
    meta = ""
    kabar = f'<p class="pesan">{E_(pesan)}</p>' if pesan else ""
    muat_ulang = ("<script>(function t(){setTimeout(function(){var a=document.activeElement;"
                  "if(document.querySelector('input[type=checkbox]:checked')||(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)))t();"
                  f"else location.reload();}},{int(segar) * 1000 + 3000});}})();</script>") if segar else ""
    return (f'<!doctype html><html lang="id"><head><meta charset="utf-8">{meta}'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{E_(judul)} · Ruang Redaksi</title>'
            f'<style>{CSS}</style></head><body><header><b>Ruang Redaksi Elharamain News</b><br><small>{biaya}</small>'
            f'<nav>{nav}</nav></header><main>{kabar}{isi}</main><script src="/app.js"></script>{muat_ulang}</body></html>')


tugas_pagi = {"proses": None}
antre_ranking, sibuk_ranking = queue.Queue(), {"v": False}


def pekerja_ranking():
    """Setujui di Ranking: tulis dan jadwalkan satu per satu (antrean), tanpa menolak klik berikutnya."""
    while True:
        nomor = antre_ranking.get()
        sibuk_ranking["v"] = True
        try:
            di = os.path.dirname(os.path.abspath(__file__))
            with open(konfig.jalur("pagi-hasil.log"), "a", encoding="utf-8") as log:
                subprocess.run([sys.executable, "-u", os.path.join(di, "pagi.py"), "pilih", str(nomor)], cwd=di, stdout=log,
                               stderr=subprocess.STDOUT, timeout=3600)
        except Exception as e:
            print("pekerja_ranking:", konfig.samarkan(e), flush=True)
        finally:
            sibuk_ranking["v"] = antre_ranking.qsize() > 0


def pagi_jalan():
    p = tugas_pagi["proses"]
    return (bool(p) and p.poll() is None) or sibuk_ranking["v"] or not antre_ranking.empty()


def tayangkan_ranking(nomor):
    """Masukkan nomor ke antrean; dikerjakan satu per satu oleh pekerja_ranking (pagi.py pilih)."""
    nomor = [n for n in dict.fromkeys(nomor) if str(n).isdigit()]
    if not nomor:
        return "Tidak ada yang dipilih"
    if not pagi_jalan():
        open(konfig.jalur("pagi-hasil.log"), "w").close()
    with konfig.kunci_data:  # langsung dicatat agar hilang dari Riset/Ranking sebelum giliran ditulis (Juragan 15 Des 2026)
        pg = konfig.muat("pagi.json", {})
        daftar_id = pg.get("daftar", [])
        ids = [daftar_id[int(n) - 1] for n in nomor if 1 <= int(n) <= len(daftar_id)]
        if ids:
            konfig.simpan("pagi.json", {**pg, "dipilih": list(dict.fromkeys(pg.get("dipilih", []) + ids))})
    for n in nomor:
        antre_ranking.put(int(n))
    sibuk_ranking["v"] = True
    return f"{len(nomor)} berita masuk antrean tulis dan jadwalkan; hasilnya muncul di halaman ini"


def hal_ranking():
    p = konfig.muat("pagi.json", {"tanggal": None, "daftar": []})
    kandidat = {k["id"]: k for k in konfig.muat("riset.json", {"kandidat": []})["kandidat"]}
    draf, jalan = konfig.semua_draf(), pagi_jalan()
    hari_ini = terbit.ranking_berlaku(p, konfig.kini().date())  # masih bisa dipilih
    o = ['<div class="k"><b>Ranking berita ' + E_(wib((p.get("tanggal") or "") + "T00:00")[:5] or "belum ada") + "</b>"
         '<div class="m">Diperbarui otomatis tiap pukul 06.00 dan 18.00. Setujui = ditulis dan dijadwalkan (sebelum 17.00 tayang hari itu, malam tayang besok mulai 07.00). '
         'Buang = topik tidak muncul lagi.</div></div>']
    try:
        with open(konfig.jalur("pagi-hasil.log"), encoding="utf-8") as fh:
            hasil = fh.read()[-4000:]
    except FileNotFoundError:
        hasil = ""
    if jalan or hasil:
        o.append(f'<div class="k"><b>{"Sedang diproses… (beberapa menit)" if jalan else "Hasil terakhir"}</b>'
                 f'<div class="m" style="white-space:pre-wrap">{E_(hasil)}</div></div>')
    o.append('<form class="k" method="post" action="/ranking/tayang">')
    # yang sudah disetujui/ditulis/dibuang (ada di Draf) atau topiknya sama dengan draf TIDAK ditampilkan lagi (Juragan 14 Des 2026)
    ditulis = [riset.token(x[f]) for x in draf.values() for f in ("judul_sumber", "judul") if x.get(f)]
    for no, kid in enumerate(p.get("daftar", []), 1):  # nomor asli dipertahankan agar "pilih N" tetap benar
        k = kandidat.get(kid) or draf.get(kid)
        if not k or kid in draf or kid in p.get("dipilih", []):
            continue
        tk = riset.token(k.get("judul") or k.get("judul_sumber") or "")
        if any(riset.sama_topik(tk, t) for t in ditulis):
            continue
        if hari_ini:
            aksi = ('<div><button class="ya" data-satu="1" formaction="/ranking/satu/tayang" formnovalidate '
                    f'name="satu" value="{no}" data-tanya="Setujui: tulis dan jadwalkan berita ini?">Setujui</button>'
                    f'<button class="no" data-satu="1" formaction="/riset/satu/buang" formnovalidate name="satu" '
                    f'value="{E_(kid)}" data-tanya="Buang topik ini? Tidak muncul lagi di Riset dan Ranking.">Buang</button></div>')
        else:
            aksi = ""
        o.append(f'<div class="p s" style="display:flex;gap:10px;align-items:center;justify-content:space-between">'
                 f'<span><b>{no}.</b> {E_(k.get("judul") or k.get("judul_sumber", ""))}<br>'
                 f'<span class="m">{E_(k["kategori"])} · {E_(k.get("nama") or k.get("sumber_nama") or "")} · '
                 f'{E_(wib(k.get("waktu") or k.get("waktu_sumber") or ""))} '
                 f'<a href="{E_(k.get("url") or k.get("sumber_url") or "#")}" target="_blank" rel="noopener noreferrer">sumber</a>'
                 f'</span></span>{aksi}</div>')
    if not hari_ini:
        o.append('<div class="m">Ranking terbaru belum ada.</div>')
    o.append("</form>")
    return "".join(o), (10 if jalan else 0)


def wib(iso):
    """2026-12-07T18:15 -> 07/12 18:15"""
    return f"{iso[8:10]}/{iso[5:7]} {iso[11:16]}" if iso and len(iso) >= 16 else ""


def tombol(aksi, teks, kelas="", tanya="", tersembunyi=()):
    h = "".join(f'<input type="hidden" name="{k}" value="{E_(v)}">' for k, v in tersembunyi)
    t = f' data-tanya="{E_(tanya)}"' if tanya else ""
    return f'<form method="post" action="{aksi}" style="display:inline">{h}<button class="{kelas}"{t}>{E_(teks)}</button></form>'


def tombol_buang(did, kelas="no", tanya=""):
    """Buang tanpa memuat ulang halaman (ditangani JS data-satu): posisi gulir tetap, baris hilang."""
    t = f' data-tanya="{E_(tanya)}"' if tanya else ""
    return (f'<form method="post" action="/d/{did}/tolak" style="display:inline"><button class="{kelas}" data-satu="1" '
            f'formaction="/d/{did}/tolak" formnovalidate name="satu" value="{did}"{t}>Buang</button></form>')


def tombol_setuju(did, teks="Setujui", tanya=""):
    """Setujui tanpa memuat ulang halaman (JS data-satu): baris hilang, posisi gulir tetap."""
    t = f' data-tanya="{E_(tanya)}"' if tanya else ""
    return (f'<form method="post" action="/d/{did}/setuju" style="display:inline"><button class="ya" data-satu="1" '
            f'formaction="/d/{did}/setuju" formnovalidate name="satu" value="{did}"{t}>{E_(teks)}</button></form>')


def gambar_album(fid, file_id):
    return f'/album-foto?a={urllib.parse.quote(fid)}&id={urllib.parse.quote(file_id)}'


def tgl(iso):
    return f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}" if iso else ""


class _JudulAlbum(dict):
    """Judul usulan Kegiatan per album (data/album-judul.json), dibaca setiap tampil."""
    def get(self, k, d=None):
        return konfig.muat("album-judul.json", {}).get(k, d)

    def __getitem__(self, k):
        return konfig.muat("album-judul.json", {})[k]


JUDUL_ALBUM = _JudulAlbum()


def bagian_kegiatan(draf, jatah):
    """Rombongan terbaru dari album Drive (tanpa AI); jatah yang belum terisi ditandai sebagai saran."""
    n = sum(1 for d in draf.values() if d.get("kategori") == "Kegiatan" and d.get("status") not in ("ditolak", "terkirim"))
    c, daftar = album.cache(), album.tersedia()
    sisa = max(0, jatah - n)
    o = [f'<h2>Kegiatan <span class="m">jatah {jatah}, sedang disiapkan {n}</span></h2><div class="k">']
    for a in daftar:
        centang = sisa > 0 and not a["peringatan"]
        sisa -= centang
        info = ["Haji" if a["jenis"] == "haji" else f"Berangkat {tgl(a['berangkat'])} (nama folder)", f"{a['jumlah']} foto"]
        if a["dari"]:
            info.append(f"berkas bertanda {tgl(a['dari'])[:5]}–{tgl(a['sampai'])[:5]}")
        tanda = f'<br><span class="t y">{E_(a["peringatan"])}</span>' if a["peringatan"] else ""
        thumbs = "".join(f'<img loading="lazy" src="{gambar_album(a["id"], i)}" alt="">' for i in a["contoh"])
        o.append(f'<label class="p"><input type="checkbox" name="pilih" value="album:{E_(a["id"])}"{" data-saran=1" if centang else ""} autocomplete="off">'
                 f'<span style="flex:1"><b>{E_(a["label"])}</b><br>' + (("<b>Judul usulan:</b><br>" + "<br>".join("• " + E_(j) for j in (JUDUL_ALBUM.get(a["id"]) if isinstance(JUDUL_ALBUM.get(a["id"]), list) else [JUDUL_ALBUM.get(a["id"])])) + "<br>") if JUDUL_ALBUM.get(a["id"]) else "") +
                 f'<span class="m">Album: {E_(a["nama"])} · {E_(" · ".join(info))}</span>'
                 f'{tanda}<span class="th">{thumbs}</span></span></label>')
    if not daftar:
        o.append('<div class="m">' + ("Sedang membaca album Drive…" if album.status["jalan"] else "Belum ada album yang bisa ditampilkan.") + "</div>")
    keterangan = f"Daftar album dibaca {wib(c.get('waktu')) or 'belum pernah'}. {c.get('galat', '')}"
    o.append(f'<div class="m">{E_(keterangan)} <button class="l" formaction="/riset/album" formnovalidate>Muat ulang album</button></div>'
             '<div><a href="/kegiatan">Isi artikel Kegiatan sendiri (foto asli) →</a></div></div>')
    return "".join(o)


KATEGORI_LUAR = {"Berita", "Fiqih", "Dunia Islam", "Sejarah Islam", "Wisata Halal", "Media Arab"}


def kelompok_sumber(nama):
    """Kelompokkan sumber riset untuk tab: kemenhaj / asosiasi / travel / media (Juragan 13 Des 2026)."""
    n = nama or ""
    if n.startswith("Kementerian Haji") or n.startswith("Kemenhaj"):
        return "kemenhaj"
    if n in ("HIMPUH", "ASPHIRASI") or n.startswith("AMPHURI"):
        return "asosiasi"
    if n.startswith("Blog travel"):
        return "travel"
    return "media"


SITUS_TRAVEL = {"almiratravel.co.id": "Almira Travel", "hanahajiumroh.com": "Hana Tours", "wafdullah.com": "Wafdullah",
                "arrayyan.travel": "Arrayyan Travel", "rabbanitour.com": "Rabbani Tour"}


def label_sumber(k):
    """Nama sumber untuk Juragan (hanya tampilan; di artikel nama travel tetap DILARANG)."""
    n = k.get("nama") or ""
    if n.startswith("Blog travel"):
        host = (urllib.parse.urlsplit(k.get("url", "")).hostname or "").removeprefix("www.")
        return f"Web travel: {SITUS_TRAVEL.get(host, host)} ({host})"
    return n


JUDUL_SUMBER = {"kemenhaj": "Artikel dari Kemenhaj (haji.go.id dan kanwil)", "asosiasi": "Artikel dari asosiasi (HIMPUH, ASPHIRASI, AMPHURI)",
                "media": "Artikel dari media (Antara, Republika, Detik, CNN, NU Online, SPA, Google News, dan lain-lain)",
                "travel": "Artikel dari web travel umrah (bahan saja; nama travel tidak boleh disebut di artikel kita)",
                "kegiatan": "Kegiatan jemaah Elharamain Wisata (album foto asli dari Drive)"}


def hal_riset(sumber=None):
    r = konfig.muat("riset.json", {"waktu": None, "kandidat": []})
    draf = konfig.semua_draf()
    o = ['<div class="k">']
    if status_riset["jalan"]:
        o.append(f"<b>Sedang mengumpulkan…</b> {E_(status_riset['pesan'])}")
    else:
        o.append(tombol("/riset/kumpulkan", "Kumpulkan berita", "ya"))
        o.append(f'<div class="m">Terakhir: {E_(wib(r["waktu"]) or "belum pernah")} · tanpa AI, ±1 menit. {E_(status_riset["pesan"])}</div>')
    if r.get("galat"):
        o.append(f'<div class="m">Umpan gagal: {E_("; ".join(r["galat"]))}</div>')
    o.append("</div>")
    album.segarkan_latar()
    ditulis = [riset.token(d[x]) for d in draf.values() for x in ("judul_sumber", "judul") if d.get(x)]
    antre_pilih = set(konfig.muat("pagi.json", {}).get("dipilih", []))  # disetujui di Ranking, belum jadi draf
    pilih = [k for k in r["kandidat"] if k["id"] not in draf and k["id"] not in antre_pilih
             and (k.get("manual") or riset.relevan(k["judul"]) or k.get("kategori") in riset.KATEGORI_BEBAS)
             and not any(riset.sama_topik(riset.token(k["judul"]), t) for t in ditulis)]
    if sumber in JUDUL_SUMBER:
        if sumber != "kegiatan":
            pilih = [k for k in pilih if kelompok_sumber(k.get("nama")) == sumber]
        else:
            pilih = []
        o.append(f'<div class="k"><b>{E_(JUDUL_SUMBER[sumber])}</b><div class="m">{(str(len(pilih)) + " kandidat. ") if sumber != "kegiatan" else ""}Tab lain: Kemenhaj, Asosiasi, Media, Web Travel, IG Travel.</div></div>')
    o.append('<form method="post" action="/riset/tulis">')
    for kat, (_, jatah) in konfig.KATEGORI.items():
        if kat == "Kegiatan":
            if konfig.TAMPIL_KEGIATAN or sumber == "kegiatan":
                o.append(bagian_kegiatan(draf, jatah))
            continue
        if sumber == "kegiatan":
            continue
        baris = [k for k in pilih if k["kategori"] == kat]
        centang = sum(k["centang"] for k in baris)
        kurang = f'<span class="t y">kurang {jatah - centang}</span>' if centang < jatah and r["waktu"] else ""
        o.append(f'<h2>{E_(kat)} <span class="m">jatah {jatah}</span> {kurang}</h2><div class="k">')
        for k in baris:
            tag = '<span class="t y">haji reguler</span>' if k.get("reguler") else ""
            o.append(f'<div class="s"><label class="p"><input type="checkbox" name="pilih" value="{k["id"]}"{" data-saran=1" if k["centang"] else ""} autocomplete="off">'
                     f'<span>{E_(k["judul"])}<br>' + (f'<b>Judul usulan:</b> {E_(k["judul_usulan"])}<br>' if k.get("judul_usulan") else "") +
                     f'<span class="m">{E_(label_sumber(k))} · {E_(wib(k["waktu"]))} '
                     f'{tag}<a href="{E_(k["url"])}" target="_blank" rel="noopener noreferrer">sumber</a></span></span></label>'
                     f'<div class="m"><button class="ya" name="satu" value="{k["id"]}" data-satu="1" formaction="/riset/satu/tulis" formnovalidate>Setujui</button> '
                     f'<button class="no" name="satu" value="{k["id"]}" data-satu="1" formaction="/riset/satu/buang" formnovalidate '
                     f'data-tanya="Buang topik ini? Tidak muncul lagi di Riset.">Buang</button></div></div>')
        o.append("</div>" if baris else f'<span class="m">Tidak ada kandidat {riset.HARI_TIPS if kat in ("Tips Umroh", "Review Hotel", "Review Tempat") else 4} hari terakhir.</span></div>')
    o.append('<div class="k"><b><span id="n">0</span> dicentang</b><br>'
             '<button type="button" class="l" data-centang="awal">Centang saran</button>'
             '<button type="button" class="l" data-centang="kosong">Kosongkan</button>'
             '<div class="m">Ditulis oleh News ringan (langganan Claude, tanpa saldo API). Satu artikel ±1 menit.</div>'
             '<button class="ya" data-tanya="Tulis artikel yang dicentang?">Tulis yang dicentang</button></div></form>')
    opsi = "".join(f"<option>{E_(k)}</option>" for k in konfig.KATEGORI if k != "Kegiatan")
    o.append('<h2>Tambah sumber sendiri</h2><form class="k" method="post" action="/riset/manual">'
             f'<input type="url" name="url" placeholder="Tempel tautan berita (domain sumber resmi)" required>'
             f'<select name="kategori">{opsi}</select><button>Tambahkan</button></form>')
    # muat ulang otomatis hanya saat daftar album masih kosong, agar centang tidak ter-reset
    return "".join(o), (5 if status_riset["jalan"] or (album.status["jalan"] and not album.cache()["albums"]) else 0)


def hal_draf():
    semua = konfig.semua_draf()
    proses = [d for d in semua.values() if d["status"] in ("antre_tulis", "menulis", "antre_batch", "gagal", "ditolak_ai")]
    o = ['<div class="k">', tombol("/draf/cek", "Cek antrean sekarang", "l"),
         '<div class="m">Antrean juga dicek otomatis tiap 2 menit. Artikel yang selesai pindah ke Redaksi.</div></div>']
    for d in sorted(proses, key=lambda x: x["dibuat"], reverse=True):
        aksi = (tombol(f"/d/{d['id']}/ulang", "Tulis ulang", "l", "Tulis ulang artikel ini?")
                + tombol_buang(d["id"], "l")) if d["status"] in ("gagal", "ditolak_ai") else ""
        o.append(f'<div class="k"><span class="t {"r" if d["status"] in ("gagal", "ditolak_ai") else "y"}">{LABEL[d["status"]]}</span>'
                 f'<span class="t">{E_(d["kategori"])}</span><h3>{E_(d.get("judul_sumber", ""))}</h3>'
                 f'<div class="m">{E_(d.get("catatan", ""))}</div>{aksi}</div>')
    if not proses:
        o.append('<div class="k">Tidak ada yang sedang ditulis. Pilih berita di halaman Riset.</div>')
    jalan = any(d["status"] in ("antre_tulis", "menulis") for d in proses)
    return "".join(o), (10 if jalan else 0)


def lencana(d):
    gagal = sum(t["level"] == "FAIL" for t in d.get("lint", []))
    warn = sum(t["level"] == "WARN" for t in d.get("lint", []))
    o = f'<span class="t">{E_(d["kategori"])}</span>'
    o += f'<span class="t r">lint gagal {gagal}</span>' if gagal else '<span class="t g">lint lolos</span>'
    o += f'<span class="t y">peringatan {warn}</span>' if warn else ""
    o += '<span class="t r">ucapan belum dicek</span>' if d.get("belum_dicek") else ""
    alasan = foto.alasan_tak_boleh(d)
    if alasan:
        o += f'<span class="t r">{E_(alasan)}</span>'
    elif d.get("foto_saran"):
        o += '<span class="t y">foto saran, periksa</span>'
    return o


def gambar(kunci, besar=False):
    return f'/foto?k={urllib.parse.quote(kunci)}' + ("&amp;besar=1" if besar else "")


def hal_redaksi():
    semua = sorted(konfig.semua_draf_baca().values(), key=lambda x: x["dibuat"], reverse=True)
    siap = [d for d in semua if d["status"] == "draf"]
    jalan = [d for d in semua if d["status"] in ("antre_kirim", "mengirim")]
    kirim = sorted((d for d in semua if d["status"] == "terkirim"), key=lambda x: x.get("jadwal", ""), reverse=True)[:40]
    o = []
    if not terbit.siap():
        o.append('<p class="pesan">Akun WordPress belum diisi: tombol Setuju belum bisa dipakai.</p>')
    def alasan_tahan(d):
        a = [t["pesan"] for t in d.get("lint", []) if t["level"] == "FAIL"]
        alasan_foto = foto.alasan_tak_boleh(d)
        if alasan_foto:
            a.append(alasan_foto)
        if d.get("belum_dicek"):
            a.append("ucapan belum dicek")
        # gerbang final (Juragan 13 Des 2026): yang abu-abu tidak boleh ikut dianggap siap
        a += [t["pesan"] + " (belum dibereskan)" for t in d.get("lint", []) if t.get("kode") == "L15-TRAVEL-LAIN"]
        try:
            if d.get("foto") and foto.buatan_ai(d["foto"]) and d.get("kategori") != "Kegiatan":
                a.append("gambar utama buatan AI: pastikan remake dari foto asli (SOP gambar) dan bukan tempat ibadah")
        except Exception:
            pass
        return a
    tertahan = [d for d in siap if alasan_tahan(d)]
    layak = [d for d in siap if not alasan_tahan(d)]
    if layak:
        o.append('<div class="k">' + tombol("/redaksi/setuju-semua", f"Setuju semua ({len(layak)})", "ya",
                 "Jadwalkan semua draf layak di bawah ini? Sebelum 17.00 tayang hari ini.",
                 [("id", d["id"]) for d in layak]) + '<div class="m">Hanya draf yang lolos pemeriksaan. Draf yang ditahan ada di bagian bawah.</div></div>')
    elif siap:
        o.append('<div class="k"><div class="m">Tidak ada draf yang lolos penuh. Semua draf di bawah ditahan; perbaiki dulu atau setujui satu per satu.</div></div>')

    def kartu(d, tahan):
        img = f'<img src="{gambar(d["foto"])}" alt="">' if d.get("foto") and foto.berkas(d["foto"]) else ""
        status = f'<span class="t y">{LABEL[d["status"]]}</span>' if d["status"] != "draf" else ""
        aksi = ""
        if d["status"] == "draf":
            awas = (" PERHATIAN: ucapan di artikel ini belum dicek." if d.get("belum_dicek") else "") + (
                " PERHATIAN: tidak lolos pemeriksaan (lint)." if gagal_lint(d) else "")
            aksi = ("<div>" + tombol_setuju(d["id"], "Setujui tetap" if tahan else "Setujui")  # tanpa pop-up (Juragan 19 Des 2026)
                    + tombol_buang(d["id"], "no")
                    + f' <a class="b l" href="/revisi?d={d["id"]}">Revisi</a></div>')
        ket = ('<div class="m"><b>Ditahan, tidak ikut Setuju semua:</b> ' + E_("; ".join(alasan_tahan(d))) + "</div>") if tahan else ""
        return (f'<div class="k"><div class="baris">{img}<div><h3><a href="/d/{d["id"]}">{E_(d["judul"])}</a></h3>'
                f'{status}{lencana(d)}{ket}<div class="m">{E_(d.get("catatan", ""))}</div></div></div>{aksi}</div>')

    for d in jalan + layak:
        o.append(kartu(d, False))
    if tertahan:
        o.append(f"<h2>Ditahan, perlu diperbaiki ({len(tertahan)})</h2>")
        for d in tertahan:
            o.append(kartu(d, True))
    if not siap and not jalan:
        o.append('<div class="k">Belum ada draf.</div>')
    if kirim:
        o.append("<h2>Sudah terjadwal di WordPress</h2>")
        for d in kirim:
            o.append(f'<div class="k"><b>{E_(wib(d.get("jadwal", "")))}</b> · {E_(d["judul"])} '
                     f'<a href="{E_(d.get("link") or "#")}" target="_blank" rel="noopener">tautan</a></div>')
    return "".join(o), (8 if jalan else 0)


def isi_pratinjau(d):
    badan = [p for p in d["paragraf"] if p != tulis.CTA]
    sisip = [k for k in d.get("sisipan") or [] if k != d.get("foto") and foto.berkas(k)]
    di = list(zip(tulis.letak(len(badan), len(sisip)), sisip))
    return "".join(f"<p>{p}</p>" + "".join(f'<img src="{gambar(k, True)}" alt="">'
                                          + (f'<div class="m">{tulis.KETERANGAN_FOTO}</div>' if foto.dokumentasi(k) and not foto.buatan_ai(k)
                                          else "")
                                          for posisi, k in di if posisi == i)
                   for i, p in enumerate(badan + [tulis.CTA], 1))


def panel_album(did, d, hal):
    """Ganti foto utama/sisipan dari album yang sama, sebelum Setuju."""
    berkas = album.berkas_album(d["album"])
    semua = foto.katalog()
    sisip = d.get("sisipan") or []
    per = 12
    halaman_ke = hal % max(1, -(-len(berkas) // per))
    # mulai dari tengah album: awal album sering berisi perjalanan
    putar = berkas[len(berkas) // 3:] + berkas[:len(berkas) // 3]
    o = [f'<h2>Foto album: {E_(d.get("album_nama", ""))}</h2><div class="k">'
         f'<div class="m">1 foto utama + maksimal 3 sisipan (terpasang {len(sisip)}). Jangan pilih foto bandara/pesawat atau close-up wajah.</div>']
    if sisip:
        o.append('<div class="foto">' + "".join(
            f'<figure><img src="{gambar(k)}" alt=""><figcaption>sisipan<br>' + tombol(f"/d/{did}/lepas", "Lepas", "l", "", [("k", k)])
            + "</figcaption></figure>" for k in sisip if foto.berkas(k)) + "</div><hr>")
    dipakai = {semua[k].get("drive") for k in [d.get("foto"), *sisip] if k in semua}
    o.append('<div class="foto">')
    for fid, _ in putar[halaman_ke * per:(halaman_ke + 1) * per]:
        aksi = ('<span class="t g">terpasang</span>' if fid in dipakai else
                tombol(f"/d/{did}/album", "Utama", "l", "", [("id", fid), ("sebagai", "utama")])
                + tombol(f"/d/{did}/album", "Sisipkan", "l", "", [("id", fid), ("sebagai", "sisip")]))
        o.append(f'<figure><img loading="lazy" src="{gambar_album(d["album"], fid)}" alt=""><figcaption>{aksi}</figcaption></figure>')
    o.append(f'</div><a class="b" href="/d/{did}?hal={halaman_ke + 1}">Foto lain →</a> <span class="m">{len(berkas)} foto di album</span></div>')
    return "".join(o)


def ubah_foto_album(did, d, aksi, f):
    sisip = list(d.get("sisipan") or [])
    if aksi == "lepas":
        sisip = [k for k in sisip if k != f.get("k")]
        konfig.ubah_draf(did, sisipan=sisip)
        return "Foto dilepas"
    if not d.get("album"):
        raise ValueError("Draf ini tidak punya album")
    sebagai_sisipan = f.get("sebagai") == "sisip"
    if sebagai_sisipan and len(sisip) >= 3:
        raise ValueError("Sisipan sudah 3; lepas satu dulu")
    kunci = album.ambil(d["album"], f.get("id", ""), d.get("judul_sumber", "Kegiatan"))
    if sebagai_sisipan:
        if kunci != d.get("foto") and kunci not in sisip:
            sisip.append(kunci)
        konfig.ubah_draf(did, sisipan=sisip)
        return "Foto disisipkan"
    konfig.ubah_draf(did, foto=kunci, foto_saran=False, sisipan=[k for k in sisip if k != kunci])
    return "Foto utama diganti"


def hal_detail(did, hal=0):
    d = konfig.draf(did)
    if not d or "paragraf" not in d:
        return '<div class="k">Draf tidak ditemukan.</div>'
    o = [f'<div class="k">{lencana(d)}<span class="t">{LABEL[d["status"]]}</span><div class="m">{E_(d.get("catatan", ""))}</div>']
    if d.get("sumber_url"):
        o.append(f'<div>Sumber: <a href="{E_(d["sumber_url"])}" target="_blank" rel="noopener noreferrer">{E_(d.get("sumber_nama", "sumber"))} — {E_(d.get("judul_sumber", ""))}</a></div>')
    if d.get("belum_dicek"):
        o.append('<div class="pesan"><b>Ucapan di artikel ini belum dicek.</b> Dari transkrip otomatis: putar videonya, '
                 'cocokkan kutipan, angka, dan nama pembicara sebelum Setuju.</div>')
    if d.get("bahan_dipotong"):
        o.append('<div class="m">Teks sumber sangat panjang dan dipotong; periksa bagian akhirnya di sumber.</div>')
    o.append("</div>")
    if d.get("lint"):
        o.append('<div class="k"><b>Pemeriksaan lint</b>' + "".join(
            f'<div class="m"><span class="t {"r" if t["level"] == "FAIL" else "y"}">{E_(t["level"])}</span>{E_(t["pesan"])}'
            f'{" — <i>" + E_(t["kutipan"][:140]) + "</i>" if t["kutipan"] else ""}</div>' for t in d["lint"]) + "</div>")
    punya = d.get("foto") and foto.berkas(d["foto"])
    o.append('<div class="k">' + (f'<img src="{gambar(d["foto"], True)}" alt="">' if punya else "<b>Belum ada foto.</b>")
             + f'<h3>{E_(d["judul"])}</h3><div class="m">{E_(d.get("excerpt", ""))}</div>'
             + isi_pratinjau(d) + "</div>")
    if d["status"] != "draf":
        return "".join(o)
    opsi = "".join(f'<option{" selected" if k == d["kategori"] else ""}>{E_(k)}</option>' for k in konfig.KATEGORI)
    isi = "\n\n".join(p for p in d["paragraf"] if p != tulis.CTA)
    pilihan = "".join(f'<label class="p"><input type="radio" name="judul_pilihan" value="{E_(j)}"{" checked" if j == d["judul"] else ""}>'
                      f'<span>{E_(j)} <span class="m">({len(j)})</span></span></label>' for j in d.get("judul_pilihan", []))
    if pilihan:
        pilihan = f'<div><b>Pilih judul</b>{pilihan}</div>'
    o.append(f'<h2>Edit & setujui</h2><form class="k" method="post" action="/d/{did}/simpan">' + pilihan +
             f'<label>Judul ({len(d["judul"])} karakter)<input type="text" name="judul" value="{E_(d["judul"])}"></label>'
             f'<label>Ringkasan ({len(d.get("excerpt", ""))} karakter)<textarea name="excerpt">{E_(d.get("excerpt", ""))}</textarea></label>'
             f'<label>Kategori<select name="kategori">{opsi}</select></label>'
             f'<label>Isi (pisahkan paragraf dengan baris kosong; ajakan WhatsApp ditambahkan otomatis)<textarea class="isi" name="isi">{E_(isi)}</textarea></label>'
             f'<button class="l">Simpan</button>'
             f'<button class="ya" formaction="/d/{did}/setuju">Setuju</button>'
             f'<button class="no" formaction="/d/{did}/tolak">Tolak</button>'
             f' <a class="b l" href="/revisi?d={did}">Revisi</a></form>')
    if d.get("album"):
        o.append(panel_album(did, d, hal))
    semua, terpakai = foto.katalog(), foto.baru_dipakai(did)
    if d["kategori"] != "Kegiatan":
        catatan = E_(d.get("gambar_catatan", ""))
        if d.get("gambar_status"):
            badan = "<b>Gambar sedang dibuat (±1–2 menit)…</b>"
        elif gemini.siap():
            badan = tombol(f"/d/{did}/gambar", "Buat gambar (Gemini)", "ya") + f'<div class="m">{catatan}</div>'
        else:
            badan = '<div class="m">Isi kunci API Gemini di Pengaturan untuk membuat infografis.</div>'
        o.append(f'<h2>Infografis</h2><div class="k">{badan}</div>')
    o.append('<h2>Foto</h2>' + f'<form class="k" method="post" action="/d/{did}/unggah" enctype="multipart/form-data">'
             '<input type="file" name="foto" accept="image/jpeg,image/png" required>'
             '<input type="text" name="keterangan" placeholder="Keterangan singkat isi foto">'
             '<label class="p"><input type="checkbox" name="hak" value="1" required><span>Foto ini milik Elharamain atau saya berhak memakainya'
             + (" dan ini foto asli kegiatannya" if d["kategori"] == "Kegiatan" else "") + '</span></label><button>Unggah & pakai</button></form>')
    o.append('<div class="k"><div class="foto">')
    for kunci, f in semua.items():
        if d["kategori"] == "Kegiatan" and not f.get("asli"):
            continue
        if f.get("ai") and f["ai"] != did:
            continue
        if f.get("album") and f["album"] != d.get("album"):
            continue
        dipakai = '<span class="t y">dipakai &lt; 7 hari</span>' if kunci in terpakai else ""
        pakai = '<span class="t g">terpasang</span>' if kunci == d.get("foto") else tombol(f"/d/{did}/foto", "Pakai", "l", "", [("k", kunci)])
        o.append(f'<figure><img loading="lazy" src="{gambar(kunci)}" alt=""><figcaption>{E_(f["judul"][:90])}<br>'
                 f'<span class="m">{E_(f["saran"][:90])}</span><br>{dipakai}{pakai}</figcaption></figure>')
    o.append("</div></div>")
    return "".join(o)


def hal_kegiatan():
    return ('<h2>Artikel Kegiatan jemaah</h2><form class="k" method="post" action="/kegiatan" enctype="multipart/form-data">'
            '<input type="text" name="judul" placeholder="Judul" required>'
            '<textarea class="isi" name="isi" placeholder="Tulisan jadi (pisahkan paragraf dengan baris kosong) atau catatan kegiatan untuk ditulis Claude" required></textarea>'
            '<input type="text" name="excerpt" placeholder="Ringkasan 140-160 karakter (boleh kosong)">'
            '<label class="p"><input type="radio" name="mode" value="sendiri" checked><span>Pakai tulisan saya apa adanya (gratis)</span></label>'
            '<label class="p"><input type="radio" name="mode" value="ai"><span>Claude menulis dari catatan (berbayar)</span></label>'
            '<input type="file" name="foto" accept="image/jpeg,image/png">'
            '<label class="p"><input type="checkbox" name="hak" value="1"><span>Foto asli jemaah Elharamain</span></label>'
            '<button class="ya">Buat draf</button></form>')


def hal_pengaturan(dari_luar=False):
    env = konfig.baca_env()
    baris = []
    for k, nama, jenis in (("ANTHROPIC_API_KEY", "Kunci API Anthropic", "password"),
                           ("GEMINI_API_KEY", "Kunci API Gemini (khusus gambar)", "password"),
                           ("WP_NEWS_USER", "Pengguna WordPress (email/username)", "password"),
                           ("WP_NEWS_PASS", "Application Password WordPress", "password"),
                           ("BATAS_BIAYA_USD", "Batas biaya AI per bulan (USD)", "text")):
        ada = '<span class="t g">terisi</span>' if env.get(k) else '<span class="t r">kosong</span>'
        awal = E_(str(env.get(k, ""))) if k == "BATAS_BIAYA_USD" else ""
        baris.append(f'<label>{nama} {ada}<input type="{jenis}" name="{k}" value="{awal}" autocomplete="off" '
                     f'autocapitalize="off" spellcheck="false" placeholder="biarkan kosong bila tidak diubah"></label>')
    return ('<form class="k" method="post" action="/pengaturan">' + "".join(baris)
            + ('<label>Ketik lagi sandi web<input type="password" name="sandi_ulang" autocomplete="current-password" required></label>' if dari_luar else "")
            + '<button class="ya">Simpan</button></form>'
            '<div class="k m">Nilai tersimpan di ~/.config/elharamain-news/api-backup.env (hanya bisa dibaca pemilik) dan tidak pernah ditampilkan. '
            'Application Password dibuat di <a href="https://news.elharamainwisata.com/wp-admin/authorize-application.php" target="_blank" rel="noopener noreferrer">wp-admin</a>.</div>')


# ---------------------------------------------------------------- HTTP
class Penangan(BaseHTTPRequestHandler):
    server_version = "RuangRedaksi"
    sys_version = ""
    timeout = 60

    def log_message(self, fmt, *args):
        pass

    def lokal(self):
        """Permintaan benar-benar dari komputer ini (bukan lewat Tailscale atau proxy)."""
        return (self.client_address[0] == "127.0.0.1" and self.headers.get("Host") in HOST_LOKAL
                and not self.headers.get("X-Forwarded-For") and not self.headers.get("Forwarded"))

    def lewat_gerbang(self):
        """Diteruskan gerbang.py (sudah masuk dengan sandi web). Hanya bisa datang dari komputer ini."""
        return self.client_address[0] == "127.0.0.1" and self.headers.get("X-Redaksi-Gerbang") == "1"

    def boleh_atur(self):
        return self.lokal() or self.lewat_gerbang()

    def balas(self, kode, isi=b"", jenis="text/html; charset=utf-8", lain=()):
        if isinstance(isi, str):
            isi = isi.encode()
        self.send_response(kode)
        for k, v in (("Content-Type", jenis), ("Content-Length", str(len(isi))), ("Cache-Control", "no-store"),
                     ("X-Content-Type-Options", "nosniff"), ("X-Frame-Options", "DENY"), ("Referrer-Policy", "same-origin"),
                     ("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self'; "
                                                 "frame-ancestors 'none'; form-action 'self'"), *lain):
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(isi)
        print(f"{konfig.kini():%d/%m %H:%M:%S} {self.client_address[0]} {self.command} "
              f"{urllib.parse.urlsplit(self.path).path[:80]} {kode}", flush=True)

    def alihkan(self, ke, pesan=""):
        if pesan:
            ke += ("&" if "?" in ke else "?") + urllib.parse.urlencode({"p": pesan[:300]})
        self.balas(303, lain=(("Location", ke),))

    def do_GET(self):
        if self.headers.get("Host") not in HOST_SAH:
            return self.balas(421, "Host tidak dikenal", "text/plain; charset=utf-8")
        u = urllib.parse.urlsplit(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        jalur, segar, aktif = u.path, 0, u.path
        try:
            if jalur == "/":
                return self.alihkan("/riset")
            if jalur == "/app.js":
                return self.balas(200, JS, "text/javascript; charset=utf-8")
            if jalur == "/foto":
                if not foto.berkas(q.get("k", "")):
                    return self.balas(404, "tidak ada", "text/plain")
                isi = foto.siapkan(q["k"]) if q.get("besar") else foto.kecil(q["k"])  # besar = ukuran tayang
                return self.balas(200, isi, "image/jpeg")
            if jalur == "/album-foto":
                try:
                    isi = album.thumbnail(q.get("a", ""), q.get("id", ""))
                except Exception:
                    isi = None
                return self.balas(200, isi, "image/jpeg") if isi else self.balas(404, "tidak ada", "text/plain")
            if jalur == "/travel-gambar":
                isi = travel.gambar(q.get("k", ""))
                return self.balas(200, isi, "image/jpeg") if isi else self.balas(404, "tidak ada", "text/plain")
            if jalur == "/ranking":
                (isi, segar), judul = hal_ranking(), "Ranking"
            elif jalur == "/riset":
                sm = q.get("s") if q.get("s") in JUDUL_SUMBER else None
                (isi, segar), judul = hal_riset(sm), "Riset" + (f" · {sm}" if sm else "")
                aktif = f"/riset?s={sm}" if sm else "/riset"
            elif jalur == "/travel":
                (isi, segar), judul = travel.halaman(q), "IG Travel"
            elif jalur == "/safar":
                (isi, segar), judul = safar.halaman(q), "Safar Makkah"
            elif jalur == "/video":
                (isi, segar), judul = video.halaman(), "Video Editor"
            elif jalur == "/bank":
                (isi, segar), judul = bank.halaman(q), "Bank"
            elif jalur == "/draf":
                (isi, segar), judul = hal_draf(), "Draf"
            elif jalur == "/redaksi":
                (isi, segar), judul = hal_redaksi(), "Redaksi"
            elif jalur == "/revisi-acuan":
                a = revisi.acuan(q.get("i", ""))
                return self.balas(200, a[0], a[1]) if a else self.balas(404, "tidak ada", "text/plain")
            elif jalur == "/terbit":
                (isi, segar), judul = terbit_hari.halaman(q), "Terbit"
            elif jalur == "/revisi":
                (isi, segar), judul = revisi.halaman(q), "Revisi"
            elif jalur == "/kegiatan":
                isi, judul, aktif = hal_kegiatan(), "Kegiatan", "/riset"
            elif re.fullmatch(r"/d/[0-9a-z]+", jalur):
                isi, judul, aktif = hal_detail(jalur[3:], int(q["hal"]) if q.get("hal", "").isdigit() else 0), "Draf", "/redaksi"
                segar = 10 if (konfig.draf(jalur[3:]) or {}).get("gambar_status") else 0
            elif jalur == "/pengaturan":
                if not self.boleh_atur():
                    return self.balas(403, "Pengaturan hanya bisa dibuka di komputer server (http://127.0.0.1)",
                                      "text/plain; charset=utf-8")
                isi, judul = hal_pengaturan(self.lewat_gerbang()), "Pengaturan"
            else:
                return self.balas(404, "Tidak ada", "text/plain; charset=utf-8")
            self.balas(200, halaman(judul, isi, aktif, self.boleh_atur(), q.get("p", ""), segar))
        except Exception as e:
            print("GET:", type(e).__name__, konfig.samarkan(e), flush=True)
            self.balas(500, "Terjadi kesalahan; lihat log server", "text/plain; charset=utf-8")

    do_HEAD = do_GET

    def formulir(self):
        n = int(self.headers.get("Content-Length") or 0)
        jenis = self.headers.get("Content-Type", "")
        multi = jenis.startswith("multipart/form-data")
        if not 0 <= n <= (20_000_000 if multi else 400_000):
            raise ValueError("Kiriman terlalu besar (foto maksimal ±19 MB)")
        badan = self.rfile.read(n)
        isian, berkas = {}, {}
        if multi:
            pesan = email.parser.BytesParser(policy=email.policy.HTTP).parsebytes(
                b"Content-Type: " + jenis.encode("latin-1") + b"\r\n\r\n" + badan)
            for bagian in pesan.iter_parts():
                nama = bagian.get_param("name", header="content-disposition")
                data = bagian.get_payload(decode=True) or b""
                if bagian.get_filename() is not None:
                    if data:
                        berkas[nama] = data
                else:
                    isian[nama] = data.decode("utf-8", "replace")
        else:
            pasangan = urllib.parse.parse_qs(badan.decode("utf-8", "replace"), keep_blank_values=True)
            isian = {k: v[-1] for k, v in pasangan.items()}
            isian["_daftar"] = pasangan
        return isian, berkas

    def do_POST(self):
        host = self.headers.get("Host")
        if host not in HOST_SAH or self.headers.get("Origin") != f"http://{host}":
            return self.balas(403, "Ditolak: asal permintaan tidak sah", "text/plain; charset=utf-8")
        jalur = urllib.parse.urlsplit(self.path).path
        if jalur == "/pengaturan" and not self.boleh_atur():
            return self.balas(403, "Pengaturan hanya dari komputer server", "text/plain; charset=utf-8")
        kembali = "/riset"
        try:
            f, berkas = self.formulir()
            daftar = f.get("_daftar", {})
            m = re.fullmatch(r"/d/([0-9a-z]+)/(simpan|setuju|tolak|ulang|foto|unggah|album|lepas|gambar)", jalur)
            if jalur == "/revisi/tambah":
                kembali = "/revisi"
                return self.alihkan("/revisi", revisi.tambah(f, berkas))
            if jalur == "/revisi/aksi":
                kembali = "/revisi"
                return self.alihkan("/revisi", revisi.aksi(f.get("id", ""), f.get("a", "")))
            if jalur == "/video/tambah":
                kembali = "/video"
                n = video.tambah(daftar.get("pilih", []) + [f.get("link", "")])
                return self.alihkan("/video", f"{n} artikel masuk daftar video" if n else "Sudah ada di daftar")
            v = re.fullmatch(r"/video/(v[0-9a-f]+)/(simpan|naskah|hapus)", jalur)
            if v:
                kembali = "/video"
                video.aksi(v[1], v[2], f)
                return self.alihkan("/video", {"simpan": "Tersimpan", "naskah": "Naskah mulai dibuat", "hapus": "Dihapus"}[v[2]])
            if jalur == "/safar/isi":
                kembali = "/safar"
                ok = safar.mulai_isi(f.get("jumlah", "15") if f.get("jumlah", "15").isdigit() else 15)
                return self.alihkan("/safar", "Claude mulai menyusun ide; halaman menyegar sendiri" if ok else "Masih berjalan")
            if jalur == "/safar/umrah":
                kembali = "/safar"
                return self.alihkan("/safar", "Claude mengisi 6 putaran ide umrah (±120 ide); halaman menyegar sendiri" if safar.mulai_umrah() else "Masih berjalan")
            if jalur == "/safar/pustaka":
                kembali = "/safar"
                return self.alihkan("/safar", "Claude mencari pustaka dan memeriksa tiap tautan; halaman menyegar sendiri" if safar.mulai_pustaka() else "Masih berjalan")
            if jalur == "/safar/viral":
                kembali = "/safar"
                return self.alihkan("/safar", "Claude menilai potensi viral; halaman menyegar sendiri" if safar.mulai_viral() else "Masih berjalan")
            if jalur == "/safar/tambah":
                kembali = "/safar"
                return self.alihkan("/safar", f"{safar.tambah_referensi(f.get('url', ''))} tautan ditambahkan")
            if jalur == "/safar/ide":
                kembali = "/safar"
                safar.aksi_ide(f.get("id", ""), f.get("aksi", ""))
                return self.alihkan("/safar", "Tersimpan")
            if jalur == "/travel/perbarui":
                kembali = "/travel"
                travel.mulai_perbarui()
                return self.alihkan("/travel", "Mengambil postingan terbaru; halaman menyegar sendiri")
            if jalur == "/travel/akun":
                kembali = "/travel"
                nama = travel.aksi_akun(f)
                return self.alihkan("/travel", f"@{nama} " + ("tidak dipantau lagi" if f.get("hapus") == "1" else "dipantau; tekan Perbarui"))
            t = re.fullmatch(r"/travel/([A-Za-z0-9_\-]{5,20})/(bahan|lewat|baru|catat)", jalur)
            if t:
                kembali = "/travel"
                travel.aksi(t[1], t[2], f)
                return self.alihkan("/travel", "Tersimpan")
            if jalur == "/kutipan/artikel":
                kembali = "/kutipan"
                # belum_dicek=1: draf untuk diperiksa Juragan; tetap ditandai dan tidak ikut "Setuju semua"
                artikel_kutipan(daftar.get("pilih", []), f.get("belum_dicek") != "1")
                return self.alihkan("/draf", "Artikel dari kutipan mulai ditulis")
            if jalur == "/kutipan/impor":
                kembali = "/kutipan"
                return self.alihkan(kembali, kutipan.impor_repo())
            k = re.fullmatch(r"/kutipan/([A-Za-z0-9_\-]{1,80})/(simpan|cek|dipakai|hapus|layak|lewat|baru)", jalur)
            if k:
                kembali = f"/kutipan/{k[1]}" if k[2] == "simpan" else "/kutipan"
                kutipan.aksi(k[1], k[2], f)
                balik = f.get("balik", "")  # kembali ke filter dan halaman yang sama (hanya karakter query yang aman)
                ke = "/kutipan" + ("?" + balik if balik and re.fullmatch(r"[A-Za-z0-9=&%+._\-]{1,300}", balik) and k[2] != "simpan" else "")
                return self.alihkan(ke, "" if k[2] in ("layak", "lewat", "baru") else "Dihapus" if k[2] == "hapus" else "Tersimpan")
            if jalur == "/riset/kumpulkan":
                with konfig.kunci_data:
                    if not status_riset["jalan"]:
                        status_riset.update(jalan=True, pesan="Mulai")
                        threading.Thread(target=jalankan_riset, daemon=True).start()
                album.segarkan_latar(paksa=True)
                return self.alihkan("/riset")
            if jalur == "/riset/album":
                album.segarkan_latar(paksa=True)
                return self.alihkan("/riset", "Album sedang dibaca ulang; buka lagi dalam ±1 menit")
            if jalur == "/bank/aksi":
                kembali = "/bank"
                bank.ubah(f.get("id", ""), f.get("aksi", ""))
                return self.alihkan("/bank", "Tersimpan")
            if jalur == "/riset/manual":
                riset.tambah_manual(f.get("url", ""), f.get("kategori", ""))
                return self.alihkan("/riset", "Sumber ditambahkan; centang sendiri bila mau ditulis")
            if jalur in ("/riset/satu/tulis", "/riset/satu/buang"):
                kid = f.get("satu", "")
                if jalur.endswith("/tulis"):
                    n = mulai_tulis([kid], "langsung")
                    return self.alihkan("/draf" if n else "/riset", "Artikel mulai ditulis" if n else "Topik ini sudah diproses")
                k = {x["id"]: x for x in konfig.muat("riset.json", {"kandidat": []})["kandidat"]}.get(kid)
                if not k or konfig.draf(kid):
                    return self.alihkan("/riset", "Topik ini sudah diproses")
                konfig.ubah_draf(kid, kategori=k["kategori"], sumber_url=k["url"], sumber_nama=k["nama"],
                                 judul_sumber=k["judul"], waktu_sumber=k["waktu"], status="ditolak", catatan="")
                return self.alihkan("/riset", "Topik dibuang")
            if jalur == "/riset/tulis":
                n = mulai_tulis(daftar.get("pilih", []), "langsung" if f.get("mode") == "langsung" else "antrean")
                return self.alihkan("/draf", f"{n} artikel mulai ditulis" if n else "Tidak ada yang dicentang")
            if jalur == "/ranking/satu/tayang":
                return self.alihkan("/ranking", tayangkan_ranking([f.get("satu", "")]))
            if jalur == "/ranking/tayang":
                kembali = "/ranking"
                return self.alihkan("/ranking", tayangkan_ranking(daftar.get("pilih", [])))
            if jalur == "/draf/cek":
                kembali = "/draf"
                n = tulis.cek_antrean()
                return self.alihkan("/draf", f"{n} antrean selesai diambil" if n else "Belum ada antrean yang selesai")
            if jalur == "/redaksi/setuju-semua":
                kembali = "/redaksi"
                return self.alihkan("/redaksi", setujui_semua(daftar.get("id", [])))
            if jalur == "/kegiatan":
                kembali = "/kegiatan"
                did = buat_kegiatan(f, berkas)
                return self.alihkan("/draf" if f.get("mode") == "ai" else f"/d/{did}", "Draf Kegiatan dibuat")
            if jalur == "/pengaturan":
                kembali = "/pengaturan"
                diubah = konfig.tulis_env(f)
                return self.alihkan(kembali, "Tersimpan: " + ", ".join(diubah) if diubah else "Tidak ada yang diubah")
            if m:
                did, aksi = m.groups()
                kembali = f"/d/{did}"
                d = konfig.draf(did)
                if not d:
                    raise ValueError("Draf tidak ditemukan")
                if aksi == "simpan":
                    simpan_edit(did, f)
                    return self.alihkan(kembali, "Tersimpan")
                if aksi == "setuju":
                    if "isi" in f:  # dari halaman draf; tombol di daftar Redaksi tidak membawa isian
                        simpan_edit(did, f)  # yang dikirim = yang sedang terlihat di formulir
                    setujui(did)
                    return self.alihkan("/redaksi", "Disetujui; sedang dijadwalkan ke WordPress")
                if aksi == "tolak":
                    if not konfig.klaim_status(did, ("draf", "gagal", "ditolak_ai"), "ditolak"):
                        raise ValueError("Draf ini sudah diproses")
                    return self.alihkan("/redaksi" if "paragraf" in d else "/draf", "Ditolak")
                if aksi == "ulang":
                    kembali = "/draf"
                    mulai_tulis([did], "langsung")
                    return self.alihkan("/draf", "Ditulis ulang")
                if d.get("status") != "draf":
                    raise ValueError("Draf ini tidak bisa diubah lagi")
                if aksi == "gambar":
                    minta_gambar(did, d)
                    return self.alihkan(kembali, "Gambar mulai dibuat")
                if aksi in ("album", "lepas"):
                    return self.alihkan(kembali, ubah_foto_album(did, d, aksi, f))
                if aksi == "foto":
                    kunci = f.get("k", "")
                else:
                    if not f.get("hak") or not berkas.get("foto"):
                        raise ValueError("Pilih foto dan centang pernyataan hak pakai")
                    kunci = foto.unggah(berkas["foto"], f.get("keterangan") or d["judul"],
                                        asli=d["kategori"] == "Kegiatan")
                if not foto.berkas(kunci):
                    raise ValueError("Foto tidak dikenal")
                konfig.ubah_draf(did, foto=kunci, foto_saran=False,
                                 sisipan=[k for k in d.get("sisipan") or [] if k != kunci])
                return self.alihkan(kembali, "Foto dipasang")
            return self.balas(404, "Tidak ada", "text/plain; charset=utf-8")
        except (ValueError, tulis.BatasBiaya, RuntimeError) as e:
            self.alihkan(kembali, konfig.samarkan(e))
        except Exception as e:
            print("POST:", type(e).__name__, konfig.samarkan(e), flush=True)
            self.alihkan(kembali, f"Terjadi kesalahan ({type(e).__name__})")


def ip_tailscale():
    try:
        ip = subprocess.run(["tailscale", "ip", "-4"], capture_output=True, text=True, timeout=10).stdout.split()[0]
    except Exception:
        return None, []
    nama = []
    try:
        s = json.loads(subprocess.run(["tailscale", "status", "--json"], capture_output=True, text=True, timeout=10).stdout)
        dns = s["Self"]["DNSName"].rstrip(".").lower()
        nama = [dns, dns.split(".")[0]]
    except Exception:
        pass
    return ip, nama


def siapkan_server(port=PORT, tailscale=True):
    ip, nama = ip_tailscale() if tailscale else (None, [])
    HOST_LOKAL.update({f"127.0.0.1:{port}", f"localhost:{port}"})
    HOST_SAH.update(HOST_LOKAL | ({f"{x}:{port}" for x in [ip, *nama]} if ip else set()))
    server = [ThreadingHTTPServer(("127.0.0.1", port), Penangan)]
    if ip:
        server.append(ThreadingHTTPServer((ip, port), Penangan))
    return server, ip, nama


def main():
    os.umask(0o077)
    kunci = open(konfig.jalur("server.lock"), "a")  # jangan kosongkan sebelum kunci didapat
    try:
        fcntl.flock(kunci, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("Server sudah berjalan.")
    server, ip, nama = siapkan_server()
    pulihkan()
    for f in (pekerja_tulis, pekerja_kirim, pekerja_gambar, pemantau_antrean, pekerja_ranking):
        threading.Thread(target=f, daemon=True).start()
    for s in server:
        threading.Thread(target=s.serve_forever, daemon=True).start()
    print(f"Ruang Redaksi: http://127.0.0.1:{PORT}" + (f"  dan  http://{ip}:{PORT}" if ip else "  (Tailscale tidak aktif)")
          + (f"  ({nama[0]}:{PORT})" if nama else ""), flush=True)
    kunci.truncate(0)
    kunci.write(str(os.getpid()))
    kunci.flush()
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
