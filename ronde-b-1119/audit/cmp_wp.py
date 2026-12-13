import sys, json, html, re, difflib
slot = sys.argv[1]
title = sys.argv[2] if len(sys.argv) > 2 else None
excerpt = sys.argv[3] if len(sys.argv) > 3 else None
base = '/home/khaeruddien/elharamain-news/ronde-b-1119/' + slot + '/'
def norm(s):
    s = html.unescape(html.unescape(s))
    s = s.replace(' ', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    return s
def blocks(s):
    s = norm(s)
    return [b.strip() for b in re.split(r'(?=<!-- wp:[a-z])', s) if b.strip()]
wp = open(base + 'wp_raw.html').read()
fin = open(base + 'final.html').read()
a, b = blocks(fin), blocks(wp)
print(slot, 'blocks final', len(a), 'wp', len(b), 'CONTENT_SAME' if a == b else 'CONTENT_DIFF')
if a != b:
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            print('-- block', i)
            sm = difflib.SequenceMatcher(None, x, y)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op != 'equal':
                    print(op, repr(x[max(0,i1-30):i2+30]), '=>', repr(y[max(0,j1-30):j2+30]))
art = json.load(open(base + 'article.json'))
if title is not None:
    print('TITLE', 'SAME' if norm(art['title']) == norm(title) else 'DIFF %r vs %r' % (art['title'], title))
if excerpt is not None:
    print('EXCERPT', 'SAME' if norm(art['excerpt']) == norm(excerpt) else 'DIFF %r vs %r' % (art['excerpt'], excerpt))
