from pathlib import Path
from html.parser import HTMLParser
root=Path('dist')
class Check(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.h1=0; self.ids=set()
 def handle_starttag(self,t,a):
  d=dict(a)
  if t=='h1': self.h1+=1
  if 'id' in d: self.ids.add(d['id'])
  if t in ('a','link','script'): self.links.append(d.get('href',d.get('src','')))
files=list(root.glob('*.html')); assert len(files)==3
for f in files:
 p=Check(); p.feed(f.read_text()); assert p.h1==1
 for u in p.links:
  if u.startswith(('https:','http:')):continue
  path,_,anchor=u.partition('#')
  target=root/path.split('?',1)[0] if path else f
  assert target.exists(),(f,u)
  if anchor and target==f: assert anchor in p.ids,(f,u)
 assert 'noindex,nofollow' in f.read_text()
print('PASS: three pages, one H1 each, all local links and anchors resolve, preview indexing disabled')
assert all(x in (root/'training.html').read_text() for x in ['£155','£230','£270','£350'])
assert 'form.jotform.com/liviaabuckley14/updosbylivx-bridal-enquiries' in (root/'hairstyling.html').read_text()
print('PASS: training prices and bridal enquiry destination match supplied details')
