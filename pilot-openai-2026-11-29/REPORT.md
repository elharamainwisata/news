# Pilot artikel OpenAI — 29 November 2026

## Hasil nyata
Dua draf artikel lengkap ditulis dalam run OpenAI/Codex ini, setelah pemeriksaan sumber dan WordPress live. **HANYA LOKAL:** tidak ada post/media dibuat/diubah, tidak ada publish/schedule, tidak ada push atau pesan eksternal, tidak ada perubahan model default/config/scheduler/automation.

Buka **index.html** untuk memilih preview lokal. Setiap folder memiliki **article.json**, **content.html** (blok Gutenberg dengan src foto lokal), **review.html** (foto utama + isi), satu foto utama 16:9 dan satu sisipan mendekati 4:5. Metadata SEO, tag existing, kategori dan status aset dicatat di article.json. Berkas ini **bukan payload siap langsung diunggah**: status local_draft, slot null, dan ready_for_wordpress false.

| Artikel | Ringkasan | Kata | Kategori | Tag existing | Foto |
|---|---|---:|---|---|---|
| **Masjid Nabawi Pisahkan Jalur Jemaah, Akses Tim Medis dan Petugas Dijaga Terbuka** | Rilis baru 28 Nov tentang pemisahan lintasan, batas area salat dan akses petugas; disertai konteks pintu serta pendampingan lansia dari panduan resmi Saudi | 453 termasuk CTA | 29 Umroh & Haji, UMROH, non-sensitif | 34, 231, 240, 1501 | 2 foto asli SPA |
| **Produksi Kurma Wilayah Madinah Capai 402.500 Ton, Naik 16 Persen pada 2025** | Data regional baru 28 Nov: produksi, pertumbuhan, pohon dan pangsa nasional; tips membeli oleh-oleh tanpa klaim harga | 455 termasuk CTA | 25 Dunia islam, LAIN, non-sensitif | 34, 145, 146, 240 | 2 foto asli SPA |

### Path utama
- 01-nabawi/article.json
- 01-nabawi/content.html
- 01-nabawi/review.html
- 02-kurma-madinah/article.json
- 02-kurma-madinah/content.html
- 02-kurma-madinah/review.html
- SOURCES.md — peta fakta, URL sumber lengkap dan batas konfirmasi.
- validation.json — hasil hitung panjang, link, struktur dan frasa terlarang.

## Mengapa bukan dua paket lama?
Dua article.json tertunda benar-benar ditemukan di ronde-b-1128/1540 dan /1700. Namun saat pilot memeriksa WordPress, keduanya **SUDAH ADA**:
- BPKH Platinum → **20154**, future, **29 Nov 10:20 WIB**.
- Layanan Jumat Masjidil Haram → **20155**, future, **29 Nov 11:40 WIB**.

Isi WP dibaca untuk memastikan bukan judul yang kebetulan mirip. Bukti tersimpan di research/wp-post-20154.json dan wp-post-20155.json. Tidak dibuat salinan baru, tidak disentuh status/isinya.

Pemeriksaan 4 halaman posts-list mencakup **328 post publish/future/draft bertanggal sejak 15 November**, lebih dari rentang 14 hari. Arsip judul/ID/status: research/wp-posts-14days.json. Dua rilis pengganti berbeda dari paket lama dan dari satu sama lain.

### Duplikasi pengganti
- **Nabawi:** fokus baru adalah pemisahan jalur jemaah dan akses petugas di MASJID NABAWI (SPA 28 Nov N2738292). Bukan layanan Jumat MASJIDIL HARAM (20155), bukan kendaraan listrik Haram (19921), dan bukan pembangunan jalur kawasan hotel 19.000 m² Madinah (19068). Artikel lama 19068 dibaca penuh dan ditautkan sebagai konteks yang dibedakan.
- **Kurma Madinah:** artikel 19378 tanggal 23 Nov dibaca penuh. Ia membahas produksi NASIONAL, Khalas, perdagangan dan tradisi AlUla, **tidak** memuat angka regional baru 402.500 ton, 8,2 juta pohon, 19,5%, 21,6%, pertumbuhan 16% dan peringkat ketiga Madinah. Pengganti memakai rilis lain bertanggal 28 Nov N2738506 dan lead regional baru. Angka nasional hanya konteks dengan link balik, bukan didaur ulang sebagai berita baru.
- Relevansi kurma untuk jemaah: oleh-oleh dan pengenalan produk daerah. Ini kategori Dunia islam, bukan kebijakan Haji Plus. Bos tetap perlu menilai proporsi kategori saat hendak memasukkannya ke ronde; pilot ini tidak mengisi slot ronde.

## Calon yang digugurkan/disisihkan
Untuk kedua slot diperiksa lebih dari dua calon:
1. BPKH ASRRAT — duplikat 20154.
2. Layanan Jumat Haram — duplikat 20155.
3. SPA N2737638 jalur 19.000 m² Madinah — fakta yang sama sudah di 19068; digugurkan.
4. SPA N2738152 As-Suqya — sejarah dan pemugaran sudah dimuat 19232 pada 22 Nov; digugurkan.
5. Kemenhaj Riau efisiensi biaya operasional — kegiatan haji reguler daerah, tidak sesuai prioritas; digugurkan.
6. Rapimtas pusat — rilis/peristiwa sudah dipakai di 20038; tidak dipecah menjadi artikel baru.
7. SPA berita militer/serangan — disaring di pemilihan, tidak digunakan.
8. SPA N2737643 kunjungan pabrik mawar Thaif — sangat singkat, dominan seremoni dan sudah ada liputan rute wisata Thaif; disisihkan.
9. SPA N2738292 dipilih untuk slot 1; N2738506 dipilih untuk slot 2 dengan pembeda data regional di atas.

## Audit aset lokal
Semua foto berasal dari **API resmi SPA, rilis yang sama dengan artikel**, bukan hasil pencarian gambar/media swasta/AI. Bukti caption dan URL asli, sha256, dimensi, deskripsi yang benar-benar terlihat, dan crop disimpan per foto di article.json.

| File | Yang tampak | Bukti identitas | Hasil |
|---|---|---|---|
| 01-nabawi/utama-pengaturan-jalur-jemaah-nabawi.jpg | Petugas berompi, pembatas hijau, jemaah dan pelataran beratap payung | N2738292 / M11337036, caption resmi menyebut Prophet's Mosque | LOLOS LOKAL setelah revisi crop |
| 01-nabawi/sisipan-koridor-masjid-nabawi.jpg | Jemaah berjalan di koridor bertiang dan berkaligrafi | N2738292 / M11337034 | LOLOS LOKAL |
| 02-kurma-madinah/utama-pasar-kurma-madinah.jpg | Wadah kurma aneka warna di lapak beratap, orang di latar | N2738506 / M11339389, caption resmi menyebut produksi kurma Wilayah Madinah | LOLOS LOKAL setelah revisi crop |
| 02-kurma-madinah/sisipan-pohon-kurma-madinah.jpg | Tandan kurma berbalut jaring hijau pada pohon | N2738506 / M11339386 | LOLOS LOKAL |

- **Gerbang relevansi/identitas/nada/mutu/kredit:** empat final dilihat satu per satu. Crop awal masih menyisakan logo SPA pada dua foto utama, maka **ditolak dan dipotong ulang**. Final dilihat ulang: logo hilang, kredit kecil “Foto: SPA” kanan bawah, subjek pokok tetap utuh, bukan close-up wajah.
- **Duplikasi gambar:** 341 thumbnail media yang diunggah 22–29 Nov diunduh dan ditinjau lewat **9 contact sheet**; tidak ditemukan gambar/adegan sama dengan empat final. Bukti ada di research/wp-media-7days.json, wp-thumbs/, wp-sheet-1.jpg s.d. wp-sheet-9.jpg.
- Cakupan thumbnail berbasis tanggal unggah, **bukan jaminan seluruh media lama yang dipakai ulang dalam badan post sudah tercakup**. Bos perlu menuntaskan cek tersebut bila menyiapkan penerbitan.
- Caption media/figure dikosongkan karena kredit sudah di dalam foto.
- Tidak menelusuri Drive untuk mengganti foto SPA: ketentuan khusus MEDIA ARAB mengutamakan foto resmi dari rilis yang sama, tersedia dan cocok.
- **Belum diunggah ke WP, sehingga audit unduh ulang rendition WP belum dilakukan.** Empat aset lokal lengkap, tetapi **bukan klaim selesai penuh siap terbit**.

## Revisi setelah QC Bos
- Menghapus paragraf yang menyangkal isu visa/insiden medis, uraian jumlah pohon vs berat, persentase vs poin, wilayah bukan toko, dan batas data harga.
- Nabawi kini berisi fakta penataan, deskripsi foto relevan, konteks primer pusat layanan tamu (SPA 17 Nov), panduan nomor pintu/pelataran dan akses kursi roda Saudi, lalu saran praktis.
- Kurma kini berisi data regional, ringkas konteks nasional, foto kebun/pasar, konteks primer pengenalan Ajwa di samping Qiblatain (SPA 17 Nov), lalu tips belanja. Tidak ada bantahan berulang untuk memperpanjang naskah.
- Jumlah final **453 dan 455 kata termasuk CTA**, tanpa subjudul/bullet di isi. Semua konteks tambahan dibaca dari sumber primer live, bukan hanya artikel situs sendiri.
- Penelusuran konteks menemukan artikel lama **17488, 10 Nov**, tentang penataan jalur Nabawi (SPA N2721654), di luar jendela 14 hari. Artikel pilot tidak mengklaim layanan ini fitur baru/aturan baru; melaporkan rilis rutin terbaru 28 Nov. Fakta ini disampaikan untuk penilaian kebaruan oleh Bos.
- Pencarian WP tambahan tanpa batas tanggal untuk **N2738292, N2738506, dan 402.500** menghasilkan nol post publish/future/draft; arsip di research/duplicate-search-*.json.

## Pemeriksaan teks, SEO dan link
- Pembuka sesuai, tanpa subjudul/bullet, ejaan umrah, atribusi sumber jelas, tidak ada nama travel lain.
- Satu link sumber keluar tiap artikel; internal 1 dan 2; CTA baku WhatsApp dan situs utama.
- Semua link berita dan situs utama di teks dicek HTTP 200: research/link-check.json. CTA WhatsApp hanya diperiksa sintaks/nomornya, **tidak ditekan/dikirimi pesan**.
- Judul: 79 dan 74 karakter; excerpt satu kalimat: 159 dan 152 karakter. Metadata SEO lokal lengkap; tidak diklaim tersimpan pada plugin SEO WP.
- Tidak ada kutipan langsung baru, angka wawancara, jadwal akses, harga kurma, kuota, atau ketentuan visa yang direka.
- Format Gutenberg diperiksa lokal; **render di editor/tema WordPress belum diuji**.

## Kendala nyata dan tindak lanjut Bos
1. web_search tidak aktif/tidak ada provider. Riset diselesaikan lewat **API resmi live dan web_fetch**, bukan cuplikan mesin pencari.
2. SPA halaman publik menampilkan judul saja pada extractor; teks/foto lengkap dibaca dari endpoint API resmi yang dipakai situsnya. Bukan melewati 403/captcha.
3. AGENTS.md di root repo yang diminta tidak ada; membaca AGENTS.md resmi workspace dan aturan repo. Tidak membuat file AGENTS baru.
4. /tmp/v/bin/python tidak memiliki Pillow, sedangkan python3 sistem berhasil mengimpor Pillow dan mengolah foto. Tidak memasang paket atau mengubah host/config.
5. Belum memverifikasi tabel asli Kamar Dagang/GASTAT secara independen; angka tetap diatribusikan pada laporan resmi SPA.
6. Dua draf menunggu **review Bos/Pemred**, terutama kebaruan sudut Nabawi dan kelayakan data regional kurma sebagai berita terpisah. Jika disetujui kelak, unggah foto, gunakan URL WP yang benar, periksa ulang status duplikasi terbaru, lalu audit rendition WP sebelum keputusan terbit. Pilot ini **tidak mengotorisasi langkah tersebut**.
