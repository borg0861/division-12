"""Post-cutover validation gate; historical rules text is evidence, not an expected live rule."""
from pathlib import Path
from collections import Counter
import argparse, hashlib, json, re, shutil, subprocess, sys, tempfile
import yaml, jsonschema
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from render_records import Renderer,TOKEN
from mechanical_regressions import run
from vulcan_pilot_regressions import run_vulcan
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--verify-cutover', action='store_true', help='also verify the exact launch baseline; not required after authorized edits')
p.add_argument('--public-source', action='store_true', help='verify historical sources are excluded from the public checkout')
args=p.parse_args()
r=Renderer(ROOT)
errors=[];counts=Counter()
def check(group, ok, detail):
    counts[group]+=1
    if not ok:errors.append(group+': '+detail)
def eq(group,label,actual,expected):
    check(group,actual==expected,f'{label}: {actual!r} != {expected!r}')
def sha(data):return hashlib.sha256(data).hexdigest()
def load(p):return yaml.safe_load((ROOT/p).read_text())
def readjson(p):return json.loads((ROOT/p).read_text())
a=load('reference/authority.yaml');m=readjson('reference/ownership-manifest.json')
check('authority',a['migration_phase']==6 and a['cutover_authorized'] is True and a['governing_source']=='reference/content-index.json' and a['authority_model']=='canonical-modular-records','authority manifest')
check('authority',m['phase']==6 and m['cutover_authorized'] is True,'ownership authority manifest')
check('authority',set(r.index)==set(m['records']),'indexed records and owners differ')
check('authority',len({d['path'] for d in r.index.values()})==len(r.index),'duplicate indexed paths')
paths={d['path'] for d in r.index.values()}
for source in a['sources']:
    path=source['path']
    check('historical evidence',source['authoritative'] is False and path not in paths,'source incorrectly active: '+path)
    if args.public_source:
        check('historical evidence',not (ROOT/path).exists(),'historical source present in public checkout: '+path)
        continue
    check('historical evidence',(ROOT/path).is_file() and sha((ROOT/path).read_bytes())==source['sha256'],'pinned source changed: '+path)
for k in ('approved_design_decisions','trait_reconciliation','deferred_decisions','subsequent_approved_decisions'):
    for d in a[k]:
        for i in d['record_ids']:check('authority crosswalk',i in r.index,'missing decision target '+i)
for i in a['catalog_navigation'].values():check('navigation',i in r.index and r.index[i]['type']=='reference',i)
for k in ('entry_record','authority_record'):check('navigation',a['consumer_contract'][k] in r.index,k)
# Structural and ownership checks intentionally do not compare current rule content to past prose.
schemas={p.stem.split('.')[0]:json.loads(p.read_text()) for p in (ROOT/'schemas').glob('*.schema.json')}
validators={k:jsonschema.Draft202012Validator(v) for k,v in schemas.items()}
rendered={i:r.render(i) for i in r.index}
bodies={i:s.split('---\n',2)[2] for i,s in rendered.items()}
aliases=readjson('reference/id-aliases.json')
def target_ok(t):
    i,_,frag=t.partition('#');i=aliases.get(i,i)
    return i in r.index and (not frag or '{#'+frag+'}' in bodies[i])
def walk(v,key=''):
    if isinstance(v,dict):
        for k,w in v.items():yield from walk(w,k)
    elif isinstance(v,list):
        for w in v:yield from walk(w,key)
    elif isinstance(v,str) and key in ('rule_refs','equipment_refs','equipment_ref','stunt','rule_ref','base','related','trait_ref','skill_ref','granting_trait_ref','summary_ref') and re.fullmatch(r'[a-z][a-z0-9-]*\.[a-z0-9]+(?:-[a-z0-9]+)*',v):
        yield v
for i,d in r.index.items():
    meta=r.meta[i];owner=m['records'][i];body=bodies[i]
    check('schema',meta['id']==i and all(meta[k]==d[k] for k in ('type','title','source')),i+' index metadata')
    for k in ('common',meta['type']):
        if k in validators:
            es=list(validators[k].iter_errors(meta));check('schema',not es,i+' '+ '; '.join(e.message for e in es))
    check('schema','status' not in meta,i+' generic status field')
    check('ownership',owner['owner_id']==i and owner['path']==d['path'],i+' owner')
    check('ownership',dict(Counter(data.split('::')[0] for _,data in TOKEN.findall(r.bodies[i])))==owner['dependencies'],i+' dependency inventory')
    check('ownership',set(owner['owned_blocks'])=={b for j,b in r.blocks if j==i},i+' block inventory')
    check('ownership',not TOKEN.search(body) and '<!-- owned:' not in body,i+' unexpanded token')
    anchors=re.findall(r'\{#([\w-]+)\}',body)
    check('references',len(set(anchors))==len(anchors),i+' duplicate anchor')
    for t in re.findall(r'\(ref:([a-z0-9.-]+(?:#[a-z0-9-]+)?)\)',body):check('references',target_ok(t),i+' -> '+t)
    for t in walk(meta):check('references',target_ok(t),i+' structured -> '+t)
    for frag in re.findall(r'\]\(#([^)]*)\)',body):
        headings=[re.sub(r'[^\w -]','',x.lower()).replace(' ','-') for x in re.findall(r'^#+ (.+)$',body,re.M)]
        check('references',frag in headings or '{#'+frag+'}' in body,i+' #'+frag)
    check('authority',not re.search(r'https://chatgpt\.com/(?:library|space)[?/]|\bFoundations (?:governs play|remains authoritative)|overall ruleset remains at the pre-cutover checkpoint|Final modular-only cutover has not been authorized',body,re.I),i+' obsolete authority or external rules dependency')
for path in ROOT.rglob('*.md'):
    if '.git' in path.parts or 'templates' in path.parts:continue
    raw=path.read_text()
    if raw.startswith('---\n'):
        try:meta=yaml.safe_load(raw.split('---\n',2)[1])
        except yaml.YAMLError:continue
        if isinstance(meta,dict) and 'id' in meta:
            check('schema',meta['id'] in r.index and r.index[meta['id']]['path']==path.relative_to(ROOT).as_posix(),'unindexed record '+str(path))
for d in m['derived_metadata']:
    i=d['record_id'];check('ownership',r.field(i,d['derived_path'])==r.transform(r.field(i,d['owner_path']),d['transform']),i+' stale derived field '+d['derived_path'])
for group in m['shared_starframe_contexts']:
    for i in group['profiles']:check('ownership','{{body:'+group['owner']+'}}' in r.bodies[i],i+' shared context dependency')
for k,v in aliases.items():check('references',k not in r.index and v in r.index,k+' alias target')
gloss=load('reference/glossary-index.yaml')
check('navigation',len({d['term'].casefold() for d in gloss})==len(gloss),'duplicate glossary terms')
for d in gloss:
    for t in d['targets']:check('navigation',target_ok(t),d['term']+' -> '+t)
    check('navigation',d['kind'] in ('definition','rule-topic') and d['primary_target'] in d['targets'],d['term']+' glossary classification')
field_guide=load('reference/field-guide.yaml')
expected_sections=['Species','Archetypes','Skills & Specialties','Assets & Complications','Stunts','Equipment','Artifacts','Starships','Lifeforms & Individuals','Anomalies & Phenomena']
check('navigation',[d['title'] for d in field_guide['sections']]==expected_sections,'Field Guide section inventory')
check('navigation',Counter(i for d in field_guide['sections'] for i in d['record_ids'])==Counter({i:1 for i,d in r.index.items() if d['type'] not in ('rule','reference')}),'Field Guide catalog coverage')
for d in field_guide['sections']:
    check('navigation',len(set(d['record_ids']))==len(d['record_ids']) and all(target_ok(i) for i in d['record_ids']+d['guide_records']+d['rule_records']),d['title']+' Field Guide targets')
for kind,ids in [('adaptation',['assimilation-drone','borg-maintenance-detail','collective-representative','tactical-drone','vinculum-custodian']),('assimilation',['assimilation-drone','collective-representative'])]:
    vals=[r.field('adversary.'+i,'/stats/exceptional_mechanics/@kind='+kind+'/text') for i in ids]
    check('ownership',len(set(vals))==1,'shared Borg '+kind+' text drift')
chapters=Counter()
for p in (ROOT/'chapters').glob('*.yaml'):
    chapters.update(yaml.safe_load(p.read_text())['contents'])
check('navigation',chapters==Counter({i:1 for i,d in r.index.items() if d['type']=='rule'}),'chapter rule inventory')
sections=load('reference/section-index.yaml')['sections']
for num,d in sections.items():
    check('navigation',bool(d['records']) and all(target_ok(i) for i in d['records']),'section '+num)
for i,body in bodies.items():
    for num in re.findall(r'§+\s*(\d+(?:\.\d+[ab]?)?)',body):check('navigation',num in sections,i+' section '+num)
    for num,t in re.findall(r'\[§{1,2}(\d+(?:\.\d+[ab]?)?)\]\(ref:([^)]*)\)',body):
        check('navigation',num in sections and t.split('#')[0] in {x.split('#')[0] for x in sections[num]['records']},i+' section link '+num)
# Compatible species association contract, applied only where structured IDs are supplied.
def allowed_rating(i,rating):
    p=r.meta[i]['stats'].get('rating_progression')
    if not p or not re.fullmatch(r'd(?:2|4|6|8|10|12)',rating):return False
    n=int(rating[1:]);v=p['values'];mode=p['mode']
    return n in v if mode=='discrete' else v[0]<=n<=v[-1] if mode=='range' else n>=v[0]
for i,meta in r.meta.items():
    stats=meta.get('stats',{})
    if meta['type']=='species':
        seen=set()
        for key in ('included_traits','variable_required_traits','optional_rated_traits','additional_traits','learned_traits','recommended_traits'):
            for assoc in stats.get(key,[]):
                if 'trait_ref' not in assoc:continue
                target=assoc['trait_ref']
                ok=target in r.meta and r.meta[target]['type'] in ('asset','complication')
                check('species associations',ok,i+' -> '+target)
                if not ok:continue
                check('species associations',target not in seen,i+' repeated associated Trait '+target)
                seen.add(target)
                own=r.meta[target];param={x['name'] for x in own['stats'].get('parameters',[])}
                check('species associations',set(assoc.get('parameters',{}))<=param,i+' parameter scope '+target)
                if 'name' in assoc:check('species associations',assoc['name']==own['title'],i+' compatible display name '+target)
                for rating in ([assoc['rating']] if 'rating' in assoc else assoc.get('ratings',[])):
                    check('species associations',allowed_rating(target,rating),i+' rating '+target+' '+rating)
        for rec in stats.get('recommended_skills',[]):
            target=rec['skill_ref'];ok=target in r.meta and r.meta[target]['type']=='skill'
            check('species associations',ok,i+' Skill recommendation '+target)
            if ok:
                for spec in rec.get('specialties',[]):check('species associations',spec in bodies[target],i+' specialty '+target+' '+spec)
    if meta['type'] in ('asset','complication'):
        p=stats.get('rating_progression')
        if p:
            values=p['values']
            check('trait contract',values==sorted(values),i+' progression order')
        for key in ('requirements','advances_from'):
            rel=stats.get(key,{})
            if 'trait_ref' in rel:
                target=rel['trait_ref'];ok=target in r.meta and r.meta[target]['type'] in ('asset','complication')
                check('trait contract',ok,i+' '+key+' '+target)
                if ok:
                    check('trait contract',allowed_rating(target,rel['minimum_rating']),i+' prerequisite rating')
                    if key=='advances_from':
                        check('trait contract',r.meta[target]['type']==meta['type'] and target!=i and min(p['values'])>int(rel['minimum_rating'][1:]),i+' advancement preserves one increasing rating')
        for grant in stats.get('granted_stunts',[]):
            target=grant['stunt'];ok=target in r.meta and r.meta[target]['type']=='stunt'
            check('trait contract',ok,i+' Stunt grant '+target)
            check('trait contract',allowed_rating(i,grant['minimum_rating']),i+' grant rating')
            if ok:check('trait contract',r.meta[target]['stats'].get('granting_trait_ref')==i,i+' reciprocal grant '+target)
    if meta['type']=='stunt' and 'granting_trait_ref' in stats:
        target=stats['granting_trait_ref'];ok=target in r.meta and r.meta[target]['type']=='asset'
        check('trait contract',ok,i+' granting Trait '+target)
        if ok:check('trait contract',any(g['stunt']==i for g in r.meta[target]['stats'].get('granted_stunts',[])),i+' grant reciprocity')
for d in gloss:
    if 'summary_ref' in d:
        target=d['summary_ref'];check('navigation',target in r.meta and d['summary']==r.meta[target]['summary'] and target==d['primary_target'],d['term']+' owner summary')
# Reuse independent deterministic cases without source-row equality or migration-era prose snapshots.
run(r,eq)
run_vulcan(r,eq)
# Exercise all consumer-facing output using only indexed records and live navigation, in isolation.
with tempfile.TemporaryDirectory(prefix='star-trek-canonical-export-') as d:
    root=Path(d)/'source';out=Path(d)/'export'
    files=['scripts/render_records.py','scripts/export_ruleset.py','reference/authority.yaml','reference/content-index.json','reference/ownership-manifest.json','reference/id-aliases.json','reference/glossary-index.yaml','reference/field-guide.yaml','reference/section-index.yaml',*[p.relative_to(ROOT).as_posix() for p in (ROOT/'chapters').glob('*.yaml')],*paths]
    for f in files:
        dest=root/f;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/f,dest)
    check('offline export',all(not (root/s['path']).exists() for s in a['sources']),'historical source in consumer source tree')
    subprocess.run([sys.executable,str(root/'scripts/export_ruleset.py'),'--output',str(out)],check=True)
    bundle=json.loads((out/'ruleset.json').read_text())
    check('offline export',set(bundle['records'])==set(r.index) and bundle['authority_model']==a['authority_model'] and bundle['precedence_policy']==a['precedence_policy'],'export inventory and authority')
    for i,d in bundle['records'].items():
        check('offline export',d['metadata']==r.meta[i] and d['role']==m['records'][i]['role'],i+' builder metadata or role differs')
        check('offline export',(out/d['path']).read_text()==rendered[i],i+' publication text differs')
        if r.meta[i]['type']=='species':
            check('offline export',d.get('species_associations',{})==r.resolve_species_associations(i),i+' resolved associations differ')
    check('offline export',set(bundle['navigation']['chapters'])=={p.stem for p in (ROOT/'chapters').glob('*.yaml')},'chapter export')
    check('offline export',set(bundle['navigation']['sections'])==set(sections),'section export')
    check('offline export',bundle['navigation']['aliases']==aliases and bundle['navigation']['glossary']==gloss,'lookup export')
    check('offline export',bundle['navigation']['field_guide']==field_guide,'Field Guide export')
if args.verify_cutover:
    delta=readjson('reference/phase6-cutover-delta.json')['records']
    prev=readjson('reference/phase5-rendered-delta.json')['records']
    check('cutover baseline',set(delta)==set(r.index)==set(prev),'record inventory at cutover')
    for i,d in delta.items():
        check('cutover baseline',d['phase5_sha256']==prev[i]['phase5_sha256'] and d['phase6_sha256']==sha(rendered[i].encode()),i+' launch hash mismatch')
        check('cutover baseline',(d['phase5_sha256']==d['phase6_sha256'])==(d['reason']=='Unchanged'),i+' undocumented cutover delta')
for g,n in counts.items():print(f'{g}: {n} checks')
for error in errors:print('FAIL:',error)
print(f'Current ruleset: {len(r.index)} indexed records; {sum(counts.values())} checks, {len(errors)} errors.')
sys.exit(bool(errors))
