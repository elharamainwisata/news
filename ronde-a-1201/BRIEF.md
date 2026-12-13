# Brief subagen Ronde A, Selasa 1 Des 2026 (dibuat agen News ±05:15 WIB)

Kamu menyiapkan ARTIKEL dan MENJADWALKANNYA SENDIRI di WordPress (status future). TARGET: post jadi ≤ 06:30 WIB (cek `TZ=Asia/Jakarta date`); slot pertama terbit 07:00. Kerja cepat tapi aturan tetap utuh. Selesaikan SATU artikel sampai post terjadwal dulu, baru artikel kedua.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Ronde A TIDAK memakai jatah haji reguler hari ini (biarkan untuk Ronde B). Berita haji reguler tingkat daerah (Kanwil/kab/kota: pelunasan reguler daerah mis. Sulsel/Jambi, Rapimtas versi provinsi, SOP Kalsel, senam/jalan sehat/apel pegawai, DWP, koordinasi dinkes Karimun) TIDAK diambil. Rilis Rapimtas/Wamenhaj kepuasan jemaah 2027 = haji reguler nasional & Rapimtas sudah dipakai 20038 → JANGAN. Ragu reguler/daerah → ganti topik Haji Plus/Umroh.
- Judul situs 16-30 Nov (publish; format: id tanggal c[kat] judul | url foto utama): `/home/khaeruddien/elharamain-news/ronde-a-1201/judul_14hari.txt` (urut terbaru). Topik WAJIB beda dari semua itu; cek juga isi badan post bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). Seri Edukasi Haji Khusus 2027 (tag 2115, tiap 09:00 s.d. 1 Des; HARI INI 09:00 = 19034 "Kenali Enam Rukun Haji Menurut Mazhab Syafi'i" (kategori Fiqih!) → Fiqih kita JANGAN rukun haji) membahas: cek status, prioritas lansia, lunas tunda/penawaran tanpa antre, checklist dokumen, istithaah, tujuh tahapan, tiga kelompok pengisi kuota, cadangan, beda reguler-khusus, mitos, rukun haji, kalender pelunasan khusus — JANGAN dobel.
- Hindari topik draft lama yang ditahan (Pohuwato biometrik, PLHUT Manggarai, Dairi majelis taklim, visitasi Bogor, 311 calon PHD Jateng, KSrelief Flores, KBIHU Jabar, STAIN Majene) dan berita serangan/militer/politik (Houthi, pakta pertahanan, petugas haji nonmuslim = polemik).
- NAMA TRAVEL LAIN DILARANG disebut sama sekali (termasuk nama bank/travel di slug link; lepas link bila slug memuat nama travel).
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-112*, ronde-b-112*, ronde-a-1129, ronde-b-1130, perbaikan-gambar-1129, haji-khusus-2027 (article.json field images/evidence); bila ragu bandingkan gambar post via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?after=2026-11-23T00:00:00&per_page=100&_fields=id,title,jetpack_featured_media_url"`.
- Daftar rilis haji.go.id terbaru (pusat 50 + 10/provinsi): `ronde-a-1201/rilis.txt` (tanggal UTC | provinsi | judul | slug). Detail `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek HTTP 200). Rilis 26-27 Nov hampir semua Rapimtas/internal/reguler daerah (lihat atas). Rilis pusat lama yang SUDAH dipakai: Lapor Pak Haji, Satgas Istitaah, asuransi, berhak lunas, gratifikasi, 172 ribu MCU, perikanan SFDA (20039), Rapimtas (20038), Inhil haji khusus (19913), Jabar agen ilegal (19729). Cek rilis lain (umrah/PPIU/PIHK/hoaks) di rilis.txt & ppid.haji.go.id sebelum memakai.
- HIMPUH: https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`, terbaca curl). Hanya tips/panduan & info regulasi; tanpa nama travel/anggota/kasus/promosi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". SUDAH dipakai (id blog): 3612 3906 5136 5137 5149 5157 5199 5220 5234 5235 5271 5273 5291 5292 5294 5301 5314 5318 5320 5322 5323 5328 5339 5340 5368 5369 5371 5372 5384 5385; Ramadan 1448 (19922) dan Multazam (19927) juga sudah. Digugurkan kemarin: 5390 fasilitas Masjidil Haram (dobel kereta listrik 19921), 5394 Makkah Winter, 5391 visa turis (perlu konfirmasi resmi). Juga sudah: 5287, 5304 (5304 dipakai ulang hari ini slot 1300). Cari id >5394 dulu. Cek juga `grep -h himpuh ../ronde-*/*/article.json`.
- Nusuk: www.nusuk.sa memblokir bot — jangan diakali. SPA: `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en` (curl; teks + foto portalcdn). Arab News RSS: https://www.arabnews.com/rss.xml.

## SLOT HARI INI, Selasa 1 Des 2026 (Ronde A 15 artikel: 12 grid + 3 slot tengah 08:00/10:40/13:20; 09:00 diisi seri 19034 → U&H#2 di 12:00)
Rilis haji.go.id terbaru (s.d. 30 Nov 23:16 WIB): `ronde-a-1201/rilis.txt`. Tulis pilihanmu ke `<SLOT>/PILIHAN.txt` SEDINI MUNGKIN dan cek PILIHAN.txt slot lain sebelum menulis.
Topik 29-30 Nov (JANGAN diulang, lihat judul_14hari.txt teratas): PPIU 1.499 catatan (20319), Raudhah 365 hari, Bustan AlMustadal Quba, 1.964 calon petugas haji, Nikah Akbar, popok ihram lansia, Putrajaya, power bank, Imam Haram modal agama, Group Nov Silver Jabal Nur, syarat penggunaan Nusuk Umrah, salat sunah setelah Subuh/Asar, data paspor Nusuk, Al-Bassam Unaizah, Mosque Status, RUU ekonomi syariah, uang saku kurs riyal, SIM/eSIM Nusuk, Souq Nusuk, koperasi masjid, jalur Nabawi, Nusuk Maps, zamzam Nusuk, wakaf BWI, Makkah-Bakkah, kurma Madinah, Virtual Motawef.
PAKET DIPAKAI ULANG HARI INI (oleh subagen R, JANGAN dipakai slot lain): 0740 = BPJPH fasilitasi halal RPH; 0800 = Nusuk AI 180 bahasa; 1140 MEDIA ARAB = 4,09 juta jemaah umrah Q2 2026 (SPA/GASTAT); 1300 = Tips HIMPUH Tawaf Qudum (5304); 1340 = Kemenag pelatihan robotika pesantren.
  [S1] 0700 U&H (29) #1 = UMROH: rilis pusat 30 Nov "Benahi Ekosistem Umrah, Kemenhaj Wajibkan PPIU Miliki Escrow Account" (slug benahi-ekosistem-umrah-kemenhaj-wajibkan-ppiu-miliki-escrow-account-1796048115584). Beda sudut dari 20319 (1.499 PPIU catatan, terbit 30 Nov) — fokus escrow/rekening penampung & artinya bagi calon jemaah; jangan ulang angka 1.499 kecuali satu kalimat konteks + link internal 20319. Foto: thumbnail rilis bila lolos gerbang (tanpa nama travel/spanduk). 1200 U&H (29) #2 = HAJI PLUS: berita/regulasi haji khusus/PIHK terbaru (haji.go.id, HIMPUH info regulasi, Antara/detik/Kompas) yang belum ditulis 14 hari & beda dari seri Edukasi. Rilis "Menhaj: Pelunasan Bipih Haji 2027 Hampir 50 Persen" & "Skema Syarikah Berubah" = haji REGULER nasional → pakai HANYA bila isinya memuat angka/aturan haji KHUSUS yang jelas, dan sudutnya haji khusus; selain itu jangan. Foto utama = rombongan Armuzna (lihat aturan, sesi album HAJJ 1447 habis 7 hari → foto thumbnail haji.go.id Armuzna Mei–Juni 2026 di /api/news page 9–12, cek spanduk/KBIHU).
  [S2] 1020 Berita (23) #2 = WAJIB cek BPKH dulu (WebSearch/curl www.bpkh.go.id siaran pers Nov–Des 2026, beda dari BPKH 14 hari di judul_14hari); bila tak ada rilis baru, berita Kemenag/halal/ekonomi syariah/zakat/wakaf 48 jam (beda dari BPJPH halal RPH & robotika pesantren yang dipakai hari ini). Juga lakukan RISET TOPIK VIRAL (tulis ronde-a-1201/viral.txt, 3-5 topik + status lolos/gugur) dan pakai topik viral yang lolos bila cocok untuk 1020.
  [S3] 0820 Fiqih (26): manasik UMRAH (NU Online/MUI/Muhammadiyah), beda dari c[26]/c[30] 14 hari & BUKAN rukun haji (seri 09:00). 0940 Sejarah Islam (27) 250-450 kata: tempat bersejarah Makkah/Madinah/Thaif yang belum ditulis 14 hari; foto asli tempat itu dengan identitas tertulis (bukan Al-Ghamamah tanpa bukti).
  [S4] 1220 Tanya Jawab (30): satu pertanyaan jemaah UMROH/haji khusus berbasis rujukan ulama/regulasi, beda dari c[30]/c[26] 14 hari (bukan popok, bukan salat sunah setelah Subuh, bukan istihadhah). s.d. 700 kata. 1040 slot tengah (29) = ULASAN/TIPS NUSUK: cek dulu kabar Nusuk BARU 28 Nov–1 Des di SPA API (portalapi page 1-5); bila tak ada, ulasan fitur/layanan Nusuk yang BELUM ditulis 14 hari (sudah: Raudhah, Mosque Status, Maps, zamzam, SIM, Souq, Virtual Motawef, syarat penggunaan, data paspor, dompet, status visa, hadiah umrah, kartu hilang, AI 180 bahasa hari ini) dari umrah.nusuk.sa/haj.gov.sa yang terbaca. Gambar utama fitur Nusuk = tangkapan layar RESMI App Store (lihat aturan, itunes lookup id 6469515422) di atas foto asli; tanpa layar resmi untuk fitur itu → pilih topik lain.
  [S5] 1320 slot tengah (29) = TIPS resmi (SPA imbauan Kemenhaj Saudi/otoritas Haramain, haj.gov.sa, KJRI Jeddah) untuk jemaah UMRAH, beda dari 14 hari & dari slot 1040. 1420 Dunia islam (25): kabar Saudi/dunia Muslim 48-72 jam relevan jemaah (SPA API, Arab News RSS), beda c[25] 14 hari & beda MEDIA ARAB 1140 (statistik umrah). Tanpa politik/militer.
  [S6] 1100 Kegiatan (24): lihat bagian Kegiatan.

## Lingkungan
- Python gambar: `python3` sistem (Pillow tersedia; /tmp/v tidak ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1201/<SLOT>/` (SLOT mis. `0700`). Unduhan mentah di `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (total 3-5 tag termasuk 34 "elharamain wisata").
- Link internal: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK membuatnya. Tulis prompt Inggris lengkap (gaya foto dokumenter sesuai aturan, wajah Indonesia/Arab, tanpa teks/logo/masjid) di `images.N.ai_prompt`, biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-12-01T07:00:00",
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
Cek akhir: `python3 /home/khaeruddien/elharamain-news/ronde-a-1201/fin.py <SLOT_DIR>` (hitung kata, frasa terlarang, CTA, pembuka). 450-600 kata (Kegiatan 450-650, Sejarah 250-450, TJ s.d. 700). Tanpa tanda pisah panjang (—), tanpa subjudul/bullet. Link keluar MAKSIMAL 1 (sumber utama); link internal, CTA WA, elharamainwisata.com tidak dihitung.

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
- Isi sisipan: `python3 /home/khaeruddien/elharamain-news/ronde-a-1201/fin.py <SLOT_DIR> '{"2":[ID,"URL_large_atau_source_url"]}'` → final.html.
- Sebelum posts-create, cek `wpcom-mcp-posts-list` status future after 2026-12-01T00:00 agar slotmu belum terisi (jangan dobel). Lalu posts-create: status "future", date "2026-12-01THH:MM:00", title, content=isi final.html, excerpt, categories [ID], tags, featured_media, meta {"jetpack_publicize_feature_enabled": false}. Periksa _content_warnings (meta_keys_dropped normal).
- DILARANG publish langsung, mengubah post lain. Bila status future ditolak → draft dan laporkan.
- Tulis `<SLOT>/POSTED.txt`: post id, jam, media id per gambar.
- Bila ilustrasi AI diperlukan (berita negatif): pakai wpcom-media-generate (aspect_ratio 16:9, caption "Ilustrasi", prompt foto dokumenter sesuai aturan), lalu unduh hasil `-768x...` dan Read untuk gerbang gambar; buat ulang bila aneh.

- Tambahan 1 Des: CC BY / CC BY-SA Wikimedia TIDAK dipakai kecuali foto tokoh/masjid yang diberitakan. Untuk tiap gambar tulis di `seen`: "judul tertebak karena gambar menunjukkan ___". Fitur Nusuk → layar resmi App Store. Gambar utama BUKAN kartu/potongan dokumen.
- Jadwal: bila waktu sudah lewat/kurang 30 menit dari slot saat posts-create, JANGAN buat; laporkan ke induk (induk menggeser).
## Kegiatan [S6]
Baca kegiatan-1129/klaim.txt & kegiatan-1130/klaim.txt. Grup November 1448 H yang sudah dipakai: 12 NOV 12H, 15 NOV BRONZE (20225), 15 NOV SILVER (20044), 16 NOV SILVER (20329). Kandidat: 15 NOV 12 HARI BUS 1 (1lS47IC_tf8vJuwUa2hKlASpkHVsPY-Va), 15 NOV 12H BUS 2 (1nbthMqb_1dfsN2ApHxOXr0WcA36tRE2b), atau grup November lain di folder 1448 H/6.NOVEMBER yang belum diberitakan (cek judul c[24]: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"`). Tema WAJIB beda dari artikel Group November 2026 sebelumnya. Tulis klaim SEGERA ke kegiatan-1201/klaim.txt. Tanpa tanggal keberangkatan di teks mana pun (cukup "Group November 2026 12 Hari"); tanpa maskapai/kota asal/bandara/nama hotel; jangan jam dari nama berkas WhatsApp; jangan kalimat meta foto; masjid/tempat disebut hanya bila identitasnya terbukti. Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata"; 2-3 sisipan; hindari kursi roda/stroller/close-up wajah anak/rombongan lain (periksa tepi foto). Skrip lembar kontak: ronde-a-1201/sheet.py. Setelah selesai tambahkan "-> SELESAI <jam> (Ronde A 11:00): post ... ; grup bebas tersisa: ..." ke klaim.txt.

