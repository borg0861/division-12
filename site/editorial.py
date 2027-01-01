"""Reader-facing publication transformations; canonical text and IDs stay authoritative."""
import re
from lxml import html

# Legacy section identifiers are historical reference labels, not publication
# headings. Exact explicit ref: targets take precedence over this concordance.
EARLY={
 '1.1':'action-resolution','1.2':'dice-ratings','1.3':'minimum-results','1.4':'stunt-generation','1.5':'plot-points','1.6':'assistance',
 '2.2':'initiative','2.3':'activations','2.4':'zones',
 '3.1':'attacks','3.2':'injuries','3.3':'breaking-points','3.4':'breaking-points','3.5':'recovery','3.6':'conditions','3.7':'foundation-14-1-competence',
 '4.1':'plot-points','4.2':'advantages','4.3':'threat','5.1':'reactions','5.2':'hazards',
 '6.1':'equipment-access','6.2':'artifact-interference','6.4':'protection','6.5':'purchasing-power','6.6':'technology-primer','6.7':'equipment-damage','6.8':'weapon-use','6.9':'granted-weapon-stunts','6.10':'explosives','6.11':'protection','6.12':'consumables-and-division-12',
 '8.3':'foundation-8-2-price-every-step',
}
CHAPTERS={
 '1':('tests and dice','playing/core/'),'2':('time, space and actions','playing/time-space-actions/'),
 '3':('injuries and recovery','playing/health/'),'4':('resources and modifiers','playing/core/'),
 '5':('reactions and hazards','playing/health/conditions-and-hazards/'),'6':('equipment and requisition','technology/equipment/'),
 '7':('vessels and scale','technology/vessels/'),'8':('attributes and advancement costs','character/creation/attributes/'),
 '9':('skills and specialties','character/creation/skills/'),'10':('assets and complications','character/creation/traits/'),
 '11':('stunts','playing/core/plot-points-and-stunts/'),'12':('character creation and species','character/creation/'),
 '13':('advancement','character/creation/development/'),'14':('people, creatures and NPCs','gm/people/'),
 '15':('Division 12 and Special Collections','setting/'),'16':('technological interaction','technology/interactions/'),
 '17':('social encounters','playing/encounters/social-encounters/'),'18':('investigation and exploration','playing/encounters/investigation-and-exploration/'),
 '19':('starframe construction','technology/construction/'),
}
NUMBER=r'\d+(?:\.\d+[a-z]?)?'
REF=re.compile(r'(?:\bFoundations\s+)?§{1,2}\s*('+NUMBER+r'(?:\s*(?:,|and|[–—-])\s*'+NUMBER+r')*)')
EXPLICIT=re.compile(r'^(?:Foundations\s+)?§{1,2}\s*'+NUMBER+r'(?:\s*(?:,|and|[–—-])\s*'+NUMBER+r')*$')

def publication_references(root, export, route, base, link_text=True):
    """Replace visible numeric citations with descriptive, working destinations.
    Never change explicit targets, original IDs or the canonical source."""
    concordance={k:'rule.'+v for k,v in EARLY.items()}
    for rid in export.records:
        m=re.match(r'rule\.foundation-(\d+)-(\d+[a-z]?)-',rid)
        if m:concordance['.'.join(m.groups())]=rid
    def target(num):
        if num in CHAPTERS:
            label,path=CHAPTERS[num];return label,base+'rulebook/'+path,None
        rid=concordance.get(num)
        if rid:
            return export.records[rid]['metadata']['title'],route(rid),rid
        # The number is unresolved, so don't fabricate a rule-specific link.
        # Keep the reader oriented to its known broad topic.
        return target(num.split('.')[0])
    for a in root.xpath('.//a[@data-record-ref]'):
        if EXPLICIT.fullmatch(a.text_content().strip()):
            rid=export.resolve(a.get('data-record-ref')).split('#')[0]
            a.text=export.records[rid]['metadata']['title']
            for child in list(a):a.remove(child)
    def insert(parent,owner,attr):
        text=getattr(owner,attr)
        if not text or not REF.search(text):return
        pos=0; index=0 if attr=='text' else parent.index(owner)+1
        previous=None
        for m in REF.finditer(text):
            prefix=text[pos:m.start()]
            if previous is None:setattr(owner,attr,prefix)
            else:previous.tail=prefix
            nums=[]
            for part in re.split(r'\s*(?:,|and)\s*',m.group(1)):
                ends=re.split(r'\s*[–—-]\s*',part)
                if len(ends)==2:
                    first,last=ends
                    if first.isdigit() and last.isdigit() and int(last)-int(first)<=20:
                        nums.extend(str(i) for i in range(int(first),int(last)+1))
                    elif '.' in first and '.' in last and first.split('.')[0]==last.split('.')[0] and first.split('.')[1].isdigit() and last.split('.')[1].isdigit():
                        chapter=first.split('.')[0]
                        nums.extend(chapter+'.'+str(i) for i in range(int(first.split('.')[1]),int(last.split('.')[1])+1))
                    else:nums.extend(ends)
                else:nums.extend(ends)
            for i,num in enumerate(nums):
                label,href,rid=target(num)
                link=html.Element('a',href=href) if link_text else html.Element('span')
                if rid and link_text:link.set('data-record-ref',rid)
                link.text=label
                if previous is not None and i:previous.tail=' and ' if i==len(nums)-1 else ', '
                parent.insert(index,link);index+=1;previous=link
            pos=m.end()
        if previous is not None:previous.tail=text[pos:]
    # Snapshot children before insertion; no double-processing of generated links.
    for node in list(root.iter()):
        if node.tag in ('a','svg','code','pre') or any(p.tag in ('a','svg','code','pre') for p in node.iterancestors()):continue
        insert(node,node,'text')
        for child in list(node):
            insert(node,child,'tail')
    return root

def reading_body(root):
    """Chapter typography, not independent record cards. All IDs remain intact."""
    for h in list(root.xpath('.//h2|.//h3|.//h4|.//h5')):
        title=h.text_content().strip()
        # Provenance headings only have links; keep every destination accessible.
        if title in ('Related reference','Source examples and context'):
            h.set('class','st-chapter-related-heading')
            h.tag='h4'
            h.text='Related reading' if title=='Related reference' else 'Examples and guidance'
            for child in list(h):h.remove(child)
            nxt=h.getnext()
            if nxt is not None and nxt.tag=='ul':
                nxt.set('class','st-chapter-related')
                for a in nxt.xpath('.//a'):
                    if a.text and 'source examples and context' in a.text:
                        a.text=a.text.replace('source examples and context','examples and guidance')
            continue
        # A chapter has one decorative title; subordinate teaching headings are
        # typographic, not miniature copies of its major shoulder.
        h.tag='h'+str(min(6,int(h.tag[1])+1))
        if 'st-subhead' in h.get('class',''):
            h.set('class','st-reading-subhead')
            for child in list(h):
                if child.tag=='svg' or 'st-subhead-number' in child.get('class',''):h.remove(child)
        if title in ('Procedure','Applying minimums'):
            # A generic introductory label adds no information. Retain its
            # original anchor for old deep links and display the procedure.
            if h.get('id'):
                marker=html.Element('span',id=h.get('id'));marker.set('class','st-preserved-anchor');marker.tail=h.tail
                h.getparent().replace(h,marker)
            else:h.getparent().remove(h)
    return root

def finish_publication(output, export, route, base):
    """Normalize citations in summaries and catalog controls added after body rendering."""
    import json
    from html import escape
    from copy import deepcopy
    def clean_fragment(fragment):
        if '§' not in fragment:return fragment
        root=publication_references(html.fragment_fromstring(fragment,create_parent='div'),export,route,base,link_text=False)
        return escape(root.text or '')+''.join(html.tostring(n,encoding='unicode') for n in root)
    def clean_plain(value):
        if not isinstance(value,str) or '§' not in value:return value
        n=html.Element('div');n.text=value
        return publication_references(n,export,route,base,link_text=False).text_content()
    count=0
    for file in output.rglob('index.html'):
        text=file.read_text()
        if not text.startswith('---\n'):continue
        _,front,body=text.split('---\n',2)
        fixed=clean_fragment(body)
        if file.is_relative_to(output/'rulebook'):
            root=html.fragment_fromstring(fixed,create_parent='div')
            if file.relative_to(output).as_posix()=='rulebook/character/creation/finishing/index.html' and not root.xpath('.//details[@class="st-creation-review"]'):
                topic=root.xpath('.//*[@id="rule.foundation-8-1-build-a-hero"]')[0]
                owner=topic.getparent();original=owner.xpath('./div[@class="st-record-body"]')[0]
                procedure=original.xpath('./ol')[0];steps=procedure.xpath('./li')
                assert len(steps)==8 and 'Favored Stunts' in steps[-1].text_content()
                assert 'Calculate passive Defense' in original.xpath('./p')[-2].text_content()
                final=html.Element('div',{'class':'st-final-checks'})
                checklist=html.Element('ul')
                for item in steps[-2:]:checklist.append(deepcopy(item))
                final.append(checklist)
                final.append(deepcopy(original.xpath('./p')[-2]))
                approval=html.Element('p');approval.text='The GM approves the completed character.';final.append(approval)
                for n in final.xpath('.//*[@id]'):n.attrib.pop('id')
                disclosure=html.Element('details',{'class':'st-creation-review'})
                summary=html.Element('summary');summary.text='Review the full character creation procedure';disclosure.append(summary)
                owner.remove(original);disclosure.append(original);owner.append(final);owner.append(disclosure)
                topic.text='Final checks'
                front=front.replace('>Build a character</a>','>Final checks</a>')
            if not root.xpath('.//details[@class="st-inline-contents"]'):
                topics=root.xpath('.//h2[contains(@class,"st-reading-topic") and @id]|./h2[contains(@class,"st-subhead") and @id]')
                if len(topics)>2:
                    details=html.Element('details',{'class':'st-inline-contents'})
                    summary=html.Element('summary');summary.text='On this page';details.append(summary)
                    nav=html.Element('nav',{'aria-label':'On this page'})
                    for topic in topics:
                        link=html.Element('a',href='#'+topic.get('id'));link.text=topic.text_content().replace('↗','').strip();nav.append(link)
                    details.append(nav)
                    headers=root.xpath('./header[@class="st-major"]')
                    if headers:headers[0].append(details)
            fixed=escape(root.text or '')+''.join(html.tostring(n,encoding='unicode') for n in root)
        if fixed!=body:file.write_text('---\n'+front+'---\n'+fixed);count+=1
    path=output/'assets/search.json';data=json.loads(path.read_text())
    for record in list(data['records'].values())+data['glossary']:
        for key in ('summary','explore_summary'):
            if key in record:record[key]=clean_plain(record[key])
        for key in ('mini','explore_html'):
            if key in record:record[key]=clean_fragment(record[key])
    path.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    print(f'Normalized residual citations in {count} rendered pages and search summaries.')
