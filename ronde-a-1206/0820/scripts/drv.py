import sys,re,subprocess,html
t=subprocess.run(['curl','-sL','-m','40',f'https://drive.google.com/embeddedfolderview?id={sys.argv[1]}#list'],capture_output=True,text=True).stdout
for u,n in re.findall(r'<a href="([^"]+)".*?<div class="flip-entry-title">(.*?)</div>',t,re.S):
    m=re.search(r'(?:folders|file/d)/([\w-]+)',u)
    print(('D' if 'folders' in u else 'F'),m.group(1) if m else u,html.unescape(n))
