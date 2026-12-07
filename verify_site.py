"""Focused checks for content recovery, document routes and generated pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
import re

ROOT=Path(__file__).parent
PUBLIC=ROOT/'public'
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.ids=set();self.links=[];self.images=[];self.h1=0;self.title='';self.description='';self.in_title=False;self.heading='';self.in_h1=False
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.add(attrs['id'])
        if tag=='a' and 'href' in attrs:self.links.append(attrs['href'])
        if tag=='img':
            assert 'alt' in attrs,'Missing alt attribute'
            self.images.append(attrs['src'])
        if tag=='h1':self.h1+=1;self.in_h1=True
        if tag=='title':self.in_title=True
        if tag=='meta' and attrs.get('name')=='description':self.description=attrs.get('content','')
    def handle_endtag(self,tag):
        if tag=='title':self.in_title=False
        if tag=='h1':self.in_h1=False
    def handle_data(self,data):
        if self.in_title:self.title+=data
        if self.in_h1:self.heading+=data

pages={str(p.relative_to(PUBLIC)):Page(p.read_text()) for p in PUBLIC.rglob('*.html')}
inventory=ROOT/'content/repository-paths.json'
available=set(json.loads(inventory.read_text())) if inventory.exists() else {str(p.relative_to(ROOT)) for p in PUBLIC.rglob('*') if p.is_file()}
available|={str(p.relative_to(ROOT)) for p in PUBLIC.rglob('*') if p.is_file()}
available|={'public/'+p for p in pages}
available|={'public/assets/editorial.css','public/assets/documents.js'}
errors=[];register=[]
for path,page in pages.items():
    text=(PUBLIC/path).read_text()
    if page.h1!=1:errors.append((path,'H1 count',page.h1))
    if not page.title or not page.description:errors.append((path,'Missing metadata'))
    if 'noindex,nofollow' not in text:errors.append((path,'Staging robots missing'))
    for anchor in re.findall(r'<a\b[^>]*>[\s\S]*?</a>',text):
        if re.search('[←→↑↓↗↘↙↖]',anchor):errors.append((path,'Arrow remains on link'))
    for image in page.images:
        if 'public'+image not in available:errors.append((path,'Missing image',image))
    for href in page.links:
        parts=urlsplit(href)
        if parts.scheme or not parts.path.startswith('/'):continue
        target=unquote(parts.path).lstrip('/')
        if not target or target.endswith('/'):target+='index.html'
        if 'public/'+target not in available:errors.append((path,'Missing link',href))
        if parts.fragment and target in pages and parts.fragment not in pages[target].ids:errors.append((path,'Missing anchor',href))
    url='/'+path.replace('index.html','')
    register.append({'url':url,'title':page.title,'description':page.description,'h1':page.heading,'status':'In Review','environment':'Cloudflare Pages review','internal_links':sorted(set(x for x in page.links if x.startswith('/'))),'images':page.images,'cta':'Discuss requirements; product and document routes','evidence_gaps':'See website-recovery-review.md; current certificates and approved data sheets required'})
downloads=pages['downloads/index.html']
pdfs={x for x in downloads.links if x.endswith('.pdf')}
assert len(pdfs)==19,(len(pdfs),pdfs)
brochures={x for x in downloads.links if x.startswith('/brochures/')}
assert len(brochures)==9,(len(brochures),brochures)
for required in ['Our vision','Our mission','Core Values']:
    assert required in (PUBLIC/'about/index.html').read_text(),required
assert len(re.findall(r'data-document data-category=',(PUBLIC/'downloads/index.html').read_text()))==28
assert 'CL19020721' in (PUBLIC/'downloads/index.html').read_text()
assert '23 June 2028' in (PUBLIC/'downloads/index.html').read_text()
assert 'Renewal required' in (PUBLIC/'downloads/index.html').read_text()
assert 'data-region="Asia"' in (PUBLIC/'products/index.html').read_text()
assert 'data-region="Asia"' in (PUBLIC/'projects/index.html').read_text()
for path in ['policies','certifications','innovation','news','events','markets']:
    assert (PUBLIC/path/'index.html').exists(),path
for path in PUBLIC.glob('products/*/index.html'):
    assert 'id="specifications"' in path.read_text(),path
contact=(PUBLIC/'contact/index.html').read_text()
for field in ['Product','Specification','Quantity','Delivery destination','Required delivery date']:
    assert 'name="'+field+'"' in contact,field
assert 'Send Enquiry' in contact
assert len((PUBLIC/'_redirects').read_text().splitlines())==11
(ROOT/'content/page-register.json').write_text(json.dumps(register,indent=2))
if errors:
    print(json.dumps(errors,indent=2));raise SystemExit(1)
print(f'Passed: {len(pages)} pages, 28 document records, 9 brochure registration routes, 19 ungated certificate/policy PDFs, legacy redirects, metadata, staging robots, image references, links and anchors')
