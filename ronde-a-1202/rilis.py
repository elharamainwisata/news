import json,urllib.request,concurrent.futures as cf
provs="dki jabar banten jateng jatim diy sumut sumbar riau kepri jambi sumsel babel lampung kalbar kalteng kalsel kaltim gorontalo sulut sulteng sulbar sulsel sultra bali ntb ntt maluku malut papua pabar aceh bengkulu".split()
def get(p):
    host="haji.go.id" if p=="pusat" else f"{p}.haji.go.id"
    lim=50 if p=="pusat" else 10
    try:
        r=urllib.request.Request(f"https://{host}/api/news?page=1&limit={lim}",headers={"User-Agent":"Mozilla/5.0"})
        d=json.load(urllib.request.urlopen(r,timeout=40))
        return [(n.get('publishDate',''),p,n.get('title','').replace('\n',' '),n.get('slug','')) for n in d['data']['news']]
    except Exception as e: return [("",p,"ERR "+str(e)[:60],"")]
rows=[]
with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(get,["pusat"]+provs): rows+=r
rows.sort(reverse=True)
with open('rilis.txt','w') as f:
    for r in rows: f.write(" | ".join(r)+"\n")
print(len(rows))
