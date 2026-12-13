# Brief subagen Ronde B, Jumat 13 Nov 2026 (dibuat agen News 11:15 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Caption "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG; foto Elharamain sebagai ilustrasi = tanpa caption.
- Judul situs 14 hari terakhir + post hari ini: `/home/khaeruddien/elharamain-news/ronde-b-1113/judul_14hari.txt` (baris 2026-11-13 = Ronde A hari ini). Topik WAJIB beda dari semua itu.
- Ronde A HARI INI (13 Nov): Parepare dokumen paspor; DKI visitasi KBIHU Kalideres; Nusuk Wallet; Fiqih shalat Arbain; Puskes Haji Sleman; Lembah Badar; Kalbar perizinan PIHK/PPIU berbasis risiko; Nusuk pesan hotel; Kegiatan Group Juli 2026 Premium (Nabawi, Saqifah); MEDIA ARAB lampu jalan Makkah 145.000 tiang (SPA); TJ cara cek izin travel umrah; Jambi pendamping lansia anak kandung; Nusuk Adahi; Sulsel progres pelunasan 14,99%; Miqat Bir Ali penghargaan.
- Penugasan seluruh Ronde B (JANGAN ambil topik/rilis milik slot lain):
  15:00 U&H: jambi "Syarat Pelunasan Haji, Status Istitaah Terhubung Otomatis ke Bank Penerima Setoran" | 15:40 Berita: dki "Kanwil Kemenhaj DKI Jakarta Gelar Rapat Verifikasi Berkas Petugas Haji Daerah (PHD) 1448 H/2027 M" | 17:40 Berita: kalsel "Perkuat Perlindungan Jemaah Umrah, Kemenhaj Tanah Bumbu Koordinasikan Perizinan dan Monitoring Travel" | 19:40 U&H: pusat "Kawal Penerapan KMHU Terbaru, Puskes Haji Pastikan Implementasi Istitaah Kesehatan Berjalan Optimal" (pastikan beda dari 17845 Puskes Sleman, 17527 Kepri, 17663 Lombok; bila sama, cadangan: sumsel "Jelang Penyelenggaraan Haji 1448H/2027 M, Puskes Haji Gelar Sosialisasi dan Evaluasi Pemeriksaan Kesehatan" atau sumut "Bahas Masa Tunggu hingga Biaya Haji, Kemenhaj Dairi Bekali Jemaah Payung Raja") | 21:00 Berita: rilis BPKH terbaru yang belum ditulis (cadangan: jambi "Kakanwil Kemenhaj Jambi: DAM Haji Harus Berikan Manfaat Sebesar-besarnya bagi Umat" atau jambi "Waspada Percaloan, Kemenhaj Jambi Imbau Jemaah Hindari Layanan Haji Tak Resmi") | 22:20 Lifestyle: bali "Satgas Istitha'ah Jembrana Sambangi Jemaah Belum Lolos Istitha'ah" (sudut persiapan fisik/kesehatan; nilai sendiri sensitif/tidak — "belum lolos istithaah" termasuk sensitif => ilustrasi AI, tulis ai_prompt) | 17:00 MEDIA ARAB | 21:40 Wisata Halal | 18:20 Kegiatan | 20:20 Hikmah | 16:00/16:20/18:40/19:00/21:20 Nusuk.
- Rilis haji.go.id mentah: pusat.json & prov_*.json di folder ronde-b-1113 (field data.news[].content teks lengkap; detail via API /api/news/<slug>; link sumber = referenceUrl).

## Lingkungan
- Python gambar: `python3 -m venv /tmp/v && /tmp/v/bin/pip install -q pillow` (bila /tmp/v belum ada), lalu `/tmp/v/bin/python`.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1113/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-13T15:00:00",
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
