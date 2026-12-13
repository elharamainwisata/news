import re,sys,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'<(script|style|svg)[\s\S]*?</\1>','',t)
t=re.sub(r'<(br|/p|/div|/li|/h\d|/tr)[^>]*>','\n',t)
t=re.sub(r'<[^>]+>',' ',t)
t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t)
t=re.sub(r'\n\s*\n+','\n',t)
print(t)
