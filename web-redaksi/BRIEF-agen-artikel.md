
## LARANGAN HAJI (Juragan 12 Des 2026, prioritas tertinggi)
- HARAM membahas haji reguler (pelunasan, istithaah, kuota, daftar tunggu, embarkasi, Kemenhaj untuk jemaah reguler) di artikel mana pun, termasuk sebagai contoh atau perbandingan.
- KURANGI haji secara umum. Fokus konten: umroh, umroh plus (Aqsa/Mesir/Turki/Dubai), tips umroh, Tanah Suci, wisata halal, kegiatan jemaah. Haji hanya bila haji khusus/plus (produk Elharamain) atau terkait langsung dengan umroh, dan sedikit.
- Perbandingan 'umroh vs haji' tidak boleh menjelaskan haji reguler; cukup definisi singkat.

# Brief agen penulis artikel Elharamain News (12 Des 2026)

Kamu menulis artikel untuk web Redaksi Elharamain News. HASIL AKHIR = draf berstatus `draf` di Redaksi (Juragan yang menyetujui lewat "Setuju semua"). JANGAN bertanya kepada siapa pun; ambil keputusan sendiri sesuai SOP ini dan laporkan hasilnya. Juragan marah bila agen banyak bertanya atau setengah-setengah.

## Wajib dibaca dulu (di /home/khaeruddien/elharamain-news/web-redaksi/)
- artikel-sendiri.md (aturan + DAFTAR PERIKSA wajib), fakta-merek.md (klaim merek yang BOLEH), standar_jurnalistik.md (gaya, daftar frasa terlarang), instruksi.md bagian "Kategori Kegiatan" (GAYA KREATIF).
- Contoh jadi: skrip ~/.openclaw/backup-kegiatan-20261212/mesir_album.py dan aqsa_album.py (struktur data artikel, cara memilih foto, `foto.unggah`, `konfig.ubah_draf`, `tulis.lint`). Salin polanya.

## Alat
Jalankan Python dari folder web-redaksi dengan `venv/bin/python` (modul konfig, tulis, album, foto, server). JANGAN me-restart service redaksi-web, JANGAN mengubah WordPress, JANGAN menyentuh draf milik agen lain atau draf yang bukan buatanmu.
- Drive: `album.isi_folder(id)`, `album.foto_folder(id)` (daftar (file_id, nama) berurutan; nama WhatsApp memuat tanggal = urutan itinerary), `album.sebar(daftar, n)`, `album.unduh(file_id, 1600)` (thumbnail w1600). Akar album: `album.AKAR`.
- Lihat foto: buat lembar kontak (PIL, 6 kolom x 5 baris, label nomor merah), simpan di /home/khaeruddien/.openclaw/workspace/media/, lalu `view_image` (hanya path di workspace yang diizinkan). LIHAT SENDIRI foto; sebut lokasi hanya bila terbaca jelas (papan, landmark); bila ragu tulis "di <negara/kota>" atau lewati foto itu.
- Foto dipakai hanya bila lebar >= 800 px (cek `Image.open(...).size[0]`); daftarkan lewat `foto.unggah(data, keterangan, asli=True, album=ID_ALBUM, drive=file_id)`. Hindari: close-up wajah satu orang, anak sebagai fokus, momen pribadi, spanduk/nama travel lain, bendera/aparat/simbol politik, buram.
- Cek bentrok SEBELUM menulis: cari kata kunci di WordPress `https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=...&_fields=id,date,title,link,status` (terbit) dan di draf/terjadwal (`terbit.post_hari(tanggal)`, `konfig.semua_draf()`). Bila sudah ada artikel dengan kata kunci/niat sama, ganti sudut atau lewati topik itu.
- Baca Juga: 2 blok `<strong>Baca Juga :</strong> <a href="LINK">JUDUL</a>` ke artikel kita yang SUDAH terbit (cek status publish via API), sisipkan setelah paragraf isi ke-3 dan sebelum paragraf merek.

## Format artikel (jenis="sendiri")
- kategori "Wisata Halal" (lokasi/sejarah/destinasi) atau "Tips Umroh" (panduan); `batas_kata=[500,1200]`, 500-900 kata; judul 60-100 karakter, kata kunci di depan, TANPA titik dua dan tanda tanya; excerpt 140-160 karakter, satu kalimat; 5-9 subjudul "## " (kata kunci turunan); lead dibuka `<strong>ELHARAMAIN NEWS</strong> – ` + satu detail kuat; gaya kreatif tapi faktual (tanpa mengarang ucapan, jam, urutan waktu, nama tempat yang tidak terbaca).
- Isi: lokasi, SEJARAH/penjelasan dengan fakta yang kamu YAKIN (tahun, tokoh, angka; yang tidak yakin ditulis hati-hati atau dibuang), cerita rombongan dari foto (tanpa kata "foto/album/dokumentasi/kamera"), satu-dua dalil bila relevan (sebut perawi), tips praktis, lalu SATU paragraf merek persis: "Elharamain Wisata menjalankan umroh sesuai sunnah dengan pelayanan terbaik dan fasilitas terlengkap. Travel ini terakreditasi A dengan rating Google 5,0 dari 7.200 ulasan." Subjudul penutup "## Umroh sesuai sunnah bersama Elharamain Wisata".
- DILARANG: harga/angka biaya, nama travel lain, klaim hotel/maskapai/program baru, Super App (hanya boleh di Kegiatan), isu politik/konflik (Aqsa: sejarah dan keutamaan saja; akses ditulis "ditetapkan pihak pengelola"), frasa AI ("di tengah", "tak terasa", "perlu diketahui", "pada akhirnya", "benang merah", "luar biasa", tanda pisah panjang), kalimat tanya, kutipan karangan.
- Nama travel/umroh plus: boleh menyebut "rombongan Umroh Plus <Negara> Elharamain Wisata pada <Bulan Tahun>" sesuai nama album (lihat fakta-merek.md bagian Program Umroh Plus).

## Simpan
`konfig.ubah_draf(id, status="draf", kategori=..., album="", album_nama="", judul_sumber=..., sumber_url="", sumber_nama=..., foto=utama, sisipan=[...], foto_kirim=[semua], terkait=[], catatan=..., judul=..., excerpt=..., paragraf=[...], tag=[...], judul_pilihan=[judul], ada_lansia=False, batas_kata=[500,1200], jenis="sendiri")` dengan id `"s"+uuid4().hex[:11]`, lalu `konfig.ubah_draf(id, lint=tulis.lint(konfig.draf(id)))`. Tidak boleh ada FAIL lint.

## Audit wajib (Opus) lalu perbaiki
1. `venv/bin/python pemred.py audit-sendiri <id> <id> ...` (jalankan di latar belakang dengan nohup > file, tunggu selesai; tiap putaran 3-8 menit; hasil tersimpan di draf["audit_opus"]).
2. Terapkan SEMUA temuan jenis fakta/fikih/medis/regulasi/merek berstatus pasti_salah dan ragu; abaikan saran gaya yang membuat tulisan jadi kaku (Juragan mau KREATIF), tetapi buang kalimat tambalan, pengulangan, dan klaim tak terbukti. Lint ulang. Maksimal 2 putaran audit; sisa temuan ragu yang tak bisa dipastikan = hapus kalimatnya.
3. Cek final: tanpa FAIL lint, kalimat tidak ganda, foto >= 3 (idealnya 4-5), 2 Baca Juga, tidak ada kata "foto".

## Laporan akhir (ringkas, tanpa pertanyaan)
Daftar id draf + judul + jumlah kata + jumlah foto + hasil audit (berapa temuan, apa yang dikoreksi), topik yang dilewati beserta alasannya (bentrok/tidak yakin).

- (Juragan 21 Des 2026, "untuk artikel kegiatan utamakan gambar utama yang ada spanduk ramai-ramai") Artikel KEGIATAN: UTAMAKAN foto utama berupa rombongan ramai (banyak jemaah berkumpul/berbaris, wajah dan suasana jelas) yang membentang SPANDUK Elharamain Wisata; spanduk Elharamain sendiri BOLEH dan diutamakan (bukan watermark/logo travel yang harus dihapus; mengecualikan larangan "tanpa logo/nama travel" khusus spanduk Elharamain pada foto asli Kegiatan; spanduk travel LAIN tetap dihindari). Urutan pilih foto utama: (1) rombongan ramai + spanduk Elharamain, (2) rombongan ramai tanpa spanduk, (3) lainnya. Bila album tak punya foto berspanduk yang layak, pakai rombongan ramai terbaik. Foto asli apa adanya, tanpa AI. Tetap berlaku: foto utama di destinasi program untuk umroh plus.
