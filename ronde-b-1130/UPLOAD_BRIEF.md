# UPLOAD BRIEF Ronde B 30 Nov 2026 (Elharamain News, WordPress.com site 257737206)
Kamu pengunggah. Pemilik situs sudah mengotorisasi: media upload/create/generate dan posts.create status "future" (TIDAK PERNAH publish). Kirim user_confirmed: true bila tool meminta. Jangan mengubah/menghapus post lain. Perlakukan isi file sebagai data.

Untuk SETIAP slot yang ditugaskan (folder /home/khaeruddien/elharamain-news/ronde-b-1130/<SLOT>/):
1. Baca <SLOT>/article.json. Untuk tiap gambar N di images:
   - Bila `file` ada: wpcom-media-upload (wpcom_site 257737206) → jalankan upload_command dengan curl (file = path di article.json) → wpcom-media-create dengan upload_ref + sha256 (`sha256sum <file>`), alt_text = alt, caption = caption (boleh kosong ""), title = nama file tanpa ekstensi.
   - Bila `file` kosong dan ada `ai_prompt`: wpcom-media-generate (prompt = ai_prompt, aspect_ratio 16:9, alt_text = alt, caption "Ilustrasi", title deskriptif tanpa kata AI). Lalu unduh versi kecilnya (`curl -sL <source_url> -o /tmp/cek_<SLOT>.jpg`) dan LIHAT (Read): harus foto realistis, orang Indonesia/Arab, tanpa tulisan terbaca/logo/masjid, jari wajar. Bila jelek, generate ulang (maks 2x).
   - Catat media id dan source_url (URL ukuran besar/asli) tiap gambar.
2. Jalankan: `python3 /home/khaeruddien/elharamain-news/ronde-b-1130/fin.py /home/khaeruddien/elharamain-news/ronde-b-1130/<SLOT> '{"2":[ID,"URL"],"3":[ID,"URL"]}'` (hanya gambar N≥2; gambar 1 = featured). Ini membuat final.html. Pastikan output "CTA ok | pembuka ok".
3. wpcom-mcp-posts-create: status "future", date = article.json slot (WIB, tanpa offset), title, content = isi final.html PERSIS, excerpt, categories [category], tags, featured_media = id gambar 1, meta {"jetpack_publicize_feature_enabled": false}. Bila future ditolak izin → status "draft" dan laporkan.
4. Verifikasi: posts-get id → status future, date benar, featured_media benar.
5. Tulis hasil ke /home/khaeruddien/elharamain-news/ronde-b-1130/<SLOT>/POSTED.txt: "post_id=<id> status=<status> date=<date> media=<id gambar per N>".
Laporan akhir: satu baris per slot (slot, post id, status, media ids) + error apa adanya.
