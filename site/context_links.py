"""Add reader-facing links without changing any authoritative text or anchors."""
from collections import defaultdict
import re
from lxml import html

def linker(export,route):
    terms=defaultdict(set)
    glossary={}
    for entry in export.navigation['glossary']:
        if entry.get('kind')!='definition':continue
        for term in [entry['term'],*entry.get('aliases',[])]:
            if (' ' in term and len(term)>=7) or (term.isupper() and len(term)>=2):
                key=term.casefold()
                terms[key].add(entry['primary_target']);glossary[key]=entry['term']
    for r,e in export.records.items():
        if e['metadata']['type'] in ('rule','reference'):continue
        name=e['metadata']['title']
        # Single common words are already covered by definition links; avoid
        # implying mechanical intent on every ordinary use of a catalog name.
        if ' ' in name and len(name)>=7:terms[name.casefold()].add(r)
    targets={term:next(iter(ids)) for term,ids in terms.items() if len(ids)==1}
    pattern=re.compile(r'(?<!\w)(?:'+'|'.join(re.escape(t) for t in sorted(targets,key=len,reverse=True))+r')(?!\w)',re.I)
    def apply(root,rid):
        seen=set()
        def insert(parent,owner,attr):
            text=getattr(owner,attr)
            if not text:return
            parts=[];last=0
            for m in pattern.finditer(text):
                key=m.group().casefold()
                if key in seen or key not in targets:continue
                target=targets[key]
                if export.resolve(target).split('#')[0]==rid:continue
                seen.add(key);parts.append((text[last:m.start()],m.group(),target,key));last=m.end()
            if not parts:return
            setattr(owner,attr,parts[0][0])
            index=0 if attr=='text' else parent.index(owner)+1
            for i,(_,label,target,key) in enumerate(parts):
                a=html.Element('a',href=route(target))
                a.set('data-record-ref',target);a.set('class','st-context-ref')
                if key in glossary:a.set('data-glossary-term',glossary[key])
                a.text=label;a.tail=parts[i+1][0] if i+1<len(parts) else text[last:]
                parent.insert(index+i,a)
        for p in root.xpath('.//p|.//li'):
            # Only direct paragraph/list text and tails, not existing links or code.
            children=list(p)
            insert(p,p,'text')
            for child in children:insert(p,child,'tail')
        return root
    return apply
