import json,re,html,sys
CTA='<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'
def build(paras):
    out=[]
    for i,p in enumerate(paras):
        if i==0: p='<strong>ELHARAMAIN NEWS</strong> – '+p
        out.append('<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->'%p)
    out.append(CTA)
    return '\n\n'.join(out)

D={}
D[21441]=dict(
title='Rajab dalam Catatan Sirah: Hijrah Pertama ke Habasyah dan Perbedaan Ulama soal Waktu Isra Mikraj',
excerpt='Hijrah pertama sahabat ke Habasyah dicatat terjadi pada Rajab tahun kelima setelah Nabi diutus, sedangkan waktu Isra Mikraj diperselisihkan para ulama.',
paras=[
'Hijrah pertama sahabat Nabi ke Habasyah terjadi pada Rajab tahun kelima setelah Rasulullah SAW diutus, menurut catatan Al-Waqidi yang dinukil Ibnu Katsir dalam <em>Al-Bidayah wan-Nihayah</em>.',
'Rajab 1448 H dimulai pada Kamis (10/12/2026) menurut kalender Ummul Qura. Bulan ini termasuk empat bulan haram. Allah SWT menyebut empat bulan haram dari dua belas bulan setahun dalam surah At-Taubah ayat 36, dan Rasulullah SAW merinci keempatnya dalam hadis Abu Bakrah riwayat Bukhari: Zulkaidah, Zulhijah, dan Muharam yang berurutan, serta Rajab yang berada di antara Jumadil Akhir dan Syaban.',
'Saat itu kaum Muslimin di Makkah disiksa dan Rasulullah SAW belum mampu melindungi mereka. Ibnu Ishaq, seperti dinukil Al-Qasthallani dalam <em>Irsyadus Sari</em>, meriwayatkan sabda beliau: “Di Habasyah ada seorang raja yang tidak seorang pun dizalimi di sisinya. Kalau kalian berangkat ke sana, semoga Allah memberi kalian jalan keluar.”',
'Ibnu Katsir menukil Al-Waqidi bahwa rombongan pertama terdiri atas sebelas laki-laki dan empat perempuan. Di antara mereka Utsman bin Affan bersama istrinya, Ruqayyah binti Rasulullah SAW, Zubair bin Awwam, Abdurrahman bin Auf, Mushab bin Umair, Abu Salamah bersama istrinya, Ummu Salamah, dan Abdullah bin Mas’ud. Mereka menuju tepi laut, ada yang berjalan kaki dan ada yang berkendara, lalu menyewa kapal seharga setengah dinar. Al-Qasthallani mencatat dua belas laki-laki dan empat perempuan, sehingga jumlahnya berbeda antarriwayat.',
'Dalam riwayat Ya’qub bin Sufyan dari Anas bin Malik RA yang dikutip Al-Qasthallani, Rasulullah SAW bersabda bahwa Utsman adalah orang pertama yang hijrah bersama keluarganya setelah Nabi Luth AS.',
'Al-Maqrizi dalam <em>Imta’ul Asma’</em> mencatat rombongan itu menetap pada Syaban dan Ramadan. Setelah terdengar kabar bahwa Quraisy telah masuk Islam, sebagian kembali ke Makkah dan sebagian tetap tinggal di Habasyah.',
'Rajab juga kerap dikaitkan dengan Isra Mikraj, tetapi waktunya diperselisihkan. Surah Al-Isra ayat 1 menyebut Allah memperjalankan hamba-Nya pada malam hari dari Masjidilharam ke Masjidilaqsa, tanpa menyebut bulan atau tanggalnya.',
'Ibnu Hajar al-Asqalani dalam <em>Fathul Bari</em> menghitung perbedaan pendapat tentang waktu itu lebih dari sepuluh. Ia menyebut Ibnu Hazm menempatkannya pada Rajab tahun kedua belas kenabian. Ibnu Rajab al-Hanbali dalam <em>Lathaiful Ma’arif</em> menulis bahwa pendapat yang mengaitkannya dengan Rajab dilemahkan lebih dari seorang ulama.',
'Adapun hasil peristiwa itu tercantum dalam hadis Bukhari dari Anas bin Malik yang menukil Abu Dzar. Allah mewajibkan salat lima puluh kali atas umat Nabi Muhammad SAW. Setelah beberapa kali kembali menemui Nabi Musa AS, jumlahnya menjadi lima, dengan firman-Nya, “Lima ini sebagai pengganti dari lima puluh.”',
'Perbedaan pendapat soal waktunya tidak mengubah kedudukan Isra Mikraj sebagai peristiwa yang tercantum dalam Al-Qur’an dan hadis Bukhari.',
])

D[21437]=dict(
title='Doa Masuk Rajab “Allahumma Barik Lana” Diriwayatkan dari Anas, Ulama Hadis Menilai Sanadnya Lemah',
excerpt='Doa “Allahumma barik lana fi Rajaba wa Sya’bana” diriwayatkan dari Anas bin Malik, tetapi ulama hadis menilai sanadnya lemah. Ini rinciannya.',
paras=[
'Doa “Allahumma barik lana fi Rajaba wa Sya’bana wa ballighna Ramadhana” diriwayatkan dari Anas bin Malik RA, tetapi ulama hadis menilai sanadnya lemah.',
'Artinya, “Ya Allah, berkahilah kami di bulan Rajab dan Syaban, dan sampaikanlah kami ke bulan Ramadan.” Anas menuturkan, Rasulullah SAW membaca doa itu ketika memasuki Rajab. Al-Mulla Ali al-Qari dalam <em>Mirqatul Mafatih</em> menerangkan, “berkahilah kami” bermakna keberkahan dalam ketaatan dan ibadah, sedangkan “sampaikanlah kami ke Ramadan” berarti mendapati bulan itu secara utuh, disertai taufik.',
'Riwayat ini dicatat Al-Bazzar dalam <em>Musnad</em>-nya, Ath-Thabrani dalam <em>Ad-Du’a</em> dan <em>Al-Mu’jam al-Awsath</em>, serta Al-Baihaqi. Seluruhnya melalui satu jalur: Zaidah bin Abi Ruqad dari Ziyad an-Numairi dari Anas. Ath-Thabrani menegaskan hadis ini tidak diriwayatkan dari Rasulullah SAW kecuali dengan sanad tersebut, dan Zaidah menyendiri di dalamnya.',
'Al-Baihaqi dalam <em>Syu’abul Iman</em> mengutip penilaian Imam Al-Bukhari bahwa riwayat Zaidah dari Ziyad itu munkar. Adz-Dzahabi dalam <em>Mizanul I’tidal</em> menilai Zaidah dan Ziyad sama-sama lemah. An-Nawawi dalam <em>Al-Adzkar</em>, seperti dinukil Al-Munawi dalam <em>Faidhul Qadir</em>, menyatakan sanadnya lemah, dan Al-Albani memasukkannya ke <em>Dha’if al-Jami’ ash-Shaghir</em>.',
'Muhammad Thahir al-Fattani dalam <em>Tadzkiratul Mawdhu’at</em> mencatat hadis itu diriwayatkan dengan sanad lemah, lalu menyebut amalan yang menyangkut keutamaan boleh bersandar pada hadis lemah. Ditanya soal hadis keutamaan Rajab dan Syaban dalam <em>Liqa’ul Bab al-Maftuh</em>, Syekh Muhammad bin Shalih al-Utsaimin menjawab bahwa tidak ada hadis sahih tentang keutamaan Rajab.',
'Hadis terbaik dalam hal itu, kata Al-Utsaimin menukil Ibnu Taimiyah, ialah doa ini, yang menurutnya juga diperbincangkan. Ia menyimpulkan Rajab tidak berbeda dari Jumadil Akhir kecuali sebagai salah satu bulan haram. Tidak ada puasa, salat, ataupun umrah khusus yang disyariatkan pada bulan itu.',
'Status bulan haram bersumber dari surah At-Taubah ayat 36 dan hadis Abu Bakrah riwayat Bukhari, yang menyebut Rajab berada di antara Jumadil Akhir dan Syaban.',
'Perbedaan para ulama berkisar pada kedudukan doanya, bukan pada status Rajab sebagai bulan haram.',
])

D[21439]=dict(
title='Puasa Daud, Sehari Berpuasa Sehari Berbuka, Disebut Puasa Paling Dicintai Allah dalam Hadis Bukhari',
excerpt='Rasulullah SAW menyebut puasa Nabi Daud AS, sehari berpuasa dan sehari berbuka, sebagai puasa yang paling dicintai Allah, menurut hadis Bukhari dan Ibnu Majah.',
paras=[
'Rasulullah SAW menyebut puasa Nabi Daud AS, yakni berpuasa sehari dan berbuka sehari, sebagai puasa yang paling dicintai Allah, dalam hadis riwayat Bukhari dan Ibnu Majah.',
'Hadis dari Abdullah bin Amr bin Ash RA di <em>Sahih Bukhari</em> nomor 1131 berbunyi, salat yang paling Allah cintai adalah salat Nabi Daud AS, dan puasa yang paling Allah cintai adalah puasa Nabi Daud AS. Nabi Daud tidur hingga tengah malam, salat pada sepertiga malam, lalu tidur lagi pada seperenam akhir malam, serta berpuasa sehari dan berbuka sehari. Ibnu Majah mencatat redaksi serupa dalam <em>Sunan</em>-nya nomor 1712.',
'Konteksnya ada dalam Bukhari nomor 1975. Kabar sampai kepada Rasulullah SAW bahwa Abdullah berpuasa sepanjang hari dan salat sepanjang malam. Beliau melarangnya dan bersabda agar ia berpuasa sekaligus berbuka, salat malam sekaligus tidur, sebab tubuh, istri, dan tamunya punya hak atas dirinya.',
'Rasulullah SAW lebih dulu menyarankan puasa tiga hari setiap bulan, yang pahalanya setara puasa setahun penuh karena setiap kebaikan dibalas sepuluh kali lipat. Abdullah menjawab dirinya mampu lebih dari itu. Beliau lalu menganjurkan puasa Nabi Daud AS dan berpesan agar tidak menambahnya lagi.',
'Bukhari nomor 1976 mencatat tahapan permintaan itu. Dari puasa sehari dengan berbuka dua hari, Rasulullah SAW menaikkannya menjadi sehari berpuasa dan sehari berbuka, lalu bersabda, “Tidak ada puasa yang lebih utama dari itu.” Dalam riwayat lain, beliau menambahkan bahwa Nabi Daud tidak lari ketika berhadapan dengan musuh.',
'Bukhari nomor 1979 mencatat sabda Nabi bahwa tidak ada nilai puasa bagi orang yang berpuasa sepanjang masa. Adapun penyesalan Abdullah bin Amr di hari tuanya tercantum dalam nomor 1975: “Duh, seandainya dahulu aku menerima keringanan yang diberikan Nabi.”',
'Bagi Muslim yang belum sanggup berpuasa selang-seling, Rasulullah SAW lebih dulu menyarankan puasa tiga hari setiap bulan.',
])

def wc(t):
    t=re.sub(r'<[^>]+>',' ',t); return len(t.split())
for i,d in D.items():
    c=build(d['paras'])
    open(f'/home/khaeruddien/elharamain-news/rewrite-1211/new/{i}.json','w').write(json.dumps({'id':i,'title':d['title'],'content':c,'excerpt':d['excerpt']},ensure_ascii=False))
    body=' '.join(d['paras'])
    print(i,'words',wc(body),'excerpt',len(d['excerpt']),'lead words',len(re.sub(r'<[^>]+>','',d['paras'][0]).split()))
