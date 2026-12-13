import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
ps=[html.unescape(re.sub('<[^>]+>','',p)).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>',t,re.S)]
ps=[p for p in ps if len(p)>60]
print('\n'.join(ps)[:int(sys.argv[2])])
