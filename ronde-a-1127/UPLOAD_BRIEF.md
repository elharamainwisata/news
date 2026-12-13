# Unggah & posts-create Ronde A 27 Nov 2026 (subagen pengunggah)
Situs WordPress.com 257737206 (tool MCP wordpress-com). Status post HANYA "future" (JANGAN publish). Kirim user_confirmed: true bila diminta. Folder: /home/khaeruddien/elharamain-news/ronde-a-1127
Semua gambar sudah lolos gerbang gambar oleh induk; JANGAN ganti gambar/teks. Slot 1300 TIDAK termasuk (masih ditulis ulang; induk yang mengurus).

LANGKAH 1 — unggah 21 gambar (daftar `up_list.txt`: "slot n file sha256 | caption | alt"):
- wpcom-media-upload count 10, count 10, count 1 → untuk tiap file jalankan curl dari upload_command (`curl -sS --fail-with-body -H 'Authorization: Bearer <token>' -F 'file=@<file>' '<upload_url>'`). Simpan token ke file sementara di /tmp/ra27 lewat skrip (mis. tulis JSON hasil tool ke file lalu loop), jangan cetak ulang token di laporan. Token berlaku 15 menit: kerjakan per batch.
- wpcom-media-create upload_ref + sha256 + filename (basename file) + alt_text (= alt) + caption (= caption; kosong bila "" atau None).
- Tambahkan baris "slot n id source_url" ke `media_ids.txt` (baris 1020 1 19889 sudah ada). Total harus 22 baris.
LANGKAH 2 — final.html: untuk tiap slot (0700 0740 0800 0820 0940 1020 1040 1100 1140 1200 1220 1320 1340 1420) jalankan
`python3 fin.py <slot> '<json>'` dengan json = {"2":[id,"url"],"3":[...]} untuk gambar n≥2 slot itu yang ADA di media_ids.txt (url = source_url). 1100: hanya gambar 3 (gambar 2 sengaja dibuang; placeholder %%IMG2%% otomatis dihapus fin.py). Slot tanpa sisipan: `python3 fin.py <slot> '{}'`. Pastikan tidak ada "%%IMG" tersisa di final.html.
LANGKAH 3 — posts-create untuk tiap slot: title, excerpt, categories [category], tags (maks 5), date = field "slot" di article.json, content = isi final.html PERSIS (baca file, jangan diubah), featured_media = id gambar 1 slot itu (1020 → 19889), meta {"jetpack_publicize_feature_enabled": false}, status "future". Periksa _content_warnings (meta_keys_dropped jetpack normal; lapor bila markup dibuang). Bila future ditolak izin → draft dan lapor.
Jangan membuat post ganda: bila gagal di tengah, cek wpcom-mcp-posts-list status future after 2026-11-27T05:00:00 dulu.
Verifikasi: posts-list status ["future"] after 2026-11-27T05:00:00 per_page 50 → 14 post baru (+19030 09:00). Tulis `posts.txt`: "folder id date status featured title".
Laporan: tabel slot→post id→date→featured id, masalah. Jangan tempel naskah/token.
