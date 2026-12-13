import json,subprocess,re
ids=[21422,21431,21441,21445,21447,22253,22261,22263,22269,22271,22273,22279,22281]
for id in ids:
    pre=json.load(open(f'rewrite-1211/pre-h2-{id}.json'))['data']
    r=subprocess.run(['python3','backup/wp.py','posts.get',json.dumps({"id":id,"context":"edit"})],capture_output=True,text=True)
    now=json.loads(r.stdout)['data']
    pc,nc=pre['content'],now['content']
    cnt=lambda s,p:len(re.findall(p,s))
    para=(cnt(pc,'<!-- wp:paragraph -->'),cnt(nc,'<!-- wp:paragraph -->'))
    quote=(cnt(pc,'<!-- wp:quote -->'),cnt(nc,'<!-- wp:quote -->'))
    hs=re.findall(r'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>(.*?)</strong></h2>\n<!-- /wp:heading -->',nc)
    stripped=re.sub(r'<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>.*?</strong></h2>\n<!-- /wp:heading -->\n\n','',nc)
    same=stripped==pc
    meta=all(pre[k]==now[k] for k in ('title','excerpt','slug','status','featured_media','tags','categories'))
    print(id,para,quote,len(hs),'body-identik' if same else 'BEDA',meta,hs)
