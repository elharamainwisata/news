# Brief subagen Ronde A, Jumat 4 Des 2026 (dibuat agen News ±01:10 WIB)

Kamu menyiapkan ARTIKEL dan MENJADWALKANNYA SENDIRI di WordPress (status future). TARGET: semua post jadi ≤ 03:00 WIB (cek `TZ=Asia/Jakarta date`). Ronde B mulai 02:30 dan membaca PILIHAN.txt kita, jadi tulis PILIHAN.txt SEDINI MUNGKIN. Selesaikan SATU artikel sampai post terjadwal dulu, baru artikel berikutnya. SOP baru sejak 3 Des: 22 artikel/hari, Ronde A 11 slot 07:00-13:40 tiap 40 menit, tanpa slot tengah.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, GAMBAR & GERBANG GAMBAR, haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu.
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`. (topik-prioritas.md hanya berlaku 3 Des; kedua item sudah dikerjakan/digugurkan: Kompetisi Nusuk = 20757, durasi 25 hari gugur → JANGAN ditulis lagi.)
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Jatah haji reguler hari ini (maks 1) HANYA boleh dipakai S5 (cadangan 0940); subagen lain DILARANG menulis haji reguler. Berita haji reguler tingkat daerah (Kanwil/kab/kota: pelunasan reguler daerah Sulsel/Sumsel/Pasaman, bimtek petugas kloter DKI, FGD petugas Sulbar, pendamping lansia Mukomuko, KBIHU Jambi, rakor/anggaran/DWP/arisan/humas/doorprize/HAM daerah) TIDAK diambil.
- Judul situs 19 Nov–3 Des (publish; format: id tanggal c[kat] judul | url foto utama): `/home/khaeruddien/elharamain-news/ronde-a-1204/judul_14hari.txt` (urut terbaru). Topik WAJIB beda dari semua itu; cek isi badan post bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). PERHATIAN: seri 11 artikel Haji Khusus 2027 (20642-20664, terbit 2-3 Des dini hari) sudah memuat: kuota 2027 221 ribu/17.680 khusus, kloter pertama 11 April & wukuf 15 Mei, lima prioritas haji Saudi 2027 & visa sebelum 1 Syawal, standar hotel 30 menit & bus 5 tahun, pelunasan haji khusus 63%/cadangan 55%/tahap 2, lansia 336, istithaah, peta nomor porsi, potret demografi. JANGAN didobel. Seri Edukasi Haji Khusus 2027 (tag 2115) juga jangan didobel.
- Hindari: draft lama yang ditahan (Pohuwato biometrik, PLHUT Manggarai, Dairi majelis taklim, visitasi Bogor, 311 calon PHD Jateng, KSrelief Flores, KBIHU Jabar, STAIN Majene, salat sunah selepas Subuh/Asar 20610) dan berita serangan/militer/politik. Rilis escrow PPIU / 1.499 PPIU sanksi / Kepri pengawasan PPIU Batam / pagu umrah Rp29,6 juta & daftar travel sehat / Mudzakarah iddah-haid / biaya haji 2027 tetap meski dolar Rp18.400 / Kompetisi Nusuk SUDAH ditulis (20381, 20319, 20503, 20453, 20749, 20756, 20803, 20757) → jangan.
- NAMA TRAVEL LAIN DILARANG disebut sama sekali (termasuk di slug link; lepas link bila slug memuat nama travel).
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-?-1127, ronde-?-1128, ronde-a-1129, ronde-b-1130, ronde-?-1201, ronde-?-1202, ronde-?-1203, ganti-foto-haji-khusus-2026-12-02 (article.json field images/evidence) dan URL foto utama di judul_14hari.txt.
- Daftar rilis haji.go.id terbaru (pusat 50 + 10/provinsi): `ronde-a-1204/rilis.txt` (tanggal UTC | provinsi | judul | slug). Detail `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek HTTP 200). Satu rilis = satu artikel; tulis rilis yang kamu pakai di PILIHAN.txt.
- HIMPUH: https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`, terbaca curl). Hanya tips/panduan & info regulasi; tanpa nama travel/anggota/kasus/promosi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". SUDAH dipakai (id blog): 3612 3906 5136 5137 5149 5157 5199 5220 5234 5235 5271 5273 5287 5291 5292 5294 5301 5304 5314 5318 5320 5322 5323 5328 5339 5340 5368 5369 5371 5372 5384 5385 5417 5425. Digugurkan sebelumnya: 5390, 5394, 5391. Cari id baru dulu.
- Nusuk: www.nusuk.sa memblokir bot — jangan diakali. SPA: `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en` (curl; teks + foto portalcdn). Arab News RSS: https://www.arabnews.com/rss.xml. Kredit SPA: `ronde-a-1204/tools/spa_credit.py`.

## SLOT HARI INI, Jumat 4 Des 2026 (Ronde A 11 artikel, tanggal post 2026-12-04)
Tulis pilihanmu ke `<SLOT>/PILIHAN.txt` SEDINI MUNGKIN (topik + sumber + file foto) dan cek PILIHAN.txt slot lain sebelum menulis; bila bentrok, yang menulis lebih dulu menang. Ronde B (mulai 02:30) mengambil sisanya. Calon di bawah UNIK per slot; jangan memakai calon milik slot lain.
  [S1] 0700 U&H (29) #1 HAJI PLUS/UMROH: rilis sulsel 3 Des "Kemenhaj Sulsel Tegaskan Larangan 'Pinjam Siskopatuh' dan Travel Umrah Jual Paket Haji Khusus" (slug kemenhaj-sulsel-tegaskan-larangan-pinj…, lihat rilis.txt) — sudut aturan/pembinaan + cara jemaah memastikan PPIU/PIHK berizin; TANPA nama travel apa pun. Bila isinya memuat kasus/korban penipuan → foto resmi lembaga/ilustrasi (bukan foto Elharamain). Cadangan unik: rilis umrah/haji khusus pusat/provinsi 48 jam lain yang belum dipakai. 1300 U&H (29) #3 UMROH: TIPS HIMPUH id BARU (umrah) atau imbauan umrah resmi SPA/haj.gov.sa 72 jam; beda dari semua tips 14 hari (tawaf 7 tahap 20791, doa batas Tanah Haram 20771, NCM hujan 20761).
  [S2] 0740 Berita (23) #1 dan 1220 Berita (23) #2: WAJIB cek BPKH dulu (www.bpkh.go.id/publikasi/siaran-pers; sudah: ASRRAT 20154, ISO 19723, saldo/e-wallet 19464, Rumah Zakat 19153, Lazismu 18803, nilai manfaat haji khusus 19116). Calon unik: rilis pusat 3 Des "Tata Kelola Keuangan Haji, Kemenhaj Tekankan Akuntabilitas Anggaran" (sudut layanan jemaah, bukan rapat internal; bila hanya seremonial, gugurkan) dan rilis kepri 3 Des "Kemenhaj Kepri ... Pelatihan Tour Leader International (Umrah)"; lainnya Kemenag/halal/pesantren/ekonomi syariah/zakat-wakaf 48 jam beda dari c[23] 14 hari. Lakukan RISET TOPIK VIRAL (tulis `ronde-a-1204/viral.txt`, 3-5 topik + status lolos/gugur).
  [S3] 0900 Fiqih (26): calon unik rilis kepri 3 Des "Kepala Kemenhaj Batam Ikuti Sosialisasi SOP Pembayaran dan Pelaporan Dam Haji 1448H/2027M" → sudut FIKIH DAM (jenis dam tamattu/qiran, waktu & tempat penyembelihan) dengan rujukan ulama (NU Online/MUI/Muhammadiyah) + ketentuan SOP yang tertulis di rilis; berlaku juga bagi jemaah haji khusus. Cadangan: rilis pusat 2 Des "Direktur Bina Jemaah Haji Tekankan Fikih Kemudahan..." (sudut fikih). Beda dari fiqih 14 hari (iddah/haid Mudzakarah 20756, plontos, rukun haji, sa'i haid, makmum depan imam, topi/payung ihram, salat jenazah, rukun Yamani, ramal, iqamah saat tawaf, ihram bersyarat, Hajar Aswad isyarat, makmum dari hotel, salat sunah Subuh/Asar).
  [S4] 1140 MEDIA ARAB (29 atau 25): berita Saudi 48–72 jam (SPA portalapi/Arab News) relevan jemaah, belum ditulis 14 hari, foto SPA (crop logo, kredit "Foto: SPA"). Tulis juga `ronde-a-1204/nusuk.txt` SEGERA (kabar Nusuk BARU setelah 3 Des 01:00 WIB: ada/kosong + sumber) — S7 membacanya.
  [S5] 0940 U&H (29) #2 HAJI KHUSUS: rilis sumut 3 Des "Kemenhaj Kota Binjai Gelar Sosialisasi Kebijakan Pendaftaran dan Pembatalan Haji Khusus" → sudut aturan pendaftaran & pembatalan haji khusus yang tertulis (cocokkan regulasi resmi; jangan dobel seri Haji Khusus 2027/tag 2115 — cek isi). Bila isinya tipis/seremonial: cadangan rilis pusat 3 Des "Menhaj: Kemenhaj Perkuat Layanan dan Pengawasan Haji 2027" (HAJI REGULER nasional, pakai jatah 1/hari; jangan dobel 20803/kuota/seri) atau "Kemenhaj Matangkan Persiapan Haji 2027, Operasional Dimulai 10 April" (cek dobel seri: kloter 11 April sudah). 1340 Dunia islam (25): kabar Saudi/dunia Muslim 48-72 jam relevan jemaah (SPA API, Arab News RSS), beda c[25] 14 hari & beda MEDIA ARAB S4 (cek 1140/PILIHAN.txt). Tanpa politik/militer.
  [S6] 1100 Kegiatan (24): lihat bagian Kegiatan.
  [S7] 0820 Nusuk (29) #1 dan 1020 Nusuk (29) #2: (0) kabar Nusuk baru (cek ../nusuk.txt) atau ULASAN FITUR/LAYANAN Nusuk yang TIDAK ditulis 14 hari (grep -i nusuk judul_14hari.txt; yang sudah: Kompetisi, Explore, Sertifikat, Pendamping/Family, izin anak, Nusuk Hajj, tiket pesawat, hotel, kiblat/salat, Nusuk AI, Raudhah, syarat akun, data paspor, Mosque Status, SIM/eSIM, Souq, Maps, zamzam, Motawef, mushaf/kuis, hadiah umrah, status visa, dompet Nusuk Umrah, akun pengunjung, telat izin umrah, tanpa kuota). Calon bebas (>14 hari): Nusuk Wallet (aplikasi), pemesanan kereta Haramain lewat Nusuk, Kartu Nusuk digital; sumber resmi terbaca (App Store penjual Ministry of Hajj and Umrah id 6469515422, umrah.nusuk.sa, haj.gov.sa, SPA). (1) bila tidak ada: TIPS NUSUK/HIMPUH resmi kategori 29 (id HIMPUH baru, beda dari S1). Gambar utama fitur Nusuk = layar resmi App Store di atas foto asli (contoh ronde-b-1201/1600 & 1840 scripts, ronde-a-1202/0800/scripts, ronde-a-1203/1020).

## Lingkungan
- Python gambar: `python3` sistem (Pillow tersedia; /tmp/v tidak ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1204/<SLOT>/` (SLOT mis. `0700`). Unduhan mentah di `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (total 3-5 tag termasuk 34 "elharamain wisata").
- Link internal: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK membuatnya. Tulis prompt Inggris lengkap (gaya foto dokumenter sesuai aturan, wajah Indonesia/Arab, tanpa teks/logo/masjid) di `images.N.ai_prompt`, biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-12-04T07:00:00",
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
Cek akhir: `python3 /home/khaeruddien/elharamain-news/ronde-a-1204/fin.py <SLOT_DIR>` (hitung kata, frasa terlarang, CTA, pembuka). 450-600 kata (Kegiatan 450-650, Sejarah 250-450, TJ s.d. 700). Tanpa tanda pisah panjang (—), tanpa subjudul/bullet. Link keluar MAKSIMAL 1 (sumber utama); link internal, CTA WA, elharamainwisata.com tidak dihitung.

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
- Isi sisipan: `python3 /home/khaeruddien/elharamain-news/ronde-a-1204/fin.py <SLOT_DIR> '{"2":[ID,"URL_large_atau_source_url"]}'` → final.html.
- Sebelum posts-create, cek `wpcom-mcp-posts-list` status future after 2026-12-04T00:00 agar slotmu belum terisi (jangan dobel). Lalu posts-create: status "future", date "2026-12-04THH:MM:00", title, content=isi final.html, excerpt, categories [ID], tags, featured_media, meta {"jetpack_publicize_feature_enabled": false}. Periksa _content_warnings (meta_keys_dropped normal).
- DILARANG publish langsung, mengubah post lain. Bila status future ditolak → draft dan laporkan.
- Tulis `<SLOT>/POSTED.txt`: post id, jam, media id per gambar.
- Bila ilustrasi AI diperlukan (berita negatif): pakai wpcom-media-generate (aspect_ratio 16:9, caption "Ilustrasi", prompt foto dokumenter sesuai aturan), lalu unduh hasil `-768x...` dan Read untuk gerbang gambar; buat ulang bila aneh.

- Tambahan 1 Des: CC BY / CC BY-SA Wikimedia TIDAK dipakai kecuali foto tokoh/masjid yang diberitakan. Untuk tiap gambar tulis di `seen`: "judul tertebak karena gambar menunjukkan ___". Fitur Nusuk → layar resmi App Store. Gambar utama BUKAN kartu/potongan dokumen.
- Jadwal: bila waktu sudah lewat/kurang 30 menit dari slot saat posts-create, JANGAN buat; laporkan ke induk (induk menggeser).
## Kegiatan [S6]
Baca kegiatan-1203/klaim.txt & kegiatan-1202/klaim.txt (grup 1448 H November: 23 NOV PLATINUM 20504 & 20770, 23 NOV SILVER 20595 & 20787 sudah diberitakan 2x). Telusuri folder 1448 H (album 1cmzsm7NsKxb9LB_DqHzEuigNgm4frkNv → 1448 H → folder bulan terbaru, cek apakah ada folder Desember/grup baru) untuk grup baru yang belum diberitakan (cek judul c[24]: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"`). Bila tidak ada grup baru, ambil grup lama (1448 H/1447 H/HAJI 2026) dengan TEMA yang belum pernah ditulis untuk grup itu (sisa bebas menurut klaim 3 Des: 23 NOV PLATINUM lembah unta/ATV, tawaf siang dekat Ka'bah; SILVER Pameran Wahyu/bingkisan bus — lemah). Ronde B (18:20) akan memilih grup lain, jadi tulis klaim SEGERA ke kegiatan-1204/klaim.txt. Tanpa tanggal keberangkatan di teks mana pun (cukup "Group <Bulan Tahun> <Paket>"); tanpa maskapai/kota asal/bandara/nama hotel; jangan jam dari nama berkas WhatsApp; jangan kalimat meta foto; masjid/tempat disebut hanya bila identitasnya terbukti. Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata"; 2-3 sisipan; hindari kursi roda/stroller/close-up wajah anak/rombongan lain (periksa tepi foto). Skrip lembar kontak: ronde-a-1204/sheet.py. Setelah selesai tambahkan "-> SELESAI <jam> (Ronde A 11:00): post ... ; grup/tema bebas tersisa: ..." ke klaim.txt.
