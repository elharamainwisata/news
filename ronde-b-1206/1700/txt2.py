import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','\n',re.sub(r'</?(em|i|strong|span|a)\b[^>]*>','',t)))
ls=[re.sub(r'\s+',' ',l).strip() for l in t.split('\n')]
ls=[l for l in ls if len(l)>90]
s=next((k for k,l in enumerate(ls) if re.search(sys.argv[3],l)),0)
print('\n'.join(ls[max(0,s-4):])[:int(sys.argv[2])])
