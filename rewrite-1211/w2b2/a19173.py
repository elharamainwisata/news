from build import *
I=19173
im=images(I)
title="Setiap Ruas Tulang Bersedekah: Renungan Riyadhus Shalihin tentang Kebaikan Kecil bagi Jemaah Umrah"
excerpt="Riyadhus Shalihin karya Imam An-Nawawi menggolongkan ucapan baik, langkah ke masjid, dan wajah ramah sebagai sedekah, amal ringan bagi jemaah umrah."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Kitab Riyadhus Shalihin karya Imam An-Nawawi memuat bab tentang banyaknya jalan kebaikan, yang menjadikan amal ringan seperti ucapan baik, langkah ke masjid, dan wajah ramah sebagai sedekah."),
para("Hadits pertama diriwayatkan Muslim dari Abu Dzar. Rasulullah SAW bersabda bahwa setiap pagi, setiap ruas tulang manusia memiliki kewajiban bersedekah. Setiap tasbih, tahmid, tahlil, dan takbir adalah sedekah, begitu pula amar makruf dan nahi mungkar. Semuanya dapat dicukupi dengan dua rakaat shalat Duha."),
para("Abu Hurairah meriwayatkan hadits yang disepakati Bukhari dan Muslim dengan rincian lebih panjang tentang sedekah harian itu."),
para("“Setiap ruas tulang manusia wajib bersedekah setiap hari ketika matahari terbit. Engkau mendamaikan dua orang adalah sedekah. Engkau menolong seseorang naik kendaraannya atau mengangkatkan barangnya adalah sedekah. Kata yang baik adalah sedekah. Setiap langkah menuju shalat adalah sedekah. Menyingkirkan gangguan dari jalan adalah sedekah,” sabda Rasulullah SAW."),
h2("Manusia memiliki 360 ruas tulang"),
para("Dalam riwayat Muslim dari Aisyah RA, Rasulullah SAW menyebut manusia diciptakan dengan 360 ruas tulang. Siapa yang bertakbir, bertahmid, bertahlil, bertasbih, dan beristighfar, menyingkirkan batu, duri, atau tulang dari jalan orang banyak, serta menyuruh kebaikan atau mencegah kemungkaran sebanyak jumlah ruas itu, pada hari itu ia berjalan dalam keadaan telah menjauhkan dirinya dari neraka."),
im[0],
para("Abu Dzar juga meriwayatkan pesan yang lebih sederhana. “Janganlah engkau menganggap remeh suatu kebaikan sedikit pun, sekalipun hanya dengan menemui saudaramu dengan wajah yang berseri-seri,” sabda Rasulullah SAW dalam riwayat Muslim."),
para("Abu Musa Al-Asy’ari meriwayatkan sabda Nabi SAW dalam Shahih Bukhari bahwa apabila seorang hamba sakit atau bepergian, dicatat baginya pahala seperti amal yang biasa ia kerjakan ketika mukim dan sehat."),
para("Hadits-hadits itu dekat dengan keseharian jemaah umrah. Langkah kaki dari hotel menuju Masjidil Haram atau Masjid Nabawi untuk shalat berjemaah dihitung sedekah. Sandal yang tercecer atau tas yang menghalangi jalan kursi roda dapat disingkirkan dalam hitungan detik, dan senyum kepada sesama jemaah di lift hotel atau antrean bus tetap tercatat sebagai kebaikan."),
para("Kata yang menenangkan teman sekamar yang lelah dan penjelasan yang sabar kepada jemaah lansia yang kebingungan mencari pintu masjid juga termasuk ucapan baik. Sementara itu, hadits Abu Musa menghibur jemaah yang terpaksa beristirahat di hotel karena sakit sementara rombongannya berangkat ke masjid."),
para("Calon jemaah dapat memulai pengamalannya sejak persiapan dengan membiasakan zikir pagi dan shalat Duha di rumah serta melatih kaki berjalan agar langkah ke masjid terasa ringan."),
cta(I),
]
B=[b for b in B if b]
print('WORDS',words(B[:-1]),len(excerpt))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
