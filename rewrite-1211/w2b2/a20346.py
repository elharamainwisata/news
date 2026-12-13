from build import *
I=20346
im=images(I)
title="Jemaah Umrah Lansia Beser Memakai Popok saat Ihram, Fatwa Ibnu Hajar al-Haitami Jadi Landasan"
excerpt="Fikih Syafi'i membolehkan penutup penahan najis bagi jemaah umrah lansia beser tanpa fidyah bila tak ada cara lain, berdasar fatwa Ibnu Hajar al-Haitami."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Jemaah umrah lansia yang beser dapat memakai penutup penahan najis saat ihram tanpa fidyah bila tak ada cara lain, menurut fatwa Imam Ibnu Hajar al-Haitami dalam mazhab Syafi'i."),
para("Persoalannya muncul karena popok berbentuk seperti celana dalam, sedangkan laki-laki yang berihram dilarang memakai pakaian yang membungkus badan atau anggota badan (<em>muhith</em>). Dalam <em>Al-Minhaj al-Qawim</em>, Ibnu Hajar al-Haitami menyebut larangan itu mencakup pakaian berjahit, ditenun, diikat dengan simpul, ataupun direkatkan."),
para("Ibnu Hajar al-Haitami pernah ditanya tentang lelaki berihram yang menderita <em>salas al-baul</em>, yakni beser, dan menahan kencingnya dengan menalikan kemaluannya. Jawabannya dicatat dalam <em>Al-Fatawa al-Fiqhiyyah al-Kubra</em>: tidak ada fidyah atas ikatan itu."),
para("Alasannya kaidah ulama Syafi'iyah. Setiap larangan ihram yang dilanggar karena hajat tetap berfidyah, kecuali semisal celana dan sepatu, karena menutup aurat dan menjaga kaki dari najis diperintahkan demi kemaslahatan salat dan ibadah lainnya."),
h2("Lilitan boleh, simpul hanya bila terpaksa"),
para("Ibnu Hajar al-Haitami membedakan antara menalikan atau melilitkan kain dan menyimpul kain itu sendiri. Lilitan, termasuk dengan benang, tidak berfidyah. Simpul pada kain hanya dibolehkan bila satu-satunya cara menolak najis."),
para("Bila jemaah masih bisa memakai benang atau lilitan tanpa simpul tetapi tetap menyimpul, simpul itu tidak dibenarkan dan ia wajib membayar fidyah."),
im[0],
para("Popok tidak dikenal pada zaman Ibnu Hajar al-Haitami, sehingga pemakaiannya bagi jemaah beser merupakan penerapan kaidah itu secara analogi (<em>qiyas</em>): sama-sama penutup untuk menahan najis. Dalam bab bersuci, Imam Zakariya al-Anshari menyebut penderita salas lebih dulu menyumbat saluran kencing dengan kapas, lalu mengikat ujung kemaluan bila sumbatan belum cukup."),
para("Mazhab lain berbeda. Mazhab Maliki dan Hanbali mewajibkan fidyah atas anggota badan yang diikat atau dibalut kain saat ihram."),
para("Popok hanya menahan najis, sehingga kewajiban bersuci tetap berlaku. Penderita beser tergolong <em>daimul hadats</em>. Dalam mazhab Syafi'i, ia membersihkan dan menutup saluran kencingnya, berwudu setelah waktu salat masuk, lalu segera salat. Rangkaian itu diulang untuk setiap salat fardu."),
para("Keluarga yang mendampingi jemaah lansia sebaiknya menyampaikan kondisi beser kepada pembimbing ibadah sejak manasik, agar pilihan antara menyumbat, melilit, atau memakai popok sudah diputuskan sebelum tiba di miqat. Wallahu a’lam bisshawab."),
cta(I),
]
print('WORDS',words(B[:-1]),len(excerpt))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
