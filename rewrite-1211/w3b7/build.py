import json,re,sys,html
BASE='/home/khaeruddien/elharamain-news/rewrite-1211/'
POOL={x['id']:x for x in json.load(open(BASE+'pool.json'))}

def old(id):
    d=json.load(open(f'{BASE}backup-{id}.json'))['data']
    c=d['content']; c=c.get('raw') if isinstance(c,dict) else c
    return c
def cta(c):
    m=re.findall(r'<!-- wp:paragraph --><p><em>Ingin berangkat umrah.*?<!-- /wp:paragraph -->',c,flags=re.S)
    assert len(m)==1; return m[0]
def img(c):
    m=re.findall(r'<!-- wp:image .*?<!-- /wp:image -->',c,flags=re.S)
    return m
P=lambda t: f'<!-- wp:paragraph --><p>{t}</p><!-- /wp:paragraph -->'
H=lambda t: f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'
def BJ(i):
    x=POOL[i]
    return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="{x["link"]}">{x["title"]}</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'
LEAD='<strong>ELHARAMAIN NEWS</strong> – '

arts={}

# ---------- 19430 bisht
c=old(19430); im=img(c)
arts[19430]=dict(
 title='Warna Bisht Saudi Mengikuti Jenis Unta: Hitam dari Al-Majaheem, Putih dari Al-Maghateer',
 excerpt='Bisht hitam berasal dari bulu unta Al-Majaheem, putih dari Al-Maghateer. Warna jubah khas Saudi itu mengikuti jenis unta dan berganti menurut hari.',
 slug=None,
 blocks=[
  P(LEAD+'Warna bisht, jubah panjang pria Saudi, ditentukan jenis unta penghasil bulunya: hitam dari unta Al-Majaheem, putih dari Al-Maghateer, dan kekuningan dari Al-Safar.'),
  P('Bisht hitam dibuat dari bulu unta Al-Majaheem. Bisht putih dan krem berasal dari bulu unta Al-Maghateer serta unta Al-Shaqah yang warnanya kurang putih. Unta Al-Safar menghasilkan bulu kekuningan, sedangkan unta Al-Hamr yang kemerahan menjadi bahan bisht berwarna <em>oud</em>, cokelat kemerahan.'),
  P('Bulu unta Arab dipilih karena hangat, ringan, dan berkualitas halus. Dari bulu itu lahir kain yang termasuk paling bagus dan mewah di dunia, dan warna-warnanya sejak lama menginspirasi busana tradisional pria Saudi.'),
  BJ(20202),
  im[0],
  H('Bisht Putih Dipakai pada Hari Jumat'),
  P('Memakai bisht dengan warna tertentu pada hari tertentu sudah menjadi tradisi. Bisht cokelat dengan sentuhan kuning atau emas lazim dipakai pada Sabtu sebagai awal pekan, sedangkan Ahad identik dengan krem muda.'),
  P('Pada hari-hari berikutnya, warna <em>oud</em>, cokelat muda, dan krem dikenakan bergantian. Bisht putih terang biasanya dipakai pada Jumat untuk menutup pekan.'),
  P('Perajin bisht Youssef Al-Ayyaf membagi jubah ini menjadi dua jenis utama. Bisht musim panas dibuat dari bahan lembut dan premium sehingga pengerjaannya lebih lama. Bisht musim dingin, terutama yang hitam dan putih, termasuk yang paling dikenal.'),
  P('Menurut Youssef Al-Ayyaf, menenun bisht adalah kerajinan tradisional Saudi yang diwariskan lintas generasi. Jubah ini mencerminkan status sosial dan warisan budaya, dan kerap dihadiahkan kepada tamu serta delegasi yang berkunjung.'),
  P('Di Al-Ahsa, bisht Hasawi dikenal lewat tenunan dan sulaman benang sutra serta zari emas dan perak. Harganya bergantung pada keahlian pengerjaan, mutu kain, dan jenis zari. Kain dari Jepang atau Kashmir serta zari Jerman turut membuat harga berbeda.'),
  P('Menjahit <em>karmuk</em>, bagian lebar yang dihiasi zari, memakan 14 hari bila dikerjakan tangan, sedangkan mesin menyelesaikannya dalam dua jam. Bisht musim dingin dari bulu unta terbagi dalam beberapa kualitas menurut ketebalan dan bobot, dari kelas <em>super extra</em>, <em>super deluxe</em>, dan <em>luxe</em> hingga yang berbahan wol kasar.'),
  P('UNESCO memasukkan bisht ke Daftar Representatif Warisan Budaya Takbenda Kemanusiaan pada Desember 2025. Festival Al-Bisht Al-Hasawi edisi ketiga di Istana Ibrahim, Al-Ahsa, yang digelar 11 hari mulai akhir Januari 2026, menjadi perayaan nasional pertama setelah pengakuan itu.'),
  P('Karena harga bisht dipengaruhi mutu kain, jenis zari, dan teknik jahit, jemaah yang ingin membawa pulang jubah ini sebaiknya menanyakan bahan dan cara pembuatannya sebelum membeli.'),
  cta(c)])

# ---------- 19468 pesawat
c=old(19468)
arts[19468]=dict(
 title='Kementerian Haji Saudi Anjurkan Jemaah Berdiri atau Berjalan Tiap Satu hingga Dua Jam saat Duduk Lama',
 excerpt='Kementerian Haji dan Umrah Arab Saudi menyarankan jemaah menggerakkan kaki dan berjalan tiap satu hingga dua jam, serta membawa obat dan laporan penyakit.',
 slug='kementerian-haji-saudi-anjurkan-bergerak-saat-duduk-lama',
 blocks=[
  P(LEAD+'Kementerian Haji dan Umrah Arab Saudi menyarankan jemaah yang duduk lama di pesawat atau bus agar berdiri atau berjalan sebentar setiap satu hingga dua jam.'),
  P('Selama duduk, jemaah diminta terus menggerakkan kaki karena gerakan itu mencegah kaki bengkak. Jemaah penyandang diabetes diminta membawa alat pengukur gula darah.'),
  P('Sebelum berangkat, kementerian itu menyarankan jemaah memeriksakan diri ke dokter untuk memastikan kondisi kesehatannya stabil. Jemaah juga diminta membawa obat dalam jumlah cukup, terutama yang memiliki penyakit jantung, tekanan darah tinggi, ginjal, asma, alergi, atau diabetes.'),
  P('Selain obat, jemaah dianjurkan membawa laporan rinci yang memuat penyakit, jenis obat, dan dosisnya. Dokumen itu membantu petugas memantau kondisi jemaah bila diperlukan.'),
  P('Kementerian Haji dan Umrah Arab Saudi juga menyebut isi tas kabin yang sebaiknya disiapkan: handuk, sabun, pasta gigi dan sikat gigi, payung, pakaian katun yang longgar, serta krim pelembap dan salep.'),
  P('Soal kebersihan, jemaah diminta mencuci tangan dengan sabun dan air atau cairan disinfektan sebelum dan sesudah makan, sesudah dari toilet, serta setelah bersin dan batuk. Saat bersin atau batuk, jemaah dianjurkan memakai tisu, terutama di kendaraan, atau menutup dengan lengan atas, bukan telapak tangan.'),
  P('Masker dianjurkan di tempat ramai dan perlu diganti secara berkala sesuai petunjuk pembuatnya. Masker dilepas dari belakang telinga, bukan dari depan, lalu tangan dicuci dengan sabun dan air.'),
  P('Kementerian itu juga meminta jemaah menjalani imunisasi jauh hari sebelum berangkat, terutama yang memiliki penyakit kronis dan lansia.'),
  P('Gesekan kulit di paha, ketiak, dan bawah payudara disebut kerap dialami jemaah, terutama yang obesitas atau diabetes, dan dapat menimbulkan kemerahan serta gatal. Pencegahannya dengan menjaga kebersihan, mengangin-anginkan lipatan tubuh, melumasi tubuh dengan salep sebelum berjalan, dan mengganti pakaian bersih.'),
  P('Bagi jemaah umrah, kebiasaan menggerakkan kaki di kursi serta tas kabin berisi obat dan laporan penyakit dapat disiapkan sejak di rumah.'),
  cta(c)])

# ---------- 19528 Armuzna
c=old(19528); im=img(c)
arts[19528]=dict(
 title='Kemenhaj Minta Jemaah Bawa Barang Seperlunya ke Arafah, Hindari Koper Besar dan Uang Tunai Banyak',
 excerpt='Juru Bicara Kemenhaj Maria Assegaff meminta jemaah membawa dokumen, gelang identitas, obat pribadi, dan botol minum ke Arafah, tanpa koper besar.',
 slug='kemenhaj-minta-jemaah-bawa-barang-seperlunya-ke-arafah',
 blocks=[
  P(LEAD+'Kementerian Haji dan Umrah meminta jemaah membawa hanya barang yang benar-benar dibutuhkan saat bergerak ke Arafah, dan menghindari koper besar, barang berat, serta uang tunai dalam jumlah besar.'),
  P('Imbauan itu disampaikan Juru Bicara Kemenhaj Maria Assegaff pada Minggu (24/5/2026), sehari sebelum jemaah haji Indonesia mulai bergerak dari hotel di Makkah menuju Arafah pada 8 Zulhijah 1447 H.'),
  P('“Bawalah barang yang benar-benar dibutuhkan, seperti dokumen identitas, kartu jemaah, gelang identitas, obat pribadi, masker, botol minum, perlengkapan ibadah, pakaian secukupnya, alas kaki yang nyaman, dan perlengkapan kebersihan pribadi,” kata Juru Bicara Kemenhaj Maria Assegaff.'),
  BJ(17549),
  P('Juru Bicara Kemenhaj Maria Assegaff juga meminta jemaah menghindari perhiasan berlebihan. Ia menyebut fase Armuzna sebagai tahapan paling penting dan paling padat dalam rangkaian haji.'),
  im[0],
  P('Pada Senin (25/5/2026), saat jemaah mulai diberangkatkan, Juru Bicara Kemenhaj Maria Assegaff meminta jemaah memakai payung, masker, dan alas kaki yang nyaman untuk mengurangi risiko kelelahan akibat cuaca panas. Jemaah dengan riwayat penyakit tertentu diminta memastikan obat pribadi selalu dibawa dan mudah dijangkau.'),
  P('“Jangan memaksakan diri. Bila merasa lemas, pusing, sesak napas, atau mengalami gangguan kesehatan lainnya, segera hubungi petugas kesehatan,” ujar Juru Bicara Kemenhaj Maria Assegaff.'),
  P('Kemenhaj menyiagakan satu Pos Kesehatan Indonesia di Arafah dan satu di Mina, serta menempatkan 657 petugas Satgas Arafah di berbagai titik layanan. Pergerakan jemaah menuju Arafah dilakukan bertahap dalam tiga trip, yaitu pukul 07.00, 11.30, dan 16.30 waktu Arab Saudi, dan jemaah diminta tidak bergerak sendiri atau mendahului rombongan.'),
  BJ(17126),
  P('Juru Bicara Kemenhaj Maria Assegaff juga mengajak jemaah saling peduli. Jemaah yang tampak kebingungan, kelelahan, atau terpisah dari rombongan diminta segera dibantu dan dilaporkan kepada petugas terdekat.'),
  P('Bagi calon jemaah haji 1448 H/2027 M, daftar yang disampaikan Kemenhaj itu dapat dijadikan acuan menyusun tas kecil khusus Armuzna sejak sekarang.'),
  cta(c)])

# ---------- 19658 tabir surya
c=old(19658); im=img(c)
arts[19658]=dict(
 title='Kepala Daker Madinah Anjurkan Tabir Surya dan Pelembap Bibir, Wangi-wangian Tetap Terlarang saat Ihram',
 excerpt='Kepala Daker Madinah Khalilurrahman menyarankan jemaah memakai tabir surya dan pelembap bibir; Kemenhaj mengingatkan wangi-wangian terlarang setelah niat ihram.',
 slug='daker-madinah-anjurkan-tabir-surya-dan-pelembap-bibir',
 blocks=[
  P(LEAD+'Kepala Daerah Kerja (Daker) Madinah Khalilurrahman menyarankan jemaah haji Indonesia memakai tabir surya dan pelembap bibir untuk menjaga tubuh dari paparan cuaca panas di Tanah Suci.'),
  P('Saran itu disampaikan Kepala Daker Madinah Khalilurrahman pada Kamis (23/4/2026), ketika jemaah haji gelombang pertama baru tiba di Madinah.'),
  P('“Jemaah diimbau menggunakan payung, kacamata, masker, serta alas kaki yang nyaman. Selain itu, penting untuk rutin minum air, sekitar dua hingga tiga teguk setiap 20–30 menit,” kata Kepala Daker Madinah Khalilurrahman.'),
  BJ(20626),
  im[0],
  P('Di sisi lain, larangan ihram mencakup wangi-wangian. Juru Bicara Kemenhaj Maria Assegaff mengingatkan pada Senin (25/5/2026) bahwa jemaah harus menjaga diri dari larangan ihram, di antaranya memotong kuku, mencabut rambut, dan menggunakan wangi-wangian setelah niat ihram.'),
  P('Kementerian Haji dan Umrah Arab Saudi menyebut hal serupa: yang terlarang bagi orang berihram adalah laki-laki memakai pakaian berjahit, serta laki-laki dan perempuan memotong rambut atau kuku dan memakai wewangian.'),
  P('Larangan itu berlandaskan hadis riwayat Al-Bukhari dari Abdullah bin Umar. Ketika seseorang bertanya tentang pakaian orang berihram, Rasulullah SAW menjawab agar tidak memakai kemeja, celana, sorban, atau jubah berkerudung, dan tidak memakai pakaian yang diberi pewangi dari <em>wars</em> atau <em>za’faran</em>.'),
  P('Kementerian Haji dan Umrah Arab Saudi juga memasukkan krim pelembap dan salep dalam daftar perlengkapan perawatan pribadi yang dianjurkan dibawa jemaah. Untuk mencegah sengatan panas, kementerian itu menyarankan payung, kacamata, dan menghindari paparan matahari dalam waktu lama.'),
  P('Kementerian Haji dan Umrah Arab Saudi menyebut sengatan panas banyak terjadi saat tawaf, terutama pada siang hari, saat sa’i bila padat, di Arafah pada siang hari, serta di Mina, khususnya di lokasi penyembelihan dan Jamarat. Pakaian yang disarankan longgar dan berwarna terang, disertai istirahat setelah setiap rangkaian ibadah.'),
  P('Karena wangi-wangian dilarang setelah niat ihram, jemaah yang memakai tabir surya atau pelembap bibir perlu memeriksa komposisi dan memilih produk tanpa pewangi.'),
  cta(c)])

# ---------- 19663 doa Arafah
c=old(19663); im=img(c)
arts[19663]=dict(
 title='Doa Hari Arafah Disebut sebagai Doa Terbaik dalam Hadis, Lafal Utamanya Tahlil',
 excerpt='Hadis riwayat At-Tirmidzi menyebut doa hari Arafah sebagai sebaik-baik doa, dengan lafal utama tahlil yang juga diucapkan para nabi sebelum Rasulullah SAW.',
 slug='doa-hari-arafah-disebut-doa-terbaik-dalam-hadis',
 blocks=[
  P(LEAD+'Rasulullah SAW menyebut doa pada hari Arafah sebagai sebaik-baik doa, dan lafal terbaik yang beliau serta para nabi sebelumnya ucapkan adalah tahlil, menurut hadis riwayat At-Tirmidzi.'),
  P('Dalam riwayat dari Amr bin Syuaib, dari ayahnya, dari kakeknya, Nabi SAW bersabda: “Sebaik-baik doa adalah doa hari Arafah, dan sebaik-baik yang aku serta para nabi sebelumku ucapkan adalah <em>Lā ilāha illallāhu waḥdahu lā syarīka lah, lahul-mulku wa lahul-ḥamdu wa huwa ‘alā kulli syai’in qadīr</em>.”'),
  P('Artinya, tidak ada tuhan yang berhak disembah selain Allah semata, tiada sekutu bagi-Nya. Milik-Nya segala kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu. At-Tirmidzi menilai hadis ini hasan gharib.'),
  BJ(16491),
  im[0],
  H('Arafah Adalah Inti Ibadah Haji'),
  P('Rasulullah SAW memerintahkan seorang penyeru menyampaikan <em>“Al-hajju ‘Arafah”</em>, haji adalah Arafah, menurut riwayat At-Tirmidzi. Pesan itu diangkat kembali oleh Musyrif Diny Kementerian Haji dan Umrah KH Abdullah Kafabihi Mahrus dalam kajian di Musala Kantor Daker Makkah pada 18 Mei 2026.'),
  P('“Momentum di masyair muqaddasah merupakan kesempatan penting bagi jemaah untuk memperbanyak doa, zikir, dan mendekatkan diri kepada Allah SWT,” kata Musyrif Diny Kementerian Haji dan Umrah KH Abdullah Kafabihi Mahrus.'),
  P('Dalam kajian yang sama, ia menegaskan bahwa keberadaan jemaah di Arafah pada 9 Zulhijah merupakan puncak legalitas ibadah haji. Ia juga menganjurkan jemaah merutinkan shalawat kepada Nabi Muhammad SAW sebanyak 1.000 kali setiap hari selama menjalani haji.'),
  P('Keutamaan hari itu disebut dalam hadis dari Aisyah radhiyallahu ‘anha yang diriwayatkan Muslim. Rasulullah SAW bersabda, tidak ada hari ketika Allah membebaskan lebih banyak hamba dari neraka daripada hari Arafah. Allah mendekat, lalu membanggakan mereka di hadapan para malaikat dengan berfirman, “Apa yang mereka inginkan?”'),
  P('Al-Qur’an memuat dua rujukan doa dalam rangkaian ayat haji. Surah Al-Baqarah ayat 199 memerintahkan jemaah bertolak dari Arafah dan memohon ampun kepada Allah, sedangkan ayat 201 memuat doa <em>Rabbanā ātinā fid-dunyā ḥasanah wa fil-ākhirati ḥasanah wa qinā ‘adzāban-nār</em>, yang artinya: “Ya Tuhan kami, berilah kami kebaikan di dunia dan kebaikan di akhirat dan peliharalah kami dari siksa neraka.”'),
  P('Bagi calon jemaah haji 1448 H/2027 M, lafal tahlil itu dapat mulai dihafal dan dilatih saat manasik, agar siap diucapkan ketika wukuf di Arafah.'),
  cta(c)])

def text(blocks):
    s='\n\n'.join(b for b in blocks)
    return s
def wc(blocks):
    s=re.sub(r'<figure.*?</figure>','',text(blocks),flags=re.S)
    s=re.sub(r'<blockquote.*?</blockquote>','',s,flags=re.S)  # Baca Juga not counted
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s)
    # exclude CTA paragraph
    return len(re.findall(r"\S+",s))

def dump():
    import os
    for id,a in arts.items():
        u={'id':id,'title':a['title'],'content':text(a['blocks']),'excerpt':a['excerpt']}
        if a['slug']: u['slug']=a['slug']
        json.dump(u,open(f'{BASE}w3b7/upd-{id}.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for id,a in arts.items():
        body=a['blocks'][:-1]
        n=wc(body)
        h2=sum(1 for b in a['blocks'] if b.startswith('<!-- wp:heading'))
        bj=sum(1 for b in a['blocks'] if b.startswith('<!-- wp:quote'))
        lead=re.sub(r'<[^>]+>','',a['blocks'][0]).replace('ELHARAMAIN NEWS –','').strip()
        print(id,'words',n,'h2',h2,'bj',bj,'lead',len(lead.split()),'excerpt',len(a['excerpt']),'title',len(a['title'].split()), 'slugwords', len(a['slug'].split('-')) if a['slug'] else None)

    dump()
