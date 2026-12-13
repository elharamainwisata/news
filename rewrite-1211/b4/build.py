import json, sys, re, os
CTA = '<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'

def blocks(paras):
    out=[]
    for p in paras:
        out.append('<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->' % p)
    out.append(CTA)
    return '\n\n'.join(out)

A = {}

A[22251] = dict(
title='Arab Saudi Teken MoU Perlindungan Hak Jemaah Haji dan Umrah',
excerpt='Kejaksaan Umum dan Kementerian Haji dan Umrah Arab Saudi meneken MoU di Riyadh, 3 Desember 2026, mencakup edukasi hak jemaah, data, pelatihan, dan riset.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Kejaksaan Umum (Public Prosecution) dan Kementerian Haji dan Umrah Arab Saudi menandatangani nota kesepahaman untuk melindungi hak jemaah haji dan umrah di Riyadh, Kamis (3/12/2026).',
'Penandatanganan, yang bertepatan dengan 23 Jumadilakhir 1448 H, berlangsung di kantor pusat Kejaksaan Umum. Hadir sebagai saksi Jaksa Agung sekaligus Ketua Dewan Kejaksaan Dr. Khalid bin Mohammed Al-Yousef dan Menteri Haji dan Umrah Arab Saudi Tawfiq Al-Rabiah.',
'Kedua lembaga sepakat memadukan kemampuan dan keahlian mereka untuk melindungi hak jemaah serta mencegah pelanggaran dalam layanan haji dan umrah. Kerja sama dijalankan sesuai kewenangan hukum masing-masing, demikian <a href="https://www.spa.gov.sa/en/N2742554">pernyataan resmi</a> yang dirilis di hari yang sama.',
'Kerja sama itu mencakup program kesadaran multibahasa agar jemaah mengetahui hak-haknya, penjajakan integrasi dan konektivitas teknis antarsistem, serta pertukaran laporan dan informasi menurut kewenangan dan kebutuhan tiap lembaga.',
'Nota kesepahaman itu juga memuat program pelatihan dan lokakarya bersama. Kedua pihak akan menggelar studi dan riset untuk menganalisis indikator serta pola pelanggaran yang berkaitan dengan layanan haji dan umrah.',
'Bagi Kejaksaan Umum, kesepakatan ini bagian dari upaya memperkuat koordinasi perlindungan hak jemaah. Isinya menegaskan peran dan tanggung jawab masing-masing, memudahkan koordinasi dengan Kementerian Haji dan Umrah serta pihak terkait, dan mendukung penyusunan langkah pencegahan beserta mekanisme koordinasinya demi memperbaiki pengalaman jemaah.',
'Pernyataan resmi belum merinci jadwal dan bahasa yang dipakai dalam program kesadaran hak tersebut. Jemaah dapat memantau pengumuman kedua lembaga untuk mengetahui materinya.',
])

A[22253] = dict(
title='Kemenhaj: 1.499 dari 3.634 Travel Umrah Punya Catatan, Calon Jemaah Diminta Cek Izin',
excerpt='Kemenhaj mencatat 1.499 dari 3.634 penyelenggara umrah memiliki catatan pemeriksaan. Calon jemaah diminta memastikan izin travel dan waspada harga murah.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Kementerian Haji dan Umrah (Kemenhaj) menemukan 1.499 dari 3.634 penyelenggara perjalanan ibadah umrah (PPIU) memiliki catatan pemeriksaan, sehingga calon jemaah diminta memastikan izin travel sebelum membayar.',
'Menteri Haji dan Umrah Mochamad Irfan Yusuf, yang akrab disapa Gus Irfan, menyampaikan hasil verifikasi itu di Asrama Haji Kelas I Jakarta, Minggu (29/11/2026). Sebanyak 2.135 PPIU atau 58,75 persen tidak memiliki catatan, sedangkan 1.499 PPIU atau 41,25 persen punya. Pemeriksaan memakai 18 variabel, mencakup akreditasi, masa berlaku bank garansi, status pemblokiran, aktivitas operasional, pengaduan masyarakat, dan proses hukum.',
'Temuannya meliputi 149 PPIU yang sudah diblokir Kementerian Agama dan 9 oleh Kemenhaj. Sebanyak 269 PPIU hanya menjual akses SISKOPATUH, 39 tercatat menelantarkan jemaah, dan 115 menjual paket di bawah harga referensi. Gus Irfan menegaskan catatan tersebut tidak otomatis berarti pelanggaran terbukti; setiap temuan ditindaklanjuti sesuai kategorinya.',
'“Jangan mudah tergiur harga murah atau janji keberangkatan cepat. Pastikan penyelenggaranya berizin dan layanannya jelas,” kata Gus Irfan.',
'Pada 1 Desember 2026, Wamenhaj Dahnil Anzar Simanjuntak menjelaskan akar masalah penipuan umrah. Menurut dia, dana jemaah selama ini disetor langsung dan bercampur di rekening operasional travel tanpa pengawasan, sehingga rawan dipakai untuk keperluan lain.',
'Kemenhaj merancang rekening penampungan atau escrow account. Jemaah menyetor ke rekening atas nama PPIU yang dananya tidak bisa ditarik langsung, dan pencairan dilakukan bertahap: sebagian saat jemaah berangkat, sisanya setelah jemaah kembali ke Indonesia. “Dengan escrow account, travel tidak bisa lagi menggunakan dana jemaah secara sembarangan dan uangnya mudah dilacak,” ujar Wamenhaj Dahnil Anzar Simanjuntak.',
'Selama masa transisi, Kemenhaj menaikkan bank garansi PPIU dari Rp100 juta menjadi Rp1 miliar dan menyusun pedoman harga referensi agar masyarakat waspada pada paket di bawah harga wajar.',
'Soal batas harga, Direktur Bina Umrah dan Haji Khusus Akhmad Fauzin menyebut pada 29 September 2026 bahwa harga terendah saat ini sekitar Rp27 juta, dan meminta calon jemaah memeriksa perizinan serta masa aktif travel. “Kalau kurang berarti otomatis harus dicurigai masyarakat,” katanya.',
'Calon jemaah dapat mengecek rekam jejak travel lewat hotline pengaduan Kemenhaj di 0811 888 5888 sebelum menyetorkan uang. Rincian <a href="https://haji.go.id/berita/menhaj-1499-ppiu-memiliki-catatan-verifikasi-pengawasan-diperketat-untuk-lindungi-jemaah-umrah-1795961002579">hasil verifikasi PPIU</a> tersedia di laman resmi Kemenhaj.',
])

A[22259] = dict(
title='Harga Umrah Terendah Sekitar Rp27 Juta Menurut Kemenhaj, OJK Jelaskan Tabungan Umrah Syariah',
excerpt='Kemenhaj menyebut harga umrah terendah sekitar Rp27 juta. OJK menyarankan tabungan umrah syariah terpisah dan travel berizin. Berikut cara menghitung setoran.',
paras=[
'<strong>ELHARAMAIN NEWS</strong> – Biaya umrah paling rendah saat ini sekitar Rp27 juta, kata Direktur Bina Umrah dan Haji Khusus Kementerian Haji dan Umrah (Kemenhaj) Akhmad Fauzin pada 29 September 2026.',
'Batas bawah itu berlaku bagi travel dan siapa saja yang menyelenggarakan umrah, termasuk umrah mandiri, ujarnya. Kemenhaj berencana mengaturnya dalam regulasi, dan paket yang lebih murah “harus dicurigai masyarakat”. Dalam rilis Kemenhaj yang sama, perputaran dana umrah dihitung dengan asumsi biaya Rp30 juta per jemaah.',
'Sebagai hitungan sederhana, biaya Rp30 juta yang ditabung selama 24 bulan berarti setoran sekitar Rp1,25 juta per bulan.',
'Otoritas Jasa Keuangan (OJK) dalam artikel edukasi di laman Sikapi Uangmu, 5 Maret 2026, menjelaskan <a href="https://sikapiuangmu.ojk.go.id/FrontEnd/CMS/Article/40935">tabungan umrah</a> sebagai produk perbankan syariah yang memakai akad wadiah (titipan) atau mudharabah (bagi hasil). Setoran bisa rutin maupun fleksibel sesuai kemampuan, dan dananya dipakai setelah target biaya tercapai. Rekening khusus ini membantu memisahkan dana ibadah dari tabungan umum.',
'OJK menyebut beberapa bank menyediakan fitur autodebet agar setoran berjalan otomatis tiap bulan. Lembaga yang dipilih, kata OJK, harus terdaftar dan diawasi otoritas yang berwenang. Saat membuka rekening, nasabah biasanya menerima penjelasan tentang setoran awal, akad, biaya administrasi, dan mekanisme setoran.',
'Setelah dana cukup, menurut OJK, nasabah berkoordinasi dengan penyelenggara perjalanan ibadah yang berizin untuk menentukan jadwal dan paket keberangkatan.',
'Soal izin, Menteri Haji dan Umrah Mochamad Irfan Yusuf, yang akrab disapa Gus Irfan, menyampaikan pada 29 November 2026 bahwa 1.499 dari 3.634 penyelenggara perjalanan ibadah umrah (PPIU) memiliki catatan pemeriksaan. Gus Irfan meminta masyarakat tidak mudah tergiur harga murah dan memastikan penyelenggara berizin.',
'Sebelum menyetor ke travel, calon jemaah dapat mengecek perizinan dan masa aktifnya lewat hotline pengaduan Kemenhaj di 0811 888 5888.',
])

if __name__=='__main__':
    for id_,a in A.items():
        content=blocks(a['paras'])
        text=re.sub(r'<[^>]+>',' ',' '.join(a['paras']))
        wc=len(text.split())
        ex=len(a['excerpt'])
        print(id_,'words(body, no CTA)=',wc,'excerpt chars=',ex,'title=',a['title'])
        lead=re.sub(r'<[^>]+>','',a['paras'][0]).replace('ELHARAMAIN NEWS – ','')
        print('  lead words',len(lead.split()))
        json.dump({'id':id_,'title':a['title'],'content':content,'excerpt':a['excerpt']},open(f'/home/khaeruddien/elharamain-news/rewrite-1211/b4/new-{id_}.json','w'),ensure_ascii=False)
