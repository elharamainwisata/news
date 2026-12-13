import json,re,html,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).parent;root=p.parent
source='https://haj.gov.sa/en/E-Services/Services-Guide'
cta='Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.'
data=[('hotel',32,'Pesan Hotel Makkah dan Madinah lewat Nusuk, Periksa Kamar serta Rincian sebelum Bayar','Panduan resmi Nusuk memuat alur pemesanan hotel di Makkah dan Madinah, dari memilih kamar hingga meninjau rincian sebelum membayar untuk konfirmasi.', '''<strong>ELHARAMAIN NEWS</strong> – Nusuk menyediakan pemesanan hotel di Makkah dan Madinah melalui aplikasi. Panduan resmi Kementerian Haji dan Umrah Arab Saudi menjabarkan alurnya dari pengisian informasi penginapan sampai pembayaran untuk mengonfirmasi reservasi.

Layanan bernama <em>Hotel Booking</em> itu tercantum pada halaman 32 <a href="SOURCE">panduan layanan resmi Kemenhaj Saudi</a>, edisi September 2026. Ulasan per November 2026 ini merujuk pada isi dokumen tersebut, bukan pengumuman pembukaan layanan baru atau penawaran harga hotel tertentu.

Panduan menyebut pilihan akomodasi mencakup hotel berbiaya terjangkau hingga hotel mewah. Pengguna dapat memilih layanan tambahan. Dokumen juga menjelaskan adanya akses untuk melihat rincian reservasi, mengubah pemesanan, atau membatalkannya, tanpa merinci ketentuan masing-masing hotel.

Untuk memulai, pengguna masuk ke aplikasi Nusuk memakai akunnya. Sesuai urutan dalam panduan, layanan hotel dibuka melalui bagian layanan dan pilihan <em>Transportations</em>, kemudian <em>Hotel Booking</em>. Nama kelompok menu tersebut mengikuti dokumen, bukan hasil pengujian langsung pada seluruh versi aplikasi.

Pengguna berikutnya mengisi informasi penginapan. Setelah itu, aplikasi menampilkan daftar hotel untuk dipilih. Kamar dipilih berdasarkan pilihan yang tersedia, lalu pemesanan dapat disesuaikan dengan opsi tambahan sebelum pengguna mengisi informasi kontak.

Tahap peninjauan rincian ditempatkan sebelum pembayaran. Bagi calon jemaah, tahap ini dapat dipakai untuk mencocokkan kembali kebutuhan perjalanan dengan reservasi yang hendak dikonfirmasi. Periksa tujuan kota, kebutuhan kamar, dan informasi penginapan yang sudah dimasukkan sebelum melanjutkan transaksi.

Pembayaran menjadi langkah terakhir dalam alur yang ditulis kementerian untuk mengonfirmasi pemesanan. Panduan tidak memberikan daftar harga kamar, besaran uang muka, maupun promosi. Karena itu, keberadaan layanan hotel tidak dapat dibaca sebagai jaminan suatu tarif berlaku untuk seluruh tanggal kedatangan.

Dokumen menyebut pengguna bisa mengubah atau membatalkan reservasi, tetapi tidak menjelaskan apakah setiap pembatalan mendapat pengembalian penuh. Artikel ini tidak menyatakan semua kamar dapat dibatalkan tanpa biaya. Calon pemesan perlu membaca ketentuan yang muncul pada pilihan akomodasinya sendiri sebelum menyetujui pembayaran.

Bagi jemaah yang sudah memiliki hotel dalam paket umrah, periksa kembali rincian paket bersama penyelenggara sebelum membuat reservasi terpisah. Saran redaksi ini bertujuan mencegah pemesanan ganda, bukan syarat tambahan yang ditetapkan Nusuk dalam panduan layanan hotel.

Ulasan layanan ini berbeda dari pembahasan <a href="https://news.elharamainwisata.com/?p=19375">salat di hotel Makkah</a> yang menyangkut persoalan fikih. Fitur reservasi berkaitan dengan penginapan, bukan penjelasan tentang hukum salat atau penetapan jarak hotel dari Masjidil Haram dan Masjid Nabawi.

Hingga naskah ini disusun, halaman panduan yang dibaca tidak mencantumkan daftar hotel yang tersedia saat ini, jarak setiap hotel, atau jatah kamar pada tanggal tertentu. Ketersediaan aktual perlu dilihat ketika melakukan pencarian. Jangan menyamakan pilihan yang dijelaskan dalam dokumen dengan kepastian kamar masih tersedia.

Bagi calon jemaah umrah, simpan rincian reservasi setelah transaksi terkonfirmasi dan cocokkan dengan rencana perjalanan. Apabila istilah atau ketentuan pemesanan belum dipahami, mintalah penjelasan sebelum membayar. Jadwal masuk dan keluar penginapan sebaiknya dibicarakan bersama pendamping agar selaras dengan perjalanan antarkota.'''),
('companions',41,'Kelola Pendamping Umrah di Nusuk, Panduan Resmi Jelaskan Menu Family and Friends','Nusuk menyediakan pengelolaan pendamping melalui Family and Friends, dengan pilihan menambahkan lewat Nusuk ID, kontak, atau tanggungan di Absher.', '''<strong>ELHARAMAIN NEWS</strong> – Nusuk memiliki layanan untuk menambahkan pendamping dan menghubungkannya dengan pengguna. Fitur ini membantu pengaturan informasi pendamping serta pemantauan reservasi dalam perjalanan bersama, sebagaimana dijelaskan panduan Kementerian Haji dan Umrah Arab Saudi.

Penjelasan itu terdapat pada halaman 41 <a href="SOURCE">panduan layanan resmi Kemenhaj Saudi</a> edisi September 2026. Dokumen memakai nama <em>Companion Management</em> untuk layanan pengelolaan pendamping. Ulasan per November 2026 ini membahas fungsi yang tertulis, bukan mengumumkan fitur baru diluncurkan hari ini.

Kementerian menjelaskan bahwa layanan tersebut disediakan sepenuhnya secara daring. Pengguna dapat menambahkan pendamping, menghubungkan mereka dengan akunnya, menata informasi, dan memantau reservasi. Tujuan yang disebut dalam dokumen ialah membantu koordinasi serta memudahkan pengelolaan perjalanan kelompok.

Langkah awalnya adalah masuk ke aplikasi Nusuk. Pengguna kemudian membuka menu utama untuk mengakses layanan. Dari sana, panduan mengarahkan pengguna ke layanan <em>Family and Friends</em>, sebelum melakukan penambahan pendamping melalui pilihan yang tersedia.

Tiga cara penambahan disebut dalam dokumen, yakni menggunakan <em>Nusuk ID</em>, kontak, atau data tanggungan pada platform Absher. Ketiganya merupakan alternatif yang ditulis dalam panduan. Dokumen tidak menyatakan bahwa seluruh pengguna harus mempunyai tanggungan di Absher untuk memakai layanan pendamping.

Bagi calon jemaah Indonesia, perbedaan pilihan tersebut perlu dibaca sesuai data yang dimiliki masing-masing pengguna. Jangan menganggap salah satu jalur pasti tersedia bagi semua akun. Bila pilihan yang muncul berbeda, cocokkan kembali informasi akun dan mintalah bantuan melalui layanan resmi yang tersedia.

Syarat yang disebut pada halaman itu adalah masuk ke aplikasi Nusuk. Bagian informasi yang diperlukan menyebut data pendamping. Panduan tidak memerinci daftar isian identitas pada setiap layar, sehingga artikel ini tidak menambahkan persyaratan dokumen atau format nomor yang tidak tertulis.

Pengelolaan pendamping juga tidak boleh ditafsirkan sebagai kepastian memperoleh izin ibadah secara otomatis. Halaman yang dibaca menjelaskan penataan informasi dan pemantauan reservasi, bukan pemberian jatah izin. Status reservasi tetap perlu diperiksa sesuai layanan yang hendak digunakan pengguna dan pendampingnya.

Untuk perjalanan keluarga, redaksi menyarankan agar data yang akan ditambahkan dicocokkan bersama pemiliknya terlebih dahulu. Saran ini merupakan langkah praktis menjaga ketelitian, bukan klaim bahwa aplikasi menerapkan pemeriksaan tertentu yang tidak dijelaskan panduan. Hindari membagikan informasi pribadi kepada pihak yang tidak berkepentingan.

Pembahasan ini berbeda dari <a href="https://news.elharamainwisata.com/?p=19229">ketentuan pendamping jemaah cadangan haji khusus Indonesia</a>. Menu aplikasi Nusuk tidak menggantikan regulasi Indonesia mengenai penggabungan atau pendampingan calon jemaah haji. Keduanya mempunyai ruang pengaturan yang berbeda dan tidak dapat disamakan hanya karena memakai kata pendamping.

Hingga berita ini disusun, halaman panduan tidak mencantumkan jumlah maksimum pendamping, batas usia, ataupun jaminan reservasi kelompok selalu mendapat waktu yang sama. Artikel ini tidak menetapkan angka dan jaminan tersebut. Periksa ketentuan pada layanan terkait sebelum menyusun jadwal ibadah bersama keluarga.

Bagi jemaah umrah yang bepergian bersama keluarga, pastikan siapa yang membantu memeriksa reservasi dan siapa yang menyimpan informasi perjalanan. Periksa kembali data pendamping sebelum berangkat dari penginapan. Bila ada perbedaan informasi, selesaikan dengan bantuan pembimbing sebelum rombongan bergerak menuju lokasi ibadah.'''),
('certificate',37,'Nusuk Sediakan Sertifikat Umrah dan Ziarah Raudhah, Panduan Mencantumkan Syarat Izin Aktif','Panduan Kemenhaj Saudi menjelaskan penerbitan sertifikat melalui Nusuk untuk umrah dan ziarah Raudhah, dengan akun serta izin yang masih berlaku.', '''<strong>ELHARAMAIN NEWS</strong> – Nusuk menyediakan layanan penerbitan sertifikat untuk penyelesaian haji, umrah, atau ziarah Raudhah. Panduan resmi Kementerian Haji dan Umrah Arab Saudi mencantumkan akun Nusuk aktif dan izin yang berlaku sebagai informasi yang diperlukan untuk mengaksesnya.

Layanan bernama <em>Certificate Issuance</em> itu dijelaskan pada halaman 37 <a href="SOURCE">panduan layanan resmi Kemenhaj Saudi</a> edisi September 2026. Artikel ini mengulas bagian yang berkaitan dengan umrah dan ziarah Raudhah, sebagaimana tertulis di dokumen, bukan membuka jalur pendaftaran haji bagi jemaah Indonesia.

Panduan menyebut fungsi layanan tersebut untuk menerbitkan sertifikat penyelesaian kegiatan yang dipilih. Dokumen menempatkannya sebagai salah satu layanan elektronik Nusuk. Ulasan per November 2026 ini tidak menyebutnya sebagai layanan yang baru diluncurkan atau aturan tambahan untuk sahnya suatu ibadah.

Alur yang tertulis dimulai dengan masuk ke aplikasi Nusuk. Pengguna kemudian membuka halaman layanan yang sesuai, yaitu haji, umrah, atau Raudhah. Sesudah itu, pengguna mengakses layanan penerbitan sertifikat dan menyelesaikan permintaan melalui tahapan yang disediakan.

Bagian persyaratan mencantumkan masuk ke aplikasi dan memiliki izin aktif. Bagian informasi yang diperlukan menegaskan adanya akun Nusuk aktif serta izin yang masih berlaku. Karena itu, pembaca tidak sebaiknya menyimpulkan sertifikat dapat diminta hanya dengan mengunduh aplikasi tanpa memeriksa status akunnya.

Istilah izin aktif dalam panduan perlu dibaca sesuai layanan yang digunakan. Artikel ini tidak menambah ketentuan masa berlaku atau tenggat penerbitan sertifikat. Halaman yang dibaca tidak memberikan uraian tentang berapa jam setelah kegiatan permintaan dapat diajukan maupun berapa lama hasilnya diterbitkan.

Penerbitan sertifikat juga berbeda dari pemesanan izin kunjungan. Dokumen menyebut sertifikat untuk penyelesaian kegiatan, bukan pengganti izin masuk. Bagi jemaah yang merencanakan ziarah Raudhah, jangan menggunakan penjelasan mengenai sertifikat sebagai dasar untuk datang tanpa memastikan izin dan jadwal yang sesuai.

Redaksi menyarankan pengguna mencocokkan kegiatan yang dipilih sebelum menyelesaikan permintaan. Bila hendak mengakses sertifikat umrah, buka bagian layanan yang relevan dengan umrah. Saran ketelitian ini mengikuti pemisahan halaman layanan dalam panduan, bukan klaim bahwa semua jenis sertifikat mempunyai rincian identik.

Artikel ini tidak memuat contoh bentuk sertifikat karena dokumen yang dibaca tidak menampilkan hasil penerbitannya. Nama, nomor, bahasa, ukuran berkas, serta cara mengunduh tidak dijelaskan pada halaman tersebut. Grafis pendamping naskah merupakan cuplikan panduan kementerian, bukan sertifikat resmi milik seorang jemaah.

Calon jemaah juga perlu membedakan sertifikat layanan dengan panduan ibadah. Untuk memahami tahapan pelaksanaan, pembaca dapat melihat ulasan <a href="https://news.elharamainwisata.com/?p=19593">panduan umrah pada laman Nusuk</a>. Keberadaan dokumen elektronik tidak menggantikan kebutuhan memahami rangkaian ibadah dan mengikuti arahan pembimbing.

Hingga naskah ini disusun, panduan yang dibaca tidak menjelaskan mekanisme koreksi apabila data sertifikat berbeda dari data pengguna. Artikel ini tidak menjanjikan perbaikan otomatis maupun waktu penyelesaiannya. Apabila menemui perbedaan data, gunakan bantuan resmi yang tersedia sebelum menyebarkan atau mencetak dokumen tersebut.

Bagi jemaah umrah, periksa akun dan izin pada layanan terkait sebelum mencoba penerbitan sertifikat. Simpan informasi perjalanan secara tertib dan hindari menyerahkan akses akun kepada pihak yang tidak dikenal. Mintalah pendampingan pembimbing bila menu yang tampil atau persyaratan pada aplikasi belum dipahami.''')]
for key,page,title,excerpt,body in data:
 body=body.replace('SOURCE',source);paras=body.split('\n\n');content='\n\n'.join('<!-- wp:paragraph --><p>'+s+'</p><!-- /wp:paragraph -->' for s in paras+['<em>'+cta+'</em>'])
 obj={'title':title,'excerpt':excerpt,'content':content,'status':'draft','categories':[29],'tags':[34,135,1272,218]}
 (p/(key+'-payload.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2));(p/(key+'.html')).write_text('<h1>'+title+'</h1>'+content)
 subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-scale-to','1600','-png','-singlefile',str(root/'research/services-guide-live.pdf'),str(p/(key+'-source'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 im=Image.new('RGB',(1600,900),'#0B2D54');d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';f=lambda n:ImageFont.truetype(font,n)
 d.text((65,45),'ELHARAMAIN NEWS | ULASAN LAYANAN NUSUK',font=f(25),fill='#67d3d0')
 labels={'hotel':['Pemesanan Hotel','Makkah dan Madinah'],'companions':['Family and Friends','Kelola data pendamping'],'certificate':['Penerbitan Sertifikat','Umrah dan ziarah Raudhah']}
 for n,s in enumerate(labels[key]):d.text((65,160+n*70),s,font=f(40),fill='white')
 d.text((65,380),'Cuplikan dokumen resmi',font=f(27),fill='white');d.text((65,425),'BUKAN tampilan aplikasi',font=f(24),fill='#67d3d0');d.text((65,670),'Services Guide, September 2026',font=f(23),fill='white');d.text((65,710),f'Halaman PDF {page} | Kemenhaj Saudi',font=f(22),fill='white')
 doc=Image.open(p/(key+'-source.png')).convert('RGB');doc.thumbnail((770,740));im.paste(doc,(810+(770-doc.width)//2,90));im.save(p/(key+'-media.jpg'),quality=94)
 print(key,'words',len(re.sub('<[^>]+>',' ',content).split()),'excerpt',len(excerpt))
(p/'source-pages.json').write_text(json.dumps([{'key':k,'pdf_page':n,'source':source,'edition':'September 2026','checked':'29 November 2026','facts':'research/services-guide.txt dan PDF primer dibaca; bukan uji aplikasi'} for k,n,*_ in data],indent=2))
