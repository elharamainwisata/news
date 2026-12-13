import json,re
title="Verifikasi Paspor Haji 2027 Berjalan, Nomor Paspor Jadi Pengendali Data Pelunasan dan Visa"
excerpt="Kemenhaj sedang memverifikasi paspor calon jemaah haji 2027. Nomor paspor dipakai untuk mengendalikan data pelunasan dan visa Arab Saudi, kata pejabat Kemenhaj."
paras=[
 '<strong>ELHARAMAIN NEWS</strong> – Menteri Haji dan Umrah Mochamad Irfan Yusuf menyebut verifikasi paspor calon jemaah haji 2027 sedang berlangsung bersama pelunasan biaya haji, Kamis (3/12/2026).',
 'Pernyataan itu disampaikan dalam <a href="https://haji.go.id/berita/kemenhaj-matangkan-persiapan-haji-2027-operasional-dimulai-10-april-1796292495423">Media Briefing di Kantor Kementerian Haji dan Umrah</a>, Jalan M.H. Thamrin, Jakarta. Gus Irfan, sapaan akrab sang menteri, menyebut tahapan yang berjalan saat ini meliputi pelunasan biaya haji, pelatihan petugas, dan verifikasi paspor.',
 'Tahap pertama pelunasan haji reguler berlangsung pada 10 November–10 Desember 2026, sedangkan tahap kedua dibuka pada 16–31 Desember 2026. Gus Irfan menyebut pelunasan masih berkisar 58 persen. Pemeriksaan istitaah kesehatan yang lebih ketat dan jemaah yang menunggu pasangan ikut memengaruhi prosesnya.',
 'Nomor paspor sudah menjadi acuan data sejak awal Januari 2026. Kemenhaj mensyaratkan nomor paspor jemaah haji khusus terisi dan tervalidasi sebelum Pengembalian Keuangan (PK) diajukan. Nomor itu merupakan “elemen penting dalam pengendalian antara pelunasan jemaah dengan data yang diinput ke dalam sistem visa Pemerintah Arab Saudi”, kata Direktur Pelayanan Haji Khusus Tuti Rianingrum.',
 'Pada 28 April 2026, Kemenhaj menyampaikan rencana memperkuat pengawasan lewat teknologi dan integrasi data. Salah satu langkahnya adalah mencocokkan nomor paspor pada data visa E-Hajj dari Arab Saudi dengan data pelunasan di dalam negeri, untuk mendeteksi ketidaksesuaian data secara lebih akurat.',
 'Paspor juga muncul di tahap keberangkatan. Pada 21 April 2026, 391 jemaah kloter pertama Embarkasi Jakarta-Pondok Gede menerima Kartu Nusuk di Asrama Haji Pondok Gede, Jakarta Timur. Di embarkasi yang sama mereka menjalani pemeriksaan kesehatan, menerima gelang identitas dan paspor, serta menerima living cost 750 riyal.',
 '“Ini merupakan kali pertama Kartu Nusuk dibagikan kepada jemaah sejak di embarkasi. Dengan demikian, setibanya di Arab Saudi, jemaah sudah siap mengakses berbagai layanan,” kata Ketua PPIH Embarkasi Jakarta-Pondok Gede Sugito.',
 'Dengan nomor paspor menjadi pengait data pelunasan dan visa, verifikasi paspor yang sedang berjalan menjadi tahap yang perlu diikuti calon jemaah sebelum tahap kedua pelunasan haji reguler dibuka pada 16 Desember 2026.',
]
cta='<em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em>'
blocks=["<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->"%p for p in paras+[cta]]
content="\n\n".join(blocks)
json.dump({"id":21435,"title":title,"content":content,"excerpt":excerpt},open('payload-21435.json','w'),ensure_ascii=False)
txt=re.sub(r'<[^>]+>','',"\n".join(paras))
print(len(excerpt),len(txt.split()),len((" ".join(paras+[re.sub('<[^>]+>','',cta)])).split()))
