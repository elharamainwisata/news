import sys,json,re,html,urllib.request
code=sys.argv[1]
d=json.load(urllib.request.urlopen(f"https://kemenag.go.id/api/articles/{code}",timeout=30))['data']
for k in ['title','path','published_at','publish_date','date','caption','author','editor']:
    if k in d: print(k,':',d[k])
print({k:(str(v)[:80]) for k,v in d.items() if k not in ('content','body')})
c=d.get('content') or d.get('body') or ''
c=re.sub(r'</p>|<br\s*/?>','\n',c); print(html.unescape(re.sub('<[^>]+>','',c)))
