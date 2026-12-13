import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=21219
title='Kemenhaj Bentuk Daker Armuzna, Petugas Disiagakan Sejak Awal di Muzdalifah dan Mina'
excerpt='Kemenhaj membentuk Daker Armuzna, daker keempat petugas haji 2027, agar tidak ada kekosongan layanan di Muzdalifah dan Mina saat puncak haji.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Kementerian Haji dan Umrah (Kemenhaj) membentuk Daerah Kerja (Daker) Armuzna, daker keempat petugas haji 1448 H/2027 M yang khusus bertugas di Arafah, Muzdalifah, dan Mina.'),
P('Wakil Menteri Haji dan Umrah Dahnil Anzar Simanjuntak memaparkan pembentukan itu dalam rapat kerja bersama Komisi VIII DPR RI di Jakarta, Senin (30/11/2026). Daker baru ini melengkapi Daker Makkah, Daker Madinah, dan Daker Bandara.'),
P('“Yang baru pada tahun ini kita ada satu daker lagi, itu namanya Daker Armuzna. Jadi Daker Armuzna ini adalah daker khusus yang memang bertugas fokus di Armuzna,” kata Wamenhaj Dahnil Anzar Simanjuntak.'),
BJid(20348),
P('Menurut Wamenhaj Dahnil Anzar Simanjuntak, persoalan di puncak haji selama ini muncul ketika semua petugas dikerahkan ke Arafah. Saat jemaah bergerak ke Muzdalifah dan Mina, ada jeda yang membuat petugas terlambat tiba di dua lokasi itu. Kemenhaj menyebut daker baru ini sebagai langkah antisipatif berdasarkan evaluasi penyelenggaraan tahun-tahun sebelumnya.'),
H('Petugas Disiagakan Sebelum Jemaah Bergerak'),
P('Dengan pola baru, petugas perlindungan jemaah (linjam) dan petugas yang sudah berpengalaman di kawasan masyair tidak lagi digerakkan terpusat dari satu titik. Sebagian petugas disiagakan sejak awal di Muzdalifah dan Mina, sebelum fase pergerakan jemaah dimulai.'),
P('“Ketika ada pergerakan dari Arafah ke Muzdalifah itu tidak ada potensi keterlambatan, sehingga tidak ada kekosongan di Muzdalifah,” ujar Wamenhaj Dahnil Anzar Simanjuntak.'),
P('Anggota Daker Armuzna akan dibekali pelatihan teknis dan simulasi lapangan secara intensif sebelum berangkat ke Arab Saudi.'),
P('Gagasan penempatan sejak awal sudah disampaikan Wamenhaj Dahnil Anzar Simanjuntak sehari sebelumnya, Minggu (29/11/2026), dalam pelatihan Petugas Penyelenggara Ibadah Haji (PPIH) 1448 H/2027 M di Asrama Haji Kelas I Jakarta. Pelatihan itu diikuti 1.964 calon petugas dan berlangsung hingga 18 Desember 2026.'),
P('“Petugas Armuzna harus dipersiapkan sejak awal. Mereka harus mengetahui di mana akan bertugas, apa tugas dan tanggung jawabnya, serta bagaimana pola koordinasinya. Kita tidak ingin ketika puncak haji berlangsung justru terjadi kebingungan atau kekosongan petugas,” ujarnya.'),
P('Ia juga meminta distribusi petugas dilakukan proporsional agar tidak menumpuk di satu lokasi sementara titik lain kekurangan tenaga. Kepadatan jemaah dan terbatasnya akses gerak dapat menyulitkan petugas menjangkau lokasi layanan bila penempatan tidak direncanakan dengan baik.'),
BJid(18663),
P('Dalam media briefing di Kantor Kemenhaj, Jakarta, Kamis (3/12/2026), Menteri Haji dan Umrah Mochamad Irfan Yusuf menyebut kawasan Armuzna, khususnya Mina, sebagai perhatian utama persiapan haji 2027. Menurut Gus Irfan, Daker Armuzna dibentuk untuk meningkatkan koordinasi dan kesiapan petugas di kawasan itu.'),
P('Operasional haji 2027 direncanakan dimulai pada 10 April 2027, saat jemaah masuk asrama haji. Calon jemaah, termasuk jemaah haji khusus, dapat menanyakan alur pergerakan di Armuzna kepada penyelenggara tempat mendaftar.'),
CTA,
]
r=check(title,excerpt,b); print(r)
save(i,title,excerpt,b)
