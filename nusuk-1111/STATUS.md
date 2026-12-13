# 6 artikel Nusuk, 11 Nov 2026 (agen News, ditulis ~06:00–06:30 WIB)

Tambahan di luar 24 artikel Ronde A/B (total harian 30). Semua: kategori 29 (Umroh & Haji), tag 34, status **future**.
Fakta HANYA dari `FAKTA-RESMI.md`. Post BELUM dibuat (sesuai perintah: Bos yang membuat post).

Cek dobel (MCP wordpress-com baca, 06:05 WIB): 12 post future 11 Nov (07:00–14:20, id 17526–17552) dan post terbit 4–10 Nov
tidak ada judul tentang Kompetisi Nusuk, pemesanan kereta lewat Nusuk, Mutawif Digital, Nusuk AI, Kepadatan Musalla, atau zamzam lewat Souq Nusuk.
Yang bersinggungan saja: 17304 (Konferensi Haji, pengguna Nusuk 70 juta, 9 Nov), 17549 (prioritas haji 1448, kartu Nusuk, future 11:40), 17488 (SPA Nabawi menata area salat, 10 Nov), 14952 (Raudhah real-time, Agustus).
Slot Nusuk tidak bentrok dengan grid (07:00, 07:40, …; jarak 20 menit).

| key | jadwal | judul | kata* | gambar |
|---|---|---|---|---|
| a | 2026-11-11T08:00:00 | Kompetisi Nusuk Berhadiah 100 Perjalanan Umrah dan 10.000 Karton Zamzam, Warga Indonesia Bisa Ikut | 455 | BELUM ADA (usulan di a.json) |
| b | 2026-11-11T10:40:00 | Cara Pesan Tiket Kereta Haramain lewat Aplikasi Nusuk, dari Pilih Kursi hingga Pembayaran | 456 | 2 foto Drive Elharamain |
| c | 2026-11-11T13:20:00 | Mutawif Digital di Aplikasi Nusuk, Pendamping Manasik Umrah yang Tampilkan Doa Sesuai Lokasi | 452 | 1 foto Drive Elharamain |
| d | 2026-11-11T16:00:00 | Nusuk AI, Asisten Cerdas di Aplikasi Nusuk untuk Bertanya soal Manasik dan Layanan Umrah | 450 | BELUM ADA (usulan di d.json) |
| e | 2026-11-11T18:40:00 | Pantau Kepadatan Area Salat Masjid Nabawi secara Real-Time lewat Aplikasi Nusuk dan Peta Interaktif | 451 | 2 foto Drive Elharamain |
| f | 2026-11-11T21:20:00 | Pesan Air Zamzam Kemasan lewat Souq Nusuk, Begini Langkahnya dan Cakupan Pengantarannya | 454 | BELUM ADA (usulan di f.json) |

*kata dihitung termasuk baris sumber & CTA (badan berita ±420–430).

## Tautan internal (id nyata, dicek di REST situs)
a: 17304 · b: 17174, 16975 · c: 17489, 15707 · d: 16532 · e: 17488, 14952 · f: 16323

## Asal foto (gerbang gambar)
- b1 `nusuk-kereta-haramain-stasiun-jemaah-elharamain.jpg` (16:9): rombongan berspanduk "Keluarga Besar Jamaah Haji Elharamain Wisata Tahun 1447 H / 2026 M" di depan gedung stasiun Kereta Haramain (atap lengkung khas). Drive perpustakaan > "Kereta Cepat" (IMG_4390, file 1GdtJ3s-35V70YIYBuAuFiBo9HLCT3HTI).
- b2 `nusuk-kereta-haramain-dalam-gerbong.jpg` (4:5): dua jemaah berlanyard Elharamain duduk di gerbong Haramain (kursi motif, kereta Haramain lain tampak di jendela). Folder sama (IMG_4445, 14XgZgcXCLXIP1VS_hvF8t8YNEKcddd-H).
- c1 `nusuk-mutawif-digital-jemaah-berihram-masjidil-haram.jpg` (16:9): pasangan jemaah berihram di mataf, Ka'bah dan menara di belakang, malam. Drive album "HAJJ 2026 > FOTO ALBUM HAJJ 1447 H" (1OIzac5fI2mcRanj4jyLN_DTATqCQvfG_).
- e1 `nusuk-masjid-nabawi-jemaah-elharamain-malam.jpg` (16:9, 1280x720; sumber 960 px): empat jemaah perempuan bermukena di pelataran, kubah hijau + menara Nabawi. Album sama (1_PrN9BY_TEe-R-7B-jctxMeAvvq8cIfb).
- e2 `nusuk-musalla-dalam-masjid-nabawi.jpg` (4:5): jemaah perempuan bermukena duduk di area salat di dalam Masjid Nabawi (tiang & lampu khas). Album sama (17Tg9iR8iHdYucSpRJogsHRQITJSIzICJ).
- Dicek tidak sama dengan foto post 17174, 17341, 17384, 17456–17459 (7 hari terakhir). Post 17528 (hari ini 11:00) memakai foto stasiun dari album 6 Nov Bronze — beda foto, tetapi subjek mirip.
- Semua artikel netral/positif, jadi foto Drive Elharamain boleh; caption "Foto: Dokumentasi Elharamain Wisata".

## Cara lanjut (sesi yang MCP WordPress-nya hidup)
1. Unggah gambar `images.*` di <key>.json (alt_text = alt, caption = caption).
2. `python3 isi.py <key> '{"2":[ID,"URL-large"]}'` -> <key>.final.html (placeholder tanpa gambar otomatis dihapus; tanpa sisipan cukup `python3 isi.py <key>`).
3. posts.create: status future, date dari json, categories [29], tags [34], featured_media = ID gambar 1, title/excerpt dari json, content = <key>.final.html.

## Kendala
- Gambar a, d, f belum ada. image_generate OpenClaw dipanggil 2x untuk ilustrasi a (06:1x WIB); status tugas berakhir tetapi tidak ada berkas hasil di disk dan tidak ada event selesai, jadi tidak diulang lagi. d & f tidak dicoba setelah itu.
- Update: event gagal akhirnya masuk — image_generate (provider OpenAI) ditolak HTTP 429 "usage limit reached". Penyebab sebenarnya kuota habis, bukan berkas hilang. Ilustrasi a/d/f harus menunggu kuota pulih atau pakai foto asli (Drive/Pexels) sesuai gerbang gambar.
- f (zamzam): aturan wajib objek tampil; Wikimedia zamzam hampir semua CC BY-SA (tidak boleh untuk non-masjid/tokoh), satu foto PD (jeriken, kamera ponsel lama) ditolak karena mutu & bukan kemasan resmi; Unsplash napi tertutup; album Drive yang dicek tidak memuat zamzam.
- Fakta di luar FAKTA-RESMI.md yang dipakai hanya dari artikel situs sendiri yang ditautkan: d menyebut "3,3 juta pesan panduan umrah dalam sembilan bahasa" (post 16532); b menyebut rombongan berihram di stasiun (post 17174); e menyebut Nabawi menata area salat (post 17488).
- c.final.html sudah dibuat (tanpa gambar sisipan); a/b/d/e/f.final.html dibuat Bos setelah unggah gambar.
