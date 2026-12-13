import sys,json,re,html
from collections import Counter
d=json.load(sys.stdin)['data']
c=d['content']
t=re.sub(r'<!--.*?-->',' ',c,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t))
print(d['id'],d['status'],d['slug'],'|',d['title'])
print(' words',len(t.split()),'h2',c.count('<h2'),'excerpt',len(d['excerpt']),'feat',d['featured_media'],'cat',d['categories'],'tags',d['tags'])
op=re.findall(r'<!-- wp:(\w+)',c);cl=re.findall(r'<!-- /wp:(\w+)',c)
print(' balanced',Counter(op)==Counter(cl),dict(Counter(op)))
print(' links',re.findall(r'href="([^"]+)"',c))
print(' pembuka',c.count('<strong>ELHARAMAIN NEWS</strong> –'),'media-names',bool(re.search(r'tribun|republika|kompas|detik|antara|himpuh',c,re.I)))
