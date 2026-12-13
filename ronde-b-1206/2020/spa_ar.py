import subprocess,json,datetime,time,re
rows=[]
for p in range(1,81):
    try: d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://portalapi.spa.gov.sa/api/v1/news?page={p}&locale=ar"],capture_output=True,text=True).stdout)['data']
    except Exception as e: print('err',p,str(e)[:60]); break
    if not d: break
    rows+=d
    if datetime.datetime.fromtimestamp(d[-1]['published_at'])<datetime.datetime(2026,12,2,0,0): break
    time.sleep(0.3)
open('raw/spa_ar.txt','w').write("".join(f"{datetime.datetime.fromtimestamp(x['published_at']):%m-%d %H:%M} | {x['uuid']} | {x['title']}\n" for x in rows))
kw=re.compile("معتمر|العمرة|المسجد الحرام|المسجد النبوي|ضيوف الرحمن|نسك")
l=[x for x in open('raw/spa_ar.txt').read().splitlines() if kw.search(x)]
print(len(rows),len(l)); print("\n".join(x[:200] for x in l[:80]))
