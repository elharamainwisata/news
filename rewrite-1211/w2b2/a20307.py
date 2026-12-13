from build import *
I=20307
im=images(I)
title="Masjid Putra Putrajaya Berhias Granit Merah Muda, Menaranya Setinggi 116 Meter"
excerpt="Masjid Putra di Putrajaya berhias granit merah muda dengan menara 116 meter, dinamai dari perdana menteri pertama Malaysia, Tunku Abdul Rahman Putra Al-Haj."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Masjid Putra di Putrajaya, Malaysia, berhias granit merah muda dan menara setinggi 116 meter, selesai dibangun dan diserahkan kepada Jabatan Kemajuan Islam Malaysia pada 1 September 1999."),
para("Masjid ini dinamai sesuai nama Perdana Menteri pertama Malaysia, Tunku Abdul Rahman Putra Al-Haj. Letaknya bersebelahan dengan Dataran Putra dan menghadap Tasik Putrajaya, danau buatan di pusat pemerintahan Malaysia."),
para("Pembangunan dimulai pada Juni 1997. Arsiteknya Dato' Dr Nik Mohamad Mahmood dari Senireka Group, dengan biaya sekitar 250 juta ringgit. Kawasan masjid seluas 1,37 hektare, terhitung dari gerbang utama hingga bangunan masjid, sedangkan Dataran Putra dan pasar di sekitarnya tidak termasuk."),
bj(21249),
im[0],
para("Rancangannya memadukan dua konsep, yakni gaya Timur Tengah dan arsitektur tradisional Melayu. Bangunan ini berlandaskan seni bina Islam Persia dari zaman Safawi, dengan granit berwarna mawar sebagai bahan utama yang memberi kesan merah muda pada kubah dan dindingnya."),
para("Menara setinggi 116 meter berbentuk bintang berujung delapan menjadi penanda yang paling mudah dikenali dari kejauhan. Di dalam kompleks, galeri pameran memperkenalkan perkembangan Islam dan warisan budayanya kepada pengunjung."),
para("Dewan salat utama di lantai dasar menampung hingga 8.000 jemaah laki-laki dalam satu waktu. Dewan salat perempuan di lantai satu memuat 2.000 jemaah, sedangkan pelataran terbuka atau <em>sahn</em> menampung 1.000 jemaah. Ketiganya dipakai untuk salat berjemaah lima waktu dan berbagai kegiatan keagamaan."),
im[1],
para("Di lantai bawah tersedia auditorium berkapasitas 350 orang, bilik kuliah, perpustakaan, dan dewan makan yang memuat 250 orang. Fasilitas itu menopang program pengajian sepanjang tahun, termasuk pada akhir pekan."),
bj(19532),
para("Wisatawan Muslim Indonesia yang singgah di Putrajaya dapat menyesuaikan kunjungan dengan waktu salat dan menanyakan ketentuan kunjungan wisata langsung kepada pengelola masjid."),
cta(I),
]
body=[b for b in B[:-1]]
print('WORDS',words(body))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
print(len(excerpt))
