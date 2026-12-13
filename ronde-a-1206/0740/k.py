import re,html,sys,subprocess,json
for u in sys.argv[1:]:
    t=subprocess.run(['curl','-s','-L','-m','30',u],capture_output=True).stdout.decode('utf8','ignore')
    d=re.search(r'"datePublished":"([^"]+)"',t); og=re.search(r'og:image" content="([^"]+)"',t)
    # body: article container paragraphs / divs
    s=re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>','',t)
    s=re.sub(r'(?i)</(p|div|h\d|li)>|<br\s*/?>','\n',s)
    s=html.unescape(re.sub(r'<[^>]+>','',s))
    L=[l.strip() for l in s.split('\n') if len(l.strip())>60]
    print('=====',u,'\nDATE',d and d.group(1),'\nIMG',og and og.group(1))
    print('\n'.join(L)[:4500])
