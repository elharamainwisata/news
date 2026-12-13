import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',t,flags=re.S)
out=[]
for m in re.findall(r'<(?:p|h1|h2|h3|li)[^>]*>(.*?)</(?:p|h1|h2|h3|li)>',t,re.S):
  s=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',m))).strip()
  if len(s)>60: out.append(s)
print('\n'.join(out))
