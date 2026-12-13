import json, urllib.request, urllib.parse, re, sys, os
UA="ElharamainPhotoResearch/1.0 (research script)"
titles=[l.strip() for l in open(sys.argv[1]) if l.strip()]
outdir=sys.argv[2]
for i in range(0,len(titles),20):
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"500","format":"json","titles":"|".join(titles[i:i+20])})
    d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA})))
    for p in d["query"]["pages"].values():
        ii=p.get("imageinfo",[{}])[0]; m=ii.get("extmetadata",{})
        g=lambda k: re.sub(r"\s+"," ",re.sub("<[^>]+>","",m.get(k,{}).get("value","")))[:220]
        key=re.sub(r"[^A-Za-z0-9]+","_",p["title"][5:])[:50]
        print(key,"|",p["title"],"|",ii.get("width"),"x",ii.get("height"),"|",g("LicenseShortName"),"|",g("Artist"),"|",g("DateTimeOriginal"),"|",g("ImageDescription"),"|",ii.get("url"))
        if ii.get("thumburl"):
            req=urllib.request.Request(ii["thumburl"],headers={"User-Agent":UA})
            try: open(f"{outdir}/{key}.jpg","wb").write(urllib.request.urlopen(req).read())
            except Exception as e: print("thumbfail",key,e)
