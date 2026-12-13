import subprocess,json,datetime,time,re,concurrent.futures as cf
def g(p):
    try: return json.loads(subprocess.run(["curl","-s","-m","30",f"https://portalapi.spa.gov.sa/api/v1/news?page={p}&locale=en"],capture_output=True,text=True).stdout)['data']
    except Exception: return []
rows=[]
with cf.ThreadPoolExecutor(4) as ex:
    for d in ex.map(g,range(30,330)): rows+=d
rows={x['uuid']:x for x in rows}.values()
rows=sorted(rows,key=lambda x:-x['published_at'])
l=[f"{datetime.datetime.fromtimestamp(x['published_at']):%m-%d} | {x['uuid']} | {x['title']}" for x in rows if re.search(r"umrah|pilgrim|grand mosque|rawdah|nusuk",x['title'],re.I)]
open('raw/spa_old.txt','w').write("\n".join(l)+"\n")
print(len(rows),len(l),min((datetime.date.fromtimestamp(x['published_at']) for x in rows),default=None))
print("\n".join(x[:170] for x in l if re.search(r"urge|advi|call|remind|guid|tip|health|service|umrah perform",x,re.I))[:5000])
