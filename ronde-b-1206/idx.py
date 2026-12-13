import re,subprocess,html
for u in ["https://www.detik.com/hikmah/haji-dan-umrah","https://www.antaranews.com/tag/umrah","https://www.antaranews.com/tag/bpkh","https://www.detik.com/hikmah/kisah","https://www.nu.or.id/haji","https://khazanah.republika.co.id/","https://kemenag.go.id/nasional","https://www.detik.com/hikmah/indeks"]:
    t=subprocess.run(["curl","-sL","-m","30","-A","Mozilla/5.0",u],capture_output=True,text=True,errors="ignore").stdout
    seen=[]
    for m in re.finditer(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>',t,re.S):
        s=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',m.group(2)))).strip()
        if len(s)>35 and m.group(1) not in [x[0] for x in seen]: seen.append((m.group(1),s))
    print("==",u,len(t),len(seen))
    for l,s in seen[:14]: print(s[:110],'|',l[:110])
