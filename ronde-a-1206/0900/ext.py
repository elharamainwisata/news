import sys,re,html
t=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
t=re.sub(r'(?s)<(script|style|nav|header|footer).*?</\1>','',t)
ps=re.findall(r'(?s)<(?:p|blockquote|li|h1|h2)[^>]*>(.*?)</(?:p|blockquote|li|h1|h2)>',t)
out=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',p))).strip() for p in ps]
print('\n'.join(o for o in out if len(o)>20))
