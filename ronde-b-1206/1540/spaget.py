import json,sys,re,html,datetime,subprocess
for u in sys.argv[1:]:
    loc="en"
    if ":" in u: u,loc=u.split(":")
    r=subprocess.run(["curl","-s","-m","30",f"https://portalapi.spa.gov.sa/api/v1/news/{u}?locale={loc}"],capture_output=True,text=True).stdout
    open(u+".json","w").write(r)
    try: d=json.loads(r);d=d.get("data",d)
    except Exception: print(u,"fail",r[:100]);continue
    if not d.get("title"): print(u,"fail",r[:100]);continue
    print("=====",u,d["title"],datetime.datetime.fromtimestamp(d["published_at"]).date(),"imgs:",len(d.get("media_images") or []))
    c=d.get("content") or ""
    print(re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",c)))[:1500])
