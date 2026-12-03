#!/usr/bin/env python3
"""Check generated routes, links, metadata and bilingual markup (no browser required)."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import base64
import hashlib
import re
import xml.etree.ElementTree as ET
import program_content as C
from build_program_pages import original_titles

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT/'index.html', *sorted((ROOT/'program').glob('**/index.html'))]
errors = []

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.refs=[]; self.meta={}; self.canonical=None; self.dual=0; self.h1=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag=='h1': self.h1=(a.get('data-en'), a.get('data-si'))
        for key in ('href','src'):
            if key in a: self.refs.append(a[key])
        if tag=='meta': self.meta[a.get('property',a.get('name',''))]=a.get('content','')
        if tag=='link' and a.get('rel')=='canonical': self.canonical=a.get('href')
        if 'data-en' in a:
            self.dual+=1
            if not a.get('data-si'): errors.append('Missing Sinhala text')

parsed={}
for f in PAGES:
    p=Page(); text=f.read_text(encoding='utf8'); p.feed(text); parsed[f]=p
    for k,v in Counter(p.ids).items():
        if v>1: errors.append(f'{f}: duplicate id {k}')
    if f!=ROOT/'index.html':
        path=f.relative_to(ROOT).parent.as_posix()+'/'
        if p.canonical != C.SITE+'/'+path: errors.append(f'{path}: invalid canonical')
        if not p.meta.get('description') or not p.meta.get('og:title') or not p.meta.get('og:description'): errors.append(f'{path}: missing metadata')
        if p.dual<10: errors.append(f'{path}: missing bilingual content')
        csp=re.search(r'Content-Security-Policy" content="([^"]+)',text)
        for body in re.findall(r'<script type="application/ld\+json">(.*?)</script>',text,re.S):
            digest=base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
            if not csp or 'sha256-'+digest not in csp.group(1): errors.append(f'{path}: JSON-LD blocked by CSP')
for f,p in parsed.items():
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc or not ref or ref=='#': continue
        target=(f.parent/unquote(u.path)).resolve() if u.path else f
        if target.is_dir(): target=target/'index.html'
        if not target.exists(): errors.append(f'{f.relative_to(ROOT)}: broken {ref}')
        elif u.fragment and target in parsed and unquote(u.fragment) not in parsed[target].ids: errors.append(f'{f.relative_to(ROOT)}: missing fragment {ref}')
stages, benefits = original_titles()
expected=[('stages',s) for s in C.STAGES]+[('benefits',b) for b in C.BENEFITS]
assert len(expected)==20
for category,item in expected:
    page=ROOT/'program'/category/item['slug']/'index.html'
    if page not in parsed: errors.append(f'Missing page {page}')
    expected_title = stages[item['number']] if category=='stages' else benefits[item['number']][:2]
    if parsed[page].h1 != expected_title: errors.append(f'Original title mismatch: {page}')
    if parsed[page].meta.get('og:url') != parsed[page].canonical: errors.append(f'Wrong OG URL: {page}')
    if parsed[page].meta.get('og:image:width') != '1200' or parsed[page].meta.get('og:image:height') != '630': errors.append(f'Wrong OG dimensions metadata: {page}')
    if parsed[page].meta.get('og:image') != C.SITE+'/assets/img/program/og/'+item['hero']: errors.append(f'Wrong OG image: {page}')
    for kind in ('hero','og','social'):
        if not (ROOT/'assets/img/program'/kind/item['hero']).is_file(): errors.append(f'Missing {kind}: {item["hero"]}')
locs={e.text for e in ET.parse(ROOT/'sitemap.xml').findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
if len(locs)!=22: errors.append('Sitemap should contain 22 URLs')
for category,item in expected:
    if f'{C.SITE}/program/{category}/{item["slug"]}/' not in locs: errors.append(f'Missing sitemap entry {item["slug"]}')
if errors:
    print('\n'.join(errors)); raise SystemExit(1)
print(f'PASS: {len(PAGES)} HTML files, {sum(len(p.refs) for p in parsed.values())} local/external references; 20 detail routes, bilingual markup, metadata, CSP hashes, assets and sitemap.')
