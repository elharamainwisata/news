import sys,re,html
t=open(sys.argv[1]).read()
t=re.sub(r'(?s)<(script|style|svg)[^>]*>.*?</\1>',' ',t)
t=re.sub(r'<[^>]+>','\n',t)
L=[re.sub(r'\s+',' ',html.unescape(x)).strip() for x in t.split('\n')]
L=[x for x in L if x]
out=[]
for x in L:
    if not out or out[-1]!=x: out.append(x)
open(sys.argv[2],'w').write('\n'.join(out))
print(sys.argv[2],len(out),sum(map(len,out)))
