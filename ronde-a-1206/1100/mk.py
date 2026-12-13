import json
from PIL import Image
def save(src,out,box=None):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    im.save(out,quality=82); print(out,im.size)
save('raw/full/571.jpg','group-desember-2026-silver-depan-kabah.jpg')
save('raw/full/236.jpg','group-desember-2026-silver-masjid-quba.jpg',(0,78,960,1278))
save('raw/full/360.jpg','group-desember-2026-silver-spanduk-pegunungan.jpg')
save('raw/full/497.jpg','group-desember-2026-silver-stasiun-kereta-haramain.jpg')
P=[
'<strong>ELHARAMAIN NEWS</strong> – Rombongan jemaah umrah Elharamain Wisata Group Desember 2026 Silver menjalani rangkaian kegiatan di Tanah Suci, mulai dari berkumpul di Masjid Nabawi, ziarah ke Masjid Quba, naik Kereta Haramain dalam balutan ihram, hingga berfoto bersama di depan Ka’bah. Rombongan ini mengikuti program perjalanan sembilan hari.',
'Di Madinah, jemaah berpose di pelataran Masjid Nabawi, di bawah deretan payung raksasa yang terbuka. Sebagian lainnya berfoto di dekat pagar dengan latar Kubah Hijau dan menara masjid di bawah langit berawan. Puluhan jemaah laki-laki berseragam biru tua juga berkumpul di antara pilar dan lengkungan masjid, sebagian berdiri dan sebagian berjongkok di atas karpet.',
'Ziarah berlanjut ke Masjid Quba. Sejumlah jemaah perempuan bergamis gelap dengan kerudung bercorak biru muda dan kartu identitas bertali biru berfoto bersama di pelataran, tepat di depan payung peneduh, kubah putih, dan menara masjid. Jemaah lain mengambil gambar dari sisi taman, dengan deretan batang pohon dan bangunan masjid di belakang mereka.',
'%%IMG2%%',
'Menurut <a href="https://www.spa.gov.sa/en/N2077155">laporan Saudi Press Agency (SPA) pada April 2024</a>, kawasan Quba merupakan situs bersejarah penting yang terkait dengan kehidupan Nabi Muhammad SAW, dan di sanalah masjid pertama dalam Islam dibangun. Sekitar 38 meter di sebelah barat Masjid Quba terdapat Sumur Aris, yang dikenal karena disebut dalam hadis tentang Rasulullah SAW.',
'Rombongan juga membentangkan spanduk bertuliskan nama grup di sebuah pelataran berpaving dengan latar pegunungan batu berwarna kemerahan. Sebuah bendera biru berkibar di antara jemaah yang berbaris. Kegiatan lain di sela ziarah antara lain duduk santai di bangku berlapis kain merah di bawah rindang pohon kurma serta mencoba naik unta berpelana kain warna-warni.',
'%%IMG3%%',
'Perjalanan menuju Makkah diwarnai suasana serba putih. Jemaah laki-laki sudah mengenakan kain ihram ketika berfoto bersama di depan gedung stasiun beratap lebar bergelombang dengan dinding berkisi motif geometris. Di dalam gerbong Kereta Haramain, mereka duduk di kursi masing-masing, sebagian mengacungkan jempol dan tersenyum ke arah kamera. Suasana serupa juga pernah dimuat dalam liputan <a href="https://news.elharamainwisata.com/group-november-2026-silver-naik-atv-di-lembah-berihram-di-kereta-haramain-hingga-depan-kabah/">Group November 2026 Silver yang berihram di Kereta Haramain</a>.',
'%%IMG4%%',
'Di Masjidil Haram, rombongan berkumpul pada malam hari di lantai marmer putih dengan Ka’bah di belakang mereka. Jemaah laki-laki berkain ihram berdiri berjajar di barisan belakang, sedangkan jemaah perempuan berbusana hitam bermotif bunga duduk bersimpuh di depan. Menara masjid dan gedung-gedung tinggi yang bermandikan cahaya melengkapi latar. Sejumlah jemaah berfoto pula dalam kelompok yang lebih kecil di sekitar tempat tersebut. Rangkaian dari Quba sampai Ka’bah juga dijalani <a href="https://news.elharamainwisata.com/group-oktober-2026-silver-bentangkan-spanduk-di-masjid-quba-berihram-hingga-depan-kabah/">Group Oktober 2026 Silver</a>.',
'Bagi calon jemaah yang akan menjalani rute serupa, pilih alas kaki yang nyaman dan mudah dilepas serta siapkan kantong untuk menyimpannya saat masuk masjid. Sebelum naik kereta dalam keadaan ihram, tanyakan kepada pembimbing kapan dan di mana niat dilafalkan, lalu pastikan perlengkapan penting berada di tas kecil yang mudah dijangkau. Saat berfoto di pelataran yang ramai, segera menepi setelah selesai agar tidak menghalangi jemaah lain.',
'<em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em>']
open('content.html','w').write('\n\n'.join(p if p.startswith('%%') else f'<!-- wp:paragraph --><p>{p}</p><!-- /wp:paragraph -->' for p in P)+'\n')
cap='Foto: Dokumentasi Elharamain Wisata'
def im(f,alt,seen,ev): return {"file":f,"alt":alt,"caption":cap,"seen":seen,"evidence":ev}
j={"slot":"1100","category":24,"title":"Group Desember 2026 Silver Ziarah Quba, Naik Kereta Haramain, hingga Berkumpul di Depan Ka’bah",
"excerpt":"Jemaah Elharamain Wisata Group Desember 2026 Silver berziarah ke Masjid Quba, naik Kereta Haramain dalam ihram, hingga berkumpul di depan Ka’bah.",
"tags":[34,1207,873,728],"content_file":"content.html","images":{
"1":im('group-desember-2026-silver-depan-kabah.jpg','Jemaah umrah Elharamain Wisata Group Desember 2026 Silver berfoto bersama pada malam hari dengan latar Kabah','Rombongan berihram dan berbusana hitam di depan Kabah malam hari','Drive #571'),
"2":im('group-desember-2026-silver-masjid-quba.jpg','Jemaah perempuan Elharamain Wisata Group Desember 2026 Silver berfoto di pelataran Masjid Quba','Perempuan bergamis gelap di depan payung, kubah dan menara putih Quba','Drive #236'),
"3":im('group-desember-2026-silver-spanduk-pegunungan.jpg','Rombongan Elharamain Wisata Group Desember 2026 Silver membentangkan spanduk berlatar pegunungan batu','Spanduk nama grup, bendera biru, pegunungan kemerahan','Drive #360'),
"4":im('group-desember-2026-silver-stasiun-kereta-haramain.jpg','Jemaah Elharamain Wisata Group Desember 2026 Silver berkain ihram berfoto di depan gedung stasiun','Rombongan berihram dengan spanduk di depan stasiun beratap bergelombang','Drive #497; kereta Haramain di #502-528')},
"sensitive":False,"topic_type":"UMROH","word_count":0,"sources":["https://drive.google.com/drive/folders/142_OIXDe19rkSvplR0wQS0R8vWQbONhj","https://www.spa.gov.sa/en/N2077155"],
"notes":"Grup baru 1448 H/7.DESEMBER, belum pernah diberitakan. Foto aula/bus (pra-keberangkatan) tidak dipakai."}
json.dump(j,open('article.json','w'),ensure_ascii=False,indent=1)
