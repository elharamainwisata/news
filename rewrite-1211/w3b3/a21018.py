import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=21018
d=load(i)
IMG=img(d)
title='Tiga Perluasan Era Saudi Ubah Masjidil Haram yang Dulu Hanya Seluas 28.000 Meter Persegi'
excerpt='Masjidil Haram yang dulu seluas 28.000 meter persegi tumbuh lewat tiga perluasan era Saudi pada 1375 H, 1409 H, dan 1434 H hingga punya lebih dari 210 pintu.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Masjidil Haram yang kini dikelilingi bangunan bertingkat dan terowongan pernah hanya seluas 28.000 meter persegi, sebelum tiga perluasan era Kerajaan Arab Saudi dimulai pada 1375 Hijriah.'),
P('Kementerian Haji dan Umrah Arab Saudi menyebut perluasan pertama dimulai pada masa Raja Saud pada 1375 H atau 1956 M. Saat itu masjid seluas 28.000 meter persegi dan menampung sekitar 50.000 jemaah. Proyek yang juga mencakup pemugaran Ka’bah ini memakan waktu kurang lebih sepuluh tahun.'),
P('Perluasan kedua digagas Raja Fahd bin Abdulaziz pada 1409 H atau 1989 M di sisi barat masjid. Tujuannya menyiapkan lonjakan pengunjung pada musim haji dan umrah. Proyek ini menambah menara, membangun gedung baru tiga lantai seluas 189.000 meter persegi, dan memasang eskalator di dua gedung.'),
BJid(19921),
IMG,
H('Perluasan Ketiga Terbesar dalam Sejarah'),
P('Perluasan ketiga dimulai pada masa Raja Abdullah bin Abdulaziz pada 1434 H atau 2013 M di sisi utara. Kementerian menyebutnya perluasan terbesar sepanjang sejarah masjid. Pengerjaannya dibagi tiga tahap, yaitu gedung perluasan, pelataran luar beserta toilet, koridor, dan terowongan, lalu area layanan seperti pendingin udara, listrik, dan air.'),
P('Salah satu bagian masjid, Koridor Abbasiyah, dibangun pada masa Khalifah Abbasiyah Muhammad al-Mahdi, lalu terus dikembangkan dari masa ke masa, termasuk lewat perluasan era Saudi.'),
P('Kini Masjidil Haram memiliki lebih dari 210 pintu dari kayu berkualitas tinggi berhias tembaga. Setiap pintu ditandai panel bernomor yang menyala sehingga terlihat dari jauh. Lima pintu utamanya adalah Pintu Raja Abdulaziz nomor 1 dan Pintu Raja Fahd nomor 79 di pelataran barat, Bab Al-Safa nomor 11 di sisi selatan, serta Bab Al-Fath nomor 45 dan Pintu Umrah nomor 62 di pelataran utara.'),
P('Menurut Kementerian Haji dan Umrah Arab Saudi, pintu-pintu itu memudahkan akses sekaligus membantu mengatur arus jutaan pengunjung.'),
BJid(22267),
P('Pelataran luar masjid berlantai marmer yang tetap sejuk. Fasilitasnya mencakup tempat penitipan barang, titik air Zamzam, kipas kabut, dan tempat wudu.'),
P('Bagi jemaah umrah, mencatat nomor pintu tempat masuk dan menyepakati titik kumpul dengan rombongan akan memudahkan, mengingat pintunya lebih dari 210.'),
CTA,
]
print(check(title,excerpt,b)); save(i,title,excerpt,b)
