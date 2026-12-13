import json,re,html,sys
CTA='<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'
def bj(link,title):
    return '<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="%s">%s</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'%(link,title)
def h2(t):
    return '<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>%s</strong></h2>\n<!-- /wp:heading -->'%t
def build(items):
    out=[];first=True
    for it in items:
        if isinstance(it,tuple):
            kind=it[0]
            out.append(bj(it[1],it[2]) if kind=='bj' else h2(it[1]))
        else:
            p=it
            if first:
                p='<strong>ELHARAMAIN NEWS</strong> – '+p; first=False
            out.append('<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->'%p)
    out.append(CTA)
    return '\n\n'.join(out)
L='https://news.elharamainwisata.com/'
D={}

D[22249]=dict(
title='Danantara Luncurkan Bait Jemaah dan Gandeng Penyelenggara Haji-Umrah untuk Hotel di Makkah',
excerpt='Danantara Indonesia meluncurkan Bait Jemaah di Jakarta, 8 Desember 2026, dan meneken nota kesepahaman dengan penyelenggara haji dan umrah untuk hotel di Makkah.',
items=[
'Danantara Indonesia meluncurkan Bait Jemaah, inisiatif peningkatan akomodasi dan layanan pendukung bagi jemaah haji dan umrah Indonesia di Makkah, di Jakarta pada Selasa (8/12/2026).',
'Peluncuran dilakukan lewat PT Danantara Investment Management bersama Thakher Development Company. Langkah pertamanya adalah investasi pada Novotel Thakher Makkah, hotel bintang empat berkapasitas 1.461 kamar yang sudah menghasilkan imbal hasil.',
'Hotel itu berjarak sekitar 1,5 kilometer di utara Masjidil Haram. Danantara juga berinvestasi pada lahan seluas 4,4 hektare yang berpotensi dikembangkan menjadi 4.721 kamar tambahan.',
('bj',L+'bait-jemaah-diluncurkan-akomodasi-indonesia-di-makkah-diawali-1-461-kamar/','Bait Jemaah Diluncurkan, Akomodasi Indonesia di Makkah Diawali 1.461 Kamar'),
'Bait Jemaah akan dibangun bertahap dengan komitmen investasi untuk 13 menara dan satu pusat perbelanjaan, lengkap dengan layanan katering dan kesehatan. Peletakan batu pertama ditargetkan pada awal 2027, menyesuaikan permintaan, kesiapan operasional, dan peluang kemitraan.',
'Danantara memperkirakan proyek ini membuka sekitar 3.000 lapangan kerja, termasuk bagi warga negara Indonesia. Menurut Kementerian Haji dan Umrah, sekitar 1,8 juta jemaah Indonesia berangkat ke Makkah untuk haji dan umrah sepanjang 2025, sehingga kebutuhan akomodasi terus tumbuh.',
('h2','Penyelenggara perjalanan ikut diajak'),
'Acara peluncuran mempertemukan penyelenggara perjalanan haji dan umrah, asosiasi industri, serta pemangku kepentingan lain. Mereka menandatangani nota kesepahaman untuk menjajaki kemitraan yang meningkatkan pemanfaatan Novotel Thakher Makkah dan mendukung perluasan Bait Jemaah.',
'Danantara menyebut penyelenggara akan mendapat akses langsung ke mitra Indonesia serta fasilitas yang disesuaikan kebutuhan. Dengan begitu, paket perjalanan lebih mudah ditawarkan dan dipasarkan kepada jemaah Indonesia.',
'Managing Director Danantara Investment Management Djamal Attamimi mengatakan, “Tidak ada institusi yang dapat membangun suatu ekosistem sendirian. Danantara dapat berinvestasi dan mengembangkan aset, tetapi Bait Jemaah hanya akan berhasil dengan dukungan dari seluruh industri.”',
'Ia menyebut pemerintah perlu menetapkan arah dan kerangka kebijakan, sementara asosiasi, penyelenggara ibadah haji khusus, penyelenggara perjalanan ibadah umrah, dan pelaku tur serta travel dibutuhkan karena paling dekat dengan jemaah setiap hari.',
'CEO Danantara Indonesia Rosan Perkasa Roeslani mengatakan, “Keinginan agar Indonesia memiliki kehadiran di Makkah sebenarnya sudah ada sejak lebih dari 30 tahun lalu. Alhamdulillah, dengan dukungan Bapak Presiden Prabowo Subianto, hari ini menjadi langkah awal untuk mewujudkannya.”',
'CEO Danantara Indonesia Rosan Perkasa Roeslani menambahkan, pemerintah Arab Saudi mengarahkan peningkatan standar layanan hospitality haji dan umrah di Makkah dengan sentuhan khas Indonesia.',
('bj',L+'bappenas-catat-potensi-ekonomi-haji-dan-umrah-rp-745-triliun-per-tahun/','Bappenas Catat Potensi Ekonomi Haji dan Umrah Rp 74,5 Triliun per Tahun'),
'Karena peletakan batu pertama baru ditargetkan awal 2027, menara dan pusat perbelanjaan itu masih berupa rencana. Yang sudah beroperasi adalah Novotel Thakher Makkah.',
])

D[21351]=dict(
title='Enam Adab Ziarah di Jabal Uhud, dari Gelang Identitas hingga Tidak Mencoret Batu',
excerpt='Kementerian Agama memuat enam adab bagi jemaah haji di Jabal Uhud: pakai gelang identitas, tidak sendirian, tidak berzikir keras, dan tidak mencoret batu.',
items=[
'Kementerian Agama pada musim haji 2024 menyampaikan enam adab bagi jemaah yang berziarah ke Jabal Uhud, Madinah, dari memakai gelang identitas hingga tidak mencoret batu.',
'Jabal Uhud menjadi salah satu tujuan jemaah haji Indonesia selama di Madinah. Kawasan itu meliputi Masjid Syuhada Uhud, Jabal Rumma sebagai tempat pasukan pemanah pada Perang Uhud, dan makam para syuhada. Perang Uhud dipimpin langsung Rasulullah SAW melawan kaum Quraisy, yang bermula dari kekalahan Quraisy di Perang Badar. Sebanyak 70 sahabat gugur, termasuk paman Nabi, Hamzah bin Abdul Muthalib.',
'Adab pertama dan kedua menyangkut identitas. Jemaah haji Indonesia wajib mengenakan kartu identitas yang biasanya dikalungkan, gelang jemaah, serta atribut seragam rombongan seperti batik haji. Perlengkapan itu memudahkan petugas melacak identitas dan lokasi penginapan jemaah yang tersesat atau tertinggal dari rombongan.',
('bj',L+'kemenhaj-saudi-atur-adab-ziarah-makam-rasulullah-saw-masuk-bab-as-salam-dilarang-sentuh-terali/','Kemenhaj Saudi Atur Adab Ziarah Makam Rasulullah SAW: Masuk Bab As-Salam, Dilarang Sentuh Terali'),
'Ketiga, jemaah tidak berjalan sendirian atau terpisah dari rombongan. Selain mencegah tersesat, kebersamaan itu menghindarkan jemaah dari penipuan oknum penjual di area Uhud.',
'Keempat, jemaah melapor kepada ketua rombongan dan mengajak teman bila hendak ke kamar kecil atau keperluan lain yang mengharuskan berpisah.',
('bj',L+'wadi-qanat-di-selatan-uhud-ditata-dengan-jalur-marmer-dan-titik-pandang-jadi-rumah-burung-migran/','Wadi Qanat di Selatan Uhud Ditata dengan Jalur Marmer dan Titik Pandang, Jadi Rumah Burung Migran'),
'Kelima, jemaah tidak berdoa dan berzikir dengan suara keras di makam syuhada. Kementerian Agama menyebut jemaah adalah tamu di negara lain dan perlu mengikuti aturan tuan rumah, sehingga penjaga makam biasanya menegur, bahkan mengusir pengunjung yang melanggar.',
'“Ya Hajj, mamnu’” (tidak boleh), tegas penjaga makam syuhada Uhud.',
'Keenam, jemaah tidak mencoret-coret. Sejumlah jemaah haji Indonesia terlihat meninggalkan coretan nama pada batu di Jabal Rumma. Kementerian Agama meminta jemaah cukup meninggalkan doa dan foto bersama, tanpa menulis nama dan asal negara. Menurut Kementerian Agama, coretan itu merusak situs sejarah Rasulullah SAW dan para sahabat, sekaligus nama baik Indonesia.',
'Penjaga makam syuhada Uhud Syeh Salih menyebut mencoret-coret sangat dilarang dan tidak ada manfaatnya bagi pelakunya.',
])

D[21345]=dict(
title='Lima Salat Berdalil Hadis yang Bisa Dikerjakan di Raudhah, dari Tahiyatul Masjid hingga Tahajud',
excerpt='Jemaah yang masuk Raudhah di Masjid Nabawi dapat mengerjakan salat tahiyatul masjid, dhuha, tahajud, taubat, dan qadha, masing-masing ada dalilnya.',
slug='lima-salat-berdalil-yang-bisa-dikerjakan-di-raudhah',
items=[
'Jemaah yang mendapat giliran masuk Raudhah di Masjid Nabawi, Madinah, dapat mengerjakan lima salat yang berdalil Al-Qur’an dan hadis: tahiyatul masjid, dhuha, tahajud, taubat, dan qadha.',
'Raudhah adalah bagian Masjid Nabawi yang disebut Rasulullah SAW sebagai taman surga. Dalam hadis riwayat Bukhari dari Abu Hurairah RA, beliau bersabda, “Antara rumahku dan mimbarku ada taman dari taman-taman surga, dan mimbarku berada di atas telagaku.” Abu Hurairah RA juga meriwayatkan sabda beliau dalam Sahih Bukhari, satu salat di masjidnya lebih baik daripada seribu salat di masjid lain, kecuali Masjidilharam.',
'Bagi jemaah haji Indonesia, masuk Raudhah gratis. Kepala Daerah Kerja Madinah Khalilurrahman menegaskannya pada Selasa (28/4/2026), sedangkan Kepala Bidang Media Center Haji PPIH Arab Saudi Ichsan Marsha menyebut akses resminya hanya lewat barcode, yakni tasrih bagi rombongan atau aplikasi Nusuk bagi jemaah mandiri.',
('bj',L+'izin-raudhah-lewat-nusuk-sekali-per-365-hari-jemaah-bisa-pakai-jalur-instan-dan-daftar-tunggu/','Izin Raudhah lewat Nusuk Sekali per 365 Hari, Jemaah Bisa Pakai Jalur Instan dan Daftar Tunggu'),
'Salat pertama adalah tahiyatul masjid. Abu Qatadah bin Rabi’ Al-Anshari RA meriwayatkan sabda Nabi SAW dalam Sahih Bukhari, “Jika salah seorang dari kalian masuk masjid, janganlah ia duduk sebelum salat dua rakaat.”',
'Kedua, salat dhuha. Abu Hurairah RA berkata dalam Sahih Bukhari bahwa kekasihnya, Rasulullah SAW, berwasiat tiga hal: berpuasa tiga hari setiap bulan, salat dua rakaat dhuha, dan salat witir sebelum tidur.',
('bj',L+'jam-kunjungan-raudhah-laki-laki-dan-perempuan-jadwal-jumat-berbeda-dan-wajib-pesan-lewat-nusuk/','Jam Kunjungan Raudhah Laki-laki dan Perempuan, Jadwal Jumat Berbeda dan Wajib Pesan lewat Nusuk'),
'Ketiga, salat tahajud. Allah SWT berfirman dalam surah Al-Isra ayat 79, “Dan pada sebagian malam lakukanlah salat tahajud sebagai suatu ibadah tambahan bagimu; mudah-mudahan Tuhanmu mengangkatmu ke tempat yang terpuji.”',
'Keempat, salat taubat. Abu Bakar ash-Shiddiq RA meriwayatkan dalam Sunan Abu Dawud nomor 1521 bahwa Rasulullah SAW bersabda, jika seorang hamba berbuat dosa, berwudu dengan baik, lalu berdiri salat dua rakaat dan memohon ampun kepada Allah, maka Allah mengampuninya. Al-Albani menilai hadis ini sahih.',
'Kelima, salat qadha bagi yang meninggalkan salat karena lupa. Anas bin Malik RA meriwayatkan dalam Sahih Bukhari nomor 597, “Barang siapa lupa suatu salat, hendaklah ia salat ketika mengingatnya. Tidak ada tebusan baginya selain itu.”',
])

D[21343]=dict(
title='Petugas Haji Imbau Jemaah Berkelompok dan Bawa Kartu Nusuk agar Tidak Tersesat di Tanah Suci',
excerpt='Petugas haji Indonesia di Madinah dan Makkah mengimbau jemaah bergerak berkelompok, membawa Kartu Nusuk, dan melapor ke petugas bila terpisah dari rombongan.',
items=[
'Petugas PPIH Arab Saudi mengimbau jemaah bergerak berkelompok dan membawa Kartu Nusuk agar tidak terpisah dari rombongan di Madinah dan Makkah pada musim haji 2026.',
'Kepala Seksi Perlindungan Jemaah Daerah Kerja Madinah Ali Nurohim mengimbau jemaah tidak berangkat sendirian ke masjid. Ia meminta jemaah memakai sistem berpasangan atau rombongan kecil (<em>buddy system</em>) supaya tidak terpisah dan mudah saling membantu bila ada kendala.',
'“Jangan sampai kartu Nusuk hilang atau tertinggal, karena itu penting untuk kelancaran ibadah,” tegas Kepala Seksi Perlindungan Jemaah Daerah Kerja Madinah Ali Nurohim di Madinah, Selasa (21/4/2026).',
'Di Masjid Nabawi, Seksi Perlindungan Jemaah menyiagakan lima pos selama 24 jam. Posnya berada di Pintu 336, Pintu 328, Pintu 310, Pintu 360, dan area Raudhah.',
('bj',L+'masuk-masjid-nabawi-kini-dipandu-274-papan-berkode-warna-dan-106-layar-status-pintu/','Masuk Masjid Nabawi Kini Dipandu 274 Papan Berkode Warna dan 106 Layar Status Pintu'),
'Di Makkah, Kepala Seksi Perlindungan Jemaah PPIH Arab Saudi Daerah Kerja Makkah Tulus Widodo meminta jemaah dan petugas bergerak dalam kelompok minimal tiga orang. Menurut dia, tidak cukup berdua.',
'“Wajib bawa Kartu Nusuk,” kata Kepala Seksi Perlindungan Jemaah PPIH Arab Saudi Daerah Kerja Makkah Tulus Widodo di Makkah, Selasa (28/4/2026), merujuk pada jemaah yang beraktivitas di luar hotel.',
'Ia juga meminta jemaah memakai taksi resmi berwarna putih atau hijau menuju Masjidil Haram. Taksi tidak resmi berpotensi menurunkan jemaah di lokasi yang jauh dari masjid.',
('h2','Banyak pintu, mudah lupa tempat'),
'Pelaksana Bimbingan Ibadah PPIH Arab Saudi Daerah Kerja Makkah Abdul Aziz Siswanto menyebut jemaah kerap hilang di Masjidil Haram karena pintunya banyak. “Begitu masuk ke area Masjidil Haram, bisa jadi orang tersesat jalannya. Banyak pintu. Lupa pintunya, lupa naruh sendalnya, lupa tempat wudunya, lupa tempat pertemuannya,” ujarnya di Makkah, Selasa (5/5/2026).',
'Karena itu, Pelaksana Bimbingan Ibadah PPIH Arab Saudi Daerah Kerja Makkah Abdul Aziz Siswanto meminta jemaah lanjut usia, penyandang disabilitas, dan jemaah berisiko tinggi mengoptimalkan ibadah di masjid hotel masing-masing.',
'Menjelang puncak haji, Juru Bicara Kementerian Haji dan Umrah Maria Assegaff meminta jemaah membawa dokumen identitas, kartu jemaah, dan gelang identitas, serta tidak bergerak sendiri. Ia menyampaikannya di Jakarta, Minggu (24/5/2026).',
('bj',L+'jalur-pejalan-kaki-19-000-meter-persegi-hubungkan-hotel-dan-masjid-nabawi-di-kawasan-sentral-madinah/','Jalur Pejalan Kaki 19.000 Meter Persegi Hubungkan Hotel dan Masjid Nabawi di Kawasan Sentral Madinah'),
'Di Mina, Juru Bicara Kementerian Haji dan Umrah Maria Assegaff mengatakan 19 mobil golf disiagakan untuk membantu jemaah yang kelelahan, terpisah dari rombongan, atau kehilangan arah setelah melontar jumrah. Jemaah yang menemukan rekannya kebingungan diminta segera melapor kepada petugas terdekat, kata Maria pada Jumat (29/5/2026).',
])

if __name__=='__main__':
    for i,d in D.items():
        c=build(d['items'])
        txt=re.sub(r'<!--.*?-->','',c,flags=re.S)
        body=html.unescape(re.sub(r'<[^>]+>',' ',txt))
        # words excluding CTA and baca juga
        main=[x for x in d['items'] if not isinstance(x,tuple)]
        wc=len(' '.join(main).split())
        print(i,'words',wc,'title',len(d['title'].split()),'excerpt',len(d['excerpt']),'h2',sum(1 for x in d['items'] if isinstance(x,tuple) and x[0]=='h2'),'bj',sum(1 for x in d['items'] if isinstance(x,tuple) and x[0]=='bj'))
        json.dump(dict(id=i,title=d['title'],content=c,excerpt=d['excerpt'],**({'slug':d['slug']} if 'slug' in d else {})),open('/home/khaeruddien/elharamain-news/rewrite-1211/w3b1-%d.json'%i,'w'),ensure_ascii=False)
