# Infografis untuk posting Threads (perintah Juragan 2 Des 2026 13:24; gaya disetujui 13:29 "Ok lanjutkan")

JUMLAH POSTING DIBATASI (Juragan 2 Des ±20:00): hanya artikel berpotensi viral, maks 3 artikel/hari (Juragan 5 Des) (lihat prompt_pemred.md). Setiap posting Threads (akun elharamainnews & newselharamainwisata) memakai SATU gambar infografis dari artikelnya.
- Referensi gaya Juragan: `infografis-threads/referensi-juragan-prosedur-kuota.jpg`
- Contoh hasil yang DISETUJUI: `infografis-threads/contoh-disetujui-pelunasan-63persen.png`

## DOKUMENTASI ELHARAMAIN WISATA = FOTO ASLI (Juragan 3 Des 07:28-08:03; final 08:03: "Haji pakai asli jika itu kegiatan elharamainwisata seperti umroh")
- Kegiatan/perjalanan/keberangkatan jemaah Elharamain Wisata, UMRAH maupun HAJI (termasuk artikel Kegiatan kategori 24): WAJIB foto jemaah asli dari artikel/Drive Elharamain. DILARANG infografis, ilustrasi, atau gambar AI. Menggantikan kewajiban infografis dan pesan job yang menyebut infografis.
- Dua akun = dua foto asli berbeda; lihat dulu, cocokkan dengan teks. Unggah URL gagal -> unduh lalu create_upload_link. Tidak ada foto asli = jangan diposting, lapor.
- Konten haji yang BUKAN dokumentasi kegiatan (berita, aturan, jadwal, data pelunasan/kuota, termasuk SERI 11 ARTIKEL HAJI KHUSUS) tetap INFOGRAFIS. Berita dan kajian lain juga tetap infografis.

## LOGO ELHARAMAIN NEWS di gambar (Juragan 4 Des 16:24: "Bagus di gambar ada logo news elharamainwisata")
- Setiap infografis baru WAJIB berlogo resmi. JANGAN minta image_generate menggambar logo. Setelah gambar lolos cek, tempel logo asli:
  `python3 /home/khaeruddien/elharamain-news/routine/infografis-threads/tempel_logo.py masukan.png keluaran.png`
- Berlaku juga untuk infografis artikel yang dipakai ulang di Threads. Logo masuk DI DALAM gambar (Juragan 4 Des 16:26), lencana putih tengah bawah, ukuran gambar tetap. LIHAT berkas keluaran sebelum unggah: logo ada dan tidak menutupi teks/angka. Bila menutupi, buat ulang gambar dengan footer kosong lebih tinggi.
- Posting yang sudah tayang tidak diubah. Foto asli dokumentasi tidak termasuk aturan ini.

## Cara membuat
1. Tool `image_generate` (model openai/gpt-image-2, aspectRatio 4:5, quality high). Satu panggilan per gambar; tunggu selesai, jangan panggil ulang untuk permintaan yang sama.
2. Prompt (isi bagian kurung dari artikel): "Infografis berbahasa Indonesia, ilustrasi vektor datar ramah, kartu bersudut membulat dengan nomor bulat emas, panah antar kartu, banner judul biru navy dengan aksen emas di kiri atas, siluet Ka'bah dan menara jam Makkah di pojok kanan atas, latar putih-krem bersih, kotak 'Catatan Penting' krem-oranye di bawah. Warna utama biru navy, emas pendukung. Semua teks Indonesia, besar, jelas, dieja persis seperti di bawah, tanpa teks lain dan tanpa logo travel. JUDUL banner: [judul pendek]. Sub-judul kecil: [sumber/tanggal data]. 3-4 kartu angka/langkah: [teks persis]. Kotak 'Catatan Penting!': [satu kalimat]. Footer: pita biru navy polos setinggi minimal 8% di paling bawah, bagian tengahnya kosong tanpa teks, ikon petugas ramah berseragam biru di kiri, tanpa tulisan nama media dan tanpa logo (logo asli ditempel sesudahnya). Jangan menambah angka lain."
3. Isi: HANYA fakta/angka yang ada di artikel. Teks pendek (judul + 3-4 kartu + 1 catatan). Artikel non-haji: ganti siluet Makkah dengan ikon sesuai topik (Madinah/ibadah/dll) tetap navy-emas.
4. WAJIB LIHAT gambar hasil: cocokkan setiap kata dan angka dengan artikel (ejaan, angka, tanggal). Salah satu saja salah -> buat ulang. Tidak ada nama travel lain.
5. DUA akun = DUA gambar berbeda (susunan kartu/sudut/ikon berbeda), dengan teks utas unik per akun (aturan lama tetap).
6. Unggah ke Tebar bersama teks (media lokal: create_upload_link/open_media_upload sesuai instruksi Tebar), verifikasi get_post tayang dan media terpasang.
7. Artikel hanya diposting setelah TAYANG; draf/terjadwal tidak diposting.

## TOPIK (topic tag) WAJIB di setiap posting Threads (Juragan 2 Des 13:35: "setiap post thread harus ada topik biar tau orang-orang")
- Isi opsi Tebar `threads.topic_tag` di SETIAP create_post (satu tag per posting, maks 50 karakter, tanpa titik "." dan tanpa "&"/"@").
- Pilih tag sesuai topik artikel, singkat dan umum dicari: haji -> "haji"; umrah -> "umrah"; Madinah -> "madinah"; Makkah -> "makkah" (pendek, lihat penyesuaian di bawah); dll. Artikel haji WAJIB bertag haji.
- Dua akun boleh memakai tag sama atau berbeda, tetapi harus relevan. Verifikasi dengan get_post bahwa topic tag terpasang (options.topic_tag).

## Penyesuaian dari contoh Juragan (13:36, posting nabawigroup "> haji")
- Tag dibuat PENDEK dan umum seperti contoh: berita haji -> "haji"; berita umrah -> "umrah"; Madinah -> "madinah"; Makkah -> "makkah". Jangan frasa panjang (ganti contoh "Haji Khusus 2027" di atas menjadi "haji").
- Artikel berbasis data/pengumuman: tutup teks utas dengan satu baris "Sumber: <lembaga>, <tanggal>" (hanya sumber yang memang ada di artikel).
