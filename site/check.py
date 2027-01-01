"""Check generated canonical destinations, links, fragment targets, assets and disclosures."""
import argparse,json,subprocess,sys,yaml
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
id_cache={path:set(doc.xpath('//@id')) for path,doc in parsed.items()}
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
        if u.fragment and unquote(u.fragment) not in id_cache[dest]:errors.append(f'{path}: missing fragment {href}')
v=parsed['records/species.vulcan/index.html'];count=len(v.xpath('//details[@class="st-trait-entry"]'))
assert count==sum(len(x) for k,x in data['records']['species.vulcan']['species_associations'].items() if k!='recommended_skills'),count
for path in ('rulebook/index.html','rulebook/character/creation/index.html','adventures/index.html','field-guide/index.html','glossary/index.html','universe/index.html','universe/welcome/index.html'):
    if path not in parsed:errors.append('Missing navigation destination '+path)
guide=parsed['field-guide/index.html']
assert len(guide.xpath('//div[@class="st-portal"]/a'))==13
for sec in data['navigation']['field_guide']['sections']:
    doc=parsed['field-guide/'+sec['id']+'/index.html']
    assert len(doc.xpath('//*[@data-catalog-entry]'))==len(sec['record_ids']),sec['id']
    assert len(doc.xpath('//details[contains(@class,"st-mini-entry")]'))==len(sec['record_ids']),sec['id']
search=json.loads((a.site/'assets/search.json').read_text())
assert all(r.get('audience') in ('shared','setting','mechanical') for k,r in search['records'].items() if k in data['records'])
assert len(search['glossary'])==215
mind=next(g for g in search['glossary'] if g['term']=='Mind Meld')
assert mind['explore_target']=='species.vulcan' and 'communicate directly' in mind['explore_summary']
assert not search['records']['asset.mind-meld']['explore_text']
assert 'Mind melds' in search['records']['species.vulcan']['explore_text']
assert v.xpath('//main//div[@data-reader-view="explore"]//h2[normalize-space(.)="A body adapted to Vulcan"]')
assert len(guide.xpath('//div[@class="st-portal"]/a[@data-reader-view="play"]'))==4
assert 'data-full-content' in parsed['records/rule.action-resolution/index.html'].xpath('//main')[0].attrib
assert not parsed['records/species.vulcan/index.html'].xpath('//main[@data-full-content]')

# Publication regression: the reading site exposes names, never raw section
# numbers, record permalink boilerplate or hidden structural labels.
for path,doc in parsed.items():
    content=doc.xpath('//main')
    if not content:continue
    text=content[0].text_content()
    assert '§' not in text,(path,'legacy citation')
    if path.startswith('rulebook/'):
        assert not content[0].xpath('.//*[contains(@class,"st-subhead-number")]'),path
        assert 'Permanent rule reference' not in text,path
core=parsed['rulebook/playing/core/tests-and-dice/index.html']
assert core.xpath('//p[@class="st-chapter-lead"]')
assert core.xpath('//details[@class="st-inline-contents"]/nav/a[@href="#rule.action-resolution"]')
finishing=parsed['rulebook/character/creation/finishing/index.html']
assert finishing.xpath('//div[@class="st-final-checks"]') and finishing.xpath('//details[@class="st-creation-review"]//ol/li[8]')
assert core.xpath('//*[@id="rule.action-resolution--procedure"]')
assert core.xpath('//a[@href="'+a.base+'records/rule.action-resolution/"]')
assert 'A natural 1 cannot be raised.' in core.xpath('//main')[0].text_content()
assert parsed['rulebook/index.html'].xpath('//section[@class="st-rulebook-part"]')
assert all('§' not in record.get('summary','') for record in search['records'].values())

# Setting catalog supplements the canonical record count, without replacing it.
root=Path(__file__).resolve().parents[1]
setting=yaml.safe_load((root/'site/setting_content.yaml').read_text())
for item in setting['records']:
    rid=item['id'];dest=f'records/{rid}/index.html'
    assert rid not in data['records'] and dest in parsed,rid
    rec=search['records'][rid]
    assert rec['audience']=='setting' and rec['url']==a.base+f'records/{rid}/' and rec['explore_text'],rid
    doc=parsed[dest]
    assert doc.xpath(f'//*[@id="{rid}"]'),rid
    assert not any(x in doc.xpath('//main')[0].text_content() for x in ('Editorial draft:', 'Reader-facing chapter draft','website integration remains pending')),rid
for cat in setting['categories']:
    key=cat['id'];doc=parsed['field-guide/'+key+'/index.html'];expected=sum(r['category']==key for r in setting['records'])
    assert len(doc.xpath('//*[@data-catalog-entry]'))==expected,key
assert len([r for r in setting['records'] if r['category']=='civilizations'])==12
chapters=yaml.safe_load((root/'site/reading_mode.yaml').read_text())['chapters']
for c in chapters:
    key=c['id'];doc=parsed[f'universe/{key}/index.html'];body=doc.xpath('//main')[0].text_content()
    assert 'More descriptive material will be added' not in body and 'Reader-facing chapter draft' not in body,key
assert 'Elias Mercer' in parsed['universe/history/index.html'].xpath('//main')[0].text_content()
assert 'warrant officer' in parsed['universe/organization/index.html'].xpath('//main')[0].text_content()
assert 'declassification' in parsed['universe/artifact-research/index.html'].xpath('//main')[0].text_content().lower()
assert 'Ni’Var' in search['records']['civilization.nivar']['title'] or "Ni'Var" in search['records']['civilization.nivar']['title']
assert parsed['records/civilization.nivar/index.html'].xpath('//*[contains(text(), "32nd century")]')
assert parsed['records/civilization.vulcan/index.html'].xpath('//a[@href="'+a.base+'records/species.vulcan/"]')
assert parsed['records/species.vulcan/index.html'].xpath('//a[@href="'+a.base+'records/civilization.vulcan/"]')

subprocess.run([sys.executable,str(Path(__file__).with_name('architecture_regression.py')),'--export',str(a.export)],check=True)
print(f'{len(parsed)} HTML documents; {count} Vulcan trait disclosures; {len(errors)} link/ID errors')
for e in errors[:40]:print(e)
raise SystemExit(bool(errors))
