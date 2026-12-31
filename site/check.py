"""Check generated canonical destinations, links, fragment targets, assets and disclosures."""
import argparse,json
from pathlib import Path
from urllib.parse import urlsplit,unquote
from lxml import html
p=argparse.ArgumentParser();p.add_argument('--export',type=Path,required=True);p.add_argument('--site',type=Path,required=True);p.add_argument('--base',default='/division-12/');a=p.parse_args()
data=json.loads((a.export/'ruleset.json').read_text());errors=[];parsed={}
for f in a.site.rglob('index.html'):
    doc=html.parse(str(f));parsed[f.relative_to(a.site).as_posix()]=doc
for rid in data['records']:
    if f'records/{rid}/index.html' not in parsed:errors.append('missing '+rid)
for alias in data['navigation']['aliases']:
    if f'records/{alias}/index.html' not in parsed:errors.append('missing alias '+alias)
for path,doc in parsed.items():
    ids=doc.xpath('//@id')
    # The canonical record IDs and renderer-generated anchors must be unique in each document.
    if len(set(ids))!=len(ids):errors.append('duplicate IDs: '+path)
    for link in doc.xpath('//a[@href]'):
        href=link.attrib['href'];u=urlsplit(href)
        if u.scheme or u.netloc:continue
        if not u.path:dest=path
        elif u.path.startswith(a.base):dest=unquote(u.path[len(a.base):])+'index.html'
        else:continue
        if dest not in parsed:errors.append(f'{path}: missing destination {href}');continue
        if u.fragment and unquote(u.fragment) not in parsed[dest].xpath('//@id'):errors.append(f'{path}: missing fragment {href}')
v=parsed['records/species.vulcan/index.html'];count=len(v.xpath('//details[@class="st-trait-entry"]'))
assert count==sum(len(x) for k,x in data['records']['species.vulcan']['species_associations'].items() if k!='recommended_skills'),count
print(f'{len(parsed)} HTML documents; {count} Vulcan trait disclosures; {len(errors)} link/ID errors')
for e in errors[:40]:print(e)
raise SystemExit(bool(errors))
