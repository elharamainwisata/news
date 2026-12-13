from build import *
I=20050
title="Istihadhah saat Umrah, Jemaah Tetap Boleh Menjamak dan Mengqashar Shalat dengan Bersuci Ulang"
excerpt="Perempuan yang istihadhah tetap boleh menjamak dan mengqashar shalat selama safar, dengan bersuci diulang untuk setiap fardhu, menurut fikih mazhab Syafi'i."
B=[
para("<strong>ELHARAMAIN NEWS</strong> – Jemaah umrah perempuan yang mengalami <em>istihadhah</em> tetap boleh menjamak dan mengqashar shalat selama syarat safar terpenuhi, dengan bersuci yang diulang setiap hendak shalat fardhu."),
para("Istihadhah adalah darah yang keluar dari kemaluan perempuan di luar masa haid dan nifas. Fikih mazhab Syafi'i menggolongkannya sebagai hadas yang terus-menerus (<em>daimul hadats</em>). Perempuan yang mengalaminya, disebut <em>mustahadhah</em>, tetap wajib shalat."),
para("Keringanan jamak dan qashar bergantung pada syarat safar, yakni perjalanan jauh yang mubah. Istihadhah tidak menggugurkannya dan hanya memengaruhi cara bersuci."),
para("Dalam mazhab Syafi'i, mustahadhah menjalankan serangkaian langkah setiap kali hendak shalat fardhu. Ia membersihkan darah, menyumbat tempat keluarnya dengan kapas atau sejenisnya, dan membalutnya bila sumbatan belum cukup. Penyumbatan tidak dilakukan bila menyakitinya atau ketika ia berpuasa."),
para("Ia lalu berwudhu setelah waktu shalat masuk dan segera mengerjakan shalat. Penundaan hanya dibolehkan untuk urusan yang menyangkut shalat itu sendiri, seperti menjawab azan, menutup aurat, atau menunggu jamaah."),
h2("Wudhu hanya berlaku untuk satu fardhu"),
para("Bersuci semacam ini tergolong <em>thaharah dharurah</em>, bersuci karena darurat. Wudhunya hanya untuk satu shalat fardhu, dan rangkaian tadi diulang sebelum fardhu berikutnya. Selama masih dalam wudhu itu, ia boleh mengerjakan shalat sunnah sebanyak yang dikehendaki."),
para("Persoalan muncul pada jamak taqdim, yaitu menggabungkan dua shalat di waktu shalat pertama. Jamak taqdim mensyaratkan niat jamak pada shalat pertama, urutan yang benar, dan kesinambungan (<em>muwalah</em>) menurut kebiasaan. Padahal mustahadhah harus mengulang bersuci sebelum shalat kedua."),
para("Dalam <em>Fathul Mu’in</em>, jeda singkat di antara dua shalat tidak merusak jamak. Ukurannya kurang dari kira-kira dua rakaat. Karena itu, bersuci ulang yang dikerjakan cepat umumnya tidak merusak jamak taqdim. Bila jedanya panjang, syarat kesinambungan tidak terpenuhi dan shalat kedua dikerjakan pada waktunya sendiri."),
para("Jamak ta’khir, yakni menggabungkan dua shalat di waktu shalat kedua, lebih longgar. Imam an-Nawawi menyebut dalam jamak ini urutan dan kesinambungan tidak disyaratkan menurut pendapat yang sahih. Perempuan mustahadhah yang sedang safar dapat memilih jamak ta’khir bila memungkinkan agar tidak terganjal syarat kesinambungan."),
para("Bagi jemaah umrah perempuan, kapas atau pembalut dan perlengkapan bersuci sebaiknya ada di tas yang dibawa sepanjang perjalanan, karena rangkaian bersuci diulang untuk setiap shalat fardhu. Wallahu a’lam bisshawab."),
cta(I),
]
print('WORDS',words(B[:-1]),len(excerpt))
json.dump({"id":I,"title":title,"content":"\n\n".join(B),"excerpt":excerpt},open(D+f'w2b2/new-{I}.json','w'),ensure_ascii=False)
