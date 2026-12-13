# Produksi OpenAI29Nov — pembaruan pemulihan

# Pemulihan lanjutan —29 November 2026

Audit live terakhir: 2026-11-29T13:42:43.472972 WIB.

- Harian **27 nominal, 26 valid**: 8 publish, 19 future (satu overdue20155); seri19032 dikecualikan.
- **3 paket OpenAI lokal siap unggah**, tidak dihitung sebagai postWP: hotel472kata/excerpt148, pendamping492/146, sertifikat499/145. Payload Gutenberg, kategori29, tag34/135/1272/218, CTA dan grafis1600x900 tersedia.
- Sumber: Services Guide resmi Kemenhaj Saudi edisiSeptember2026, PDF halaman32/41/37. Halaman dan PDF live HTTP200; SHA256 cocok sumber yang dibaca.
- Dedupe diperbarui347post sejak15Nov, termasuk draft/future/seri; tidak ada topik fitur identik. Pengelolaan pendamping aplikasi dibedakan dari regulasi pendamping haji khusus Indonesia.
- Gambar:3grafis dokumen primer berbeda halaman, dilihat satu per satu; navy dominan, cuplikan utuh, label bukan tampilan aplikasi. Bukan fotoAI. Tidak mengulang foto7hari. Belum unggah: **QC renditionWP belum berlaku dan wajib setelah unggah**. Foto adegan nyata tidak dipakai untuk ulasan menu yang tidak dapat dibuktikan tampilannya.

## Diagnosis20155

Masih future11:40WIB/04:40UTC, modified11:40 sama baseline. Isi sama snapshot13:19. Frontend404. Tidak ada tanda edit baru berdasarkan bukti yang tersedia; audit lock/revisions penuh tidak tersedia. Postlain terbit otomatis; penyebab callback/eventqueue postini belum dapat ditentukan read-only dari MCP. REST cadangan tidak berkredensial; tidak mengubahnya.

## Slot patuh dan rencana konkret

Enam slot tengah Nusuk sudah terisi:08:00→14:00 (20194),10:40 (20167),13:20 (20168),16:00 (20198),18:40 (20202),21:20 (20196). Slotgrid Nusuk16:20/19:00 tetap terisi. Ada waktu kosong20menit, tetapi tidak ada slot tambahan grid40menit aman s.d.23:00. Menyebut semua jarak global40menit adalah keliru; audit ini membedakan peran slot. Menambah slot tengah di luar jatah yang sudah terisi memerlukan pengecualian, bukan otomatis sah karena topiknya Nusuk.

**Rencana BELUM diterapkan, untuk persetujuan Juragan melalui Bos:**

|Tindakan|WIB29Nov|Tetangga|
|---|---|---|
|Reschedule20155 saja|15:20|15:00 dan15:40|
|Artikel hotel|17:20|17:00 dan17:40|
|Artikel pendamping|20:00|19:40 dan20:20|
|Artikel sertifikat|22:40|22:20 dan23:00|

Ini menambah3post dan memperbaiki1post, tanpa menggeser postlain: total30harian jika disetujui dan lolos baca ulang live. Keempat tindakan memakai pengecualian20menit (20155 bukan Nusuk). Bila rencana disetujui setelah waktunya lewat, wajib susun ulang, tidak backdate.

Alternatif tanpa pengecualian hariini: simpan3paket lokal; target30hariini tidak tercapai. Penjadwalan besok bukan pemenuhan targethariini dan tidak dilakukan tanpa sinkronisasi produksi besok.

## Review paket

- [Hotel](hotel.html), [payload](hotel-payload.json), [gambar](hotel-media.jpg).
- [Pendamping](companions.html), [payload](companions-payload.json), [gambar](companions-media.jpg).
- [Sertifikat](certificate.html), [payload](certificate-payload.json), [gambar](certificate-media.jpg).
- qc.json: teks/visual; source-pages.json dan source-live-proof.json: sumber; recent-14days-live.json:347post.
- live-before.json/live-final.json: buktilive; 20155-diagnosis.json; slot-audit.json; proposed-plan.json.

Calon digugurkan: ulasan golfcart berdekatan dengan19921 layanan keretalistrik; tahalul berdekatan19593; informasi izin/visa/akun berulang artikelNusuk14hari. Pilihan akhirnya3fitur berbeda, tidak memaksakan kabar baru.

Single owner tetap News/OpenAI; tidak membuat delegasi, postduplikat, publishlangsung, backdate, atau perubahan scheduler/config/automation/seri. Tidak mengirim pesaneksternal.


## Laporan sebelum pemulihan (historis13:34, bukan status terkini)

# Produksi OpenAI —29 November2026

Verifikasi live: 2026-11-29T13:34:27.963009 WIB.

## Ringkasan

- checked_WIB: 2026-11-29T13:34:27.963009
- target_daily: 30
- baseline_daily: 8
- baseline_series_excluded: 1
- created_new: 19
- new_published_automatic: 1
- new_future: 18
- daily_published: 7
- daily_future_raw: 20
- daily_future_valid: 19
- daily_draft: 0
- nominal_daily_total: 27
- overdue_blocked_ids: [20155]
- valid_daily_total: 26
- nominal_shortfall: 3
- strict_shortfall_including_overdue: 4

19 artikel baru diunggah future saat dibuat;20188 terbit otomatis13:00, bukan publish langsung. Dua pilot sudah menjadi20185/20186. Seri19032 dikecualikan. Tidak ada draf dihitung selesai.

## Penyesuaian dan hambatan

- Target30 belum tercapai: semua slot tersisa sampai23:00 terisi. Kurang3 artikel grid Umroh&Haji; tambahan tidak muat tanpa melanggar interval40menit. Tidak backdate atau menghitung produksi besok sebagai hari ini.
- Penyesuaian: Nusuk08:00 ke14:00, Fiqih08:20 ke13:00, Sejarah09:40 ke15:00, TJ12:20 ke23:00.
- 20155 baseline tetap future11:40 lewat dan frontend404 pada13:32. Tidak diubah karena posts.update dibatasi pada post buatan run ini. Tidak digandakan, demikian juga20154.
- Slot13:20 baseline20168 adalah cadangan tips resmi Saudi bukan fitur Nusuk. Lifestyle20218 memakai sumber Nusuk namun tidak dihitung ganda menjadi slot Nusuk.
- MCP membuang meta jetpack_publicize_feature_enabled; tidak mengklaim autosocial off. Tidak mengubah pengaturan atau kirim laporan eksternal.
- NU403live; dua artikel memakai arsip primer HTML lengkap ronde pagi29Nov.
- Grafis dokumen resmi6 dan grafik hitungan1 bukan foto;16lainnya foto asli. Tidak ada foto AI.

## Semua artikel harian

|ID / tautan|WIB|Status|Asal|Kategori|Judul|Foto utama|Sisipan|
|---|---|---|---|---|---|---|---|
|[20156](https://news.elharamainwisata.com/?p=20156) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20156&action=edit)|07:40|publish|baseline_tidak_diubah|23|Baznas Perkuat Audit Internal hingga Daerah, Lima Area Pengelolaan Zakat Jadi Sorotan|20153|—|
|[20154](https://news.elharamainwisata.com/?p=20154) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20154&action=edit)|10:20|publish|baseline_tidak_diubah|23|Laporan Keberlanjutan 2025 Antar BPKH Raih Platinum ASRRAT 2026 setelah Tiga Tahun Silver|20150|—|
|[20167](https://news.elharamainwisata.com/?p=20167) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20167&action=edit)|10:40|publish|baseline_tidak_diubah|29|Nusuk Punya Layanan Mushaf, Kuis Manasik, dan Pencatat Kebiasaan Ibadah, Ini Cara Membukanya|20164|—|
|[20162](https://news.elharamainwisata.com/?p=20162) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20162&action=edit)|11:00|publish|baseline_tidak_diubah|24|Group November 2026 12 Hari Berihram di Depan Ka’bah hingga Berdoa di Serambi Masjidil Haram|20157|20158,20159,20160|
|[20155](https://news.elharamainwisata.com/?p=20155) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20155&action=edit)|11:40|future OVERDUE|baseline_tidak_diubah|29|Layanan Hari Jumat di Masjidil Haram Diperkuat, Petugas Arahkan Jemaah ke Lokasi Salat|20151|20152|
|[20170](https://news.elharamainwisata.com/?p=20170) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20170&action=edit)|12:00|publish|baseline_tidak_diubah|29|Tips HIMPUH: Enam Perbedaan Haji dan Umrah, dari Hukum, Waktu, hingga Rukun dan Wajibnya|20169|—|
|[20188](https://news.elharamainwisata.com/?p=20188) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20188&action=edit)|13:00|publish|run_ini|26|Makmum Lebih Dekat Ka’bah daripada Imam, Sahkah Salat Berjamaah di Masjidil Haram?|20227|—|
|[20168](https://news.elharamainwisata.com/?p=20168) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20168&action=edit)|13:20|publish|baseline_tidak_diubah|29|Kemenhaj Saudi Atur Adab Ziarah Makam Rasulullah SAW: Masuk Bab As-Salam, Dilarang Sentuh Terali|20165|20166|
|[20176](https://news.elharamainwisata.com/?p=20176) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20176&action=edit)|13:40|future|baseline_tidak_diubah|23|Kemenhaj Gorontalo Wajibkan Jemaah Umrah Ikut Manasik Minimal Dua Kali, yang Pernah Umrah Juga|20174|—|
|[20194](https://news.elharamainwisata.com/?p=20194) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20194&action=edit)|14:00|future|run_ini|29|Virtual Motawef di Nusuk Pandu Lokasi dan Doa Umrah, Ini Cara Membuka Layanannya|20193|—|
|[20185](https://news.elharamainwisata.com/?p=20185) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20185&action=edit)|14:20|future|run_ini|25|Produksi Kurma Wilayah Madinah Capai 402.500 Ton, Naik 16 Persen pada 2025|20183|20184|
|[20206](https://news.elharamainwisata.com/?p=20206) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20206&action=edit)|15:00|future|run_ini|27|Makkah dan Bakkah dalam Riwayat Penamaan Kota Suci, Ulama Memiliki Beberapa Penjelasan|20205|—|
|[20208](https://news.elharamainwisata.com/?p=20208) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20208&action=edit)|15:40|future|run_ini|23|Wakaf Bisa Dimulai Rp10.000–Rp20.000, BWI Ajak Masyarakat Kenali Manfaat Jangka Panjang|20207|—|
|[20198](https://news.elharamainwisata.com/?p=20198) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20198&action=edit)|16:00|future|run_ini|29|Pesan Air Zamzam lewat Nusuk, Panduan Resmi Minta Jumlah Kemasan dan Lokasi Pengiriman|20197|—|
|[20200](https://news.elharamainwisata.com/?p=20200) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20200&action=edit)|16:20|future|run_ini|29|Nusuk Maps Muat Peta Layanan Haramain dan Masyair, Ini Jalur Menu dalam Panduan Resmi|20199|—|
|[20186](https://news.elharamainwisata.com/?p=20186) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20186&action=edit)|17:00|future|run_ini|29|Masjid Nabawi Pisahkan Jalur Jemaah, Akses Tim Medis dan Petugas Dijaga Terbuka|20181|20182|
|[20210](https://news.elharamainwisata.com/?p=20210) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20210&action=edit)|17:40|future|run_ini|23|Koperasi Berbasis Masjid Didorong Libatkan DKM dan Jemaah untuk Perkuat Ekonomi Komunitas|20209|—|
|[20225](https://news.elharamainwisata.com/?p=20225) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20225&action=edit)|18:20|future|run_ini|24|Group November 2026 Bronze Berkumpul di Nabawi hingga Duduk Bersama di Masjidil Haram|20222|20223,20224|
|[20202](https://news.elharamainwisata.com/?p=20202) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20202&action=edit)|18:40|future|run_ini|29|Souq Nusuk Sediakan Belanja Kebutuhan Jemaah dan Suvenir, Cek Alamat sebelum Membayar|20201|—|
|[20204](https://news.elharamainwisata.com/?p=20204) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20204&action=edit)|19:00|future|run_ini|29|Nusuk Layani Pemesanan SIM dan eSIM Saudi, Isi Bandara serta Waktu Kedatangan sebelum Bayar|20203|—|
|[20220](https://news.elharamainwisata.com/?p=20220) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20220&action=edit)|19:40|future|run_ini|29|Hitung Kembali Uang Saku Umrah, Kurs Rp4.903 per Riyal Menjadi Acuan Simulasi Belanja|20219|—|
|[20212](https://news.elharamainwisata.com/?p=20212) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20212&action=edit)|20:20|future|run_ini|28|Imam Nabawi: Berterima Kasih dan Mendoakan Orang yang Membantu Bagian dari Syukur|20211|—|
|[20214](https://news.elharamainwisata.com/?p=20214) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20214&action=edit)|21:00|future|run_ini|23|RUU Ekonomi Syariah Masuk Prioritas 2027, KNEKS Soroti Peluang Penguatan Ekosistem Halal|20213|—|
|[20196](https://news.elharamainwisata.com/?p=20196) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20196&action=edit)|21:20|future|run_ini|29|Cek Kepadatan Tempat Salat Nabawi lewat Mosque Status di Nusuk, Berbeda dari Izin Raudhah|20195|—|
|[20216](https://news.elharamainwisata.com/?p=20216) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20216&action=edit)|21:40|future|run_ini|31|Rumah Al-Bassam di Unaizah, Wisata Warisan Najd dengan 17 Ruang dan Pasar Tradisional|20215|—|
|[20218](https://news.elharamainwisata.com/?p=20218) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20218&action=edit)|22:20|future|run_ini|32|Nusuk Umrah Memuat Data Paspor dan Kesehatan, Kenali Hak Akses serta Perbaikannya|20217|—|
|[20192](https://news.elharamainwisata.com/?p=20192) / [edit](https://news.elharamainwisata.com/wp-admin/post.php?post=20192&action=edit)|23:00|future|run_ini|30|Salat Sunah setelah Subuh atau Asar di Masjidil Haram, Bolehkah? Ini Penjelasan Fikihnya|20228|—|

## Audit visual baru —23 rendition akhir

Semua rendition berikut HTTP200 dan dilihat satu per satu, bukan hanya foto lokal.

- **20209 LOLOS**: Uang rupiah tersusun kipas. Bukti identitas: Pexels8463694; ilustrasi keuangan bukan foto acara koperasi. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-koperasi-768x432.jpg); lokal qc/wp-20209.jpg.
- **20197 LOLOS**: Grafis cuplikan dokumen layanan Zamzam, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman38; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-zamzam-768x432.jpg); lokal qc/wp-20197.jpg.
- **20193 LOLOS**: Grafis cuplikan dokumen layanan Virtual Motawef, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman46; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-mutawif-768x432.jpg); lokal qc/wp-20193.jpg.
- **20213 LOLOS**: Tangan memegang rupiah. Bukti identitas: Pexels31679217; arsip ronde-b-1119/2220; bukan foto acara KNEKS. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-kneks-768x432.jpg); lokal qc/wp-20213.jpg.
- **20205 LOLOS**: Kota Makkah dengan jalan layang malam. Bukti identitas: SPA N2725570 M11225581; arsip13Nov; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-sejarah-768x432.jpg); lokal qc/wp-20205.jpg.
- **20219 LOLOS**: Grafik simulasi100/500SAR pada kurs Rp4.903. Bukti identitas: Grafik data redaksi BUKAN foto; DetikHikmah28Nov mengutip26Nov13:50, bukan kurs saat ini. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-riyal-768x432.jpg); lokal qc/wp-20219.jpg.
- **20215 LOLOS**: Pelataran bangunan warisan Al-Bassam. Bukti identitas: SPA N2738164 M11336367; rilis28Nov; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-wisata-768x432.jpg); lokal qc/wp-20215.jpg.
- **20203 LOLOS**: Grafis cuplikan dokumen layanan SIM/eSIM, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman39; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-sim-768x432.jpg); lokal qc/wp-20203.jpg.
- **20199 LOLOS**: Grafis cuplikan dokumen layanan Maps, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman45; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-maps-768x432.jpg); lokal qc/wp-20199.jpg.
- **20217 LOLOS**: Ponsel dan kartu bank di meja. Bukti identitas: Pexels7534379; arsip ronde-a-1113/0800; tidak diklaim UI Nusuk. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-lifestyle-768x432.jpg); lokal qc/wp-20217.jpg.
- **20201 LOLOS**: Grafis cuplikan dokumen layanan Souq, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman31; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-souq-768x432.jpg); lokal qc/wp-20201.jpg.
- **20211 LOLOS**: Imam Abdullah Al-Buaijan khutbah di Nabawi. Bukti identitas: SPA N2737620/N2737582 khutbah27Nov; kredit diperbesar dan diperiksa. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-hikmah-768x432.jpg); lokal qc/wp-20211.jpg.
- **20222 LOLOS**: Rombongan di depan bangunan Nabawi. Bukti identitas: Drive 1H-LpXwxU0wyxSwwEuPpkDyGwcj7sPLsu albumBronze1l2M6q7bAc0o-Z_-MBOgVevs8AIYheYhp; Foto: Dokumentasi Elharamain Wisata. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/group-november-2026-bronze-main-768x432.jpg); lokal qc/wp-20222.jpg.
- **20223 LOLOS**: Jemaah duduk bersama pembimbing di Haram malam. Bukti identitas: Drive 10eCWNVrwNdr-R_bMrKY3YLbzac2bK-Rt albumBronze; Foto: Dokumentasi Elharamain Wisata. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/group-november-2026-bronze-duduk-768x576.jpg); lokal qc/wp-20223.jpg.
- **20224 LOLOS**: Jemaah perempuan di depan Kaabah. Bukti identitas: Drive 1AptIpKg0W3-3I8m1fTKZVeGsOshlvyg0 albumBronze; Foto: Dokumentasi Elharamain Wisata. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/group-november-2026-bronze-kaabah.jpg?w=768); lokal qc/wp-20224.jpg.
- **20195 LOLOS**: Grafis cuplikan dokumen layanan Mosque Status, bukan UI aplikasi. Bukti identitas: PDF resmi Kementerian Haji Saudi ServicesGuide halaman28; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/panduan-nusuk-mosque-768x432.jpg); lokal qc/wp-20195.jpg.
- **20207 LOLOS**: Kotak donasi berisi uang rupiah. Bukti identitas: Pexels38429806; arsip ronde-b-1121/B3/article.json identitas/lisensi. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/news-29nov-wakaf-768x432.jpg); lokal qc/wp-20207.jpg.
- **20181 LOLOS**: Petugas berompi dan pembatas hijau Nabawi. Bukti identitas: SPA N2738292/N2738156 M11337036; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/utama-pengaturan-jalur-jemaah-nabawi-768x432.jpg); lokal qc/wp-20181.jpg.
- **20182 LOLOS**: Koridor dalam Nabawi dengan tiang dan jemaah. Bukti identitas: SPA N2738292 M11337034; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/sisipan-koridor-masjid-nabawi-768x960.jpg); lokal qc/wp-20182.jpg.
- **20183 LOLOS**: Pasar kurma Madinah. Bukti identitas: SPA N2738506/N2738388 M11339389; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/utama-pasar-kurma-madinah-768x432.jpg); lokal qc/wp-20183.jpg.
- **20184 LOLOS**: Kebun kurma dengan jaring hijau. Bukti identitas: SPA N2738506/N2738388 M11339386; Foto: SPA. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/sisipan-pohon-kurma-madinah-768x960.jpg); lokal qc/wp-20184.jpg.
- **20227 LOLOS**: Jemaah menghadap Kaabah malam; bukan klaim posisi salat imam. Bukti identitas: Drive 1ZeQ27jh6kY9ekYYo08De-vc-UR56GkpI; album15NOV12HBUS1; foto utuh padding buram, tanpa caption ilustrasi. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/utama-kaabah-jemaah-malam-fiqih-768x432.jpg); lokal qc/wp-20227.jpg.
- **20228 LOLOS**: Rombongan dan Kaabah serta bangunan Haram siang. Bukti identitas: Drive 1Zu4foAdv3EJuhcMGttl4hJs3OAPd9s4e; album16NOVSILVER; foto utuh padding buram, tanpa caption ilustrasi. [Rendition WP](https://news.elharamainwisata.com/wp-content/uploads/2026/11/utama-jemaah-masjidil-haram-tanya-jawab-768x432.jpg); lokal qc/wp-20228.jpg.

DIGANTI20187→20227 dan20191→20228: adegan sama dengan foto25/26Nov walau beda sudut. Media lama tidak dihapus. Frontend20188HTTP200 menampilkan foto pengganti.

## Bukti

- ledger.json / ledger.csv: ID, judul, kategori, sumber terbaca, status live, waktuWIB, featured/bodymedia, QC.
- baseline.json:8harian+1seri saat awal; live-final-audited.json: hasil akhir28termasukseri.
- recent-14days.json:328post termasukseri untuk dedupe topik.
- qc/text-audit.json:19baru lolos jumlahkata, excerpt, pembuka, CTA, tag34, tanpa subjudul/bullet.
- qc/link-audit.json:34tautan,32HTTP200,2NU403denganarsipprimerutuh.
- qc/used-contact-1.jpg sampai6:294gambar terpakai171post7hari dilihat untuk adegan sama, bukan cuma duplikasi file.
- research/: sumber primer HTML/JSON/PDF yang dibaca.
- *-created.json: payload dan respons WordPress; fixfiqih/fixtj-replacement.json: penggantian foto.
- qc/frontend-final.json:20188foto baru tampil,20155masih404.

Tidak mengubah scheduler/default model/seri, tidak mengirim WA/email/DM.
