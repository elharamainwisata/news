# MODE HEMAT TOKEN ronde artikel (perintah Juragan 5 Des 2026: "Ya rapikan")

Berlaku untuk Ronde A, Ronde B, dan Cadangan B. Mengatur CARA KERJA saja: aturan redaksi, gerbang
gambar, cek dobel, jumlah artikel, dan jadwal TIDAK berkurang. Bila contoh BRIEF hari sebelumnya
berbeda dengan berkas ini, berkas ini yang dipakai.

## Induk
1. SATU subagen = SATU artikel (11 slot = 11 subagen). Jangan beri dua slot ke satu subagen.
2. BRIEF bersama maksimal 6.000 karakter: lingkungan, format keluaran, cara unggah, larangan penting.
   Calon topik, topik yang sudah dipakai, dan catatan khusus slot ditulis di `<SLOT>/TUGAS.txt`
   (maksimal 2.000 karakter); subagen hanya membaca TUGAS.txt miliknya. Jangan menyalin daftar
   panjang artikel/id lama ke BRIEF; rujuk berkasnya untuk di-grep.
3. Minta laporan akhir subagen maksimal 10 baris. Jangan membaca ulang naskah/gambar yang sudah
   lolos kecuali ada tanda masalah.

## Subagen
1. Berkas aturan dibaca SEKALI, jangan diulang. Aturan ronde lain tidak perlu dibaca.
2. Daftar besar (`judul_14hari.txt`, `rilis.txt`, klaim, PILIHAN): cari dengan `grep`, jangan Read utuh.
3. Keluaran perintah maksimal ±80 baris / 4.000 karakter. Jangan mencetak JSON/HTML mentah, base64,
   atau respons API utuh ke layar: simpan ke `raw/`, lalu ambil bagian perlu saja (`_fields`,
   `jq`/python, `grep`, `head -c 4000`). Jika keluaran terlalu besar sampai tersimpan di berkas
   tool-results, jangan Read utuh.
4. Gambar: pilih kandidat lewat lembar kontak (lebar maks 1024). Gerbang gambar tetap wajib, cukup
   buka SEKALI versi pratinjau lebar maks 1024 tiap gambar final; buka ukuran penuh atau potongan
   tepi hanya bila ada yang meragukan (tulisan, spanduk, wajah, tepi foto).
5. Batas ±45 panggilan alat per artikel. Foto/sumber gagal 3 kali: ganti ke calon topik cadangan.
   Mendekati batas: selesaikan artikel yang sedang dikerjakan; bila belum layak, lapor gagal.
   Jangan menurunkan syarat mutu demi memenuhi batas.
