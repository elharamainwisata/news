# Brief subagen Ronde A, Kamis 3 Des 2026 (dibuat agen News ±01:10 WIB)

Kamu menyiapkan ARTIKEL dan MENJADWALKANNYA SENDIRI di WordPress (status future). TARGET: semua post jadi ≤ 03:00 WIB (cek `TZ=Asia/Jakarta date`). Ronde B mulai 02:30 dan membaca PILIHAN.txt kita, jadi tulis PILIHAN.txt SEDINI MUNGKIN. Selesaikan SATU artikel sampai post terjadwal dulu, baru artikel berikutnya. SOP baru sejak 3 Des: 22 artikel/hari, Ronde A 11 slot 07:00-13:40 tiap 40 menit, tanpa slot tengah.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, GAMBAR & GERBANG GAMBAR, haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu.
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md` dan `/home/khaeruddien/elharamain-news/routine/topik-prioritas.md` (topik prioritas Bos 3 Des: item 1 dipegang S1 slot 0700, item 2 dipegang S7 slot 0820).
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Jatah haji reguler hari ini (maks 1) DIPAKAI S1 untuk topik prioritas "durasi haji reguler 2027" bila terverifikasi; subagen lain DILARANG menulis haji reguler. Berita haji reguler tingkat daerah (Kanwil/kab/kota: pelunasan reguler daerah Sulsel/Sumsel/Pasaman, bimtek petugas kloter DKI, FGD petugas Sulbar, pendamping lansia Mukomuko, KBIHU Jambi, rakor/anggaran/DWP/arisan/humas/doorprize/HAM daerah) TIDAK diambil.
- Judul situs 18 Nov–3 Des (publish; format: id tanggal c[kat] judul | url foto utama): `/home/khaeruddien/elharamain-news/ronde-a-1203/judul_14hari.txt` (urut terbaru). Topik WAJIB beda dari semua itu; cek isi badan post bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). PERHATIAN: seri 11 artikel Haji Khusus 2027 (20642-20664, terbit 2-3 Des dini hari) sudah memuat: kuota 2027 221 ribu/17.680 khusus, kloter pertama 11 April & wukuf 15 Mei, lima prioritas haji Saudi 2027 & visa sebelum 1 Syawal, standar hotel 30 menit & bus 5 tahun, pelunasan haji khusus 63%/cadangan 55%/tahap 2, lansia 336, istithaah, peta nomor porsi, potret demografi. JANGAN didobel. Seri Edukasi Haji Khusus 2027 (tag 2115) juga jangan didobel.
- Hindari: draft lama yang ditahan (Pohuwato biometrik, PLHUT Manggarai, Dairi majelis taklim, visitasi Bogor, 311 calon PHD Jateng, KSrelief Flores, KBIHU Jabar, STAIN Majene, salat sunah selepas Subuh/Asar 20610) dan berita serangan/militer/politik. Rilis escrow PPIU / 1.499 PPIU sanksi / Kepri pengawasan PPIU Batam SUDAH ditulis (20381, 20319, 20503, 20453) → jangan.
- NAMA TRAVEL LAIN DILARANG disebut sama sekali (termasuk di slug link; lepas link bila slug memuat nama travel).
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-112*, ronde-b-112*, ronde-?-1201, ronde-?-1202, ronde-a-1129, ronde-b-1130, ganti-foto-haji-khusus-2026-12-02 (article.json field images/evidence) dan URL foto utama di judul_14hari.txt.
- Daftar rilis haji.go.id terbaru (pusat 50 + 10/provinsi): `ronde-a-1203/rilis.txt` (tanggal UTC | provinsi | judul | slug). Detail `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek HTTP 200). Satu rilis = satu artikel; tulis rilis yang kamu pakai di PILIHAN.txt.
- HIMPUH: https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`, terbaca curl). Hanya tips/panduan & info regulasi; tanpa nama travel/anggota/kasus/promosi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". SUDAH dipakai (id blog): 3612 3906 5136 5137 5149 5157 5199 5220 5234 5235 5271 5273 5287 5291 5292 5294 5301 5304 5314 5318 5320 5322 5323 5328 5339 5340 5368 5369 5371 5372 5384 5385 5417 5425. Digugurkan sebelumnya: 5390, 5394, 5391. Cari id baru dulu.
- Nusuk: www.nusuk.sa memblokir bot — jangan diakali. SPA: `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en` (curl; teks + foto portalcdn). Arab News RSS: https://www.arabnews.com/rss.xml. Kredit SPA: `ronde-a-1203/tools/spa_credit.py`.

## SLOT HARI INI, Kamis 3 Des 2026 (Ronde A 11 artikel)
Tulis pilihanmu ke `<SLOT>/PILIHAN.txt` SEDINI MUNGKIN (topik + sumber + file foto) dan cek PILIHAN.txt slot lain sebelum menulis; bila bentrok, yang menulis lebih dulu menang. Ronde B (mulai 02:30) mengambil sisanya, jadi pilih berita PALING SEGAR untuk Ronde A.
  [S1] 0700 U&H (29) #1: TOPIK PRIORITAS 1 "durasi haji reguler 2027 / jemaah stay 25 hari" — tulis HANYA bila terverifikasi dari sumber resmi atau media kredibel yang dibaca langsung (haji.go.id API cari "hari"/"durasi"/"masa tinggal", Antara, Kompas, Detik, Republika). Sudut: apa kata Kemenhaj + artinya bagi calon jemaah haji khusus/plus (jangan mengarang durasi haji khusus bila tidak tertulis; jangan dobel 20662/20664). Topic_type HAJI REGULER (jatah 1/hari). Bila TIDAK terverifikasi: gugurkan (catat alasan) dan tulis berita HAJI PLUS/UMROH 48 jam lain. Foto haji = rombongan Armuzna (thumbnail haji.go.id Mei–Juni 2026 /api/news page 9–12; cek spanduk/KBIHU; album HAJJ 1447 sesi Armuzna sudah habis 7 hari). 1300 U&H (29) #3: UMROH (berita umrah 48 jam, regulasi Saudi umrah via SPA, atau TIPS HIMPUH id baru), beda dari S5 (cek 0940/PILIHAN.txt).
  [S2] 0740 Berita (23) #1 dan 1220 Berita (23) #2: WAJIB cek BPKH dulu (www.bpkh.go.id/publikasi/siaran-pers; sudah: ASRRAT 20154, ISO 19723, saldo/e-wallet 19464, Rumah Zakat 19153, Lazismu 18803, nilai manfaat haji khusus 19116); lalu Kemenag/halal/pesantren/ekonomi syariah/zakat-wakaf 48 jam, beda dari semua c[23] 14 hari (bukan Al-Qur'an braille, dana abadi pesantren, delegasi zakat UIN, musyrif pesantren, lumbung pangan wakaf). Lakukan RISET TOPIK VIRAL (tulis `ronde-a-1203/viral.txt`, 3-5 topik + status lolos/gugur).
  [S3] 0900 Fiqih (26): manasik UMRAH/haji berbasis kajian ulama (NU Online/MUI/Muhammadiyah). Calon kuat: rilis pusat haji.go.id 2 Des "Kemenhaj Perkuat Panduan Fikih Haji Ramah Perempuan dalam Mudzakarah Perhajian Indonesia 2026" dan 1 Des "Mudzakarah Perhajian Bahas 9 Isu Krusial, dari Wukuf hingga Demensia" (pilih SATU rilis, sudut fikih, tetap rujuk ulama; bila sudutnya haji reguler murni, ambil sudut yang berlaku umum termasuk haji khusus). Beda dari fiqih 14 hari (sa'i saat haid, popok, umrah berulang, mahram, salat sunah Subuh/Asar, istihadhah, rukun haji, tahalul plontos, lupa hitungan tawaf, talbiyah perempuan, lewat depan orang salat, fidyah puasa).
  [S4] 1140 MEDIA ARAB (29 atau 25): berita Saudi 48–72 jam (SPA portalapi/Arab News) relevan jemaah, belum ditulis 14 hari, foto SPA (crop logo, kredit "Foto: SPA"). Tulis juga `ronde-a-1203/nusuk.txt` SEGERA (kabar Nusuk BARU setelah 2 Des 05:00 WIB: ada/kosong + sumber; termasuk Nusuk Challenge) — S7 membacanya.
  [S5] 0940 U&H (29) #2: HAJI PLUS/UMROH, berita 48 jam (haji.go.id pusat/provinsi umrah-haji khusus, Antara/Detik/Kompas/Republika, SPA) atau TIPS resmi (haj.gov.sa, SPA imbauan, KJRI); beda dari S1. 1340 Dunia islam (25): kabar Saudi/dunia Muslim 48-72 jam relevan jemaah (SPA API, Arab News RSS), beda c[25] 14 hari & beda MEDIA ARAB S4 (cek 1140/PILIHAN.txt). Tanpa politik/militer.
  [S6] 1100 Kegiatan (24): lihat bagian Kegiatan.
  [S7] 0820 Nusuk (29) #1: TOPIK PRIORITAS 2 "Explainer Nusuk Challenge" (apa itu, hadiah sesuai yang tertulis, cara ikut via situs/aplikasi resmi, imbauan waspada link/kode palsu & jangan bagikan data pribadi; "per Desember 2026"; beda sudut dari 17664 kompetisi Nusuk, 18772 & 19655 WNI pemenang — baca isinya; tanpa kode referral orang). Sumber resmi yang terbaca (SPA, Arab News, services.nusuk.sa bila terbaca tanpa mengakali, App Store). Gambar: layar resmi bila ada; bila tidak, foto asli relevan (bukan kartu teks). Bila fakta tak cukup terverifikasi → gugurkan dan isi ULASAN/TIPS Nusuk lain. 1020 Nusuk (29) #2: kabar Nusuk baru (cek ../nusuk.txt) atau ULASAN FITUR/LAYANAN Nusuk yang BELUM ditulis 14 hari (cek judul "Nusuk" di judul_14hari.txt) dari sumber resmi terbaca (App Store penjual Ministry of Hajj and Umrah id 6469515422, umrah.nusuk.sa, haj.gov.sa, SPA); bila tidak ada, TIPS resmi (haj.gov.sa/SPA/HIMPUH) kategori 29. Gambar utama fitur Nusuk = layar resmi App Store di atas foto asli (contoh ronde-b-1201/1600 & 1840 scripts, ronde-a-1202/0800/scripts).

## Lingkungan
- Python gambar: `python3` sistem (Pillow tersedia; /tmp/v tidak ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1203/<SLOT>/` (SLOT mis. `0700`). Unduhan mentah di `raw/`.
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
Cek akhir: `python3 /home/khaeruddien/elharamain-news/ronde-a-1203/fin.py <SLOT_DIR>` (hitung kata, frasa terlarang, CTA, pembuka). 450-600 kata (Kegiatan 450-650, Sejarah 250-450, TJ s.d. 700). Tanpa tanda pisah panjang (—), tanpa subjudul/bullet. Link keluar MAKSIMAL 1 (sumber utama); link internal, CTA WA, elharamainwisata.com tidak dihitung.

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
- Isi sisipan: `python3 /home/khaeruddien/elharamain-news/ronde-a-1203/fin.py <SLOT_DIR> '{"2":[ID,"URL_large_atau_source_url"]}'` → final.html.
- Sebelum posts-create, cek `wpcom-mcp-posts-list` status future after 2026-12-03T00:00 agar slotmu belum terisi (jangan dobel). Lalu posts-create: status "future", date "2026-12-03THH:MM:00", title, content=isi final.html, excerpt, categories [ID], tags, featured_media, meta {"jetpack_publicize_feature_enabled": false}. Periksa _content_warnings (meta_keys_dropped normal).
- DILARANG publish langsung, mengubah post lain. Bila status future ditolak → draft dan laporkan.
- Tulis `<SLOT>/POSTED.txt`: post id, jam, media id per gambar.
- Bila ilustrasi AI diperlukan (berita negatif): pakai wpcom-media-generate (aspect_ratio 16:9, caption "Ilustrasi", prompt foto dokumenter sesuai aturan), lalu unduh hasil `-768x...` dan Read untuk gerbang gambar; buat ulang bila aneh.

- Tambahan 1 Des: CC BY / CC BY-SA Wikimedia TIDAK dipakai kecuali foto tokoh/masjid yang diberitakan. Untuk tiap gambar tulis di `seen`: "judul tertebak karena gambar menunjukkan ___". Fitur Nusuk → layar resmi App Store. Gambar utama BUKAN kartu/potongan dokumen.
- Jadwal: bila waktu sudah lewat/kurang 30 menit dari slot saat posts-create, JANGAN buat; laporkan ke induk (induk menggeser).
## Kegiatan [S6]
Baca kegiatan-1202/klaim.txt & kegiatan-1201/klaim.txt. Grup 1448 H November (23 NOV PLATINUM 20504, 23 NOV SILVER 20595) sudah diberitakan. Telusuri folder 1448 H (album 1cmzsm7NsKxb9LB_DqHzEuigNgm4frkNv → 1448 H → folder bulan terbaru, mis. 7.DESEMBER atau grup akhir November) untuk grup baru yang belum diberitakan (cek judul c[24]: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"`). Bila tidak ada grup baru, ambil grup lama dengan TEMA yang belum pernah ditulis untuk grup itu (mis. 23 NOV SILVER: Thaif/kereta gantung #374-417, bukit Menara Jam #272-308, Jabal Rahmah #335-359 — lihat kegiatan-1202/klaim.txt). Ronde B (18:20) akan memilih grup lain, jadi tulis klaim SEGERA ke kegiatan-1203/klaim.txt. Tanpa tanggal keberangkatan di teks mana pun (cukup "Group <Bulan Tahun> <Paket>"); tanpa maskapai/kota asal/bandara/nama hotel; jangan jam dari nama berkas WhatsApp; jangan kalimat meta foto; masjid/tempat disebut hanya bila identitasnya terbukti. Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata"; 2-3 sisipan; hindari kursi roda/stroller/close-up wajah anak/rombongan lain (periksa tepi foto). Skrip lembar kontak: ronde-a-1203/sheet.py. Setelah selesai tambahkan "-> SELESAI <jam> (Ronde A 11:00): post ... ; grup/tema bebas tersisa: ..." ke klaim.txt.
