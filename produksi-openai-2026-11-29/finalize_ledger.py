import json,datetime,csv
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
read=lambda f:json.loads((p/f).read_text())
old=read('ledger.json');live=read('live-final-audited.json')['data']
aud={x['id']:x for x in read('qc/text-audit.json')}
newids={x['id'] for x in old['new']};now=datetime.datetime.now().isoformat()
notes={
20181:('Petugas berompi dan pembatas hijau Nabawi','SPA N2738292/N2738156 M11337036; Foto: SPA'),
20182:('Koridor dalam Nabawi dengan tiang dan jemaah','SPA N2738292 M11337034; Foto: SPA'),
20183:('Pasar kurma Madinah','SPA N2738506/N2738388 M11339389; Foto: SPA'),
20184:('Kebun kurma dengan jaring hijau','SPA N2738506/N2738388 M11339386; Foto: SPA'),
20227:('Jemaah menghadap Kaabah malam; bukan klaim posisi salat imam','Drive 1ZeQ27jh6kY9ekYYo08De-vc-UR56GkpI; album15NOV12HBUS1; foto utuh padding buram, tanpa caption ilustrasi'),
20228:('Rombongan dan Kaabah serta bangunan Haram siang','Drive 1Zu4foAdv3EJuhcMGttl4hJs3OAPd9s4e; album16NOVSILVER; foto utuh padding buram, tanpa caption ilustrasi'),
20205:('Kota Makkah dengan jalan layang malam','SPA N2725570 M11225581; arsip13Nov; Foto: SPA'),
20207:('Kotak donasi berisi uang rupiah','Pexels38429806; arsip ronde-b-1121/B3/article.json identitas/lisensi'),
20209:('Uang rupiah tersusun kipas','Pexels8463694; ilustrasi keuangan bukan foto acara koperasi'),
20211:('Imam Abdullah Al-Buaijan khutbah di Nabawi','SPA N2737620/N2737582 khutbah27Nov; kredit diperbesar dan diperiksa'),
20213:('Tangan memegang rupiah','Pexels31679217; arsip ronde-b-1119/2220; bukan foto acara KNEKS'),
20215:('Pelataran bangunan warisan Al-Bassam','SPA N2738164 M11336367; rilis28Nov; Foto: SPA'),
20217:('Ponsel dan kartu bank di meja','Pexels7534379; arsip ronde-a-1113/0800; tidak diklaim UI Nusuk'),
20219:('Grafik simulasi100/500SAR pada kurs Rp4.903','Grafik data redaksi BUKAN foto; DetikHikmah28Nov mengutip26Nov13:50, bukan kurs saat ini'),
20222:('Rombongan di depan bangunan Nabawi','Drive 1H-LpXwxU0wyxSwwEuPpkDyGwcj7sPLsu albumBronze1l2M6q7bAc0o-Z_-MBOgVevs8AIYheYhp; Foto: Dokumentasi Elharamain Wisata'),
20223:('Jemaah duduk bersama pembimbing di Haram malam','Drive 10eCWNVrwNdr-R_bMrKY3YLbzac2bK-Rt albumBronze; Foto: Dokumentasi Elharamain Wisata'),
20224:('Jemaah perempuan di depan Kaabah','Drive 1AptIpKg0W3-3I8m1fTKZVeGsOshlvyg0 albumBronze; Foto: Dokumentasi Elharamain Wisata')}
for mid,service,page in [(20193,'Virtual Motawef',46),(20195,'Mosque Status',28),(20197,'Zamzam',38),(20199,'Maps',45),(20201,'Souq',31),(20203,'SIM/eSIM',39)]:
 notes[mid]=(f'Grafis cuplikan dokumen layanan {service}, bukan UI aplikasi',f'PDF resmi Kementerian Haji Saudi ServicesGuide halaman{page}; research/services-guide-live.pdf; grafis navy diberi label bukan tampilan aplikasi, BUKAN foto')
rend=[x for x in read('qc/wp-renditions.json') if x['id'] not in [20187,20191]]
for key in ['fixfiqih','fixtj']:
 m=read(key+'-replacement.json')['media'];rend.append({'id':m['id'],'url':m['media_details']['sizes']['medium_large']['source_url'],'http':200,'path':str(p/'qc'/('wp-'+str(m['id'])+'.jpg')),'source_url':m['source_url']})
photos={}
for r in rend:
 r.update(visible=notes[r['id']][0],identity_evidence=notes[r['id']][1],visual_qc='LOLOS: renditionWP768 dibaca satu per satu; objek/crop/ketajaman/kredit/kesesuaian diperiksa',dedupe='LOLOS scene-level dibanding294gambar terpakai171post7hari dan5baselinefuture; foto pengganti beda album/event dari383x/414x')
 photos[r['id']]=r
(p/'qc/final-active-renditions.json').write_text(json.dumps(rend,ensure_ascii=False,indent=2))
rows=[]
for x in sorted(live,key=lambda r:r['date']):
 if x['id']==19032:continue
 a=aud[x['id']];z=dict(x)
 z.update(owner='run_ini' if x['id'] in newids else 'baseline_tidak_diubah',source_links_read=a['external_source_links'],body_images=a['body_image_urls'],body_media_ids=a['body_media_ids'],word_count=a['word_count'],excerpt_chars=a['excerpt_chars'],text_qc=a['qc_text_issues'],overdue=x['status']=='future' and x['date']<now,edit_link=f"https://news.elharamainwisata.com/wp-admin/post.php?post={x['id']}&action=edit")
 z['photo_qc']=[photos.get(mid,{'id':mid,'scope':'baseline existing, tidak diganti; metadata dan audit read-only pada qc/live-post files'}) for mid in [x['featured_media']]+a['body_media_ids']]
 if x['id'] in [20188,20192]:z['source_note']='NU live403; sumber primer HTML utuh arsip ronde pagi29Nov benar-benar dibaca, bukan cuplikan; tidak menerobos blok'
 rows.append(z)
counts=Counter(x['status'] for x in rows);overdue=[x['id'] for x in rows if x['overdue']];valid=len(rows)-len(overdue)
summary={'checked_WIB':now,'target_daily':30,'baseline_daily':8,'baseline_series_excluded':1,'created_new':19,'new_published_automatic':sum(x['id'] in newids and x['status']=='publish' for x in rows),'new_future':sum(x['id'] in newids and x['status']=='future' for x in rows),'daily_published':counts['publish'],'daily_future_raw':counts['future'],'daily_future_valid':counts['future']-len(overdue),'daily_draft':counts['draft'],'nominal_daily_total':len(rows),'overdue_blocked_ids':overdue,'valid_daily_total':valid,'nominal_shortfall':30-len(rows),'strict_shortfall_including_overdue':30-valid}
limits=['Target30 belum tercapai: semua slot tersisa sampai23:00 terisi. Kurang3 artikel grid Umroh&Haji; tambahan tidak muat tanpa melanggar interval40menit. Tidak backdate atau menghitung produksi besok sebagai hari ini.','Penyesuaian: Nusuk08:00 ke14:00, Fiqih08:20 ke13:00, Sejarah09:40 ke15:00, TJ12:20 ke23:00.','20155 baseline tetap future11:40 lewat dan frontend404 pada13:32. Tidak diubah karena posts.update dibatasi pada post buatan run ini. Tidak digandakan, demikian juga20154.','Slot13:20 baseline20168 adalah cadangan tips resmi Saudi bukan fitur Nusuk. Lifestyle20218 memakai sumber Nusuk namun tidak dihitung ganda menjadi slot Nusuk.','MCP membuang meta jetpack_publicize_feature_enabled; tidak mengklaim autosocial off. Tidak mengubah pengaturan atau kirim laporan eksternal.','NU403live; dua artikel memakai arsip primer HTML lengkap ronde pagi29Nov.','Grafis dokumen resmi6 dan grafik hitungan1 bukan foto;16lainnya foto asli. Tidak ada foto AI.']
ledger={'summary':summary,'owner':old['owner'],'started':old['started'],'rows':rows,'series_excluded':[x for x in live if x['id']==19032],'new':[x for x in rows if x['id'] in newids],'image_audit':{'active_new_images':len(rend),'real_photos':16,'source_document_graphics':6,'data_graphics':1,'generated_ai_photos':0,'rejected_media':[{'id':20187,'reason':'AdeganIMG4143 sama eventIMG4142 di19665; DIGANTI20227'},{'id':20191,'reason':'Adegan383x sama eventIMG3840 di19721; DIGANTI20228'}],'proof':'qc/final-active-renditions.json'},'limitations':limits}
(p/'ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2))
with (p/'ledger.csv').open('w') as f:
 fields=['id','date','status','owner','title','categories','featured_media','body_media_ids','source_links_read','link','edit_link','overdue'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:x[k] for k in fields} for x in rows)
lines=['# Produksi OpenAI —29 November2026','',f'Verifikasi live: {now} WIB.','', '## Ringkasan','']
lines += [f'- {k}: {v}' for k,v in summary.items()]
lines += ['', '19 artikel baru diunggah future saat dibuat;20188 terbit otomatis13:00, bukan publish langsung. Dua pilot sudah menjadi20185/20186. Seri19032 dikecualikan. Tidak ada draf dihitung selesai.','', '## Penyesuaian dan hambatan','']+['- '+s for s in limits]
lines += ['', '## Semua artikel harian','', '|ID / tautan|WIB|Status|Asal|Kategori|Judul|Foto utama|Sisipan|','|---|---|---|---|---|---|---|---|']
for x in rows:
 lines.append(f"|[{x['id']}](https://news.elharamainwisata.com/?p={x['id']}) / [edit]({x['edit_link']})|{x['date'][11:16]}|{x['status']}{' OVERDUE' if x['overdue'] else ''}|{x['owner']}|{','.join(map(str,x['categories']))}|{x['title']}|{x['featured_media']}|{','.join(map(str,x['body_media_ids'])) or '—'}|")
lines += ['', '## Audit visual baru —23 rendition akhir','', 'Semua rendition berikut HTTP200 dan dilihat satu per satu, bukan hanya foto lokal.','']
for r in rend:lines.append(f"- **{r['id']} LOLOS**: {r['visible']}. Bukti identitas: {r['identity_evidence']}. [Rendition WP]({r['url']}); lokal qc/wp-{r['id']}.jpg.")
lines += ['', 'DIGANTI20187→20227 dan20191→20228: adegan sama dengan foto25/26Nov walau beda sudut. Media lama tidak dihapus. Frontend20188HTTP200 menampilkan foto pengganti.','', '## Bukti','', '- ledger.json / ledger.csv: ID, judul, kategori, sumber terbaca, status live, waktuWIB, featured/bodymedia, QC.','- baseline.json:8harian+1seri saat awal; live-final-audited.json: hasil akhir28termasukseri.','- recent-14days.json:328post termasukseri untuk dedupe topik.','- qc/text-audit.json:19baru lolos jumlahkata, excerpt, pembuka, CTA, tag34, tanpa subjudul/bullet.','- qc/link-audit.json:34tautan,32HTTP200,2NU403denganarsipprimerutuh.','- qc/used-contact-1.jpg sampai6:294gambar terpakai171post7hari dilihat untuk adegan sama, bukan cuma duplikasi file.','- research/: sumber primer HTML/JSON/PDF yang dibaca.','- *-created.json: payload dan respons WordPress; fixfiqih/fixtj-replacement.json: penggantian foto.','- qc/frontend-final.json:20188foto baru tampil,20155masih404.','', 'Tidak mengubah scheduler/default model/seri, tidak mengirim WA/email/DM.']
(p/'REPORT.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(summary,indent=2));print(p/'REPORT.md')
