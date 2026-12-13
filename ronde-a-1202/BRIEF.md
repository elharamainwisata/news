# Brief subagen Ronde A, Rabu 2 Des 2026 (dibuat agen News ±05:10 WIB)

Kamu menyiapkan ARTIKEL dan MENJADWALKANNYA SENDIRI di WordPress (status future). TARGET: post jadi ≤ 06:20 WIB (cek `TZ=Asia/Jakarta date`); slot pertama terbit 07:00. Kerja cepat tapi aturan tetap utuh. Selesaikan SATU artikel sampai post terjadwal dulu, baru artikel berikutnya.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu.
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Ronde A TIDAK memakai jatah haji reguler hari ini (biarkan untuk Ronde B). Berita haji reguler tingkat daerah (Kanwil/kab/kota: pelunasan reguler daerah Sulbar/Sumut, PLHUT, SBSN, humas/kehumasan, apel, KORPRI, doorprize, manasik mandiri, Satgas istithaah daerah, KBIHU, prioritas lansia daerah) TIDAK diambil. Ragu reguler/daerah → ganti topik Haji Plus/Umroh.
- Judul situs 17 Nov–1 Des (publish; format: id tanggal c[kat] judul | url foto utama): `/home/khaeruddien/elharamain-news/ronde-a-1202/judul_14hari.txt` (urut terbaru). Topik WAJIB beda dari semua itu; cek juga isi badan post bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). Seri Edukasi Haji Khusus 2027 (tag 2115) sudah selesai 1 Des; topiknya (cek status, prioritas lansia, lunas tunda, checklist dokumen, istithaah, tujuh tahapan, tiga kelompok kuota, cadangan, beda reguler-khusus, mitos, rukun haji, kalender pelunasan khusus) JANGAN didobel.
- Hindari topik draft lama yang ditahan (Pohuwato biometrik, PLHUT Manggarai, Dairi majelis taklim, visitasi Bogor, 311 calon PHD Jateng, KSrelief Flores, KBIHU Jabar, STAIN Majene) dan berita serangan/militer/politik.
- NAMA TRAVEL LAIN DILARANG disebut sama sekali (termasuk di slug link; lepas link bila slug memuat nama travel, mis. rilis Kepri "Zuliondo").
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-112*, ronde-b-112*, ronde-a-1201, ronde-b-1201, ronde-a-1129, ronde-b-1130 (article.json field images/evidence) dan URL foto utama di judul_14hari.txt.
- Daftar rilis haji.go.id terbaru (pusat 50 + 10/provinsi): `ronde-a-1202/rilis.txt` (tanggal UTC | provinsi | judul | slug). Detail `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek HTTP 200). Sudah dipakai: escrow PPIU (20381, 1 Des), 1.499 PPIU catatan (20319), pelunasan haji khusus 48,37% (20407), skema syarikah (20460), Kepri awasi PIHK (20453), Kalsel visa tertunda (20437), 1.964 petugas (20348), Rapimtas (20038), Lapor Pak Haji, Satgas Istitaah, asuransi, gratifikasi, MCU. Rilis 1 Des pusat "Cegah Skema Ponzi... Escrow Account Umrah" dan "1.499 Travel Umrah Tercatat Bermasalah... Sanksi" serta sulsel "3.634 PPIU Diverifikasi" = topik yang SAMA dengan 20381/20319 → hanya boleh bila memuat fakta BARU yang substansial (mis. jenis sanksi, mekanisme verifikasi 3.634), sudut jelas berbeda, dan hanya SATU artikel (dipegang S1).
- HIMPUH: https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`, terbaca curl). Hanya tips/panduan & info regulasi; tanpa nama travel/anggota/kasus/promosi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". SUDAH dipakai (id blog): 3612 3906 5136 5137 5149 5157 5199 5220 5234 5235 5271 5273 5287 5291 5292 5294 5301 5304 5314 5318 5320 5322 5323 5328 5339 5340 5368 5369 5371 5372 5384 5385. Digugurkan sebelumnya: 5390, 5394, 5391. Cari id >5394 dulu. Cek juga `grep -h himpuh ../ronde-*/*/article.json`.
- Nusuk: www.nusuk.sa memblokir bot — jangan diakali. SPA: `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en` (curl; teks + foto portalcdn). Arab News RSS: https://www.arabnews.com/rss.xml. Kredit SPA: `ronde-a-1202/tools/spa_credit.py`.

## SLOT HARI INI, Rabu 2 Des 2026 (Ronde A 15 artikel: 12 grid + 3 slot tengah 08:00/10:40/13:20; 09:00 kini bebas karena seri Edukasi selesai)
Tulis pilihanmu ke `<SLOT>/PILIHAN.txt` SEDINI MUNGKIN (topik + sumber + file foto) dan cek PILIHAN.txt slot lain sebelum menulis; bila bentrok, yang menulis lebih dulu menang.
Topik 30 Nov–1 Des (JANGAN diulang, lihat judul_14hari.txt teratas): escrow PPIU, BPJPH halal RPH, Nusuk AI 180 bahasa, sa'i saat haid, Al-Mustarah, Men of Fajr, kiblat & waktu salat Nusuk, Group Nov 12 Hari Nabawi, 4,09 juta umrah Q2, pelunasan haji khusus 48,37%, perempuan umrah tanpa mahram, tawaf qudum, hujan Madinah, robotika pesantren, mushaf Andalusia, Kepri PIHK, KUA wakaf produktif, hotel Nusuk, Al-Ghamamah, King Salman Gate, Kemenag pascabanjir, Group Nov Kereta Haramain/Uhud Eye, tiket pesawat Nusuk, Akademi Fikih OKI, syarikah, Doa tamu Allah, visa tertunda Kalsel, umrah berulang/Tan'im, Masjid Ar-Rahmah Jeddah, asuransi umrah Saudi.
  [S1] 0700 U&H (29) #1 dan 0900 U&H (29) #2: dua topik berbeda, HAJI PLUS dan UMROH. Calon: rilis pusat 1 Des sanksi/escrow/verifikasi PPIU (lihat syarat dobel di atas; maks 1 artikel), berita umrah/haji khusus 48 jam (Antara/detik/Kompas/Republika), HIMPUH info regulasi haji khusus/umrah id >5394, regulasi Saudi umrah (SPA). Foto haji = rombongan Armuzna (thumbnail haji.go.id Mei–Juni 2026 /api/news page 9–12, cek spanduk/KBIHU; album HAJJ 1447 sudah habis 7 hari); foto umrah = suasana umrah.
  [S2] 0740 Berita (23) #1 dan 1020 Berita (23) #2: WAJIB cek BPKH dulu (www.bpkh.go.id/publikasi/siaran-pers; sudah: ASRRAT Platinum 20154, ISO 19723, saldo nilai manfaat/e-wallet 19464); lalu Kemenag/halal/pesantren/ekonomi syariah/zakat-wakaf 48 jam, beda dari semua c[23] 14 hari (bukan KUA wakaf, pascabanjir, robotika, RPH halal). Lakukan juga RISET TOPIK VIRAL (tulis `ronde-a-1202/viral.txt`, 3-5 topik + status lolos/gugur); topik viral yang lolos boleh dipakai S2 atau ditinggalkan catatan untuk slot lain.
  [S3] 0820 Fiqih (26): manasik UMRAH (NU Online/MUI/Muhammadiyah), beda dari c[26]/c[30]/c[29] fiqih 14 hari (bukan sa'i saat haid, popok, umrah berulang, mahram, salat sunah setelah Subuh, istihadhah, rukun haji). 0940 Sejarah Islam (27) 250-450 kata: tempat bersejarah Makkah/Madinah/Thaif yang belum ditulis 14 hari (bukan Al-Mustarah, Al-Ghamamah, Bustan AlMustadal, Makkah-Bakkah); foto asli tempat itu dengan identitas tertulis (CC BY tidak dipakai kecuali masjid yang diberitakan dengan kredit kecil).
  [S4] 1140 MEDIA ARAB (29 atau 25): berita Saudi 48–72 jam (SPA portalapi/Arab News) relevan jemaah, belum ditulis (beda dari King Salman Gate, asuransi umrah, mushaf Andalusia, GASTAT), foto SPA (crop logo, kredit "Foto: SPA"). Tulis juga `ronde-a-1202/nusuk.txt` SEGERA (kabar Nusuk BARU setelah 1 Des 03:51 UTC: ada/kosong + sumber) — S7 membacanya.
  [S5] 1220 Tanya Jawab (30): satu pertanyaan jemaah UMROH/haji khusus berbasis rujukan ulama/regulasi, beda dari c[30]/c[26] 14 hari, s.d. 700 kata. 1300 U&H (29) #3: UMROH atau HAJI PLUS, beda dari S1 (cek PILIHAN.txt 0700/0900), mis. TIPS HIMPUH/SPA/KJRI resmi atau berita umrah 48 jam.
  [S6] 1100 Kegiatan (24): lihat bagian Kegiatan.
  [S7] 0800 dan 1040 SLOT TENGAH NUSUK (29): WAJIB diisi. (0) kabar Nusuk baru (cek ../nusuk.txt) atau ULASAN FITUR/LAYANAN Nusuk yang BELUM ditulis 14 hari (sudah: Raudhah 365 hari, Mosque Status, Maps, zamzam, SIM/eSIM, Souq, Virtual Motawef, syarat penggunaan, data paspor, dompet/IBAN, status visa, hadiah umrah, kartu hilang, AI 180 bahasa, kiblat/waktu salat, hotel, tiket pesawat, khutbah Haram live) dari sumber resmi terbaca (App Store penjual Ministry of Hajj and Umrah id 6469515422, umrah.nusuk.sa, haj.gov.sa, SPA). Gambar utama fitur Nusuk = layar resmi App Store di atas foto asli (lihat aturan; contoh ronde-b-1201/1600 & 1840 scripts). (1) bila tak ada, TIPS resmi (NU Online fiqih praktis, SPA imbauan, haj.gov.sa) beda dari S8. Dua slot topik berbeda.
  [S8] 1320 SLOT TENGAH (29): WAJIB diisi: TIPS dari sumber tips resmi (SPA imbauan otoritas Haramain/Kemenhaj Saudi 72 jam, haj.gov.sa, haji.go.id imbauan umrah, NU Online) untuk jemaah UMRAH, beda dari S7 & 14 hari. 1420 Dunia islam (25): kabar Saudi/dunia Muslim 48-72 jam relevan jemaah (SPA API, Arab News RSS), beda c[25] 14 hari & beda MEDIA ARAB S4 (cek PILIHAN.txt 1140). Tanpa politik/militer.
  [S9] 1340 Berita (23) #3: perlindungan jemaah UMROH/imigrasi/bandara/kesehatan atau Kemenag/BPJPH/zakat 72 jam, tanpa nama travel; beda S2 (cek PILIHAN.txt 0740/1020) dan 14 hari.

## Lingkungan
- Python gambar: `python3` sistem (Pillow tersedia; /tmp/v tidak ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1202/<SLOT>/` (SLOT mis. `0700`). Unduhan mentah di `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (total 3-5 tag termasuk 34 "elharamain wisata").
- Link internal: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK membuatnya. Tulis prompt Inggris lengkap (gaya foto dokumenter sesuai aturan, wajah Indonesia/Arab, tanpa teks/logo/masjid) di `images.N.ai_prompt`, biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-12-02T07:00:00",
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
Cek akhir: `python3 /home/khaeruddien/elharamain-news/ronde-a-1202/fin.py <SLOT_DIR>` (hitung kata, frasa terlarang, CTA, pembuka). 450-600 kata (Kegiatan 450-650, Sejarah 250-450, TJ s.d. 700). Tanpa tanda pisah panjang (—), tanpa subjudul/bullet. Link keluar MAKSIMAL 1 (sumber utama); link internal, CTA WA, elharamainwisata.com tidak dihitung.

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
- Isi sisipan: `python3 /home/khaeruddien/elharamain-news/ronde-a-1202/fin.py <SLOT_DIR> '{"2":[ID,"URL_large_atau_source_url"]}'` → final.html.
- Sebelum posts-create, cek `wpcom-mcp-posts-list` status future after 2026-12-02T00:00 agar slotmu belum terisi (jangan dobel). Lalu posts-create: status "future", date "2026-12-02THH:MM:00", title, content=isi final.html, excerpt, categories [ID], tags, featured_media, meta {"jetpack_publicize_feature_enabled": false}. Periksa _content_warnings (meta_keys_dropped normal).
- DILARANG publish langsung, mengubah post lain. Bila status future ditolak → draft dan laporkan.
- Tulis `<SLOT>/POSTED.txt`: post id, jam, media id per gambar.
- Bila ilustrasi AI diperlukan (berita negatif): pakai wpcom-media-generate (aspect_ratio 16:9, caption "Ilustrasi", prompt foto dokumenter sesuai aturan), lalu unduh hasil `-768x...` dan Read untuk gerbang gambar; buat ulang bila aneh.

- Tambahan 1 Des: CC BY / CC BY-SA Wikimedia TIDAK dipakai kecuali foto tokoh/masjid yang diberitakan. Untuk tiap gambar tulis di `seen`: "judul tertebak karena gambar menunjukkan ___". Fitur Nusuk → layar resmi App Store. Gambar utama BUKAN kartu/potongan dokumen.
- Jadwal: bila waktu sudah lewat/kurang 30 menit dari slot saat posts-create, JANGAN buat; laporkan ke induk (induk menggeser).
## Kegiatan [S6]
Baca kegiatan-1201/klaim.txt & kegiatan-1130/klaim.txt. SEMUA grup 1448 H/6.NOVEMBER sudah diberitakan. Telusuri folder 1448 H (album 1cmzsm7NsKxb9LB_DqHzEuigNgm4frkNv → 1448 H → folder bulan terbaru, mis. 7.DESEMBER atau grup akhir November) untuk grup baru yang belum diberitakan (cek judul c[24]: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"`). Bila tidak ada grup baru, ambil grup lama (1447 H/HAJI 2026) dengan TEMA yang belum pernah ditulis untuk grup itu. Tulis klaim SEGERA ke kegiatan-1202/klaim.txt. Tanpa tanggal keberangkatan di teks mana pun (cukup "Group <Bulan Tahun> <Paket>"); tanpa maskapai/kota asal/bandara/nama hotel; jangan jam dari nama berkas WhatsApp; jangan kalimat meta foto; masjid/tempat disebut hanya bila identitasnya terbukti. Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata"; 2-3 sisipan; hindari kursi roda/stroller/close-up wajah anak/rombongan lain (periksa tepi foto). Skrip lembar kontak: ronde-a-1202/sheet.py. Setelah selesai tambahkan "-> SELESAI <jam> (Ronde A 11:00): post ... ; grup bebas tersisa: ..." ke klaim.txt.
