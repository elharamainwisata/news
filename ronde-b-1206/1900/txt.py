import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?s)<(script|style|nav|header|footer).*?</\1>',' ',t);t=re.sub(r'</(p|div|li|h\d|tr)>','\n',t);t=re.sub(r'<[^>]+>',' ',t);t=html.unescape(t)
l=[re.sub(r'[ \t​\xa0]+',' ',x).strip() for x in t.splitlines()]
s=[x for x in l if len(x)>25]
out="\n".join(dict.fromkeys(s));print(out[int(sys.argv[2]):int(sys.argv[2])+int(sys.argv[3])])
