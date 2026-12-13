from build import *
I=19595
title="Masjid As-Sajdah di Madinah, Tempat Rasulullah SAW Bersujud Syukur atas Kabar Shalawat dari Jibril"
excerpt="Masjid As-Sajdah atau Asy-Syukr di utara Masjid Nabawi dinamai dari sujud syukur Rasulullah SAW atas kabar Jibril tentang keutamaan shalawat dan salam."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Masjid As-Sajdah di Madinah, juga disebut Masjid Asy-Syukr dan dikenal awam sebagai Masjid Abu Dzar, dinamai dari sujud syukur Rasulullah SAW setelah menerima kabar dari Malaikat Jibril."),
para("Masjid ini terletak di sisi utara Masjid Nabawi, sekitar 900 meter dari masjid utama. Bangunannya dibangun ulang dan diperluas dengan corak modern pada 1421 H atau 2000 M."),
para("Kisah di balik namanya diriwayatkan Imam Ahmad dalam <em>Musnad</em>-nya dari Abdurrahman bin Auf. Ia melihat Rasulullah SAW keluar, lalu menghadap kiblat dan bersujud sangat lama, hingga Abdurrahman bin Auf khawatir Allah telah mencabut nyawa beliau."),
bj(21011),
para("Setelah mengangkat kepala, Rasulullah SAW menanyakan siapa yang datang. Abdurrahman bin Auf menjawab dan menyampaikan kekhawatirannya."),
para("“Sesungguhnya Jibril datang kepadaku lalu memberi kabar gembira. Ia berkata, Allah berfirman: siapa yang bershalawat kepadamu, Aku bershalawat kepadanya, dan siapa yang mengucapkan salam kepadamu, Aku mengucapkan salam kepadanya. Maka aku bersujud kepada Allah sebagai tanda syukur,” sabda Rasulullah SAW dalam riwayat itu."),
para("Karena sujud tersebut, tempat ini dikenal sebagai Masjid As-Sajdah, yang berarti sujud, dan Masjid Asy-Syukr, yang berarti syukur. Kini masjid ini lebih dikenal dengan nama Masjid Abu Dzar."),
para("Keutamaan shalawat juga ditegaskan dalam Al-Qur’an. Surah Al-Ahzab ayat 56 menyebut, “Sesungguhnya Allah dan para malaikat-Nya bershalawat untuk Nabi. Wahai orang-orang yang beriman, bershalawatlah kamu untuk Nabi dan ucapkanlah salam penghormatan kepadanya.”"),
para("Dalam hadits riwayat Muslim dari Abu Hurairah, Rasulullah SAW bersabda bahwa siapa yang bershalawat kepada beliau satu kali, Allah bershalawat kepadanya sepuluh kali."),
bj(19232),
para("Jemaah umrah yang singgah di Madinah dapat menanyakan rute ke masjid ini kepada pembimbing dan memperbanyak shalawat selama berada di kota Nabi."),
cta(I),
]
print('WORDS',words(B[:-1]),len(excerpt))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
