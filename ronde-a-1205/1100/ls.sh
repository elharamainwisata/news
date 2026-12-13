curl -sL "https://drive.google.com/embeddedfolderview?id=$1" | python3 -c '
import sys,re,html
s=sys.stdin.read()
for m in re.finditer(r"<a href=\"([^\"]+)\".*?flip-entry-title\">(.*?)</div>",s,re.S):
  u=m.group(1); i=re.search(r"(folders/|/d/)([\w-]+)",u); print(("D" if "folders" in u else "F"),i.group(2) if i else u,html.unescape(m.group(2)))'
