import subprocess,json,urllib.request,re,datetime,time
rows=[]
for p in range(1,61):
    try: d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://portalapi.spa.gov.sa/api/v1/news?page={p}&locale=en"],capture_output=True,text=True).stdout)['data']
    except Exception as e: print('err',p,str(e)[:60]); break
    if not d: break
    rows+=d
    if datetime.datetime.fromtimestamp(d[-1]['published_at'])<datetime.datetime(2026,12,3,0,0): break
    time.sleep(0.3)
open('spa.txt','w').write("".join(f"{datetime.datetime.fromtimestamp(x['published_at']):%m-%d %H:%M} | {x['uuid']} | {x['title']}\n" for x in rows))
kw=re.compile(r"umrah|hajj|pilgrim|grand mosque|prophet|makkah|madinah|nusuk|haramain|two holy|quran|rawdah|zamzam|mosque|muslim world",re.I)
l=[x for x in open('spa.txt').read().splitlines() if kw.search(x)]
open('spa_kw.txt','w').write("\n".join(l)+"\n")
print(len(rows),len(l))
print("\n".join(x[:170] for x in l[:70]))
