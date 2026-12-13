# Laporan: Web Ruang Redaksi (7 Des 2026)

**Status:** jadi dan sedang berjalan. Teruji dengan API Claude dan WordPress **tiruan**. Belum bisa dipakai menulis atau
menerbitkan sampai kunci diisi. Tidak ada tulisan ke WordPress, WA, atau Threads, tidak ada panggilan berbayar, tidak ada
cron/systemd/automation, tidak ada git commit/push.

## Alamat
- Dari HP (Tailscale aktif): `http://100.125.20.102:8787` atau `http://khaeruddien-macmini.tail5ae831.ts.net:8787`
- Di komputer server: `http://127.0.0.1:8787`

## Yang perlu Juragan lakukan (sekali)
Di **browser komputer server**, buka `http://127.0.0.1:8787/pengaturan`, lalu isi:
1. Kunci API Anthropic.
2. Pengguna WordPress dan Application Password (tautan pembuatannya ada di halaman itu).
3. Batas biaya per bulan (sekarang 30).

Halaman ini sengaja ditolak bila dibuka dari HP.

## Cara pakai
1. **Riset** → "Kumpulkan berita" (±1 menit, tanpa AI) → periksa centang → "Tulis yang dicentang" (Antrean hemat 50%).
2. **Draf** menampilkan yang masih ditulis, gagal, atau ditolak sortir.
3. **Redaksi** → buka draf → periksa, edit, pilih foto → **Setuju** atau **Setuju semua** → terjadwal besok 07:00–23:00
   tiap 40 menit, melompati jam yang sudah terisi.
4. Kegiatan diisi lewat tautan di halaman Riset (tulisan sendiri atau ditulis Claude dari catatan, foto asli wajib).

## Menjalankan dan mematikan
```bash
cd /home/khaeruddien/elharamain-news/web-redaksi
setsid nohup venv/bin/python -u server.py >> data/server.log 2>&1 < /dev/null &    # nyalakan
kill "$(cat data/server.lock)"                                                     # matikan
venv/bin/python uji.py                                                             # uji (tanpa biaya)
```
**Server tidak menyala sendiri setelah komputer restart** (sesuai batas: tanpa systemd/cron).

## Hasil uji
- `uji.py`: **45 lulus, 0 gagal**. Cakupan: tulis langsung dan antrean, biaya dan batasnya, penolakan Claude, edit,
  tanpa foto atau tanpa akun WP tidak bisa Setuju, tidak ada tulisan WP sebelum Setuju, klik dobel dan respons hilang
  tidak membuat post dobel, jadwal slot, Kegiatan wajib foto asli, cek Origin/Host, rahasia tidak muncul di halaman/log/data.
- Halaman terbuka lewat curl di 127.0.0.1 dan IP Tailscale; Pengaturan lewat Tailscale ditolak (403).
- Tampilan lebar HP diperiksa dari tangkapan layar Chrome headless (halaman tersimpan), **bukan di iPhone asli**.
- **Riset live 7 Des ±18:15** (artikel terbit 30 hari terakhir yang dibandingkan: 717):

| Kategori | Kandidat | Tercentang / jatah |
|---|---|---|
| Umroh & Haji | 11 | 7 / 7 |
| Nusuk | 1 | 1 / 5 |
| Berita | 14 | 5 / 5 |
| Media Arab | 0 | 0 / 2 |
| Kegiatan | manual | 0 / 2 |
| Fiqih | 9 | 1 / 1 |
| Dunia Islam | 0 | 0 / 1 |
| Sejarah Islam | 1 | 1 / 1 |
| Wisata Halal | 0 | 0 / 1 |

- 5 URL sumber dari 5 domain diambil ulang terpisah, semua terbaca (3.485–5.299 karakter): himpuh.or.id,
  cahaya.kompas.com, muhammadiyah.or.id, kalteng.antaranews.com, khazanah.republika.co.id.

## Belum diuji
- **Claude asli** (kunci kosong): mutu tulisan, seberapa sering lint lolos, dan biaya nyata.
- **WordPress asli** (akun kosong): login Application Password, unggah foto, dan jadwal. Situs menyatakan mendukung
  Application Password. Coba **satu** artikel dulu, cek hasilnya, baru "Setuju semua".
- Akses dari iPhone.

## Keterbatasan
1. **Riset sering tidak penuh.** Hari ini 15 dari 23 slot riset terisi; kabar Nusuk, Saudi, Dunia Islam, dan wisata halal
   36 jam terakhir memang sedikit atau teksnya terlalu pendek. Isi lewat "Tambah sumber sendiri".
2. **Foto stok tidak cukup.** Hanya 29 foto (28 Envato + 1 paspor) untuk 25 artikel/hari. Saran otomatis hanya bila
   subjeknya cocok dan belum dipakai 7 hari, jadi banyak draf perlu foto unggahan. Cek "dipakai 7 hari" hanya melihat
   draf di web ini, bukan post lama di WordPress.
3. **Sortir berbasis kata kunci**, bukan penilaian redaksi. Contoh hari ini: "Bupati Barito Utara berangkatkan umrah"
   ikut tercentang. Periksa centang sebelum menulis. Claude menyortir sekali lagi saat menulis.
4. **Tidak ada pemeriksaan fakta otomatis.** Lint hanya mekanis; bandingkan dengan tautan sumber sebelum Setuju.
5. "Setuju semua" melewati draf tanpa foto dan draf dengan lint gagal (misalnya ringkasan di luar 140–160 karakter).
6. **Tanpa login.** Semua perangkat di Tailscale Juragan (dan program lain di komputer server) bisa membuka dan menyetujui.
7. Tautan Google News diurai dengan cara tidak resmi; bila Google mengubahnya, kandidat dari jalur itu hilang
   (RSS penerbit tetap jalan). Arab News menolak klien Python, jadi diambil dengan `curl` bawaan sistem.
8. Bila slot besok penuh, draf tidak dikirim dan harus disetujui lagi keesokan harinya.

## Keputusan yang saya ambil
- Komposisi **25** sesuai spek ini; `ATURAN_REDAKSI.md` masih menulis 22 dan tidak saya ubah.
- Model `claude-sonnet-5-5`, effort rendah (naikkan `EFFORT` di `tulis.py` bila tulisan kurang bagus). Hanya di mode
  Langsung ada cadangan ke `claude-sonnet-5` bila permintaan ditolak pengaman; mode Antrean tidak mendukungnya.
- Perkiraan biaya, **belum diukur**: sekitar US$0,02 per artikel di Antrean, US$13 per bulan untuk 25 artikel/hari.
- `BATAS_BIAYA_USD` di web = batas **per bulan**. Berkas yang sama dibaca `backup/cadangan_api.sh` sebagai batas per run.
  Di server ini saya tidak menemukan jadwal yang memanggil skrip itu (crontab dan timer pengguna).

## Berkas
`server.py` (web), `riset.py`, `sumber.py`, `tulis.py` + `instruksi.md` (±1.300 token), `foto.py`, `terbit.py`
(memakai `../backup/wp.py` tanpa mengubahnya), `konfig.py`, `uji.py`. Data kerja di `data/`, SDK di `venv/`
(keduanya sudah masuk `.gitignore`).
