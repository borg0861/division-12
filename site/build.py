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

def build(export_dir, output, base):
    e=Export(export_dir)
    output=Path(output)
    if output.exists(): raise ValueError('Output must be new; remove the previous generated site first.')
    output.parent.mkdir(parents=True,exist_ok=True)
    shutil.copytree(ROOT/"jekyll",output)
    config=yaml.safe_load((output/"_config.yml").read_text())
    base=base.rstrip('/')+'/' if base.strip('/') else '/'
    def route(target):
        rid,sep,anchor=e.resolve(target).partition('#')
        return base+'records/'+quote(rid,safe='.')+'/'+('#'+quote(anchor,safe='-_.') if sep else '')
    nav=[('Home',base),('Rulebook',base+'rulebook/'),('Field Guide',base+'field-guide/'),('Adventures',base+'adventures/'),('Glossary',base+'glossary/')]
    assets=output/'assets';assets.mkdir()
    shutil.copytree(DESIGN/'styles',assets/'styles')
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
    def page(path,title,content,related=(),artwork='',context='Division 12',onpage=(),home=False):
        p=output/path/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        # Shared component renderers provide semantic fragments. Jekyll owns the page
        # shell, asset links, home navigation, overlays, and final static publishing.
        metadata={
            'layout':'default', 'title':title, 'hero':bool(artwork), 'home':home,
            'entry_url':route(e.navigation['entry_record']),
            'permalink':'/' if path==Path('.') else '/'+path.as_posix()+'/',
            'render_with_liquid':False,
            'header_html':header('DIVISION 12',nav,hero=bool(artwork),context=context,home_href=base),
            'artwork':artwork, 'side_nav_html':side_nav(onpage),
            'footer_html':footer(context),
            'site_footer_html':site_footer(related,base,rights_notice=config['fan_project_notice']),
        }
        p.write_text('---\n'+yaml.safe_dump(metadata,allow_unicode=True,sort_keys=False,width=100000)+'---\n'+content,encoding='utf-8')
    def links(ids):
        return '<ul>'+''.join(f'<li><a href="{esc(route(r))}">{esc(e.records[e.resolve(r).split("#")[0]]["metadata"]["title"])}</a></li>' for r in ids)+'</ul>'
    def listing(title,kind,items):
        return major_heading(title,kind)+items
    bodies={}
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
        elif r.startswith(('reference.playtest-','reference.quick-playtest-','reference.mixed-scale-playtest-')):items.append(('Adventures',base+'adventures/'))
        elif r in reading_locations:items.extend([('Rulebook',base+'rulebook/'),reading_locations[r]])
        else:items.append(('Rulebook',base+'rulebook/'))
        return reading_links(items+[(meta['title'],None)])[0]

    groups={'included':'included_traits','optional-expressions':'optional_rated_traits','physiological-options':'additional_traits','learned-abilities':'learned_traits','culture-choices':'recommended_traits'}
    for rid,entry in e.records.items():
        meta,source=e.read(rid);related=[]
        rendered=render_body(source,meta,route,related=related)
        body=add_context(html.fragment_fromstring(rendered),rid)
        bodies[rid]=html.tostring(body,encoding='unicode')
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
                    detail+=f'<p><a href="{esc(route(tr))}">Full trait record</a></p>'
                    entries.append(trait_entry(a['title'],notation(a['rating_display']),a['summary'],detail))
                replacement=html.fragment_fromstring(trait_list(entries));replacement.tail=wrapper.tail;wrapper.getparent().replace(wrapper,replacement)
        onpage=[(h.text_content().strip(),'#'+h.get('id')) for h in body.xpath('./h2[@id]|./h3[@id]')]
        for ref in meta.get('related',[]):
            target=e.resolve(ref);related.append((target,route(target),e.records[target.split('#')[0]]['metadata']['title']))
        label='Field Guide / Species' if rid=='species.vulcan' else MANIFEST['record_families'][meta['type']]['label']
        art_html=hero_art(base+'assets/vulcan.webp','Vulcans overlook a red desert landscape') if rid=='species.vulcan' and art.exists() else ''
        content=crumbs(rid,meta)+major_heading(meta['title'],label,id=rid,aside_html=package_ap(meta['stats']['package_ap']) if rid=='species.vulcan' else None)+html.tostring(body,encoding='unicode')
        page(Path('records')/rid,meta['title'],content,related,art_html,label,onpage)
    def mini(rid):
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
        return mini_entry(meta,route(rid),detail)
    for r,d in data['records'].items():d['mini']=mini(r)
    render_architecture(e,architecture,review,page,route,base,mini,bodies,data['records'])
    page(Path('.'),'Home',listing('Division 12','Discover a Universe of Endless Wonder',''),home=True)
    sections=e.navigation['field_guide']['sections']
    page(Path('field-guide'),'Field Guide',listing('Field Guide','Division 12','<div class="st-filter-bar"><button type="button" data-catalog-search>Search Field Guide</button></div><div class="st-portal">'+''.join(f'<a href="{base}field-guide/{s["id"]}/">{esc(s["title"])}</a>' for s in sections)+'</div>'))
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
            rows.append(f'<div data-catalog-entry data-tags="{esc(json.dumps(tags))}">{art_html}{mini(r)}</div>')
        mode='st-catalog-gallery' if s['id'] in ('species','starships','lifeforms-individuals','artifacts') else 'st-trait-list'
        controls='<div class="st-filter-bar"><label>Find an entry <input type="search" data-catalog-query></label><label>Filter <select data-catalog-filter><option value="">All entries</option>'+''.join(f'<option>{esc(t)}</option>' for t in sorted(filters))+'</select></label><span role="status" data-catalog-count></span></div>'
        page(Path('field-guide')/s['id'],s['title'],reading_links([('Home',base),('Field Guide',base+'field-guide/'),(s['title'],None)])[0]+listing(s['title'],'Field Guide',links(s['guide_records']+s['rule_records'])+controls+f'<div class="{mode}">'+''.join(rows)+'</div>'))
    page(Path('glossary'),'Glossary',listing('Glossary','Division 12','<button type="button" data-st-glossary>Search Glossary</button>'+''.join(glossary_entry(x,route(x['primary_target'])) for x in e.navigation['glossary'])))
    (assets/'search.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    # Old IDs redirect without changing the canonical destination; preserve fragments.
    for alias in e.aliases:
        target=route(alias);p=output/'records'/alias/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{esc(target)}"><script>location.replace({json.dumps(target)}+location.hash)</script></head><body><a href="{esc(target)}">Continue to the canonical record</a></body></html>')
    (output/'.nojekyll').touch()
    print(f'Prepared {len(e.records)} canonical Jekyll pages and {len(e.aliases)} alias redirects.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--export',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--base',default='/division-12/');a=p.parse_args();build(a.export,a.output,a.base)
