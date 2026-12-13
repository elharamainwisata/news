# Brief subagen RONDE B, Kamis 3 Des 2026 (dibuat agen News ±02:40 WIB)

Kamu menyiapkan ARTIKEL dan MENJADWALKANNYA SENDIRI di WordPress (status future, terbit SORE/MALAM 3 Des). TARGET: semua post jadi ≤ 05:00 WIB (cek `TZ=Asia/Jakarta date`). Selesaikan SATU artikel sampai post terjadwal dulu, baru artikel berikutnya. Tulis PILIHAN.txt di folder slotmu SEDINI MUNGKIN dan cek PILIHAN.txt slot lain (ronde-b-1203/*/ dan ronde-a-1203/*/) sebelum menulis; bila bentrok, yang menulis lebih dulu menang.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan LENGKAP Ronde B: gaya rumah, frasa AI terlarang, sortir 3a, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, CADANGAN SLOT NUSUK, RISET TOPIK VIRAL, GAMBAR & GERBANG GAMBAR, foto sesuai jenis ibadah, haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu.
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md` (aturan gambar terbaru: gambar utama haji = rombongan Armuzna, fitur Nusuk = layar resmi App Store, bukan kartu dokumen, spanduk Elharamain boleh kecuali artikel penipuan).
- ARTIKEL DINI HARI UNTUK SLOT SORE/MALAM: utamakan topik TAHAN LAMA (tips/panduan resmi Nusuk & HIMPUH, explainer umrah & haji plus, kebijakan yang berlaku beberapa hari). Hindari "hari ini/pagi ini/semalam"; tulis hari + tanggal.
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Jatah haji reguler hari ini (maks 1) BELUM terpakai Ronde A dan HANYA boleh dipakai B1 slot 2020 (kebijakan nasional besar). Subagen lain DILARANG menulis haji reguler. Berita haji reguler daerah TIDAK diambil.
- Judul situs 18 Nov–3 Des + 11 post Ronde A hari ini (di akhir berkas): `/home/khaeruddien/elharamain-news/ronde-b-1203/judul_14hari.txt`. Topik WAJIB beda dari semuanya (bukan sekadar sudut lain). Ronde A hari ini: harga umrah termurah Rp29,6 juta & daftar travel sehat (20749), Al-Azhar seleksi mahasiswa (20748), Kompetisi Nusuk (20757), fikih haji perempuan Mudzakarah (20756), tips HIMPUH doa masuk Tanah Haram (20771, HIMPUH 5154), halaman Explore aplikasi Nusuk (20774), Kegiatan 23 NOV PLATINUM Nabawi/bukit Menara Jam (20770), kopi almond Makkah (20754, SPA N2741205), integrasi data pesantren Jatim (20767), NCM hujan musim dingin Makkah-Madinah (20761), Lembaga Hadis Raja Salman Ditjen AI (20772). Paket Ronde A: `ronde-a-1203/<slot>/article.json` + PILIHAN.txt (berisi juga calon yang digugurkan & riset Nusuk/viral: `ronde-a-1203/nusuk.txt`, `ronde-a-1203/viral.txt`). Cek isi badan post bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). Seri Haji Khusus 2027 (20642-20664: kuota 221 ribu/17.680, kloter 11 April/wukuf 15 Mei, lima prioritas Saudi & visa sebelum 1 Syawal, hotel 30 menit/bus 5 tahun, pelunasan 63%/cadangan 55%/tahap 2, lansia 336, istithaah, peta porsi, demografi) dan seri Edukasi Haji Khusus 2027 (tag 2115) JANGAN didobel.
- Hindari: draft lama yang ditahan (salat sunah selepas Subuh/Asar 20610, Pohuwato, PLHUT Manggarai, Dairi, KBIHU Jabar, STAIN Majene, dll.) dan berita serangan/militer/politik. Escrow PPIU / 1.499 PPIU sanksi / pengawasan PPIU Batam / Satgas umrah ilegal SUDAH ditulis.
- NAMA TRAVEL LAIN DILARANG disebut sama sekali (termasuk slug link).
- Foto Elharamain ilustrasi TANPA caption. Jangan pakai foto yang dipakai 7 hari terakhir: cek paket di ronde-a-112*, ronde-b-112*, ronde-?-1201, ronde-?-1202, ronde-a-1203 (article.json field images/evidence + PILIHAN.txt) dan URL foto utama di judul_14hari.txt.
- Rilis haji.go.id terbaru (pusat 50 + 10/provinsi, ditarik 02:40): `ronde-b-1203/rilis.txt`. Rilis yang SUDAH dipakai Ronde A: lihat PILIHAN/article.json ronde-a-1203 (mis. fikih perempuan Mudzakarah). Satu rilis = satu artikel.
- HIMPUH: https://himpuh.or.id (`/blog/detail/<id>/<slug>`, curl). Hanya tips/panduan & info regulasi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". SUDAH dipakai: 3612 3906 5136 5137 5149 5154 5157 5199 5220 5234 5235 5271 5273 5287 5291 5292 5294 5301 5304 5314 5318 5320 5322 5323 5328 5339 5340 5368 5369 5371 5372 5384 5385 5417 5425; digugurkan: 5390, 5391, 5394. Cek juga `grep -rh "himpuh.or.id/blog/detail" /home/khaeruddien/elharamain-news/ronde-*/*/article.json`.
- Nusuk: www.nusuk.sa memblokir bot — jangan diakali. Sumber terbaca: App Store Nusuk (id 6469515422, penjual Ministry of Hajj and Umrah: release notes + screenshot), umrah.nusuk.sa, haj.gov.sa Services Guide (https://www.haj.gov.sa/en/E-Services/Services-Guide), SPA `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en`, Arab News RSS https://www.arabnews.com/rss.xml. Kredit SPA: `ronde-b-1203/tools/spa_credit.py`. Nusuk 14 hari: `grep -i nusuk ronde-b-1203/judul_14hari.txt` — fitur/layanan yang sudah ditulis JANGAN diulang.

## SLOT RONDE B (11 artikel, folder kerja `ronde-b-1203/<SLOT>/`)
  [B1] 1500 U&H (29) #1 = HAJI PLUS/UMROH tahan lama: berita 48 jam haji khusus/PIHK/umrah dari sumber resmi (haji.go.id pusat/provinsi yang menyangkut umrah/haji khusus, SPA regulasi umrah, Antara/detik/Kompas/Republika) atau TIPS HIMPUH id baru / imbauan resmi; beda dari 20749 (harga umrah/travel sehat). 2020 U&H (29) #2 = boleh memakai JATAH HAJI REGULER (satu-satunya hari ini): kebijakan NASIONAL besar dari rilis pusat 72 jam yang juga berdampak ke haji khusus, beda dari seri Haji Khusus 2027 & Mudzakarah fikih; foto utama = rombongan Armuzna (thumbnail haji.go.id Mei–Juni 2026 /api/news page 9–12; cek spanduk/KBIHU; tidak dobel 7 hari). Bila tak ada yang layak → berita/tips UMROH atau HAJI PLUS lain (beda dari 1500).
  [B2] 1620 Berita (23) #1 dan 2100 Berita (23) #2: cek BPKH dulu (siaran pers terbaru; ISEO 2027 SUDAH digugurkan Ronde A karena angka sudah di 18668; sudah: ASRRAT 20154, ISO 19723, saldo/e-wallet 19464, Rumah Zakat 19153, Lazismu 18803, nilai manfaat haji khusus 19116); lalu Kemenag/halal/pesantren/ekonomi syariah/zakat-wakaf/BAZNAS 48 jam, beda dari semua c[23] 14 hari dan Ronde A (Al-Azhar, integrasi data pesantren Jatim, Gemini Academy digugurkan). Pilih yang tidak cepat basi. Perbarui `ronde-b-1203/viral.txt` (riset topik viral 48 jam, lanjutkan dari ronde-a-1203/viral.txt; pakai bila lolos).
  [B3] 1700 MEDIA ARAB (29 atau 25): berita Saudi 48–72 jam (SPA portalapi/Arab News) relevan jemaah, belum ditulis 14 hari, beda dari kopi almond (N2741205), NCM hujan (N2739846), Lembaga Hadis AI, Direct Hajj 1448 (20511), 130,5 juta jemaah (20400); foto SPA (crop logo, kredit "Foto: SPA"). 1940 Sejarah Islam (27): tempat/peristiwa bersejarah Makkah/Madinah/Thaif/dll., 250-450 kata, beda c[27] 14 hari (lihat daftar: Al-Ijabah, Dzulhulaifah, Al-Ghamamah, Al-Mustarah, Makkah/Bakkah, Qarnul Manazil, Baqi, As-Sajdah, Al-Khaif, Addas, Sumur Raumah, As-Suqya, Shafa-Marwah, Hijir Ismail, Namirah, Gua Hira/Tsur 20535, Ala Khutah 20526) — cek juga 30 hari via search. Masjid/landmark WAJIB foto asli tempat itu dengan identitas tertulis (Drive, Pexels/Unsplash, Wikimedia CC0/PD; CC BY hanya bila memang tempat yang diberitakan dengan kredit kecil).
  [B4] 1540 Nusuk (29) #1 dan 1740 Nusuk (29) #2: urutan CADANGAN SLOT NUSUK: (0) kabar Nusuk baru (cek ronde-a-1203/nusuk.txt: per 01:05 KOSONG; cek ulang SPA/App Store release notes) atau ULASAN FITUR/LAYANAN Nusuk yang BELUM ditulis 14 hari (sumber resmi terbaca: App Store screenshot/release notes, haj.gov.sa Services Guide, umrah.nusuk.sa); (1) TIPS NUSUK/HIMPUH id baru; (2) terakhir: Sejarah (27)/Dunia islam (25). Dua topik berbeda dan beda dari B5. Gambar utama fitur Nusuk = layar resmi App Store di atas foto asli (contoh skrip: ronde-a-1203/0820 dan 1020, ronde-b-1201/1600 & 1840, ronde-a-1202/0800/scripts); layar yang sama tidak boleh dipakai dua kali hari ini (Ronde A pakai Status=01 beranda dan Status=07 Explore).
  [B5] 1900 Nusuk (29) #3: sama dengan B4 (koordinasi lewat PILIHAN.txt 1540/1740; B4 memilih duluan untuk ulasan fitur; B5 utamakan TIPS HIMPUH/TIPS resmi SPA/haj.gov.sa bila fitur habis). 2140 Wisata Halal (31): destinasi religi/halal (Indonesia/Turki/Mesir/Saudi/Malaysia/dll.), beda c[31] 14 hari (Ulu Cami Bursa, Ar-Rahmah Jeddah, Putrajaya, Al-Bassam Unaizah, Hassan II, Kubah Emas Depok, Sang Cipta Rasa, Agung Palembang, Penyengat, Sunan Ampel, Masjid Biru, Amr bin Ash, Topkapi, Gedhe Kauman). Masjid/landmark WAJIB foto asli tempat itu dengan identitas tertulis.
  [B6] 1820 Kegiatan (24): lihat bagian Kegiatan.

## Lingkungan
- Python gambar: `python3` sistem (Pillow tersedia; /tmp/v tidak ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1203/<SLOT>/` (SLOT mis. `0700`). Unduhan mentah di `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (total 3-5 tag termasuk 34 "elharamain wisata").
- Link internal: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK membuatnya. Tulis prompt Inggris lengkap (gaya foto dokumenter sesuai aturan, wajah Indonesia/Arab, tanpa teks/logo/masjid) di `images.N.ai_prompt`, biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-12-03T07:00:00",
 "category": 29,
 "title": "...", "excerpt": "140-160 karakter",
 "tags": [34, ...],
 "content_file": "content.html",
 "images": {
   "1": {"file": "/abs/path/utama.jpg", "alt": "...", "caption": "Foto: Kementerian Haji dan Umrah RI | Foto: Dokumentasi Elharamain Wisata | Ilustrasi | \"\" (stok/kredit-di-gambar/ilustrasi Elharamain)", "seen": "kalimat apa yang benar-benar terlihat", "evidence": "URL/caption/subfolder sumber", "ai_prompt": ""},
   "2": {...}
 },
 "sensitive": false,
 "topic_type": "HAJI PLUS|UMROH|HAJI REGULER|LAIN",
 "word_count": 0,
 "sources": ["url ..."],
 "haji_go_id": "pusat|dki|...|tidak + referenceUrl",
 "notes": "catatan untuk redaktur, calon topik yang digugurkan + alasan"
}
```
`content.html` = blok Gutenberg (`<!-- wp:paragraph --><p>...</p><!-- /wp:paragraph -->`), pembuka `<strong>ELHARAMAIN NEWS</strong> –`, penutup praktis, lalu paragraf CTA miring persis dari prompt. Gambar 1 = foto utama (TIDAK ditaruh di content). Gambar sisipan N≥2: baris placeholder `%%IMG2%%` (sendirian di barisnya) di antara blok paragraf; induk menggantinya dengan blok wp:image.
Gambar final: JPEG q82, foto utama 16:9 lebar 1600 (min 1200), sisipan 4:5 atau 16:9. Read setiap gambar final (gerbang gambar 6 langkah) sebelum dimasukkan.
Cek akhir: `python3 /home/khaeruddien/elharamain-news/ronde-b-1203/fin.py <SLOT_DIR>` (hitung kata, frasa terlarang, CTA, pembuka). 450-600 kata (Kegiatan 450-650, Sejarah 250-450, TJ s.d. 700). Tanpa tanda pisah panjang (—), tanpa subjudul/bullet. Link keluar MAKSIMAL 1 (sumber utama); link internal, CTA WA, elharamainwisata.com tidak dihitung.

Laporan akhirmu ke induk: ringkas (post ID, jam, (slot, judul, path article.json, gambar + apa yang terlihat, sumber, calon digugurkan). Jangan tempel naskah lengkap.

## Catatan Pemred kemarin (hindari)
Kutip lurus "..." → pakai kutip lengkung “...”; jangan kalimat meta foto ("Foto ... di Wikimedia Commons memperlihatkan"); jangan "kutipan" yang sebenarnya narasi penulis media (pakai kalimat tak langsung); excerpt SATU kalimat; jangan "tidak hanya ... tetapi juga"; maksimal 5 tag.

- 24 Nov Pemred: kalimat tambahan tanpa sumber (konteks umum) dihapus; jangan menyandarkan imbauan ke pejabat yang tidak mengatakannya.

## Tambahan 27 Nov
- Gambar utama artikel HAJI (termasuk haji khusus) = foto ROMBONGAN momen khas haji (Arafah/Mina/Muzdalifah/jamarat/Masyair), BUKAN Ka'bah/Haram (ATURAN_REDAKSI.md). Album HAJJ 1447: 1vD09YXp1ae-7-rfp3OSL0gcomkDpCSiR; indeks Armuzna 247–258, 303–333, 334–405, 406–418 (hindari 309/323/1180 spanduk rombongan lain; 324/327/330–333 sudah dipakai). Artikel UMRAH = foto suasana umrah, bukan foto haji.
- Sebelum memakai foto Drive, cek PILIHAN.txt slot lain hari ini: tulis nama file foto pilihanmu di PILIHAN.txt agar tidak dobel antar-subagen.

## Tambahan 28 Nov
- Kemarin Pemred/induk membuang sisipan Thaif karena ada stroller/kursi lipat di tepi foto dan sisipan close-up wajah → periksa tepi foto.
- web_search mungkin tak tersedia bagi sebagian subagen; pakai WebSearch/WebFetch bila ada, atau curl ke indeks media allowlist (detik.com/hikmah, antaranews.com/tag/umrah, republika.co.id, kompas.com) dan RSS.


## UNGGAH & JADWALKAN (kamu sendiri, setelah gerbang gambar lolos)
- Tool MCP wordpress-com (muat skema dengan ToolSearch "select:mcp__wordpress-com__wpcom-media-upload,mcp__wordpress-com__wpcom-media-create,mcp__wordpress-com__wpcom-mcp-posts-create,mcp__wordpress-com__wpcom-mcp-posts-list"), wpcom_site "257737206", kirim user_confirmed: true bila diminta.
- Gambar: wpcom-media-upload (count = jumlah gambar) → jalankan upload_command via Bash (curl) per file → wpcom-media-create upload_ref + sha256 + alt_text + caption (caption sesuai aturan; foto Elharamain ilustrasi/stok/kredit-di-gambar = kosong). Catat id & source_url.
- Isi sisipan: `python3 /home/khaeruddien/elharamain-news/ronde-b-1203/fin.py <SLOT_DIR> '{"2":[ID,"URL_large_atau_source_url"]}'` → final.html.
- Sebelum posts-create, cek `wpcom-mcp-posts-list` status future after 2026-12-03T00:00 agar slotmu belum terisi (jangan dobel). Lalu posts-create: status "future", date "2026-12-03THH:MM:00", title, content=isi final.html, excerpt, categories [ID], tags, featured_media, meta {"jetpack_publicize_feature_enabled": false}. Periksa _content_warnings (meta_keys_dropped normal).
- DILARANG publish langsung, mengubah post lain. Bila status future ditolak → draft dan laporkan.
- Tulis `<SLOT>/POSTED.txt`: post id, jam, media id per gambar.
- Bila ilustrasi AI diperlukan (berita negatif): pakai wpcom-media-generate (aspect_ratio 16:9, caption "Ilustrasi", prompt foto dokumenter sesuai aturan), lalu unduh hasil `-768x...` dan Read untuk gerbang gambar; buat ulang bila aneh.

- Tambahan 1 Des: CC BY / CC BY-SA Wikimedia TIDAK dipakai kecuali foto tokoh/masjid yang diberitakan. Untuk tiap gambar tulis di `seen`: "judul tertebak karena gambar menunjukkan ___". Fitur Nusuk → layar resmi App Store. Gambar utama BUKAN kartu/potongan dokumen.
- Jadwal: bila waktu sudah lewat/kurang 30 menit dari slot saat posts-create, JANGAN buat; laporkan ke induk (induk menggeser).
## Kegiatan [B6]
Baca `kegiatan-1203/klaim.txt` (Ronde A sudah pakai 23 NOVEMBER 2026 PLATINUM tema pelataran Nabawi + bukit Menara Jam, post 20770) dan kegiatan-1202/klaim.txt, kegiatan-1201/klaim.txt. Pilih grup/tema BERBEDA yang belum pernah diberitakan (cek judul c[24]: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"` + post future 20770). Calon dari klaim Ronde A: 23 NOV SILVER Thaif/kereta gantung (#374-417) atau Jabal Rahmah (#335-359); 23 NOV PLATINUM lembah unta/ATV (cek tidak dobel dengan 20595 ATV Silver). Cek dulu apakah ada grup baru di 1448 H. SEGERA tambahkan satu baris klaimmu ke kegiatan-1203/klaim.txt ("RONDE B 3 Des B6 (jam): grup | folder | slot 18:20 | tema"). Tanpa tanggal keberangkatan di teks mana pun; tanpa maskapai/kota asal/bandara/nama hotel; jangan jam dari nama berkas WhatsApp; jangan kalimat meta foto; tempat disebut hanya bila identitasnya terbukti. Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata"; 2-3 sisipan; hindari kursi roda/stroller/close-up wajah anak/rombongan lain/lanyard travel lain (periksa tepi foto). Skrip lembar kontak: ronde-b-1203/sheet.py. Setelah selesai tambahkan "-> SELESAI <jam> (Ronde B 18:20): post ..." ke klaim.txt.

## Bila MCP wordpress-com ditolak/tidak tersedia untukmu
Jangan berhenti: selesaikan paket (article.json, content.html, gambar final yang sudah lolos gerbang) dan tulis `<SLOT>/READY.txt`; laporkan ke induk agar induk yang mengunggah. Jangan memakai backup/wp.py.
