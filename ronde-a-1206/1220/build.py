import json
D='/home/khaeruddien/elharamain-news/ronde-a-1206/1220'
S='https://haji.go.id/berita/menhaj-potensi-ekonomi-jemaah-haji-dan-umrah-harus-bermanfaat-bagi-indonesia-1796444221258'
L1='https://news.elharamainwisata.com/menteri-investasi-saudi-kunjungi-indonesia-hadiri-new-asia-forum-di-bali-3-4-desember/'
L2='https://news.elharamainwisata.com/menhaj-pertemukan-13-produsen-ri-dengan-importir-saudi-di-jeddah-konsistensi-mutu-jadi-syarat/'
P=[
'<strong>ELHARAMAIN NEWS</strong> – Menteri Haji dan Umrah RI Mochamad Irfan Yusuf ingin kegiatan ekonomi dari penyelenggaraan haji dan umrah ikut menguntungkan Indonesia. Hal itu menjadi salah satu pokok bahasannya dengan Menteri Investasi Arab Saudi Fahad bin Abduljalil Al-Saif dan Duta Besar Arab Saudi untuk Indonesia Faisal bin Abdullah H. Amodi di Bali, Jumat (4/12/2026).',
f'Pemerintah mendorong penguatan ekosistem ekonomi haji dan umrah lewat kerja sama investasi kedua negara, <a href="{S}">sebagaimana disampaikan dalam rilis resmi Kementerian Haji dan Umrah</a>. Banyaknya jemaah Indonesia setiap tahun dinilai membuka peluang untuk meningkatkan mutu pelayanan ibadah sekaligus memperluas manfaat ekonomi bagi masyarakat dan pelaku usaha nasional.',
'“Jemaah kita jumlahnya sangat besar. Ini bukan hanya potensi dalam penyelenggaraan ibadah dan pelayanan di Tanah Suci, tetapi juga peluang ekonomi yang harus kita kelola dengan baik. Kita ingin aktivitas ekonomi yang tumbuh dari penyelenggaraan haji dan umrah juga memberikan manfaat nyata bagi perekonomian Indonesia,” ujar Irfan.',
'Menurut dia, ekosistem tersebut dapat diperkuat dengan mengoptimalkan rantai pasok kebutuhan jemaah, mencakup konsumsi, akomodasi, transportasi, serta produk dan layanan pendukung lain. Pengusaha nasional, termasuk pelaku usaha mikro, kecil, dan menengah (UMKM), diharapkan terlibat lebih jauh agar lebih banyak produk unggulan Indonesia terpakai untuk keperluan jemaah, baik di Tanah Air maupun di Arab Saudi.',
'“Kita tidak ingin hanya menjadi pasar. Kita juga ingin menjadi bagian dari ekosistem ekonomi haji dan umrah. Produk Indonesia, pelaku usaha kita, termasuk UMKM, harus memiliki kesempatan untuk mengambil peran. Dengan begitu, penyelenggaraan haji dan umrah juga dapat menjadi penggerak ekonomi nasional,” katanya.',
'Irfan menambahkan, langkah itu tidak dimaksudkan untuk mengurangi peran dan kontribusi ekonomi Arab Saudi. Yang dituju adalah hubungan setara yang menguntungkan kedua pihak. Investasi dipandang sebagai salah satu alat penting untuk mencapainya, dengan harapan keterlibatan pemerintah, penanam modal, dan pengusaha dari dua negara menghasilkan usaha baru yang berumur panjang serta pasokan yang lebih kokoh.',
f'Al-Saif berada di Bali dalam rangkaian <a href="{L1}">kunjungan resmi ke Indonesia</a>. Dalam forum diskusi investasi properti Arab Saudi di Nusa Dua, Kamis (3/12/2026), ia mengajak investor Indonesia menjajaki peluang properti di Makkah dan Madinah, antara lain hotel, hunian, serta fasilitas dan layanan pendukung bagi jemaah dan pengunjung, menurut laporan Antara.',
'Sektor haji dan umrah juga muncul dalam pertemuan Al-Saif dengan Menteri Koordinator Bidang Perekonomian Airlangga Hartarto. Antara melaporkan kedua pihak membahas peluang kerja sama infrastruktur terkait haji, konektivitas, industri halal, kemitraan antarkawasan ekonomi khusus, dan energi. Airlangga menyebut rata-rata 2 juta hingga 3 juta warga Indonesia menunaikan umrah setiap tahun, sehingga akomodasi dan transportasi perlu dikembangkan demi layanan serta kenyamanan jemaah.',
f'Di bidang pasokan barang, Kementerian Haji dan Umrah pada November lalu <a href="{L2}">mempertemukan 13 perusahaan dalam negeri</a> dengan importir Arab Saudi dan dua syarikah, yakni perusahaan penyedia layanan haji berizin. Saat itu Irfan menekankan bahwa akses pasar baru langkah awal. Produsen masih harus memenuhi standar Otoritas Makanan dan Obat Arab Saudi (SFDA), mengurus izin yang diperlukan dari Badan Pengawas Obat dan Makanan (BPOM), serta menjaga mutu dan kesinambungan pasokan.',
'Rilis tentang pertemuan Irfan dan Al-Saif tidak mencantumkan nilai investasi, proyek tertentu, ataupun dokumen kerja sama yang diteken. Bagi jemaah dan calon jemaah umrah maupun haji khusus, rilis itu juga tidak memuat perubahan biaya, jadwal, atau syarat keberangkatan.',
'<em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em>']
P[7]=P[7].replace('syarikah','<em>syarikah</em>')
P[8]=P[8].replace('dua syarikah','dua <em>syarikah</em>')
open(D+'/content.html','w').write('\n\n'.join(f'<!-- wp:paragraph --><p>{p}</p><!-- /wp:paragraph -->' for p in P)+'\n')
from PIL import Image
im=Image.open(D+'/raw/thumb.jpg').convert('RGB');w,h=im.size;ch=round(w*9/16)
im=im.crop((0,70,w,70+ch)).resize((1600,900),Image.LANCZOS);im.save(D+'/menhaj-delegasi-arab-saudi-bali.jpg',quality=82)
im.resize((1024,576)).save(D+'/raw/prev_final.jpg')
art={"slot":"1220","category":23,
"title":"Menhaj Temui Menteri Investasi Saudi: Ekonomi Haji-Umrah Harus Bermanfaat bagi Indonesia",
"excerpt":"Menhaj Irfan Yusuf membahas ekosistem ekonomi haji dan umrah bersama Menteri Investasi Saudi di Bali, termasuk peluang UMKM masuk rantai pasok jemaah.",
"tags":[34,984,755,768,624],"content_file":"content.html",
"images":{"1":{"file":"menhaj-delegasi-arab-saudi-bali.jpg","alt":"Pria berjas abu-abu dan berpeci berfoto bersama tiga pria berbusana khas Arab Saudi, foto rilis Kemenhaj tentang pertemuan di Bali","caption":"Foto: Kementerian Haji dan Umrah RI","seen":"Empat pria berdiri berjajar di taman: satu berjas abu-abu dan berpeci, tiga bergamis dan bersorban khas Saudi (satu berjubah hitam).","evidence":"thumbnail rilis haji.go.id: https://haji.go.id/uploads/general/b3763bbb-623e-4302-bbc3-86de1aa70867-1796444221246.jpg"}},
"sensitive":False,"topic_type":"LAIN","word_count":0,
"sources":[S,"https://en.antaranews.com/news/447407","https://en.antaranews.com/news/447503","https://en.antaranews.com/news/441815"],
"notes":"Cadangan Kemenag/halal tidak dipakai (calon utama lolos). Sudut beda dari 20972 Kaltim dan 20588 (kedatangan Al-Saif). Wajah di foto tidak diidentifikasi per orang."}
json.dump(art,open(D+'/article.json','w'),ensure_ascii=False,indent=1)
