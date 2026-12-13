# Brief subagen Ronde B, Selasa 17 Nov 2026 (dibuat agen News 11:15 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 3-17 Nov: `/home/khaeruddien/elharamain-news/ronde-b-1117/judul_14hari.txt` (urut terbaru dulu; 5 baris terakhir = post future Ronde A hari ini 11:40-14:20). Topik WAJIB beda dari semua itu, termasuk 12 post Ronde A hari ini (18663-18674: ToT PPIH Saudi, Haji dan Umrah Store UMKM Gorontalo, shalat sunnah tawaf di belakang Maqam Ibrahim, Batam penerbangan langsung, Stasiun Hijaz Madinah, BPKH target dana kelolaan 2027, Group Agustus 2026 Silver Thaif, Corniche Jeddah, umrah sebelum haji, Katingan pembatalan haji jemaah sakit, Bengkulu Utara pemeriksaan kesehatan CJH lansia, Pekan Riset Universitas Islam Madinah).
- Juga hindari topik DRAFT 16 Nov (ditahan): Pohuwato rekam biometrik lansia; PLHUT Manggarai; Dairi majelis taklim Sinehu & Parbuluan; Kanwil DKI visitasi penyelenggara di Bogor; moratorium izin travel umrah/3.600 PPIU; 311 calon PHD Jateng CAT; KSrelief Flores; Yayasan Sultan bin Abdulaziz & UNESCO; Group Agustus 2026 12 Hari Quba; Group Juli 2026 Bronze payung Nabawi.
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-1117, ronde-b-1116, cadangan-b-1116, ronde-a-1116, ronde-a-1114, ronde-b-1114, ronde-a-1113, ronde-b-1113 (article.json field images/evidence); bila ragu bandingkan gambar post terbit via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?after=2026-11-10T00:00:00&per_page=100&_fields=id,title,jetpack_featured_media_url"`.
- Daftar rilis haji.go.id 3-17 Nov: `rilis.txt` (tanggal UTC | provinsi | judul | slug). Mentah: pusat.json & prov_*.json di folder ini; detail via `https://<prov>.haji.go.id/api/news/<slug>` (pusat: haji.go.id). Slug yang sudah dipakai: used_all.txt (tidak lengkap — cek juga judul_14hari.txt).
- Ronde ini dibagi ke 6 subagen; tiap subagen hanya memakai sumber yang ditugaskan. Penugasan seluruh ronde (JANGAN ambil rilis milik slot lain):
  15:00 U&H (29): bengkulu "Kemenhaj Kabupaten Mukomuko Kupas Tuntas Regulasi dan Mitigasi Jemaah Haji Cadangan" (16 Nov) — sudut WAJIB beda dari TJ 18427 (cadangan wajib periksa kesehatan/kapan melunasi) dan 17178/17278. Cadangan: kepri "Sri Mulelni Dorong Percepatan Pelunasan Haji dan Kesiapan Paspor Jemaah Cadangan." (16 Nov; beda dari 18666 Batam penerbangan langsung).
  19:40 U&H (29): sulteng "Buka Manasik Haji KBIHU Citra Buana Mandiri di Sigi, Kakanwil Tekankan Niat, Mental, dan Kesiapan Fisik" (17 Nov) — JANGAN tulis nama KBIHU-nya (tulis "sebuah KBIHU di Sigi"), fokus pesan Kakanwil. Cadangan: sumut "Perkuat Pemahaman Ibadah, Kakan Kemenhaj Dairi Bimbing 100 Peserta PB3S Praktik Manasik Haji" (16 Nov).
  15:40 Berita (23): pusat "838 Peserta Terpilih dari 15.332 Pelamar, MagangHub Kemenhaj Resmi Dimulai" (16 Nov) — beda dari 17582/17321 (tahap CAT). Boleh tambah konteks dari rilis provinsi MagangHub (dki batch 3, dll.) tanpa link.
  17:40 Berita (23): sumut "Kementerian Haji dan Umrah Kota Binjai Laksanakan Monitoring dan Evaluasi Operasional Penyelenggaraan Ibadah Haji di Puskesmas Tanah Tinggi" (16 Nov) — beda dari 18673 Bengkulu Utara pagi ini (sudut Binjai: monev layanan puskesmas). Cadangan: ntt "Kementerian Haji dan Umrah Kabupaten Ende Gelar Sosialisasi Penyelenggaraan Ibadah Haji Tahun 1448 H/2027 M" (15 Nov; beda dari 17278 & draft Ende kemarin).
  21:00 Berita (23): rilis BPKH terbaru yang belum ditulis (SUDAH: 18668 target dana kelolaan 2027 di Komisi VIII, 18630 kanal informasi 5,7 juta jemaah; cek judul 14 hari). bpkh.go.id sering 403 — pakai liputan media allowlist; jangan mengakali. Cadangan: sulsel "Progres Pelunasan BIPIH Jemaah Haji Reguler Provinsi Sulawesi Selatan Tahun 1448 H 2027 M" (16 Nov; angka baru, beda dari 17854 per 13 Nov).
  22:20 Lifestyle Muslim (32): kalteng "Pastikan Kesiapan Kesehatan Calon Jemaah Haji, Kemenhaj Pulang Pisau Lakukan Pendampingan Pemeriksaan Lanjutan Calon Jemaah Haji Cadangan 2027" (15 Nov) → sudut persiapan fisik/kesehatan; beda dari 18673 & Lifestyle 14 hari.
  16:20 NUSUK (29) dan 19:00 NUSUK (29) + 17:00 MEDIA ARAB (29/25) — satu subagen: cari kabar Nusuk BARU (setelah 13 Nov) di SPA portalapi `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en`, Arab News, haj.gov.sa; topik beda dari semua artikel Nusuk 14 hari. nusuk.sa memblokir bot sejak 13 Nov: jangan diakali. Ronde A hari ini 0 Nusuk (SPA 12-16 Nov tanpa kabar baru). Bila tidak ada bahan baru, JANGAN mengarang; buat lebih sedikit (boleh 0) dan laporkan. MEDIA ARAB: berita Saudi 72 jam terakhir relevan jemaah, beda dari 18670 (Corniche Jeddah), 18674 (Pekan Riset Universitas Islam Madinah) dan Media Arab 14 hari; foto SPA (tools/spa_credit.py untuk kredit).
  18:20 Kegiatan (24): pilih grup sendiri yang BELUM diberitakan (lihat bagian Kegiatan di bawah). Pagi ini 18669 = 20 AGUSTUS 2026 SILVER (Thaif) — wajib grup lain.
  20:20 Hikmah (28) dan 21:40 Wisata Halal (31) — satu subagen: evergreen, beda dari Hikmah/Wisata Halal 14 hari (cek judul_14hari kategori c[28]/c[31], mis. Diam lebih utama saat ragu, Masjid Raya Sultan Riau Penyengat).
- Slot NUSUK hanya 16:20 dan 19:00 (slot tengah 16:00/18:40/21:20 boleh diisi bila bahan Nusuk benar-benar ada, opsional).

## Lingkungan
- Python gambar: `python3` sistem (Pillow 10.2 tersedia; /tmp/v TIDAK ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1117/<SLOT>/` (SLOT mis. `1540`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-17T15:00:00",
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
- Kegiatan: baca/isi `/home/khaeruddien/elharamain-news/kegiatan-1117/klaim.txt` (tambahkan satu baris klaimmu: grup | folder | slot 2026-11-17T18:20 Ronde B | tema | jam klaim). Grup yang SUDAH diberitakan (JANGAN): 1448 H 19 Jul Platinum, 26 Jul Prem, 26 Jul Plat-Sil, 12 Jul Silver, 13 Jul Bronze, 20 Jul Bronze, 16 Jul 12H, 5 Agt Bronze, 12 Agt 12H, 20 Agt Silver, 5 Nov 12H, 6 Nov Bronze, 8 Nov Plat-Sil, 9 Nov Bronze, serta semua judul Kegiatan di judul_14hari.txt dan arsip (cek `posts?categories=24&per_page=100`). Kandidat: grup Agustus 2026 lain (17 Agt, 24 Agt Silver, 9 Agt Silver) atau grup September/Oktober 1448 H yang belum ditulis.
