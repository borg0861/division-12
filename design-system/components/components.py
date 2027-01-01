"""Framework-neutral HTML render helpers. No game mechanics are implemented here."""
from pathlib import Path
import html, json, re, math
ROOT=Path(__file__).resolve().parents[1]
MANIFEST=json.loads((Path(__file__).with_name('component_manifest.json')).read_text())
DICE=json.loads((ROOT/'assets/dice/registry.json').read_text())
ASSET_BASE=''
def configure_asset_base(base):
    """Set a single site-relative asset mount at application startup."""
    global ASSET_BASE
    ASSET_BASE=str(base).rstrip('/')+'/' if base else ''

RESOURCES={**{key:spec['label'] for key,spec in MANIFEST['resources'].items()},'health':'Health','stress':'Stress','wounds':'Wounds','shields':'Shields','hull':'Hull'}
RESOURCE_MARKS={key:spec['mark'] for key,spec in MANIFEST['resources'].items()}
def esc(value): return html.escape(str(value),quote=True)
def attr(name,value): return f' {name}="{esc(value)}"' if value is not None else ''
def motif():
    """Decorative triplet; shares the clock segment geometry, never represents capacity."""
    return '<span class="st-motif" aria-hidden="true"><i></i><i></i><i></i></span>'
def heading_shoulder():
    """Shared curved shoulder with an angled transition and thin vertical tail."""
    return '<svg class="st-shoulder" viewBox="0 0 108 70" aria-hidden="true" focusable="false"><path d="M5 56V25Q5 4 26 4H79L106 25" fill="none" stroke="currentColor" stroke-width="8"/><path d="M5 56V69" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
def major_heading(title,kind,id=None,level=1,family=None,aside_html=None):
    """Family is retained for compatibility; shoulders no longer show category icons."""
    if level not in (1,2): raise ValueError('Major heading level must be 1 or 2')
    title_html=f'<h{level}>{esc(title)}</h{level}>'
    if aside_html: title_html=f'<div class="st-major-title-row">{title_html}<div class="st-major-aside">{aside_html}</div></div>'
    return f'<header class="st-major"{attr("id",id)}><div class="st-major-track">{heading_shoulder()}<div class="st-major-type"><span class="st-rule-label">{esc(kind)}</span>{motif()}</div></div>{title_html}</header>' 
def subheading(title,number=None,id=None,level=2,family=None):
    if level not in (2,3,4): raise ValueError('Unsupported heading level')
    n=f'<span class="st-subhead-number">{esc(number)}</span>' if number is not None else ''
    return f'<h{level} class="st-subhead"{attr("id",id)}>{heading_shoulder()}{n}<span class="st-subhead-text">{esc(title)}</span></h{level}>'
def footer(title,identity='Division 12',page=None,side='web'):
    """Page number is supplied by the print layout, never inferred here."""
    if side not in ('web','left','right'): raise ValueError('Invalid footer side')
    if side=='web' and page is not None: raise ValueError('Web footers do not have page numbers')
    if side!='web' and (not isinstance(page,int) or isinstance(page,bool) or page<1): raise ValueError('A print footer requires a positive page number')
    shoulder='<svg class="st-footer-shoulder" viewBox="0 0 108 56" aria-hidden="true" focusable="false"><path d="M5 2V27Q5 51 28 51H78L106 28" fill="none" stroke="currentColor" stroke-width="8"/></svg>'
    number=f'<span class="st-footer-number" aria-label="Page {page}">{page}</span>' if page is not None else ''
    return f'<footer class="st-footer" data-side="{side}"><span class="st-footer-edge">{shoulder}{number}</span><span class="st-footer-title">{esc(title)}</span><span class="st-footer-brand"><span class="st-rule-label">{esc(identity)}</span>{motif()}</span></footer>'
def related_rules(links):
    """Small post-footer reference list. No governing-rules heading or duplicate mechanics."""
    if not links:return ''
    unique={}
    for target,href,label in links:unique.setdefault(target,(href,label))
    return '<nav class="st-related-rules" data-reader-view="play" aria-label="Related rules"><strong>Related rules</strong><ul>'+''.join(f'<li><a href="{esc(href)}" data-record-ref="{esc(target)}">{esc(label)}</a></li>' for target,(href,label) in unique.items())+'</ul></nav>'

def package_ap(value):
    return f'<span class="st-package-ap"><span class="st-package-ap-label">Package {term("AP","AP")}</span><strong>{esc(value)}</strong></span>'

def operation(kind,size='inline',label=False):
    """Presentation-only symbol; does not infer or execute a dice operation."""
    if kind not in MANIFEST['operations']: raise ValueError('Unknown mechanical operation')
    if size not in ('inline','display'): raise ValueError('Invalid operation size')
    spec=MANIFEST['operations'][kind]
    name=spec['label']
    glyph=f'<svg class="st-operation-glyph" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{spec["path"]}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    mark=f'<span class="st-operation" data-operation="{kind}" data-size="{size}" role="img" aria-label="{esc(name)}">{glyph}</span>'
    if label:
        return f'<span class="st-operation-labeled"><span class="st-operation" data-operation="{kind}" data-size="{size}" aria-hidden="true">{glyph}</span><span>{esc(name)}</span></span>'
    return mark
def operation_inline(kind,operand_text):
    """Compact, explicit operation; operand text is supplied without a redundant sign."""
    if kind not in MANIFEST['operations']: raise ValueError('Unknown mechanical operation')
    operand=str(operand_text).strip()
    if not operand: raise ValueError('Missing operation operand')
    verb=MANIFEST['operations'][kind].get('inline_verb')
    symbol=operation(kind)
    if verb:
        if operand.startswith(('+','-','−','–')): raise ValueError('Use an unsigned operand with add/remove')
        symbol=f'<span aria-hidden="true">{symbol}</span>'
        operand=f'{verb} {operand}'
    return f'<span class="st-operation-inline">{symbol}<span>{esc(operand)}</span></span>'
def callout(kind,body_html,size='standard',label=None):
    if kind not in MANIFEST['semantic_blocks']: raise ValueError(f'Unmapped callout {kind}')
    if size not in ('standard','compact'): raise ValueError('Invalid callout size')
    return f'<aside class="st-callout" data-kind="{kind}" data-size="{size}"><span class="st-callout-label">{esc(label or MANIFEST["semantic_blocks"][kind]["label"])}</span>{body_html}</aside>'
def dice_sprite():
    """Mount the one shared sprite once at the document root, before dice are rendered."""
    return (ROOT/'assets/dice/dice-sprite.svg').read_text()

def die(sides,face=None,size='inline',state=None,label_mode='auto'):
    k=f'd{sides}'
    if k not in DICE: raise ValueError(f'Unsupported die {k}')
    if face is not None and (not isinstance(face,int) or isinstance(face,bool) or not 1<=face<=sides): raise ValueError('Invalid die face')
    if size not in ('inline','display','small'): raise ValueError('Invalid die size')
    if state not in (None,'selected','discarded'): raise ValueError('Invalid die state')
    if label_mode not in ('auto','none','number'): raise ValueError('Invalid die label mode')
    label=f'{k} showing {face}' if face is not None else k
    if state: label+=f', {state}'
    art=DICE[k];x,y=art["label_center"]
    number='' if label_mode=='none' or (label_mode=='auto' and face is None and size=='display') else f'<span class="st-die-name" style="--st-die-label-x:{x}%;--st-die-label-y:{y}%" aria-hidden="true">{face if face is not None else sides}</span>'
    return f'<span class="st-die" data-sides="{sides}" data-size="{size}"{attr("data-state",state)} role="img" aria-label="{esc(label)}"><svg class="st-die-art" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><use href="#{art["symbol"]}"/></svg>{number}</span>' 
# Match entire rating / simple dice expression. Expand positive quantities visually; retain exact source in the accessible label.
TOKEN=re.compile(r'(?:(?P<count>[1-9]\d*))?d(?P<sides>20|12|10|8|6|4|2)(?!\d)')
EXPRESSION=re.compile(r'\s*(?:[1-9]\d*)?d(?:20|12|10|8|6|4|2)(?:\s*(?:\+|/|–|-|−|→)\s*(?:[1-9]\d*)?d(?:20|12|10|8|6|4|2))*\s*\+?\s*\Z')
def notation(exact_text):
    text=str(exact_text)
    if not EXPRESSION.fullmatch(text): return esc(text)
    parts=[]; cursor=0
    for m in TOKEN.finditer(text):
        if m.start()>cursor: parts.append(esc(text[cursor:m.start()]))
        parts.append(die(int(m['sides']),size='small') * int(m['count'] or 1));cursor=m.end()
    parts.append(esc(text[cursor:]))
    return f'<span class="st-dice-expression" role="img" aria-label="{esc(text)}"><span class="st-notation-visual" aria-hidden="true">{"".join(parts)}</span></span>'
def clock(ticks,filled,style='horizontal',label=None,tn=None,interval=None):
    if any(not isinstance(x,int) or isinstance(x,bool) for x in (ticks,filled)) or ticks<1 or not 0<=filled<=ticks: raise ValueError('Invalid clock display values')
    if style not in ('horizontal','radial'): raise ValueError('Invalid clock variant')
    details=f'{filled} of {ticks} ticks'+(f', TN {tn}' if tn is not None else '')+(f', {interval}' if interval is not None else '')
    if style=='horizontal':
        visual='<span class="st-clock-segments" aria-hidden="true">'+''.join(f'<i data-filled="{str(i<filled).lower()}"></i>' for i in range(ticks))+'</span>'
        fraction=f'<span aria-hidden="true">{filled} / {ticks}'+(f' · TN {esc(tn)}' if tn is not None else '')+'</span>'
    else:
        # Explicit annular wedges avoid incompatible pathLength/dashoffset rendering.
        arcs=[]
        def point(r,a): return f'{50+r*math.cos(a):.5f} {50+r*math.sin(a):.5f}'
        step=2*math.pi/ticks; gap=min(math.radians(5),step/5)
        for i in range(ticks):
            a=-math.pi/2+i*step+gap/2; b=a+step-gap
            large=int(b-a>math.pi)
            path=f'M {point(45,a)} A 45 45 0 {large} 1 {point(45,b)} L {point(31,b)} A 31 31 0 {large} 0 {point(31,a)} Z'
            arcs.append(f'<path class="{"filled" if i<filled else "empty"}" d="{path}"/>')
        visual=f'<svg class="st-clock-ring" viewBox="0 0 100 100" aria-hidden="true">{"".join(arcs)}<text x="50" y="50" dominant-baseline="central">{filled}/{ticks}</text></svg>'
        fraction=f'<span aria-hidden="true">TN {esc(tn)}</span>' if tn is not None else ''
    visible_label=f'<span class="st-clock-label" aria-hidden="true">{esc(label)}</span>' if label else ''
    return f'<span class="st-clock" data-style="{style}" role="img" aria-label="{esc((str(label)+", " if label else "")+details)}">{visible_label}{visual}{fraction}'+(f'<span aria-hidden="true">{esc(interval)}</span>' if interval is not None else '')+'</span>'
def resource_mark(resource):
    """Compact, typographic mark; no pictograms or independent rules."""
    if resource not in RESOURCE_MARKS: raise ValueError('Unknown resource mark')
    return f'<span class="st-resource-mark" data-resource="{resource}" role="img" aria-label="{esc(RESOURCES[resource])}" title="{esc(RESOURCES[resource])}"><span aria-hidden="true">{RESOURCE_MARKS[resource]}</span></span>'
def counter(resource,value,maximum=None):
    if resource not in RESOURCES: raise ValueError('Unknown resource')
    amount=esc(value)+(f' / {esc(maximum)}' if maximum is not None else '')
    if resource not in RESOURCE_MARKS:
        return f'<span class="st-counter st-counter-track" data-resource="{resource}"><span>{esc(RESOURCES[resource])}</span><span class="st-counter-value">{amount}</span></span>'
    label=RESOURCES[resource]
    return f'<span class="st-counter st-resource-counter" data-resource="{resource}" role="img" aria-label="{esc(label)}: {amount}" title="{esc(label)}"><span class="st-resource-frame" aria-hidden="true"></span><span class="st-counter-label" aria-hidden="true">{RESOURCE_MARKS[resource]}</span><span class="st-counter-value" aria-hidden="true">{amount}</span>{motif()}</span>'
def track(resource,value,maximum):
    """One rectangular segment per supplied capacity point; no tracking rules are inferred."""
    if resource not in RESOURCES or any(not isinstance(n,int) or isinstance(n,bool) for n in (value,maximum)) or not 0<=value<=maximum or maximum<=0: raise ValueError('Invalid display track')
    label=RESOURCES[resource]
    segments=''.join(f'<span class="st-track-segment" data-filled="{str(i<value).lower()}" aria-hidden="true"></span>' for i in range(maximum))
    return f'<div class="st-track"><span class="st-counter st-counter-track" data-resource="{resource}"><span>{esc(label)}</span><span class="st-counter-value">{value} / {maximum}</span></span><span class="st-track-segments" data-resource="{resource}" role="meter" aria-label="{esc(label)}" aria-valuemin="0" aria-valuemax="{maximum}" aria-valuenow="{value}">{segments}</span></div>'
def trait_entry(name, ratings_html, summary, detail_html):
    """One accessible native disclosure. Provide canonical reader-facing fields only.
    ratings_html and detail_html are trusted rendered HTML; authoring/control metadata
    is not a display input. Keep mechanical prose intact.
    """
    return (f'<details class="st-trait-entry"><summary class="st-trait-summary">'
            f'<span class="st-trait-name">{esc(name)}</span>'
            f'<span class="st-trait-ratings">{ratings_html}</span>'
            f'<span class="st-trait-description">{esc(summary)}</span>'
            f'<span class="st-trait-chevron" aria-hidden="true"></span></summary>'
            f'<div class="st-trait-detail">{detail_html}</div></details>')

def trait_list(entries):
    """A group of independent disclosures with full-width details, not a table."""
    return '<div class="st-trait-list">'+''.join(entries)+'</div>'

def table(headers,rows,caption=None,plain_columns=()):
    out='<div class="st-table-wrap" role="region" aria-label="'+esc(caption or 'Reference table')+'" tabindex="0"><table>'
    if caption: out+=f'<caption>{esc(caption)}</caption>'
    out+='<thead><tr>'+''.join(f'<th scope="col">{esc(h)}</th>' for h in headers)+'</tr></thead><tbody>'
    for row in rows:
        if len(row)!=len(headers): raise ValueError('Row length mismatch')
        out+='<tr>'+''.join(f'<td>{esc(v) if i in plain_columns else notation(v)}</td>' for i,v in enumerate(row))+'</tr>'
    return out+'</tbody></table></div>'
def facts_for(metadata):
    """At-a-glance values only; full canonical body is always rendered in full profile.
    Never infer missing numeric information or flatten variable packages."""
    s=metadata.get('stats',{});t=metadata['type']; out=[]
    def add(label,key):
        if key in s and s[key] is not None and isinstance(s[key],(str,int,float)) and not isinstance(s[key],bool):out.append((label,s[key]))
    if t in ('asset','complication'): add('Ratings','ratings')
    elif t=='species':
        if 'base' not in s: add('Package AP','package_ap');add('Remaining AP at 280','remaining_ap_at_280')
    elif t in ('archetype','qualification'):
        add('AP','ap');add('Rating','rating')
        if t=='qualification':add('General Skills','general_skills');add('Relevant Specialty','required_specialty')
    elif t=='stunt': add('SP cost','sp');add('Category','category');add('Requires','requires');add('Critical','critical')
    elif t=='weapon': add('Basic damage','basic_damage');add('Trained damage','trained_damage');add('Range zones','range_zones')
    elif t=='armor': add('Threshold bonus','threshold_bonus')
    elif t=='technology': add('Access','access')
    elif t=='explosive':add('Zones affected','zones_affected');add('Fuse','fuse')
    elif t=='adversary':
        for label,key in [('Category','category'),('Defense','defense'),('Health','health'),('Major','major'),('Severe','severe'),('Competence','competence'),('Save','save')]:add(label,key)
    elif t=='starframe':
        for label,key in [('Size','size'),('Hull','hull'),('Shields','shields'),('Armor','armor'),('Thresholds','thresholds'),('PC Defense','hero_defense'),('NPC Defense','npc_defense'),('Capacity','capacity')]:add(label,key)
    elif t=='encounter': add('Clock ticks','clock_segments')
    elif t=='artifact': add('Catalog number','catalog_number');add('Effect','effect')
    elif t=='consumable': add('Effect','effect')
    elif t=='skill': pass
    # Skill, artifact, consumable may have no scalar quick facts; body remains complete.
    return out
def profile_facts(metadata):
    facts=facts_for(metadata)
    if not facts:return ''
    return '<dl class="st-stat-grid">'+''.join(f'<div><dt>{esc(k)}</dt><dd>{notation(v)}</dd></div>' for k,v in facts)+'</dl>'
def catalog_card(metadata,href):
    kind=MANIFEST['record_families'][metadata['type']]['label']
    return f'<article class="st-card" data-record-id="{esc(metadata["id"])}"><span class="st-card-kind">{esc(kind)}</span><h3><a href="{esc(href)}" data-record-ref="{esc(metadata["id"])}">{esc(metadata["title"])}</a></h3><p>{esc(metadata.get("summary",""))}</p></article>'
def mini_entry(metadata,href,detail_html='',explore_summary=None,explore_detail='',kind=None,show_kind=True):
    """Compact native disclosure with canonical summary, facts and permanent destination."""
    if kind is None:kind=MANIFEST['record_families'][metadata['type']]['label']
    summary=esc(metadata.get("summary",""))
    details=profile_facts(metadata)+detail_html
    if explore_summary is not None:
        play_summary=summary
        if explore_summary and explore_summary != metadata.get("summary",""):
            play_summary=f'{esc(explore_summary)} <span class="st-mini-mechanics">{summary}</span>'
        summary=f'<span data-reader-view="play">{play_summary}</span><span data-reader-view="explore">{esc(explore_summary)}</span>'
        details=f'<div data-reader-view="play">{details}</div><div data-reader-view="explore">{explore_detail}</div>'
    return (f'<details class="st-trait-entry st-mini-entry" data-record-id="{esc(metadata["id"])}">'
            f'<summary class="st-trait-summary"><span class="st-trait-name">{esc(metadata["title"])}</span>'
            f'<span class="st-trait-ratings">{esc(kind) if show_kind else ""}</span><span class="st-trait-description">{summary}</span>'
            '<span class="st-trait-chevron" aria-hidden="true"></span></summary>'
            f'<div class="st-trait-detail">{details}'
            f'<p><a href="{esc(href)}" data-record-ref="{esc(metadata["id"])}">Full entry</a></p></div></details>')

def reading_links(crumbs,previous=None,following=None):
    trail='<nav class="st-breadcrumb" aria-label="Breadcrumb">'+' / '.join(
        f'<a href="{esc(url)}">{esc(label)}</a>' if url else f'<span aria-current="page">{esc(label)}</span>'
        for label,url in crumbs)+'</nav>'
    adjacent='<nav class="st-reading-links" aria-label="Reading sequence">'
    if previous: adjacent+=f'<a rel="prev" href="{esc(previous[1])}">← {esc(previous[0])}</a>'
    if following: adjacent+=f'<a rel="next" href="{esc(following[1])}">{esc(following[0])} →</a>'
    return trail,adjacent+'</nav>'

def glossary_entry(entry,href):
    return f'<article class="st-glossary-entry"><h3>{esc(entry["term"])}</h3><p>{esc(entry["summary"])}</p><a href="{esc(href)}" data-record-ref="{esc(entry["primary_target"])}">{"Full entry" if entry.get("explore_view") else "Full rule"}</a></article>'
def term(term,label=None):
    return f'<button class="st-term" type="button" data-st-term="{esc(term)}">{esc(label or term)}</button>'
def header(identity,links,hero=False,context=None,home_href='#main',navigation_html=None,brand_src=None):
    """Compact main navigation; hero mode starts over artwork and pins on scroll."""
    menu_icon='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 6h16M4 12h16M4 18h16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
    search_icon='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
    ctx=f'<span class="st-nav-context">{esc(context)}</span>' if context else ''
    brand_image=f'<img src="{esc(brand_src)}" alt="" width="36" height="36">' if brand_src else ''
    rows=''.join(f'<a href="{esc(href)}">{esc(title)}</a>' for title,href in links)
    if navigation_html is not None:rows=navigation_html
    return f'<a class="st-skip" href="#main">Skip to content</a><header class="st-header" data-mode="{"hero" if hero else "standard"}"><div class="st-nav-row"><button class="st-nav-icon" type="button" data-st-menu aria-label="Menu" aria-expanded="false" aria-controls="st-menu">{menu_icon}<span class="st-nav-label">Menu</span></button><a class="st-brand" href="{esc(home_href)}">{brand_image}<span>{esc(identity)}</span></a>{ctx}<button class="st-nav-icon" type="button" data-st-search-toggle aria-label="Search site" aria-expanded="false" aria-controls="st-rule-search-panel">{search_icon}<span class="st-nav-label">Search</span></button></div><nav id="st-menu" class="st-menu" aria-label="Main navigation" hidden>{rows}<button class="st-nav-link" type="button" data-st-glossary>Quick glossary</button></nav><section id="st-rule-search-panel" class="st-rule-search-panel" aria-label="Site search" hidden><input id="st-rule-search" type="search" aria-label="Search site" placeholder="Search rules, terms, equipment…" autocomplete="off"><div id="st-rule-search-results" class="st-rule-search-results"></div></section></header>'

def site_footer(links,home_href,rights_notice=None):
    """Functional footer, below the decorative component. Rights copy must be owner supplied."""
    notice=esc(rights_notice) if rights_notice else 'Publication notice and credits pending review.'
    return f'<footer class="st-site-footer" aria-label="Site information"><div><strong>Division 12</strong><p>{notice}</p></div><nav aria-label="Site links"><strong>Navigate</strong><ul><li><a href="{esc(home_href)}">Home</a></li><li><button class="st-nav-link" type="button" data-st-glossary>Glossary</button></li></ul></nav>{related_rules(links)}</footer>'

def hero_art(image_src,alt):
    """Full-bleed visual; the shared styles feather the artwork into paper."""
    return f'<div class="st-hero-art"><img class="st-species-hero" src="{esc(image_src)}" alt="{esc(alt)}"></div>'

def side_nav(links):
    if not links:return ''
    return '<aside class="st-side-nav"><details open><summary>On this page</summary><nav aria-label="On this page">'+''.join(f'<a href="{esc(href)}">{esc(title)}</a>' for title,href in links)+'</nav></details></aside>'

def destination_card(title,href,summary='',art='',play_only=False):
    """Navigation card: optional supplied image and source-backed summary."""
    image=f'<img src="{esc(art)}" alt="" loading="lazy">' if art else ''
    desc=f'<span class="st-destination-summary">{esc(summary)}</span>' if summary else ''
    mode=' data-reader-view="play"' if play_only else ''
    return f'<a class="st-destination"{mode} href="{esc(href)}">{image}<span class="st-destination-copy"><strong>{esc(title)}</strong>{desc}</span><span class="st-destination-arrow" aria-hidden="true">↗</span></a>'
