import json,re,sys
D='/home/khaeruddien/elharamain-news/rewrite-1211/'
pool={x['id']:x for x in json.load(open(D+'pool.json'))}
CTA='<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'
IMG16752='<!-- wp:image {"id":16747,"sizeSlug":"large","linkDestination":"none","align":"center"} --><figure class="wp-block-image aligncenter size-large"><img src="https://news.elharamainwisata.com/wp-content/uploads/2026/11/hikmah.jpg" alt="Jemaah laki-laki dan perempuan salat berjajar di pelataran Masjidil Haram pada malam hari dengan gedung-gedung hotel di belakangnya" class="wp-image-16747"/></figure><!-- /wp:image -->'
def p(t): return '<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->'%t
def h2(t): return '<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>%s</strong></h2>\n<!-- /wp:heading -->'%t
def bj(i):
    x=pool[i]
    return '<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="%s">%s</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'%(x['link'],x['title'])
def build(a):
    blocks=[];words=0;h=0;b=0
    for kind,val in a['body']:
        if kind=='p': blocks.append(p(val)); words+=len(re.sub(r'<[^>]+>','',val).split())
        elif kind=='h2': blocks.append(h2(val)); h+=1
        elif kind=='bj': blocks.append(bj(val)); b+=1
        elif kind=='raw': blocks.append(val)
    if a.get('cta'): blocks.append(CTA)
    return '\n\n'.join(blocks),words,h,b
exec(open(D+'w4b1/articles.py',encoding='utf-8').read())
out={}
for id_,a in ARTICLES.items():
    c,w,h,b=build(a)
    ex=a['excerpt']
    txt=re.sub(r'<[^>]+>',' ',c)
    bad=[s for s in ['Tribun','Republika','Kompas','Detik','detik','Antara','NU Online','HIMPUH','Himpunan Penyelenggara','Arab News','CNN','Liputan6','Middle East','Gulf','CNBC','dilansir','dikutip','Metro','Kontan','iNews'] if s in txt or s in a['title'] or s in ex]
    ext=re.findall(r'href="([^"]+)"',c)
    ext=[u for u in ext if not (u.startswith('https://news.elharamainwisata.com') or 'api.whatsapp.com/send?phone=6281287292422' in u or u=='https://elharamainwisata.com/')]
    print(id_,'words',w,'h2',h,'bj',b,'excerpt',len(ex),'bad',bad,'extlinks',ext,'leadwords',len(re.sub(r'<[^>]+>','',a['body'][0][1]).replace('ELHARAMAIN NEWS –','').split()) )
    out[id_]={'id':id_,'title':a['title'],'content':c,'excerpt':ex}
    json.dump(out[id_],open(D+'w4b1/new-%d.json'%id_,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
