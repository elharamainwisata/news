# Brief subagen Ronde B, Kamis 19 Nov 2026 (dibuat agen News 11:15 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 5-19 Nov: `/home/khaeruddien/elharamain-news/ronde-b-1119/judul_14hari.txt` (urut terbaru dulu, format: id tanggal c[kategori] judul; 5 baris teratas = post future Ronde A hari ini 11:40-14:20). Topik WAJIB beda dari semua itu, termasuk 12 post Ronde A hari ini (18910-18921: DKI verifikasi jemaah batal tunda 2021-2024, DKI-Dinkes layanan kesehatan haji 2027 & pelatihan petugas, fiqih bermakmum dari hotel, tarif periksa kesehatan Puskesmas Bekasi Rp35.000, Hijir Ismail, Bali titik kumpul umrah Ngurah Rai, Group Juni 2026 Platinum, As-Sudais asisten AI, TJ gabung porsi haji ibu, Riau panggil PPIU tanpa izin, bumbu Gorontalo menu siap saji, Hari Seni Islam kaligrafi Nabawi).
- Topik pemeriksaan kesehatan/istithaah dan pelunasan sudah SANGAT sering 14 hari terakhir: bila artikelmu menyentuhnya, sudutnya harus jelas baru (angka/kebijakan baru), jangan pengulangan.
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-1119, ronde-b-1118, ronde-a-1118, ronde-a-1117, ronde-b-1117, ronde-b-1116, cadangan-b-1116, ronde-a-1116, tambahan-1117 (article.json field images/evidence); bila ragu bandingkan gambar post terbit via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?after=2026-11-12T00:00:00&per_page=100&_fields=id,title,jetpack_featured_media_url"`.
- Daftar rilis haji.go.id 5-19 Nov: `/home/khaeruddien/elharamain-news/ronde-b-1119/rilis.txt` (tanggal UTC | provinsi | judul | slug). Mentah: pusat.json & prov_*.json di folder itu; detail via `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek 200). Sebelum memakai rilis, pastikan slug-nya belum ada di field sources paket lama (`grep -l <potongan-slug> /home/khaeruddien/elharamain-news/*/*/article.json`) dan topiknya belum ada di judul_14hari.txt.
- Ronde ini dibagi ke 6 subagen; tiap subagen hanya memakai sumber yang ditugaskan. Penugasan seluruh ronde (JANGAN ambil rilis milik slot lain):
  15:00 U&H (29): pabar "Pastikan Kesiapan Dokumen Jemaah, Kakanwil Kemenhaj Papua Barat Pantau Entry Data Paspor dan Pemvisaan Haji 2027" (19 Nov). Cadangan: lampung "Pelunasan Haji Reguler Lampung Baru 21,37 Persen, Kakanwil Intensifkan Mitigasi Kendala Jemaah" (19 Nov; beda dari pelunasan Kepri 18 Nov).
  19:40 U&H (29): papua "Kemenhaj Kepulauan Yapen Gelar Manasik Mandiri Jemaah Haji 2027, Hadirkan Pembimbing Bersertifikat" (19 Nov). Cadangan: lampung pelunasan (hanya bila 15:00 tidak memakainya).
  15:40 Berita (23): pusat "Kemenhaj Ajak Seluruh Jajaran Optimalkan Pelunasan Kuota Haji dengan Semangat 5K" (17 Nov) — beda dari 18794 (Itjen pelunasan/Siskohat); cek dulu belum ditulis. Cadangan: diy "Perkuat Sinergi Lintas Sektoral, Kemenhaj DIY Gelar Evaluasi dan Matangkan Kesiapan Embarkasi YIA 1448 H/2027 M" (16 Nov).
  17:40 Berita (23): kaltim "Kemenhaj Kaltim Dalami Aplikasi SIGAP, Pengaduan Haji dan Umrah Disiapkan Lebih Cepat & Transparan" (17 Nov). Cadangan: diy embarkasi YIA (hanya bila 15:40 tidak memakainya) atau gorontalo "Cerita Dahnil tentang Makna Pengorbanan Jemaah Indonesia" (17 Nov).
  21:00 Berita (23): rilis BPKH terbaru yang belum ditulis (SUDAH: 18803 BPKH-Lazismu mobil dakwah, 18668 target dana kelolaan 2027, 18630 kanal informasi, 17306 kemaslahatan Rp270 M; cek judul 14 hari). bpkh.go.id sering 403 — pakai liputan media allowlist; jangan mengakali. Cadangan: gorontalo "Cerita Dahnil tentang Makna Pengorbanan Jemaah Indonesia" (17 Nov; bila 17:40 tidak memakainya) atau sulbar "Kakanwil Kemenhaj Sulbar Safari Goes To Campus ... Tanamkan Cinta Baitullah Sejak Dini" (17 Nov).
  22:20 Lifestyle Muslim (32): bengkulu "Antrean Haji di Mukomuko Capai 4.536 Jemaah, Kemenhaj Dorong Program Haji Muda" (18 Nov) → sudut keuangan syariah/merencanakan haji sejak usia muda (BUKAN topik paspor Mukomuko 18860); boleh konteks BPKH/tabungan haji dari sumber terbaca. Beda dari Lifestyle 14 hari (semuanya kesehatan/kebugaran).
  16:20 NUSUK (29) dan 19:00 NUSUK (29) + 17:00 MEDIA ARAB (29/25) — satu subagen: cari kabar Nusuk BARU (setelah 19 Nov 04:54 WIB; Ronde A tadi pagi tak menemukan kabar baru, lihat ronde-a-1119/nusuk_kosong.txt) di SPA portalapi `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en`, Arab News, haj.gov.sa. nusuk.sa memblokir bot sejak 13 Nov: jangan diakali. Bila tidak ada bahan baru, JANGAN mengarang; buat lebih sedikit (boleh 0) dan tulis alasannya di `ronde-b-1119/nusuk_kosong.txt`. MEDIA ARAB: berita Saudi 72 jam terakhir relevan jemaah, beda dari 18917 (asisten AI As-Sudais), 18921 (kaligrafi Nabawi) dan Media Arab/Dunia islam 14 hari; kandidat: SPA N2730885 "Baby Strollers Permitted in Designated Areas of the Grand Mosque" atau N2730541 layanan digital pengunjung Masjid Nabawi (cek beda dengan 18917); foto SPA (tools/spa_credit.py untuk kredit).
  18:20 Kegiatan (24): pilih grup sendiri yang BELUM diberitakan (lihat bagian Kegiatan di bawah).
  20:20 Hikmah (28) dan 21:40 Wisata Halal (31) — satu subagen: evergreen, beda dari Hikmah/Wisata Halal 14 hari (cek c[28]/c[31]; Wisata Halal 14 hari hampir semua masjid Indonesia — utamakan variasi destinasi religi lain (Turki/Mesir/Saudi/Malaysia/Indonesia non-masjid seperti makam/museum Islam) asal foto asli lolos aturan landmark).
- Slot NUSUK hanya 16:20 dan 19:00 (slot tengah 16:00/18:40/21:20 opsional bila bahan Nusuk benar-benar ada).

## Lingkungan
- Python gambar: `python3` sistem (Pillow 10.2 tersedia; /tmp/v TIDAK ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1119/<SLOT>/` (SLOT mis. `1540`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-19T15:00:00",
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

- Kegiatan: baca/isi `/home/khaeruddien/elharamain-news/kegiatan-1119/klaim.txt` (berisi daftar grup 1448 H yang masih BEBAS per pagi ini; tambahkan satu baris klaimmu: grup | folder | slot 2026-11-19T18:20 Ronde B | tema | jam klaim, lalu baris "-> SELESAI" saat paket jadi). Pagi ini 18916 = 22 JUNI 2026 PLATINUM — wajib grup lain. Pilih dari daftar bebas (14 Juni Bronze/Silver, 21 Juni Silver, 24 Juni Premium, 25 Juni Bronze, Juli ...). Cek juga judul Kegiatan di judul_14hari.txt dan `posts?categories=24&per_page=100` agar tidak dobel. Judul TANPA tanggal keberangkatan ("Group Juni 2026 Premium ...").
