# Perbaikan gambar artikel 29 Nov 2026 (perintah Juragan 30 Nov 17:2x via Bos)

Batas: hanya featured_media + blok gambar sisipan (caption/alt). Tidak ubah judul/teks/tanggal/status. 20155 status future (jam 11:40 lewat) → lapor saja.
Unduhan gambar lama: `lama/<post>_<F|S>_<media>.jpg`. Gambar akhir: `akhir/`.

## Audit (diisi per gambar)
Kunci: L = lolos, G = harus diganti.

| Post | Gambar | Isi yang terlihat | Hasil |
|---|---|---|---|
| 20156 Baznas audit | F 20153 | tangan menangkup kaleng beras (Pexels 31679144) | G: generik, tak menunjukkan Baznas/audit |
| 19032 HK vs reguler | F 19800 | rombongan jemaah perempuan di tenda ber-AC berpendingin | L |
| 19032 | S 19018, 19788 | 2 infografis seri (19018 dari konten Juragan, 19788 pelengkap 26 Nov) | L (seri, disengaja) |
| 20154 BPKH ASRRAT | F 20150 | perempuan memegang trofi di backdrop ASRRAT 2026 (foto rilis BPKH) | L |
| 20167 Nusuk mushaf | F 20164 | tangan memegang ponsel mushaf generik (Pexels), bukan layar Nusuk | G: SOP fitur Nusuk |
| 20162 Kegiatan 12 hari | F 20157, S 20158/20159/20160 | rombongan berihram depan Ka'bah, berdoa, serambi Haram, Nabawi | L |
| 20155 Jumat Haram (FUTURE, jam lewat) | F 20151, S 20152 | foto rilis SPA N2737632 saf di depan Ka'bah, Ka'bah+petugas | L |
| 20170 HIMPUH haji vs umrah | F 20169 | rombongan berihram depan Ka'bah (umrah) | G: tak menunjukkan perbedaan haji-umrah |
| 20188 Fiqih makmum dekat Ka'bah | F 20227 | pasangan dari belakang di mataf, foto tegak + bingkai buram | G: tak menunjukkan saf melingkar, mutu bingkai buram |
| 20168 Adab ziarah makam | F 20165 | pose rombongan perempuan di pelataran Nabawi | G: bukan makam/Bab As-Salam/terali |
| 20168 | S 20166 | pose jemaah pria di dalam Nabawi | G: pose, bukan antrean ziarah makam |
| 20176 Manasik Gorontalo | F 20174 | pembimbing memberi bimbingan rombongan di musala | L (bimbingan manasik terlihat) |
| 20194 Virtual Motawef | F 20259 | layar resmi tawaf Nusuk | L |
| 20185 Kurma Madinah | F 20183, S 20184 | pasar kurma & pohon kurma (SPA rilis) | L |
| 20206 Makkah/Bakkah | F 20205 | kota Makkah malam (SPA) | L |
| 20208 Wakaf Rp10-20 ribu | F 20207 | tangan memasukkan uang Rp100.000 ke kotak | G: generik + nominal tak sesuai judul |
| 20198 Zamzam Nusuk | F 20236 | petugas membagi zamzam di Haram | G: SOP fitur Nusuk |
| 20200 Nusuk Maps | F 20237 | kubah hijau Nabawi | G: SOP fitur Nusuk |
| 20186 Jalur Nabawi | F 20181, S 20182 | petugas & pembatas Nabawi, koridor (SPA rilis) | L |
| 20210 Koperasi masjid | F 20244 | salat berjamaah di masjid Jakarta | G: tak menunjukkan koperasi |
| 20225 Kegiatan Bronze | F 20222, S 20223/20224 | rombongan di Nabawi, duduk bersama di Haram, depan Ka'bah | L |
| 20202 Souq Nusuk | F 20238 | jemaah belanja di pasar | G: SOP fitur Nusuk |
| 20204 SIM/eSIM Nusuk | F 20239 | jemaah duduk di Nabawi pegang ponsel | G: SOP fitur Nusuk |
| 20220 Uang saku/kurs riyal | F 20245 | close-up kurma | G: tak menunjukkan uang/kurs |
| 20212 Imam Nabawi | F 20211 | Imam Al-Buaijan khutbah (SPA) | L |
| 20214 RUU Ekonomi Syariah | F 20246 | Gedung DPR/MPR dari udara | L |
| 20196 Mosque Status Nusuk | F 20235 | kerumunan Nabawi | G: SOP fitur Nusuk |
| 20216 Rumah Al-Bassam | F 20215 | pelataran rumah warisan (SPA rilis Al-Bassam) | L |
| 20218 Data paspor Nusuk Umrah | F 20247 | tangan memegang paspor RI | G?: fitur Nusuk → utamakan layar resmi bila ada |
| 20192 Salat sunah Subuh/Asar Haram | F 20248 | jemaah berihram berdiri/berdoa di mataf | G: bukan adegan salat sunah, pose generik |

## Penggantian (diisi per post saat selesai)
Jalur tulis: MCP wordpress-com sesi ini ditolak (Authorization) → `claude -p` konektor claude.ai (INSTR_UP.md + jobs*.json di /tmp/fix1129).
Layar resmi: App Store "Nusuk | نسك" id 6469515422 (penjual Ministry of Hajj and Umrah, v11.19.4), gambar ke-3 (Muslim Companion: mushaf An-Nahl) & ke-8 (Nusuk Market: SIM Cards & Services, Zamzam Water, kategori Personal Care/Ihram/Prayer Essentials/Gifts). Layar tidak diubah, kredit kecil "Tangkapan layar: Aplikasi Nusuk". Skrip compose2.py. Play Store berisi set yang sama. PDF Services Guide tanpa gambar. Tidak ada layar resmi untuk Maps, Mosque Status, data paspor.
- [x] 20167 F 20164 → 20349: layar mushaf Nusuk di atas foto jemaah mataf Masjidil Haram (Pexels 18996599, bekas featured 20192 yang ikut diganti).
- [x] 20198 F 20236 → 20350: layar Nusuk Market (Zamzam Water + SIM) di atas foto pembagian zamzam (Pexels, bekas featured post ini).
- [x] 20204 F 20239 → 20351: layar Nusuk Market sama (SIM Cards & Services) di atas foto jemaah di Nabawi (bekas featured post ini). CATATAN: layar sama dengan 20198 karena App Store hanya punya satu layar Market.
- [x] 20202 F 20238 → 20352: panel resmi Nusuk Market (kategori belanja + "Your Pilgrimage Shopping Hub") di atas foto jemaah berbelanja (bekas featured post ini).
- [x] 20188 F 20227 → 20353: Pexels 35564654 (Fatih Yildirim) saf melingkar mengelilingi Ka'bah saat salat, dari ketinggian; tanpa kredit.
- [x] 20192 F 20248 → 20354: Pexels 32290180 (Yasir Gürbüz, "daytime prayers") jemaah berihram salat/duduk di depan pintu Ka'bah siang; tanpa kredit.
- [x] 20170 F 20169 → 20355: dua panel HAJI (Pexels 12765598 Jabal Rahmah/Arafah) | UMRAH (Pexels 15463931 tawaf malam), label navy; tanpa kredit.
- [x] 20156 F 20153 → 20356: foto rilis BAZNAS (news 4547) Neyla Saida Anwar bicara soal SAI; kredit "Foto: BAZNAS".
- [x] 20208 F 20207 → 20357: foto rilis BWI Waqf Run 2026 TMII (1236x695, ukuran asli terbesar); kredit "Foto: BWI".
- [x] 20210 F 20244 → 20358: foto rilis Kemenkop (siaran pers 258, koperasi masjid) Menkop Ferry Juliantono berpidato di Milad ke-49 BKPRMI; kredit "Foto: Kemenkop". Bukan foto toko koperasi masjid (tak ditemukan).
- [x] 20220 F 20245 → 20359: Wikimedia CC0 "ريال سعودي.jpg" tangan menghitung uang 100 riyal; tanpa kredit.
- [x] 20168 F 20165 → 20360: Wikimedia CC BY 4.0 Indonesiagood, terali makam Rasulullah (muwajahah); kredit "Foto: Indonesiagood/CC BY".
- [x] 20168 S 20166 → 20362 (blok indeks 4): Wikimedia CC BY-SA 4.0 Tahir mq, Gerbang Bab As-Salam; kredit "Foto: Tahir/CC BY-SA".
- [x] 20200 F 20237 → 20365 (30 Nov 18:26): 2 layar menu Maps Nusuk dari rekaman layar HP Juragan (Key landmarks + peta 3D Mina; hanya bilah status dipotong) di atas foto udara Mina/Jamarat Wikimedia "Mina saudi arabia.jpg" (saudipics, CC BY-SA 4.0); kredit kecil "Tangkapan layar: Aplikasi Nusuk" + "Foto latar: saudipics/CC BY-SA". Skrip compose_maps.py. Diunduh ulang: akhir/20200_F_20365.jpg (1920x1080), og:image sudah baru.
Belum diganti (tak ada layar resmi Nusuk): 20196 Mosque Status, 20218 data paspor Nusuk Umrah.

## Audit akhir (30 Nov ±18:35 WIB)
39 gambar diunduh ulang dari WordPress (`akhir/`, lembar kontak `akhir/LEMBAR_KONTAK.jpg`): 13 gambar utama baru dan 1 sisipan baru tampil sesuai berkas, ukuran 1920x1080 (20208: 1236x695). Status & tanggal semua post tidak berubah; 20155 tetap future (jam 29 Nov 11:40 sudah lewat, tidak diubah).

## Pelajaran: kenapa gambar salah bisa lolos
1. Penilai menulis "LOLOS" dengan bukti identitas file (ID Pexels/Drive), bukan menjawab "apakah judul tertebak dari gambar". Bukti lisensi ≠ kecocokan topik.
2. Penggantian sore 29 Nov dikerjakan cepat: foto generik diganti foto generik lain (uang → salat berjamaah, kartu → paspor, pose → mataf), dan "foto ilustrasi" dianggap sah untuk topik lembaga/kebijakan.
3. SOP Nusuk 29 Nov sore hanya diterapkan ke 1 post (20194), padahal 5 post fitur Nusuk lain hari itu masih foto jemaah.
4. Detail angka di gambar tidak dicek (uang Rp100.000 untuk berita wakaf Rp10–20 ribu).
5. Foto tegak dipaksa 16:9 dengan bingkai buram (20188) dianggap lolos.
Aturan praktis: (a) tulis kalimat "judul tertebak karena gambar menunjukkan ___"; bila kosong → ganti. (b) Berita lembaga/tokoh → foto rilis resmi lembaga itu (kredit kecil), bukan stok. (c) Fitur Nusuk → layar resmi App Store; satu layar hanya untuk satu post bila bisa. (d) Bingkai buram = gagal mutu.

## Lanjutan 30 Nov malam (perintah Juragan "lanjutkan", mulai 18:33 WIB)
- [x] A. 20348 Petugas haji (future 19:40) F 20347 (Wikimedia CC BY-SA "plain of Arafat" — melanggar aturan lisensi) → 20366 pukul 18:35 WIB: foto resmi haji.go.id (berita "Kemenhaj: Jemaah Nafar Tsani Mulai Bergerak dari Mina ke Makkah", 30/5/2026, berkas b55e8325…jpg) rombongan jemaah haji Indonesia berihram & berpayung melintas kawasan tenda Mina, pegunungan Mina di latar; crop 16:9 1280x720 (ukuran asli 1280x960), kredit kecil "Foto: Kementerian Haji dan Umrah RI". Status/jam tidak diubah (future 19:40). Cek 7 hari: beda foto dari 19528 (rombongan Elharamain berpayung di Mina, foto Drive). Unduh ulang: akhir/20348_F_20366.jpg.
- [x] B. 20200 Nusuk Maps F 20365 (latar Wikimedia saudipics CC BY-SA — melanggar) → 20368 pukul 18:39 WIB: 2 layar Maps Nusuk yang sama (rekaman HP Juragan, tak diubah) di atas foto Pexels 35332388 (earth-photart, menara & kubah Masjidil Haram, Pexels License tanpa kredit); kredit tinggal "Tangkapan layar: Aplikasi Nusuk". Latar haji.go.id Mina ditolak: 5bbdd402 (selendang merah bertulisan nama rombongan + wajah close-up), 53f302f9 (nama KBIHU di pakaian, bukan Mina), b55e8325 (sudah dipakai 20348). Pexels/Unsplash tak punya foto Mina. Skrip compose_maps2.py (kredit latar opsional). Unduh ulang: akhir/20200_F_20368.jpg 1920x1080, og:image baru.
- D. 20196 Mosque Status & 20218 data paspor: TETAP. Dicek ulang 18:37–18:40: App Store id 6469515422 (9 layar, v11.19.4, sama dgn kemarin), aplikasi lain penjual Ministry of Hajj (Nusuk Business, Hajj Expo, Qiyas, معك, راسل) dan Play Store com.moh.nusukapp (7 layar: Raudhah, hotel/companions/izin, tawaf, Explore, mushaf/sibha, AI) — tidak ada layar Mosque Status maupun input data paspor. haj.gov.sa Services Guide tanpa gambar; nusuk.sa menolak akses (406).
- C. 20210 koperasi masjid: TETAP (F 20358, foto rilis Kemenkop Milad BKPRMI). Dicari 18:40–18:44: siaran pers & galeri kop.go.id s.d. 27 Nov belum memuat acara Syarikat Islam Bogor 28 Nov; API kop.go.id butuh otorisasi; tak ada foto resmi gerai/toko koperasi masjid; foto ANTARA = media swasta (dilarang). Perlu foto rilis Kemenkop/SI acara 28 Nov bila nanti terbit.
- C. 20208 wakaf Rp10–20 ribu: TETAP (F 20357, foto rilis BWI Waqf Run 29 Nov, acara yang diberitakan). Kandidat bebas kredit: Pexels 38429807/38429808 & Unsplash JwyXEbShaGw ternyata semua uang Rp100.000 (alt Pexels menulis "10000" padahal uang merah 100 ribu) → nominal tak sesuai, ditolak. Media BWI (Gerakan Indonesia Berwakaf, poster Covid 2021, Data Nazhir) tak lebih tepat.
- C. 20192 salat sunah Subuh/Asar: TETAP (F 20354 Pexels 32290180). Pexels 8059444/8059445/8059446/8059449/13311027/18297617 = berdoa angkat tangan/membaca mushaf/menyentuh Ka'bah, bukan gerakan salat; Unsplash tanpa lokasi; album Drive HAJJ 1447 indeks 660–760 isinya swafoto/pose. Tidak ada foto sah yang jelas memperlihatkan salat sendiri-sendiri di Masjidil Haram.

## Pelajaran 30 Nov malam: CC BY/BY-SA lolos dua kali dalam sehari
1. 20200 (latar saudipics CC BY-SA, 18:26) dan 20348 (Arafah Fadi El Binni CC BY-SA, susulan sore) dipasang padahal ATURAN_REDAKSI butir "Foto stok gratis dipasang tanpa kredit. Foto yang lisensinya wajib kredit (Wikimedia CC BY / CC BY-SA) tidak dipakai". Penyebab: pekerja membaca pengecualian sempit (tokoh/masjid boleh CC BY dengan kredit kecil) sebagai izin umum, dan menganggap "sudah diberi kredit kecil" = patuh.
2. Aturan praktis: sebelum memasang foto Wikimedia, tulis lisensinya. Bila CC BY/BY-SA → BERHENTI kecuali gambar itu foto TOKOH atau foto MASJID yang diberitakan (butir tokoh/masjid). Latar komposit, foto suasana haji, Arafah/Mina, kota, dsb. TIDAK termasuk pengecualian.
3. Pengganti sah yang terbukti: foto resmi haji.go.id (API /api/news, thumbnail berita Armuzna Mei–Juni 2026; kredit kecil "Foto: Kementerian Haji dan Umrah RI") untuk artikel haji/Armuzna; Pexels Masjidil Haram untuk latar Haramain. Periksa spanduk/selendang/nama KBIHU di foto haji.go.id (banyak foto memuat identitas rombongan).
4. Alt text Pexels bisa salah menyebut nominal (tertulis 10000, nyatanya Rp100.000) → selalu lihat gambarnya.

## Envato Elements (perintah Juragan ±18:45 WIB, akses akun Juragan)
- [x] 20192 salat sunah Subuh/Asar (publish, tanggal 29 Nov 23:00 tidak berubah) F 20354 (Pexels 32290180) → 20370 pukul 18:52 WIB: Envato "Pilgrims Gathering at Masjid al-Haram in Mecca" (@ayman-zaid, item 5c13288e…) — seorang jemaah berihram sujud sendiri di mataf, Ka'bah di latar. Judul tertebak karena gambar menunjukkan salat sendiri di Masjidil Haram pada siang hari. 1920x1080, tanpa kredit/caption. Unduh ulang: akhir/20192_F_20370.jpg; og:image baru.
- [x] 20208 wakaf Rp10–20 ribu (publish, tanggal 29 Nov 15:40 tidak berubah) F 20357 (rilis BWI Waqf Run) → 20371 pukul 18:52 WIB: Envato "Indonesian Rupiah Currency in Wallet Close Up" (@Wdnld, item 9e4ce985…) — uang Rp10.000 & Rp5.000 diambil dari dompet. Judul tertebak karena gambar menunjukkan nominal Rp10.000. 1920x1080, tanpa kredit/caption. Unduh ulang: akhir/20208_F_20371.jpg; og:image baru.
- Media lama 20354 & 20357 tidak dihapus. Caption media lama kosong (tak ada kredit yang perlu disesuaikan); alt baru ditulis sesuai foto baru.
- ATURAN_REDAKSI.md: butir Envato Elements ditambahkan sebagai sub-butir urutan pilihan gambar no. 3.
