import json,re,sys,html
D='/home/khaeruddien/elharamain-news/rewrite-1211/'
pool={x['id']:x for x in json.load(open(D+'pool.json'))}

def para(t): return f'<!-- wp:paragraph --><p>{t}</p><!-- /wp:paragraph -->'
def h2(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>{t}</strong></h2>\n<!-- /wp:heading -->'
def bj(i):
    x=pool[i]
    return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p><strong>Baca Juga :</strong> <a href="{x["link"]}">{html.escape(x["title"],quote=False)}</a></p>\n<!-- /wp:paragraph --></blockquote>\n<!-- /wp:quote -->'

def old(i):
    return open(D+f'w2b2/old-{i}.html').read()
def images(i): return re.findall(r'<!-- wp:image .*?<!-- /wp:image -->',old(i),flags=re.S)
def cta(i):
    return re.findall(r'<!-- wp:paragraph --><p><em>Ingin berangkat.*?<!-- /wp:paragraph -->',old(i),flags=re.S)[-1]

def words(blocks):
    t=' '.join(blocks)
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'<figure.*?</figure>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
    return len(t.split())
