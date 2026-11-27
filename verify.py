from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
import json

root=Path(__file__).resolve().parent/'dist'
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  for key in ('href','src'):
   if key in a:self.links.append((tag,a[key]))
errors=[];pages=list(root.rglob('*.html'))
for file in pages:
 p=Parser();p.feed(file.read_text(encoding='utf-8'))
 if p.h1!=1:errors.append(f'{file}: h1 count {p.h1}')
 for tag,link in p.links:
  u=urlparse(link)
  if u.scheme or u.netloc or not u.path.startswith('/'):continue
  dest=root/unquote(u.path).lstrip('/')
  if u.path.endswith('/'):dest=dest/'index.html'
  if not dest.exists():errors.append(f'{file}: missing {link}')
sample=json.loads((root/'data/stats.json').read_text(encoding='utf-8'))
assert sample['version']==1
assert sample['street']['sessions']==10
assert sample['updatedAt']=='2026-11-27T23:00:00+09:00'
assert sample['voices']['items'][0]['text']=='ごみの個別回収をしてほしい'
assert "cache:'no-store'" in (root/'assets/stats.js').read_text(encoding='utf-8')
if errors:raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} pages; all local links and assets resolve; supplied stats schema preserved.')
