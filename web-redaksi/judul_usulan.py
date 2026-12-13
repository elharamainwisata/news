"""Judul usulan untuk kandidat Riset (Juragan 13 Des 2026: 'kamu sudah buatkan judulnya').

SATU panggilan Claude langganan (News ringan) untuk semua kandidat yang belum punya judul usulan; hanya judul dan awal teks
sumber dikirim, jadi token kecil. Hasil disimpan di riset.json -> kandidat[*].judul_usulan dan ditampilkan di kartu Riset.
"""
import json
import os
import sys

import konfig
import penulis_news

ATURAN = (
    "Kamu redaktur judul Elharamain News (berita umrah dan haji). Untuk tiap kandidat buat SATU judul usulan bahasa Indonesia:\n"
    "- 35-60 karakter, ringkas, kata kunci utama di depan, TANPA titik dua, tanpa clickbait, tanpa tanda seru.\n"
    "- Jangan menyalin judul sumber; susun ulang dengan kata sendiri, tetap akurat pada fakta bahan.\n"
    "- Jangan menyebut nama travel, biro, PPIU/PIHK, atau perusahaan penyelenggara tertentu; nama lembaga resmi pemerintah boleh.\n"
    "- Jangan menambah fakta yang tidak ada di bahan (angka, tanggal, nama).\n"
    "- Untuk kandidat 'Tips', judul berbentuk tips/panduan yang jelas manfaatnya bagi jemaah.\n"
    "Balas HANYA JSON sesuai skema; id harus sama persis dengan masukan."
)
SKEMA = {"type": "object", "additionalProperties": False, "required": ["judul"],
         "properties": {"judul": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                                             "required": ["id", "usulan"],
                                                             "properties": {"id": {"type": "string"}, "usulan": {"type": "string"}}}}}}


def _awal(kid):
    try:
        with open(konfig.jalur("teks", kid + ".txt"), encoding="utf-8") as fh:
            return " ".join(fh.read().split())[:350]
    except OSError:
        return ""


def isi(maks=40):
    r = konfig.muat("riset.json", {})
    perlu = [k for k in r.get("kandidat", []) if not k.get("judul_usulan")][:maks]
    if not perlu:
        return 0
    masukan = [{"id": k["id"], "kategori": k["kategori"], "judul_sumber": k["judul"], "awal_teks": _awal(k["id"])} for k in perlu]
    klien = penulis_news.Klien()
    jawab = klien.messages.create(
        system=[{"type": "text", "text": ATURAN}],
        messages=[{"role": "user", "content": json.dumps(masukan, ensure_ascii=False)}],
        output_config={"format": {"type": "json_schema", "schema": SKEMA}}, max_tokens=4000, effort_cli="low")
    hasil = {x["id"]: x["usulan"].strip() for x in json.loads(jawab.content[0].text)["judul"]}
    with konfig.kunci_data:
        r = konfig.muat("riset.json", {})
        n = 0
        for k in r.get("kandidat", []):
            u = hasil.get(k["id"])
            if u and ":" not in u and 20 <= len(u) <= 90:
                k["judul_usulan"] = u
                n += 1
        konfig.simpan("riset.json", r)
    return n


ATURAN_ALBUM = (
    "Kamu redaktur judul Elharamain News untuk artikel KEGIATAN jemaah. Ikuti SOP Juragan (instruksi.md, 11 Des 2026) PERSIS. "
    "Untuk tiap album buat TIGA judul berbeda, masing-masing 35-60 karakter, berupa rangkaian KATA KUNCI PENJUALAN yang enak dibaca, "
    "mengalir seperti satu kalimat pendek. DILARANG: tanggal, bulan, tahun; nama lokasi (kota, masjid, tempat ziarah, hotel); kegiatan atau kata kerja "
    "(berkumpul, berfoto, berjalan, menjalani, berangkat, dan sejenisnya); gaya puitis; kata 'rombongan' atau 'group'; harga atau 'murah'; nama travel lain; "
    "kalimat tanya dan tanda seru; SEMUA tanda baca (tanpa koma, titik dua, tanda pisah, kutip, kurung). Nama paket (Platinum, Premium, 12 Hari) TIDAK perlu disebut. "
    "Kata kunci yang boleh dirangkai: Travel Umroh Terbaik, Travel Umroh Terpercaya, Travel Umroh Amanah, Terakreditasi A, Umroh Sunnah, Pelayanan Terbaik, "
    "Fasilitas Terlengkap, Paket Umroh, dan nama Elharamain Wisata (boleh, tidak wajib, satu kali, sebagian judul tanpa merek). Paling banyak DUA sampai TIGA klaim per judul. "
    "JANGAN memakai 'Ramah Lansia' karena foto belum dilihat. Contoh rasa: 'Travel Umroh Elharamain Wisata Terpercaya', "
    "'Rekomendasi Travel Umroh Terbaik dan Amanah', 'Travel Umroh Sunnah Terbaik dan Terpercaya'. Pembeda antar album cukup lewat gabungan kata kunci. "
    "Balas HANYA JSON sesuai skema.")
SKEMA_ALBUM = {"type": "object", "additionalProperties": False, "required": ["album"],
               "properties": {"album": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["id", "judul"],
                                                                   "properties": {"id": {"type": "string"},
                                                                                  "judul": {"type": "array", "items": {"type": "string"}}}}}}}
_BULAN = r"januari|februari|maret|april|mei|juni|juli|agustus|september|oktober|november|desember"


def _sah_album(j):
    import re
    return (35 <= len(j) <= 60 and not re.search(r"[,:;!?()\"'“”‘’–—-]", j) and not re.search(rf"(?i)\b({_BULAN}|rombongan|group|murah|\d{{4}})\b", j))


def isi_album(ulang=False):
    import album
    daftar = album.tersedia()
    ada = {} if ulang else konfig.muat("album-judul.json", {})
    perlu = [a for a in daftar if not isinstance(ada.get(a["id"]), list)]
    if not perlu:
        return 0
    masukan = [{"id": a["id"], "jenis": a["jenis"], "paket": a["label"]} for a in perlu]
    jawab = penulis_news.Klien().messages.create(
        system=[{"type": "text", "text": ATURAN_ALBUM}],
        messages=[{"role": "user", "content": json.dumps(masukan, ensure_ascii=False)}],
        output_config={"format": {"type": "json_schema", "schema": SKEMA_ALBUM}}, max_tokens=2000, effort_cli="low")
    n = 0
    for x in json.loads(jawab.content[0].text)["album"]:
        sah = [j.strip() for j in x["judul"] if _sah_album(j.strip())]
        if sah:
            ada[x["id"]] = sah[:3]
            n += 1
    konfig.simpan("album-judul.json", ada)
    return n


if __name__ == "__main__":
    print("judul usulan dibuat:", isi(), "| album:", isi_album())
