import json,re,subprocess,sys,os
os.chdir('/home/khaeruddien/elharamain-news')
def cap(m): return m.group(1)+m.group(2).upper()
SUF=r'(?: (?:itu|tersebut|yang sama|resmi|di laman resminya|di situs resminya|resminya|terbaru))?'
RULES=[
 # 0. "sebagaimana disampaikan dalam rilis resmi Lembaga" -> "sebagaimana disampaikan Lembaga"
 (re.compile(r'([Ss]ebagaimana (?:disampaikan|dilaporkan|tertulis|diumumkan)) dalam (?:rilis|siaran pers)(?: resmi| yang sama| itu| tersebut)? '),r'\1 '),
 # 1. "Menurut/Dalam rilis <Lembaga>, " -> "Menurut <Lembaga>, "
 (re.compile(r'(?:Menurut|Dalam) (?:rilis|siaran pers) ((?:[A-Z][A-Za-z]+)(?: (?:RI|Indonesia|Arab Saudi))?)(?: yang sama| terbaru| resmi)?, '),r'Menurut \1, '),
 # 2. awalan kalimat dibuang, huruf berikutnya kapital
 (re.compile(r'(?<=<p>)(?:Menurut|Dalam) (?:rilis|siaran pers)'+SUF+r', ([a-z])'),lambda m:m.group(1).upper()),
 (re.compile(r'(?<=[.!?] )(?:Menurut|Dalam) (?:rilis|siaran pers)'+SUF+r', ([a-z])'),lambda m:m.group(1).upper()),
 (re.compile(r'(?<=” )(?:Menurut|Dalam) (?:rilis|siaran pers)'+SUF+r', ([a-z])'),lambda m:m.group(1).upper()),
 # 3. sisipan setelah koma: ", menurut rilis tersebut," / "dalam rilis tersebut,"
 (re.compile(r',? (?:dalam|menurut) (?:rilis|siaran pers)'+SUF+r', '),' '),
]
RULES+=[
 # lembaga bernama panjang: "Menurut rilis Kemenhaj Pangkep yang dimuat di situs ..., " -> "Menurut Kemenhaj Pangkep, "
 (re.compile(r'(?:Menurut|Dalam) rilis ((?:Kanwil |Kemenhaj |Kementerian )[A-Za-z ]{1,45}?)(?: (?:lainnya|lain|yang (?:dimuat|dirilis|terbit|diunggah)[^,]{0,70}))?, '),r'Menurut \1, '),
 # awalan kalimat dengan spasi ganda / tanda baca
 (re.compile(r'([.!?”]\s+|<p>)(?:Menurut|Dalam) rilis(?: (?:itu|tersebut|lain|lainnya|yang sama|resmi|terbaru))?, ([a-z])'),lambda m:m.group(1)+m.group(2).upper()),
 # akhir kalimat: ", menurut rilis Kemenhaj Sumsel."
 (re.compile(r', menurut rilis [A-Z][A-Za-z ]{1,40}(?=\.)'),''),
 (re.compile(r', menurut rilis(?: (?:itu|tersebut))?(?=\.)'),''),
]
SUMBER=re.compile(r'<!-- wp:paragraph -->\s*<p>(?:<em>)?Sumber\s*:.*?</p>\s*<!-- /wp:paragraph -->\s*',re.S)
def fix(c):
    n=0
    c,k=SUMBER.subn('',c); n+=k
    for rx,rep in RULES:
        c,k=rx.subn(rep,c); n+=k
    return c,n
if __name__=='__main__':
    ids=json.load(open('/tmp/evalnews/cit_strong_ids.json'))
    mode=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else len(ids)
    tot=chg=0
    for i in ids[:lim]:
        d=json.loads(subprocess.run(['python3','backup/wp.py','posts.get',json.dumps({"id":i,"context":"edit"})],capture_output=True,text=True).stdout); d=d.get('data',d)
        if d.get('status')!='publish': continue
        c=d['content'] if isinstance(d['content'],str) else d['content'].get('raw')
        c2,n=fix(c)
        if n==0: continue
        chg+=1
        if mode=='show':
            for rx,rep in RULES:
                for m in rx.finditer(c):
                    s=max(0,m.start()-30); print(i,'|',re.sub(r'<[^>]+>','',c[s:m.end()+60]).replace('\n',' ')[:150],'=>',re.sub(r'<[^>]+>','',rx.sub(rep,c[s:m.end()+60],count=1)).replace('\n',' ')[:150]); break
        else:
            json.dump({"id":i,"content":c},open(f'rewrite-1211/arsip-cit/{i}.json','w'),ensure_ascii=False)
            u=subprocess.run(['python3','backup/wp.py','posts.update',json.dumps({"id":i,"content":c2})],capture_output=True,text=True)
            print(i,n,'ok' if '"id"' in u.stdout else 'GAGAL')
    print('berubah',chg)
