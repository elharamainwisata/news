import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=20989
d=load(i)
IMG=img(d)
title='Jalur Pejalan Kaki Masjid Nabawi–Quba Dilengkapi Kendaraan Listrik, Layanan Lansia Disiagakan di Quba'
excerpt='Jalur pejalan kaki Masjid Nabawi–Quba di Madinah punya kendaraan listrik dan jalur sepeda; kendaraan khusus lansia disiagakan di area Masjid Quba.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Jalur pejalan kaki yang menghubungkan Masjid Nabawi dan Masjid Quba di Madinah dilengkapi kendaraan listrik, jalur sepeda, serta area layanan dan tempat duduk.'),
P('Jalur bernama Quba Walking Trail itu menjadi rute langsung bagi jemaah yang berziarah dari kawasan Masjid Nabawi ke Masjid Quba. Pada Maret 2025, ribuan orang tercatat melintasinya setiap hari, melewati kawasan komersial berisi gerai makanan, toko, dan kafe.'),
IMG,
P('Di Masjid Quba sendiri, Otoritas Pengembangan Wilayah Madinah dan instansi terkait menyiapkan layanan terpadu bagi pengunjung yang meningkat pada musim umrah, Selasa (8/12/2026). Layanan itu meliputi pengaturan pergerakan, pengelolaan kerumunan, panduan arah, bimbingan agama, air Zamzam, serta kebersihan, sterilisasi, dan pewangian.'),
BJid(21011),
P('Kendaraan khusus juga dioperasikan untuk mengangkut lansia dan penyandang disabilitas di area masjid. Pelataran disiapkan untuk salat dengan naungan luar ruang, penerangan, pendingin udara, dan sistem suara yang ditingkatkan, serta karpet baru di area yang luas.'),
P('Masjid Quba adalah masjid pertama yang dibangun setelah hijrah Nabi Muhammad SAW ke Madinah. Masjid ini sedang dikembangkan lewat proyek perluasan Masjid Quba dan sekitarnya yang digagas Raja Salman bin Abdulaziz Al Saud.'),
P('Proyek itu menargetkan daya tampung naik dari 15.000 menjadi sekitar 66.000 jemaah, dengan total luas 50.000 meter persegi. Kawasan sekitar juga dikembangkan, termasuk situs bersejarah, jaringan jalan, dan layanan bagi pengunjung.'),
BJid(21129),
P('Nabi Muhammad SAW sendiri mendatangi Masjid Quba setiap Sabtu, baik berkendara maupun berjalan kaki, sebagaimana hadis riwayat Bukhari dan Muslim dari Abdullah bin Umar radhiyallahu ‘anhuma. Hadis riwayat Ibnu Majah dari Sahl bin Hunaif menyebut orang yang bersuci di rumahnya lalu salat di Masjid Quba memperoleh pahala seperti umrah.'),
P('Jemaah umrah yang hendak ke Quba dapat menanyakan pilihan jalan kaki atau kendaraan listrik di jalur itu kepada pembimbing rombongan.'),
CTA,
]
print(check(title,excerpt,b)); save(i,title,excerpt,b)
