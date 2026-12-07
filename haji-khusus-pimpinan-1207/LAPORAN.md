# 4 artikel haji khusus dari pimpinan (permintaan Juragan 7 Des 14:18)

**Status akhir 7 Des 15:12 (Bos):** infografis dibuat dengan `buat_infografis.py`, terpasang (media 21284-21287), keempat post dijadwalkan 17:20, 17:40, 18:00, 18:40; disetujui Juragan 15:17 dan laporan terkirim ke grup WA redaksi. Bagian di bawah adalah catatan agen News sebelum infografis dibuat.


Status 7 Des ±15:05: 4 DRAF lengkap (foto utama, komentar buka + moderasi situs aktif), infografis BELUM ada
(image_generate gagal 4/4: OpenAI HTTP 429 usage_limit_reached, 14:51). Belum dijadwalkan.

| Post | Jam rencana | Judul | Foto utama (media / indeks album HAJJ 1447) |
|---|---|---|---|
| 21279 | 17:20 | Update Haji Khusus 2027: Kuota Masih Sisa, Pelunasan Tahap 2 Segera Dibuka | 21275 / 404 |
| 21280 | 17:40 | Apa Itu Jamaah Cadangan Haji Khusus? Ini Peluang dan Cara Cek Nomor Porsi | 21276 / 450 |
| 21281 | 18:00 | 5 Persiapan Penting Selama Menunggu Panggilan Haji | 21277 / 454 |
| 21282 | 18:40 | Menunggu Panggilan ke Baitullah, Jadikan Masa Tunggu Bekal Menuju Haji Mabrur | 21278 / 460 |

## Verifikasi angka (7 Des ±14:45)
Dashboard Pelunasan Haji Khusus 1448H (dashboard.haji.go.id/dashboard/embed/76): lunas 13.203 (79,67%), non-cadangan 5.753,
cadangan 7.450, dipanggil 33.240 (jumlah tabel istithaah), belum lunas 20.037, kuota di dashboard 16.573 (sisa 3.370).
Jadwal (tahap 1 6 Nov–5 Des, tahap 2 10–16 Des, paling lambat 7 Jan 2027): rilis haji.go.id "kemenhaj-perbarui-daftar-jemaah-haji-khusus-berhak-lunas...".
Kuota nasional 17.680: Antara/Menhaj (post 20407).

## Cara menyelesaikan
Per gambar: image_generate (openai/gpt-image-2, 4:5, high) -> lihat & cocokkan teks/angka ->
`python3 routine/infografis-threads/tempel_logo.py in.png out.png` -> lihat lagi -> unggah -> sisipkan blok gambar ->
ubah status ke future (jam di tabel; bila jam sudah lewat, geser jeda 20 menit, hindari 18:20).
Posisi sisip: 21279 sebelum "Semoga Allah memudahkan..."; 21280 sebelum "Kalau Bapak/Ibu lupa...";
21281 sebelum "Jangan sampai sudah dipanggil..."; 21282 sebelum "Ingatlah, setiap hari...".

## Teks infografis
Gaya umum (semua): infografis vektor datar, banner judul navy aksen emas kiri atas, siluet Ka'bah & menara jam kanan atas,
latar putih-krem, kotak catatan krem-oranye, footer pita navy kosong di tengah (>=10% tinggi) + ikon petugas ramah di kiri,
tanpa logo (ditempel sesudahnya), tanpa teks/angka lain.

1) 21279. Judul: "Update Pelunasan Haji Khusus 2027". Sub: "Data Kemenhaj per 7 Desember 2026".
   Kartu: (1) "13.203 jamaah sudah lunas" / "79,7% dari kuota pelunasan"; (2) "Sisa 3.370 kursi" / "Kuota pelunasan 16.573";
   (3) "Pelunasan Tahap 2" / "10–16 Desember 2026"; (4) "Pengisian sisa kuota" / "Paling lambat 7 Januari 2027".
   Catatan Penting!: "Pelunasan atau status cadangan belum otomatis menjamin berangkat 2027."
2) 21280. Judul: "Apa Itu Jamaah Cadangan?". Sub: "Haji Khusus 2027 · data per 7 Desember 2026".
   Kartu "Kuota Utama": "Nomor porsi masuk urutan berangkat tahun itu". Kartu "Cadangan": "Urutan berikutnya, mengisi kursi yang tidak dilunasi".
   Panel "Sudah melunasi": "7.450" Cadangan, "5.753" Kuota utama. Panel "Cek nomor porsi": "haji.go.id/estimasi-keberangkatan".
   Catatan Penting!: "Melunasi sebagai cadangan belum otomatis menjamin berangkat 2027."
3) 21281. Judul: "5 Persiapan Menunggu Panggilan Haji".
   Pos: "Cek nomor porsi berkala"; "Siapkan dana pelunasan"; "Pastikan paspor masih berlaku"; "Jaga kesehatan dan istithaah"; "Lengkapi dokumen".
   Catatan Penting!: "Jangan sampai sudah dipanggil, tapi terlewat karena belum siap."
4) 21282. Judul: "Bekal Menunggu Panggilan ke Baitullah".
   Kartu: "Luruskan niat"; "Pelajari manasik"; "Perbanyak doa"; "Selesaikan urusan dengan sesama"; "Biasakan ibadah harian"; "Jaga kesehatan".
   Kutipan: "Haji mabrur tidak ada balasan baginya kecuali surga." (HR. Bukhari & Muslim)
