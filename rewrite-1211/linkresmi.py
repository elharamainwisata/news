import json,re,subprocess,time,os,html
os.chdir('/home/khaeruddien/elharamain-news')
KAMUS=[ # (pola, url)
 (re.compile(r'\bKementerian Haji dan Umrah Arab Saudi\b|\bKementerian Haji dan Umrah Saudi\b|\bKementerian Haji Saudi\b'),'https://haj.gov.sa'),
 (re.compile(r'\bKemenhaj\b|\bKementerian Haji dan Umrah(?! (?:Arab )?Saudi)\b'),'https://haji.go.id'),
 (re.compile(r'\bNusuk\b'),'https://nusuk.sa'),
 (re.compile(r'\bBPKH\b'),'https://bpkh.go.id'),
 (re.compile(r'\bBank Indonesia\b'),'https://www.bi.go.id'),
 (re.compile(r'\bOtoritas Jasa Keuangan\b|\bOJK\b'),'https://www.ojk.go.id'),
 (re.compile(r'\bKementerian Agama\b|\bKemenag\b'),'https://kemenag.go.id'),
]
def _pass(c,used):
    parts=re.split(r'(<[^>]+>)',c)
    skip=0; stack=[]; cands=[]  # kandidat (index_part, start, end, url)
    para_skip=False
    # tandai paragraf yang dilewati (CTA/WhatsApp, Baca Juga)
    out=list(parts); depth_a=depth_h=depth_cap=depth_q=depth_em=0
    para_start=None
    paras=[]  # (start_idx,end_idx)
    for i,t in enumerate(parts):
        if t.startswith('<p'): para_start=i
        elif t.startswith('</p') and para_start is not None: paras.append((para_start,i)); para_start=None
    bad_para=set()
    for a,b in paras:
        seg=''.join(parts[a:b+1])
        if 'whatsapp' in seg or 'Baca Juga' in seg or 'elharamainwisata.com' in seg: bad_para.update(range(a,b+1))
    n=0
    for i,t in enumerate(parts):
        if t.startswith('<'):
            tl=t.lower()
            if re.match(r'<a[\s>]',tl): depth_a+=1
            elif tl.startswith('</a'): depth_a=max(0,depth_a-1)
            elif re.match(r'<h[1-6][\s>]',tl): depth_h+=1
            elif re.match(r'</h[1-6]',tl): depth_h=max(0,depth_h-1)
            elif tl.startswith('<figcaption'): depth_cap+=1
            elif tl.startswith('</figcaption'): depth_cap=max(0,depth_cap-1)
            elif tl.startswith('<blockquote'): depth_q+=1
            elif tl.startswith('</blockquote'): depth_q=max(0,depth_q-1)
            continue
        if depth_a or depth_h or depth_cap or depth_q or i in bad_para: continue
        for rx,url in KAMUS:
            if url in used: continue
            m=rx.search(t)
            if m and n<1:
                parts[i]=t[:m.start()]+f'<a href="{url}">{m.group(0)}</a>'+t[m.end():]
                used.add(url); n+=1; t=parts[i]
                break
        if n>=1: break
    return ''.join(parts),n
def link(c,maks=2):
    used=set(); tot=0
    for _ in range(maks):
        c,k=_pass(c,used)
        if not k: break
        tot+=k
    return c,tot
if __name__=='__main__':
    import sys
    rows=json.load(open('/tmp/evalnews/rows2.json'))
    ids=[r['id'] for r in rows if r['date']>='2026-10-01']
    log=open('rewrite-1211/linkresmi.log','a'); ok=0
    for i in ids:
        try:
            d=json.loads(subprocess.run(['python3','backup/wp.py','posts.get',json.dumps({"id":i,"context":"edit"})],capture_output=True,text=True,timeout=60).stdout); d=d.get('data',d)
            if d.get('status')!='publish': continue
            c=d['content'] if isinstance(d['content'],str) else d['content'].get('raw')
            if re.search(r'href="https?://(?!api\.whatsapp|(?:news\.)?elharamainwisata\.com|wa\.me)',c): continue  # sudah punya tautan luar
            c2,n=link(c)
            if n==0: continue
            json.dump({"id":i,"content":c},open(f'rewrite-1211/arsip-link/{i}.json','w'),ensure_ascii=False)
            u=subprocess.run(['python3','backup/wp.py','posts.update',json.dumps({"id":i,"content":c2})],capture_output=True,text=True,timeout=90)
            g='"id"' in u.stdout; ok+=g
            log.write(f"{i} {'ok' if g else 'GAGAL'} {n}\n"); log.flush(); time.sleep(0.15)
        except Exception as e:
            log.write(f"{i} ERR {e}\n"); log.flush()
    log.write(f"SELESAI diubah={ok}\n"); log.close()
