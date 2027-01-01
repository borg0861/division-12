"""Setting-only catalog and chapter source mapping, independent of the rules export."""
from pathlib import Path
import re, yaml, json
from lxml import html
from components import esc, major_heading, subheading, reading_links, mini_entry
from adapter import render_body
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'

# Only exact editorial-only phrases from the reviewed source files are excluded.
EDITORIAL_SENTENCES=(
 'The precise fate of its local facilities and arrangements remains open.',
 'Their individual history remains to be developed.',
 'The exact disposition of local repositories during the period of separation, and their subsequent relationship to the Warehouse, remain open.',
 "The precise fate of the directorate's principal facilities remains open.",
 'The implications for particular Special Collections facilities and holdings remain a subject for development.',
)

def clean_source(filename):
    p=(DOCS/filename).resolve()
    if p.parent!=DOCS.resolve():raise ValueError('Setting source must be an explicitly mapped editorial document')
    raw=p.read_text()
    lines=[]
    for line in raw.splitlines():
        if line.startswith(('*Reader-facing chapter draft','*Editorial draft:','*Approved original Division 12 lore','**Further reading:**')):continue
        for sentence in EDITORIAL_SENTENCES:line=line.replace(' '+sentence,'').replace(sentence,'')
        lines.append(line)
    return '\n'.join(lines).strip()+'\n'

def section(source,title,include_heading=True):
    matches=list(re.finditer(r'^(#{1,6}) +(.+?)\s*$',source,re.M))
    hits=[(i,m) for i,m in enumerate(matches) if m.group(2)==title]
    if len(hits)!=1:raise ValueError(f'Expected exactly one heading {title!r}')
    i,m=hits[0];end=next((n.start() for n in matches[i+1:] if len(n.group(1))<=len(m.group(1))),len(source))
    return source[m.start() if include_heading else m.end():end].strip()+'\n'

def source_text(spec):
    source=clean_source(spec['source'])
    if 'sections' in spec:
        source='\n'.join(section(source,t,not spec.get('omit_section_headings')) for t in spec['sections'])
    elif 'section' in spec:
        source=section(source,spec['section'],False)
    else:
        source=re.sub(r'^# [^\n]+\n','',source,count=1)
    if 'paragraphs' in spec:
        chunks=[x.strip() for x in re.split(r'\n\s*\n',source) if x.strip() and not x.startswith('#')]
        source='\n\n'.join(chunks[i] for i in spec['paragraphs'])
    return source.strip()+'\n'

def load_setting(e):
    c=yaml.safe_load((ROOT/'site/setting_content.yaml').read_text())
    refs={}
    for p in c['references']:
        for name,data in yaml.safe_load((DOCS/p).read_text())['entries'].items():
            if name in refs:raise ValueError('Duplicate source map '+name)
            refs[name]=data['franchise_sources']
    cats={x['id']:x['title'] for x in c['categories']}
    records={}
    for x in c['records']:
        rid=x['id']
        if rid in records or rid in e.records or rid in e.aliases:raise ValueError('Duplicate setting ID '+rid)
        if not re.fullmatch(r'(civilization|organization|location|person)\.[a-z0-9-]+',rid) or x['category'] not in cats:raise ValueError(rid)
        x['markdown']=source_text(x);x['sources']=refs.get(x['source'],[]);records[rid]=x
    for x in records.values():
        for rid in x.get('related',[]):
            if rid not in records:e.resolve(rid)
    return cats,records

def article(markdown,title,route):
    return render_body(markdown,{'title':title},route)

def body_text(body):return html.fragment_fromstring(body).text_content().strip()

def summary_for(body):
    paragraphs=html.fragment_fromstring(body).xpath('./p[not(em) or normalize-space(.)!=normalize-space(em)]')
    if not paragraphs:raise ValueError('Setting article has no reader-facing paragraph')
    return re.split(r'(?<=[.!?])\s+',paragraphs[0].text_content().strip(),maxsplit=1)[0]

def related_content(ids,records,e,route):
    if not ids:return ''
    return subheading('Related entries')+'<ul>'+''.join(f'<li><a href="{esc(route(r))}" data-record-ref="{esc(r)}">{esc(records[r]["title"] if r in records else e.records[e.resolve(r)]["metadata"]["title"])}</a></li>' for r in ids)+'</ul>'

def catalog_controls():
    return '<div class="st-filter-bar"><label>Find an entry <input type="search" data-catalog-query></label><span role="status" data-catalog-count></span></div>'

def catalog_portal(items,base):
    from components import destination_card
    descriptions={
        'species':'Peoples and character species profiles.',
        'civilizations':'Cultures, governments and civilizations.',
        'worlds-locations':'Worlds, settlements and locations.',
        'organizations':'Institutions, groups and programs.',
        'equipment':'Technology, equipment and consumables.',
        'starships':'Vessels and starframes.',
        'lifeforms-individuals':'Lifeforms and individual profiles.',
        'artifacts-anomalies':'Unexplained objects and phenomena.',
        'notable-people':'People of the Division 12 universe.',
        'artifacts':'Artifact profiles.',
        'anomalies-phenomena':'Anomaly and phenomenon profiles.',
        'assets-complications':'Character traits and their effects.',
        'skills-specialties':'Skills, training and specialties.',
        'archetypes':'Archetypes and qualifications.',
        'stunts':'Ways to spend stunt points.'
    }
    return '<div class="st-portal">'+''.join(destination_card(title,base+'field-guide/'+key+'/',descriptions.get(key,''),play_only=play) for key,title,play in items)+'</div>'

def render_setting_catalogs(cats,records,e,page,route,base,search_data):
    rows={c:[] for c in cats}
    for rid,r in records.items():
        cat=cats[r['category']];body=article(r['markdown'],r['title'],route);summary=summary_for(body);label={'civilization':'Civilization','organization':'Organization','location':'Location','person':'Person'}[rid.split('.')[0]]
        era=r.get('era','');era_html='<p class="st-subtle">'+esc(era)+'</p>' if era else ''
        metadata={'id':rid,'title':r['title'],'type':rid.split('.')[0],'summary':summary}
        ps=html.fragment_fromstring(body).xpath('./p[not(em) or normalize-space(.)!=normalize-space(em)]')
        excerpt=''.join('<p>'+esc(n.text_content().strip())+'</p>' for n in ps[:2])
        mini=mini_entry(metadata,route(rid),era_html+excerpt,kind=label)
        search_data[rid]={'title':r['title'],'summary':summary,'search_text':body_text(body),'url':route(rid),'category':cat,'audience':'setting','explore_summary':summary,'explore_text':body_text(body),'mini':mini,'era':era}
        rows[r['category']].append(f'<div data-catalog-entry data-tags="{esc(json.dumps([label]+([era] if era else [])))}">{mini}</div>')
        before,_=reading_links([('Home',base),('Field Guide',base+'field-guide/'),(cat,base+'field-guide/'+r['category']+'/'),(r['title'],None)])
        sources=''
        if r['sources']:
            sources=subheading('Further reading')+'<ul>'+''.join(f'<li><a href="{esc(s["url"])}">{esc(s["scope"])}</a> <span class="st-subtle">(StarTrek.com)</span></li>' for s in r['sources'])+'</ul>'
        backrefs=[i for i,x in records.items() if rid in x.get('related',[])]
        related=list(dict.fromkeys(r.get('related',[])+backrefs))
        content=before+major_heading(r['title'],cat,id=rid)+era_html+body+related_content(related,records,e,route)+sources
        onpage=[(h.text_content().strip(),'#'+h.get('id')) for h in html.fragment_fromstring(body).xpath('./h2[@id]|./h3[@id]')]
        page(Path('records')/rid,r['title'],content,context='Field Guide / '+cat,onpage=onpage)
    for key,title in cats.items():
        before,_=reading_links([('Home',base),('Field Guide',base+'field-guide/'),(title,None)])
        page(Path('field-guide')/key,title,before+major_heading(title,'Field Guide')+catalog_controls()+'<div class="st-trait-list">'+''.join(rows[key])+'</div>',context='Field Guide')
