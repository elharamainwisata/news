# Brief subagen Ronde B, Kamis 12 Nov 2026 (dibuat agen News 11:10 WIB)

Kamu menyiapkan PAKET ARTIKEL (naskah + gambar final di disk). Kamu TIDAK membuat post WordPress dan TIDAK mengunggah ke WordPress — agen induk yang mengunggah & menjadwalkan.

## Aturan wajib (baca dulu, utuh)
- `/home/khaeruddien/elharamain-news/routine/prompt_ronde_b.md` (aturan lengkap: gaya rumah, frasa AI terlarang, sortir, GAMBAR & GERBANG GAMBAR, aturan haji.go.id/BPKH/MEDIA ARAB/Kegiatan). Jalankan aturan itu persis untuk artikelmu, kecuali bagian membuat post/unggah (dikerjakan induk).
- `/home/khaeruddien/elharamain-news/ATURAN_REDAKSI.md`.
- Judul situs 14 hari terakhir: `/home/khaeruddien/elharamain-news/ronde-b-1112/judul_14hari.txt` + post hari ini (di bawah). Topik WAJIB beda dari semua itu.
- Post HARI INI (12 Nov) yang sudah ada (Ronde A, 15 post) — topik Ronde B WAJIB beda: Dana Asuransi SAR 14 juta e-Wallet; Kemenhaj gandeng Kemendes PDT cegah penipuan; Kompetisi Nusuk; Murur Muzdalifah lansia (Fiqih); Puskes Haji klinik asrama Lombok; Masjid Abu Bakar Madinah; Pelunasan Kemenhaj Mandailing Natal 3 bank; Kereta Haramain via Nusuk; Kegiatan Group Juli 2026 Platinum (Nabawi, Ka'bah, Thaif); Bagasi jemaah haji di bandara Saudi 2 jam jadi 15 menit (MEDIA ARAB); TJ istitaah orang tua sering lupa; Kemenhaj Tabalong BPJS JKN; Mutawif Digital Nusuk; Embarkasi Lombok kepuasan tertinggi; Qisat Almkan VR sirah Nabi.
- Nusuk yang SUDAH ditulis (jangan): Nusuk AI, izin Raudhah, kepadatan musalla Nabawi + peta interaktif, waktu salat/kiblat/khutbah, zamzam Souq Nusuk, kompetisi, kereta, Mutawif Digital. (Artikel Nusuk Ronde B dikerjakan subagen khusus.)
- Ronde B dibagi ke beberapa subagen; tiap subagen hanya memakai sumber yang ditugaskan. Daftar penugasan seluruh ronde (JANGAN ambil topik/rilis milik slot lain):
  15:00 U&H: dki "Kepala Kanwil Kemenhaj DKI Jakarta Pimpin Rakor Pelunasan Jemaah Haji" | 17:40 Berita: dki "Kepala Kanwil Kemenhaj DKI Jakarta Menghadiri Kegiatan Konsolidasi Bimbingan Manasik dan Perjalanan Haji" | 15:40 Berita: pusat "Kemenhaj Perketat Pengawasan Haji dan Umrah ... Bandit Agama" (cek dulu tidak sama dengan post 11 Nov 10:20 "Wamenhaj: Aduan Haji-Umrah Masuk Setiap Hari" & 12 Nov 07:40 Kemendes; bila sama, cadangan: kaltim "Pengawasan Travel Umrah Diperketat, Kemenhaj Bahas Standar Usaha hingga Sanksi" atau bali "Pelunasan Haji Reguler Dibuka, Kemenhaj Bali Bidik Capaian di Atas 90 Persen") | 21:00 Berita: rilis BPKH terbaru yang belum ditulis (cadangan: sumsel "Tim Dokumen Mulai Scan Paspor Jemaah Haji Sumsel" atau sumsel "Kemenhaj Lahat Manasik Haji Sepanjang Tahun Secara Online") | 19:40 U&H: sulsel "Cetak Jamaah Mandiri, Kemenhaj Soppeng Gelar Outbound Manasik Haji dan Kesehatan Edukatif" | 22:20 Lifestyle: kalsel "Satgas Istitaah Kesehatan Kabupaten Banjar Perkuat Sinergi Lintas Sektor" (sudut persiapan fisik/kesehatan jemaah) | 17:00 MEDIA ARAB | 21:40 Wisata Halal | 18:20 Kegiatan | 20:20 Hikmah | 16:00/16:20/18:40/19:00/21:20 Nusuk.
- Rilis haji.go.id mentah: pusat.json & prov_*.json di folder ini (field data.news[].content berisi teks lengkap; detail via API /api/news/<slug>).

## Lingkungan
- Python gambar: `python3 -m venv /tmp/v && /tmp/v/bin/pip install -q pillow` (bila /tmp/v belum ada), lalu `/tmp/v/bin/python`.
- Kerja di folder `/home/khaeruddien/elharamain-news/ronde-b-1112/<SLOT>/` (SLOT mis. `1500`). Unduhan mentah di subfolder `raw/`.
- Cek tag: `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/tags?search=<kata>&_fields=id,name"` — pakai HANYA ID tag yang sudah ada (3-5 tag) + 34 (elharamain wisata).
- Link internal: cari via `curl -s "https://public-api.wordpress.com/wp/v2/sites/257737206/posts?search=<kata>&_fields=id,link,title"`; pakai URL `link` asli.
- WebSearch/WebFetch boleh (domain allowlist di prompt). Jangan mengakali 403/406.
- Ilustrasi AI (hanya bila aturan mengharuskan, mis. berita negatif): kamu TIDAK bisa membuatnya. Tulis prompt Inggris lengkap (sesuai aturan gaya foto dokumenter, wajah Indonesia/Arab, tanpa teks/logo/masjid) di article.json `images.N.ai_prompt` dan biarkan `file` kosong; induk yang membuat.

## Keluaran per artikel: `<SLOT>/article.json`
```json
{
 "slot": "2026-11-12T15:00:00",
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
