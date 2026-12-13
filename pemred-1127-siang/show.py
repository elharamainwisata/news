import re,hashlib,json,sys
exec(open('/home/khaeruddien/elharamain-news/ronde-a-1112/tools/pemred_apply.py').read().split('def main')[0])
n=lambda s: re.sub(r'-->\n',r'-->',re.sub(r'\n<!--',r'<!--',s)).strip()
for d in sys.argv[1:]:
    blocks=[(nm,n(b)) for nm,b in split_blocks(open(d+'/final.html').read())]
    pj=json.load(open(d+'/pemred.json'))
    new={i:b for i,(_,b) in enumerate(blocks)}; touched=[]
    for r in pj.get('replacements',[]):
        hit=[i for i in new if r['old'] in new[i]]
        if len(hit)!=1: print('MISS',r['old'][:60],hit); continue
        new[hit[0]]=new[hit[0]].replace(r['old'],r['new'],1); touched.append(hit[0])
    ch=hashlib.sha1("\n\n".join(b for _,b in blocks).encode()).hexdigest()
    print('##',d,pj['post_id'],'content_hash',ch,'nblocks',len(blocks),'images at',[i for i,(nm,b) in enumerate(blocks) if nm=='image'])
    for i in sorted(set(touched)):
        print(f'-- idx {i} hash {hashlib.sha1(blocks[i][1].encode()).hexdigest()}')
        print(new[i])
    json.dump({'post':pj['post_id'],'expected':hashlib.sha1("\n\n".join(new[i] for i in range(len(blocks))).strip().encode()).hexdigest(),'text':"\n\n".join(new[i] for i in range(len(blocks)))},open(f'/tmp/pr/exp_{d}.json','w'),ensure_ascii=False)
