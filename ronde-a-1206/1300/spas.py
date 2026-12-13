import subprocess,json,datetime,time,re
rows=[]; T=time.time()
for p in range(1,160):
    try: d=json.loads(subprocess.run(["curl","-s","-m","20",f"https://portalapi.spa.gov.sa/api/v1/news?page={p}&locale=en"],capture_output=True,text=True).stdout)['data']
    except Exception as e: print('err',p); break
    if not d: break
    rows+=d
    if d[-1]['published_at']<datetime.datetime(2026,11,22).timestamp() or time.time()-T>95: break
open('/home/khaeruddien/elharamain-news/ronde-a-1206/1300/raw/spa_all.txt','w').write("\n".join(f"{datetime.datetime.fromtimestamp(x['published_at']):%m-%d} | {x['uuid']} | {x['title']}" for x in rows))
l=[f"{datetime.datetime.fromtimestamp(x['published_at']):%m-%d} | {x['uuid']} | {x['title']}" for x in rows if re.search(r'umrah (performer|pilgrim)|worshippers to|urges? (pilgrims|worshippers|umrah|visitors)|Hajj and Umrah.*(urge|call|advis|remind|clarif)|(grand|prophet).*mosque.*(urge|remind|guid|advis|call)',x['title'],re.I)]
open('/home/khaeruddien/elharamain-news/ronde-a-1206/1300/raw/spa_old.txt','w').write("\n".join(l))
print(len(rows), datetime.datetime.fromtimestamp(rows[-1]['published_at']) if rows else None,len(l))
print("\n".join(x[:180] for x in l[:45]))
