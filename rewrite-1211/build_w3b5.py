import json, re, subprocess, sys, os
os.chdir('/home/khaeruddien/elharamain-news')
POOL = {x['id']: x for x in json.load(open('rewrite-1211/pool.json'))}
CTA = '<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'


def P(t):
    return '<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->' % t


def H(t):
    assert 4 <= len(t.split()) <= 9, t
    return '<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>%s</strong></h2>\n<!-- /wp:heading -->' % t


def BJ(i):
    x = POOL[i]
    return ('<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n'
            '<p><strong>Baca Juga :</strong> <a href="%s">%s</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->' % (x['link'], x['title']))


def build(items):
    out = []
    first = True
    for kind, v in items:
        if kind == 'p':
            if first:
                v = '<strong>ELHARAMAIN NEWS</strong> – ' + v
                first = False
            out.append(P(v))
        elif kind == 'h':
            out.append(H(v))
        elif kind == 'bj':
            out.append(BJ(v))
    out.append(CTA)
    return '\n\n'.join(out)


def plain(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()

D = {}

# ---------------- 20506
D[20506] = dict(
    title='Kementerian Haji Saudi: Anak di Atas 5 Tahun ke Masjidil Haram Harus Berizin Umrah Nusuk',
    excerpt='Kementerian Haji Saudi meminta izin umrah Nusuk bagi anak di atas lima tahun ke Masjidil Haram, lengkap dengan gelang identitas dan tanpa kereta bayi.',
    items=[
        ('p', 'Kementerian Haji dan Umrah Arab Saudi mengharuskan orang tua mengurus izin umrah lewat aplikasi Nusuk bagi anak berusia di atas lima tahun yang dibawa ke Masjidil Haram.'),
        ('p', 'Anak dari segala usia boleh diajak salat di Masjidil Haram. Kementerian memperbarui ketentuan itu pada 15 November 2026 dan meminta orang tua memastikan anak membawa kartu atau gelang berisi nama anak serta nomor telepon orang tuanya.'),
        ('p', 'Selama berada di dalam masjid, orang tua diminta selalu menggandeng tangan anak dan tidak menjauh agar anak tidak hilang. Orang tua juga harus memastikan anak tidak mengganggu jemaah yang sedang beribadah.'),
        ('bj', 20045),
        ('p', 'Bila anak terpisah dari rombongan, tersedia pusat bantuan khusus anak di Masjidil Haram. Anak yang hilang diasuh sementara di sana di bawah pengawasan pasukan keamanan Masjidil Haram, yang kemudian menyerahkannya kepada keluarga.'),
        ('p', 'Pos bimbingan dan perawatan bagi orang hilang juga tersebar di sekitar Masjidil Haram dan kawasan tempat suci. Kementerian menekankan pentingnya membawa kartu Nusuk atau kartu identitas umrah setiap saat, terutama bagi lansia dan anak-anak. Jemaah umrah juga disarankan meminta kartu identitas dari hotel yang memuat nama penginapan, alamat, dan nomor kontak.'),
        ('p', 'Kementerian mencantumkan sejumlah barang yang diminta tidak dibawa ke Masjidil Haram, yakni makanan dan minuman kecuali kopi, kurma, dan air, benda tajam, cairan mudah terbakar, tas besar dan koper, serta kereta bayi.'),
        ('p', 'Jemaah boleh datang dengan kursi roda milik sendiri dan memakainya di dalam masjid, asalkan masuk lewat pintu yang disediakan untuk pengguna kursi roda.'),
        ('p', 'Setiap pintu Masjidil Haram memiliki nomor, dan di atasnya terpasang papan petunjuk yang terbaca dari jauh. Lima pintu utama adalah Pintu Raja Abdulaziz nomor 1 dan Pintu Raja Fahd nomor 79 di pelataran barat, Pintu Safa nomor 11 di dekat Mas’a, serta Pintu Al-Fath nomor 45 dan Pintu Umrah nomor 62 di pelataran utara.'),
        ('p', 'Orang tua yang berumrah bersama anak berusia di atas lima tahun perlu memastikan izin di Nusuk sudah terbit sebelum menuju Masjidil Haram, lalu membekali anak dengan gelang atau kartu identitas.'),
    ])

# ---------------- 20512
D[20512] = dict(
    title='Kementerian Haji Saudi dan Kemenhaj Ingatkan Jemaah Minum Cukup dan Berpayung Hadapi Cuaca Panas',
    slug='jemaah-diminta-minum-cukup-dan-berpayung-saat-panas',
    excerpt='Kementerian Haji Saudi meminta jemaah minum cukup, berpayung, dan istirahat tiap selesai ibadah demi mencegah sengatan panas; Kemenhaj mengimbau hal serupa.',
    items=[
        ('p', 'Kementerian Haji dan Umrah Arab Saudi meminta jemaah minum cukup secara berkala, berpayung, dan beristirahat setelah tiap rangkaian ibadah untuk mencegah sengatan panas di Tanah Suci.'),
        ('p', 'Kementerian menyebut sengatan panas sebagai gangguan medis yang lazim pada musim haji. Titik yang paling rawan adalah area tawaf terutama pada siang hari, Mas’a saat padat dan panas, Arafah pada tengah hari, serta Mina di sekitar tempat penyembelihan dan Jamarat karena jaraknya jauh dan jemaah berdesakan saat melontar.'),
        ('p', 'Untuk mencegahnya, kementerian menyarankan jemaah minum air dan jus secara teratur, menghindari paparan matahari terlalu lama, memakai payung dan kacamata hitam, serta mengenakan pakaian longgar berwarna terang dan menghindari pakaian tebal. Masker dianjurkan di tempat ramai dan diganti secara berkala.'),
        ('bj', 16330),
        ('h', 'Cara Menangani Sengatan Panas'),
        ('p', 'Bila jemaah terkena sengatan panas, kementerian meminta ia segera dipindahkan ke tempat sejuk, pakaian luarnya dilepas, dan tubuhnya didinginkan dengan air, terutama kepala dan leher. Jemaah juga diarahkan ke embusan pendingin ruangan atau kipas, diberi minum, lalu dibawa ke fasilitas kesehatan terdekat sambil menghubungi layanan darurat.'),
        ('p', 'Di Indonesia, Juru Bicara Kemenhaj Maria Assegaff mengatakan pada 11 Mei 2026 bahwa suhu di Makkah dan Madinah berkisar 38 hingga 42 derajat Celsius. Ia meminta jemaah tidak memaksakan diri beraktivitas di luar hotel, terutama pada siang hari.'),
        ('p', '“Hemat tenaga, cukup istirahat, makan tepat waktu, minum air putih yang cukup, dan selalu ikuti arahan petugas,” kata Juru Bicara Kemenhaj Maria Assegaff.'),
        ('p', 'Menjelang keberangkatan ke Arafah pada 25 Mei 2026, Maria Assegaff mengimbau jemaah memakai payung, masker, dan alas kaki yang nyaman. Jemaah dengan riwayat penyakit diminta membawa obat pribadi yang mudah dijangkau, dan segera menghubungi petugas kesehatan bila merasa lemas, pusing, atau sesak napas.'),
        ('bj', 17126),
        ('p', 'Ketua Tim Kerja Pemeriksaan Kesehatan Haji Pusat Kesehatan Haji Kemenhaj dr. Muhammad Imran menyebut suhu pada awal musim haji bisa mencapai sekitar 40 derajat Celsius. Menurut dia, suhu itu berbahaya bagi jemaah lanjut usia, dan suhu di atas 45 derajat Celsius berisiko bagi semua kelompok usia.'),
        ('p', 'Bagi calon jemaah haji 2027 yang wukufnya dijadwalkan 15 Mei 2027, payung dan masker termasuk perlengkapan yang disebut baik oleh Saudi maupun Kemenhaj.'),
    ])

# ---------------- 20386
D[20386] = dict(
    title='Tawaf Qudum Disunahkan bagi Jemaah Haji Ifrad dan Qiran Setiba di Makkah',
    slug='tawaf-qudum-disunahkan-bagi-haji-ifrad-dan-qiran',
    excerpt='Kementerian Haji Saudi menyebut tawaf qudum dikerjakan jemaah haji ifrad dan qiran setiba di Makkah, sedangkan jemaah tamattu tidak mengerjakannya.',
    items=[
        ('p', 'Jemaah haji ifrad dan qiran disunahkan mengerjakan tawaf qudum begitu tiba di Makkah, sedangkan jemaah haji tamattu tidak mengerjakannya.'),
        ('p', 'Tawaf qudum, atau tawaf kedatangan yang juga disebut tawaf salam, adalah tawaf pertama bagi jemaah yang berihram untuk haji dan tiba di Makkah jauh sebelum hari Arafah dengan waktu yang cukup. Kementerian Haji dan Umrah Arab Saudi menyebut yang mengerjakannya adalah jemaah yang berniat haji ifrad atau qiran.'),
        ('p', 'Tawaf ini gugur bagi jemaah tamattu, jemaah yang langsung menuju Arafah, serta perempuan yang sedang haid atau nifas. Jemaah tamattu lebih dulu menyelesaikan umrah, memotong atau mencukur rambut, lalu berihram haji dari Makkah pada 8 Zulhijah.'),
        ('bj', 19593),
        ('p', 'Kementerian menggolongkan tawaf kedatangan sebagai amalan sunah haji. Yang mengerjakannya memperoleh pahala, sedangkan yang meninggalkannya tidak dihukum.'),
        ('p', 'Dalilnya antara lain riwayat Aisyah RA dalam hadis Al-Bukhari. Ia menuturkan, hal pertama yang dilakukan Nabi Muhammad SAW setiba di Makkah adalah berwudu, kemudian tawaf. Abu Bakar dan Umar kemudian mengerjakan haji dengan cara yang sama.'),
        ('h', 'Tata Cara dan Sunah Tawaf Kedatangan'),
        ('p', 'Tawaf dikerjakan tujuh putaran dengan Ka’bah berada di sisi kiri, dimulai dari sudut Hajar Aswad. Kementerian menyebut suci dari hadas dan menutup aurat sebagai syarat tawaf.'),
        ('p', 'Pada tawaf kedatangan, laki-laki disunahkan ramal, yakni berjalan cepat dengan langkah pendek pada tiga putaran pertama, dan idtiba’, yakni membuka bahu kanan. Perempuan tidak ber-ramal. Kedua sunah itu tidak dikerjakan pada tawaf ifadah, tawaf wada, maupun tawaf sunah lainnya.'),
        ('p', 'Seusai tujuh putaran, jemaah disunahkan salat dua rakaat, di belakang Maqam Ibrahim bila memungkinkan. Kementerian menganjurkan membaca Surah Al-Kafirun pada rakaat pertama dan Al-Ikhlas pada rakaat kedua.'),
        ('bj', 22267),
        ('p', 'Setelah tawaf qudum, jemaah boleh langsung mengerjakan sa’i haji, sehingga tidak perlu mengulang sa’i seusai tawaf ifadah. Bila jemaah langsung ke Mina atau Arafah, atau tidak sempat tawaf qudum, sa’i haji dikerjakan setelah tawaf ifadah.'),
        ('p', 'Selama menunggu waktu berangkat ke Masyair, jemaah ifrad dan qiran tidak memotong rambut dan tetap dalam keadaan ihram.'),
        ('p', 'Jemaah ifrad dan qiran yang tiba jauh sebelum hari Arafah dapat menjadwalkan tawaf qudum bersama pembimbing, sekaligus memutuskan apakah sa’i haji dikerjakan setelahnya.'),
    ])

# ---------------- 20206
D[20206] = dict(
    title='Makkah dan Bakkah: Ulama Tafsir Beda Pendapat soal Asal Nama Kota Suci',
    excerpt='Para ulama tafsir berbeda pendapat soal Makkah dan Bakkah: sebagian menyebut keduanya satu kota, sebagian membedakan kawasan Baitullah dari seluruh kota.',
    items=[
        ('p', 'Para ulama tafsir berbeda pendapat tentang Makkah dan Bakkah: sebagian menyebut keduanya nama satu kota, sebagian lain membedakan kawasan Baitullah dari seluruh kota.'),
        ('p', 'Surah Ali Imran ayat 96 menyebut, “Sesungguhnya rumah (ibadah) pertama yang dibangun untuk manusia, ialah (Baitullah) yang di Bakkah (Mekah) yang diberkahi dan menjadi petunjuk bagi seluruh alam.” Nama Makkah muncul dalam Surah Al-Fath ayat 24 yang menyebut peristiwa “di tengah (kota) Mekkah”.'),
        ('p', 'Mufasir Al-Qurthubi menghimpun beberapa pandangan. Imam Malik bin Anas berpendapat Bakkah adalah tempat Baitullah, sedangkan Makkah adalah seluruh kota. Muhammad bin Syihab az-Zuhri menyebut Bakkah sebagai masjid, dan Makkah sebagai seluruh kawasan haram termasuk rumah-rumah di dalamnya.'),
        ('p', 'Mujahid dan Ad-Dhahhak berpendapat Bakkah adalah Makkah itu sendiri. Menurut mereka, huruf mim dan ba saling menggantikan, seperti dalam kata “lazib” dan “lazim”.'),
        ('p', 'Soal asal kata, sebagian ulama mengaitkan Bakkah dengan <em>bakk</em>, yakni berdesakan, karena orang bersesakan di tempat tawaf. Abdullah bin Az-Zubair menyebut Bakkah dinamai demikian karena “mematahkan leher” para penguasa zalim. Tidak ada tiran yang bermaksud buruk terhadapnya, kata dia, kecuali dibinasakan Allah.'),
        ('p', 'Untuk nama Makkah, Al-Qurthubi mencatat beberapa penjelasan. Ada yang menghubungkannya dengan sedikitnya air di sana. Ada pula yang mengaitkannya dengan kata yang berarti menghisap sumsum dari tulang, sebagai gambaran kepayahan orang yang menuju ke tempat itu, atau dengan kata yang berarti membinasakan orang yang berbuat zalim di dalamnya.'),
        ('p', 'Ibnu Katsir juga mencatat bahwa Bakkah termasuk nama Makkah, di samping Al-Bait Al-Atiq, Al-Balad Al-Amin, dan Ummul Qura. Menurut dia, Bakkah bermakna tempat para tiran dan orang angkuh menangis dan merendahkan diri, atau tempat manusia berkumpul di sekitarnya.'),
        ('p', 'Dengan banyaknya pendapat itu, ulama tidak menetapkan satu asal-usul tunggal. Bagi calon jemaah, dua sebutan tersebut cukup dipahami sebagai nama yang sama-sama dipakai untuk kota suci dan Baitullah.'),
    ])

# ---------------- 20170
D[20170] = dict(
    title='Perbedaan Haji dan Umrah pada Hukum, Waktu, Rukun, dan Kewajiban',
    slug='perbedaan-haji-dan-umrah-hukum-waktu-rukun',
    excerpt='Haji dan umrah sama-sama dikerjakan di Tanah Suci, tetapi berbeda dalam hukum, waktu pelaksanaan, rangkaian ibadah, dan kewajiban yang harus dipenuhi jemaah.',
    items=[
        ('p', 'Haji dan umrah sama-sama dikerjakan di Tanah Suci, tetapi berbeda dalam hukum, waktu pelaksanaan, rangkaian ibadah, dan kewajiban yang harus dipenuhi jemaah.'),
        ('p', 'Haji adalah rukun Islam kelima. Surah Ali Imran ayat 97 menyebut, “Dan (di antara) kewajiban manusia terhadap Allah adalah melaksanakan ibadah haji ke Baitullah, yaitu bagi orang-orang yang mampu mengadakan perjalanan ke sana.”'),
        ('p', 'Hukum umrah tidak sebulat itu. Mufasir Al-Qurthubi mencatat Abdullah bin Umar, Abdullah bin Abbas, Imam Syafi’i, dan Imam Ahmad bin Hanbal menyatakan umrah wajib bagi yang mampu. Imam Malik berpendapat umrah sunah, dan pandangan serupa dinukil dari pengikut Abu Hanifah.'),
        ('bj', 19034),
        ('p', 'Kementerian Haji dan Umrah Arab Saudi menyebut haji dikerjakan pada bulan-bulan haji, yakni Syawal, Zulkaidah, dan sepuluh hari pertama Zulhijah. Umrah tidak punya waktu khusus dan dapat dikerjakan kapan saja sepanjang tahun.'),
        ('p', 'Pada 2027, Kemenhaj menjadwalkan wukuf di Arafah pada 15 Mei 2027. Keputusan Dirjen Pelayanan Haji menetapkan rata-rata masa tinggal jemaah haji Indonesia di Arab Saudi 38 hingga 40 hari.'),
        ('p', 'Haji reguler juga melewati antrean. Wamenhaj Dahnil Anzar Simanjuntak menyebut rata-rata masa tunggu jemaah yang berangkat tahun ini secara faktual sekitar 14 tahun, setelah validasi sekitar 5,7 juta data jemaah.'),
        ('bj', 16491),
        ('p', 'Menurut Kementerian Haji dan Umrah Arab Saudi, pokok umrah terdiri atas ihram, tawaf, dan sa’i, lalu ditutup dengan memotong atau mencukur rambut. Umrah tidak mengenal wukuf di Arafah.'),
        ('p', 'Rangkaian haji lebih panjang. Setelah berihram, jemaah wukuf di Arafah pada 9 Zulhijah, bermalam di Muzdalifah, melontar jumrah dan bermalam di Mina, mengerjakan tawaf ifadah dan sa’i, lalu menutup dengan tawaf wada.'),
        ('p', 'Kementerian menyebut tawaf wada wajib bagi jemaah haji, dan yang meninggalkannya harus menyembelih dam. Pada kedua ibadah, jemaah wajib berihram dari miqat. Bila melewati miqat tanpa ihram, jemaah harus kembali ke miqat, dan bila berihram setelah melewatinya wajib membayar fidyah.'),
        ('p', 'Calon jemaah dapat menanyakan kepada pembimbing urutan ibadah yang akan dijalani dan titik miqat rombongan sebelum berangkat.'),
    ])

# ---------------- 20046
D[20046] = dict(
    title='Berzikir, Beristigfar, dan Berdoa di Muzdalifah: Tuntunan Al-Qur’an dan Teladan Nabi',
    slug='berzikir-beristigfar-dan-berdoa-di-muzdalifah-tuntunan-nabi',
    excerpt='Al-Qur’an memerintahkan jemaah berzikir di Masy’aril Haram dan memohon ampunan seusai Arafah; Nabi SAW berdoa dan bertakbir di Muzdalifah hingga langit terang.',
    items=[
        ('p', 'Al-Qur’an memerintahkan jemaah haji berzikir di Masy’aril Haram setelah bertolak dari Arafah dan memohon ampunan, sebagaimana Nabi Muhammad SAW berdoa dan bertakbir di Muzdalifah.'),
        ('p', 'Surah Al-Baqarah ayat 198 berbunyi, “Maka apabila kamu bertolak dari Arafah, berzikirlah kepada Allah di Masy’arilharam. Dan berzikirlah kepada-Nya sebagaimana Dia telah memberi petunjuk kepadamu.” Ayat berikutnya menyebut, “Kemudian bertolaklah kamu dari tempat orang banyak bertolak (Arafah) dan mohonlah ampunan kepada Allah. Sungguh, Allah Maha Pengampun, Maha Penyayang.”'),
        ('p', 'Kementerian Haji dan Umrah Arab Saudi menyebut jemaah menuju Muzdalifah seusai matahari terbenam, lalu menjamak salat Magrib dan Isya. Di sana jemaah mengumpulkan tujuh kerikil untuk melontar Jumrah Aqabah, sebesar ujung jari, meski kerikil dari tempat lain juga boleh. Nabi SAW bermalam di Muzdalifah hingga Subuh.'),
        ('bj', 21219),
        ('p', 'Hadis Jabir bin Abdullah RA dalam <em>Sahih Muslim</em> menggambarkan malam itu. Rasulullah SAW salat Magrib dan Isya dengan satu azan dan dua iqamah tanpa salat sunah di antaranya, lalu berbaring hingga fajar dan salat Subuh saat cahaya pagi tampak jelas.'),
        ('p', 'Beliau kemudian menunggang Al-Qaswa dan tiba di Masy’aril Haram. Menurut Jabir, Nabi menghadap kiblat, berdoa, bertakbir, bertahlil, dan mengesakan Allah, lalu tetap berdiri hingga langit sangat terang. Beliau bertolak sebelum matahari terbit.'),
        ('p', 'Selain zikir dan istigfar, jemaah dapat membaca doa sapu jagat dalam Surah Al-Baqarah ayat 201: “Ya Tuhan kami, berilah kami kebaikan di dunia dan kebaikan di akhirat, dan lindungilah kami dari azab neraka.”'),
        ('p', 'Di Indonesia, Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo menjelaskan pada 16 Mei 2026 bahwa jemaah yang sehat tetap mabit di Muzdalifah sebelum berangkat ke Mina setelah lewat tengah malam. Jemaah berisiko tinggi, lansia, dan pendampingnya dibawa langsung ke Mina lewat skema murur tanpa turun di Muzdalifah.'),
        ('p', 'Calon jemaah haji 2027 dapat mencatat ayat-ayat dan doa ini untuk dibaca bersama pembimbing ibadah selama berada di Muzdalifah.'),
    ])

ONLY = [int(x) for x in sys.argv[1:]] or list(D)
for i in ONLY:
    d = D[i]
    d['content'] = build(d['items'])
    body = plain(' '.join(v for k, v in d['items'] if k in ('p', 'h')))
    print(i, 'kata', len(body.split()), 'H2', sum(1 for k, v in d['items'] if k == 'h'), 'BJ', sum(1 for k, v in d['items'] if k == 'bj'),
          'excerpt', len(d['excerpt']), 'lead', len(plain(d['items'][0][1]).split()) + 2, 'judul', len(d['title']))
    json.dump({'id': i, 'title': d['title'], 'content': d['content'], 'excerpt': d['excerpt'], **({'slug': d['slug']} if 'slug' in d else {})},
              open(f'rewrite-1211/w3b5-{i}.json', 'w'), ensure_ascii=False)
