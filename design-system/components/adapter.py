"""Canonical export adapter. Requires Pandoc + lxml. No parsing of historical source snapshots."""
from pathlib import Path
from urllib.parse import quote
from lxml import html
import json,re,subprocess
from components import MANIFEST,EXPRESSION,notation,subheading,heading_shoulder,major_heading,profile_facts,esc

class Export:
    def __init__(self,directory):
        self.root=Path(directory).resolve()
        self.data=json.loads((self.root/'ruleset.json').read_text())
        if self.data['schema_version']!=MANIFEST['source_contract']['export_schema_version']:raise ValueError('Unsupported export version')
        self.records=self.data['records']; self.navigation=self.data['navigation']
        self.aliases=self.navigation['aliases']
    def resolve(self,target):
        rid,sep,anchor=target.partition('#')
        seen=set()
        while rid in self.aliases:
            if rid in seen:raise ValueError('Alias cycle')
            seen.add(rid);rid=self.aliases[rid]
        if rid not in self.records:raise KeyError(rid)
        return rid+(sep+anchor if sep else '')
    def read(self,rid):
        rid=self.resolve(rid).split('#',1)[0];entry=self.records[rid]
        p=(self.root/entry['path']).resolve()
        if self.root not in p.parents:raise ValueError('Record path escapes export')
        return entry['metadata'],p.read_text()
    def route(self,target):
        """Illustrative route; inject the real site's route builder at integration."""
        rid,sep,anchor=self.resolve(target).partition('#')
        return '/records/'+quote(rid,safe='.')+('#'+quote(anchor,safe='-_.') if sep else '')

def search_records(export):
    """Self-contained review index, using canonical titles, summaries and body text."""
    result={}
    for rid in export.records:
        meta,body=export.read(rid)
        body=re.sub(r'\A---\n[\s\S]*?\n---\n','',body,count=1)
        body=re.sub(r'<!--\s*owned:[\s\S]*?-->','',body)
        result[rid]={'title':meta['title'],'summary':meta.get('summary',''),'search_text':body}
    return result

def render_body(markdown,metadata,route,anchor_policy=lambda a:a,heading_numbers=None,heading_offset=0,related=None):
    """Preserve compiled body, use one renderer for headings, tables, semantics and ref links.
    Preview removes only the first literal record-title H1 if redundant with component header."""
    # Canonical export carries YAML front matter; presentation must never show it.
    source=re.sub(r'\A---\n[\s\S]*?\n---\n', '',markdown,count=1)
    source=re.sub(r'<!--\s*owned:[\s\S]*?-->', '',source)
    if re.search(r'\{\{(?:block|field|view|context|record):',source):raise ValueError('Unexpanded record token')
    # Some canonical tables directly abut narrative lines; provide parser boundaries
    # without editing a source file or losing a paragraph. Keep fenced code untouched.
    normalized=[]; in_code=False; prev_table=False
    for line in source.splitlines():
        if line.lstrip().startswith(('```','~~~')): in_code=not in_code
        is_table=not in_code and line.startswith('|')
        if normalized and (is_table!=prev_table) and normalized[-1].strip() and line.strip():normalized.append('')
        normalized.append(line);prev_table=is_table
    source='\n'.join(normalized)+'\n'
    # Pandoc parses Markdown (tables, explicit anchors, fenced divs, lists, inline formatting).
    # Ignore raw HTML from source records; currently canonical raw comments are ownership metadata.
    rendered=subprocess.run(['pandoc','-f','markdown+fenced_divs+header_attributes-raw_html-blank_before_header-smart','-t','html5','--wrap=none'],input=source,text=True,capture_output=True,check=True).stdout
    root=html.fragment_fromstring(rendered,create_parent='div')
    root.set('class','st-record-body')
    children=list(root)
    if children and children[0].tag=='h1' and children[0].text_content().strip()==metadata['title']:
        title_id=children[0].get('id')
        # Preserve any old/generated title anchor as an empty anchor.
        if title_id:
            old=html.Element('span',id=anchor_policy(title_id));old.set('class','st-preserved-anchor');root.insert(0,old)
        root.remove(children[0])
    for elem in list(root.iter()):
        if elem.get('id') and elem.get('class')!='st-preserved-anchor':elem.set('id',anchor_policy(elem.get('id')))
    for node in root.xpath('.//h1|.//h2|.//h3|.//h4|.//h5|.//h6'):
        original=int(node.tag[1]); target=min(6,max(2,original+heading_offset))
        node.tag=f'h{target}'
        # Original H1/H2 are primary subheads; deeper headings retain their hierarchy.
        if original<=2:
            node.set('class','st-subhead'); title=html.Element('span',{'class':'st-subhead-text'})
            title.text=node.text;node.text=None
            for child in list(node):node.remove(child);title.append(child)
            node.append(html.fragment_fromstring(heading_shoulder()))
            number=(heading_numbers or {}).get(node.get('id'))
            if number is not None:
                span=html.Element('span',{'class':'st-subhead-number'});span.text=str(number);node.append(span)
            node.append(title)
    for node in root.xpath('.//div[@class]'):
        classes=node.get('class').split()
        kinds=[c for c in classes if c in MANIFEST['semantic_blocks']]
        if len(kinds)>1:raise ValueError(f'Ambiguous callout {classes}')
        if not kinds: continue
        kind=kinds[0];node.tag='aside';node.set('class','st-callout');node.set('data-kind',kind);node.set('data-size','standard')
        label=html.Element('span',{'class':'st-callout-label'});label.text=MANIFEST['semantic_blocks'][kind]['label']
        if node.text:label.tail=node.text;node.text=None
        node.insert(0,label)
    # Any unrecognized fenced block must surface as a build diagnostic, not silently get a random style.
    for node in root.xpath('.//div[@class]'):
        if any(c not in ('st-record-body','st-table-wrap') for c in node.get('class').split()):raise ValueError(f'Unmapped semantic div {node.get("class")}')
    for table in list(root.xpath('.//table')):
        wrapper=html.Element('div',{'class':'st-table-wrap','role':'region','aria-label':'Reference table','tabindex':'0'})
        parent=table.getparent();index=parent.index(table);parent.remove(table);parent.insert(index,wrapper);wrapper.append(table)
        for th in table.xpath('./thead//th'):th.set('scope','col')
        for td in table.xpath('.//td|.//th'):
            # Replace only fully standalone notation, not prose or emphasized/linked fragments.
            if len(td)==0 and td.text and EXPRESSION.fullmatch(td.text):
                glyph=html.fragment_fromstring(notation(td.text));td.text=None;td.append(glyph)
    # A governing section may contain substantive rules. Strip only its label,
    # retain descendants and move demonstrably reference-only lead paragraphs.
    for node in list(root.xpath('.//h1|.//h2|.//h3|.//h4|.//h5|.//h6')):
        if node.text_content().strip().casefold()!='governing rules':continue
        following=node.getnext()
        if related is not None and following is not None and following.tag=='p':
            links=following.xpath('./a[starts-with(@href,"ref:")]')
            remainder=(following.text or '')+''.join((child.tail or '') for child in following)
            if links and len(links)==len(following) and re.fullmatch(r'(?:See|Apply the complete governing procedure in)(?:[\s,.;]|and)*',remainder,flags=re.I):
                for link in links:
                    target=link.get('href')[4:]
                    related.append((target,route(target),link.text_content()))
                following.getparent().remove(following)
        marker=html.Element('span',{'class':'st-preserved-anchor'})
        if node.get('id'):marker.set('id',node.get('id'))
        marker.tail=node.tail
        node.getparent().replace(node,marker)
    for link in root.xpath('.//a[@href]'):
        href=link.get('href')
        if href.startswith('ref:'):
            target=href[4:];link.set('href',route(target));link.set('data-record-ref',target)
        elif href.startswith('#'):link.set('href','#'+anchor_policy(href[1:]))
        elif not href.startswith(('https://','http://','mailto:')):
            # Retain text without enabling an unknown URL scheme or relative historical file link.
            link.tag='span';del link.attrib['href']
    return html.tostring(root,encoding='unicode',method='html')

def render_record(export,rid,route=None,preview=False,related=None):
    metadata,source=export.read(rid);rid=metadata['id'];family=MANIFEST['record_families'][metadata['type']]
    route=route or export.route
    # Stable canonical anchors are preserved on actual record pages; preview namespaces only.
    anchor=(lambda a:rid+'--'+a) if preview else (lambda a:a)
    return (major_heading(metadata['title'],family['label'],id=rid,level=2 if preview else 1)
            +profile_facts(metadata)+render_body(source,metadata,route,anchor,heading_offset=1 if preview else 0,related=related))
