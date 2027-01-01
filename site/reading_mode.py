"""Presentation-only selection of existing descriptive material. Never a rule compiler."""
from pathlib import Path
from lxml import html
import re, yaml
from components import esc, major_heading, subheading, reading_links

MECHANICAL_CATALOGS={'archetypes','skills-specialties','assets-complications','stunts'}
SHARED={'species','starframe','adversary','technology','weapon','armor','explosive','consumable','artifact','encounter'}
SETTING={
 'rule.foundation-15-1-the-mandate', 'rule.foundation-15-2-what-makes-an-artifact',
 'rule.foundation-15-4-special-collections','rule.foundation-15-5-historical-succession',
 'rule.foundation-15-6-the-principal-facility-and-satellite-sites'
}
# Selected sentences/paragraphs are existing canonical words, not rewritten lore.
def paragraphs(body):
    return [n.text_content().strip() for n in html.fragment_fromstring(body).xpath('./p')]
def sentences(text):
    return re.split(r'(?<=[.!?])\s+',text.strip())
def p_html(text):return '<p>'+esc(text)+'</p>'
def view(mode,body):return f'<div data-reader-view="{mode}">{body}</div>'
def extract(rid,meta,body):
    typ=meta['type']; ps=paragraphs(body); stats=meta.get('stats',{})
    if rid=='species.vulcan':
        root=html.fragment_fromstring(body); out=[]; active=True
        for n in root:
            text=n.text_content().strip()
            if n.tag in ('h2','h3','h4'):
                if n.get('id')=='profile':active=False
                elif text=='A body adapted to Vulcan':active=True;out.append((text,'h'))
                elif text=='Playing a Vulcan':active=False
                elif n.tag=='h2' and active:out.append((text,'h'))
            elif n.tag=='p' and active and not text.startswith('Era note:'):out.append((text,'p'))
        return meta['summary'], ''.join(subheading(t) if kind=='h' else p_html(t) for t,kind in out)
    if typ in ('species','starframe'):
        # The first prose sentence was checked across the existing 75 profiles.
        # Skip italic/heading-like blocks and explicit editorial/mechanical phrases.
        first=next((p for p in ps if p and p[0].isalpha() and len(p)>35),'')
        sentence=sentences(first)[0] if first else ''
        if not sentence or re.search(r'\b(?:profile|catalog|attribute|rating|PC|AP|d\d+)\b',sentence,re.I):
            return '', ''
        return sentence,p_html(sentence)
    if typ=='adversary':
        summary=meta.get('summary','')
        if rid=='adversary.jemhadar-sentry':return '', ''
        return summary,p_html(summary)
    if typ=='technology':
        summary=meta.get('summary','')
        # Explicitly exclude rules-heavy sentence(s); leave mixed entries for review.
        if rid in {'technology.technology-probes-and-holographic-recorders','technology.technology-communicator-and-universal-translator','technology.technology-engineering-toolkit'}:return '', ''
        first=sentences(summary)[0]
        if re.search(r'\b(?:PC|AP|roll|test|bonus|rating|Consumable|§)\b',first,re.I):return '', ''
        return first,p_html(first)
    if typ=='artifact':
        provenance=stats.get('provenance','')
        safe={'artifact.the-bajoran-votive-candle','artifact.the-janitor-s-key','artifact.the-architect-s-chalk','artifact.the-cardassian-evidence-pouch','artifact.the-dead-man-s-communicator'}
        effect=stats.get('effect',meta.get('summary','')) if rid in safe else ''
        return provenance, p_html(provenance)+ (p_html(effect) if effect else '')
    if rid=='encounter.tribbles':
        return meta['summary'].split(';')[0]+'.',p_html(meta['summary'].split(';')[0]+'.')
    if rid=='encounter.telepathic-lure':
        return meta['summary'].split(';')[0]+'.',p_html(meta['summary'].split(';')[0]+'.')
    if rid in SETTING:
        if rid.endswith('the-mandate'): selected=[ps[0],ps[1]] if len(ps)>1 else ps
        elif rid.endswith('what-makes-an-artifact'):selected=ps[:3]  # classified case not part of general reading
        elif rid.endswith('special-collections'):selected=ps[:4]  # stop before field certification/game guidance
        elif rid.endswith('historical-succession'):selected=ps
        else:selected=ps # facilities
        return sentences(selected[0])[0] if selected else '', ''.join(p_html(x) for x in selected)
    return '', ''

def classification(rid,meta,summary):
    if rid in SETTING:return 'setting'
    if meta['type'] in SHARED:return 'shared'
    return 'mechanical'

def explore_mini(meta,href,summary,detail):
    # Shared mini component has its own mode-specific region, but one native disclosure.
    from components import mini_entry
    return mini_entry(meta,href,explore_summary=summary,explore_detail=detail)

def setting_pages(e,page,base,route,info,search_data,portal):
    from setting_content import source_text, article, body_text, summary_for, catalog_portal
    from components import destination_card
    config=yaml.safe_load(Path(__file__).with_name('reading_mode.yaml').read_text())
    root=Path('universe'); path=lambda x:base+x.as_posix()+'/'
    links=[(c['title'],path(root/c['id'])) for c in config['chapters']]
    cat_titles={s['id']:s['title'] for s in e.navigation['field_guide']['sections']}
    cat_titles.update({key:title for key,title,_ in portal})
    for i,c in enumerate(config['chapters']):
        p=root/c['id'];title=c['title']
        prev=links[i-1] if i else None;nxt=links[i+1] if i+1<len(links) else None
        before,after=reading_links([('Home',base),('Division 12',path(root)),(title,None)],prev,nxt)
        content=before+major_heading(title,'A Universe of Endless Wonder');text='';summary='';onpage=[]
        if c.get('source'):
            rendered=article(source_text(c),title,route)
            # Avoid a second copy of a title that is already supplied by the page heading.
            node=html.fragment_fromstring(rendered)
            if len(node) and node[0].tag=='h2' and node[0].text_content().strip()==title:
                node.remove(node[0])
            rendered=html.tostring(node,encoding='unicode');content+=rendered;text=body_text(rendered);summary=summary_for(rendered)
            onpage=[(h.text_content().strip(),'#'+h.get('id')) for h in node.xpath('./h2[@id]|./h3[@id]')]
        for rid in c.get('records',[]):
            assert rid in SETTING and info[rid]['explore_text'],rid
            content+=subheading(e.records[rid]['metadata']['title'])+info[rid]['explore_html'];text+=' '+info[rid]['explore_text']
        if c.get('chapters'):
            for child in c['chapters']:
                t=next(x['title'] for x in config['chapters'] if x['id']==child)
                content+=f'<p><a href="{esc(path(root/child))}">Read {esc(t)}</a></p>'
        if c.get('references'):
            content+=subheading('Further reading')+'<ul>'+''.join(f'<li><a href="{esc(r["url"])}">{esc(r["title"])}</a></li>' for r in c['references'])+'</ul>'
        if c.get('catalogs'):
            content+=catalog_portal([(cat,cat_titles[cat],False) for cat in c['catalogs']],base)
        page(p,title,content+after,context='Division 12',onpage=onpage)
        search_data['page:'+p.as_posix()]={'title':title,'summary':summary,'search_text':text,'url':path(p),'category':'Division 12','audience':'setting','explore_summary':summary,'explore_text':text}
    content=major_heading('A Universe of Endless Wonder','Division 12')+'<div class="st-portal st-explore-portal">'+''.join(destination_card(t,u,search_data['page:universe/'+c['id']]['summary'] or ('Browse technology and starships.' if c['id']=='technology' else ''),art=base+'assets/division-12.webp' if c['id']=='welcome' else '') for c,(t,u) in zip(config['chapters'],links))+'</div>'
    page(root,'A Universe of Endless Wonder',content,context='Division 12')
    return links

def descriptive_links(body,config,route):
    if not body:return ''
    root=html.fragment_fromstring(body,create_parent='div')
    terms=config['glossary']
    pattern=re.compile(r'(?<!\w)('+'|'.join(re.escape(x) for x in terms)+r')(?:s)?(?!\w)',re.I)
    names={x.casefold():x for x in terms}
    for p in root.xpath('.//p'):
        # All selected paragraphs are text-only; no existing inline links to destroy.
        text=p.text or ''; matches=list(pattern.finditer(text))
        if not matches:continue
        p.text=text[:matches[0].start()]
        for i,m in enumerate(matches):
            term=names[m.group(1).casefold()];target=terms[term]['record']
            a=html.Element('a',href=route(target));a.set('data-record-ref',target);a.set('data-glossary-term',term);a.set('class','st-context-ref');a.text=m.group()
            a.tail=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]
            p.append(a)
    return ''.join(html.tostring(n,encoding='unicode') for n in root)
