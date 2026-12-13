# BRIEF segarkan artikel terlaris (perintah Juragan 11 Des 2026: "bagaimana situs kita banyak yang baca")
Artikel-artikel ini sudah ramai dibaca dari Google. Tugasmu: SEGARKAN isinya dengan data terbaru agar tetap di peringkat atas, tanpa mengubah alamat (slug), kategori, tag, gambar utama, atau tanggal terbit.

Baca dulu: /home/khaeruddien/elharamain-news/rewrite-1211/BRIEF.md (aturan lengkap; ikuti semuanya) dan /home/khaeruddien/elharamain-news/rewrite-1211/SEO_BRIEF.md (struktur SEO). Aturan ringkas: tanpa nama media/ormas/travel lain, tanpa rujukan sumber di teks, tautan hanya ke situs resmi (1-3 pada nama lembaga), "Baca Juga" internal dari rewrite-1211/pool.json bila relevan, pejabat jabatan+nama lengkap, subjudul H2 boleh, jangan mengarang. Sumber bahan: haji.go.id (API https://haji.go.id/api/news?page=N&limit=20 dan /api/news/<slug>), kemenhaj, bpkh.go.id, haj.gov.sa, dan berita profesional yang terbaru.

LANGKAH PER ARTIKEL (id di batchmu):
1. Cadangkan: `cd /home/khaeruddien/elharamain-news && python3 backup/wp.py posts.get '{"id":ID,"context":"edit"}' > rewrite-1211/backup-refresh-ID.json`.
2. Baca isi sekarang dan catat angka/status yang sudah usang (mis. persentase pelunasan, jadwal tahap, kuota, jumlah jemaah, tanggal). Cari data TERBARU (per 11 Des 2026) di sumber resmi dan berita profesional; tiap angka beri keterangan tanggal ("per 10 Desember 2026").
3. Tulis ulang bagian yang usang dan tambahkan bagian baru yang menjawab pertanyaan pembaca yang masih terbuka (mis. "Apa langkah selanjutnya?" atau tanya-jawab ringkas) sehingga artikel lebih lengkap dari versi lama. Pertahankan struktur dan kata kunci yang membuatnya ramai. Panjang boleh bertambah (maks 900 kata). Paragraf pembuka berisi fakta terbaru. Jaga CTA penutup persis seperti aslinya.
4. Judul: boleh disegarkan dengan data terbaru (kata kunci utama tetap di depan), tanpa umpan, maksimal 100 karakter. Ringkasan (excerpt) 140-160 karakter. Slug JANGAN diubah.
5. Unggah `python3 backup/wp.py posts.update '{"id":ID,"title":..,"content":..,"excerpt":..}'` (muat JSON lewat python dari berkas; tulis hanya di folder kerjamu /tmp/refresh-<nama-unik>/). Jangan mengubah status, tanggal, kategori, tag, featured_media. Jangan menyentuh artikel lain.
6. Verifikasi dengan posts.get: tersimpan, blok seimbang, tanpa nama media, tautan hanya resmi/internal/WA.
Bila data terbaru tidak bisa ditemukan untuk suatu artikel, biarkan seperti semula dan catat alasannya.

LAPORAN AKHIR sangat ringkas: per id → judul lama→baru, apa yang diperbarui (3 butir), jumlah kata sebelum→sesudah. Jangan mengirim pesan ke siapa pun.
