import subprocess,re,html,glob,concurrent.futures as cf
used=set()
for f in glob.glob('/home/khaeruddien/elharamain-news/ronde-*/*/article.json'):
    used|={int(x) for x in re.findall(r'himpuh\.or\.id/blog/detail/(\d+)',open(f,errors='ignore').read())}
def g(n):
    t=subprocess.run(["curl","-sL","-m","20",f"https://himpuh.or.id/blog/detail/{n}/x"],capture_output=True,text=True,errors="ignore").stdout
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S); s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    m=re.search(r'Kategori: (.{0,60}?) · Ditulis pada: (\d+ \w+ \d{4})',s)
    ti=re.search(r'<title>(.*?)</title>',t,re.S)
    return (n,m.group(1),m.group(2),html.unescape(ti.group(1)).strip().replace(' | HIMPUH','')[:100]) if m and ti else None
ids=[n for n in list(range(4650,4900))+list(range(4900,5560)) if n not in used]
with cf.ThreadPoolExecutor(8) as ex: r=[x for x in ex.map(g,ids) if x]
for x in r:
    if re.search(r'Tips|Panduan|Umrah',x[1]) and re.search(r'umrah|umroh|tawaf|sa.i|ihram|miqat|nabawi|masjidil|koper|bagasi|makkah|madinah|jemaah',x[3],re.I) and not re.search(r'travel|PPIU|haji',x[3],re.I): print(x[0],'|',x[2],'|',x[3])
