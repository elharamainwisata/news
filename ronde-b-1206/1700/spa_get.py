import json,sys,re,html,subprocess
for i in sys.argv[1:]:
    t=subprocess.run(["curl","-s","-m","30",f"https://portalapi.spa.gov.sa/api/v1/news/{i}?locale=en"],capture_output=True,text=True).stdout
    try:
        d=json.loads(t)['data']; print('=====',i,d.get('title')); print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',html.unescape(d.get('content') or '')))[:1300])
    except Exception as e: print(i,e)
