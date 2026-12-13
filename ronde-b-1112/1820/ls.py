import sys,re,urllib.request
def ls(fid):
    h=urllib.request.urlopen(f"https://drive.google.com/embeddedfolderview?id={fid}").read().decode()
    out=[]
    for m in re.finditer(r'<a href="([^"]+)"[^>]*>.*?<div class="flip-entry-title">([^<]*)</div>',h,re.S):
        u,n=m.groups()
        i=re.search(r'/(?:folders|d)/([\w-]+)',u)
        out.append(('D' if 'folders' in u else 'F', i.group(1) if i else u, n))
    return out
for fid in sys.argv[1:]:
    r=ls(fid); print('==',fid,len(r))
    for t,i,n in r: print(t,i,n)
