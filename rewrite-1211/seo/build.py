import json, re, sys, html

pool = {x['id']: x for x in json.load(open('/home/khaeruddien/elharamain-news/rewrite-1211/pool.json'))}

def P(t):
    return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'

def H2(t):
    return f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'

def LST(items, ordered=False):
    tag = 'ol' if ordered else 'ul'
    attr = ' {"ordered":true}' if ordered else ''
    lis = '\n'.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)
    return f'<!-- wp:list{attr} -->\n<{tag} class="wp-block-list">{lis}</{tag}>\n<!-- /wp:list -->'

def BJ(pid):
    x = pool[pid]
    return ('<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n'
            f'<p><strong>Baca Juga :</strong> <a href="{x["link"]}">{x["title"]}</a></p>\n'
            '<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->')

CTA = ('<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? '
       'Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui '
       '<a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat '
       '<a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->')

K = lambda u, t: f'<a href="{u}">{t}</a>'
KEMENHAJ = K('https://haji.go.id/', 'Kementerian Haji dan Umrah RI (Kemenhaj)')
SAUDI = K('https://haj.gov.sa/', 'Kementerian Haji dan Umrah Arab Saudi')
NUSUK = K('https://nusuk.sa/', 'Nusuk')
SFDA = K('https://www.sfda.gov.sa/', 'Otoritas Makanan dan Obat Arab Saudi (SFDA)')

# ===================== ARTIKEL 1 =====================
a1 = []
a1.append(P('<strong>ELHARAMAIN NEWS</strong> – Persiapan umrah pertama kali mencakup enam hal: dokumen, kesehatan dan vaksin, kebugaran fisik, bekal ibadah, biaya, serta barang bawaan. Mulailah dari yang paling lama diurus, yaitu paspor dan vaksin.'))
a1.append(P('Ketentuan visa, vaksin, dan layanan bisa berubah. Angka dan syarat di bawah berlaku per Desember 2026, jadi cocokkan lagi dengan penyelenggara perjalanan Anda menjelang berangkat.'))
a1.append(P('Urutan checklist ini mengikuti lamanya pengurusan. Dokumen dan vaksin lebih dulu, barang bawaan belakangan.'))
a1.append(BJ(19853))
a1.append(H2('Apa saja dokumen yang harus disiapkan?'))
a1.append(LST([
    'Paspor yang masa berlakunya masih panjang melewati tanggal pulang, dengan nama yang sama di semua dokumen.',
    'KTP dan Kartu Keluarga.',
    'Buku nikah atau akta kelahiran, terutama bila berangkat bersama pasangan atau anak.',
    'Pas foto terbaru sesuai ukuran yang diminta penyelenggara.',
    'Sertifikat vaksin meningitis dan vaksin lain yang disyaratkan.',
    'Visa umrah dan izin umrah di aplikasi Nusuk, yang lazimnya diurus penyelenggara.',
    'Tiket pergi-pulang, bukti pemesanan hotel, dan bukti asuransi.',
], ordered=True))
a1.append(P(f'Setelah visa terbit, jemaah dari luar negeri bisa mendaftar akun {NUSUK} sebagai pengunjung. Data yang diminta: nomor paspor, nomor visa, tanggal lahir, kewarganegaraan, nomor ponsel, dan surel. {SAUDI} menyebut nomor ponsel Indonesia bisa dipakai.'))
a1.append(P('Simpan salinan cetak dan digital semua dokumen. Di Tanah Suci, taruh paspor di tempat aman sebelum meninggalkan hotel.'))
a1.append(H2('Persiapan kesehatan dan fisik apa yang diperlukan?'))
a1.append(P('Otoritas kesehatan Arab Saudi mewajibkan semua calon jemaah umrah memiliki vaksin meningitis serogrup ACYW. Jenisnya konjugat ACYW atau ACYWX yang diterima dalam lima tahun terakhir, atau polisakarida ACYW dalam tiga tahun terakhir. Suntikan paling lambat 10 hari sebelum tiba di Saudi.'))
a1.append(P('Jemaah dari Indonesia juga perlu bukti vaksin polio, minimal satu dosis suntik (IPV). Saudi menganjurkan dosis itu diterima dalam 12 bulan terakhir dan paling lambat empat minggu sebelum kedatangan. Pastikan sertifikat mencantumkan nama vaksin dan tanggal suntik.'))
a1.append(P('Jemaah di atas 65 tahun, ibu hamil, serta penderita penyakit kronis seperti jantung dan gagal ginjal wajib membawa bukti vaksin atau kekebalan COVID-19. Semua ketentuan ini berasal dari dokumen persyaratan kesehatan umrah 1447 H (2026), versi terbaru yang tersedia per akhir November 2026.'))
a1.append(BJ(19669))
a1.append(P('Periksakan diri ke dokter sebelum berangkat. Jemaah dengan penyakit rutin membawa obat dalam jumlah cukup, tetap di kemasan asli, bersama laporan medis berisi penyakit, obat, dan dosisnya.'))
a1.append(P('Rangkaian umrah di Masjidil Haram rata-rata memakan 124 menit pada Jumadil Awal 1448 H. Tawaf 52 menit dan sa’i 50 menit, belum termasuk berjalan dari pelataran ke mataf dan dari mataf ke mas’a. Waktu tiap jemaah bisa lebih lama.'))
a1.append(P('Menteri Haji dan Umrah Mochamad Irfan Yusuf mengingatkan bahwa tawaf dan sa’i butuh kesiapan fisik dan meminta jemaah tidak menunggu mendekati keberangkatan untuk mulai berolahraga. Mulailah dengan jalan kaki rutin, naikkan durasinya bertahap, dan biasakan kaki dengan alas kaki yang akan dibawa.'))
a1.append(H2('Apa yang perlu dipelajari soal ibadah?'))
a1.append(P('Pahami urutannya. Jemaah berniat ihram dari miqat, bertawaf tujuh putaran mulai sejajar Hajar Aswad dengan Ka’bah di sisi kiri, bersa’i tujuh perjalanan dari Safa hingga berakhir di Marwah, lalu bertahalul. Perempuan cukup memotong 1-2 sentimeter dari ujung rambut.'))
a1.append(P('Jemaah yang singgah di Madinah lebih dulu berihram dari Bir Ali. Yang datang lewat udara wajib berihram sebelum melewati miqat atau titik sejajarnya. Bandara Jeddah bukan miqat, kata Kementerian Haji dan Umrah Arab Saudi.'))
a1.append(P(f'Setelah niat ihram, jemaah dilarang memotong rambut dan kuku serta memakai wewangian. Layanan Mutawif Digital di Nusuk menampilkan doa sesuai lokasi, tetapi bahasanya baru Arab, Inggris, Urdu, Turki, dan Prancis. Tanyakan buku doa berbahasa Indonesia kepada pembimbing.'))
a1.append(P('Gus Irfan juga meminta jemaah bersikap bijak dan santun karena akan bertemu umat Islam dari berbagai negara dengan kebiasaan ibadah yang berbeda.'))
a1.append(H2('Bagaimana menyiapkan biaya dan memilih penyelenggara?'))
a1.append(P(f'Pilih penyelenggara resmi lebih dulu. Dari 3.634 penyelenggara perjalanan ibadah umrah (PPIU), {KEMENHAJ} mencatat 1.499 atau 41,25 persen memiliki catatan pemeriksaan per 29 November 2026. Sebelum membayar, pastikan lima hal ini:'))
a1.append(LST([
    'Rincian biaya tertulis: tiket, visa, hotel, konsumsi, dan transportasi.',
    'Bukti pemesanan hotel dan jadwal penerbangan yang jelas.',
    'Klausul pengembalian dana dan asuransi dalam perjanjian.',
    'Pembayaran ke rekening resmi perusahaan, dengan bukti transaksi disimpan.',
    'Hotel di Makkah paling jauh 1.000 meter dari Masjidil Haram, di Madinah 700 meter dari Masjid Nabawi, dan bimbingan manasik minimal 20 jam.',
]))
a1.append(P('Kepala Subdirektorat Pengawasan Umrah Kemenhaj Andi Muhammad Taufik meminta calon jemaah tidak tergoda harga murah yang tidak rasional. Wamenhaj Dahnil Anzar Simanjuntak mengimbau jemaah memilih penerbangan langsung ke Jeddah atau Madinah.'))
a1.append(BJ(17851))
a1.append(P('Siapkan riyal tunai secukupnya. Penukaran uang tersedia di bank dan bandara, kartu Visa dan MasterCard diterima luas, dan ATM mudah dijumpai, menurut Nusuk. Paket umrah untuk jemaah internasional di Nusuk juga memuat asuransi Saudi hingga 100.000 riyal selama 90 hari, tetapi bagasi hilang tidak ditanggung. Minta bukti kepesertaannya.'))
a1.append(H2('Barang apa yang masuk koper?'))
a1.append(P(f'Bawa secukupnya: pakaian ibadah, obat pribadi, payung, kacamata hitam, dan alas kaki nyaman. Daftar lengkap untuk laki-laki dan perempuan, barang terlarang, serta tips bagasi ada di {K("https://news.elharamainwisata.com/perlengkapan-umrah/", "panduan perlengkapan umrah")}.'))
a1.append(H2('Pertanyaan yang Sering Diajukan'))
a1.append(P('<strong>Kapan sebaiknya mulai bersiap?</strong>'))
a1.append(P('Beberapa bulan sebelumnya. Paspor dan visa butuh waktu, vaksin meningitis harus disuntik paling lambat 10 hari sebelum tiba di Saudi, dan vaksin polio dianjurkan empat minggu sebelumnya.'))
a1.append(P('<strong>Berapa lama visa umrah berlaku?</strong>'))
a1.append(P('Masa tinggal paling lama 90 hari dan tidak bisa diperpanjang. Kalender umrah 1448 H menetapkan visa terakhir terbit 9 Maret 2027 dan jemaah harus keluar dari Saudi paling lambat 7 April 2027.'))
a1.append(P('<strong>Bagaimana mengecek legalitas travel?</strong>'))
a1.append(P('Cek status izin, nomor SK, akreditasi, dan masa berlakunya di sistem SATU HAJI milik Kemenhaj. Hotline pengaduan Kemenhaj di 0811 888 5888 beroperasi 24 jam.'))
a1.append(P('<strong>Bolehkah membawa anak?</strong>'))
a1.append(P('Anak segala usia boleh salat di Masjidil Haram. Untuk anak di atas lima tahun, orang tua perlu mengurus izin umrah di Nusuk dan membekali anak kartu atau gelang berisi nama serta nomor telepon.'))
a1.append(P('Tiga urusan paling lama adalah paspor, vaksin, dan memilih penyelenggara resmi, jadi mulai dari sana. Latihan jalan kaki dan manasik bisa berjalan sambil menunggu visa terbit.'))
a1.append(CTA)

# ===================== ARTIKEL 2 =====================
a2 = []
a2.append(P('<strong>ELHARAMAIN NEWS</strong> – Perlengkapan umrah yang tak boleh tertinggal adalah pakaian ihram atau pakaian ibadah, obat pribadi, alas kaki nyaman, payung, dan tas kecil untuk ke masjid. Zamzam dan power bank punya aturan khusus, jadi periksa daftar larangannya sebelum berkemas.'))
a2.append(P(f'Aturan bagasi bisa berubah dan batas berat tiap maskapai berbeda. Keterangan di bawah berlaku per Desember 2026. Daftar ini melengkapi {K("https://news.elharamainwisata.com/persiapan-umrah-pertama-kali/", "panduan persiapan umrah pertama kali")} yang membahas dokumen, vaksin, dan biaya.'))
a2.append(P('Mulai dari pakaian, karena aturannya berbeda bagi laki-laki dan perempuan.'))
a2.append(BJ(20626))
a2.append(H2('Apa saja perlengkapan umrah untuk pria?'))
a2.append(P(f'{SAUDI} mengatur laki-laki yang berihram melepas pakaian berjahit dan penutup kepala. Gantinya izar untuk bagian bawah, rida’ untuk bagian atas, dan sandal yang tidak menutup seluruh kaki.'))
a2.append(LST([
    'Dua set kain ihram (izar dan rida’) agar ada pengganti.',
    'Sabuk atau pengikat pinggang untuk menahan kain sekaligus menyimpan ponsel dan uang. Ini dibolehkan.',
    'Sandal terbuka yang nyaman untuk berjalan jauh.',
    'Payung lipat dan jam tangan, keduanya boleh dipakai saat ihram.',
    'Pakaian harian longgar dan peci untuk di luar masa ihram.',
    'Gunting kecil di koper bagasi, bukan kabin, bila hendak memendekkan rambut sendiri saat tahalul.',
]))
a2.append(H2('Apa saja perlengkapan umrah untuk wanita?'))
a2.append(P('Perempuan tidak wajib berpakaian putih. Kementerian Haji dan Umrah Arab Saudi membolehkan warna apa pun asal longgar, menutup tubuh, dan tidak menarik perhatian, sehingga tak perlu membeli gamis putih khusus. Dua hal dilarang saat ihram: menutup wajah dengan cadar dan memakai sarung tangan.'))
a2.append(LST([
    'Beberapa setel gamis atau pakaian longgar yang tidak tipis, warna bebas.',
    'Kerudung nyaman dan mukena ringan untuk salat.',
    'Pakaian dalam dan kaus kaki ganti secukupnya.',
    'Pembalut dan perlengkapan kebersihan untuk seluruh perjalanan.',
    'Gunting kecil di koper bagasi untuk memotong 1-2 sentimeter ujung rambut saat tahalul.',
    'Perhiasan secukupnya saja. Kacamata, cincin, dan jam tangan boleh dipakai.',
]))
a2.append(H2('Barang apa yang dibutuhkan semua jemaah?'))
a2.append(P(f'Bawa obat rutin di kemasan asli bersama laporan medis. Kementerian Haji dan Umrah Arab Saudi juga menganjurkan salep atau krim pelembap, payung, dan kacamata hitam. Pakaian longgar berwarna terang membantu mencegah sengatan panas. Karena wewangian terlarang setelah niat ihram, pilih tabir surya dan pelembap bibir tanpa pewangi.'))
a2.append(P('Tambahkan masker, botol minum, tisu, dan alas kaki cadangan. Power bank dan kabel pengisi daya masuk tas kabin. Bawa pula buku doa dan manasik dari pembimbing.'))
a2.append(H2('Barang apa saja yang dilarang dibawa?'))
a2.append(P('Zamzam tidak boleh masuk koper. Kementerian Haji dan Umrah Arab Saudi meminta wadah zamzam tidak dimasukkan ke bagasi tercatat agar koper tidak dibongkar. Zamzam hanya boleh dikirim sebagai bagasi terpisah dengan kemasan dari titik penjualan di bandara, maksimal lima liter per botol. Untuk jemaah haji 2026, Juru Bicara Kemenhaj Maria Assegaff menegaskan larangan itu berlaku bagi koper bagasi maupun kabin.'))
a2.append(P('Power bank wajib di kabin, dilarang di bagasi tercatat, dan tidak boleh dipakai selama penerbangan. Kementerian Perhubungan per Agustus 2026 membolehkan hingga 100 Wh (sekitar 20.000 mAh) tanpa izin. Kapasitas 100-160 Wh perlu persetujuan maskapai, maksimal dua unit. Di atas 160 Wh atau tanpa label kapasitas dilarang.'))
a2.append(BJ(21140))
a2.append(P(f'Benda tajam seperti gunting dan pisau cukur masuk bagasi tercatat. Untuk cairan di kabin, umumnya berlaku batas per wadah, jadi periksa daftar barang terlarang di laman maskapai. Obat yang mengandung narkotika atau psikotropika butuh izin {SFDA} lewat Controlled Drug System, dengan resep, laporan medis, dan identitas. Obat berlebihan tanpa resep bisa disita.'))
a2.append(P('Arab Saudi melarang minuman beralkohol, narkotika, dan produk babi. Handuk atau peralatan hotel tidak boleh dibawa pulang tanpa izin. Ke Masjidil Haram, jemaah diminta tidak membawa benda tajam, cairan mudah terbakar, tas besar, koper, dan kereta bayi.'))
a2.append(H2('Bagaimana tips mengemas bagasi umrah?'))
a2.append(P('Ikuti batas berat di tiket. Sebagai pembanding, jemaah haji 2026 hanya boleh membawa tas paspor, satu koper kabin maksimal 7 kilogram, dan satu koper bagasi maksimal 32 kilogram, kata Juru Bicara Kemenhaj Ichsan Marsha. Sisakan ruang untuk oleh-oleh.'))
a2.append(P('Isi tas kabin dengan paspor, dokumen, obat, uang, dan barang berharga. Asuransi umrah dari Saudi tidak menanggung bagasi hilang atau rusak.'))
a2.append(BJ(19159))
a2.append(P('Beri label nama, nomor telepon, dan identitas travel di setiap koper. Sejak 1 Juli 2026, jemaah umrah yang berangkat dari Soekarno-Hatta wajib lewat Terminal 2F. Dirjen Bina Penyelenggaraan Haji dan Umrah Puji Raharjo meminta jemaah tiba paling lambat empat jam sebelum jadwal terbang. Saat pulang, jangan lepas label sampai bagasi diterima.'))
a2.append(H2('Pertanyaan yang Sering Diajukan'))
a2.append(P('<strong>Apa isi tas kecil untuk ke Masjidil Haram?</strong>'))
a2.append(P('Obat untuk hari itu, kartu identitas di dompet, kartu kamar hotel, tisu, dan kantong plastik untuk alas kaki. Alamat hotel sebaiknya disimpan di ponsel dan dicatat di kertas.'))
a2.append(P('<strong>Bolehkah membawa parfum dan sabun wangi?</strong>'))
a2.append(P('Wewangian terlarang setelah niat ihram, termasuk pada pakaian. Pilih sabun, sampo, dan pelembap tanpa pewangi.'))
a2.append(P('<strong>Bolehkah memakai payung saat ihram?</strong>'))
a2.append(P('Boleh, selama payung tidak menempel langsung di kepala.'))
a2.append(P('<strong>Bolehkah membawa kursi roda sendiri?</strong>'))
a2.append(P('Boleh dipakai di dalam Masjidil Haram, asalkan masuk lewat pintu untuk pengguna kursi roda.'))
a2.append(P('Susun daftar dua minggu sebelum berangkat dan timbang koper di rumah. Barang berharga, obat, dan power bank selalu di tas kabin.'))
a2.append(CTA)

def text(blocks):
    s = '\n\n'.join(blocks)
    return s

def words(s):
    t = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return len(t.split())

out = {}
out['a1'] = dict(title='Persiapan Umrah Pertama Kali: Checklist Dokumen hingga Biaya',
    slug='persiapan-umrah-pertama-kali',
    excerpt='Persiapan umrah pertama kali meliputi dokumen, vaksin, fisik, ibadah, dan biaya. Ini checklist lengkapnya agar berangkat tenang dan bebas salah langkah.',
    content=text(a1), featured=20174)
out['a2'] = dict(title='Perlengkapan Umrah: Daftar Pria, Wanita, dan Barang Terlarang',
    slug='perlengkapan-umrah',
    excerpt='Perlengkapan umrah pria dan wanita, barang yang dilarang dibawa, serta tips mengemas bagasi agar lancar dari bandara Indonesia sampai Tanah Suci.',
    content=text(a2), featured=20097)
for k, v in out.items():
    json.dump(v, open(f'/home/khaeruddien/elharamain-news/rewrite-1211/seo/{k}.json', 'w'), ensure_ascii=False, indent=1)
    c = v['content']
    print(k, 'title', len(v['title']), 'excerpt', len(v['excerpt']), 'words', words(c),
          'h2', c.count('<h2'), 'lists', c.count('<!-- wp:list -->') + c.count('<!-- wp:list {'),
          'bj', c.count('Baca Juga'), 'ext', len(re.findall(r'href="https?://(?!news\.elharamainwisata|api\.whatsapp|elharamainwisata\.com)', c)))
