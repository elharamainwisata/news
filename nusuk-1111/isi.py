#!/usr/bin/env python3
"""Isi placeholder %%IMGn%% di <k>.html dengan blok wp:image.
Pakai: python3 isi.py b '{"2":[MEDIA_ID,"URL-large"]}'
Hasil: <k>.final.html (content posts.create). Gambar 1 = featured_media (tidak masuk badan).
Alt & caption diambil dari <k>.json (images.<n>.alt / .caption).
Placeholder yang tidak diisi (tidak ada gambar sisipan) dihapus."""
import sys,json,re
k=sys.argv[1]; m=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
j=json.load(open(k+'.json')); t=open(k+'.html').read()
for n,(mid,url) in m.items():
    im=j['images'][n]; alt=im['alt'].replace('"','&quot;'); cap=im.get('caption','Foto: Dokumentasi Elharamain Wisata')
    blk=(f'<!-- wp:image {{"id":{mid},"sizeSlug":"large","linkDestination":"none","align":"center"}} -->'
         f'<figure class="wp-block-image aligncenter size-large"><img src="{url}" alt="{alt}" class="wp-image-{mid}"/>'
         f'<figcaption class="wp-element-caption">{cap}</figcaption></figure><!-- /wp:image -->')
    t=t.replace(f'%%IMG{n}%%',blk)
t=re.sub(r'\n?%%IMG\d+%%\n?','\n',t)
open(k+'.final.html','w').write(t); print('ok',k+'.final.html')
