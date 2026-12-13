import json, re, sys, os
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


def IMG(pid):
    d = json.load(open(f'rewrite-1211/backup-{pid}.json'))['data']
    c = d['content']
    c = c.get('raw') if isinstance(c, dict) else c
    m = re.search(r'<!-- wp:image.*?<!-- /wp:image -->', c, flags=re.S)
    return m.group(0)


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
        elif kind == 'img':
            out.append(v)
    out.append(CTA)
    return '\n\n'.join(out)


def plain(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()

D = {}

# ---------------- 20041 Kartu Nusuk
D[20041] = dict(
    title='Kemenhaj Minta Jemaah Haji Jaga Kartu Nusuk, Wajib Dibawa Setiap Keluar Hotel',
    slug='kemenhaj-minta-jemaah-haji-jaga-kartu-nusuk',
    excerpt='Kemenhaj meminta jemaah haji menjaga Kartu Nusuk, identitas resmi yang dibagikan sejak embarkasi dan wajib dibawa setiap keluar hotel di Arab Saudi.',
    items=[
        ('p', 'Kementerian Haji dan Umrah (Kemenhaj) meminta jemaah haji menjaga Kartu Nusuk, identitas resmi yang wajib dibawa setiap keluar hotel selama berada di Arab Saudi.'),
        ('p', 'Dirjen Pelayanan Haji dan Umrah Ian Heriyawan menyebut Kartu Nusuk sebagai identitas resmi jemaah haji Indonesia di Arab Saudi. Pada simulasi distribusi dan aktivasi kartu di Solo, Minggu (12/4/2026), ia menekankan kartu harus sudah aktif sebelum jemaah tiba.'),
        ('p', '“Hasil yang kita harapkan adalah tidak ada jemaah yang tertahan atau mengalami kesulitan karena kartu belum aktif. Semua harus sudah siap sejak awal,” kata Dirjen Pelayanan Haji dan Umrah Ian Heriyawan.'),
        ('bj', 17549),
        ('p', 'Kartu dibagikan sejak embarkasi. Sebanyak 391 jemaah kloter pertama Embarkasi Jakarta-Pondok Gede menjadi yang pertama menerimanya di Asrama Haji Pondok Gede, Jakarta Timur, Selasa (21/4/2026), bersama gelang identitas, paspor, dan uang saku (<em>living cost</em>) 750 riyal.'),
        ('p', '“Ini merupakan kali pertama Kartu Nusuk dibagikan kepada jemaah sejak di embarkasi. Dengan demikian, setibanya di Arab Saudi, jemaah sudah siap mengakses berbagai layanan,” ujar Ketua PPIH Embarkasi Jakarta-Pondok Gede Sugito.'),
        ('h', 'Petugas Ingatkan Kartu Tak Boleh Tertinggal'),
        ('p', 'Setelah jemaah tiba, petugas mengingatkan agar kartu tidak lepas dari badan. Kepala Seksi Perlindungan Jemaah Daerah Kerja Madinah Ali Nurohim meminta jemaah menjaga identitas, khususnya kartu Nusuk, agar selalu melekat dan tidak tertinggal di hotel.'),
        ('p', '“Jangan sampai kartu Nusuk hilang atau tertinggal, karena itu penting untuk kelancaran ibadah,” tegas Kepala Seksi Perlindungan Jemaah Daerah Kerja Madinah Ali Nurohim pada Selasa (21/4/2026).'),
        ('p', 'Imbauan serupa datang dari Makkah saat Pemerintah Arab Saudi memperketat aturan bagi pengunjung yang memasuki kota itu. Kepala Seksi Perlindungan Jemaah Daerah Kerja Makkah Tulus Widodo meminta jemaah yang masih di Madinah selalu membawa Kartu Nusuk setelah tiba di Makkah dan hendak beraktivitas di luar hotel. “Wajib bawa Kartu Nusuk,” katanya pada Selasa (28/4/2026).'),
        ('p', 'Pada hari yang sama, Kepala Bidang Media Center Haji PPIH Arab Saudi Ichsan Marsha mengingatkan penipuan bermodus “kartu Nusuk bermasalah”. Pelaku mengirim tautan lewat WhatsApp dan meminta jemaah mengkliknya.'),
        ('p', '“Jangan percaya dan jangan klik link yang mereka kirim,” tegas Kepala Bidang Media Center Haji PPIH Arab Saudi Ichsan Marsha.'),
        ('p', 'Pesan para petugas itu disampaikan pada musim haji 2026. Bagi calon jemaah berikutnya, intinya sama: kartu dijaga agar tidak tertinggal di hotel, dan tautan WhatsApp tentang kartu bermasalah diabaikan.'),
    ])

# ---------------- 19927 Multazam
D[19927] = dict(
    title='Munajat di Multazam Disunahkan bila Memungkinkan, Boleh dari Tempat yang Searah',
    slug='munajat-di-multazam-disunahkan-bila-memungkinkan-boleh-searah',
    excerpt='Kemenhaj menyebut munajat di Multazam sunah bila keadaan memungkinkan; bila tak bisa mendekat, jemaah boleh berdoa dari tempat yang searah dengan Multazam.',
    items=[
        ('p', 'Kementerian Haji dan Umrah (Kemenhaj) menyebut munajat di Multazam, dinding Ka’bah di antara Hajar Aswad dan pintu Ka’bah, hukumnya sunah apabila keadaan memungkinkan.'),
        ('p', 'Tuntunan manasik terbitan Kemenhaj untuk musim haji 2026 menjelaskan, jemaah yang dapat mendekat dianjurkan merapatkan badan di Multazam. Bila tidak memungkinkan, munajat dapat dilakukan dari tempat persis di depan Multazam atau yang searah dengannya.'),
        ('p', 'Menurut Kemenhaj, munajat itu disunahkan setelah tawaf dan boleh dilakukan kapan saja. Setelah tujuh putaran, jemaah bergeser sedikit ke kanan dari sudut Hajar Aswad, lalu menghadap dinding di antara sudut itu dan pintu Ka’bah, tempat yang disebut mustajab untuk berdoa.'),
        ('bj', 22267),
        ('p', 'Kemenhaj mendefinisikan munajat sebagai mencurahkan isi hati dan berserah diri untuk mendekatkan diri kepada Allah. Isi doanya tidak dibatasi: Kemenhaj menyatakan jemaah boleh berdoa sesuai keinginan, baik dengan doa yang dituntunkan Rasulullah SAW maupun dengan bahasa sendiri.'),
        ('p', 'Salah satu doa yang dicantumkan Kemenhaj adalah doa Nabi Muhammad SAW riwayat Ahmad: “Ya Allah, perbaikilah kesudahan segenap urusan kami dan jauhkanlah kami dari kehinaan dunia dan siksa di akhirat.”'),
        ('img', IMG(19927)),
        ('p', 'Dalil yang sering dirujuk adalah riwayat Abu Dawud dari Amr bin Syuaib, dari ayahnya, yang bertawaf bersama Abdullah bin Amr. Abdullah berdiri di antara sudut Hajar Aswad dan pintu Ka’bah, menempelkan dada, wajah, kedua lengan, dan telapak tangannya pada dinding, lalu berkata bahwa begitulah ia melihat Rasulullah SAW melakukannya.'),
        ('p', 'Sejumlah ahli hadis, di antaranya Nashiruddin Al-Albani dan Syuaib Al-Arnauth, menilai sanad riwayat itu lemah.'),
        ('p', 'Soal Hajar Aswad, yang membatasi salah satu sisi Multazam, Kementerian Haji dan Umrah Arab Saudi menyatakan aplikasi Nusuk tidak menyediakan pemesanan jadwal untuk mencium batu itu. Peluang menciumnya mengikuti aturan Presidensi Urusan Dua Masjid Suci.'),
        ('p', 'Dengan ketentuan tersebut, jemaah yang tidak dapat mendekat ke dinding Ka’bah tetap dapat bermunajat dari tempat yang searah dengan Multazam.'),
    ])

# ---------------- 19922 Umrah Ramadan 1448
D[19922] = dict(
    title='Umrah Ramadan 1448 H: Jemaah Diminta Patuhi Jadwal Nusuk dan Tak Mengulang Umrah',
    slug='umrah-ramadan-1448-patuhi-jadwal-nusuk-tanpa-mengulang',
    excerpt='Kementerian Haji Saudi meminta jemaah umrah Ramadan berumrah sesuai jadwal pemesanan Nusuk, menghindari waktu padat, dan tidak mengulang umrah.',
    items=[
        ('p', 'Kementerian Haji dan Umrah Arab Saudi meminta jemaah yang berumrah pada Ramadan menjalankannya sesuai jadwal pemesanan di aplikasi resmi, menghindari waktu padat, dan tidak mengulang umrah.'),
        ('p', 'Kementerian menjelaskan umrah pada Ramadan memiliki keutamaan khusus. Dalam riwayat Al-Bukhari dari Ibnu Abbas, Rasulullah SAW menyarankan seorang perempuan Ansar berumrah ketika Ramadan tiba, karena umrah di bulan itu setara dengan haji.'),
        ('p', 'Keutamaan tersebut, menurut kementerian, berlaku sepanjang siang dan malam Ramadan, sejak awal bulan hingga malam Idulfitri.'),
        ('bj', 19662),
        ('p', 'Jemaah diminta berumrah pada jam yang telah dipesan lewat aplikasi Nusuk dan menghindari waktu padat. Kementerian juga mengingatkan jemaah agar menunaikan salat tarawih dan tahajud bersama jemaah lain.'),
        ('p', 'Kementerian menilai umrah berulang dimakruhkan, terutama pada Ramadan, karena tidak terbukti dilakukan Nabi Muhammad SAW. Mengulang umrah juga disebut menyalahi jalan para salaf serta melanggar aturan umrah dan sistem pemesanan lewat aplikasi Nusuk.'),
        ('p', 'Untuk musim umrah 1448 H, kementerian menetapkan 1 Syawal 1448 H atau 9 Maret 2027 sebagai batas akhir penerbitan visa umrah. Jemaah dari luar negeri harus masuk ke Arab Saudi paling lambat 15 Syawal 1448 H (23 Maret 2027) dan meninggalkannya paling lambat 30 Syawal 1448 H (7 April 2027).'),
        ('bj', 19720),
        ('p', 'Pada Ramadan 1447 H, Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo menyampaikan surat Menteri Haji dan Umrah Arab Saudi kepada penyelenggara umrah Indonesia, Jumat (27/2/2026). Paket umrah wajib mencantumkan katering, jemaah tidak boleh berangkat tanpa paket riil yang telah disetujui, dan bukti pemesanan hotel resmi harus tersedia.'),
        ('p', '“Kami meminta seluruh penyelenggara perjalanan umrah segera menyesuaikan paket layanannya. Jangan sampai ada jemaah berangkat tanpa kepastian hotel, konsumsi, dan layanan dasar lainnya,” kata Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo.'),
        ('p', 'Calon jemaah yang menargetkan Ramadan 1448 H perlu memastikan jadwal pemesanan dan paket yang dibeli telah memenuhi ketentuan tersebut sebelum berangkat.'),
    ])

# ---------------- 19844 Lontar jumrah
D[19844] = dict(
    title='Tata Cara Lontar Jumrah: Aqabah di Hari Nahar, Tiga Jumrah Berurutan di Hari Tasyrik',
    slug='tata-cara-lontar-jumrah-aqabah-hari-nahar-tasyrik',
    excerpt='Kemenhaj menjelaskan jemaah melontar jumrah Aqabah pada hari Nahar, lalu tiga jumrah berurutan pada hari Tasyrik, tujuh kerikil di setiap jumrah.',
    items=[
        ('p', 'Kementerian Haji dan Umrah (Kemenhaj) menjelaskan jemaah haji melontar jumrah Aqabah pada hari Nahar, lalu tiga jumrah berurutan pada hari Tasyrik 11–13 Zulhijah.'),
        ('p', 'Tuntunan manasik Kemenhaj menyebut hukum melontar jumrah wajib, dan jemaah yang tidak melaksanakannya dikenai dam atau fidyah. Kerikil harus mengenai <em>marma</em>, yakni tempat lontaran, dan masuk ke lubangnya. Setiap jumrah dilempar dengan tujuh kerikil, satu per satu.'),
        ('p', 'Urutannya dimulai dari jumrah Sughra atau Ula, disusul Wustha, lalu Kubra atau Aqabah. Pada 10 Zulhijah, jemaah melontar jumrah Aqabah, sedangkan pada hari Tasyrik jemaah melontar ketiganya.'),
        ('p', 'Jabir bin Abdullah, dalam riwayat Muslim, menyebut Rasulullah SAW melontar jumrah pada hari Nahar saat duha, dan pada hari-hari berikutnya setelah matahari tergelincir. Dalam hadis panjang yang sama dari Jabir, Nabi melempar tujuh kerikil kecil di jumrah Aqabah sambil bertakbir pada setiap lemparan.'),
        ('img', IMG(19844)),
        ('h', 'Waktu Lontar Mengikuti Jadwal Pemerintah Saudi'),
        ('p', 'Kemenhaj menjelaskan, lontar jumrah Aqabah pada 10 Zulhijah dimulai sejak lewat tengah malam dan lebih afdal setelah matahari terbit. Karena jemaah padat, lontar dianjurkan mulai siang hari. Pada hari Tasyrik, menurut jumhur ulama, waktunya dimulai setelah matahari tergelincir.'),
        ('p', 'Ar-Rafi’i dan Al-Isnawi dari mazhab Syafi’i membolehkan lontar sebelum matahari tergelincir, yakni sejak terbit fajar. Pendapat itu dapat diamalkan, meski sebagian ulama menilainya lemah.'),
        ('p', 'Pemerintah Arab Saudi juga mengatur jadwal lontar setiap negara, dan jemaah harus mengikutinya serta menghindari waktu larangan. Pada 12 Zulhijah 1447 H atau Jumat (29/5/2026), jemaah Indonesia melontar dalam dua sesi, pukul 05.00–10.30 dan 18.00–24.00 waktu Arab Saudi (WAS).'),
        ('p', 'Juru Bicara Kemenhaj Maria Assegaff meminta jemaah tidak melontar pada waktu larangan, yang berlangsung hingga pukul 14.00 WAS, dan tetap berada di tenda pada rentang itu.'),
        ('p', '“Jemaah diminta tidak terburu-buru, tidak berangkat sendiri, dan selalu bergerak bersama rombongan serta mengikuti arahan petugas,” kata Juru Bicara Kemenhaj Maria Assegaff.'),
        ('p', 'Jemaah yang mengambil nafar awal menuntaskan lontar sesuai jadwal lalu kembali ke tenda di Mina. Pada 12 Zulhijah 1447 H, Kemenhaj memberangkatkan mereka secara bertahap ke Makkah dengan bus pukul 10.00–17.00 WAS. Dalam Surah Al-Baqarah ayat 203, Allah SWT berfirman bahwa siapa yang mempercepat kepergian dalam dua hari tidak berdosa, dan siapa yang menangguhkannya pun tidak berdosa, bagi orang yang bertakwa.'),
        ('p', 'Kemenhaj menyiagakan 1.356 petugas Satgas Mina di titik pantau dan jalur menuju Jamarat, 19 mobil golf untuk jemaah yang kelelahan, lansia, atau terpisah dari rombongan, serta Mobile Crisis Rescue di kawasan Jamarat.'),
        ('p', 'Jemaah yang memiliki uzur syar’i, seperti lansia atau sakit, boleh mewakilkan lontaran. Menurut tuntunan Kemenhaj, wakil melontar lebih dulu untuk dirinya sendiri sebanyak tujuh kali di setiap jumrah, kemudian untuk orang yang diwakili.'),
    ])

# ---------------- 19840 Doa melihat Ka'bah
D[19840] = dict(
    title='Doa Pertama Melihat Ka’bah: Kemenhaj Cantumkan Doa Nabi SAW dan Umar bin Khattab',
    slug='doa-pertama-melihat-kabah-doa-nabi-dan-umar',
    excerpt='Kemenhaj mencantumkan dua doa saat jemaah pertama melihat Ka’bah: doa Nabi Muhammad SAW sambil mengangkat tangan dan doa Umar bin Khattab RA.',
    items=[
        ('p', 'Kementerian Haji dan Umrah (Kemenhaj) mencantumkan dua doa untuk dibaca saat jemaah pertama kali melihat Ka’bah, yakni doa Nabi Muhammad SAW dan doa Umar bin Khattab RA.'),
        ('p', 'Kedua doa itu termuat dalam Kumpulan Doa dan Zikir Haji dan Umrah, bagian dari Buku Paket Bimbingan Manasik Haji dan Umrah 1447 H/2026 M yang dirilis Kemenhaj pada Februari 2026. Menteri Haji dan Umrah Mochamad Irfan Yusuf menyebut materi manasik dalam buku paket itu disajikan dengan pendekatan yang memudahkan jemaah.'),
        ('p', '“Materi manasik disajikan secara komprehensif, kontekstual, orisinal, mudah dipahami, dan aplikatif,” ujar Menteri Haji dan Umrah Mochamad Irfan Yusuf.'),
        ('bj', 17654),
        ('p', 'Doa pertama dibaca sambil mengangkat kedua tangan. Lafalnya, <em>“Allāhumma zid hādzal-bayta tasyrīfan wa ta‘zhīman wa takrīman wa mahābah, wa zid man syarrafahū wa ‘azhzhamahū wa karramahū mimman hajjahū awi‘tamarahū tasyrīfan wa ta‘zhīman wa takrīman wa birrā.”</em>'),
        ('p', 'Artinya, “Ya Allah, tambahkanlah kemuliaan, keagungan, kehormatan, dan wibawa pada Bait (Ka’bah) ini. Tambahkan pula pada orang-orang yang memuliakan, mengagungkan, dan menghormatinya di antara mereka yang berhaji atau berumrah, kemuliaan, keagungan, kehormatan, dan kebaikan.” Kemenhaj mencatat doa ini diriwayatkan Al-Azraqi secara mursal, yakni disampaikan tabiin langsung dari Nabi tanpa menyebut sahabat.'),
        ('p', 'Doa kedua berasal dari Umar bin Khattab RA ketika melihat Baitullah. Lafalnya, <em>“Allāhumma antas-salām wa minkas-salām, fa ḥayyinā rabbanā bis-salām.”</em> Artinya, “Ya Allah, Engkau sumber keselamatan dan dari-Mulah datangnya keselamatan. Hidupkanlah kami, wahai Tuhan kami, dengan keselamatan.” Kemenhaj mencatat riwayat ini sahih, juga lewat Al-Azraqi.'),
        ('p', 'Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo menyebut buku paket itu bagian dari komitmen pemerintah meningkatkan mutu pelayanan haji.'),
        ('p', '“Dengan bimbingan yang tepat dan metode yang baik, insya Allah para jemaah akan lebih siap mental dan spiritual dalam menunaikan ibadah haji dengan penuh kesungguhan,” kata Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo.'),
        ('p', 'Kemenhaj menyediakan buku itu secara gratis untuk diunduh. Calon jemaah dapat mencatat kedua doa sebelum berangkat dan membacanya begitu Ka’bah terlihat.'),
    ])

# ---------------- 19727 Kain ihram
D[19727] = dict(
    title='Cara Memakai Kain Ihram Laki-Laki: Disarungkan, Diselendangkan, Idhtiba’ Saat Tawaf',
    slug='cara-memakai-kain-ihram-laki-laki-idhtiba',
    excerpt='Kemenhaj menjelaskan jemaah laki-laki berihram dengan dua helai kain, satu disarungkan dan satu diselendangkan, lalu menyingkap bahu kanan saat tawaf.',
    items=[
        ('p', 'Kementerian Haji dan Umrah (Kemenhaj) menjelaskan jemaah laki-laki berihram dengan dua helai kain, satu disarungkan dan satu diselendangkan, lalu menyingkap bahu kanan saat tawaf.'),
        ('p', 'Tuntunan manasik Kemenhaj menyebut kain pertama disarungkan, sedangkan kain kedua diselendangkan di kedua bahu dengan menutup aurat. Pakaian ihram, menurut tuntunan itu, melambangkan pembebasan diri dari ikatan kedudukan, pangkat, dan harta.'),
        ('p', 'Saat tawaf, jemaah laki-laki disunahkan memakai kain dengan cara <em>idhtiba’</em>. Bagian tengah selendang diletakkan di bawah ketiak kanan, lalu kedua ujungnya disampirkan di atas bahu kiri sehingga bahu kanan terbuka dan bahu kiri tertutup.'),
        ('bj', 20626),
        ('p', 'Cara itu bersumber dari hadis. Ya’la bin Umayyah meriwayatkan dalam Sunan Abu Dawud bahwa Rasulullah SAW bertawaf dengan selendang Yaman berwarna hijau di bawah ketiak kanan dan ujungnya di bahu kiri. Al-Albani dan Syuaib Al-Arnauth menilai riwayat Ya’la itu hasan. Ibnu Abbas menyebut Nabi beridhtiba’, mengusap Hajar Aswad, bertakbir, lalu berjalan cepat pada tiga putaran pertama.'),
        ('p', 'Berjalan cepat atau <em>raml</em> dilakukan tanpa berlari dan tanpa melompat pada putaran pertama sampai ketiga, kemudian berjalan biasa pada putaran berikutnya. Kemenhaj menyebut <em>raml</em> dan <em>idhtiba’</em> sunah bagi laki-laki.'),
        ('img', IMG(19727)),
        ('h', 'Ikat Pinggang Boleh, Pakaian Berjahit Dilarang'),
        ('p', 'Kemenhaj melarang jemaah laki-laki memakai pakaian bertangkup, yakni pakaian yang ujung kainnya disatukan permanen seperti celana atau baju, baik dijahit, diikat, maupun direkatkan. Kaus kaki atau sepatu yang menutupi mata kaki dan tumit juga dilarang, begitu pula penutup kepala yang melekat seperti topi, peci, dan sorban.'),
        ('p', 'Dalam keadaan ihram, jemaah diperbolehkan memakai kacamata, jam tangan, cincin, dan ikat pinggang. Jemaah juga boleh mencuci dan mengganti kain ihram.'),
        ('p', 'Di lapangan, Kepala Pembimbing Ibadah Daerah Kerja Bandara Anis Diyah Puspita menyebut petugas masih menemukan jemaah laki-laki yang belum sempurna berihram saat tiba di Bandara King Abdul Aziz Jeddah, Sabtu (16/5/2026).'),
        ('p', '“Dari embarkasi tertentu masih banyak kita temui jemaah laki-laki yang belum sempurna mengenakan baju ihram, misalnya nampak pusar, kain ihram bawah belum tepat sehingga aurat terbuka saat berjalan, masih memakai kaus kaki dan sepatu,” kata Kepala Pembimbing Ibadah Daerah Kerja Bandara Anis Diyah Puspita.'),
        ('p', 'Bagi jemaah perempuan, ketentuannya berbeda: pakaian menutup seluruh tubuh kecuali wajah dan kedua telapak tangan.'),
    ])

ONLY = [int(x) for x in sys.argv[1:]] or list(D)
for i in ONLY:
    d = D[i]
    d['content'] = build(d['items'])
    body = plain(' '.join(v for k, v in d['items'] if k in ('p', 'h')))
    print(i, 'kata', len(body.split()), 'H2', sum(1 for k, v in d['items'] if k == 'h'), 'BJ', sum(1 for k, v in d['items'] if k == 'bj'),
          'excerpt', len(d['excerpt']), 'lead', len(plain(d['items'][0][1]).split()) + 2, 'judul', len(d['title']), 'slugw', len(d['slug'].split('-')))
    json.dump({'id': i, 'title': d['title'], 'content': d['content'], 'excerpt': d['excerpt'], 'slug': d['slug']},
              open(f'rewrite-1211/w3b6-{i}.json', 'w'), ensure_ascii=False)
