"""Export a single canonical consumer bundle for future web, print and builders."""
from pathlib import Path
import argparse, json, yaml
from render_records import Renderer, ROOT

def export(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output == root or root in output.parents:
        raise ValueError('Output must be outside the canonical repository')
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError('Use a new or empty output directory')
    authority=yaml.safe_load((root/'reference/authority.yaml').read_text())
    if authority['governing_source'] != 'reference/content-index.json' or not authority['cutover_authorized']:
        raise ValueError('Canonical modular cutover is not authorized')
    r=Renderer(root)
    ownership=json.loads((root/authority['consumer_contract']['ownership_manifest']).read_text())['records']
    output.mkdir(parents=True,exist_ok=True)
    records={}
    for i,d in r.index.items():
        p=output/'records'/d['path'];p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(r.render(i))
        records[i]={'path':p.relative_to(output).as_posix(),'metadata':r.meta[i],'role':ownership[i]['role']}
        if r.meta[i]['type']=='species':
            associations=r.resolve_species_associations(i)
            if associations:records[i]['species_associations']=associations
    sections=yaml.safe_load((root/'reference/section-index.yaml').read_text())['sections']
    navigation={
        'entry_record':authority['consumer_contract']['entry_record'],
        'authority_record':authority['consumer_contract']['authority_record'],
        'chapters':{p.stem:yaml.safe_load(p.read_text()) for p in sorted((root/'chapters').glob('*.yaml'))},
        'sections':{num:{'title':d['title'],'records':d['records']} for num,d in sections.items()},
        'glossary':yaml.safe_load((root/'reference/glossary-index.yaml').read_text()),
        'aliases':json.loads((root/'reference/id-aliases.json').read_text()),
        'catalogs':authority['catalog_navigation'],
        'field_guide':yaml.safe_load((root/authority['consumer_contract']['field_guide']).read_text())
    }
    payload={'schema_version':1,'authority_model':authority['authority_model'],'precedence_policy':authority['precedence_policy'],'records':records,'navigation':navigation}
    (output/'ruleset.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    return len(records)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',required=True,type=Path)
    a=p.parse_args()
    print(f'Exported {export(ROOT,a.output)} canonical records and ruleset.json')
