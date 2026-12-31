"""Build static pages from the canonical consumer export and shared design system."""
import argparse, json, re, shutil, sys, subprocess
from pathlib import Path
from urllib.parse import quote
from lxml import html, etree
ROOT=Path(__file__).resolve().parents[1]
DESIGN=ROOT/'design-system'
sys.path.insert(0,str(DESIGN/'components'))
from components import (major_heading, subheading, header, footer, site_footer, side_nav, hero_art, package_ap,
    trait_entry, trait_list, notation, esc, glossary_entry, catalog_card, MANIFEST, dice_sprite)
from adapter import Export, render_body, search_records

def build(export_dir, output, base):
    e=Export(export_dir)
    output=Path(output)
    if output.exists(): raise ValueError('Output must be new; remove the previous generated site first.')
    output.mkdir(parents=True)
    base=base.rstrip('/')+'/' if base.strip('/') else '/'
    def route(target):
        rid,sep,anchor=e.resolve(target).partition('#')
        return base+'records/'+quote(rid,safe='.')+'/'+('#'+quote(anchor,safe='-_.') if sep else '')
    nav=[('Home',base),('Rulebook',base+'rulebook/'),('Field Guide',base+'field-guide/'),('Glossary',base+'glossary/')]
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
    sprite_html=etree.tostring(sprite,encoding='unicode')
    art=DESIGN/'assets/illustration-drafts/vulcan.webp'
    if art.exists():shutil.copyfile(art,assets/'vulcan.webp')
    data={'glossary':e.navigation['glossary'],'records':search_records(e),'aliases':e.aliases}
    (assets/'search.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    (assets/'init.js').write_text('''(async()=>{const base=document.documentElement.dataset.base;const data=await(await fetch(base+'assets/search.json')).json();
function resolve(target){let [rid,a]=target.split('#'),seen=new Set();while(data.aliases[rid]){if(seen.has(rid))throw Error('Alias cycle');seen.add(rid);rid=data.aliases[rid]}return rid+(a?'#'+a:'')}
function route(target){let [rid,a]=resolve(target).split('#');return base+'records/'+encodeURIComponent(rid)+'/'+(a?'#'+encodeURIComponent(a):'')}
StarTrekDesign.init({data,route,resolve,preview:false});})().catch(e=>console.error('Navigation initialization failed',e));''')
    dialog='<dialog class="st-overlay" id="st-overlay" aria-labelledby="st-overlay-title"><div class="st-overlay-header"><h2 id="st-overlay-title">Glossary</h2><button type="button" data-st-close>Close</button></div><input type="search" id="st-glossary-search" placeholder="Find a rule or term" aria-label="Search Glossary"><div id="st-results"></div></dialog>'
    def page(path,title,content,related=(),artwork='',context='Division 12',onpage=()):
        p=output/path/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        hero=bool(artwork)
        p.write_text(f'<!doctype html><html lang="en" data-base="{esc(base)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} — Division 12</title><link rel="stylesheet" href="{base}assets/styles/tokens.css"><link rel="stylesheet" href="{base}assets/styles/components.css"></head><body>'+sprite_html+header('DIVISION 12',nav,hero=hero,context=context,home_href=base)+f'<main id="main" tabindex="-1" class="st-hero-main">{artwork}<div class="st-shell'+(' st-hero-shell' if hero else '')+'"><div class="st-layout"><div class="st-content">'+content+'</div>'+side_nav(onpage)+'</div>'+footer(context)+site_footer(related,base,rights_notice='Unofficial, noncommercial Star Trek fan RPG. Not affiliated with or endorsed by the rights holders.')+'</div></main><button class="st-top" type="button" hidden>↑ Back to top</button>'+dialog+f'<script src="{base}assets/interactions.js" defer></script><script src="{base}assets/init.js" defer></script></body></html>')
    def links(ids):
        return '<ul>'+''.join(f'<li><a href="{esc(route(r))}">{esc(e.records[e.resolve(r).split("#")[0]]["metadata"]["title"])}</a></li>' for r in ids)+'</ul>'
    def listing(title,kind,items):
        return major_heading(title,kind)+items
    page(Path('.'),'Home',listing('Division 12','Rules reference',f'<p>Discover a Universe of Endless Wonder.</p><p>An unofficial Star Trek tabletop roleplaying game centered on Starfleet Division 12 and Special Collections.</p><p><a href="{route(e.navigation["entry_record"])}">Getting started</a></p><ul><li><a href="{base}rulebook/">Rulebook</a></li><li><a href="{base}field-guide/">Field Guide</a></li><li><a href="{base}glossary/">Glossary</a></li></ul>'))
    ch=e.navigation['chapters']
    page(Path('rulebook'),'Rulebook',listing('Rulebook','Division 12',''.join(subheading(c['title'],id=k)+links(c['contents']) for k,c in ch.items())))
    sections=e.navigation['field_guide']['sections']
    page(Path('field-guide'),'Field Guide',listing('Field Guide','Division 12','<ul>'+''.join(f'<li><a href="{base}field-guide/{s["id"]}/">{esc(s["title"])}</a></li>' for s in sections)+'</ul>'))
    for s in sections:
        cards='<div class="st-cards">'+''.join(catalog_card(e.records[r]['metadata'],route(r)) for r in s['record_ids'])+'</div>'
        page(Path('field-guide')/s['id'],s['title'],listing(s['title'],'Field Guide',links(s['guide_records']+s['rule_records'])+cards))
    page(Path('glossary'),'Glossary',listing('Glossary','Division 12','<button type="button" data-st-glossary>Search Glossary</button>'+''.join(glossary_entry(x,route(x['primary_target'])) for x in e.navigation['glossary'])))
    groups={'included':'included_traits','optional-expressions':'optional_rated_traits','physiological-options':'additional_traits','learned-abilities':'learned_traits','culture-choices':'recommended_traits'}
    for rid,entry in e.records.items():
        meta,source=e.read(rid);related=[]
        rendered=render_body(source,meta,route,related=related)
        body=html.fragment_fromstring(rendered)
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
        content=major_heading(meta['title'],label,id=rid,aside_html=package_ap(meta['stats']['package_ap']) if rid=='species.vulcan' else None)+html.tostring(body,encoding='unicode')
        page(Path('records')/rid,meta['title'],content,related,art_html,label,onpage)
    # Old IDs redirect without changing the canonical destination; preserve fragments.
    for alias in e.aliases:
        target=route(alias);p=output/'records'/alias/'index.html';p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{esc(target)}"><script>location.replace({json.dumps(target)}+location.hash)</script></head><body><a href="{esc(target)}">Continue to the canonical record</a></body></html>')
    (output/'.nojekyll').touch()
    print(f'Built {len(e.records)} canonical record pages and {len(e.aliases)} alias redirects.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--export',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--base',default='/division-12/');a=p.parse_args();build(a.export,a.output,a.base)
