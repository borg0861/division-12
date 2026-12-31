"""Expand canonical view tokens into readable Markdown; no external dependencies besides PyYAML.

Use python scripts/render_records.py RECORD_ID or --output DIRECTORY to compile the indexed records.
Keep generated output out of the authoring tree.
"""
from pathlib import Path
import argparse,json,re,yaml
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
TOKEN=re.compile(r'\{\{(value|block|body):([^{}]+)\}\}')
MARK=re.compile(r' <!-- owned:([a-z0-9-]+) -->$')
class Renderer:
 def __init__(self,root=ROOT):
  self.root=Path(root); self.index=json.loads((self.root/'reference/content-index.json').read_text())
  self.meta={};self.bodies={};self.heads={};self.blocks={};self.path_ids={}
  for i,d in self.index.items():
   p=d['path'];raw=(self.root/p).read_text();_,head,body=raw.split('---\n',2)
   self.meta[i]=yaml.safe_load(head);self.heads[i]='---\n'+head+'---\n';self.bodies[i]=body;self.path_ids[p]=i
   for line in body.splitlines():
    if (m:=MARK.search(line)):
     key=(i,m[1]);assert key not in self.blocks,key
     self.blocks[key]=line[:m.start()]
 def field(self,i,pointer):
  x=self.meta[i]
  for part in pointer.strip('/').split('/'):
   part=part.replace('~1','/').replace('~0','~')
   if isinstance(x,list) and part.startswith('@'):
    key,encoded=part[1:].split('=',1);name=unquote(encoded)
    matches=[item for item in x if str(item.get(key))==name]
    if len(matches)!=1:raise ValueError(f'Nonunique or missing selector: {i} {pointer}')
    x=matches[0]
   else:x=x[int(part)] if isinstance(x,list) else x[part]
  return x
 def resolve_trait_association(self,v):
  i=v['trait_ref'];owner=self.meta[i]
  if owner['type'] not in ('asset','complication'):raise ValueError(f'Not a Trait: {i}')
  params=v.get('parameters',{})
  name=owner['title']+(' ('+', '.join(params.values())+')' if params else '')
  rating=v.get('rating') or '/'.join(v.get('ratings',[])) or owner['stats']['ratings']
  return {'trait_ref':i,'title':name,'rating_display':rating,'summary':owner['summary'],'parameters':params,
          **({k:v[k] for k in ('rating','ratings') if k in v})}
 def resolve_species_associations(self,i):
  stats=self.meta[i]['stats']
  groups={}
  for key in ('included_traits','variable_required_traits','optional_rated_traits','additional_traits','learned_traits','recommended_traits'):
   if key in stats and stats[key] and all('trait_ref' in v for v in stats[key]):
    groups[key]=[self.resolve_trait_association(v) for v in stats[key]]
  if 'recommended_skills' in stats:
   groups['recommended_skills']=[{**v,'title':self.meta[v['skill_ref']]['title']} for v in stats['recommended_skills']]
  return groups
 def transform(self,v,kind):
  if kind=='species-attribute-table':
   lines=['| Attribute | Minimum | Maximum |','|---|---|---|']
   for name,range_ in v.items():lines.append(f"| {name.title()} | {range_['minimum']} | {range_['maximum']} |")
   return '\n'.join(lines)
  if kind=='species-trait-table':
   lines=['| Trait | Rating | Summary |','|---|---|---|']
   for item in v:
    a=self.resolve_trait_association(item)
    lines.append(f"| [{a['title']}](ref:{a['trait_ref']}) | {a['rating_display']} | {a['summary']} |")
   return '\n'.join(lines)
  if kind=='species-skill-recommendations':
   links=[]
   for item in v:
    i=item['skill_ref'];name=self.meta[i]['title']
    specs=item.get('specialties',[])
    suffix=' ('+', '.join(specs)+')' if specs else ''
    links.append(f'[{name}](ref:{i})'+suffix)
   return 'Suggested Skills and Specialties: '+'; '.join(links)+'.'
  if kind=='str':return str(v)
  if kind=='comma-list':return ', '.join(v) or '—'
  if kind=='or-list':return ' or '.join(v) or '—'
  if kind=='weapon-keywords':return ', '.join(x for x in v if x not in ('Melee','Ranged')) or '—'
  if kind=='compact':return str(v).replace(' ','')
  if kind=='rating-steps':
   if v=='0':return '0'
   if v=='2d12':return '12'
   return str(sum(int(x)//2 for x in re.findall(r'd(\d+)',str(v))))
  if kind=='investments':
   return ' • '.join(x['skill']+' '+x['rating']+(' ('+', '.join(y['name']+(' '+y['rating'] if y['rating']!='d8' else '') for y in x['specialties'])+')' if x['specialties'] else '') for x in v)
  if kind=='included-traits':return ', '.join(x['name']+' '+x['rating'] for x in v) or '—'
  if kind=='strip-starfleet':return str(v).removeprefix('Starfleet ')
  if kind=='strip-specialties':return v.removeprefix('Suggested Specialties: ')
  if kind=='d20':return 'd20'+(' + '+str(v) if v>0 else '')
  if kind=='health':return str(v)
  if kind=='plus1':return str(v+1)
  if kind=='plus2':return str(v+2)
  if kind=='starframe-summary':return f"{v['size']} vessel; Hull {v['hull']}, Shields {v['shields']}."
  if kind=='species-summary':return f"Species package; {v['package_ap']} AP."
  if kind=='damage-number':return '+'+str(v)
  if kind=='artifact-and-provenance':return v

  if kind=='major-severe':return str(v['major'])+' / '+str(v['severe'])
  if kind=='health-basis':
   return str(v['health'])+({'per_member':' each','per_hero':' per PC'}.get(v['health_basis'],''))
  if kind=='bool-restricted':return 'Restricted' if v else ''
  raise ValueError('Unknown view transform: '+kind)
 def expand(self,text,stack=()):
  def sub(m):
   kind,key=m.groups()
   if kind=='value':
    parts=key.split('::');i,p=parts[:2];return self.transform(self.field(i,p),parts[2] if len(parts)>2 else 'str')
   elif kind=='block':
    parts=key.split('::');i,b=parts[:2];ident=('block',i,b)
    if ident in stack:raise ValueError('Cyclic transclusion: '+str(ident))
    v=self.expand(self.blocks[(i,b)],stack+(ident,))
    return self.transform(v,parts[2] if len(parts)>2 else 'str')
   else:
    i=key;ident=('body',i)
    if ident in stack:raise ValueError('Cyclic transclusion: '+str(ident))
    body=self.bodies[i];body=re.sub(r'^\s*# [^\n]+\n\n','',body,count=1)
    return self.expand(body.rstrip('\n'),stack+(ident,))
  text='\n'.join(MARK.sub('',line) for line in text.split('\n'))
  return TOKEN.sub(sub,text)
 def render(self,i):return self.heads[i]+self.expand(self.bodies[i])
 def sync_derived(self):
  """Regenerate cached metadata, only writing profiles whose derived values changed."""
  manifest=json.loads((self.root/'reference/ownership-manifest.json').read_text());changed=set()
  for d in manifest['derived_metadata']:
   i=d['record_id'];value=self.transform(self.field(i,d['owner_path']),d['transform'])
   if self.field(i,d['derived_path'])==value:continue
   path,key=d['derived_path'].rsplit('/',1)
   parent=self.field(i,path) if path else self.meta[i]
   parent[key]=value;changed.add(i)
  for i in changed:
   path=self.root/self.index[i]['path']
   path.write_text('---\n'+yaml.safe_dump(self.meta[i],sort_keys=False,allow_unicode=True)+'---\n'+self.bodies[i])
  path=self.root/'reference/glossary-index.yaml'
  if path.exists():
   glossary=yaml.safe_load(path.read_text());updated=False
   for entry in glossary:
    if 'summary_ref' in entry:
     summary=self.meta[entry['summary_ref']]['summary']
     if entry['summary']!=summary:entry['summary']=summary;updated=True
   if updated:path.write_text(yaml.safe_dump(glossary,sort_keys=False,allow_unicode=True,width=1000))
  return len(changed)
 def read(self,p):
  p=str(p)
  return self.render(self.path_ids[p]) if p in self.path_ids else (self.root/p).read_text()
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('record',nargs='?');a.add_argument('--output',type=Path);a.add_argument('--sync-derived',action='store_true')
 args=a.parse_args();r=Renderer()
 if args.sync_derived:
  print(f'Synchronized {r.sync_derived()} records')
  r=Renderer()
 if args.output:
  out=args.output.resolve();assert out!=ROOT and ROOT not in out.parents,'Output must be outside the canonical archive tree'
  for i,d in r.index.items():
   p=out/d['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_text(r.render(i))
  print(f'Compiled {len(r.index)} records in {out}')
 elif args.record:print(r.render(args.record),end='')
 elif not args.sync_derived:a.error('Specify a record ID, --output DIRECTORY or --sync-derived')
