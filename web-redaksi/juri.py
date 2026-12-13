"""Juri gambar: Claude (API) MELIHAT gambar dan menilai kecocokannya dengan artikel.
Juragan 13 Des 2026: "ada API Claude, pakai untuk bantu gambar". Claude tidak membuat gambar; di sini ia
dipakai sebagai mata: (1) memilih foto paling cocok dari beberapa kandidat, (2) mengaudit gambar draf.
Biaya masuk biaya.jsonl lewat tulis.catat. Gagal/tidak ada kunci = kembali ke pilihan otomatis biasa (tidak mengganggu alur)."""
import base64
import io
import json
import os
import re

from PIL import Image

import foto
import konfig
import tulis

MODEL = "claude-sonnet-5-5"
SISI = 640  # px sisi terpanjang yang dikirim (hemat token)

ATURAN = """Kamu juri gambar Elharamain News (umrah dan haji). Nilai tiap gambar untuk satu artikel.
Aturan: (1) gambar harus MENUNJUKKAN objek utama judul secara literal (kursi roda -> kursi roda; tahallul -> alat cukur/gunting atau pemotongan rambut;
dokumen -> paspor/berkas); (2) tempat benar (Masjidil Haram bukan Nabawi; haji bukan umrah); artikel haji yang BUKAN tentang Elharamain
cukup foto Makkah/Madinah yang wajar; (3) cacat berat: watermark, logo/nama travel atau merek, tulisan aneh/salah eja, wajah orang jelas
dikenali pada topik sensitif (haid, kematian, penipuan), tangan/wajah rusak khas gambar AI, foto rombongan berpose untuk berita non-kegiatan,
foto jadul/kualitas buruk; (4) foto stok generik yang tidak berkaitan dengan judul = skor rendah, KECUALI aturan Juragan ini: artikel HAJI yang tidak menyebut Elharamain (regulasi, Kemenhaj, PIHK, kuota, konsultasi, pelunasan) cukup foto Makkah/Madinah yang bersih dan wajar = skor 8; foto Armuzna (Arafah/Mina) hanya untuk artikel haji Elharamain atau topik Armuzna; foto rombongan/asli Elharamain hanya untuk artikel Kegiatan atau yang menyangkut Elharamain.
Untuk artikel MANASIK, foto kegiatan manasik Elharamain Wisata sendiri (peserta menyimak materi, replika Ka'bah) SAH dan diinginkan (aturan Juragan). Kredit kecil 'Foto: SPA' di pojok kanan bawah SAH (aturan kredit), BUKAN watermark; abaikan dalam penilaian cacat. Skor 0-10: 9-10 sangat cocok, 7-8 cocok, 4-6 meragukan, 0-3 salah. Jawab HANYA JSON valid."""


def siap():
    return os.environ.get("RR_JURI", "1") != "0" and bool(konfig.baca_env().get("ANTHROPIC_API_KEY"))


def _b64(kunci):
    j = foto.berkas(kunci)
    g = Image.open(j)
    g.draft("RGB", (SISI * 2, SISI * 2))
    g = g.convert("RGB")
    g.thumbnail((SISI, SISI))
    b = io.BytesIO()
    g.save(b, "JPEG", quality=72)
    return base64.standard_b64encode(b.getvalue()).decode()


def _klien():
    import anthropic
    kunci = konfig.baca_env().get("ANTHROPIC_API_KEY")
    for v in ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "ANTHROPIC_PROFILE", "ANTHROPIC_CUSTOM_HEADERS"):
        os.environ.pop(v, None)
    return anthropic.Anthropic(api_key=kunci, base_url="https://api.anthropic.com")


def _json(teks):
    m = re.search(r"\{.*\}|\[.*\]", teks, re.S)
    return json.loads(m.group(0))


def nilai(d, kunci_gambar, did=None):
    """Nilai daftar gambar untuk artikel d. Kembalian: list dict {kunci, skor, cacat, catatan, terbaik} sesuai urutan masukan."""
    isi = [{"type": "text", "text": (
        f"ARTIKEL\nKategori: {d.get('kategori')}\nJudul: {d.get('judul')}\nRingkasan: {(d.get('excerpt') or '')[:300]}\n\n"
        f"Ada {len(kunci_gambar)} gambar bernomor 1..{len(kunci_gambar)}. Balas JSON: "
        '{"hasil":[{"no":1,"skor":0,"cacat":["..."],"catatan":"satu kalimat apa yang tampak dan mengapa cocok/tidak"}],"terbaik":1}'
        " (terbaik = nomor gambar paling cocok, 0 bila semuanya salah).")}]
    for n, k in enumerate(kunci_gambar, 1):
        isi.append({"type": "text", "text": f"Gambar {n}:"})
        isi.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": _b64(k)}})
    pesan = _klien().messages.create(model=MODEL, max_tokens=1500, system=ATURAN,
                                     messages=[{"role": "user", "content": isi}])
    tulis.catat(did or d.get("id") or "juri", pesan, False, pesan.id)
    j = _json("".join(b.text for b in pesan.content if getattr(b, "text", None)))
    hasil = {h["no"]: h for h in j.get("hasil", [])}
    return [{"kunci": k, "skor": float(hasil.get(n, {}).get("skor", 0)), "cacat": hasil.get(n, {}).get("cacat") or [],
             "catatan": hasil.get(n, {}).get("catatan", ""), "terbaik": j.get("terbaik") == n}
            for n, k in enumerate(kunci_gambar, 1)]


def pilih(d, kandidat, ambang=6.0):
    """Pilih kandidat paling cocok secara VISUAL. None bila tak ada yang >= ambang; kandidat[0] bila juri tak bisa dipakai."""
    kandidat = list(kandidat)[:6]
    if not kandidat:
        return None
    if len(kandidat) == 1 or not siap():
        return kandidat[0]
    try:
        h = nilai(d, kandidat)
    except Exception:
        return kandidat[0]
    ok = [x for x in h if x["skor"] >= ambang and not any(re.search(r"watermark|logo|merek|wajah", c, re.I) for c in x["cacat"])]
    return max(ok, key=lambda x: (x["skor"], x["terbaik"]))["kunci"] if ok else None


def audit(d):
    """Nilai gambar utama + sisipan draf d terhadap artikelnya. Kembalian list hasil nilai()."""
    kunci = [k for k in [d.get("foto")] + list(d.get("sisipan") or []) if k and foto.berkas(k)]
    return nilai(d, kunci, d.get("id")) if kunci else []
