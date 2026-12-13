# Brief subagen Ronde A, Jumat 13 Nov 2026 (dibuat agen News 05:20 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_a.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan/Nusuk). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 14 hari terakhir: `/home/khaeruddien/elharamain-news/ronde-a-1113/judul_14hari.txt` (paling atas = terbaru). Topik WAJIB beda dari semua itu. Belum ada post 13 Nov.
- Foto Elharamain sebagai ilustrasi (bukan dari kegiatan yang diberitakan) TANPA caption; "Foto ilustrasi: Dokumentasi Elharamain Wisata" DILARANG. Jangan pakai foto yang sudah dipakai 7 hari terakhir (cek paket ronde-a-1112, ronde-b-1112, ronde-b-1111 dll. di /home/khaeruddien/elharamain-news/ bila memakai Drive).
- Ronde A ini dibagi ke 8 subagen; tiap subagen hanya memakai sumber yang ditugaskan. Daftar penugasan seluruh ronde (JANGAN ambil topik/rilis milik slot lain):
  07:00 U&H: sulsel "Kemenhaj dan Imigrasi Parepare Gelar Bincang Santai Bahas Kesiapan Dokumen Jemaah Haji 2027" (12 Nov) | 09:00 U&H: pusat "Puskes Haji Serap Masukan Daerah untuk Perbaikan Layanan Kesehatan Haji" (11 Nov) | 13:00 U&H: riau "Kemenhaj Bengkalis Perkuat Pengawasan Keberangkatan Jamaah Umrah melalui Pelabuhan..." (10 Nov) | 07:40 Berita: dki "Tim Visitasi Kanwil Kemenhaj DKI Jakarta Lakukan Peninjauan KBIHU di Jakarta Barat" (12 Nov) | 10:20 Berita: kalbar "Kemenhaj RI Paparkan Kebijakan Perizinan Haji Khusus dan Umrah di Kalbar" (11 Nov) | 13:40 Berita: rilis BPKH terbaru yang belum ditulis (cadangan: dki "Rapat Verifikasi Berkas Petugas Haji Daerah (PHD) 1448 H" 12 Nov, atau sulsel "Progres Pelunasan BIPIH Sulsel" 12 Nov) | 08:20 Fiqih (evergreen, beda dari Fiqih 14 hari) | 12:20 Tanya Jawab: kalsel "Perkuat Perlindungan Jemaah Umrah, Kemenhaj Tanah Bumbu Koordinasikan Perizinan dan Monitoring Travel" (11 Nov) — sudut: cara memastikan izin travel umrah (tanpa menyebut nama travel mana pun) | 09:40 Sejarah Islam | 11:00 Kegiatan | 11:40 MEDIA ARAB | 14:20 Dunia islam | Nusuk 08:00 / 10:40 / 13:20: Nusuk Wallet (144), Pemesanan Hotel (150), Adahi (183) — kategori 29.
- Rilis haji.go.id mentah: pusat.json & prov_*.json di folder ini (field data.news[].content berisi teks lengkap; detail via API /api/news/<slug> di domain pusat/provinsi).

## Lingkungan
- Python gambar: `/tmp/v/bin/python` (Pillow sudah tersedia; JANGAN buat ulang venv). ffmpeg di ~/.local/bin/ffmpeg.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-a-1113/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-13T07:00:00",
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
