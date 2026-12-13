#!/usr/bin/env python3
"""Bangun content.html + meta.json untuk 11 artikel haji khusus dari PDF pimpinan (2 Des 2026).
Mini-markup per baris:  P teks | H judul-sub | UL a;;b | OL a;;b | T kepala1|kepala2;;sel|sel ;; ... | IMG1 | SRC teks
"""
import json, os, html, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
CTA = ('<!-- wp:paragraph --><p><em>Ingin berangkat haji plus atau umrah dengan bimbingan sesuai sunnah? '
       'Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui '
       '<a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp 0812-8729-2422</a> atau lihat '
       '<a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p><!-- /wp:paragraph -->')
LEAD = '<strong>ELHARAMAIN NEWS</strong> – '
L_HAJI = 'https://haji.go.id/berita/kemenhaj-perbarui-daftar-jemaah-haji-khusus-berhak-lunas-1448-h2027-m-pihk-diminta-segera-sosialisasikan-ke-jemaah-1795442639007'


def inline(s):
    # [teks](url) -> link ; selain itu escape aman (teks sudah bersih)
    out = []
    pos = 0
    for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)]+)\)', s):
        out.append(html.escape(s[pos:m.start()], quote=False))
        out.append(f'<a href="{m.group(2)}">{html.escape(m.group(1), quote=False)}</a>')
        pos = m.end()
    out.append(html.escape(s[pos:], quote=False))
    return ''.join(out)


def block(line):
    tag, _, rest = line.partition(' ')
    if tag == 'P':
        return f'<!-- wp:paragraph --><p>{inline(rest)}</p><!-- /wp:paragraph -->'
    if tag == 'LEAD':
        return f'<!-- wp:paragraph --><p>{LEAD}{inline(rest)}</p><!-- /wp:paragraph -->'
    if tag == 'H':
        return f'<!-- wp:heading --><h2 class="wp-block-heading">{inline(rest)}</h2><!-- /wp:heading -->'
    if tag in ('UL', 'OL'):
        items = ''.join(f'<!-- wp:list-item --><li>{inline(x.strip())}</li><!-- /wp:list-item -->' for x in rest.split(';;'))
        if tag == 'UL':
            return f'<!-- wp:list --><ul class="wp-block-list">{items}</ul><!-- /wp:list -->'
        return f'<!-- wp:list {{"ordered":true}} --><ol class="wp-block-list">{items}</ol><!-- /wp:list -->'
    if tag == 'T':
        rows = [r.split('|') for r in rest.split(';;')]
        head = ''.join(f'<th>{inline(c.strip())}</th>' for c in rows[0])
        body = ''.join('<tr>' + ''.join(f'<td>{inline(c.strip())}</td>' for c in r) + '</tr>' for r in rows[1:])
        return (f'<!-- wp:table --><figure class="wp-block-table"><table><thead><tr>{head}</tr></thead>'
                f'<tbody>{body}</tbody></table></figure><!-- /wp:table -->')
    if tag == 'IMG1':
        return '{{IMG1}}'
    if tag == 'SRC':
        return f'<!-- wp:paragraph --><p><em>Sumber: {inline(rest)}</em></p><!-- /wp:paragraph -->'
    raise ValueError(line)


A = {}

A['01'] = dict(
 title='Pelunasan Haji Khusus 2027 Tembus 63 Persen, 10.464 Jemaah Sudah Lunas',
 slug='pelunasan-haji-khusus-2027-tembus-63-persen',
 excerpt='Per 2 Desember 2026, 10.464 jemaah haji khusus sudah melunasi Bipih 2027 atau 63,1 persen kuota pelunasan. Tahap pertama ditutup 5 Desember 2026.',
 tags=[34, 36, 1992, 123, 476, 324],
 body='''LEAD Proses pelunasan Biaya Perjalanan Ibadah Haji (Bipih) Khusus musim 1448 H/2027 M terus melaju. Berdasarkan data Dashboard Pelunasan Haji Khusus Kementerian Haji dan Umrah RI per 2 Desember 2026, sebanyak 10.464 jemaah telah melunasi biaya hajinya, atau 63,1 persen dari kuota pelunasan sebanyak 16.573 kursi.
P Artinya, masih tersedia sekitar 6.109 kursi yang belum terisi menjelang berakhirnya tahap pertama pelunasan pada 5 Desember 2026.
H Laju pelunasan makin kencang
P Pelunasan dibuka 6 November 2026. Pada hari pertama hanya 4 jemaah yang melunasi. Angkanya melonjak pada pekan-pekan berikutnya, dengan rekor harian 986 jemaah pada 24 November 2026. Sepanjang November tercatat 9.492 jemaah melunasi, dan pada 1–2 Desember bertambah 972 jemaah lagi.
P Dalam enam hari kerja terakhir, rata-rata sekitar 800 jemaah per hari melakukan pelunasan. Jika laju ini bertahan, secara hitungan kasar sisa kuota berpotensi terisi sekitar pertengahan Desember, bertepatan dengan tahap kedua pelunasan.
IMG1
H BSI dan BMI jadi pilihan utama
P Dari sisi bank penerima setoran, Bank Syariah Indonesia (BSI) mencatat pelunasan terbanyak dengan 5.620 jemaah (53,7 persen), disusul Bank Muamalat (BMI) dengan 4.276 jemaah (40,9 persen). Sisanya tersebar di CIMB Niaga Syariah, Bank Mega Syariah, Bank Nano Syariah, OCBC NISP, Permata Syariah, Panin Dubai Syariah, dan Bank DKI.
H Jadwal yang perlu dicatat
UL Tahap pertama: 6 November – 5 Desember 2026;;Tahap kedua: 10–16 Desember 2026 (jika kuota belum terpenuhi);;Pengisian sisa kuota lanjutan dari jemaah cadangan sesuai urutan nomor porsi: paling lambat 7 Januari 2027
P Jadwal tersebut sesuai penjelasan resmi [Kementerian Haji dan Umrah RI]({L}) saat memperbarui daftar jemaah haji khusus berhak lunas 1448 H/2027 M.
P Bagi jemaah yang namanya sudah masuk daftar berhak lunas, jangan menunda. Pastikan pemeriksaan kesehatan selesai dan dana pelunasan sudah disiapkan sebelum batas waktu.
SRC Dashboard Pelunasan Haji Khusus 1448H, Kemenhaj RI (data 2 Desember 2026); Kompas; HIMPUH.'''.replace('{L}', L_HAJI))

A['02'] = dict(
 title='Jemaah Cadangan Justru Mendominasi, 55 Persen Pelunas Haji Khusus 2027 Berstatus Cadangan',
 slug='jemaah-cadangan-mendominasi-pelunas-haji-khusus-2027',
 excerpt='Dari 10.464 pelunas haji khusus 2027 per 2 Desember 2026, sebanyak 5.783 jemaah atau 55,3 persen berstatus cadangan. Peluang berangkat terbuka.',
 tags=[34, 36, 1992, 123, 476],
 body='''LEAD Ada fakta menarik dari proses pelunasan haji khusus tahun ini. Data Kemenhaj per 2 Desember 2026 menunjukkan, dari 10.464 jemaah yang sudah lunas, 5.783 jemaah (55,3 persen) berstatus cadangan. Sementara jemaah non-cadangan (urut porsi dan lansia) yang sudah lunas berjumlah 4.681 jemaah (44,7 persen).
P Ini menjadi kabar baik bagi Bapak dan Ibu yang masuk daftar cadangan: peluang berangkat di musim haji 2027 benar-benar terbuka.
H Mengapa cadangan disiapkan begitu besar?
P Untuk musim 1448 H, pemerintah memanggil total 33.240 calon jemaah untuk mengikuti proses pelunasan, terdiri dari jemaah kuota utama dan cadangan. Jumlah ini sekitar dua kali lipat kuota yang tersedia. Langkah ini diambil karena berdasarkan pengalaman tahun-tahun sebelumnya, tidak semua jemaah yang dipanggil melakukan pelunasan. Sebagian belum siap secara dana, kesehatan, atau dokumen.
P Hingga 2 Desember, baru 31,5 persen dari seluruh jemaah yang dipanggil sudah melunasi. Masih ada 22.776 jemaah yang tercatat belum lunas.
IMG1
H Siapa saja yang termasuk cadangan?
P Merujuk ketentuan yang beredar, jemaah kuota utama adalah pemilik nomor porsi sampai 3000875854 (diperkirakan mendaftar hingga Maret 2022). Adapun jemaah cadangan memiliki nomor porsi 3000875855 hingga 3000897709 (diperkirakan mendaftar Maret 2022 – Mei 2023).
H Yang perlu diingat
P Melunasi sebagai jemaah cadangan tidak otomatis menjamin keberangkatan tahun ini. Keberangkatan tetap bergantung pada sisa kuota dan penetapan pemerintah. Jemaah cadangan yang ikut melunasi juga diminta menandatangani surat pernyataan sukarela di atas materai. Namun, jemaah cadangan yang sudah lunas dan belum mendapat kuota tahun ini akan menjadi prioritas pada musim berikutnya, bersama jemaah urut porsi.
SRC Dashboard Pelunasan Haji Khusus 1448H, Kemenhaj RI (data 2 Desember 2026); Metro TV; afu.id.''')

A['03'] = dict(
 title='Ribuan Jemaah Belum Tes Kesehatan, Istithaah Jadi Kunci Pelunasan Haji Khusus 2027',
 slug='istithaah-kunci-pelunasan-haji-khusus-2027',
 excerpt='Per 2 Desember 2026, 20.138 dari 33.240 jemaah haji khusus yang dipanggil belum berstatus istithaah. Tanpa status itu, Bipih belum bisa dilunasi.',
 tags=[34, 36, 1992, 123, 476, 43],
 body='''LEAD Satu syarat yang kerap menjadi batu sandungan pelunasan haji adalah istithaah kesehatan, yaitu kemampuan secara kesehatan untuk melaksanakan ibadah haji. Tanpa status istithaah, jemaah tidak dapat melunasi Bipih.
P Data Kemenhaj per 2 Desember 2026 memperlihatkan gambaran yang patut diperhatikan:
T Status kesehatan|Sudah lunas|Belum lunas;;Istithaah|10.462|2.583;;Belum istithaah|–|20.138;;Tidak istithaah|2|55
P Dari 33.240 jemaah yang dipanggil, 20.138 jemaah (60,6 persen) belum berstatus istithaah. Sementara itu, ada 2.583 jemaah yang sudah dinyatakan istithaah namun belum melunasi.
IMG1
H Mengapa ini penting?
P Sisa kuota saat ini sekitar 6.109 kursi. Bahkan jika seluruh 2.583 jemaah yang sudah istithaah segera melunasi, masih ada lebih dari 3.500 kursi yang hanya bisa diisi oleh jemaah yang menyelesaikan pemeriksaan kesehatannya. Dengan kata lain, siapa yang lebih cepat menyelesaikan tes kesehatan, dialah yang lebih cepat bisa melunasi.
P Pemerintah juga menetapkan batas akhir. Menurut [Kementerian Haji dan Umrah RI]({L}), sisa kuota setelah tahap kedua diisi jemaah cadangan sesuai urutan nomor porsi berikutnya paling lambat 7 Januari 2027. Calon jemaah haji khusus yang belum lunas hingga batas itu berisiko tidak masuk kuota keberangkatan, dan kursinya akan diisi jemaah cadangan berikutnya.
H Langkah yang disarankan
OL Segera jadwalkan pemeriksaan kesehatan di fasilitas kesehatan yang ditunjuk.;;Lengkapi hasil pemeriksaan penunjang yang diminta dokter.;;Pastikan status istithaah sudah tercatat di sistem sebelum melakukan pelunasan.;;Koordinasikan dengan PIHK Anda agar tidak ada tahapan yang terlewat.
SRC Dashboard Pelunasan Haji Khusus 1448H, Kemenhaj RI (data 2 Desember 2026); afu.id.'''.replace('{L}', L_HAJI))

A['04'] = dict(
 title='Potret Jemaah Haji Khusus 2027: Mayoritas Perempuan, Usia Produktif, dan Berpendidikan Tinggi',
 slug='potret-jemaah-haji-khusus-2027',
 excerpt='Profil 10.481 pelunas haji khusus 2027 per 2 Desember 2026: 55,1 persen perempuan, dua pertiga berusia 41–64 tahun, dan 56,2 persen bergelar sarjana.',
 tags=[34, 36, 1992, 123],
 body='''LEAD Siapa sebenarnya calon tamu Allah melalui jalur haji khusus tahun 2027? Data profil 10.481 jemaah yang sudah melunasi pada Dashboard Kemenhaj per 2 Desember 2026 memberikan gambaran yang menarik.
H Lebih banyak perempuan
P Jemaah perempuan mencapai 5.778 orang (55,1 persen), sedangkan laki-laki 4.703 orang (44,9 persen).
H Didominasi usia 41–64 tahun
T Kelompok usia|Jumlah|Porsi;;Di bawah 18 tahun|120|1,1%%;;18–25 tahun|344|3,3%%;;26–40 tahun|2.627|25,1%%;;41–64 tahun|7.054|67,3%%;;65 tahun ke atas|336|3,2%%
P Dua dari tiga jemaah berada di rentang usia 41–64 tahun. Menariknya, seperempat jemaah berusia 26–40 tahun, tanda semakin banyak keluarga muda yang berhaji lebih awal melalui jalur khusus.
IMG1
H Mayoritas sarjana
P Lulusan S1 menjadi kelompok terbesar dengan 4.416 jemaah (42,1 persen). Jika digabung dengan S2 (1.336) dan S3 (137), jemaah berpendidikan sarjana ke atas mencapai 56,2 persen.
H Pegawai swasta terbanyak
P Berdasarkan pekerjaan, pegawai swasta menempati urutan teratas dengan 4.398 jemaah (42 persen), disusul ibu rumah tangga (2.387), PNS (1.454), pelajar/mahasiswa (535), pegawai BUMN (532), pedagang (458), petani (242), TNI/Polri (207), dan pensiunan (166).
P Potret ini menunjukkan haji khusus kini menjadi pilihan keluarga dari beragam latar belakang, bukan hanya kalangan tertentu. Kepastian waktu keberangkatan yang lebih singkat dibanding jalur reguler menjadi salah satu alasan utamanya.
SRC Dashboard Pelunasan Haji Khusus 1448H tab Profil, Kemenhaj RI (data 2 Desember 2026).'''.replace('%%', '%'))

A['05'] = dict(
 title='336 Jemaah Lansia Sudah Lunas, Ini Aturan Prioritas Lansia Haji Khusus 2027',
 slug='336-jemaah-lansia-lunas-prioritas-lansia-haji-khusus-2027',
 excerpt='Sebanyak 336 jemaah berusia 65 tahun ke atas sudah melunasi Bipih Khusus 2027 per 2 Desember 2026. Ini syarat prioritas lansia yang perlu dicatat.',
 tags=[34, 36, 1992, 123, 582],
 body='''LEAD Pemerintah kembali memberikan perhatian khusus bagi jemaah lanjut usia. Data Kemenhaj per 2 Desember 2026 mencatat 336 jemaah berusia 65 tahun ke atas telah melunasi Bipih Khusus musim 1448 H/2027 M.
P Rinciannya:
T Usia|Cadangan|Non-cadangan|Total;;65–70 tahun|106|141|247;;71–80 tahun|29|50|79;;81–90 tahun|0|10|10;;Total|135|201|336
H Aturan prioritas lansia
P Pemerintah menyediakan alokasi khusus paling banyak 1 persen dari kuota haji khusus bagi jemaah lanjut usia. Untuk musim 2027, syaratnya:
UL Berusia minimal 65 tahun pada 10 April 2027;;Sudah terdaftar sebagai jemaah haji khusus sekurang-kurangnya dua tahun;;Penentuan prioritas mengikuti urutan usia tertua, lalu nomor porsi.
IMG1
H Persiapan khusus jemaah lansia
P Bagi keluarga yang memiliki orang tua lanjut usia di daftar tunggu, ada beberapa hal yang perlu disiapkan sejak dini: pemeriksaan kesehatan menyeluruh untuk memenuhi istithaah, latihan fisik ringan dan rutin, serta pendamping keluarga yang siap mendampingi selama di Tanah Suci. Rangkaian haji menuntut stamina, terutama saat puncak ibadah di Arafah, Muzdalifah, dan Mina.
SRC Dashboard Pelunasan Haji Khusus 1448H tab Profil, Kemenhaj RI (data 2 Desember 2026); ketentuan prioritas lansia sebagaimana diumumkan Kemenhaj untuk musim 1448 H.''')

A['06'] = dict(
 title='Di Mana Posisi Antrean Anda? Ini Peta Nomor Porsi Haji Khusus 2027 dan Peluang Tahun Berikutnya',
 slug='peta-nomor-porsi-haji-khusus-2027',
 excerpt='Kuota utama haji khusus 2027 sampai nomor porsi 3000875854, cadangan hingga 3000897709. Simak peta antrean dan langkah bagi pendaftar sesudahnya.',
 tags=[34, 36, 1992, 123, 541],
 body='''LEAD Pertanyaan yang paling sering diajukan calon jemaah haji khusus adalah: "Kapan saya berangkat?" Jawabannya bergantung pada satu hal, yaitu nomor porsi. Berikut peta antrean haji khusus musim 2027 yang perlu Bapak dan Ibu ketahui.
H Peta nomor porsi musim 2027
T Kelompok|Rentang nomor porsi|Perkiraan waktu daftar|Status 2027;;Kuota utama (urut porsi)|sampai 3000875854|hingga Maret 2022|Berhak lunas;;Cadangan|3000875855 – 3000897709|Maret 2022 – Mei 2023|Berpeluang, sesuai sisa kuota;;Antrean berikutnya|di atas 3000897709|setelah Mei 2023|Menunggu musim berikutnya
H Berapa lama sebenarnya menunggu?
P Jemaah yang berangkat tahun 2027 rata-rata mendaftar pada 2022 hingga awal 2023. Artinya, masa tunggu faktual yang dialami jemaah tahun ini berada di kisaran 4–5 tahun.
P Rentang nomor porsi cadangan mencakup sekitar 21.855 nomor untuk masa pendaftaran kurang lebih 14 bulan, atau sekitar 1.500-an pendaftar per bulan. Angka ini setara dengan kuota haji khusus nasional per tahun (17.680 kursi).
IMG1
P Namun, jumlah pendaftar haji khusus beberapa tahun terakhir terus naik, sehingga masa tunggu bagi pendaftar baru diperkirakan lebih panjang dari 4–5 tahun. Perkiraan resmi per nomor porsi dapat dicek melalui laman [estimasi keberangkatan Kemenhaj](https://haji.go.id/estimasi-keberangkatan).
H Bagaimana jika saya mendaftar setelah Mei 2023?
P Bapak dan Ibu berada di antrean berikutnya. Bila pelunasan tahun ini tidak mencapai kuota hingga batas akhir 7 Januari 2027, pemerintah akan mengisi sisa kuota dengan jemaah cadangan berikutnya sesuai urutan nomor porsi. Karena itu, siapkan sejak sekarang:
OL Cek nomor porsi melalui aplikasi resmi Kemenhaj atau tanyakan ke PIHK Anda.;;Siapkan paspor yang masih berlaku.;;Jaga kesehatan dan lakukan pemeriksaan awal.;;Siapkan dana pelunasan agar siap ketika dipanggil.
SRC ketentuan nomor porsi musim 1448 H (naskah "KONTEN HAJI 2027"); Banyumas Ekspres; afu.id.''')

A['07'] = dict(
 title='Catat Tanggalnya! Kloter Pertama Haji 2027 Terbang 11 April, Wukuf di Arafah 15 Mei',
 slug='jadwal-haji-2027-kloter-pertama-11-april-wukuf-15-mei',
 excerpt='Rencana Perjalanan Haji 1448 H/2027 M: kloter pertama terbang 11 April 2027, wukuf di Arafah 15 Mei, Iduladha 16 Mei. Ini tanggal penting lainnya.',
 tags=[34, 36, 1992, 123],
 body='''LEAD Kementerian Haji dan Umrah RI telah menetapkan Rencana Perjalanan Haji (RPH) 1448 H/2027 M. Bagi calon jemaah yang tahun ini berhak berangkat, berikut tanggal-tanggal penting yang perlu dicatat.
T Tanggal|Agenda;;10 April 2027|Jemaah mulai masuk asrama haji;;11 April 2027|Kloter pertama gelombang I terbang ke Madinah;;25 April 2027|Akhir keberangkatan gelombang I;;26 April – 10 Mei 2027|Gelombang II terbang ke Jeddah;;14 Mei 2027|Pergerakan jemaah dari Makkah ke Arafah;;15 Mei 2027|Wukuf di Arafah;;16 Mei 2027|Hari Raya Iduladha;;17–19 Mei 2027|Hari Tasyrik;;20 Juni 2027|Target seluruh pemulangan jemaah selesai
P Jadwal di atas merupakan jadwal haji reguler. Jemaah haji khusus umumnya berangkat lebih dekat ke puncak ibadah dengan durasi perjalanan lebih singkat, mengikuti program masing-masing PIHK.
IMG1
H Tenggat dari Arab Saudi
P Pemerintah Arab Saudi juga telah merilis jadwal persiapan haji 2027. Penerbitan visa haji dimulai sekitar 28 Januari 2027 dan ditutup paling lambat 1 Syawal 1448 H (9 Maret 2027). Kedatangan jemaah di Arab Saudi dimulai 1 Zulkaidah 1448 H (8 April 2027).
P Dengan tenggat visa yang ketat, kelengkapan dokumen seperti paspor dan hasil pemeriksaan kesehatan harus beres jauh hari sebelumnya.
SRC NU Online; RMOL; Media Indonesia. Jadwal dapat berubah sesuai keputusan resmi.''')

A['08'] = dict(
 title='Kuota Haji 2027 Tetap 221 Ribu, Haji Khusus Dapat 17.680 Kursi',
 slug='kuota-haji-2027-221-ribu-haji-khusus-17680',
 excerpt='Kuota haji Indonesia 1448 H/2027 M tetap 221.000 jemaah: 203.320 reguler dan 17.680 haji khusus. Biaya haji khusus mengikuti paket tiap PIHK.',
 tags=[34, 36, 1992, 123, 605, 541],
 body='''LEAD Pemerintah bersama Komisi VIII DPR RI telah menyepakati kuota dan biaya penyelenggaraan ibadah haji 1448 H/2027 M. Kuota haji Indonesia tahun depan tetap 221.000 jemaah, sama dengan tahun sebelumnya.
H Pembagian kuota
T Jenis|Kuota|Porsi;;Haji reguler|203.320 (termasuk 1.735 petugas haji daerah & KBIHU)|92%;;Haji khusus|17.680|8%;;Total|221.000|100%
P Pembagian ini mengacu pada Undang-Undang Nomor 14 Tahun 2025 tentang Penyelenggaraan Ibadah Haji dan Umrah. Dari kuota haji khusus tersebut, sebanyak 16.573 kursi dialokasikan untuk pelunasan jemaah sebagaimana tercantum di dashboard Kemenhaj.
IMG1
H Biaya haji reguler turun
P Untuk jalur reguler, rata-rata Biaya Penyelenggaraan Ibadah Haji (BPIH) 2027 disepakati Rp98,47 juta per jemaah, sekitar Rp8,9 juta lebih rendah dari usulan awal pemerintah. Bagian yang dibayar jemaah (Bipih) sebesar Rp54,65 juta, dengan asumsi kurs USD 1 = Rp17.500.
H Bagaimana dengan haji khusus?
P Biaya haji khusus ditetapkan dalam dolar Amerika dan disesuaikan dengan paket layanan masing-masing PIHK, mulai dari hotel, jarak ke Masjidil Haram, hingga fasilitas di Arafah dan Mina. Untuk informasi biaya paket haji khusus Elharamain Wisata, silakan menghubungi kantor kami.
P Dengan kuota yang tidak bertambah sementara pendaftar terus meningkat, antrean haji, baik reguler maupun khusus, diperkirakan akan semakin panjang. Mendaftar lebih awal adalah langkah paling bijak.
SRC Detik; Madaninews; Kompas; IDN Times.''')

A['09'] = dict(
 title='Arab Saudi Tetapkan Lima Prioritas Haji 2027, Visa Wajib Terbit Sebelum 1 Syawal',
 slug='arab-saudi-lima-prioritas-haji-2027-visa-sebelum-1-syawal',
 excerpt='Saudi menekankan lima prioritas haji 1448 H: kontrak lewat Nusuk, kartu Nusuk, cek kesehatan, batas kontrak 23 Januari, dan visa terbit sebelum 9 Maret 2027.',
 tags=[34, 36, 1992, 123, 135, 829],
 body='''LEAD Pemerintah Arab Saudi telah mengumpulkan perwakilan 76 negara pengirim jemaah untuk membahas persiapan haji 1448 H/2027 M. Dalam pertemuan tersebut, Saudi menekankan lima prioritas yang harus dipenuhi seluruh negara, termasuk Indonesia.
H Poin-poin penting
OL Seluruh kontrak layanan melalui platform Nusuk. Kontrak layanan haji wajib dilakukan melalui platform Nusuk dengan sistem pembayaran berbasis e-wallet.;;Kartu Nusuk wajib dibawa. Setiap jemaah harus membawa kartu Nusuk selama menjalankan rangkaian ibadah haji.;;Pemeriksaan kesehatan ketat di negara asal. Saudi mewajibkan pemeriksaan medis menyeluruh sebelum jemaah berangkat, pemenuhan vaksinasi yang dipersyaratkan, dan kepatuhan pada standar kesehatan internasional.;;Batas kontrak paket di Nusuk Masar jatuh pada 15 Syakban 1448 H (23 Januari 2027).;;Visa haji wajib terbit sebelum 1 Syawal 1448 H (9 Maret 2027). Penerbitan visa dimulai sekitar 20 Syakban (28 Januari 2027).
IMG1
H Dampaknya bagi jemaah haji khusus
P Tenggat yang lebih awal ini membuat seluruh proses di Indonesia harus berjalan cepat: pelunasan, pemeriksaan kesehatan, hingga penyerahan paspor. Jemaah yang terlambat melengkapi dokumen berisiko tidak sempat diproses visanya.
P Karena itu, Elharamain Wisata mengimbau seluruh jemaah haji khusus yang berhak berangkat tahun 2027 untuk segera melengkapi dokumen, terutama paspor dan hasil pemeriksaan kesehatan, sesuai arahan tim kami.
SRC ANTARA; Media Indonesia; Surabaya Inside.''')

A['10'] = dict(
 title='Separuh Jemaah Haji Khusus Elharamain Sudah Lunas, Di Atas Rata-rata Nasional',
 slug='separuh-jemaah-haji-khusus-elharamain-sudah-lunas',
 excerpt='Per 2 Desember 2026, 24 dari 49 jemaah haji khusus Elharamain Wisata yang dipanggil sudah melunasi Bipih, di atas rata-rata nasional 31,5 persen.',
 tags=[34, 36, 1992, 123, 476],
 body='''LEAD Persiapan keberangkatan jemaah haji khusus Elharamain Wisata untuk musim 1448 H/2027 M terus berjalan. Berdasarkan Dashboard Pelunasan Haji Khusus Kemenhaj per 2 Desember 2026, dari 49 jemaah Elharamain yang dipanggil untuk proses pelunasan, 24 jemaah (49 persen) sudah melunasi Bipih Khusus.
P Capaian ini berada di atas rata-rata nasional. Secara nasional, dari 33.240 jemaah yang dipanggil oleh 560 PIHK, baru 31,5 persen yang sudah lunas.
H Pendampingan di setiap tahapan
P Tim Haji Khusus Elharamain Wisata mendampingi jemaah di setiap tahapan: verifikasi data, pemeriksaan kesehatan (istithaah), pelunasan melalui bank penerima setoran, konfirmasi pembayaran, hingga kelengkapan paspor dan dokumen keberangkatan. Jemaah yang masih dalam proses terus dibantu agar dapat menyelesaikan seluruh tahapan sebelum batas waktu.
IMG1
H Bagi jemaah dalam antrean
P Bagi jemaah Elharamain yang masih menunggu, termasuk yang mendaftar sejak 2023, tim kami terus memantau perkembangan pengisian kuota, termasuk kemungkinan pemanggilan jemaah cadangan lanjutan setelah tahap kedua pelunasan (10–16 Desember 2026). Jemaah yang nomor porsinya mendekati batas cadangan akan dihubungi langsung oleh tim kami.
P Bapak dan Ibu dapat menyiapkan diri sejak sekarang dengan memastikan paspor masih berlaku, menjaga kesehatan, dan menyiapkan dana pelunasan.
P "Semoga Allah mudahkan seluruh proses dan memanggil Bapak dan Ibu menjadi tamu-Nya pada musim haji 2027," demikian pesan tim Haji Khusus Elharamain Wisata.
P Informasi lebih lanjut mengenai status nomor porsi dan jadwal pelunasan dapat ditanyakan langsung ke kantor Elharamain Wisata terdekat.
SRC Dashboard Pelunasan Haji Khusus 1448H, Kemenhaj RI, filter PIHK PT. Dhiyaa El Haramain El Mubarakah (data 2 Desember 2026).''')

A['11'] = dict(
 title='Jemaah Haji Cadangan Harap Bersiap! Tahap 2 Pelunasan Segera Dibuka, Tahap 1 Baru Terisi Sedikit',
 slug='jemaah-haji-cadangan-bersiap-tahap-2-pelunasan',
 excerpt='Tahap 1 pelunasan haji khusus 2027 ditutup 5 Desember, baru 10.464 dari 33.240 jemaah yang lunas. Ini jadwal tahap 2 dan yang perlu disiapkan cadangan.',
 tags=[34, 36, 1992, 123, 476, 324],
 body='''LEAD Bapak dan Ibu calon jemaah haji khusus yang berstatus cadangan, inilah saatnya bersiap. Tahap pertama pelunasan Bipih Khusus 1448 H/2027 M ditutup 5 Desember 2026, dan hingga kini jumlah jemaah yang melunasi masih jauh dari jumlah yang dipanggil.
H Tahap 1: dari 33.240 yang dipanggil, baru 10.464 yang lunas
P Data Dashboard Pelunasan Haji Khusus Kemenhaj per 2 Desember 2026 menunjukkan:
T Keterangan|Jumlah;;Total jemaah dipanggil (kuota utama + cadangan)|33.240;;Sudah lunas|10.464 (31,5%);;Belum lunas|22.776;;Jemaah kuota utama yang sudah lunas|hanya 4.681;;Kuota pelunasan|16.573;;Kursi yang masih kosong|±6.109
P Yang paling mencolok, dari jemaah kuota utama (urut porsi dan lansia), baru 4.681 orang yang melunasi. Banyak pemilik kursi utama yang belum menyelesaikan istithaah kesehatan, belum siap dana, atau memilih menunda keberangkatan. Kursi-kursi inilah yang nantinya diisi oleh jemaah cadangan.
IMG1
H Tahap 2: 10–16 Desember 2026
P Jika kuota belum terpenuhi setelah tahap pertama, Kemenhaj membuka tahap kedua pada 10–16 Desember 2026 untuk mengisi sisa kuota. Menurut [Kementerian Haji dan Umrah RI]({L}), bila setelah itu kuota masih tersisa, pengisian dilanjutkan bagi jemaah cadangan berikutnya sesuai urutan nomor porsi, paling lambat 7 Januari 2027.
P Dengan sisa kursi sekitar 6.000-an dan baru 2.583 jemaah yang sudah istithaah namun belum lunas, peluang jemaah cadangan untuk terisi sangat terbuka. Bahkan tidak tertutup kemungkinan pemerintah memanggil cadangan lanjutan di luar daftar yang ada saat ini.
H Yang harus disiapkan jemaah cadangan mulai sekarang
OL Dana pelunasan. Siapkan agar bisa langsung disetor begitu tahap dibuka.;;Pemeriksaan kesehatan (istithaah). Ini syarat utama sebelum bisa melunasi. Jangan menunggu pengumuman.;;Paspor. Pastikan masih berlaku dan nama sesuai data porsi.;;Rekening bank penerima setoran. Pastikan rekening tabungan haji aktif di bank yang tercatat.;;Surat pernyataan jemaah cadangan bermaterai, yang wajib ditandatangani jemaah cadangan yang ikut melunasi.;;Nomor telepon aktif. Pastikan PIHK Anda bisa menghubungi kapan saja.
H Perlu diingat
P Melunasi sebagai jemaah cadangan tidak otomatis menjamin berangkat tahun 2027. Namun, jemaah cadangan yang sudah lunas dan belum mendapat kuota akan menjadi prioritas pada musim berikutnya. Artinya, persiapan Bapak dan Ibu tidak akan sia-sia.
P Bagi jemaah Elharamain Wisata yang nomor porsinya berada di rentang cadangan maupun mendekati batas cadangan, tim Haji Khusus kami akan menghubungi Bapak dan Ibu secara langsung.
SRC Dashboard Pelunasan Haji Khusus 1448H, Kemenhaj RI (data 2 Desember 2026); HIMPUH; afu.id.'''.replace('{L}', L_HAJI))


def build(n, img1_html=''):
    a = A[n]
    parts = [block(l) for l in a['body'].strip().split('\n') if l.strip()]
    content = '\n\n'.join(parts) + '\n\n' + CTA
    content = content.replace('{{IMG1}}', img1_html)
    return a, content


if __name__ == '__main__':
    for n in A:
        a, c = build(n)
        d = os.path.join(BASE, n); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'content.html'), 'w').write(c)
        meta = {k: a[k] for k in ('title', 'slug', 'excerpt', 'tags')}
        json.dump(meta, open(os.path.join(d, 'meta.json'), 'w'), ensure_ascii=False, indent=1)
        txt = re.sub('<[^>]+>', ' ', c)
        words = len(re.sub(r'\s+', ' ', txt).split())
        bad = [w for w in ('—', 'PERLU VERIFIKASI', 'Catatan Redaksi', '8–10', 'jamaah') if w in c]
        nlinks = len([u for u in re.findall(r'href="([^"]+)"', c) if 'elharamainwisata.com' not in u and 'whatsapp' not in u])
        print(n, len(a['excerpt']), 'kata', words, 'linkluar', nlinks, 'BAD', bad, '|', a['title'])
