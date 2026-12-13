"""Gambar infografis lewat API Gemini (khusus gambar; tulisan artikel tetap Claude).
Supaya sedikit salah: (1) teks gambar disusun dulu dari artikel, pendek; (2) angka yang tidak ada
di artikel dibuang; (3) gambar dibaca ulang dan dibandingkan; salah eja = dibuat ulang sekali."""
import base64
import collections
import json
import os
import re

import requests

import foto
import konfig
import tulis

URL = os.environ.get("RR_GEMINI_URL") or "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL_GAMBAR = "gemini-3-pro-image"
MODEL_TEKS = "gemini-3.5-flash-lite"
USD_GAMBAR = 0.134  # per gambar 2K
USD_TEKS = 0.002    # perkiraan per panggilan teks
PERCOBAAN = 2


def siap():
    return bool(konfig.baca_env().get("GEMINI_API_KEY"))


def _panggil(model, masukan, usd, did, **lain):
    kunci = konfig.baca_env().get("GEMINI_API_KEY")
    if not kunci:
        raise RuntimeError("Kunci API Gemini belum diisi di Pengaturan")
    try:
        r = requests.post(URL, timeout=240, json={"model": model, "input": masukan, **lain},
                          headers={"x-goog-api-key": kunci, "Api-Revision": "2026-05-20"})
    except requests.RequestException as e:
        raise RuntimeError(f"Gemini tidak terhubung ({type(e).__name__})")
    if r.status_code != 200:
        try:
            g = r.json()
            pesan = (g[0] if isinstance(g, list) else g)["error"]["message"]
        except Exception:
            pesan = r.text
        raise RuntimeError(konfig.samarkan(f"Gemini menolak ({r.status_code}): {pesan[:200]}"))
    with konfig.kunci_data, open(konfig.jalur("biaya.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"waktu": konfig.kini().isoformat(timespec="seconds"), "draf": did,
                             "model": model, "usd": usd}) + "\n")
    return r.json()


def _blok(jawab, jenis):
    """Semua blok berjenis `jenis` pada keluaran model (bukan gema masukan)."""
    langkah = [s for s in jawab.get("steps", []) if s.get("type") == "model_output"]
    return [b for s in langkah for b in s.get("content", []) if b.get("type") == jenis]


def _teks(jawab):
    return "".join(b.get("text", "") for b in _blok(jawab, "text")).strip()


def kata(teks):
    return re.findall(r"[0-9a-zà-ÿ]+", teks.lower())


def angka(teks):
    return set(re.findall(r"\d+(?:[.,]\d+)*", teks))


def susun_teks(d):
    """{judul, poin[]} yang akan ditulis di gambar; hanya dari isi artikel."""
    artikel = "\n".join([d["judul"], d.get("excerpt", "")] + [re.sub(r"<[^>]+>", "", p)
                        for p in d["paragraf"] if p != tulis.CTA])
    minta = ("Susun teks infografis berbahasa Indonesia dari artikel di bawah. Balas JSON saja: "
             '{"judul": "maksimal 8 kata", "poin": ["maksimal 8 kata", ...]}. 3 sampai 4 poin. '
             "Hanya fakta yang tertulis di artikel; angka, nama, dan istilah disalin persis. "
             "Tanpa ajakan, tanpa nomor telepon, tanpa nama biro perjalanan.\n\n<artikel>\n"
             + artikel[:12000] + "\n</artikel>")
    mentah = _teks(_panggil(MODEL_TEKS, [{"type": "text", "text": minta}], USD_TEKS, d["id"]))
    try:
        h = json.loads(mentah[mentah.index("{"):mentah.rindex("}") + 1])
        judul = str(h["judul"]).strip()
        poin = [str(p).strip() for p in h["poin"] if str(p).strip()]
    except (ValueError, KeyError, TypeError):
        raise RuntimeError("Gemini tidak memberi teks infografis yang bisa dibaca; coba lagi")
    ada = angka(artikel)
    poin = [p for p in poin if angka(p) <= ada][:4]
    if not judul or not angka(judul) <= ada or len(poin) < 2:
        raise RuntimeError("Teks infografis memuat angka di luar artikel; coba lagi")
    return {"judul": judul, "poin": poin}


def perintah(isi):
    baris = "\n".join(f'Kartu {i}: "{p}"' for i, p in enumerate(isi["poin"], 1))
    return ("Buat infografis mendatar untuk portal berita haji dan umrah. Gaya ilustrasi vektor datar yang ramah, "
            "banner judul di atas, di bawahnya kartu bernomor. Warna utama biru navy #0B2D54 dengan biru muda dan "
            "hijau toska; emas hanya aksen kecil. Huruf besar, jelas, dan mudah dibaca.\n"
            "Tulis HANYA teks berikut, ejaan persis, masing-masing sekali. Dilarang menambah teks lain, "
            "angka lain (selain nomor kartu), logo, lambang negara, tanda air, atau tulisan Arab.\n"
            f'Judul: "{isi["judul"]}"\n{baris}\n'
            "Dilarang menggambar tokoh nyata, nabi, atau adegan yang menyerupai foto dokumentasi. "
            "Bila Ka'bah digambar: kubus hitam dengan satu pita emas.")


def periksa(data, mime, isi, did):
    """Daftar salah tulis pada gambar: kata yang hilang atau tambahan."""
    baca = _teks(_panggil(MODEL_TEKS, [
        {"type": "text", "text": "Salin semua tulisan pada gambar ini persis seperti tergambar, termasuk salah eja. "
                                 "Jangan membetulkan apa pun. Balas tulisannya saja."},
        {"type": "image", "mime_type": mime, "data": base64.b64encode(data).decode()}], USD_TEKS, did))
    minta = collections.Counter(kata(" ".join([isi["judul"], *isi["poin"]])))
    ada = collections.Counter(kata(baca))
    hilang = list(minta - ada)
    nomor = {str(i) for i in range(1, 5)} | {f"0{i}" for i in range(1, 5)} | {"kartu"}
    lebih = [k for k in ada if k not in minta and k not in nomor]
    return ([f"hilang/salah: {', '.join(hilang[:8])}"] if hilang else []) + \
           ([f"tulisan tambahan: {', '.join(lebih[:8])}"] if lebih else [])


def buat(d):
    """(kunci foto, catatan salah tulis; kosong bila lolos)."""
    tulis.cek_batas(PERCOBAAN * (USD_GAMBAR + USD_TEKS) + USD_TEKS)
    isi = susun_teks(d)
    terbaik = None
    for _ in range(PERCOBAAN):
        gambar = _blok(_panggil(MODEL_GAMBAR, [{"type": "text", "text": perintah(isi)}], USD_GAMBAR, d["id"],
                                response_format={"type": "image", "aspect_ratio": "16:9", "image_size": "2K"}),
                       "image")
        if not gambar:
            continue
        data = base64.b64decode(gambar[-1]["data"])
        try:
            salah = periksa(data, gambar[-1].get("mime_type") or "image/jpeg", isi, d["id"])
        except RuntimeError:
            salah = ["tulisan belum diperiksa otomatis"]
        if terbaik is None or len(salah) < len(terbaik[1]):
            terbaik = (data, salah)
        if not salah:
            break
    if not terbaik:
        raise RuntimeError("Gemini tidak mengembalikan gambar; coba lagi")
    kunci = foto.unggah(terbaik[0], f"Infografis Gemini: {isi['judul']}", asli=False, ai=d["id"])
    return kunci, "; ".join(terbaik[1])
