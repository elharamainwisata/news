"""Kirim draf yang SUDAH disetujui ke WordPress sebagai post terjadwal (future). Memakai backup/wp.py."""
import datetime as dt
import html
import os
import re
import sys
import tempfile

import foto
import konfig
import tulis

sys.path.insert(0, os.path.join(konfig.REPO, "backup"))
import wp  # noqa: E402

TAG_ELHARAMAIN = 34


def slot_hari(tanggal):
    awal = dt.datetime.combine(tanggal, dt.time(7, 0))
    return [awal + dt.timedelta(minutes=40 * i) for i in range(25)]  # 07:00 - 23:00


def slot_kosong(tanggal, terpakai):
    """Slot pertama yang tidak berdekatan (< 20 menit) dengan post lain."""
    for s in slot_hari(tanggal):
        if all(abs((s - t).total_seconds()) >= 1200 for t in terpakai):
            return s
    return None


def ranking_berlaku(p, hari):
    """Ranking sore tetap bisa dipakai sampai keesokan harinya."""
    return p.get("tanggal") in (hari.isoformat(), (hari - dt.timedelta(days=1)).isoformat())


def slot_hari_ini(did, sekarang):
    """Disetujui sebelum pukul 17.00 tayang hari itu juga; selain itu None (dijadwalkan besok pagi)."""
    hari = sekarang.date()
    if sekarang.hour >= int(os.environ.get("RR_JAM_BESOK", "17")):
        return None
    paling_awal = sekarang.replace(tzinfo=None) + dt.timedelta(minutes=10)
    terpakai = [dt.datetime.fromisoformat(x["date"]) for x in post_hari(hari)]
    return next((s for s in slot_hari(hari) if s >= paling_awal
                 and all(abs((s - t).total_seconds()) >= 1200 for t in terpakai)), None)


def siap():
    env = konfig.baca_env()
    return bool(env.get("WP_NEWS_USER") and env.get("WP_NEWS_PASS"))


def _panggil(operasi, params):
    env = konfig.baca_env()
    wp.AUTH = (env.get("WP_NEWS_USER"), env.get("WP_NEWS_PASS"))
    try:
        return wp.OPS[operasi](params)
    except SystemExit as e:  # wp.py keluar saat HTTP error
        raise RuntimeError(konfig.samarkan(e)[:300])


def _judul(s):
    return re.sub(r"\W+", " ", html.unescape(s or "")).strip().lower()


def post_hari(tanggal):
    """Semua post (terbit/terjadwal) pada tanggal itu."""
    r = _panggil("posts.list", {"status": "publish,future", "per_page": 100, "orderby": "date", "order": "asc",
                                "after": f"{tanggal - dt.timedelta(days=1)}T23:00:00",
                                "before": f"{tanggal + dt.timedelta(days=1)}T01:00:00",
                                "include_fields": ["id", "date", "title", "status", "link"]})
    return r["data"]


def post_berjudul(judul):
    """Cari post lama berjudul sama agar tidak terkirim dua kali."""
    r = _panggil("posts.list", {"search": judul, "status": "publish,future,draft,pending", "per_page": 20,
                                "include_fields": ["id", "date", "title", "status", "link"]})
    return next((p for p in r["data"] if _judul(p["title"]) == _judul(judul)), None)


def id_tag(nama):
    hasil = [TAG_ELHARAMAIN]
    for n in nama:
        ada = _panggil("tags.list", {"search": n, "per_page": 100})["data"]
        t = next((x for x in ada if html.unescape(x["name"]).lower() == n.lower()), None)
        if not t:
            try:
                t = _panggil("tags.create", {"name": n})["data"]
            except RuntimeError as e:  # tag sudah ada dengan ejaan lain; tag tidak boleh menggagalkan kirim
                m = re.search(r"term_id\D+(\d+)", str(e))
                if not m:
                    continue
                t = {"id": int(m[1])}
        if t["id"] not in hasil:
            hasil.append(t["id"])
    return hasil


def unggah_sisipan(did, d):
    """Foto sisipan -> media WordPress. Yang sudah terunggah dipakai lagi saat Setuju diulang."""
    sudah = dict(d.get("media_sisipan") or {})
    hasil = []
    for i, kunci in enumerate(k for k in d.get("sisipan") or [] if k != d["foto"]):
        if kunci not in sudah:
            ai = foto.buatan_ai(kunci)
            dok = foto.dokumentasi(kunci)
            alt = (f"Infografis: {d['judul']}" if ai else
                   f"Jemaah Elharamain Wisata, {d.get('judul_sumber') or d['judul']}" if dok else d["judul"])
            with tempfile.TemporaryDirectory() as tmp:
                berkas = os.path.join(tmp, f"kegiatan-{did}-{kunci[-20:-4]}.jpg")
                with open(berkas, "wb") as fh:
                    fh.write(foto.siapkan(kunci))
                m = _panggil("media.create", {"file": berkas, "title": f"{alt} {i + 1}", "alt_text": alt,
                                              "caption": "" if ai else tulis.KETERANGAN_FOTO if dok else ""})["data"]
            sudah[kunci] = {"id": m["id"], "url": m["source_url"], "alt": alt, "ai": ai, "tanpa_ket": not dok,
                            **({"kredit": foto.kredit(kunci)} if foto.kredit(kunci) and not dok and not ai else {})}
            konfig.ubah_draf(did, media_sisipan=sudah)
        hasil.append(sudah[kunci])
    return hasil


def kirim(did, kini=None):
    """Hanya memproses draf berstatus antre_kirim (hasil tombol Setuju)."""
    if not konfig.klaim_status(did, ("antre_kirim",), "mengirim"):
        return
    d = konfig.draf(did)
    try:
        alasan = foto.alasan_tak_boleh(d)
        if alasan:
            raise RuntimeError("Tidak bisa dikirim: " + alasan)
        # Juragan 12 Des: web harus bersih, tanpa tulisan/keterangan "buatan AI" (pimpinan tidak suka)
        teks_web = " ".join([d.get("judul", ""), d.get("excerpt", "")] + [str(x) for x in d.get("paragraf") or []])
        if (re.search(r"(?i)(buatan\s+AI|dibuat\s+(dengan|oleh|menggunakan)\s+(AI|kecerdasan)|ilustrasi\s+AI|AI[- ]generated|dihasilkan\s+(oleh\s+)?AI|gambar\s+AI|foto\s+AI|chatgpt|gpt-image)", teks_web)
                and not re.search(r"\bAI\b|kecerdasan buatan", d.get("judul", ""))):
            raise RuntimeError("Tidak bisa dikirim: ada tulisan/keterangan 'buatan AI' di artikel; hapus dulu (web harus bersih)")
        import pemred  # cek final Claude API Opus sebelum jadi post (Juragan 21 Des 2026)
        d = pemred.cek_final(did)
        dicoba = d.get("kirim_dicoba")  # judul pada percobaan sebelumnya
        ada = (dicoba and post_berjudul(dicoba)) or post_berjudul(d["judul"])
        if ada:
            if not dicoba:
                raise RuntimeError(f"Sudah ada post berjudul sama di WordPress (id {ada['id']}); ubah judul atau tolak")
            konfig.ubah_draf(did, status="terkirim", post_id=ada["id"], jadwal=ada["date"], link=ada.get("link"),
                             catatan="Sudah ada di WordPress dari percobaan sebelumnya")
            return
        sekarang = kini or konfig.kini()
        slot = slot_hari_ini(did, sekarang)
        if not slot:
            besok = (sekarang + dt.timedelta(days=1)).date()
            terpakai = [dt.datetime.fromisoformat(p["date"]) for p in post_hari(besok)]
            slot = slot_kosong(besok, terpakai)
            if not slot:
                raise RuntimeError(f"Slot {besok:%d/%m} penuh (07:00-23:00); setujui lagi besok")

        media = d.get("media_id") if d.get("media_foto") == d["foto"] else None
        if not media:
            nama = re.sub(r"[^a-z0-9]+", "-", d["judul"].lower()).strip("-")[:60] or "foto"
            with tempfile.TemporaryDirectory() as tmp:
                berkas = os.path.join(tmp, nama + ".jpg")
                with open(berkas, "wb") as fh:
                    fh.write(foto.siapkan(d["foto"]))
                meta = {"file": berkas, "title": d["judul"], "alt_text": d["judul"]}
                if d["kategori"] == "Kegiatan":
                    meta["caption"] = tulis.KETERANGAN_FOTO
                media = _panggil("media.create", meta)["data"]["id"]
            konfig.ubah_draf(did, media_id=media, media_foto=d["foto"])
        sisipan = unggah_sisipan(did, d)
        tags = id_tag(d.get("tag", []))
        konfig.ubah_draf(did, kirim_dicoba=d["judul"])
        p = _panggil("posts.create", {
            "title": d["judul"], "content": tulis.blok(d["paragraf"], sisipan), "excerpt": d.get("excerpt", ""),
            "status": "future", "date": slot.strftime("%Y-%m-%dT%H:%M:%S"),
            "categories": [konfig.KATEGORI[d["kategori"]][0]], "tags": tags, "featured_media": media})["data"]
        konfig.ubah_draf(did, status="terkirim", post_id=p["id"], jadwal=p["date"], link=p.get("link"), catatan="")
    except Exception as e:
        konfig.ubah_draf(did, status="draf", catatan="Gagal kirim: " + konfig.samarkan(e)[:300])
