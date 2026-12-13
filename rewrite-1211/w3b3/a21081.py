import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=21081
title='Kemenhaj Peringatkan Modus Penipuan Umrah, dari Harga Murah hingga Dana Jemaah Bercampur di Rekening Travel'
excerpt='Kemenhaj mengingatkan calon jemaah umrah soal paket murah, janji berangkat cepat, dan dana jemaah yang bercampur di rekening operasional travel.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Kementerian Haji dan Umrah (Kemenhaj) mengingatkan calon jemaah umrah soal modus penipuan, dari harga murah dan janji berangkat cepat hingga dana jemaah yang bercampur di rekening travel.'),
P('Menteri Haji dan Umrah Mochamad Irfan Yusuf menyampaikan hasil verifikasi terhadap 3.634 Penyelenggara Perjalanan Ibadah Umrah (PPIU) di Asrama Haji Kelas I Jakarta, Minggu (29/11/2026). Sebanyak 1.499 PPIU atau 41,25 persen memiliki catatan pemeriksaan dari 18 variabel, antara lain akreditasi, masa berlaku bank garansi, status pemblokiran, dan pengaduan masyarakat.'),
P('Di antaranya, 115 PPIU tercatat menjual paket di bawah harga referensi dan 269 PPIU hanya menjual akses Sistem Komputerisasi Pengelolaan Terpadu Umrah dan Haji Khusus (Siskopatuh). Ada pula 39 PPIU dengan catatan penelantaran jemaah. Gus Irfan menegaskan catatan itu tidak serta-merta berarti seluruh perusahaan terbukti melanggar.'),
BJid(20319),
P('“Jangan mudah tergiur harga murah atau janji keberangkatan cepat. Pastikan penyelenggaranya berizin dan layanannya jelas,” kata Gus Irfan.'),
H('Dana Jemaah Bercampur di Rekening Travel'),
P('Wakil Menteri Haji dan Umrah Dahnil Anzar Simanjuntak menyoroti pengelolaan uang jemaah saat bertemu calon petugas Media Center Haji 2027 di Asrama Haji Pondok Gede, Jakarta, Selasa (1/12/2026).'),
P('“Akar masalahnya ada pada dana jemaah yang selama ini disetor langsung dan bercampur di rekening operasional travel tanpa pengawasan, sehingga rawan dipakai untuk keperluan lain atau menalangi keberangkatan jemaah sebelumnya,” ujar Wamenhaj Dahnil Anzar Simanjuntak.'),
P('Kemenhaj merancang rekening penampungan (<em>escrow account</em>) atas nama PPIU yang dananya tidak dapat ditarik langsung. Pencairan dilakukan bertahap, sebagian saat jemaah berangkat dan sisanya setelah jemaah tiba kembali di Indonesia.'),
P('Selama masa transisi, menurut Wamenhaj Dahnil Anzar Simanjuntak, nilai bank garansi dinaikkan dari Rp100 juta menjadi Rp1 miliar. Kemenhaj juga menyusun pedoman harga referensi agar masyarakat tidak mudah tergiur paket di bawah harga wajar.'),
P('“Dalam jangka panjang, kami ingin memastikan hanya travel yang sehat dan memiliki kecukupan modal yang mampu bertahan, bukan travel yang hidup dari jualan promo murah dan skema ponzi,” kata Wamenhaj Dahnil Anzar Simanjuntak.'),
H('Moratorium Izin dan Razia di Daerah'),
P('Dalam rapat kerja bersama Komisi VIII DPR RI di Jakarta, Senin (30/11/2026), Wamenhaj Dahnil Anzar Simanjuntak menyatakan Kemenhaj memberlakukan moratorium izin PPIU baru. Ia menyebut ratusan PPIU yang menjual akses Siskopatuh kepada travel tidak berizin membuat modus penipuan menjadi “luar biasa pelik”.'),
P('Kemenhaj memberi PPIU yang tidak beraktivitas sejak izin terbit pada 2023–2025 kesempatan akreditasi hingga 31 Desember 2026. Setelah batas itu, pemblokiran berlaku otomatis lewat sistem.'),
P('Kemenhaj menginstruksikan kepala kantor wilayah dan kepala kantor di daerah menggencarkan razia serta edukasi kepada tokoh masyarakat. Langkah itu untuk mempersempit ruang gerak travel ilegal dan praktik subkontrak yang kerap menyasar kelompok pengajian serta skema arisan umrah. Di Terminal 2 Bandara Soekarno-Hatta, petugas khusus ditempatkan setiap hari untuk menyaring keberangkatan jemaah oleh pihak non-PPIU.'),
BJid(17851),
P('Kemenhaj mengimbau masyarakat memastikan legalitas PPIU sebelum mendaftar umrah, serta mencermati kejelasan paket perjalanan, fasilitas, dan layanan yang dijanjikan.'),
CTA,
]
print(check(title,excerpt,b)); save(i,title,excerpt,b)
