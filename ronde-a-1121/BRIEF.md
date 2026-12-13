# Brief subagen Ronde A, Sabtu 21 Nov 2026 (dibuat agen News 09:45 WIB; run TERLAMBAT, waktu ketat)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan. TARGET SELESAI: paket siap ≤ 10:40 WIB (cek `TZ=Asia/Jakarta date`). Kerja cepat tapi aturan tetap utuh.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, KEBIJAKAN TOPIK HAJI PLUS & UMROH, TIPS NUSUK & HIMPUH, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- KEBIJAKAN: utamakan HAJI PLUS/HAJI KHUSUS dan UMROH. Ronde A hari ini TIDAK mengambil haji reguler. Berita haji reguler tingkat daerah (Kanwil/kab/kota: pelunasan reguler, paspor, manasik reguler, porsi wafat, UMKM, seremoni, senam/jalan sehat pegawai) TIDAK diambil.
- Judul situs 6-21 Nov: `/home/khaeruddien/elharamain-news/ronde-a-1121/judul_14hari.txt` (urut terbaru, format: id tanggal c[kategori] judul). Topik WAJIB beda dari semua itu; cek juga isi badan post kemarin bila topik mirip (`curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts/<id>?_fields=content"`). Seri Edukasi Haji Khusus 2027 (tag 2115, 18998, 19023-19034, tiap 09:00) membahas: cek status, prioritas lansia, lunas tunda/penawaran tanpa antre, checklist dokumen, istithaah, tujuh tahapan, tiga kelompok pengisi kuota, cadangan, beda reguler-khusus, mitos, rukun haji, kalender pelunasan khusus — JANGAN dobel.
- Hindari topik draft lama yang ditahan (Pohuwato biometrik, PLHUT Manggarai, Dairi majelis taklim, visitasi Bogor, 311 calon PHD Jateng, KSrelief Flores, Yayasan Sultan bin Abdulaziz & UNESCO, KBIHU Jabar, STAIN Majene) dan berita serangan Houthi/militer.
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir: cek paket di /home/khaeruddien/elharamain-news/ronde-a-1120, ronde-b-1120, ronde-a-1119, ronde-b-1119, ronde-a-1118, ronde-b-1118, ronde-a-1117, ronde-b-1117, haji-khusus-2027 (article.json field images/evidence); bila ragu bandingkan gambar post via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?after=2026-11-14T00:00:00&per_page=100&_fields=id,title,jetpack_featured_media_url"`.
- Daftar rilis haji.go.id 12-20 Nov: `/home/khaeruddien/elharamain-news/ronde-a-1121/rilis.txt` (tanggal UTC | provinsi | judul | slug); pusat: `pusat.json`. Detail via `https://<prov>.haji.go.id/api/news/<slug>` (pusat: `https://haji.go.id/api/news/<slug>`). referenceUrl provinsi sering kosong → link `https://<prov>.haji.go.id/berita/<slug>` (cek HTTP 200). Lepas link bila slug memuat nama travel.
- HIMPUH: https://himpuh.or.id (artikel `https://himpuh.or.id/blog/detail/<id>/<slug>`, terbaca curl). Hanya tips/panduan & info regulasi; tanpa nama travel/anggota/kasus/promosi; tulis ulang total; cek tanggal berlaku, tulis "per <bulan tahun>". Sudah dipakai: umrah Rajab (19118), stroller Masjidil Haram, pelunasan haji khusus 16% (19070), miqat (19066).
- SLOT HARI INI (run terlambat; slot pagi digeser, jeda 20 menit): tiap subagen hanya memakai sumber yang ditugaskan. JANGAN ambil rilis milik slot lain:
  1100 U&H (29) [S1]: pusat "Wamenhaj Kawal Perbaikan Bagasi Umrah di Terminal 2F Soetta, Waktu Tunggu Ditargetkan Maksimal 45 Menit" (20 Nov, slug wamenhaj-kawal-perbaikan-bagasi-umrah-di-soetta-waktu-tunggu...; ambil slug lengkap dari pusat.json). Beda sudut dari 17381 (sidak Soetta 10 Nov) — baca isinya. UMROH.
  1400 U&H (29) [S1]: HAJI PLUS/HAJI KHUSUS — berita resmi terbaru (Kemenhaj/HIMPUH/media allowlist) tentang PIHK, kuota/BPIH khusus, regulasi haji khusus 1448 H, atau TIPS HIMPUH haji khusus; TIDAK dobel dengan seri Edukasi & 19070/18998.
  1120 Berita (23) [S2]: bengkulu "Selaras Amanat Wamenhaj: Jemaah Bukan Komoditas, Kemenhaj Mukomuko Petakan Titik Rawan Eksploitasi Umrah" (20 Nov). UMROH/pengawasan; tanpa nama travel.
  1240 Berita (23) [S2]: rilis BPKH terbaru yang belum ditulis (SUDAH: 19116 nilai manfaat haji khusus/BPKH Apps, 18803, 18668, 18630) — bpkh.go.id sering 403, pakai liputan media allowlist. Bila BPKH tidak ada yang baru: berita ekonomi syariah/halal/Kemenag 48 jam yang bersinggungan dengan jemaah umrah/haji plus (tulis pilihan ke `1240/PILIHAN.txt` sedini mungkin agar S5 tidak dobel).
  1140 Fiqih (26) dan 1220 Sejarah Islam (27) [S3]: evergreen, beda dari c[26]/c[27] 14 hari; Fiqih utamakan manasik umrah. Sejarah 250-450 kata.
  1200 U&H (29) [S4]: TIPS HIMPUH atau TIPS NUSUK bertopik UMROH praktis (mis. persiapan umrah musim dingin, adab di Haram, kesehatan, perlengkapan, aturan umrah terbaru) — beda dari layanan Nusuk yang sudah ditulis (judul Nusuk 11-19 Nov) & 19066/19118/19122.
  1340 Tanya Jawab (30) [S4]: satu pertanyaan jemaah UMROH/haji khusus, jawaban berbasis rujukan ulama/regulasi resmi (sumber jelas); beda dari c[30] 14 hari; s.d. 700 kata.
  1420 Berita (23) [S5]: berita Kemenag/halal/ekonomi syariah/pesantren/perlindungan jemaah umrah 48 jam terakhir dari media allowlist atau haji.go.id yang bersinggungan dengan jemaah umrah/haji plus; BUKAN BPKH bila S2 memakai BPKH (cek ../1240/PILIHAN.txt). JANGAN haji reguler.
  1320 MEDIA ARAB (29/25) dan 1440 Dunia islam (25) [S6]: dua berita Saudi/dunia Muslim BERBEDA, 72 jam terakhir, relevan jemaah, beda dari c[25]/MEDIA ARAB 14 hari (mis. 19072 khutbah 11 bahasa, 19068 jalur pejalan kaki Madinah, 19115 museum Laut Merah, 18964, 18917, 18921). MEDIA ARAB pakai foto SPA (tools/spa_credit.py untuk kredit "Foto: SPA"). SPA: `https://portalapi.spa.gov.sa/api/v1/news?page=N&locale=en`. Tulis sumber pilihanmu ke `1320/PILIHAN.txt` & `1440/PILIHAN.txt` segera. Cek juga kabar Nusuk BARU (setelah 20 Nov 11:00 WIB); bila ada, catat di `nusuk_kosong.txt`/`nusuk_ada.txt` (jangan tulis artikel Nusuk terpisah kecuali waktumu cukup — beritahu induk). nusuk.sa memblokir bot: jangan diakali.
  1300 Kegiatan (24) [S7]: lihat bagian Kegiatan di bawah. Grup diklaim: 14 JUNI 2026 SILVER (folder 1hXqmQpQbf_TdtDxEKEq88m_pU3e9a0V2).

## Lingkungan
- Python gambar: `python3` sistem (Pillow 10.2 tersedia; /tmp/v TIDAK ada, jangan buat venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1121/<SLOT>/` (SLOT mis. `1540`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-21T11:00:00",
 "category": 29,
 "title": "...", "excerpt": "140-160 karakter",
 "tags": [34, ...],
 "content_file": "content.html",
 "images": {
   "1": {"file": "/abs/path/utama.jpg", "alt": "...", "caption": "Foto: Kementerian Haji dan Umrah RI | Foto: Dokumentasi Elharamain Wisata | Ilustrasi | \"\" (stok/SPA-kredit-di-gambar)", "seen": "kalimat apa yang benar-benar terlihat", "evidence": "URL/caption/subfolder sumber", "ai_prompt": ""},
   "2": {...}
 },
 "sensitive": false,
 "word_count": 0,
 "sources": ["url ..."],
 "haji_go_id": "pusat|dki|riau|...|tidak + referenceUrl",
 "notes": "catatan untuk redaktur, calon topik yang digugurkan + alasan"
}
```
`content.html` = blok Gutenberg (`<!-- wp:paragraph --><p>...</p><!-- /wp:paragraph -->`), pembuka `<strong>ELHARAMAIN NEWS</strong> –`, penutup praktis, lalu paragraf CTA miring persis dari prompt. Gambar 1 = foto utama (TIDAK ditaruh di content). Untuk gambar sisipan N≥2 taruh baris placeholder `%%IMG2%%` (sendirian di barisnya) di antara blok paragraf; induk menggantinya dengan blok wp:image.
Gambar final: JPEG q82, foto utama 16:9 lebar 1600 (min 1200), sisipan 4:5 atau 16:9. Read setiap gambar final (gerbang gambar 6 langkah) sebelum dimasukkan.

Hitung kata (tanpa tag HTML) dan pastikan 450-600 (Kegiatan 450-650). Baca ulang draf seperti redaktur Kompas: buang frasa AI terlarang, tanpa tanda pisah panjang (—), tanpa subjudul/bullet.

Laporan akhirmu ke induk: ringkas (slot, judul, path article.json, gambar + apa yang terlihat, sumber, catatan). Jangan tempel naskah lengkap di laporan.

- Link keluar MAKSIMAL 1 per artikel (hanya sumber utama); sumber lain disebut nama tanpa link. Link internal, CTA WA, elharamainwisata.com tidak dihitung.
- Kegiatan [S7]: grup SUDAH diklaim induk di `/home/khaeruddien/elharamain-news/kegiatan-1121/klaim.txt` = 14 JUNI 2026 SILVER (folder 1hXqmQpQbf_TdtDxEKEq88m_pU3e9a0V2, 1448 H/1.JUNI 2026). Setelah selesai, tambahkan baris "-> SELESAI <jam> (Ronde A 13:00): paket ... foto ..." ke klaim.txt. Bila album didominasi foto keberangkatan atau sudah pernah ditulis (cek semua judul c[24] `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?categories=24&per_page=100&_fields=id,title,date"` juga page=2), ganti ke 25 JUNI 2026 BRONZE (108AsNLXnOe_PIwZ5fov4usV4outZvODg) dan perbarui klaim.txt. Tanpa tanggal keberangkatan di teks mana pun (cukup "Group Juni 2026 Silver"). Semua gambar hanya dari album Drive itu, caption "Foto: Dokumentasi Elharamain Wisata". Skrip bantu lama: /home/khaeruddien/elharamain-news/ronde-a-1120/sheet.py (lembar kontak).
