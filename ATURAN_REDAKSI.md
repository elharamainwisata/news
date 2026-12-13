# Aturan Redaksi Elharamain News

Ringkasan aturan dari pemilik untuk artikel news.elharamainwisata.com. Aturan lengkap yang dijalankan routine ada di `routine/prompt_ronde_a.md` dan `routine/prompt_ronde_b.md`.

## Jadwal & routine

| Routine | Jadwal (WIB) | Isi |
|---|---|---|
| Ronde A | 01:00 (target selesai ≤ 03:00), terbit 07:00–13:40 (jeda 40 menit) | 11 artikel: 07:00 Umroh & Haji, 07:40 Berita, 08:20 Nusuk, 09:00 Fiqih, 09:40 Umroh & Haji, 10:20 Nusuk, 11:00 Kegiatan, 11:40 Media Arab, 12:20 Berita, 13:00 Umroh & Haji, 13:40 Dunia Islam. Berita paling segar diambil di ronde ini |
| Ronde B | 02:30 (target selesai ≤ 05:30), terbit 15:00–21:40 (jeda 40 menit) | 11 artikel: 15:00 Umroh & Haji, 15:40 Nusuk, 16:20 Berita, 17:00 Media Arab, 17:40 Nusuk, 18:20 Kegiatan, 19:00 Nusuk, 19:40 Sejarah Islam, 20:20 Umroh & Haji, 21:00 Berita, 21:40 Wisata Halal; topik berbeda dari Ronde A (Ronde A bisa masih berjalan: cek juga berkas kerja `ronde-a-MMDD`). Ditulis dini hari tetapi terbit sore–malam: utamakan topik tahan lama (tips/panduan Nusuk & HIMPUH, explainer umroh & haji plus, sejarah, wisata halal) dan berita yang tidak cepat basi; riset berita tetap 24–48 jam terakhir |
| Nusuk (perintah pemilik 2026-11-11) | ikut Ronde A (2) dan Ronde B (3) | **5 artikel/hari bersumber Nusuk** (Juragan 2 Des 2026: "Nusuk 8 kebanyakan, cukup 5 saja") (kategori Umroh & Haji 29), semua di slot grid 40 menit (tidak ada lagi slot tengah sejak 3 Des 2026): Ronde A 08:20, 10:20; Ronde B 15:40, 17:40, 19:00. **Total harian 22 artikel** (perintah Juragan 2 Des 2026, turun dari 30 → 25 → 22 untuk hemat token; Nusuk termasuk di dalamnya). Sumber: situs resmi nusuk.sa (Panduan Layanan `https://www.nusuk.sa/all-services` dan halaman `service-details/<id>`), akun resmi Instagram @mynusuk dan X Nusuk. nusuk.sa menolak curl/WebFetch; dibaca lewat Chrome desktop (halaman dirender di sisi server, bisa diambil dengan fetch dari dalam tab). Bila Chrome tidak tersedia: ambil dari liputan Arab News/SPA/Saudi Gazette/media Indonesia tentang Nusuk; bila tetap kurang, buat lebih sedikit dan laporkan, jangan mengarang. |
| Cadangan Ronde B | 05:30 | Cek 11 slot sore (15:00–21:40); berhenti bila sudah ≥ 9 post; bila Ronde B gagal, isi slot yang kosong. Bila lengkap, langsung berhenti |
| Laporan WA | 07:05 | Judul + link artikel kemarin ke grup WA redaksi (OneSender) |
| Pemimpin Redaksi (QC) | 06:30, 12:30 & 16:30 | 06:30 kroscek SEMUA 22 artikel terjadwal hari itu (Ronde A dan B) sebelum terbit; 12:30 & 16:30 memeriksa artikel baru/dipindah sejak cek terakhir dan mengunggah artikel yang sudah tayang ke Threads. Isi cek: sortir, nama travel lain, fakta vs sumber, kalimat salinan, gaya AI, gambar. Memperbaiki yang salah, menahan (draft) yang tidak layak, lalu melapor. Prompt: `routine/prompt_pemred.md` |

Komposisi harian 22 (perintah Juragan 2 Des 2026, berlaku 3 Des 2026; ±19:40 diturunkan dari 25 karena token sering habis sebelum waktunya): Umroh & Haji 5 (A3/B2), Nusuk 5 (A2/B3), Berita 4 (A2/B2), Media Arab 2 (A1/B1), Kegiatan 2 (A1/B1), Fiqih 1 (A), Dunia Islam 1 (A), Sejarah Islam 1 (B), Wisata Halal 1 (B) = A 11 + B 11. Tanya Jawab, Hikmah, dan Lifestyle Muslim tidak lagi masuk rotasi harian.

- Artikel dijadwalkan (status *future*), tidak pernah langsung *publish*.
- Tidak ada lagi caption media sosial.

## Sumber berita

1. **haji.go.id** (Kementerian Haji dan Umrah RI) – sumber resmi utama. ~~Minimal 5 dari 10 artikel kategori per ronde; usahakan 1–2 artikel per ronde dari situs provinsi.~~ **Mulai 20 Nov 2026:** hanya berita umrah, haji khusus/PIHK/PPIU, klarifikasi hoaks, atau kebijakan nasional besar; usahakan 3–5 dari 10 artikel kategori per ronde bila beritanya sesuai, tanpa memaksakan haji reguler. Termasuk ppid.haji.go.id dan **subdomain provinsi** (`dki.haji.go.id`, `jabar.haji.go.id`, `banten.haji.go.id`, dst.; prioritas DKI, Jabar, Banten) – situs provinsi hanya untuk berita umrah/haji khusus.
2. **BPKH** (bpkh.go.id) – dana haji, nilai manfaat, BPIH.
3. **Media Arab** (Arab News, SPA, haj.gov.sa, Nusuk, Saudi Gazette) – 2 artikel per hari (pagi 1, sore 1), kategori Umroh & Haji atau Dunia Islam sesuai isi.
4. **Instagram resmi**: @mediacenterhaji.ri (Media Center Haji) dan @gus.irfanyusuf (Menteri Haji dan Umrah).
5. Situs resmi lain: haj.gov.sa, spa.gov.sa, nusuk.sa, kemlu.go.id, moi.gov.sa, moh.gov.sa, kemkes.go.id.
   - **Nusuk (perintah pemilik 2026-11-11: banyak update terbaru, boleh jadi bahan berita):** fitur aplikasi, izin, Raudhah, layanan baru. Akses (dicek 11 Nov): nusuk.sa menolak WebFetch/curl (HTTP 406 "bot"); umrah.nusuk.sa terbaca tetapi hanya katalog paket. Ambil dari liputan Arab News, SPA, Saudi Gazette, haj.gov.sa, atau Chrome desktop bila tersedia. Tidak memecahkan captcha; fakta hanya dari yang terbaca. Tetap lolos sortir berita dan perhatikan: hajj.nusuk.sa tidak otomatis berlaku untuk jemaah Indonesia.
6. Media: Antara, Republika, Kompas, Detik, NU Online, MUI, Muhammadiyah, dll.

Semua fakta, angka, dan kutipan harus dari sumber yang benar-benar dibaca. Tidak boleh mengarang.

### Kebijakan topik: Haji Plus & Umroh diutamakan (perintah Juragan 19 Nov 2026, berlaku mulai 20 Nov 2026)
> "Kurangi artikel haji reguler karena kita haji plus, dan banyakin berita haji plus dan umroh."

1. **Prioritas topik**: (1) Haji Plus/Haji Khusus – PIHK, kuota khusus, pelunasan/BPIH khusus, regulasi Kemenhaj yang menyangkut haji khusus; (2) Umroh – regulasi Saudi/Kemenhaj, visa, Nusuk, Masjidil Haram/Nabawi, tips, kegiatan jemaah Elharamain.
2. **Haji reguler maksimal 1 artikel per hari** (Ronde A + B + Cadangan), hanya kebijakan nasional besar yang juga berdampak ke calon jemaah haji plus/umroh.
3. **Berita haji reguler tingkat daerah tidak diambil lagi** (Kemenhaj kabupaten/kota/Kanwil: manasik reguler, paspor/biometrik daerah, pelunasan reguler daerah, majelis taklim daerah, PLHUT daerah, sosialisasi/UMKM haji daerah, seremoni).
4. Sisa slot diisi berita Haji Plus dan Umroh; bila sumber sepi, boleh artikel edukasi/explainer haji plus & umroh yang faktanya terverifikasi (topik berbeda dari seri "Edukasi Haji Khusus 2027", tag 2115).
5. **Pemred** menahan (draft) artikel haji reguler daerah dan kelebihan artikel haji reguler di atas 1/hari. Seri "Edukasi Haji Khusus 2027" tetap berjalan sesuai jadwal.
6. **Tips Nusuk & HIMPUH** (perintah Juragan 19 Nov 2026 15:50: "isi saja tips-tips dari Nusuk dan HIMPUH") – sumber konten tips/panduan umroh & haji plus untuk mengisi slot Haji Plus & Umroh, terutama saat berita sepi.
   - **Nusuk** (platform resmi Kementerian Haji dan Umrah Arab Saudi): https://www.nusuk.sa (panduan layanan `/all-services`, `/service-details/<id>`), https://umrah.nusuk.sa, https://hajj.nusuk.sa, aplikasi Nusuk, Instagram @mynusuk, X Nusuk. www.nusuk.sa menolak bot (HTTP 406) – jangan diakali; pakai halaman yang terbaca atau liputan resmi (SPA, haj.gov.sa, Arab News).
   - **HIMPUH** (Himpunan Penyelenggara Umrah dan Haji Khusus): https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`). Ambil hanya tips/panduan & info regulasi; tanpa nama travel/anggota, kasus hukum, polemik, promosi.
   - Bentuk: artikel tips praktis (izin Raudhah via Nusuk, visa & aturan umrah terbaru, miqat, tawaf, kesehatan, perlengkapan, adab) **ditulis ulang dengan bahasa sendiri**, sebut sumber + **1 link keluar** ke halaman resmi. Fakta/aturan **wajib dicek tanggal berlakunya** (aturan Saudi sering berubah), tulis "per <bulan tahun>"; bila tanggal tidak jelas/bertentangan, gugurkan.
   - Topik tidak boleh dobel dengan artikel 14 hari terakhir, seri "Edukasi Haji Khusus 2027" (tag 2115), dan layanan Nusuk yang sudah ditulis.

### Sortir berita (perintah pemilik 2026-11-04)
Elharamain News adalah media milik travel, **bukan media bebas**, jadi setiap calon berita disortir dulu. Yang lolos hanya berita yang:
1. Bermanfaat dan relevan bagi jemaah/calon jemaah atau umat Islam Indonesia.
2. Bersumber resmi atau media kredibel, bukan rumor, unggahan viral tanpa konfirmasi, atau opini.
3. Membawa informasi baru, bukan pengulangan artikel 7 hari terakhir.
4. Aman bagi citra media: tanpa politik praktis, SARA, gosip, polemik antarormas/antartokoh, serangan kepada pemerintah Indonesia/Saudi, dan tanpa menyebut travel lain.
5. Bila negatif, punya nilai imbauan yang jelas bagi jemaah dan ditulis tenang.

Bila ragu, gugurkan. Laporan routine mencantumkan calon topik yang digugurkan beserta alasannya.

## Aturan gambar

### Gerbang gambar (ketat, perintah pemilik 2026-11-02)
Setiap gambar (foto utama dan sisipan) baru boleh dipasang bila lolos semua pemeriksaan ini. Bila satu gagal, gambar ditolak:
1. **Dilihat dulu**: tulis satu kalimat tentang apa yang benar-benar terlihat, bukan yang diharapkan dari nama file atau folder.
2. **Subjek sama dengan berita**: tokoh, masjid/tempat, objek, atau kegiatan yang diberitakan. "Masih satu kota" atau "nuansa Islami" tidak cukup.
3. **Identitas terbukti tertulis** di sumber foto (deskripsi Wikimedia, caption SPA/haji.go.id, nama subfolder Drive). Mirip saja tidak cukup.
4. **Nada sesuai**: berita negatif tanpa foto Elharamain, tanpa close-up wajah jemaah atau anak-anak.
5. **Mutu**: tidak buram, tanpa watermark media lain, crop rapi, dan bukan foto yang dipakai dalam 7 hari terakhir.
6. **Lisensi & kredit** sesuai aturan.

Bila ragu, anggap tidak cocok. Lebih baik tanpa gambar sisipan daripada gambar yang salah. **Audit akhir**: setelah semua artikel dibuat, setiap gambar diunduh ulang dari WordPress, dilihat, dan dicocokkan lagi dengan judul. Gambar yang tidak lolos diganti sebelum laporan, dan laporan mencantumkan hasil audit per gambar.

### Urutan pilihan gambar
1. Foto resmi haji.go.id (bila artikel dari rilisnya).
2. Foto asli Elharamain dari Google Drive – **hanya untuk berita positif/netral**.
3. Foto stok gratis: Pexels, Unsplash, Wikimedia CC0/Public Domain.
   - **Envato Elements** (akun Juragan, izin 30 Nov 2026; Lifetime Commercial License) boleh dipakai **tanpa kredit** di gambar. Unduhan dilakukan terkendali, satu per satu sesuai kebutuhan artikel (bukan unduh massal), dan setiap unduhan dicatat lisensinya (judul item, kontributor, ID item, tanggal, post tujuan) di `LISENSI.md` folder kerjanya. Contoh: post 20192 & 20208 (`perbaikan-gambar-1129/sumber-envato/LISENSI.md`).
4. Gambar AI – hanya bila tidak ada foto asli yang cocok.

### Wajib
- **Utamakan foto asli.** AI hanya pilihan terakhir.
- **Artikel Media Arab memakai foto SPA dari sumber beritanya**, di-crop 16:9 (logo SPA di pojok kiri atas ikut dipotong) dan diberi tulisan kecil "Foto: SPA" di pojok kanan bawah gambar. Foto Arab News hanya boleh dipakai bila kreditnya (SPA); foto dari AFP/Reuters/staf Arab News tidak dipakai (contoh: post 16564 museum Sirah Nabi, 2 Nov 2026).
- **Topik objek spesifik wajib tampil di foto.** Artikel tentang merpati, Zamzam, kiswah, museum, kereta Haramain, dll. harus memakai foto objek itu – bukan foto rombongan jemaah atau suasana umum Masjidil Haram hanya karena lokasinya sama (contoh keliru: artikel merpati Tanah Haram, 1 Nov 2026).
- **Masjid, tempat ibadah, dan landmark** (Masjidil Haram, Nabawi, Quba, Al-Azhar, Hagia Sophia, Jabal Rahmah, dll.) **tidak boleh AI** – wajib foto asli.
- **Tokoh penting** (mis. Imam Besar Masjidil Haram Syekh Abdurrahman As-Sudais, Raja Saudi, menteri, pejabat, ulama) **wajib foto asli tokoh itu yang baru dan relevan** (utamakan foto dari acara yang diberitakan; bukan foto lama bertahun-tahun). Urutan: (1) foto tanpa kredit (Wikimedia CC0/PD, Pexels/Unsplash, haji.go.id); (2) **foto resmi lembaga** (SPA, Presidensi Haramain, Kementerian Haji Saudi, dll.) dengan **kredit kecil di pojok kanan bawah gambar**, mis. "Foto: SPA". (3) **Wikimedia CC BY/BY-SA boleh**, dengan **kredit sangat kecil** (mis. "Foto: Ahmad/CC BY-SA", 13 px, transparan, pojok kanan bawah, tidak menutupi wajah) agar estetika gambar tetap terjaga (aturan pemilik 2026-11-02). Tidak boleh AI, foto orang lain yang mirip, foto media swasta, atau Instagram. Bila tidak ada, pakai foto asli tempat/acara terkait, tetap bukan AI. Contoh: foto utama post 16592 (As-Sudais, khutbah 9/10/2026).
- **Foto masjid harus memperlihatkan bangunan masjidnya** (foto utama dan sisipan), bukan hanya bagian atas seperti kubah, menara, atau atap. Bila hasil crop hanya menyisakan bagian atas, ganti foto atau pasang foto utuh (aturan pemilik 2026-11-01, contoh: post 16629 Masjid Quba).
- **Foto masjid wajib masjid yang diberitakan itu sendiri** – tidak boleh foto masjid lain atau suasana kota. Bila tidak ada foto bebas kredit, boleh foto Wikimedia CC BY/BY-SA atau foto resmi lembaga dengan kredit kecil yang pendek di pojok kanan bawah gambar (mis. "Foto: SPA", "Foto: Ahmad/CC BY-SA").
- **Berita negatif** (gagal berangkat, tidak lolos kesehatan, sakit/wafat, penipuan, deportasi, sanksi, keluhan layanan, dll.) **tidak boleh memakai foto Elharamain dalam bentuk apa pun**, agar pembaca tidak mengira jemaah/layanan Elharamain yang bermasalah. Pakai gambar ilustrasi. **ATURAN PEMILIK 2026-12-02: foto Elharamain BERSPANDUK BOLEH dipakai di berita aturan/pembinaan/kebijakan (mis. aturan izin PPIU, sertifikasi, imbauan cek legalitas yang bukan kasus), tetapi DILARANG di artikel yang memuat penipuan (kasus, korban, modus, satgas umrah ilegal, sanksi PPIU) baik foto utama maupun sisipan; artikel bermuatan penipuan tetap pakai ilustrasi/foto resmi lembaga.**
- **Gambar AI harus 99% seperti foto asli** (gaya foto dokumenter, kulit dan cahaya natural). Kalau terlihat buatan, buat ulang.
- **Caption gambar AI cukup "Ilustrasi"** – tanpa kata "AI".
- **Artikel internal (Kegiatan/tentang Elharamain): semua gambar hanya dari Google Drive Elharamain**. Tidak boleh gambar dari luar maupun ilustrasi AI (perintah pemilik 2026-11-05).
- **Artikel Kegiatan HANYA tentang KEGIATAN jemaah (ibadah, ziarah, tawaf, Raudhah, Jabal Rahmah, Quba, Uhud, wisata religi di lokasi), BUKAN keberangkatan** (perintah pemilik 2026-11-10): jangan pakai foto bandara/check-in/pesawat/pelepasan/manasik pra-berangkat/kopor, dan jangan sebut tanggal keberangkatan, bandara, maskapai, kepulangan, atau "berangkat dari ..." di judul maupun isi. Bila album didominasi foto keberangkatan, pilih album lain. **ATURAN PEMILIK 2026-11-11 (MENGGANTIKAN pengecualian spanduk 10 Nov & pola judul lama): TANGGAL KEBERANGKATAN DILARANG DITULIS di judul, isi, excerpt, caption, alt text, maupun teks link (termasuk link ke artikel Kegiatan lama). Sebut grup cukup dengan BULAN dan TAHUN keberangkatan, mis. "Group November 2026 Bronze" (bukan "Group 6 November"). Tanggal keberangkatan hanya boleh tampak di spanduk pada FOTO; jangan menyalin tulisan tanggal dari spanduk ke teks (tulis "spanduk bertuliskan nama grup"). Tanggal KEGIATAN (hari foto diambil) tetap boleh. Judul: "Group [Bulan Tahun] [Paket] [kegiatan utama]" atau "Jemaah Elharamain Wisata [kegiatan] ...".**
- **Ilustrasi AI harus sangat realistis dan sesuai artikel**: adegan menggambarkan tempat/kegiatan yang diberitakan, orangnya berwajah Indonesia/Melayu atau Arab sesuai latar. **Dilarang wajah bule/Barat** (perintah pemilik 2026-11-04).
- **Foto stok gratis dipasang tanpa kredit.** Foto yang lisensinya wajib kredit (Wikimedia CC BY / CC BY-SA) tidak dipakai, dan tidak boleh diedit untuk menghindari kredit.
- Foto Elharamain dari peristiwa/kegiatan yang diberitakan diberi caption "Foto: Dokumentasi Elharamain Wisata"; foto Elharamain yang hanya ilustrasi TANPA caption (tulisan "Foto ilustrasi: Dokumentasi Elharamain Wisata" dilarang, pemilik 2026-11-12); foto haji.go.id "Foto: Kementerian Haji dan Umrah RI".
- GAMBAR UTAMA ARTIKEL/SERI HAJI HARUS IDENTIK HAJI (pemilik 2026-11-26): wukuf Arafah/Jabal Rahmah, tenda Mina, Muzdalifah, jamarat, kawasan Masyair. Ka'bah/Masjidil Haram/tawaf TIDAK cukup karena bisa juga umroh (pemilik 07:57) — hanya cadangan terakhir sesuai aturan di bawah. JANGAN foto bandara, stasiun/kereta, hotel/lobi, penyambutan, makan bersama, selfie di masjid, atau Madinah — meski dari album haji. Pembaca harus langsung melihat "ini haji" dari gambar utama.
- GAMBAR UTAMA ARTIKEL HAJI = FOTO ROMBONGAN, MOMEN KHAS HAJI (ARMUZNA), SESUAI ISI ARTIKEL; BUKAN FOTO 1–2 ORANG/SELFIE (pemilik 2026-11-26 08:07). Urutan syarat: (1) rombongan/kelompok banyak orang; (2) momen yang tidak mungkin umroh — Arafah/wukuf, Jabal Rahmah, tenda Mina, Muzdalifah, jamarat, kawasan Masyair; foto rombongan di Masjidil Haram hanya bila tidak ada pilihan Masyair yang cocok dan alasannya dicatat; (3) cocok dengan isi (kesehatan/istithaah → rombongan lansia/perjalanan fisik; dokumen → rombongan berkartu identitas; rukun → wukuf/tawaf ifadah; khusus vs reguler → tenda berpendingin; kuota/cadangan → rombongan besar); (4) tajam, tanpa watermark, 16:9, tanpa caption, tidak dobel di seri maupun dengan gambar utama News 7 hari (bandingkan contact sheet `?w=240`; adegan sama dari sudut lain dihitung dobel). Foto album yang memuat spanduk/nama travel lain (mis. tenda bersebelahan) dilarang.
- GAMBAR UTAMA ARTIKEL FITUR/LAYANAN NUSUK (pemilik 2026-11-29 "Ya rubah harus sesuai sop"): foto jemaah generik di Haram/Nabawi DITOLAK. Pakai tangkapan layar ASLI fitur itu dari sumber resmi (App Store/Play Store penjual Ministry of Hajj and Umrah, @mynusuk, nusuk.sa, SPA), layar tidak diubah, ditempel besar (tinggi ponsel ±90% bingkai) di atas foto asli tempat terkait, 16:9, kredit kecil "Tangkapan layar: Aplikasi Nusuk". Identitas fitur harus terbukti tertulis (rilis resmi/teks layar). Bukan kartu teks/potongan PDF, bukan UI karangan/AI. Contoh: post 20194 media 20259 (layar tawaf Mutawif digital).
- STOK FOTO PASPOR RI MILIK JURAGAN (`stok/paspor/`, pemilik 2026-11-26): boleh dipakai tanpa kredit & tanpa caption sumber; hanya untuk artikel paspor/visa/dokumen haji-umroh sebagai gambar PELENGKAP di badan artikel, BUKAN gambar utama artikel haji. Jangan pernah menampilkan halaman biodata. Jangan pakai Garuda seolah logo kita/kesan resmi pemerintah. Foto sampul ada bekas selotip dekat tulisan → rapikan/crop dulu bila dipakai besar. Rincian berkas: `stok/paspor/README.md`.
- **Warna (pemilik 2026-11-26 08:03):** larangan kuning DICABUT. Foto: tidak ada batasan warna. Desain buatan redaksi (infografis, template, kartu, teks di gambar): warna utama tetap warna brand Elharamain — acuan yang terpakai di infografis resmi seri Haji Khusus 2027: biru navy (±#0B2D54) dengan biru muda & hijau-toska; kuning/emas hanya pendukung (aksen, ikon, garis), bukan latar atau warna dominan. Kode warna brand resmi belum tercatat di repo; bila Juragan memberi pedoman brand, itu yang menang.

### Jumlah & potongan gambar
- **Bila memungkinkan, 1–2 gambar tambahan di dalam artikel** selain foto utama (artikel Kegiatan: 2–3 foto dari album grup). Tidak dipaksakan bila tidak ada yang cocok.
- **Foto boleh dipotong asal tetap enak dilihat**: foto utama 16:9, foto sisipan tegak 4:5.
- Jemaah tetap jadi fokus – kepala dan tangan tidak terpotong, latar ikonik (kubah, menara, Ka'bah) tetap masuk.
- **Dilarang memotong sampai jemaah hilang** dan hanya tersisa kubah, menara, atau langit. Bila potongan merusak komposisi, pasang foto utuh.
- Setiap gambar dilihat dulu sebelum dipasang.

## Gaya tulisan
- **STANDAR BAKU (Juragan 8 Des 2026): `web-redaksi/standar_jurnalistik.md`.** Wajib untuk semua penulisan; bila berbeda dengan butir di bawah atau prompt ronde, standar itu yang menang.
- **Tulis seperti wartawan, bukan seperti AI** (perintah pemilik 2026-11-04). Sebelum menulis, baca 1–2 berita serupa di Kompas atau Detik dan tiru cara menulisnya (bukan menyalin isinya): lead langsung ke fakta inti, kalimat pendek, setiap paragraf membawa fakta, angka, nama, atau kutipan.
- **Dilarang ciri tulisan AI**: pembuka klise ("Di tengah...", "Dalam era..."), frasa pengisi ("Hal ini menunjukkan", "Perlu diketahui", "Tidak hanya... tetapi juga", "Secara keseluruhan", "Dengan demikian"), pertanyaan retoris, ajakan "mari", deretan tiga kata sifat, kata berlebihan ("luar biasa", "momen berharga", "langkah strategis"), paragraf yang mengulang atau ditutup petuah moral, dan tanda pisah panjang (—) di tengah kalimat.
- Draf dibaca ulang seperti redaktur Kompas/Detik sebelum dijadwalkan.
- Dibuka dengan **ELHARAMAIN NEWS –**, gaya berita lurus, Bahasa Indonesia baku.
- Subjudul H2 BOLEH (1-2 pada artikel 350+ kata, perintah Juragan 11 Des 2026), tanpa bullet; 450–600 kata (Sejarah 250–450, Tanya Jawab s.d. 700).
- Ditutup dengan tips praktis bagi calon jemaah, lalu CTA WhatsApp 6281287292422.
- **TANPA link ke situs luar** (perintah Juragan 11 Des 2026, menggantikan aturan 13 Nov "maksimal 1"): sumber resmi disebut namanya sebagai teks biasa. Yang boleh hanya link internal news.elharamainwisata.com, CTA WhatsApp, dan situs utama elharamainwisata.com.
- **TAUTAN RESMI BOLEH** (Juragan 11 Des 2026 15:34): link ke situs resmi lembaga (go.id, gov.sa, nusuk.sa; mis. cek izin travel) boleh 1-3 per artikel pada nama lembaga; link ke media, ormas, atau travel lain tetap dilarang.
- **TANPA rujukan sumber di teks** (perintah Juragan 11 Des 2026 09:55): tidak menulis "dikutip dari/berdasarkan rilis/laman/siaran pers X", domain, atau URL. Hanya pelaku pernyataan (pejabat/lembaga) dan dalil agama yang disebut. Fakta tetap dicek ke sumber resmi di belakang layar.
- **SUMBER BAHAN = jurnalistik profesional** (perintah Juragan 11 Des 2026 13:18, menggantikan "hanya sumber resmi"): tulis ULANG dari berita media profesional dan sumber resmi, dengan susunan dan kalimat sendiri; nama media tidak boleh muncul, tanpa tautan luar, tanpa rujukan sumber di teks.
- **Dilarang mengomentari travel lain** (perintah pemilik 2026-11-04): tidak menilai, mengkritik, menyindir, membandingkan, atau memuji biro travel umrah/haji lain. **Nama travel lain juga dilarang disebut sama sekali**, termasuk di berita penipuan atau pencabutan izin PPIU walau sumber resminya menyebut nama. Tulis "sebuah biro perjalanan" atau angkat imbauan umumnya saja; bila berita tidak bisa ditulis tanpa nama travel, jangan ditulis.
- **Jatah Threads (Juragan 5 Des 20:49):** maksimal 3 artikel per hari (dulu 7). Seri 11 Haji Khusus 2027 sudah selesai 11/11; pengecualiannya berakhir.
- **REVISI Threads (2026-12-02 ±20:00): (JURAGAN: "nantinya tidak perlu semua dijadikan Threads, takutnya seperti spam; cukup artikel yang potensi viralnya kuat, maksimal 7 artikel saja, boleh di bawah 7"): aturan 'SETIAP/SEMUA artikel diunggah ke Threads' di bawah DIGANTI. Unggah ke Threads HANYA artikel TAYANG yang berpotensi viral kuat, MAKSIMAL 3 ARTIKEL per hari (tiap artikel = 2 posting, satu per akun); boleh kurang dari 3, hari sepi boleh nol. Hitung jatah hari ini lewat Tebar list_posts (post Threads yang sudah terbit hari ini per akun), jangan melebihi 3. PILIH berdasar potensi viral (urut kuat): (1) aturan/kebijakan baru yang berdampak langsung ke jemaah umrah atau haji khusus (visa, izin, Nusuk/Raudhah, pelunasan, kuota, batas waktu); (2) peringatan penipuan/hoaks dan cara cek legalitas travel; (3) tips praktis yang banyak ditanyakan (tawaf, ihram, bawaan, kesehatan) dengan hook jelas; (4) kabar Haramain/Madinah yang menarik dan visual; (5) topik yang sedang ramai (hasil RISET TOPIK VIRAL). SKIP: berita seremonial/seminar/audiensi, kegiatan internal biasa, berita datar tanpa hook, topik yang mirip posting Threads hari ini, artikel haji reguler daerah. Bila ragu, jangan unggah. Satu-dua kalimat alasan pilih/lewat dicatat di elharamain-news/threads-MMDD/. Bentuk posting (dua akun, teks unik, infografis, topic_tag, verifikasi) TIDAK berubah. Kegiatan Threads 3 artikel uji 2 Des (20588, 20597, 20595) sudah terlanjur; jangan ulang.**
- **Unggah ke Threads** (perintah pemilik 2026-12-02): setiap artikel yang SUDAH TAYANG diunggah ke Threads lewat Tebar, DUA akun: `elharamainnews` (id dc02f2af-b254-472e-bc37-183852dff7bc) dan `newselharamainwisata` (id 107e6490-6f1d-4629-8ef5-1330c587ff7e); teks utas WAJIB UNIK per akun (Juragan 2 Des 11:43: sudut/pembuka/penutup berbeda, bukan sekadar tukar 1–2 kata, link sama); utas artikel HAJI wajib bertopik haji dari pembuka sampai penutup (Juragan 2 Des 11:47), bukan umrah/paket umum; setiap posting WAJIB memakai gambar infografis image_generate sesuai `routine/infografis-threads.md` (Juragan 2 Des 13:24/13:29): lihat & cocokkan teks/angka dengan artikel, dua gambar berbeda untuk dua akun, unggah bersama teks, verifikasi get_post; setiap posting WAJIB berisi threads.topic_tag relevan (Juragan 2 Des 13:35; tag PENDEK & umum: "haji", "umrah", "madinah", "makkah"; tanpa titik/&/@); artikel data/pengumuman ditutup baris "Sumber: <lembaga>, <tanggal>", cek di get_post: judul + satu kalimat ringkas (tanpa angka yang tidak ada di artikel) + link. Cek tayang di WordPress dulu, cek dobel per akun (list_posts), verifikasi get_post. Tidak untuk draf/terjadwal. Detail: `routine/prompt_pemred.md` (TAMBAHAN 2 Des).

## DOKUMENTASI ELHARAMAIN WISATA = FOTO ASLI (Juragan 3 Des 07:28-08:03; final 08:03: "Haji pakai asli jika itu kegiatan elharamainwisata seperti umroh")
- Kegiatan/perjalanan/keberangkatan jemaah Elharamain Wisata, UMRAH maupun HAJI (termasuk artikel Kegiatan kategori 24): WAJIB foto jemaah asli dari artikel/Drive Elharamain. DILARANG infografis, ilustrasi, atau gambar AI. Menggantikan kewajiban infografis dan pesan job yang menyebut infografis.
- Dua akun = dua foto asli berbeda; lihat dulu, cocokkan dengan teks. Unggah URL gagal -> unduh lalu create_upload_link. Tidak ada foto asli = jangan diposting, lapor.
- Konten haji yang BUKAN dokumentasi kegiatan (berita, aturan, jadwal, data pelunasan/kuota, termasuk SERI 11 ARTIKEL HAJI KHUSUS) tetap INFOGRAFIS. Berita dan kajian lain juga tetap infografis.


- **ATURAN GAMBAR (Juragan 12 Des 2026): lihat `ATURAN_GAMBAR.md` (kecocokan judul-gambar, tanpa gambar berulang 7 hari, urutan sumber foto nyata -> remake ChatGPT, kredit kecil di gambar, audit).**

- (Juragan 13 Des 2026) Artikel Kegiatan/umum: sebut rombongan secara umum ('rombongan Elharamain Wisata'); jangan menyebut program seperti 'Umroh Plus Mesir/Turki'.
