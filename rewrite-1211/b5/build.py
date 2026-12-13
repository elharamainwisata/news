import json, re, sys, html

BASE = '/home/khaeruddien/elharamain-news/rewrite-1211'
CTA_RE = re.compile(r'<!-- wp:paragraph -->\s*<p><em>Ingin berangkat umrah.*?<!-- /wp:paragraph -->', re.S)

def cta(id_):
    d = json.load(open(f'{BASE}/backup-{id_}.json'))['data']
    raw = d['content'] if isinstance(d['content'],str) else d['content']['raw']
    m = CTA_RE.search(raw)
    assert m, id_
    return m.group(0)

def block(p):
    return f'<!-- wp:paragraph -->\n<p>{p}</p>\n<!-- /wp:paragraph -->'

A = {}

# ---------- 22261 ----------
A[22261] = dict(
title='Kemenhaj: 1.499 dari 3.634 PPIU Punya Catatan Pemeriksaan, Pemblokiran Disiapkan',
excerpt='Hasil verifikasi Kemenhaj: 1.499 dari 3.634 PPIU punya catatan pemeriksaan. PPIU bermasalah diblokir, dan calon jemaah diminta memastikan izin travel.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Kementerian Haji dan Umrah mencatat 1.499 dari 3.634 penyelenggara perjalanan ibadah umrah (PPIU) memiliki catatan pemeriksaan, sedangkan 2.135 PPIU lainnya tidak.',
'Menteri Haji dan Umrah Mochamad Irfan Yusuf, yang akrab disapa Gus Irfan, menyampaikan hasil verifikasi itu dalam <a href="https://haji.go.id/berita/menhaj-1499-ppiu-memiliki-catatan-verifikasi-pengawasan-diperketat-untuk-lindungi-jemaah-umrah-1795961002579">siaran pers</a> di Asrama Haji Kelas I Jakarta, Minggu (29/11/2026). PPIU bercatatan setara 41,25 persen dari total, sedangkan yang bersih 58,75 persen. Tim lintas direktorat memeriksa 18 variabel, antara lain akreditasi, masa berlaku bank garansi, status pemblokiran, aktivitas operasional, pengaduan masyarakat, dan proses hukum.',
'Sebanyak 149 PPIU sebelumnya diblokir Kementerian Agama dan 9 PPIU diblokir Kemenhaj. Tim mendapati 131 PPIU tanpa aktivitas, 257 PPIU tidak aktif dalam dua tahun terakhir, dan 269 PPIU hanya menjual SISKOPATUH. Ada pula 39 PPIU dengan catatan penelantaran jemaah dan 115 PPIU yang menjual paket di bawah harga referensi.',
'Pengaduan masyarakat tercatat 82 laporan pada periode Kementerian Agama dan 110 laporan pada periode Kemenhaj. Sebagian PPIU juga sedang ditangani aparat penegak hukum. Gus Irfan menegaskan, catatan itu tidak serta-merta berarti seluruh perusahaan terbukti melanggar, dan setiap temuan akan ditindaklanjuti sesuai kategorinya.',
'PPIU yang bermasalah pada akreditasi, bank garansi kedaluwarsa, status blokir, dan ketidakaktifan sesuai kriteria akan diblokir. Bagi PPIU yang tidak beraktivitas sejak izin terbit pada 2023–2025, pemerintah memberi waktu akreditasi hingga 31 Desember 2026 berdasarkan Surat Edaran Nomor 26 Tahun 2026. Bila terlewat, sistem memblokir secara otomatis.',
'Wakil Menteri Haji dan Umrah (Wamenhaj) Dahnil Anzar Simanjuntak menambahkan langkah penindakan pada Selasa (1/12/2026). “Ada yang kita beri peringatan, ada yang kita bekukan izinnya, hingga penutupan,” ujar Wamenhaj Dahnil Anzar Simanjuntak di Asrama Haji Kelas I Jakarta. Kemenhaj belum menerbitkan izin PPIU baru sejak kementerian terbentuk dan telah membentuk Satgas Haji dan Umrah Ilegal bersama Polri, Kejaksaan, serta Direktorat Jenderal Imigrasi.',
'Selama masa transisi menuju rekening penampungan dana jemaah (<em>escrow account</em>), Kemenhaj menaikkan bank garansi PPIU dari Rp100 juta menjadi Rp1 miliar. Kementerian juga menyusun pedoman harga referensi agar masyarakat waspada terhadap paket umrah yang jauh di bawah harga wajar.',
'Gus Irfan meminta calon jemaah memastikan legalitas PPIU dan kejelasan paket, fasilitas, serta layanan sebelum mendaftar. “Jangan mudah tergiur harga murah atau janji keberangkatan cepat. Pastikan penyelenggaranya berizin dan layanannya jelas,” katanya.',
])

# ---------- 22263 ----------
A[22263] = dict(
title='Perlengkapan Umrah Perempuan: dari Pakaian Ihram dan Obat hingga Kartu Identitas',
excerpt='Pedoman Kementerian Haji dan Umrah Arab Saudi untuk jemaah perempuan: aturan pakaian ihram, obat dan laporan dokter, perlindungan kulit, serta kartu identitas.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Kementerian Haji dan Umrah Arab Saudi memberi <a href="https://haj.gov.sa/en/Umrah/Umrah-Pillars">pedoman</a> bagi jemaah perempuan tentang pakaian ihram, kesehatan, dan barang bawaan yang perlu disiapkan sebelum umrah.',
'Pakaian ihram perempuan boleh berwarna dan bermodel apa saja, asalkan longgar, menutup tubuh, tidak menghambat gerak, dan tanpa hiasan mencolok. Dua hal yang dilarang selama berihram adalah menutup wajah dengan cadar dan memakai sarung tangan. Larangan itu bersumber dari sabda Nabi Muhammad SAW yang diriwayatkan Bukhari dari Abdullah bin Umar. Wajah boleh ditutup bila ada laki-laki bukan mahram.',
'Kacamata, cincin, jam tangan, serta plester dan perban untuk luka tetap boleh dipakai dalam keadaan ihram. Jemaah tidak perlu meninggalkan barang-barang itu di rumah.',
'Untuk kesehatan, kementerian itu menyarankan jemaah memeriksakan diri ke dokter sebelum berangkat dan membawa obat dalam jumlah cukup, terutama pengidap penyakit jantung, tekanan darah tinggi, ginjal, asma, alergi, atau diabetes. Jemaah juga dianjurkan membawa laporan rinci yang memuat penyakit, nama obat, dan dosisnya. Penderita diabetes membawa alat pengukur gula darah.',
'Tas yang dibawa ke kabin sebaiknya berisi handuk, sabun, pasta dan sikat gigi, payung, pakaian katun yang longgar, serta krim pelembap dan salep. Salep berguna mencegah lecet di lipatan kulit seperti paha, ketiak, dan bawah payudara, yang kerap muncul pada jemaah umrah. Kementerian menyarankan salep dioleskan sebelum berjalan.',
'Perlindungan dari matahari juga masuk daftar, sebab sengatan panas sering terjadi saat tawaf di siang hari dan di area Mas’a. Kementerian menyarankan payung, kacamata hitam, serta pakaian longgar berwarna terang.',
'Jemaah dianjurkan membawa Kartu Nusuk atau Kartu Identitas Umrah setiap saat, terutama lansia dan anak-anak, agar mudah dipandu bila tersesat. Mintalah juga kartu dari hotel yang memuat nama, alamat, dan nomor kontaknya.',
'Masjidil Haram melarang jemaah membawa tas besar dan koper, benda tajam, serta cairan mudah terbakar. Makanan dan minuman dibatasi pada kopi, kurma, dan air.',
'Pemotongan rambut dilakukan perempuan setelah tawaf dan sa’i. Rambut dikumpulkan lalu ujungnya dipotong sekitar 1–2 sentimeter, tanpa dicukur, di tempat pangkas berlisensi di sekitar Masjidil Haram, bukan di area Mas’a.',
'Untuk kepulangan, General Manager Kantor Cabang Utama Bandara Internasional Soekarno-Hatta Heru Karyadi menyampaikan pada Jumat (20/11/2026) bahwa pengelola bandara membedakan label bagasi: label kuning untuk rombongan yang diarahkan ke Terminal 2F, sedangkan label merah untuk jemaah mandiri ke Terminal 3. Ia meminta label tetap terpasang hingga jemaah tiba di Indonesia.',
'Jemaah perempuan dapat memilah sejak di rumah mana yang masuk koper dan mana yang dibawa dalam tas kecil ke Masjidil Haram, yakni kartu identitas dan obat pribadi.',
])

# ---------- 22269 ----------
A[22269] = dict(
title='Umrah Pertama Kali: Lima Persiapan, dari Travel Berizin hingga Izin Umrah di Nusuk',
excerpt='Calon jemaah umrah pemula perlu memeriksa izin travel, mengurus izin di Nusuk, menjaga kesehatan, membawa kartu identitas, dan memahami ihram di pesawat.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Calon jemaah umrah pertama kali perlu menyiapkan travel berizin, izin di aplikasi Nusuk, kesehatan, kartu identitas, dan bekal manasik, menurut Kemenhaj serta Kementerian Haji dan Umrah Arab Saudi.',
'Pertama, pastikan travel berizin dan layanannya jelas. Dari 3.634 penyelenggara perjalanan ibadah umrah (PPIU) yang diverifikasi Kemenhaj, 1.499 memiliki catatan pemeriksaan. Menteri Haji dan Umrah Mochamad Irfan Yusuf, yang akrab disapa Gus Irfan, meminta PPIU memastikan tiket berangkat dan pulang, akomodasi yang terkonfirmasi, konsumsi yang terkelola, serta kegiatan fikih umrah yang sesuai syariat.',
'Jemaah yang menemui kendala dari PPIU diminta melapor kepada petugas Kementerian Haji dan Umrah di bandara keberangkatan. Imbauan itu disampaikan Direktur Pengawasan Haji Khusus dan Umrah Ahmad Abdullah saat inspeksi di Bandara Soekarno-Hatta, Senin (9/11/2026).',
'Kedua, siapkan izin umrah di aplikasi Nusuk. Kementerian Haji dan Umrah Arab Saudi menyebut izin umrah dapat diterbitkan lewat aplikasi tersebut. Hanya satu izin yang boleh aktif pada satu waktu, dan waktunya tidak bisa diubah. Jemaah yang ingin mengganti jadwal harus membatalkan izin sebelum waktunya dimulai, lalu menerbitkan izin baru.',
'Masuk Masjidil Haram untuk umrah terikat pada waktu izin, sedangkan untuk salat boleh kapan saja. Jemaah yang terlambat harus menunggu izin pertama berakhir sebelum menerbitkan izin berikutnya.',
'Ketiga, jaga kesehatan. Kementerian Haji dan Umrah Arab Saudi menyarankan pemeriksaan ke dokter sebelum berangkat, obat dalam jumlah cukup bagi yang menjalani pengobatan rutin, dan laporan rinci berisi penyakit, obat, serta dosisnya. Di perjalanan panjang, jemaah dianjurkan berdiri atau berjalan sebentar setiap satu hingga dua jam agar kaki tidak bengkak.',
'Keempat, bawa tanda pengenal. Jemaah dianjurkan membawa Kartu Nusuk atau Kartu Identitas Umrah setiap saat, terutama lansia dan anak, ditambah kartu hotel yang memuat nama, alamat, dan kontak. Bila paspor hilang, jemaah menghubungi travel terlebih dahulu. Jika tidak ada tanggapan, Pusat Layanan Enaya Kementerian Haji dan Umrah Arab Saudi dapat dihubungi di 920002814.',
'Kelima, pahami bekal manasik. Jemaah yang naik pesawat boleh berihram di pesawat ketika mendekati miqat. Pada penerbangan Saudia, pengumuman miqat biasanya disampaikan jauh sebelum tiba, dan jemaah boleh berniat ihram sekitar 30 menit lebih awal sebagai langkah berjaga-jaga. Pakaian ihram sebaiknya sudah dikenakan sebelum miqat agar toilet pesawat tidak penuh. Talbiyah dibaca sejak berihram hingga jemaah melihat Ka’bah atau memulai tawaf.',
'Gus Irfan juga meminta jemaah bersikap bijak, karena akan bertemu muslim dari berbagai negara dengan budaya dan cara beribadah berbeda. Imbauan itu disampaikan di Terminal 2F Bandara Soekarno-Hatta, Jumat (6/11/2026).',
])

# ---------- 22271 ----------
A[22271] = dict(
title='Sa’i Dimulai dari Shafa dan Berakhir di Marwah dalam Tujuh Kali Perjalanan',
excerpt='Sa’i berawal dari Bukit Shafa, berakhir di Marwah, dan ditempuh tujuh kali perjalanan. Dalilnya dari QS Al-Baqarah 158 serta hadis Bukhari dan Muslim.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Sa’i dalam haji dan umrah dimulai dari Bukit Shafa, berakhir di Bukit Marwah, dan ditempuh tujuh kali perjalanan, sebagaimana dicontohkan Nabi Muhammad SAW.',
'Dasarnya adalah firman Allah dalam Surat Al-Baqarah ayat 158: “Sesungguhnya Shafa dan Marwah adalah sebagian dari syiar Allah. Maka barang siapa beribadah haji ke Baitullah atau berumrah, tidak ada dosa baginya mengerjakan sa’i antara keduanya.”',
'Urwah pernah bertanya kepada Aisyah RA tentang ungkapan “tidak ada dosa” dalam ayat itu. Menurut riwayat Bukhari, Aisyah menjelaskan bahwa ayat tersebut turun berkenaan dengan kaum Anshar, yang pada masa jahiliah berihram untuk berhala Manat dan merasa berdosa bila bersa’i. Aisyah menegaskan Rasulullah SAW telah menetapkan sa’i, sehingga tidak seorang pun boleh meninggalkannya.',
'Tata caranya dicontohkan dalam hadis Jabir bin Abdullah RA yang diriwayatkan Muslim. Seusai tawaf dan salat dua rakaat di belakang Maqam Ibrahim, Nabi SAW mencium Hajar Aswad, lalu keluar menuju Shafa. Mendekati bukit itu beliau membaca ayat 158 dan bersabda bahwa beliau memulai dengan apa yang dimulai Allah.',
'Di Shafa, Nabi SAW naik hingga melihat Ka’bah, menghadap kiblat, bertauhid dan bertakbir. Beliau mengucapkan: “Tiada tuhan selain Allah semata, tiada sekutu bagi-Nya. Milik-Nya kerajaan dan segala puji, dan Dia Mahakuasa atas segala sesuatu. Tiada tuhan selain Allah semata, yang menepati janji-Nya, menolong hamba-Nya, dan mengalahkan golongan-golongan musuh sendirian.” Beliau berdoa di sela bacaan itu dan mengulanginya tiga kali.',
'Beliau lalu turun dan berjalan ke Marwah. Ketika kakinya tiba di dasar lembah, beliau berlari, dan saat mulai mendaki beliau berjalan hingga sampai di Marwah. Di sana beliau melakukan hal yang sama seperti di Shafa.',
'Asal-usul perjalanan ini dikisahkan dalam hadis Ibnu Abbas RA riwayat Bukhari. Hajar, ibu Nabi Ismail AS, kehabisan air di lembah Makkah yang sepi, sementara putranya kehausan. Ia naik ke Shafa mencari seseorang, lalu bergegas melintasi lembah ke Marwah, dan mengulanginya tujuh kali. Setelah putaran terakhir di Marwah, ia mendengar suara, lalu melihat malaikat di tempat Zamzam menggali tanah hingga air memancar. Nabi SAW bersabda, itulah asal sa’i manusia di antara keduanya.',
'Kementerian Haji dan Umrah Arab Saudi menerangkan, sa’i <a href="https://haj.gov.sa/en/Umrah/Umrah-Pillars">dimulai dari Shafa</a> pada bebatuan yang terlihat di lantai dasar dan berakhir di Marwah. Jemaah disunnahkan mengangkat tangan menghadap kiblat, berdoa, dan bertakbir setiap tiba di Shafa atau Marwah pada awal putaran. Laki-laki yang mampu dianjurkan berlari kecil di antara dua lampu hijau, sedangkan perempuan tidak.',
'Jemaah tidak boleh berhenti di tempat yang menghalangi lalu lintas untuk salat. Bila iqamah berkumandang, jemaah ikut salat berjamaah lalu melanjutkan sa’i dari tempat berhenti. Yang tidak sanggup berjalan atau kelelahan boleh bersa’i dengan kursi roda sambil berzikir.',
'Seusai tawaf, papan penunjuk di Masjidil Haram mengarahkan jemaah ke Mas’a dan Shafa. Kementerian Haji dan Umrah Arab Saudi menyarankan memakai Mas’a di lantai atas agar tidak berdesakan di lantai dasar.',
])

def wc(s):
    t=html.unescape(re.sub(r'<[^>]+>',' ',s))
    return len(t.split())

if __name__=='__main__':
    for id_,a in A.items():
        content='\n\n'.join(block(p) for p in a['paras'])+'\n\n'+cta(id_)
        a['content']=content
        body=' '.join(a['paras'])
        lead=html.unescape(re.sub(r'<[^>]+>','',a['paras'][0])).replace('ELHARAMAIN NEWS – ','')
        print(id_, 'kata badan:',wc(body),'| lead kata:',len(lead.split()),'| excerpt:',len(a['excerpt']),'| judul:',a['title'])
        json.dump(dict(id=id_,title=a['title'],content=content,excerpt=a['excerpt']),open(f'{BASE}/b5/new-{id_}.json','w'),ensure_ascii=False)
