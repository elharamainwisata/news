import json,urllib.request
out=[]
for p in range(1,5):
    u=f"https://public-api.wordpress.com/wp/v2/sites/257737206/posts?per_page=100&page={p}&after=2026-11-23T00:00:00&_fields=id,date,categories,title,jetpack_featured_media_url"
    try: d=json.load(urllib.request.urlopen(u,timeout=60))
    except Exception as e: break
    if not d: break
    for x in d: out.append(f"{x['id']} {x['date'][:16]} c{x['categories']} {x['title']['rendered']} | {x.get('jetpack_featured_media_url','')}")
    if len(d)<100: break
open('judul_14hari.txt','w').write("\n".join(out)+"\n"); print(len(out))
