# Web Ruang Redaksi Elharamain News — spek (disetujui Juragan 7 Des 2026)

Tujuan: riset, draf, edit, dan tombol **Setuju** di satu web; setelah Setuju artikel terjadwal di
news.elharamainwisata.com. Juragan tidak perlu membuka WordPress. Hemat: AI hanya untuk menulis.

## Teknis
- Folder: `/home/khaeruddien/elharamain-news/web-redaksi/`. Data di `data/` (tambahkan ke `.gitignore`).
- Server Python sederhana (stdlib), tampilan utama untuk HP (iPhone), bahasa Indonesia.
- Dengarkan HANYA di 127.0.0.1 dan IP Tailscale mesin ini (`tailscale ip -4`), port bebas (mis. 8787). POST wajib cek Origin/Host.
- Claude lewat SDK resmi `anthropic` (venv di folder ini). Sebelum menulis kode API, muat skill `claude-api` dan baca
  python/claude-api README + batches. Model `claude-sonnet-5-5` (perintah Juragan: Sonnet, jangan Opus).
  Mode antrean (Message Batches, diskon 50%) untuk produksi; mode langsung untuk uji. Prompt caching pada instruksi tetap,
  effort rendah/sedang, keluaran terstruktur, tangani `refusal`.
- Catat pemakaian & biaya tiap panggilan; berhenti bila melewati `BATAS_BIAYA_USD` sebulan (default 30). Tampilkan biaya di web.
- Kunci di `~/.config/elharamain-news/api-backup.env` (chmod 600): ANTHROPIC_API_KEY, WP_NEWS_USER, WP_NEWS_PASS (Application Password),
  BATAS_BIAYA_USD. Halaman **Pengaturan** untuk mengisinya, hanya dari 127.0.0.1, isian tersamar, nilai tidak pernah ditampilkan/di-log.

## Halaman
1. **Riset** (tanpa AI): kumpulkan judul 24-36 jam terakhir dari umpan penerbit + Google News RSS, hanya domain di `../routine/allowlist.txt`.
   PENTING: tautan Google News adalah pengalihan; pastikan URL sumber yang disimpan benar-benar bisa diambil teksnya (utamakan RSS penerbit).
   Buang judul kembar dan topik yang sudah terbit 30 hari terakhir (API publik WordPress.com situs 257737206).
   Pra-centang 25 sesuai komposisi: Umroh & Haji 7, Nusuk 5, Berita 5, Media Arab 2, Kegiatan 2, Fiqih 1, Dunia Islam 1,
   Sejarah Islam 1, Wisata Halal 1. Kegiatan (jemaah Elharamain) tidak diriset: slot diisi manual. Juragan bisa ganti centang.
2. **Draf**: skrip mengambil teks sumber, Claude menulis ulang. Ringkas aturan dari `../ATURAN_REDAKSI.md` jadi instruksi tetap
   (< 3.000 token): bukan salinan, fakta hanya dari sumber, tanpa nama travel lain, gaya Elharamain News. Jalankan `../tools/lint_artikel.py`
   dan tampilkan peringatannya. Kegiatan = foto asli. Foto: dari stok yang sudah ada di repo (bukan foto situs sumber); bisa ganti/unggah di web;
   jangan pakai gambar yang tidak jelas haknya. Tanpa foto = tandai, jangan bisa disetujui.
3. **Redaksi**: daftar draf, pratinjau, edit judul/isi, tautan sumber, Setuju / Tolak / Setuju semua. Setuju → unggah ke WordPress
   (pakai/ perluas `../backup/wp.py`) berstatus `future` pada slot besok 07:00-23:00 tiap 40 menit, tanpa menabrak jadwal yang ada.
   TIDAK ADA yang terkirim ke WordPress sebelum tombol Setuju. Cegah dobel kirim.

## Batas
- Jangan pasang/ubah cron, systemd, atau automation. Jalankan server manual (setsid nohup) dan tulis perintahnya di laporan.
- Jangan menulis ke WordPress, kirim WA, atau Threads saat membangun/menguji. Jangan panggil API berbayar (kunci masih kosong): uji jalur tulis dengan tiruan.
- Jangan git push (repo publik; main lokal tidak boleh didorong). Jangan ubah artikel/aturan lama.

## Verifikasi & laporan
- Uji: riset live (hitung hasil per kategori, cek 5 URL sumber benar-benar bisa diambil), halaman terbuka lewat curl di kedua alamat,
  alur draf→edit→setuju dengan API & WordPress tiruan, jadwal slot benar, rahasia tidak bocor di halaman/log.
- Tulis `LAPORAN.md` (apa yang jadi, alamat, cara menjalankan, yang belum diuji, keterbatasan) — laporan inilah yang dibaca Bos.
