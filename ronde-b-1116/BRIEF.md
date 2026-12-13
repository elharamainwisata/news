# Brief subagen Ronde B, Senin 16 Nov 2026 (dibuat agen News 11:15 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 2-16 Nov: `/home/khaeruddien/elharamain-news/ronde-b-1116/judul_14hari.txt` (paling atas = terbaru; di bawah ada daftar post 16 Nov termasuk DRAFT asing). Topik WAJIB beda dari semua itu, termasuk 12 post Ronde A hari ini dan topik draft asing.
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-1116, ronde-a-1114, ronde-b-1114, ronde-a-1113, ronde-b-1113, ronde-a-1112, ronde-b-1112 (article.json field images/evidence). Post 15 Nov tanpa paket di disk: cek `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?after=2026-11-15T00:00:00&per_page=40&_fields=id,title,jetpack_featured_media_url"` dan hindari foto yang sama.
- Daftar rilis haji.go.id 2-16 Nov: `rilis.txt` (tanggal UTC | provinsi | judul | slug). Mentah: pusat.json & prov_*.json di folder ini; detail via `https://<prov>.haji.go.id/api/news/<slug>` (pusat: haji.go.id). Slug yang sudah dipakai paket lama: used_slugs.txt (tidak lengkap — cek juga judul_14hari.txt).
- Ronde ini dibagi ke 6 subagen; tiap subagen hanya memakai sumber yang ditugaskan. Penugasan seluruh ronde (JANGAN ambil rilis milik slot lain):
  15:00 U&H (29): gorontalo "Biometrik tanpa kendala, Kemenhaj Pohuwato siap Layani Jema'ah Lansia Prioritas" (15 Nov) — beda dari 16984 (biometrik Nias). Cadangan: papua "Kemenhaj Merauke..." TIDAK (milik 19:40); pakai pabar "Kemenhaj Papua Barat Dorong Seluruh Calon Jemaah Tuntaskan Pelunasan Haji 2027" hanya bila 21:00 tidak memakainya.
  19:40 U&H (29): papua "Kemenhaj Merauke Gelar Manasik Mandiri Calon Jemaah Haji 2027, Bahas Rencana Perjalanan dan Istithaah Kesehatan" (15 Nov) — beda dari 16841 (Merauke olahraga, 3 Nov).
  15:40 Berita (23): ntt "Biro Umum Kemenhaj RI Monitoring Pembangunan PLHUT Manggarai, Dorong Peningkatan Kualitas Pelayanan Jemaah" (12 Nov) — beda dari 16911 (PLHUT Tidore).
  17:40 Berita (23): sumut "Perluas Edukasi Haji, Dua Tim Kemenhaj Dairi Sambangi Majelis Taklim di Sinehu dan Parbuluan" (16 Nov) — sudut WAJIB beda dari 17316 (Dairi tiga majelis taklim, 9 Nov); bila isinya sama saja, cadangan: bengkulu "Kemenhaj Bengkulu Utara Gelar Briefing Evaluasi, Bahas Peserta Magang, Pendamping Lansia, dan DAM" (16 Nov; ambil sudut pendamping lansia/DAM bila ada substansi) atau kalsel "Kemenhaj Tabalong Berikan Penjelasan Pelunasan Haji 2027 bagi Jemaah Berhak Lunas dan Cadangan" (12 Nov) bila belum ditulis.
  21:00 Berita (23): rilis BPKH terbaru yang belum ditulis (cek judul 14 hari; bpkh.go.id sering 403 — pakai liputan media allowlist; jangan mengakali). Cadangan: pabar "Kemenhaj Papua Barat Dorong Seluruh Calon Jemaah Tuntaskan Pelunasan Haji 2027" (15 Nov; sudut beda dari 18516/18517/18520 pagi ini).
  22:20 Lifestyle Muslim (32): sudut persiapan fisik/kesehatan/keuangan jemaah, sebaiknya berangkat dari rilis haji.go.id yang belum dipakai (mis. ntt "Kemenhaj Ende Laksanakan Pemeriksaan Kesehatan Tahap I Bagi Jemaah Haji Cadangan" 12 Nov bila belum ditulis — cek 17278) — beda dari Lifestyle 14 hari (Satgas Jembrana, Banjar, dll.) dan dari 18520 pagi ini.
  16:20 NUSUK (29) dan 19:00 NUSUK (29) + 17:00 MEDIA ARAB (29/25) — satu subagen: cari kabar Nusuk BARU (setelah 14 Nov) di SPA portalapi `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en`, Arab News, haj.gov.sa; topik beda dari semua artikel Nusuk 14 hari. nusuk.sa memblokir bot sejak 13 Nov: jangan diakali. Bila tidak ada bahan baru, JANGAN mengarang; buat lebih sedikit (boleh 0) dan laporkan. MEDIA ARAB: berita Saudi 72 jam terakhir relevan jemaah, beda dari 18533 (gelang keselamatan Masjidil Haram), 18535 (Musabaqah Mauritania), 18542 (KSrelief Flores) dan Media Arab 14 hari; foto SPA (tools/spa_credit.py untuk kredit).
  18:20 Kegiatan (24): grup 13 JULI 2026 BRONZE (folder 15ZG31XCNzo-xkfrY9UzSEnyT-8rYdfQ_, di 1448 H), cadangan grup Agustus 2026 yang belum diberitakan. Klaim sudah ditulis di /home/khaeruddien/elharamain-news/kegiatan-1116/klaim.txt (perbarui baris RONDE B bila pindah grup). Pagi ini 18519 "Group Juli 2026 Platinum-Silver ... Quba dan Uhud hingga Depan Ka’bah" — judul & tema harus beda. Jangan grup 5 Nov 12 Hari (ada draft asing).
  20:20 Hikmah (28) dan 21:40 Wisata Halal (31) — satu subagen: evergreen, beda dari Hikmah/Wisata Halal 14 hari (18474 renungan waktu, 18383 Sultan Suriansyah, dll.).
- Slot NUSUK hanya 16:20 dan 19:00 (slot tengah 16:00/18:40/21:20 boleh diisi bila bahan Nusuk benar-benar ada, opsional).

## Lingkungan
- Python gambar: `/tmp/v/bin/python` (Pillow sudah tersedia; JANGAN buat ulang venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1116/<SLOT>/` (SLOT mis. `1540`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-16T15:00:00",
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

- Link keluar MAKSIMAL 1 per artikel (hanya sumber utama); sumber lain disebut nama tanpa link. Link internal, CTA WA, elharamainwisata.com tidak dihitung.
- Kegiatan: baca/isi `/home/khaeruddien/elharamain-news/kegiatan-1116/klaim.txt`. Grup yang SUDAH diberitakan di lokasi: 1448 H 19 Jul Platinum, 26 Jul Prem, 12 Jul Silver, 20 Jul Bronze, 16 Jul 12H, 5 Agt Bronze, 6 Nov Bronze, 8 Nov Plat-Sil, 9 Nov Bronze (+ semua judul Kegiatan di judul_14hari.txt dan arsip lama: cek posts?categories=24). Cadangan bebas per 14 Nov: 26 JULI 2026 PLAT-SIL (1CBLLUh4PwkfLU4YqHImzO77SfsRu5lc2), 13 JULI 2026 BRONZE (15ZG31XCNzo-xkfrY9UzSEnyT-8rYdfQ_), grup Agustus (12 Agt 12H, 17 Agt, 20 Agt Silver, 24 Agt Silver, 9 Agt Silver), grup November 2026 lain yang belum ditulis.
