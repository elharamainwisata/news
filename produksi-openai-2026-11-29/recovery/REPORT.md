# Pemulihan lanjutan —29 November 2026

Audit live terakhir: 2026-11-29T13:42:43.472972 WIB.

- Harian **27 nominal, 26 valid**: 8 publish, 19 future (satu overdue20155); seri19032 dikecualikan.
- **3 paket OpenAI lokal siap unggah**, tidak dihitung sebagai postWP: hotel472kata/excerpt148, pendamping492/146, sertifikat499/145. Payload Gutenberg, kategori29, tag34/135/1272/218, CTA dan grafis1600x900 tersedia.
- Sumber: Services Guide resmi Kemenhaj Saudi edisiSeptember2026, PDF halaman32/41/37. Halaman dan PDF live HTTP200; SHA256 cocok sumber yang dibaca.
- Dedupe diperbarui347post sejak15Nov, termasuk draft/future/seri; tidak ada topik fitur identik. Pengelolaan pendamping aplikasi dibedakan dari regulasi pendamping haji khusus Indonesia.
- Gambar:3grafis dokumen primer berbeda halaman, dilihat satu per satu; navy dominan, cuplikan utuh, label bukan tampilan aplikasi. Bukan fotoAI. Tidak mengulang foto7hari. Belum unggah: **QC renditionWP belum berlaku dan wajib setelah unggah**. Foto adegan nyata tidak dipakai untuk ulasan menu yang tidak dapat dibuktikan tampilannya.

## Diagnosis20155

Masih future11:40WIB/04:40UTC, modified11:40 sama baseline. Isi sama snapshot13:19. Frontend404. Tidak ada tanda edit baru berdasarkan bukti yang tersedia; audit lock/revisions penuh tidak tersedia. Postlain terbit otomatis; penyebab callback/eventqueue postini belum dapat ditentukan read-only dari MCP. REST cadangan tidak berkredensial; tidak mengubahnya.

## Slot patuh dan rencana konkret

Enam slot tengah Nusuk sudah terisi:08:00→14:00 (20194),10:40 (20167),13:20 (20168),16:00 (20198),18:40 (20202),21:20 (20196). Slotgrid Nusuk16:20/19:00 tetap terisi. Ada waktu kosong20menit, tetapi tidak ada slot tambahan grid40menit aman s.d.23:00. Menyebut semua jarak global40menit adalah keliru; audit ini membedakan peran slot. Menambah slot tengah di luar jatah yang sudah terisi memerlukan pengecualian, bukan otomatis sah karena topiknya Nusuk.

**Rencana BELUM diterapkan, untuk persetujuan Juragan melalui Bos:**

|Tindakan|WIB29Nov|Tetangga|
|---|---|---|
|Reschedule20155 saja|15:20|15:00 dan15:40|
|Artikel hotel|17:20|17:00 dan17:40|
|Artikel pendamping|20:00|19:40 dan20:20|
|Artikel sertifikat|22:40|22:20 dan23:00|

Ini menambah3post dan memperbaiki1post, tanpa menggeser postlain: total30harian jika disetujui dan lolos baca ulang live. Keempat tindakan memakai pengecualian20menit (20155 bukan Nusuk). Bila rencana disetujui setelah waktunya lewat, wajib susun ulang, tidak backdate.

Alternatif tanpa pengecualian hariini: simpan3paket lokal; target30hariini tidak tercapai. Penjadwalan besok bukan pemenuhan targethariini dan tidak dilakukan tanpa sinkronisasi produksi besok.

## Review paket

- [Hotel](hotel.html), [payload](hotel-payload.json), [gambar](hotel-media.jpg).
- [Pendamping](companions.html), [payload](companions-payload.json), [gambar](companions-media.jpg).
- [Sertifikat](certificate.html), [payload](certificate-payload.json), [gambar](certificate-media.jpg).
- qc.json: teks/visual; source-pages.json dan source-live-proof.json: sumber; recent-14days-live.json:347post.
- live-before.json/live-final.json: buktilive; 20155-diagnosis.json; slot-audit.json; proposed-plan.json.

Calon digugurkan: ulasan golfcart berdekatan dengan19921 layanan keretalistrik; tahalul berdekatan19593; informasi izin/visa/akun berulang artikelNusuk14hari. Pilihan akhirnya3fitur berbeda, tidak memaksakan kabar baru.

Single owner tetap News/OpenAI; tidak membuat delegasi, postduplikat, publishlangsung, backdate, atau perubahan scheduler/config/automation/seri. Tidak mengirim pesaneksternal.
