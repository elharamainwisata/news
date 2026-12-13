import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=21102
title='Kemenag: Jam Tangan dan Ikat Pinggang Boleh Dipakai Laki-laki saat Ihram, Pakaian Bertangkup Dilarang'
excerpt='Kemenag menyebut jemaah laki-laki boleh memakai jam tangan, cincin, kacamata, dan ikat pinggang saat ihram, sedangkan pakaian bertangkup tetap dilarang.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Kementerian Agama (Kemenag) menyebut jemaah laki-laki boleh memakai jam tangan dan ikat pinggang saat berihram, sedangkan pakaian bertangkup tetap dilarang.'),
P('Anggota Media Center Kementerian Agama Widi Dwinanda menyampaikan hal itu di Asrama Haji Pondok Gede, Jakarta, Senin (10/6/2024), menjelang puncak haji 2024. Penjelasan tersebut membahas larangan dan kebolehan selama jemaah dalam keadaan ihram.'),
P('“Jemaah juga diperbolehkan memakai kacamata, jam tangan, cincin, ikat pinggang, bernaung di bawah payung, mobil, tenda dan pohon,” kata Anggota Media Center Kementerian Agama Widi Dwinanda.'),
BJid(20626),
P('Larangan bagi laki-laki mencakup pakaian bertangkup, yaitu pakaian yang ujung kainnya disatukan secara permanen seperti baju atau celana. Jemaah laki-laki juga dilarang memakai kaus kaki atau sepatu yang menutupi mata kaki dan tumit, serta penutup kepala yang melekat seperti topi, peci, dan sorban.'),
P('Larangan itu berdasar hadis riwayat Bukhari dan Muslim dari Abdullah bin Umar radhiyallahu ‘anhuma. Nabi Muhammad SAW ditanya tentang pakaian orang yang berihram, lalu menjawab bahwa ia tidak mengenakan kemeja, serban, celana, jubah bertudung, dan khuf. Bila tidak mendapatkan sandal, ia boleh memakai khuf yang dipotong di bawah mata kaki.'),
P('Pada Kamis (13/6/2024), Anggota Media Center Kementerian Agama Widi Dwinanda meminta jemaah laki-laki lanjut usia berlatih memakai ihram bersama pembimbing ibadah kloter. Salah satu contohnya, ikat pinggang atau sabuk dipasang di atas pusar, lalu ditutup gulungan kain ihram hingga tidak terlihat.'),
P('Ia juga menyarankan jemaah memakai kain ihram yang nyaman dan tidak mengekang gerakan kaki dan tangan.'),
P('Bagi jemaah laki-laki yang akan berumrah, jam tangan dan ikat pinggang boleh dibawa. Cara memakai kain ihram bersama sabuk sebaiknya dilatih lebih dulu bersama pembimbing sebelum berangkat.'),
CTA,
]
print(check(title,excerpt,b)); save(i,title,excerpt,b)
