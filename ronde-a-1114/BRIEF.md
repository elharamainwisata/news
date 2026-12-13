# Brief subagen Ronde A, Sabtu 14 Nov 2026 (dibuat agen News 05:10 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 14 hari terakhir: `/home/khaeruddien/elharamain-news/ronde-a-1114/judul_14hari.txt` (paling atas = terbaru). Topik WAJIB beda dari semua itu. Belum ada post 14 Nov (dicek 05:05 WIB).
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir (cek paket ronde-a-1113, ronde-b-1113, ronde-a-1112, ronde-b-1112, ronde-b-1111 dll. di /home/khaeruddien/elharamain-news/ bila memakai Drive).
- Ronde A ini dibagi ke 8 subagen; tiap subagen hanya memakai sumber yang ditugaskan. Daftar penugasan seluruh ronde (JANGAN ambil topik/rilis milik slot lain):
  07:00 U&H: pusat "Kemenhaj Benahi Komunikasi Publik, Jemaah Harus Mudah Dapat Kepastian Layanan" (13 Nov) | 07:40 Berita: jambi "Waspada Percaloan, Kemenhaj Jambi Imbau Jemaah Hindari Layanan Haji Tak Resmi" (12 Nov; bernada imbauan -> ilustrasi AI bila negatif) | 09:00 U&H: kepri "Kemenhaj Batam Perkuat Pembinaan PIHK, Sosialisasikan Standar Usaha dan Sanksi Administratif" (13 Nov; nama travel/PIHK DILARANG disebut) | 10:20 Berita: pusat "Kemenhaj Perkuat Kesiapan Petugas Haji 2027, Pelatihan di Saudi Jadi Penyempurna Pembekalan" (10 Nov) | 13:00 U&H: sulteng "Wamenhaj Ajak Jemaah Haji Sulteng Perkuat Silaturahmi dan Persiapan Menuju 2027" (13 Nov; cadangan: gorontalo "Pelunasan Haji Tahap I di Gorontalo Capai 21 Persen" 13 Nov) | 13:40 Berita: rilis BPKH terbaru yang belum ditulis (cadangan: maluku "Moluccas Financial Days, Kakanwil Ingatkan Jemaah" 13 Nov, atau kepri "Kemenhaj Kepri Gelar Sosialisasi dan Koordinasi Evaluasi Pemeriksaan Kesehatan Jemaah Haji 2027" 10 Nov) | 08:20 Fiqih (evergreen, beda dari Fiqih 14 hari) | 12:20 Tanya Jawab: pusat "Kawal Penerapan KMHU Terbaru, Puskes Haji Pastikan Implementasi Istitaah Kesehatan Berjalan Optimal" (10 Nov) — sudut pertanyaan jemaah; pastikan beda dari TJ istitaah 14 hari (17686, 17532) | 09:40 Sejarah Islam | 11:00 Kegiatan | 11:40 MEDIA ARAB | 14:20 Dunia islam | Nusuk 08:00 / 10:40 / 13:20 — kategori 29.
- Rilis yang SUDAH ditulis (jangan dipakai): DKI visitasi KBIHU & PHD, Kalbar perizinan, Kalsel Tanah Bumbu & Tabalong, Sulsel Parepare & progres pelunasan, Jambi istitaah-bank & Dam Baznas, Bali Jembrana & pelunasan, Gorontalo Boalemo Bank Muamalat, Puskes Palembang, Lombok, MoU 2027, 13 produsen, asuransi 14 juta riyal, Kemendes PDT, MagangHub.
- Rilis haji.go.id mentah: pusat.json & prov_*.json di folder ini (field data.news[].content berisi teks lengkap; detail via API /api/news/<slug> di domain pusat/provinsi).

## Lingkungan
- Python gambar: `/tmp/v/bin/python` (Pillow sudah tersedia; JANGAN buat ulang venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1114/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-14T07:00:00",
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
