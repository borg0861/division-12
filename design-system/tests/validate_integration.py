"""Integration check against the supplied canonical export, no rules mutation."""
from pathlib import Path
import argparse,sys,collections,concurrent.futures,re,json
from lxml import html as lxml_html
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'components'))
from adapter import Export,render_body
from components import *
p=argparse.ArgumentParser();p.add_argument('--export',required=True);p.add_argument('--jobs',type=int,default=6);args=p.parse_args()
e=Export(args.export)
ids=set(e.records); assert all(e.resolve(x).split('#')[0] in ids for x in e.aliases)
types=collections.Counter(r['metadata']['type'] for r in e.records.values())
assert set(types)==set(MANIFEST['record_families'])
assert {int(n) for n in re.findall(r'\bd(\d+)\b',' '.join(e.read(i)[1] for i in ids))}=={r['sides'] for r in DICE.values()}
sprite=(ROOT/'assets/dice/dice-sprite.svg').read_text()
from lxml import etree
sprite_tree=etree.fromstring(sprite.encode())
svg_ns={'s':'http://www.w3.org/2000/svg'}
assert {d['paint_shape'] for d in DICE.values()}=={'round','triangle','diamond'}
for d in DICE.values():
    assert (ROOT/d['asset']).exists() and (ROOT/d['paint_source']).exists()
    assert f'id="{d["symbol"]}"' in sprite
    art=sprite_tree.xpath('//s:symbol[@id=$id]',namespaces=svg_ns,id=d["symbol"])[0]
    assert {p.get("stroke") for p in art.xpath('.//s:path',namespaces=svg_ns)}=={d["line_ink"]}
    assert f'href="#{d["symbol"]}"' in die(d['sides'])
for k in MANIFEST['semantic_blocks']:
    for size in ('standard','compact'):
        box=lxml_html.fragment_fromstring(callout(k,'<p>Sample</p>',size=size))
        assert box.get('class')=='st-callout' and box.get('data-kind')==k and box.get('data-size')==size
assert 'category_icon_registry' not in MANIFEST and 'CategoryIcon' not in MANIFEST['components']
for family,spec in MANIFEST['record_families'].items():
    assert 'shoulder_icon' not in spec
    for markup in (subheading('Sample',family=family),subheading('Numbered','02',family=family),major_heading('Sample',spec['label'],family=family)):
        h=lxml_html.fragment_fromstring(markup)
        assert len(h.xpath('.//svg[@class="st-shoulder"]'))==1 and len(h.xpath('.//svg'))==1
    assert lxml_html.fragment_fromstring(subheading('Numbered','02',family=family)).xpath('.//span[@class="st-subhead-number"]/text()')==['02']
assert set(MANIFEST['operations'])=={'step-up','step-down','add-die','remove-die'}
for k,spec in MANIFEST['operations'].items():
    for size in ('inline','display'):
        op=lxml_html.fragment_fromstring(operation(k,size))
        assert op.get('aria-label')==spec['label'] and op.get('data-size')==size
        assert op.xpath('.//path/@d')==[spec['path']]
        labeled=lxml_html.fragment_fromstring(operation(k,size,label=True))
        assert labeled.text_content()==spec['label']
        assert labeled.xpath('.//span[@class="st-operation"]/@aria-hidden')==['true']
for side,page in [('web',None),('left',148),('right',149)]:
    f=lxml_html.fragment_fromstring(footer('Chapter',page=page,side=side))
    assert f.get('data-side')==side
    assert f.xpath('.//span[@class="st-footer-number"]/text()')==([str(page)] if page else [])
    assert f.xpath('.//span[@class="st-footer-title"]/text()')==['Chapter']
    assert len(f.xpath('.//span[@class="st-motif"]/i'))==3
    assert f.xpath('.//span[@class="st-footer-brand"]/span[@class="st-rule-label"]/text()')==["Division 12"]
    assert len(f.xpath('.//svg[@class="st-footer-shoulder"]'))==1
for bad in (lambda:footer('X',page=2),lambda:footer('X',side='left'),lambda:footer('X',side='right',page=0),lambda:operation('wrong'),lambda:operation('step-up','wrong')):
    try:bad();raise AssertionError('Invalid display input accepted')
    except ValueError:pass
css=(ROOT/'styles/components.css').read_text()
assert '.st-footer[data-side="right"] .st-footer-shoulder{transform:scaleX(-1)}' in css
assert 'st-category-icon' not in css
assert '--st-rule-gap:3px' in (ROOT/'styles/tokens.css').read_text()
assert 'padding:0 0 var(--st-rule-gap) 12px' in css and 'padding-top:var(--st-rule-gap)' in css
assert 'text-box-edge:cap alphabetic' in css
assert 'align-items:flex-end;justify-content:space-between' in css
assert 'align-items:flex-start;gap:5px' in css
assert lxml_html.fragment_fromstring(major_heading('Horta','Lifeform or individual')).xpath('.//div[@class="st-major-type"]/span[@class="st-rule-label"]/text()')==['Lifeform or individual']
assert '.st-motif i+i,.st-clock-segments i+i{' in css
assert '.st-callout[data-size="compact"]{padding-block:' in css
assert '.st-callout[data-size="compact"]::before' not in css

for value in ('d2','2d8','d8 + d6','d12+d4','d4/d8','d2–d6','d2+','d20'):
    s=lxml_html.fragment_fromstring(notation(value));assert s.get('aria-label')==value
# Counted dice are individual glyphs; no visible numeric prefix, all original operators retained.
for value,sides,tails in [('2d12',['12','12'],''),('2d8',['8','8'],''),('3d6 + 2d4',['6','6','6','4','4'],' + '),('2d8/2d6',['8','8','6','6'],'/'),('2d4+',['4','4'],'+')]:
    expr=lxml_html.fragment_fromstring(notation(value))
    visual=expr.xpath('./span[@class="st-notation-visual"]')[0]
    assert visual.xpath('./span[@class="st-die"]/@data-sides')==sides
    assert (visual.text or '')+''.join(el.tail or '' for el in visual)==tails
    assert expr.get('aria-label')==value
assert notation('0d8')=='0d8'
assert notation('Roll 2d12')=='Roll 2d12'
for kind,operand,expected in [('add-die','d6','add d6'),('remove-die','d6','remove d6'),('step-up','d8 → d10','d8 → d10'),('step-down','d8 → d6','d8 → d6')]:
    inline=lxml_html.fragment_fromstring(operation_inline(kind,operand))
    assert inline.text_content()==expected
    assert inline.xpath('.//span[@class="st-operation"]/@data-operation')==[kind]
for kind,operand in [('add-die','+ d6'),('remove-die','− d6')]:
    try:operation_inline(kind,operand);raise AssertionError('Redundant sign accepted')
    except ValueError:pass
tab=lxml_html.fragment_fromstring(table(['Source','Visual'],[['2d12','2d12']],plain_columns=(0,)))
assert tab.xpath('.//td[1]/text()')==['2d12']
assert tab.xpath('.//td[2]//span[@class="st-die"]/@data-sides')==['12','12']
for ticks in (3,5,7):
 for filled in range(ticks+1):
  s=lxml_html.fragment_fromstring(clock(ticks,filled));assert len(s.xpath('.//i'))==ticks and len(s.xpath('.//i[@data-filled="true"]'))==filled
  s=lxml_html.fragment_fromstring(clock(ticks,filled,'radial',tn=11,interval='sample'))
  assert len(s.xpath('.//path'))==ticks and len(s.xpath('.//path[@class="filled"]'))==filled
  assert len(set(s.xpath('.//path/@d')))==ticks
  assert s.xpath('.//text')[0].text==f'{filled}/{ticks}' and s.get('aria-label')==f'{filled} of {ticks} ticks, TN 11, sample'
assert RESOURCE_MARKS=={'pp':'PP','ap':'AP','sp':'SP','threat':'THREAT'}
assert [RESOURCES[k] for k in RESOURCE_MARKS]==['Plot Points','Advancement Points','Stunt Points','Threat']
for k,mark in RESOURCE_MARKS.items():
    c=lxml_html.fragment_fromstring(counter(k,19,42))
    assert c.get('aria-label')==f'{RESOURCES[k]}: 19 / 42'
    assert c.xpath('.//span[@class="st-counter-label"]')[0].text==mark
    assert len(c.xpath('.//span[@class="st-motif"]/i'))==3
    assert not c.xpath('.//svg')
    m=lxml_html.fragment_fromstring(resource_mark(k));assert m.get('aria-label')==RESOURCES[k] and m.text_content()==mark
for k in RESOURCES:
    for n in (1,6,11,16,100):
        for v in (0,n//2,n):
            x=lxml_html.fragment_fromstring(track(k,v,n))
            meter=x.xpath('.//*[@role="meter"]')[0]
            assert meter.get('aria-valuenow')==str(v) and meter.get('aria-valuemax')==str(n)
            assert meter.get('aria-label')==RESOURCES[k]
            assert len(meter.xpath('./span[@class="st-track-segment"]'))==n
            assert len(meter.xpath('./span[@data-filled="true"]'))==v
            assert len(meter.xpath('./span[@data-filled="false"]'))==n-v
            assert not x.xpath('.//meter')
for data in (major_heading('Long heading to wrap naturally','02 / Gameplay'), subheading('Making a Test','02'),subheading('Unnumbered')):
    h=lxml_html.fragment_fromstring(data)
    assert len(h.xpath('.//svg[@class="st-shoulder"]'))==1
assert not lxml_html.fragment_fromstring(subheading('Unnumbered')).xpath('.//span[@class="st-subhead-number"]')

try:die(8,9);raise AssertionError('face bounds not enforced')
except ValueError:pass
for sec in e.navigation['field_guide']['sections']:
 assert all(x in ids for x in sec['record_ids'])
for g in e.navigation['glossary']:assert e.resolve(g['primary_target']).split('#')[0] in ids
def check(i):
 try:
  md,body=e.read(i)
  source_anchors=set(re.findall(r'\{#([^} ]+)\}',body))
  related=[]
  rendered=lxml_html.fragment_fromstring(render_body(body,md,e.route,related=related))
  assert not any(h.text_content().strip().casefold()=='governing rules' for h in rendered.xpath('.//h1|.//h2|.//h3|.//h4|.//h5|.//h6'))
  actual=set(rendered.xpath('.//@id'))
  if not source_anchors<=actual:raise ValueError(f'Explicit anchors not retained: {source_anchors-actual}')
  if any(len(h.xpath('./svg[@class="st-shoulder"]'))!=1 for h in rendered.xpath('.//*[@class="st-subhead"]')):raise ValueError('Missing shared shoulder')
  if rendered.xpath('.//a[starts-with(@href,"ref:")]'):raise ValueError('Unresolved ref')
  if rendered.xpath('.//table[not(parent::div[@class="st-table-wrap"])]'):raise ValueError('Unwrapped table')
  if re.search(r'\{\{(?:block|field|view|context|record):',rendered.text_content()):raise ValueError('Raw view token')
  profile_facts(md)
  return (i,None,len(rendered.xpath('.//table')),len(rendered.xpath('.//a[@data-record-ref]'))+len(related))
 except Exception as exc:return (i,str(exc),0,0)
errors=[];tables=links=0
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
 for i,err,t,l in pool.map(check,sorted(ids)):
  if err:errors.append((i,err))
  tables+=t;links+=l
print(f'Records: {len(ids)}; family mappings: {len(types)}; Field Guide sections: {len(e.navigation["field_guide"]["sections"])}; glossary entries: {len(e.navigation["glossary"])}')
print(f'Rendered tables: {tables}; resolved ref occurrences: {links}; errors: {len(errors)}')
for i,err in errors:print(i,err)
if errors:sys.exit(1)
