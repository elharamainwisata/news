# Brief subagen Ronde B, Rabu 11 Nov 2026 (dibuat agen News 11:10 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 14 hari terakhir: `/home/khaeruddien/elharamain-news/ronde-b-1111/judul_14hari.txt` + post hari ini (di bawah). Topik WAJIB beda dari semua itu.
- Post hari ini (Ronde A, 11 Nov): 17526 Manasik Haji 1448 H wajib praktik langsung, dam via VA | 17545 Kemenhaj Jabar verifikasi mahram & pelimpahan porsi, Disdukcapil | 17546 Obat penunda haid (fiqih) | 17527 Istithaah haji 2027 berubah, 576 calon jemaah Kepri | 17547 Masjid Jumu'ah Madinah | 17548 Wamenhaj: aduan haji-umrah setiap hari, 70% korban penipuan kelompok rentan | 17528 Kegiatan Group November 2026 Bronze (Quba, Uhud, stasiun Haramain, Ka'bah) | 17549 Lima prioritas haji 1448 H dari Menteri Saudi (visa ditutup 1 Syawal, kartu Nusuk) | 17532 Tanya Jawab pemeriksaan kesehatan setelah istitaah & lunas | 17533 Kemenhaj Jambi: tanpa data istitaah belum bisa lunas | 17550 KH Abbas Buntet pahlawan nasional | 17552 Makkah Route tahun kesembilan.
- Ronde B lain juga menulis (JANGAN menyentuh topik ini): Nusuk AI, kepadatan musalla Nabawi + Peta Nusuk, zamzam via Souq Nusuk, siaran khutbah Haramain di Nusuk, Kompetisi Nusuk, kereta Haramain via Nusuk, Mutawif Digital. Pembagian topik antar-subagen ada di tugasmu; jangan ambil rilis haji.go.id milik subagen lain.

## Lingkungan
- Python gambar: `python3 -m venv /tmp/v && /tmp/v/bin/pip install -q pillow` (bila /tmp/v belum ada), lalu `/tmp/v/bin/python`.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1111/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-11T15:00:00",
 "category": 29,
 "title": "...", "excerpt": "140-160 karakter",
 "tags": [34, ...],
 "content_file": "content.html",
 "images": {
   "1": {"file": "/abs/path/utama.jpg", "alt": "...", "caption": "Foto: Kementerian Haji dan Umrah RI | Foto: Dokumentasi Elharamain Wisata | Ilustrasi | \"\" (stok/SPA-kredit-di-gambar)", "seen": "kalimat apa yang benar-benar terlihat", "evidence": "URL/caption/subfolder sumber", "ai_prompt": ""},
   "2": {...}
 },
 "sensitive": false,
 "word_count": 0,
 "sources": ["url ..."],
 "haji_go_id": "pusat|dki|riau|...|tidak + referenceUrl",
 "notes": "catatan untuk redaktur, calon topik yang digugurkan + alasan"
}
```
`content.html` = blok Gutenberg (`<!-- wp:paragraph --><p>...</p><!-- /wp:paragraph -->`), pembuka `<strong>ELHARAMAIN NEWS</strong> –`, penutup praktis, lalu paragraf CTA miring persis dari prompt. Gambar 1 = foto utama (TIDAK ditaruh di content). Untuk gambar sisipan N≥2 taruh baris placeholder `%%IMG2%%` (sendirian di barisnya) di antara blok paragraf; induk menggantinya dengan blok wp:image.
Gambar final: JPEG q82, foto utama 16:9 lebar 1600 (min 1200), sisipan 4:5 atau 16:9. Read setiap gambar final (gerbang gambar 6 langkah) sebelum dimasukkan.

Hitung kata (tanpa tag HTML) dan pastikan 450-600 (Kegiatan 450-650). Baca ulang draf seperti redaktur Kompas: buang frasa AI terlarang, tanpa tanda pisah panjang (—), tanpa subjudul/bullet.

Laporan akhirmu ke induk: ringkas (slot, judul, path article.json, gambar + apa yang terlihat, sumber, catatan). Jangan tempel naskah lengkap di laporan.
