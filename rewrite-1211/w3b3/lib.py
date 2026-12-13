import json,re,html
BASE='/home/khaeruddien/elharamain-news/rewrite-1211/'
def load(i):
    return json.load(open(f'{BASE}backup-{i}.json'))['data']
CTA='<!-- wp:paragraph --><p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p><!-- /wp:paragraph -->'
LINK='https://news.elharamainwisata.com/'
def P(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def H(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'
def BJ(slug,title): return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="{LINK}{slug}/">{title}</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'
def pool(i):
    for x in json.load(open(BASE+'pool.json')):
        if x['id']==i: return x['link'].replace(LINK,'').strip('/'),x['title']
    raise KeyError(i)
def BJid(i):
    s,t=pool(i); return BJ(s,t)
def img(d):
    m=re.search(r'<!-- wp:image.*?<!-- /wp:image -->',(d['content']['raw'] if isinstance(d['content'],dict) else d['content']),re.S)
    return m.group(0) if m else None
def words(blocks):
    txt=' '.join(re.sub(r'<[^>]+>',' ',b) for b in blocks if 'Baca Juga' not in b and 'wp:image' not in b)
    return len(html.unescape(txt).split())
BAD=['tribun','republika','kompas','detik','antara','nu online','himpuh','arab news','cnn','saudi gazette','spa ','saudigazette','nu.or.id','beberkan','ungkap','simak','ini dia','dikutip','berdasarkan rilis','siaran pers','laman']
def check(title,excerpt,blocks):
    body='\n'.join(blocks)
    plain=re.sub(r'<[^>]+>',' ',body).lower()
    bad=[b for b in BAD if re.search(r'(?<![a-z])'+re.escape(b),plain+' '+title.lower()+' '+excerpt.lower())]
    hrefs=re.findall(r'href="([^"]+)"',body)
    ext=[h for h in hrefs if not (h.startswith(LINK) or 'api.whatsapp.com/send?phone=6281287292422' in h or h=='https://elharamainwisata.com/')]
    nopen=body.count('<!-- wp:')
    ncl=body.count('<!-- /wp:')
    return dict(bad=bad,ext=ext,words=words(blocks),h2=body.count('<h2'),bj=body.count('Baca Juga'),exlen=len(excerpt),balanced=(nopen==ncl))
def save(i,title,excerpt,blocks):
    c='\n\n'.join(blocks)
    json.dump(dict(id=i,title=title,content=c,excerpt=excerpt),open(f'{BASE}w3b3/new-{i}.json','w'),ensure_ascii=False,indent=1)
