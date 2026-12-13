import re,html,sys,urllib.request
n=int(sys.argv[1])
for u in sys.argv[2:]:
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode('utf8','ignore')
    except Exception as e: print(u,e); continue
    s=re.sub(r'(?s)<(script|style).*?</\1>','',s)
    t=re.search(r'<title>(.*?)</title>',s,re.S)
    ps=[html.unescape(re.sub(r'<[^>]+>','',p)).strip() for p in re.findall(r'(?s)<p[^>]*>(.*?)</p>',s)]
    ps=[p for p in ps if len(p)>50]
    d=re.findall(r'(\d{1,2} (?:Nov|Des|Dec|November|Desember|December) 2026|2026-1[12]-\d\d)',s)
    print("==",u,'\n',html.unescape(t.group(1).strip() if t else ''),'|',d[:3])
    print(' '.join(ps)[:n])
