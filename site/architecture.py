"""Presentation-only reading hierarchy and canonical content coverage."""
from pathlib import Path
import re, yaml
from collections import Counter

def rid(value):
    return value if '.' in value else 'rule.'+value

def slug(title):
    return re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')

def load(export):
    config=yaml.safe_load(Path(__file__).with_name('architecture.yaml').read_text())
    primary=Counter(); paths=set()
    for part in config['parts']:
        for chapter in part['chapters']:
            for section in chapter['sections']:
                section.setdefault('id',slug(section['title']))
                for key in ('records','links'):
                    section[key]=[rid(r) for r in section.get(key,[])]
                    for r in section[key]: export.resolve(r)
                primary.update(section['records'])
                for cat in section.get('catalogs',[]):
                    assert cat in {s['id'] for s in export.navigation['field_guide']['sections']},cat
                path=(part['id'],chapter['id'],section['id'])
                assert path not in paths,path
                paths.add(path)
    review={rid(r) for r in config['review_only']}
    canonical={r for c in export.navigation['chapters'].values() for r in c['contents']}
    missing=canonical-set(primary)-review
    assert not missing, f'Unmapped canonical chapter records: {sorted(missing)}'
    assert not (set(primary)&review), 'Review material also in reading sequence'
    assert not (review-canonical), 'Unknown review record'
    assert not [r for r,n in primary.items() if n>1], 'Duplicate primary placement'
    return config,review

def chapter_path(part,chapter):
    return Path('rulebook')/part['id']/chapter['id']

def section_path(part,chapter,section):
    path=chapter_path(part,chapter)
    return path/section['id'] if chapter.get('split') else path

def render_architecture(e,config,review,page,route,base,mini,body_for,search_data):
    from components import major_heading,subheading,esc,reading_links
    from lxml import html
    from editorial import reading_body
    from components import destination_card
    editorial=yaml.safe_load(Path(__file__).with_name('reading_intros.yaml').read_text())
    def url(path):
        return base+path.as_posix().rstrip('/')+'/'
    def para(text):
        return '<p>'+esc(text)+'</p>' if text else ''
    def synopsis(key,fallback=''):
        text=editorial.get(key,fallback) or ''
        return re.split(r'(?<=[.!?])\s+',text,maxsplit=1)[0]
    def label_link(title,href): return f'<a href="{esc(href)}">{esc(title)}</a>'
    def list_links(items):
        return '<ul>'+''.join('<li>'+label_link(t,u)+'</li>' for t,u in items)+'</ul>'
    def header(title,kind,crumbs,previous=None,following=None):
        before,after=reading_links(crumbs,previous,following)
        return before+major_heading(title,kind),after
    def search_page(key,title,summary,path,category):
        search_data[key]={'title':title,'summary':summary,'search_text':summary,'url':url(path),'category':category}
    sections={s['id']:s for s in e.navigation['field_guide']['sections']}
    root=Path('rulebook'); root_url=url(root)
    parts=config['parts']; reading=[]
    for p in parts:
        for c in p['chapters']:
            reading.append((c['title'],url(chapter_path(p,c))))
            if c.get('split'):
                reading.extend((s['title'],url(section_path(p,c,s))) for s in c['sections'])
    def adjacent(href):
        i=next(i for i,(_,u) in enumerate(reading) if u==href)
        return reading[i-1] if i else None,reading[i+1] if i+1<len(reading) else None
    def section_links(p,c):
        return [(s['title'],url(section_path(p,c,s))+('' if c.get('split') else '#'+s['id'])) for s in c['sections']]
    def contents(p,c):
        return '<div class="st-rulebook-contents">'+''.join(destination_card(s['title'],u,synopsis(s['id'],s.get('intro',''))) for s,(_,u) in zip(c['sections'],section_links(p,c)))+'</div>'
    def catalog_links(keys):
        if not keys:return ''
        return '<div class="st-filter-bar">'+''.join(label_link('Browse '+sections[k]['title'],base+'field-guide/'+k+'/') for k in keys)+'</div>'
    def render_section(s,number,standalone=False):
        out='' if standalone else subheading(s['title'],id=s['id'])
        intro=editorial.get(s['id'],s.get('intro'))
        out+=('<p class="st-chapter-lead">'+esc(intro)+'</p>') if intro else ''
        if s.get('note') and 'not yet available' not in s['note']:out+='<p class="st-subtle">'+esc(s['note'])+'</p>'
        if s.get('excerpt'):
            root=html.fragment_fromstring(body_for['reference.getting-started'])
            if s['excerpt']=='intro':
                excerpt=[n for n in root.xpath('./p') if n.text_content().startswith(('People before roles.','A player character (PC)'))]
                assert len(excerpt)==2
            else:
                heading=root.xpath('./h2[@id="at-the-table"]')[0]
                excerpt=[]; n=heading.getnext()
                while n is not None and n.tag!='h2':
                    excerpt.append(n);n=n.getnext()
            out+=''.join(html.tostring(n,encoding='unicode') for n in excerpt)
        for r in s['records']:
            metadata=e.records[r]['metadata']
            # Reuse the rendered canonical body, keeping the original address and
            # namespacing duplicate headings on reading pages only.
            root=html.fragment_fromstring(body_for[r])
            for n in root.xpath('.//*[@id]'):
                n.set('id',r+'--'+n.get('id'))
            for a in root.xpath('.//a[starts-with(@href,"#")]'):
                a.set('href','#'+r+'--'+a.get('href')[1:])
            reading_body(root)
            # Keep direct references available, but no boilerplate link between
            # the heading and its first paragraph. Each record still has its
            # stable chapter anchor and standalone URL.
            heading=f'<h{2 if standalone else 3} class="st-reading-topic" id="{esc(r)}">{esc(metadata["title"])}<a class="st-topic-link" href="{esc(route(r))}" aria-label="Open {esc(metadata["title"])} separately" title="Open this topic separately">↗</a></h{2 if standalone else 3}>'
            out+='<section class="st-record-section st-reading-topic-section">'+heading+html.tostring(root,encoding='unicode')+'</section>'
        if s['links']:
            out+='<nav class="st-chapter-more" aria-label="Further reading"><h4>Further reading</h4><div class="st-rulebook-contents">'+''.join(destination_card(e.records[r]['metadata']['title'],route(r),e.records[r]['metadata'].get('summary','')) for r in s['links'])+'</div></nav>'
        if s.get('recommendations'):
            out+=subheading('Division recommendations')+para('These are examples of useful training drawn from existing Qualification profiles, not requirements for belonging to a division or holding an assignment. The listed ratings are prerequisites only if you choose to purchase the corresponding Qualification; station and permanent command rules still apply.')
            for title,qualifications in (
                ('Command',['starfleet-flight-controller','starfleet-bridge-officer']),
                ('Operations',['starfleet-engineering-officer','starfleet-tactical-officer','starfleet-communications-officer','starfleet-operations-officer']),
                ('Sciences',['starfleet-science-officer','starfleet-medical-officer']),
                ('Special Collections',['division-12-artifact-containment'])):
                out+=f'<h3>{esc(title)}</h3><div class="st-trait-list">'+''.join(mini('qualification.'+q) for q in qualifications)+'</div>'
        out+=catalog_links(s.get('catalogs',[]))
        return out
    toc=''
    for pi,p in enumerate(parts,1):
        pp=root/p['id']; pu=url(pp)
        toc+=f'<section class="st-rulebook-part"><h2>{label_link(p["title"],pu)}</h2>{para(p.get("intro"))}<div class="st-rulebook-contents">'
        part_list=''
        for ci,c in enumerate(p['chapters'],1):
            cp=chapter_path(p,c); cu=url(cp); num=f'{pi}.{ci}'
            title=c['title']; crumb=[('Home',base),('Rulebook',root_url),(p['title'],pu),(title,None)]
            before,after=header(title,p['title'],crumb,*adjacent(cu))
            toc+=destination_card(title,cu,synopsis(c['id'],c.get('intro','')))
            part_list+=destination_card(title,cu,synopsis(c['id'],c.get('intro','')))
            intro=editorial.get(c['id'],c.get('intro'))
            main=before+('<p class="st-chapter-lead">'+esc(intro)+'</p>' if intro else '')
            if c.get('split'):
                if c.get('checklist'):
                    main+=f'<p>Work through the steps in order. You can check them off as you go; your progress stays in this browser.</p><div class="st-creation-progress" role="status"><span data-creation-progress>0 of {len(c["sections"])} steps complete</span><progress data-creation-meter value="0" max="{len(c["sections"])}" aria-label="Character creation progress"></progress></div><ol class="st-checklist">'+''.join(f'<li><span class="st-step-number" aria-hidden="true">{i:02}</span><div>{label_link(s["title"],u)}{para(synopsis(s["id"],s.get("intro")))}</div><input type="checkbox" data-creation-step="{esc(s["id"])}" aria-label="Completed {esc(s["title"])}"></li>' for i,(s,(_,u)) in enumerate(zip(c['sections'],section_links(p,c)),1))+'</ol>'
                else:main+=contents(p,c)
                for si,s in enumerate(c['sections'],1):
                    sp=section_path(p,c,s); su=url(sp)
                    sb,sa=header(s['title'],title,crumb[:-1]+[(title,cu),(s['title'],None)],*adjacent(su))
                    page(sp,s['title'],sb+render_section(s,f'{num}.{si}',True)+sa,context=title,onpage=[(e.records[r]['metadata']['title'],'#'+r) for r in s['records']])
                    search_page('page:'+sp.as_posix(),s['title'],editorial.get(s['id'],s.get('intro','')),sp,'Rulebook')
            else:
                for si,s in enumerate(c['sections'],1):main+=render_section(s,f'{num}.{si}')
            page(cp,title,main+after,context=p['title'],onpage=[] if c.get('split') else [(s['title'],'#'+s['id']) for s in c['sections']])
            search_page('page:'+cp.as_posix(),title,editorial.get(c['id'],c.get('intro','')),cp,'Rulebook')
        toc+='</div></section>'
        pb,pa=header(p['title'],'Rulebook',[('Home',base),('Rulebook',root_url),(p['title'],None)],following=(p['chapters'][0]['title'],url(chapter_path(p,p['chapters'][0]))))
        page(pp,p['title'],pb+para(p.get('intro'))+'<div class="st-rulebook-contents">'+part_list+'</div>'+pa,context='Rulebook')
        search_page('page:'+pp.as_posix(),p['title'],p.get('intro',''),pp,'Rulebook')
    legacy={
        'action-economy':'playing/time-space-actions','action-resolution':'playing/core','combat':'playing/encounters/combat',
        'equipment':'technology/equipment','foundation-10':'character/creation/traits','foundation-11':'playing/core/plot-points-and-stunts',
        'foundation-12':'character/creation','foundation-13':'character/creation/development','foundation-14':'gm/people',
        'foundation-15':'setting','foundation-16':'technology/interactions','foundation-17':'playing/encounters/social-encounters',
        'foundation-18':'playing/encounters/investigation-and-exploration','foundation-19':'technology/construction',
        'foundation-7':'technology/vessels','foundation-8':'character/creation/attributes','foundation-9':'character/creation/skills',
        'health-survival':'playing/health','heroic-resources':'playing/core','reactions-hazards':'playing/health/conditions-and-hazards'}
    assert set(legacy)==set(e.navigation['chapters'])
    legacy_html='<details class="st-legacy-index"><summary>Find an older chapter link</summary><ul>'+''.join(f'<li id="{esc(k)}">{label_link(e.navigation["chapters"][k]["title"],base+"rulebook/"+v+"/")}</li>' for k,v in legacy.items())+'</ul></details>'
    page(root,'Rulebook',major_heading('Rulebook','Division 12')+'<p class="st-chapter-lead">Whether you are making your first character or looking up a rule mid-adventure, start with the chapter that fits what you are doing. The Field Guide and Glossary are always close at hand.</p><div class="st-rulebook-index">'+toc+legacy_html+'</div>')
    # No fictitious adventure is published. Canonical practice scenes are clearly distinct.
    ap=Path('adventures')
    practice=[r for r in e.records if r.startswith(('reference.playtest-','reference.quick-playtest-','reference.mixed-scale-playtest-'))]
    text=major_heading('Adventures','Division 12')+para('Complete adventures will appear here when approved. New Inductees is planned but is not yet available.')
    text+='<div data-reader-view="play">'+subheading('Practice scenes')+para('These existing examples help you try the rules; they are not complete adventures.')+'<div class="st-trait-list">'+''.join(mini(r) for r in practice)+'</div></div><div data-reader-view="explore"><p>Spoiler-free adventure dossiers will appear here when approved.</p></div>'
    page(ap,'Adventures',text)
    search_page('page:adventures','Adventures','Practice scenes and complete adventures when available.',ap,'Adventures')
    search_data['page:adventures'].update(audience='setting',explore_summary='Spoiler-free adventure dossiers will appear when approved.',explore_text='Adventure dossiers')
    for r in practice: search_data[r]['category']='Adventures'
