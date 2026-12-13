import json,re,subprocess,time,sys,os
os.chdir('/home/khaeruddien/elharamain-news')
rows=json.load(open('/tmp/evalnews/rows2.json'))
skip=set(json.load(open('/tmp/evalnews/wave1_ids.json'))) if os.path.exists('/tmp/evalnews/wave1_ids.json') else set()
keep=re.compile(r'^https?://(?:api\.whatsapp\.com|wa\.me|(?:news\.)?elharamainwisata\.com|elharamainwisatanews\.wordpress\.com)',re.I)
a=re.compile(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>',re.S|re.I)
ket=re.compile(r'<!-- wp:paragraph -->\s*<p>Keterangan ini dikutip dari .*?</p>\s*<!-- /wp:paragraph -->\s*',re.S)
todo=[r['id'] for r in rows if r['date']>='2026-10-01' and any(not keep.match(u) for u in r['links']) and r['id'] not in skip]
log=open('/home/khaeruddien/elharamain-news/rewrite-1211/unwrap.log','a')
done=0;fail=0
for i in todo:
    try:
        r=subprocess.run(['python3','backup/wp.py','posts.get',json.dumps({"id":i,"context":"edit"})],capture_output=True,text=True,timeout=60)
        d=json.loads(r.stdout); d=d.get('data',d)
        c=d['content'] if isinstance(d['content'],str) else d['content'].get('raw')
        if d.get('status')!='publish': continue
        c2=ket.sub('',c)
        n=[0]
        def f(m):
            if keep.match(m.group(1)): return m.group(0)
            n[0]+=1; return m.group(2)
        c2=a.sub(f,c2)
        if c2==c: continue
        json.dump({"id":i,"content":c},open(f'rewrite-1211/arsip-unwrap/{i}.json','w'),ensure_ascii=False)
        u=subprocess.run(['python3','backup/wp.py','posts.update',json.dumps({"id":i,"content":c2})],capture_output=True,text=True,timeout=90)
        ok='"id"' in u.stdout
        log.write(f"{i} {'ok' if ok else 'FAIL '+u.stderr[:80]} dilepas={n[0]}\n"); log.flush()
        done+=ok; fail+=(not ok)
        time.sleep(0.2)
    except Exception as e:
        log.write(f"{i} ERR {e}\n"); log.flush(); fail+=1
log.write(f"SELESAI diubah={done} gagal={fail} dari {len(todo)}\n"); log.close()
