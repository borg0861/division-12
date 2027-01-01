"""Prepare Jekyll input pages from the canonical export and shared component renderer."""
import argparse, json, re, shutil, sys, subprocess, yaml
from pathlib import Path
from urllib.parse import quote
from lxml import html, etree
ROOT=Path(__file__).resolve().parents[1]
DESIGN=ROOT/'design-system'
sys.path.insert(0,str(DESIGN/'components'))
from components import (major_heading, subheading, header, footer, site_footer, side_nav, hero_art, package_ap,
    trait_entry, trait_list, notation, esc, glossary_entry, catalog_card, MANIFEST, dice_sprite)
from adapter import Export, render_body, search_records
from components import mini_entry, profile_facts, reading_links
from architecture import load, render_architecture, section_path
from context_links import linker
from editorial import publication_references, finish_publication
from setting_content import load_setting, render_setting_catalogs, related_content, catalog_portal, article, source_text
from reading_mode import extract, classification, view, setting_pages, MECHANICAL_CATALOGS, SETTING, SHARED, sentences, descriptive_links

def build(export_dir, output, base):
    e=Export(export_dir)
    setting_cats, setting_records=load_setting(e)
    portal=[("species","Species",False),("civilizations","Civilizations",False),("worlds-locations","Worlds & Locations",False),("organizations","Organizations",False),("equipment","Technology & Equipment",False),("starships","Starships",False),("lifeforms-individuals","Lifeforms",False),("artifacts-anomalies","Artifacts & Anomalies",False),("notable-people","Notable People",False)]+[(sec["id"],sec["title"],True) for sec in e.navigation["field_guide"]["sections"] if sec["id"] in MECHANICAL_CATALOGS]
    output=Path(output)
    if output.exists(): raise ValueError('Output must be new; remove the previous generated site first.')
    output.parent.mkdir(parents=True,exist_ok=True)
    shutil.copytree(ROOT/"jekyll",output)
    config=yaml.safe_load((output/"_config.yml").read_text())
    base=base.rstrip('/')+'/' if base.strip('/') else '/'
    def route(target):
        raw,_,_=target.partition('#')
        rid,sep,anchor=(target if raw in setting_records else e.resolve(target)).partition('#')
        return base+'records/'+quote(rid,safe='.')+'/'+('#'+quote(anchor,safe='-_.') if sep else '')
    nav=[('Home',base),('Division 12',base+'universe/'),('Rulebook',base+'rulebook/'),('Field Guide',base+'field-guide/'),('Adventures',base+'adventures/'),('Glossary',base+'glossary/')]
    assets=output/'assets';assets.mkdir()
    shutil.copytree(DESIGN/'styles',assets/'styles')
    shutil.copyfile(DESIGN/'assets/brand/division-12.webp',assets/'division-12.webp')
    shutil.copyfile(DESIGN/'components/interactions.js',assets/'interactions.js')
    # Preserve the exact embedded sprite once per document without duplicating megabytes of pigment:
    # the existing sprite artwork and three texture bytes are unchanged, with local texture URLs.
    import base64
    sprite=etree.fromstring(dice_sprite().encode())
    for i,img in enumerate(sprite.xpath('//*[local-name()="image"]')):
        key='{http://www.w3.org/1999/xlink}href'; value=img.get(key)
        if value and value.startswith('data:image/png;base64,'):
            name=f'pigment-{i}.png'; (assets/name).write_bytes(base64.b64decode(value.split(',',1)[1]))
            img.set(key,base+'assets/'+name)
    (output/"_includes/dice-sprite.html").write_text(etree.tostring(sprite,encoding="unicode"))
    art=DESIGN/'assets/illustration-drafts/vulcan.webp'
    if art.exists():shutil.copyfile(art,assets/'vulcan.webp')
    architecture,review=load(e)
    reading_config=yaml.safe_load((ROOT/'site/reading_mode.yaml').read_text())
    def navlink(title,path):return f'<a href="{esc(base+path)}">{esc(title)}</a>'
    def branch(title,path,children,play_only=False):
        return f'<details class="st-menu-branch"'+(' data-reader-view="play"' if play_only else '')+f'><summary>{esc(title)}</summary>{navlink("Overview",path)}{children}</details>'
    setting_nav=branch('Division 12','universe/',''.join(navlink(c['title'],'universe/'+c['id']+'/') for c in reading_config['chapters']))
    rule_parts=''
    for part in architecture['parts']:
        chs=''
        for c in part['chapters']:
            path=f'rulebook/{part["id"]}/{c["id"]}/'
            ss=''.join(navlink(sec['title'],path+sec['id']+'/' if c.get('split') else path+'#'+sec['id']) for sec in c['sections'])
            chs+=branch(c['title'],path,ss)
        rule_parts+=branch(part['title'],f'rulebook/{part["id"]}/',chs)
    rule_nav=view('explore',navlink('Rulebook','rulebook/'))+branch('Rulebook','rulebook/',rule_parts,True)
    field_nav=branch('Field Guide','field-guide/',''.join(view('play',navlink(title,'field-guide/'+key+'/')) if play else navlink(title,'field-guide/'+key+'/') for key,title,play in portal))
    navigation_html=navlink('Home','')+setting_nav+rule_nav+field_nav+navlink('Adventures','adventures/')+navlink('Glossary','glossary/')+'<label class="st-mode-control"><input type="checkbox" data-reader-toggle checked> Show game mechanics</label>'

    data={'glossary':e.navigation['glossary'],'records':search_records(e),'aliases':e.aliases}
    section_for={r:sec['title'] for sec in e.navigation['field_guide']['sections'] for r in sec['record_ids']}
    for r,d in data['records'].items():
        d['category']=section_for.get(r,'Rulebook')
        d['url']=route(r)
        d['review']=r in review
    (assets/'init.js').write_text('''(async()=>{const base=document.documentElement.dataset.base;const data=await(await fetch(base+'assets/search.json')).json();
function resolve(target){let [rid,a]=target.split('#'),seen=new Set();while(data.aliases[rid]){if(seen.has(rid))throw Error('Alias cycle');seen.add(rid);rid=data.aliases[rid]}return rid+(a?'#'+a:'')}
function route(target){let [rid,a]=resolve(target).split('#');return base+'records/'+encodeURIComponent(rid)+'/'+(a?'#'+encodeURIComponent(a):'')}
StarTrekDesign.init({data,route,resolve,preview:false});})().catch(e=>console.error('Navigation initialization failed',e));''')
    def page(path,title,content,related=(),artwork='',context='Division 12',onpage=(),home=False,full=False):
        p=output/path/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        # Shared component renderers provide semantic fragments. Jekyll owns the page
        # shell, asset links, home navigation, overlays, and final static publishing.
        metadata={
            'layout':'default', 'title':title, 'hero':bool(artwork), 'home':home, 'full_content':full or str(path).startswith('rulebook'),
            'entry_url':route(e.navigation['entry_record']),
            'permalink':'/' if path==Path('.') else '/'+path.as_posix()+'/',
            'render_with_liquid':False,
            'header_html':header('DIVISION 12',nav,hero=bool(artwork),context=context,home_href=base,navigation_html=navigation_html,brand_src=base+"assets/division-12.webp"),
            'artwork':artwork, 'side_nav_html':side_nav(onpage), 'has_side_nav':bool(onpage),
            'page_kind':'home' if home else 'rulebook' if str(path).startswith('rulebook') else 'catalog' if str(path).startswith('field-guide') else 'explore' if str(path)=='universe' else 'article',
            'footer_html':footer(context),
            'site_footer_html':site_footer(related,base,rights_notice=config['fan_project_notice']),
        }
        if home:metadata['home_intro_html']=article(source_text({'source':'approved-setting-introduction.md','sections':['Welcome to Division 12'],'omit_section_headings':True}),'Welcome to Division 12',route)
        p.write_text('---\n'+yaml.safe_dump(metadata,allow_unicode=True,sort_keys=False,width=100000)+'---\n'+content,encoding='utf-8')
    def links(ids):
        return '<ul>'+''.join(f'<li data-reader-view="play"><a href="{esc(route(r))}">{esc(e.records[e.resolve(r).split("#")[0]]["metadata"]["title"])}</a></li>' for r in ids)+'</ul>'
    def listing(title,kind,items):
        return major_heading(title,kind)+items
    bodies={}
    reading_info={}
    add_context=linker(e,route)
    catalog_locations={r:(sec['title'],base+'field-guide/'+sec['id']+'/') for sec in e.navigation['field_guide']['sections'] for r in sec['record_ids']}
    reading_locations={}
    for part in architecture['parts']:
        for chapter in part['chapters']:
            for section in chapter['sections']:
                url=base+section_path(part,chapter,section).as_posix()+'/'
                if not chapter.get('split'):url+='#'+section['id']
                for r in section['records']:reading_locations[r]=(chapter['title'],url)
    def crumbs(r,meta):
        items=[('Home',base)]
        if r in catalog_locations:items.extend([('Field Guide',base+'field-guide/'),catalog_locations[r]])
        elif r in SETTING:items.append(('Division 12',base+'universe/'))
        elif r.startswith(('reference.playtest-','reference.quick-playtest-','reference.mixed-scale-playtest-')):items.append(('Adventures',base+'adventures/'))
        elif r in reading_locations:items.extend([('Rulebook',base+'rulebook/'),reading_locations[r]])
        else:items.append(('Rulebook',base+'rulebook/'))
        return reading_links(items+[(meta['title'],None)])[0]

    groups={'included':'included_traits','optional-expressions':'optional_rated_traits','physiological-options':'additional_traits','learned-abilities':'learned_traits','culture-choices':'recommended_traits'}
    for rid,entry in e.records.items():
        meta,source=e.read(rid);related=[]
        rendered=render_body(source,meta,route,related=related)
        body=add_context(publication_references(html.fragment_fromstring(rendered),e,route,base),rid)
        bodies[rid]=html.tostring(body,encoding='unicode')
        summary,descriptive=extract(rid,meta,bodies[rid])
        descriptive=descriptive_links(descriptive,reading_config,route)
        audience=classification(rid,meta,summary)
        reading_info[rid]={'audience':audience,'explore_summary':summary,'explore_html':descriptive,'explore_text':html.fragment_fromstring(descriptive,create_parent='div').text_content() if descriptive else ''}
        data['records'][rid].update(reading_info[rid])
        if audience=='setting':data['records'][rid]['category']='Division 12'
        if rid=='species.vulcan':
            # Replace only each known derived trait table, checking its actual rows against export associations.
            for anchor,key in groups.items():
                heading=body.xpath(f'.//*[@id="{anchor}"]')[0];wrapper=heading.getnext();assoc=entry['species_associations'][key]
                rows=wrapper.xpath('.//tbody/tr')
                assert len(rows)==len(assoc) and all(a['trait_ref'] in row.xpath('.//a')[0].get('data-record-ref') for row,a in zip(rows,assoc)),key
                entries=[]
                for a in assoc:
                    tr=a['trait_ref'];tm,ts=e.read(tr)
                    detail=render_body(ts,tm,route,anchor_policy=lambda anchor:tr+'--'+anchor,heading_offset=2,related=related)
                    detail=html.tostring(publication_references(html.fragment_fromstring(detail),e,route,base),encoding='unicode')
                    detail+=f'<p><a href="{esc(route(tr))}">Read the full trait</a></p>'
                    entries.append(trait_entry(a['title'],notation(a['rating_display']),a['summary'],detail))
                replacement=html.fragment_fromstring(trait_list(entries));replacement.tail=wrapper.tail;wrapper.getparent().replace(wrapper,replacement)
        onpage=[(h.text_content().strip(),'#'+h.get('id')) for h in body.xpath('./h2[@id]|./h3[@id]')]
        for ref in meta.get('related',[]):
            target=e.resolve(ref);related.append((target,route(target),e.records[target.split('#')[0]]['metadata']['title']))
        label='Field Guide / Species' if rid=='species.vulcan' else MANIFEST['record_families'][meta['type']]['label']
        art_html=hero_art(base+'assets/vulcan.webp','Vulcans overlook a red desert landscape') if rid=='species.vulcan' and art.exists() else ''
        full_body=html.tostring(body,encoding='unicode')
        if audience!='mechanical':
            full_body=view('explore',descriptive or '<p>Descriptive material is not yet available.</p>')+view('play',full_body)
        aside=view('play',package_ap(meta['stats']['package_ap'])) if rid=='species.vulcan' else None
        content=crumbs(rid,meta)+major_heading(meta['title'],label,id=rid,aside_html=aside)+full_body
        setting_related=[key for key,r in setting_records.items() if rid in r.get('related',[])]
        if setting_related:content+=related_content(setting_related,setting_records,e,route)
        page(Path('records')/rid,meta['title'],content,related,art_html,label,onpage,full=audience=='mechanical')
    def mini(rid,show_kind=True):
        rid=e.resolve(rid).split('#')[0]
        meta=e.records[rid]['metadata']
        # Small skills/stunts can be used without leaving the current view. Avoid
        # duplicate heading IDs: links to their original anchors stay canonical.
        detail=''
        if meta['type'] in ('skill','stunt','asset','complication'):
            node=html.fragment_fromstring(bodies[rid])
            if len(node.text_content())<=1800:
                for n in node.xpath('.//*[@id]'):del n.attrib['id']
                for a in node.xpath('.//a[starts-with(@href,"#")]'):a.set('href',route(rid)+a.get('href'))
                detail=html.tostring(node,encoding='unicode')
        info=reading_info[rid]
        if info['audience']!='mechanical':
            return mini_entry(meta,route(rid),detail,info['explore_summary'],info['explore_html'] or '<p>Descriptive material is not yet available.</p>',show_kind=show_kind)
        return mini_entry(meta,route(rid),detail,show_kind=show_kind)
    for r,d in data['records'].items():d['mini']=mini(r)
    render_architecture(e,architecture,review,page,route,base,mini,bodies,data['records'])
    setting_pages(e,page,base,route,reading_info,data['records'],portal)
    render_setting_catalogs(setting_cats,setting_records,e,page,route,base,data['records'])
    # Contextual definitions reuse actual selected prose, even where the RPG term points to a Trait.
    for g in data['glossary']:
        target=e.resolve(g['primary_target']).split('#')[0]
        g['explore_target']=target if reading_info[target]['audience']!='mechanical' else None
        g['explore_summary']=reading_info[target]['explore_summary'] if g['explore_target'] else ''
        mapped=reading_config['glossary'].get(g['term'])
        if mapped:
            # Paragraph text is joined by the renderer; match sentence by explicit prefix.
            # Use source paragraphs rather than concatenated text to preserve boundaries.
            nodes=html.fragment_fromstring(reading_info[mapped['record']]['explore_html'],create_parent='div').xpath('.//p')
            candidates=[sentence for p in nodes for sentence in sentences(p.text_content()) if sentence.startswith(mapped['starts'])]
            assert len(candidates)==1,(g['term'],candidates)
            g['explore_target']=mapped['record'];g['explore_summary']=candidates[0]
        if not g['explore_summary']:g['explore_target']=None
    page(Path('.'),'Home',listing('Division 12','Discover a Universe of Endless Wonder',''),home=True)
    sections=e.navigation['field_guide']['sections']
    page(Path('field-guide'),'Field Guide',listing('Field Guide','Division 12','<div class="st-filter-bar"><a href="'+base+'universe/peoples/">The Galaxy</a><button type="button" data-catalog-search>Search Field Guide</button></div>'+catalog_portal(portal,base)))
    page(Path('field-guide')/'artifacts-anomalies','Artifacts & Anomalies',listing('Artifacts & Anomalies','Field Guide',catalog_portal([('artifacts','Artifacts',False),('anomalies-phenomena','Anomalies & Phenomena',False)],base)),context='Field Guide')
    for s in sections:
        rows=[]; filters=set()
        for r in s['record_ids']:
            meta=e.records[r]['metadata'];stats=meta.get('stats',{})
            tags=[MANIFEST['record_families'][meta['type']]['label']]
            for k in ('category','size','access','minor'):
                v=stats.get(k)
                if isinstance(v,str) and v and v!='—':tags.append(v)
                elif k=='minor' and v is True:tags.append('Minor artifact')
            if isinstance(stats.get('keywords'),list):tags.extend(str(x) for x in stats['keywords'])
            filters.update(tags)
            art_html=f'<img class="st-catalog-art" src="{base}assets/vulcan.webp" alt="Vulcans overlook a red desert landscape" loading="lazy">' if r=='species.vulcan' and art.exists() else ''
            rows.append(f'<div data-catalog-entry data-tags="{esc(json.dumps(tags))}">{art_html}{mini(r,show_kind=s["id"]!="species")}</div>')
        mode='st-catalog-gallery' if s['id'] in ('species','starships','lifeforms-individuals','artifacts') else 'st-trait-list'
        controls='<div class="st-filter-bar"><label>Find an entry <input type="search" data-catalog-query></label><label>Filter <select data-catalog-filter><option value="">All entries</option>'+''.join(f'<option>{esc(t)}</option>' for t in sorted(filters))+'</select></label><span role="status" data-catalog-count></span></div>'
        page(Path('field-guide')/s['id'],s['title'],reading_links([('Home',base),('Field Guide',base+'field-guide/'),(s['title'],None)])[0]+listing(s['title'],'Field Guide',links(s['guide_records']+s['rule_records'])+controls+f'<div class="{mode}">'+''.join(rows)+'</div>'),full=s['id'] in MECHANICAL_CATALOGS)
    page(Path('glossary'),'Glossary',listing('Glossary','Division 12','<button type="button" data-st-glossary>Search Glossary</button>'+''.join(view('play',glossary_entry(x,route(x['primary_target'])))+(view('explore',glossary_entry({**x,'summary':x['explore_summary'],'primary_target':x['explore_target'],'explore_view':True},route(x['explore_target']))) if x['explore_target'] else '') for x in data['glossary'])))
    print('Explore descriptive coverage:',sum(bool(x['explore_text']) for x in reading_info.values()),'records; partial or missing profiles remain editorial work.')
    (assets/'search.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    # Old IDs redirect without changing the canonical destination; preserve fragments.
    for alias in e.aliases:
        target=route(alias);p=output/'records'/alias/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{esc(target)}"><script>location.replace({json.dumps(target)}+location.hash)</script></head><body><a href="{esc(target)}">Continue to the canonical record</a></body></html>')
    finish_publication(output,e,route,base)
    (output/'.nojekyll').touch()
    print(f'Prepared {len(e.records)} canonical Jekyll pages and {len(e.aliases)} alias redirects.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--export',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--base',default='/division-12/');a=p.parse_args();build(a.export,a.output,a.base)
