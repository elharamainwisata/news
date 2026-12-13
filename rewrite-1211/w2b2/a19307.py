from build import *
I=19307
title="Baznas Bawa Tujuh Isu Strategis ke Revisi UU Zakat, dari Kewajiban Zakat hingga Harmonisasi dengan Pajak"
excerpt="BAZNAS RI mengajukan tujuh isu strategis dalam revisi UU Pengelolaan Zakat, dan Komisi VIII DPR RI menargetkan pembahasan RUU itu pada tahun 2027."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Badan Amil Zakat Nasional (BAZNAS) RI mengajukan tujuh isu strategis dalam revisi UU Nomor 23 Tahun 2011 tentang Pengelolaan Zakat, mulai kewajiban zakat hingga harmonisasi zakat dan pajak."),
para("Wakil Ketua BAZNAS RI Zainut Tauhid Sa’adi menyampaikannya dalam diskusi publik bertajuk “Reformulasi Arsitektur UU Zakat: Menguatkan atau Melemahkan BAZNAS?” di Jakarta, Kamis (19/11/2026). Yayasan Tali Buana Nusantara menggelar diskusi itu secara hibrid."),
para("“BAZNAS mencatat tujuh isu strategis utama yang perlu menjadi perhatian dalam perubahan UU Nomor 23 Tahun 2011, yaitu kewajiban zakat, penguatan kelembagaan BAZNAS, hubungan BAZNAS RI dan BAZNAS daerah, hubungan BAZNAS dengan LAZ, harmonisasi zakat dan pajak, kebijakan nasional dan tata kelola zakat, serta perluasan ruang lingkup regulasi,” kata Wakil Ketua BAZNAS RI Zainut Tauhid Sa’adi."),
bj(20156),
para("Wakil Ketua BAZNAS RI Zainut Tauhid Sa’adi menekankan pentingnya mengawal revisi itu agar penguatan kelembagaan mendorong efektivitas pengumpulan dan pendayagunaan zakat nasional."),
h2("Komisi VIII menargetkan pembahasan pada 2027"),
para("Ketua Komisi VIII DPR RI Marwan Dasopang mengatakan revisi UU Pengelolaan Zakat sudah masuk Program Legislasi Nasional (Prolegnas) Prioritas dan ditargetkan dibahas pada 2027. Saat ini Komisi VIII DPR RI mematangkan draf RUU dengan menyerap aspirasi dari berbagai pihak."),
para("“Salah satu isu paling krusial yang sedang diselaraskan adalah membangun relasi yang harmonis dan tegas antara BAZNAS dan LAZ. Bagaimanapun, peran BAZNAS sebagai lembaga pengelola zakat utama harus tetap dipertahankan, bahkan kalau perlu ditingkatkan kewenangannya,” ujar Ketua Komisi VIII DPR RI Marwan Dasopang."),
para("Ketua Komisi VIII DPR RI Marwan Dasopang juga meminta program pendayagunaan zakat diarahkan ke pemberdayaan produktif dengan indikator dampak yang terukur, sehingga manfaatnya dirasakan mustahik secara berkelanjutan."),
para("Ketua MUI Bidang Komunikasi dan Digital Masduki Baidlowi mengusulkan jalan tengah. Menurut dia, pesantren, masjid, dan LAZ perlu diberi ruang tanpa mengurangi peran negara melalui BAZNAS. Ia juga mendorong transparansi berbasis sistem digital agar muzaki dapat memantau penyaluran dananya."),
para("Diskusi itu turut dihadiri Ketua Komisi VIII DPR RI Marwan Dasopang, akademisi Prof Masykuri Abdillah, Dr Mujib Rohmat, pengurus BAZNAS, pimpinan LAZ, dan perwakilan MUI. Ketua Yayasan Tali Buana Nusantara Endin AJ Soefihara menyebut tujuannya membedah arah perubahan regulasi pengelolaan zakat secara objektif, komprehensif, dan multiperspektif."),
bj(20981),
para("Hingga kini isi RUU masih berupa usulan dan draf di Komisi VIII DPR RI. Pembahasannya ditargetkan berlangsung pada 2027."),
cta(I),
]
print('WORDS',words(B[:-1]),len(excerpt))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
