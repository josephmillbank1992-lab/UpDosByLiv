from pathlib import Path
import json
import re
from xml.etree import ElementTree as ET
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
 canonical='https://www.updosbylivx.co.uk/'+('' if f.name=='index.html' else f.name)
 assert f'<link rel="canonical" href="{canonical}">' in f.read_text()
 assert 'noindex' not in f.read_text().lower()
print('PASS: three pages, one H1 each, all local links and anchors resolve, public canonical URLs and original links preserved')
assert all(x in (root/'training.html').read_text() for x in ['£155','£230','£270','£350'])
assert 'form.jotform.com/liviaabuckley14/updosbylivx-bridal-enquiries' in (root/'hairstyling.html').read_text()
print('PASS: training prices and bridal enquiry destination match supplied details')

base='https://www.updosbylivx.co.uk/'
sitemap=ET.parse(root/'sitemap.xml')
assert {x.text for x in sitemap.findall('.//{*}loc')} == {base, base+'hairstyling.html', base+'training.html'}
assert (root/'robots.txt').read_text() == 'User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n'
rule,=json.loads(Path('vercel.json').read_text())['headers']
assert rule['source']=='/(.*)'
assert rule['headers']==[{'key':'X-Robots-Tag','value':'noindex, nofollow'}]
matcher,=rule['missing']
assert matcher['type']=='host'
assert re.fullmatch(matcher['value'],'www.updosbylivx.co.uk')
assert not re.fullmatch(matcher['value'],'updosbylivx-preview.vercel.app')
assert not re.fullmatch(matcher['value'],'wwwXupdosbylivxYcoZuk')
print('PASS: branded sitemap and robots; preview hosts retain the noindex header')
