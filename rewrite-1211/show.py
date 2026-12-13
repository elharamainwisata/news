import json,sys,re
id=sys.argv[1]
d=json.load(open(f'rewrite-1211/raw-{id}.json'))['data']
c=d['content'] if isinstance(d['content'],str) else d['content']['raw']
blocks=[b for b in re.split(r'\n\n',c)]
print("ID",id,d['title'],d['status'])
words=0
for i,b in enumerate(blocks):
    kind=b.split('\n')[0]
    txt=re.sub(r'<[^>]+>','',b)
    txt=re.sub(r'<!--.*?-->','',txt).strip()
    n=len(txt.split())
    if kind.startswith('<!-- wp:paragraph'): words+=n
    print(i,kind[:30],n,txt[:90].replace('\n',' '))
print("PARA WORDS",words)
