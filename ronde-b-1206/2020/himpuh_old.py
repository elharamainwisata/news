import subprocess,re,html,glob,concurrent.futures as cf
used=set()
for f in glob.glob('../../ronde-*-1[12]*/*/article.json'):
    used|={int(x) for x in re.findall(r'himpuh\.or\.id/blog/detail/(\d+)',open(f).read())}
used|={5444,5134,5312,5058}
def g(n):
    t=subprocess.run(["curl","-sL","-m","25",f"https://himpuh.or.id/blog/detail/{n}/x"],capture_output=True,text=True,errors="ignore").stdout
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S); s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    m=re.search(r'Kategori: (.{0,60}?) · Ditulis pada: (\d+ \w+ \d{4})',s)
    ti=re.search(r'<title>(.*?)</title>',t,re.S)
    return (n,m.group(1),m.group(2),html.unescape(ti.group(1)).strip()[:100]) if m and ti else None
ids=[n for n in range(4300,4900) if n not in used]
with cf.ThreadPoolExecutor(6) as ex: r=[x for x in ex.map(g,ids) if x]
r=[x for x in r if re.search(r'Tips|Panduan|Ibadah|Wisata|Sejarah',x[1])]
open('raw/himpuh_old.txt','w').write("".join(" | ".join(map(str,x))+"\n" for x in r))
print(len(r))
for x in r:
    if re.search(r'umrah|umroh|tawaf|ihram|miqat|nabawi|haram|raudhah|visa|paspor|koper|bagasi|doa|makkah|madinah',x[3],re.I): print(x[0],x[2],x[3][:90])
