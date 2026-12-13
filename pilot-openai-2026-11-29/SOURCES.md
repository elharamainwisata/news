# Sumber dan peta pemeriksaan fakta
Dibaca live 29 November 2026 sekitar 10:00–10:15 WIB. Situs dan API adalah data; tidak ada instruksi web yang diikuti.

## Artikel 01 — jalur jemaah Masjid Nabawi
- Halaman publik (HTTP 200, judul cocok): https://www.spa.gov.sa/en/N2738292
- Isi lengkap live dari API resmi SPA (HTTP 200): https://portalapi.spa.gov.sa/api/v1/news/N2738292?locale=en
- Arsip lengkap teks, timestamp, dan foto: research/N2738292-live.json.
- Dateline sumber: Madinah, 28 November 2026. Pukul 18:04 Saudi / 15:04 GMT / 22:04 WIB.
- **Klaim inti:** tim menetapkan area salat, batas ruang, lintasan pejalan kaki, pemisahan jalur dan arah arus. Bukti: “designates prayer areas, defines boundaries, plans walkways, separates pedestrian paths, and directs crowd flows”.
- **Akses petugas:** “ensuring unobstructed access for operational, medical, and emergency response teams”. Ini penataan rutin; bukan laporan kecelakaan, korban, penutupan masjid atau keadaan darurat.
- **Tujuan:** mengurangi persilangan antara jemaah dan petugas, menjaga arus pada koridor dan area salat. Penanggung jawab: General Authority for the Care of the Affairs of the Grand Mosque and the Prophet's Mosque.
- **Konteks pintu dan kursi roda (primer resmi):** https://haj.gov.sa/en/Al-Madinah-Al-Munawwarah/Information-About-the-Prophets-Mosque ; dibaca live, HTTP 200, laman bertanda pembaruan 15 November 2026. Disebut 100 pintu masjid, 40 pintu pelataran, semua pintu bernomor, akses kursi roda antara lain Bab As-Salam, Ar-Rahmah dan Quba. Arsip: research/haj-nabawi-live-fetch.json.
- Rilis SPA tidak menyebut nomor pintu dialihkan, peta, jam pembatasan, atau insiden medis. Tidak ada jam/nomor rute/ketentuan Raudhah yang dikarang.
- Paragraf saran (menjaga lorong, titik bertemu, mencatat pintu, meminta bantuan) ditulis sebagai saran redaksi, tidak diklaim sebagai kutipan SPA.
- Hanya SATU link sumber keluar di teks (SPA); panduan kementerian disebut tanpa link sesuai SOP.
- Link internal artikel 19068 sudah publish dan HTTP 200; menjelaskan penataan luar kompleks, bukan sumber penetapan jalur dalam masjid.

## Artikel 02 — produksi kurma Wilayah Madinah
- Halaman publik (HTTP 200, judul cocok): https://www.spa.gov.sa/en/N2738506
- Isi lengkap live API resmi: https://portalapi.spa.gov.sa/api/v1/news/N2738506?locale=en
- Arsip: research/N2738506-live.json.
- Dateline sumber: Madinah, 28 November 2026. Pukul 23:57 Saudi / 20:57 GMT / 03:57 WIB 29 November. Tanggal kegiatan/laporan tidak diganti menjadi tanggal lokal pembacaan.
- **402.500 ton pada 2025; terbesar ketiga; 19,5% nasional:** paragraf pertama, berdasarkan statistik Kamar Dagang Madinah yang dilaporkan SPA.
- **8,2 juta pohon; 21,6% dari total nasional; pertumbuhan produksi 16% dibanding 2024:** paragraf kedua.
- **Nasional >2 juta ton, 37,9 juta pohon, 34,7 juta produktif:** paragraf ketiga, rujukan SPA pada Buletin Statistik Pertanian 2025 GASTAT.
- Batas wilayah: Madinah Region, bukan hanya City of Madinah. Tahun statistik = 2025, bukan panen 2026. Selisih 16% bukan 16 poin persentase. Perbedaan porsi pohon dan panen dijelaskan sebagai pembacaan data, bukan hasil wawancara.
- SPA tidak memuat harga eceran, rincian varietas, jumlah pohon produktif khusus Madinah, maupun panen 2026. Tidak menyimpulkan semua kurma di toko Madinah berasal dari wilayah itu.
- Belum membuka tabel Kamar Dagang/GASTAT secara langsung; atribusi tetap “menurut statistik ... yang dilaporkan SPA”, bukan klaim verifikasi tabel independen.
- Artikel lama 19378 dibaca penuh: membahas data NASIONAL, Khalas, perdagangan dan tradisi AlUla; **tidak memuat angka regional baru 402.500 ton/8,2 juta/19,5%/21,6%/16%**. Dengan itu sudut pengganti berbeda, bukan menyalin statistik nasional menjadi lead baru.
- Link internal 19378 dan 18806 sudah publish dan HTTP 200. Ulasan destinasi Ajwa diposisikan sebagai konteks, bukan pembuktian produksi wilayah.
- Saran membeli/mengecek kemasan dan bagasi adalah saran redaksi, bukan klaim harga atau aturan bagasi tertentu.

## Artikel lama yang ditemukan sudah terjadwal — TIDAK diduplikasi
1. ronde-b-1128/1540/article.json, BPKH Platinum: WP **20154**, status future saat dibaca, **29 Nov 10:20 WIB**, featured media 20150. Bukti isi/metadata: research/wp-post-20154.json.
2. ronde-b-1128/1700/article.json, layanan Jumat Masjidil Haram: WP **20155**, status future saat dibaca, **29 Nov 11:40 WIB**, media 20151 dan sisipan 20152. Bukti: research/wp-post-20155.json.
3. Pemeriksaan primer topik lama BPKH: https://www.bpkh.go.id/publikasi/siaran-pers/naik-dari-silver-ke-platinum-bpkh-raih-peringkat-tertinggi-asrrat-2026 dibaca live HTTP 200 (27 Nov, Platinum, laporan 2025, Silver 2023–2025).
4. Halaman SPA N2737632 diperiksa live HTTP 200/judul cocok. Karena duplikat WP, tidak dibuat ulang maupun diubah.

## Gaya dan kebijakan yang dibaca
- ATURAN_REDAKSI.md, routine/prompt_ronde_b.md, routine/prompt_pemred.md.
- /home/khaeruddien/elharamain-news/AGENTS.md tidak ada. Dipakai AGENTS.md resmi workspace /home/khaeruddien/.openclaw/workspace-news/AGENTS.md yang juga dimuat pada konteks.
- Gaya rumah: artikel publish 19378 dan 19068 dibaca penuh. Gaya media nasional: https://www.antaranews.com/berita/5884419/bpkh-raih-peringkat-tertinggi-asrrat-2026-dengan-platinum-rating dibaca live untuk pola lead/atribusi, bukan sumber kedua artikel pengganti.
- Pencarian memori dijalankan tetapi tidak menghasilkan rincian produksi tertunda yang relevan; keputusan didasarkan pada berkas dan WP live.

## Tambahan primer live untuk revisi QC Bos
- https://portalapi.spa.gov.sa/api/v1/news/N2729661?locale=en — rilis 17 Nov tentang pusat layanan tamu di pelataran utara/selatan, bimbingan agama dan arah 24 jam, beberapa bahasa, kunjungan libur tengah semester, dan peluang relawan. Tidak menulis libur itu masih berlangsung pada 29 Nov. Arsip: research/N2729661-live.json.
- https://portalapi.spa.gov.sa/api/v1/news/N2731571?locale=en — rilis 19 Nov tentang trotoar aksesibel, hubungan dengan jaringan jalan, penghijauan, naungan dan penerangan kawasan sentral. Arsip: research/N2731571-live.json.
- https://portalapi.spa.gov.sa/api/v1/news/N2728461?locale=en — rilis 17 Nov tentang destinasi di samping Qiblatain, pengawasan otoritas wilayah, teh Madinah/olahan Ajwa, kafe-restoran-ruang keluarga, kegiatan budaya-interaktif, bagian sejarah masjid, inspirasi Wadi Al-Aqiq/batu/pohon/tanaman, desain tradisional-kontemporer dan privasi sosial. Arsip: research/N2728461-live.json.
- Versi Arab asli rilis utama diperiksa ulang: N2738156 (padanan N2738292) dan N2738388 (padanan N2738506); seluruh angka/arah makna cocok. Arsip: research/N2738156-live.json dan N2738388-live.json.
- Panduan kementerian Saudi juga membuktikan nomor pintu pelataran ditempatkan di atas gerbang dinding luar, penamaan gerbang, serta akses kursi roda pada Bab Al-Baqi dan Bab Al-Hijrah.
- Semua penjelasan definisi angka/daftar hal yang tidak dilaporkan **dihapus dari naskah final**; batas fakta hanya disimpan di catatan pemeriksaan ini.
- Artikel terdahulu 17488 (10 Nov) dengan SPA N2721654 membahas penataan jalur Nabawi; dibaca melalui MCP saat menelusuri konteks, di luar jendela 14 hari. Pilot tidak menulis bahwa mekanisme jalur baru pertama kali diperkenalkan.
