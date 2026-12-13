# Brief subagen Ronde A, Kamis 12 Nov 2026 (dibuat agen News 05:15 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 14 hari terakhir: `/home/khaeruddien/elharamain-news/ronde-a-1112/judul_14hari.txt` + post hari ini (di bawah). Topik WAJIB beda dari semua itu.
- Belum ada post 12 Nov. Kemarin (11 Nov) 27 post terbit, judulnya ada di judul_14hari.txt (paling atas). Nusuk yang SUDAH ditulis: Nusuk AI, izin Raudhah, kepadatan musalla Nabawi, waktu salat/kiblat/khutbah, zamzam Souq Nusuk. Paket Nusuk Kompetisi/Kereta/Mutawif Digital akan tayang hari ini 08:00/10:40/13:20.
- Ronde A ini dibagi ke 6 subagen; tiap subagen hanya memakai sumber yang ditugaskan di tugasnya. Daftar penugasan seluruh ronde (JANGAN ambil topik/rilis milik slot lain):
  07:00 U&H: haji.go.id pusat "Dana Asuransi SAR 14 Juta Kembali ke E-Wallet" | 09:00 U&H: pusat "Puskes Haji Matangkan Klinik Asrama Haji dan RS Rujukan" | 13:00 U&H: dki "Rakor Pelunasan Jemaah Haji" | 07:40 Berita: pusat "Kemenhaj Gandeng Kemendes PDT Literasi Haji-Umrah" (juga versi sulsel, rilis sama) | 10:20 Berita: pusat "Embarkasi Lombok Raih Kepuasan Tertinggi" | 13:40 Berita: rilis BPKH terbaru (cadangan: kalsel Tabalong BPJS JKN) | 08:20 Fiqih | 12:20 Tanya Jawab: pusat "Kawal Penerapan KMHU Terbaru" (+ kaltim "Puskes Haji Dorong Pemeriksaan Istitaah Lebih Ketat") | 09:40 Sejarah Islam | 11:00 Kegiatan | 11:40 MEDIA ARAB | 14:20 Dunia islam.
- Rilis haji.go.id mentah: pusat.json & prov_*.json di folder ini (field data.news[].content berisi teks lengkap; detail via API /api/news/<slug>).

## Lingkungan
- Python gambar: `python3 -m venv /tmp/v && /tmp/v/bin/pip install -q pillow` (bila /tmp/v belum ada), lalu `/tmp/v/bin/python`.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1112/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-12T07:00:00",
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
