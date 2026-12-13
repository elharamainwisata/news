#!/usr/bin/env python3
"""qc.py <slotdir> '<imgmap json>' [base_html]: terapkan pemred.json replacements ke content.html (atau base_html), isi %%IMGn%%, tulis final_qc.html, lint."""
import sys, json, re, os
d = sys.argv[1]; m = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
j = json.load(open(os.path.join(d, 'article.json')))
base = sys.argv[3] if len(sys.argv) > 3 else os.path.join(d, j.get('content_file', 'content.html'))
t = open(base).read()
p = json.load(open(os.path.join(d, 'pemred.json')))
for r in p.get('replacements', []):
    c = t.count(r['old'])
    if c != 1: print('!! old count', c, ':', r['old'][:80]); continue
    t = t.replace(r['old'], r['new'])
for n, (mid, url) in m.items():
    im = j['images'][n]
    alt = im['alt'].replace('"', '&quot;'); cap = im.get('caption') or ''
    fc = f'<figcaption class="wp-element-caption">{cap}</figcaption>' if cap else ''
    blk = (f'<!-- wp:image {{"id":{mid},"sizeSlug":"large","linkDestination":"none","align":"center"}} -->'
           f'<figure class="wp-block-image aligncenter size-large"><img src="{url}" alt="{alt}" class="wp-image-{mid}"/>{fc}</figure><!-- /wp:image -->')
    t = t.replace(f'%%IMG{n}%%', blk)
t = re.sub(r'\n?%%IMG\d+%%\n?', '\n', t)
t = re.sub(r'\n{3,}', '\n\n', t)
open(os.path.join(d, 'final_qc.html'), 'w').write(t)
txt = re.sub('<[^>]+>', ' ', t)
title = p.get('title_new') or j['title']; exc = p.get('excerpt_new') or j['excerpt']
print('kata', len(txt.split()), '| excerpt', len(exc), '| judul', len(title))
bad = ['Di tengah', 'Dalam era', 'Hal ini menunjukkan', 'Perlu diketahui', 'Penting untuk dicatat', 'Tak hanya itu',
       'Secara keseluruhan', 'Dengan demikian', 'Pada akhirnya', 'bukti nyata', 'luar biasa', 'momen berharga',
       'langkah strategis', 'sangat penting', 'Mari ', 'mari ', '—', 'Tidak hanya', 'tidak hanya']
print('frasa:', [b for b in bad if b in txt], '| kutip lurus:', len(re.findall(r'>[^<]*"[^<]*<', t)))
links = [u for u in re.findall(r'href="([^"]+)"', t) if 'elharamainwisata.com' not in u and 'whatsapp' not in u]
print('link keluar:', links)
print('CTA ok' if 'phone=6281287292422' in t else 'CTA HILANG', '| pembuka ok' if t.lstrip().startswith('<!-- wp:paragraph --><p><strong>ELHARAMAIN NEWS</strong> –') else '| PEMBUKA?', '| sisa %%:', '%%' in t)
json.dump({'title': title, 'excerpt': exc}, open(os.path.join(d, 'meta_qc.json'), 'w'), ensure_ascii=False)
