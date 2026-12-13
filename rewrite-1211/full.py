import json,sys,re
for id in sys.argv[1:]:
    d=json.load(open(f'rewrite-1211/raw-{id}.json'))['data']
    c=d['content']
    blocks=c.split('\n\n')
    print("=== ",id,d['title'])
    for i,b in enumerate(blocks):
        t=re.sub(r'<[^>]+>','',re.sub(r'<!--.*?-->','',b)).strip()
        print(f"[{i}] {t}")
