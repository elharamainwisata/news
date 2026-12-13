import re,subprocess,html,glob,os,io
t=subprocess.run(["curl","-sL","-m","60","https://drive.google.com/embeddedfolderview?id=1vD09YXp1ae-7-rfp3OSL0gcomkDpCSiR#list"],capture_output=True,text=True).stdout
it=[(i,html.unescape(n)) for i,n in re.findall(r'<a href="https://drive.google.com/file/d/([^/"]+)/view.*?flip-entry-title">(.*?)</div>',t,re.S)]
print(len(it))
base="/home/khaeruddien/elharamain-news"
blob=""
for pat in ["ronde-*-120*","ronde-*-113*","ronde-*-112[6-9]","*120*","susulan*"]:
    for d in glob.glob(base+"/"+pat):
        for f in glob.glob(d+"/**/*",recursive=True):
            if f.endswith(('article.json','PILIHAN.txt','POSTED.txt','.md')) and os.path.isfile(f): blob+=open(f,errors='ignore').read()
used=[k for k,(i,n) in enumerate(it) if i in blob or (len(n)>20 and n in blob)]
print("used idx",used)
open('hajidx.tsv','w').write(''.join(f"{k}\t{i}\t{n}\n" for k,(i,n) in enumerate(it)))
