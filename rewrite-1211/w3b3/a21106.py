import sys; sys.path.insert(0,'/home/khaeruddien/elharamain-news/rewrite-1211/w3b3')
from lib import *
i=21106
title='eSIM Saudi Diaktifkan lewat Kode QR atau Aplikasi Operator, Nusuk Sediakan Pilihan SIM dan eSIM'
excerpt='Jemaah umrah bisa memesan SIM atau eSIM lewat Nusuk; regulator telekomunikasi Saudi menjelaskan eSIM aktif lewat kode QR atau aplikasi resmi operator.'
b=[
P('<strong>ELHARAMAIN NEWS</strong> – Jemaah umrah dapat memesan kartu SIM atau eSIM Saudi lewat aplikasi Nusuk, sementara regulator telekomunikasi Saudi menjelaskan eSIM diaktifkan dengan kode QR atau aplikasi resmi operator.'),
P('Kementerian Haji dan Umrah Arab Saudi memasukkan paket konektivitas ke dalam layanan elektronik Nusuk. Layanan ini memungkinkan pengunjung membeli paket seluler dan internet selama tinggal di Arab Saudi, dengan pilihan jenis kartu berupa SIM fisik atau eSIM.'),
P('Pemesan masuk ke aplikasi Nusuk, membuka bagian toko, lalu memilih layanan kartu SIM. Data pesanan yang diisi meliputi bandara kedatangan, tanggal dan jam kedatangan, serta nomor penerbangan yang sifatnya opsional. Setelah memilih paket dan jenis kartu, pemesan membayar untuk menyelesaikan pesanan.'),
BJid(20204),
P('Komisi Komunikasi, Antariksa, dan Teknologi Saudi (CST) menerangkan eSIM sebagai chip tertanam di dalam perangkat yang menggantikan kartu SIM biasa. Berbeda dengan SIM fisik, eSIM tidak memerlukan slot dan tidak dapat dicabut dari perangkat.'),
P('Menurut CST, pelanggan dapat berlangganan dan mengunduh profil konfigurasi eSIM dari jarak jauh tanpa mendatangi gerai operator. Perpindahan dari satu operator ke operator lain juga bisa dilakukan kapan saja tanpa ke gerai.'),
P('Aktivasi dilakukan dengan memindai kode QR pada voucher dari operator, lewat aplikasi resmi operator, dengan berlangganan paket tertentu, memasukkan data secara manual, atau saat memindahkan eSIM dari perangkat lama. eSIM aktif begitu seluruh langkah aktivasi selesai.'),
P('CST juga menyebut satu perangkat dapat memuat beberapa nomor sekaligus dalam bentuk profil konfigurasi. eSIM pun bekerja di perangkat selain ponsel, seperti tablet, laptop, dan jam tangan pintar.'),
P('Calon jemaah umrah yang ingin memesan lewat Nusuk dapat menyiapkan data kedatangan, yakni bandara, tanggal, dan jam tiba, sebelum membuka layanan kartu SIM di aplikasi.'),
CTA,
]
print(check(title,excerpt,b)); save(i,title,excerpt,b)
