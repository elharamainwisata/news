import re,subprocess,html,sys
def ls(i):
    t=subprocess.run(["curl","-sL","-m","60",f"https://drive.google.com/embeddedfolderview?id={i}#list"],capture_output=True,text=True,errors="ignore").stdout
    out=[]
    for m in re.finditer(r'<a href="([^"]+)".*?<div class="flip-entry-title">(.*?)</div>',t,re.S):
        u,n=m.group(1),html.unescape(m.group(2))
        f=re.search(r'/folders/([\w-]+)',u)
        if f: out.append(('D',f.group(1),n))
        else:
            g=re.search(r'/d/([\w-]+)',u)
            if g: out.append(('F',g.group(1),n))
    return out
for i in sys.argv[1:]:
    r=ls(i); print("##",i,len(r))
    open(f"/home/khaeruddien/elharamain-news/ronde-b-1206/1820/raw/ls_{i[:6]}.txt","w").write("".join(" ".join(x)+"\n" for x in r))
    from collections import Counter
    print(Counter((x[0],x[2].rsplit('.',1)[-1].lower() if x[0]=='F' else 'dir') for x in r))
    for x in r:
        if x[0]=='D': print(" ".join(x))
    for x in r[:5]+r[-3:]: print(x[0],x[2])
