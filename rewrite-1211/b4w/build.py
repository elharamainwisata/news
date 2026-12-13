import json,re,html,sys
ROOT='/home/khaeruddien/elharamain-news/rewrite-1211/'
OUT=ROOT+'b4w/'
CTA='<!-- wp:paragraph -->\n<p><em>Ingin berangkat umrah atau haji plus dengan bimbingan sesuai sunnah? Konsultasikan rencana ibadah Anda bersama Elharamain Wisata melalui <a href="https://api.whatsapp.com/send?phone=6281287292422">WhatsApp</a> atau lihat <a href="https://elharamainwisata.com/">pilihan paket</a>.</em></p>\n<!-- /wp:paragraph -->'
pool={x['id']:x for x in json.load(open(ROOT+'pool.json'))}
def P(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def H(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'
def BJ(i):
    x=pool[i]
    return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="{x["link"]}">{x["title"]}</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'
L='<strong>ELHARAMAIN NEWS</strong> – '
def build(id,title,excerpt,blocks,img=None):
    parts=[]
    for b in blocks:
        parts.append(b)
    content='\n\n'.join(parts+[CTA])
    txt=re.sub(r'<[^>]+>',' ',content)
    txt=html.unescape(txt)
    words=len(re.findall(r'\S+',txt))
    lead=re.sub(r'<[^>]+>','',blocks[0]).replace('ELHARAMAIN NEWS – ','')
    json.dump({'id':id,'title':title,'content':content,'excerpt':excerpt},open(OUT+f'{id}.json','w'),ensure_ascii=False)
    body=re.sub(r'<!-- wp:quote -->.*?<!-- /wp:quote -->','',content,flags=re.S).replace(CTA,'')
    bw=len(re.findall(r'\S+',html.unescape(re.sub(r'<[^>]+>',' ',body))))
    print(id,'body',bw,'words',words,'excerpt',len(excerpt),'lead words',len(lead.split()),'H2',content.count('<h2'),'BJ',content.count('Baca Juga'))
