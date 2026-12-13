from pathlib import Path
from html import escape, unescape
from html.parser import HTMLParser
from urllib.parse import urlparse
import json,re,hashlib
from datetime import datetime, timezone
from PIL import Image

ROOT=Path(__file__).parent
manifest=json.loads((ROOT/'research/pilot-manifest.json').read_text())
ASSETS=[
 [
 {'file':'utama-pengaturan-jalur-jemaah-nabawi.jpg','role':'featured','spa_id':'M11337036','alt':'Petugas mengatur jemaah di antara pembatas hijau di pelataran Masjid Nabawi, Madinah','seen':'Petugas berompi berdiri di sisi pembatas hijau; jemaah berjalan dan duduk di pelataran beratap payung Masjid Nabawi.','crop':'(0,166,1600,1066) -> 1600x900'},
 {'file':'sisipan-koridor-masjid-nabawi.jpg','role':'inline','spa_id':'M11337034','alt':'Jemaah berjalan melewati deretan tiang dan lampu di koridor dalam Masjid Nabawi','seen':'Jemaah berjalan di koridor berkarpet di antara tiang berwarna putih, lampu gantung, dan dinding berkaligrafi di dalam Masjid Nabawi.','crop':'(0,265,1066,1597), portrait near 4:5'}
 ],
 [
 {'file':'utama-pasar-kurma-madinah.jpg','role':'featured','spa_id':'M11339389','alt':'Beragam kurma dijajakan dalam wadah berlapis plastik di pasar dalam rilis produksi kurma Wilayah Madinah','seen':'Aneka kurma berwarna cokelat dan kehitaman memenuhi wadah terbuka; orang-orang tampak di belakang lapak beratap.','crop':'(220,0,1600,776) -> 1600x900'},
 {'file':'sisipan-pohon-kurma-madinah.jpg','role':'inline','spa_id':'M11339386','alt':'Tandan buah kurma berbalut jaring hijau menggantung di pohon dalam rilis Wilayah Madinah','seen':'Pohon kurma berdaun hijau memiliki tandan buah yang dibungkus jaring hijau, dengan rumput di bawahnya.','crop':'(0,266,1066,1598), portrait near 4:5'}
 ]
]
class Text(HTMLParser):
 def __init__(self): super().__init__(); self.parts=[]
 def handle_data(self,data): self.parts.append(data)

checks=[]
for index,a in enumerate(manifest):
 folder=ROOT/a['key']
 content=(folder/'content.html').read_text()
 source=json.loads((ROOT/'research'/(a['main']+'-live.json')).read_text())['data']
 source_images=source['media_images']['files']
 images={}
 for n,img in enumerate(ASSETS[index],1):
  entry=next(e for e in source_images if e['file']['uuid']==img['spa_id'])
  path=folder/img['file']
  with Image.open(path) as im: dimensions=list(im.size)
  images[str(n)]={**img,'file':str(path),'local_src':img['file'],'dimensions':dimensions,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'caption':'','credit_in_image':'Foto: SPA','source_photo_url':entry['file']['path'],'identity_evidence':entry['caption'],'source_public':a['source_public'],'visual_audit':'LOLOS setelah revisi crop; final dilihat satu per satu','duplicate_check':'Tidak ditemukan gambar/adegan sama dalam 341 media unggahan WP 22-29 Nov yang ditinjau lewat 9 contact sheet; bukan jaminan seluruh gambar lama yang dipakai ulang','licensing_basis':'Foto resmi SPA dari rilis peristiwa yang sama, sesuai kebijakan redaksi; kredit kecil di dalam foto; tidak mengklaim CC0.'}
 inline=images['2']
 block='<!-- wp:image {"sizeSlug":"large","linkDestination":"none"} -->\n<figure class="wp-block-image size-large"><img src="'+escape(inline['local_src'],quote=True)+'" alt="'+escape(inline['alt'],quote=True)+'"/></figure>\n<!-- /wp:image -->'
 content=content.replace('<!-- LOCAL_REVIEW_IMAGE_AFTER_PARAGRAPH_4 -->',block)
 (folder/'content.html').write_text(content)
 parser=Text();parser.feed(content);txt=' '.join(parser.parts);words=len(txt.split())
 urls=re.findall('href="([^"]+)"',content)
 internal=[u for u in urls if urlparse(u).hostname=='news.elharamainwisata.com']
 external=[u for u in urls if urlparse(u).hostname not in ['news.elharamainwisata.com','elharamainwisata.com','api.whatsapp.com']]
 banned=[s for s in ['Di tengah','Dalam era','Hal ini menunjukkan','Perlu diketahui','Secara keseluruhan','Dengan demikian','Pada akhirnya','luar biasa','langkah strategis','momen berharga','—'] if s.lower() in txt.lower()]
 assert 450<=words<=600,(a['key'],words)
 assert 60<=len(a['title'])<=100
 assert 140<=len(a['excerpt'])<=160
 assert len(external)==1
 assert 1<=len(internal)<=2
 assert not re.search(r'<h[1-6]|<ul|<ol|%%IMG',content)
 assert not banned
 assert '<strong>ELHARAMAIN NEWS</strong> –' in content
 assert 34 in a['tags']
 a.update({'word_count':words,'content_file':str(folder/'content.html'),'images':images,'source_publication_utc':datetime.fromtimestamp(source['published_at'],timezone.utc).isoformat(),'sources':[a['source_public'],a['source_api']]+(['https://haj.gov.sa/en/Al-Madinah-Al-Munawwarah/Information-About-the-Prophets-Mosque'] if index==0 else [])+a.get('supplementary_sources',[]),'written_by':'OpenAI/Codex in this delegated run only; no persistent config changed','meta':{'jetpack_publicize_feature_enabled':False},'review_needed':'Bos/Pemred editorial review; upload explicitly not authorized, no WordPress image rendition audit'})
 (folder/'article.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))
 title=escape(a['title'])
 featured=images['1']
 head='<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title><style>body{max-width:820px;margin:32px auto;padding:0 20px;font:18px/1.7 Georgia,serif;color:#17283c}h1{font:700 32px/1.25 system-ui}img{max-width:100%;height:auto}figure{margin:25px auto;text-align:center}figure img{max-height:640px;width:auto}small{font:13px system-ui;color:#536277}a{color:#165c8f}.notice{padding:12px;background:#e7eef5;font:14px/1.5 system-ui}</style><div class="notice">DRAF LOKAL UNTUK REVIEW BOS. Tidak diunggah, tidak terjadwal, tidak diterbitkan.</div><h1>'+title+'</h1><p><small>'+escape(a['excerpt'])+'</small></p><img src="'+escape(featured['local_src'],quote=True)+'" alt="'+escape(featured['alt'],quote=True)+'">'
 (folder/'review.html').write_text(head+content+'</html>')
 checks.append({'article':a['key'],'word_count_including_CTA':words,'title_chars':len(a['title']),'excerpt_chars':len(a['excerpt']),'internal_links':len(internal),'external_source_links':len(external),'banned_phrases':banned,'gutenberg_paragraphs':content.count('<!-- wp:paragraph -->'),'images_local':2,'status':'LOCAL CHECKS PASS; WordPress rendering not tested'})
(ROOT/'validation.json').write_text(json.dumps(checks,indent=2))
links=''.join('<li><a href="'+escape(a['key'])+'/review.html">'+escape(a['title'])+'</a></li>' for a in manifest)
(ROOT/'index.html').write_text('<!doctype html><html lang="id"><meta charset="utf-8"><title>Pilot OpenAI 29 Nov 2026</title><body style="max-width:850px;margin:40px auto;font:18px/1.6 system-ui"><h1>Pilot artikel OpenAI</h1><p>Dua draf lokal, bukan jadwal penerbitan. Baca REPORT.md untuk sumber dan batas verifikasi.</p><ol>'+links+'</ol></body></html>')
print(json.dumps(checks,indent=2))
