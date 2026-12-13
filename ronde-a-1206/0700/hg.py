import json,urllib.request,re,html
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60))
for p in (1,2,3):
    try: r=get(f"https://haji.go.id/api/news?page={p}&limit=20")
    except Exception as e: print(e);continue
    for n in r['data']['news']:
        if n['publishDate']<'2026-12-01': continue
        c=html.unescape(re.sub('<[^>]+>',' ',n.get('content') or ''))
        if len(c)<100:
            c=html.unescape(re.sub('<[^>]+>',' ',get("https://haji.go.id/api/news/"+n['slug'])['data']['content']))
        m=re.search(r'\bdam\b|paket c|sofa|kelas c',c,re.I)
        if m:
            print(n['publishDate'][:16],n['title'][:90],n['slug'])
            for x in list(re.finditer(r'\bdam\b|paket c|sofa|kelas c',c,re.I))[:3]: print('    ..',' '.join(c[max(0,x.start()-150):x.end()+150].split()))
