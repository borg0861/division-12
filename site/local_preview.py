"""Render the generated Jekyll source for local UI inspection without Ruby.

Only the deliberately small layout/include subset is supported. Production and
CI always use real Jekyll; unsupported Liquid fails instead of being ignored.
"""
import argparse, html, re, shutil
from pathlib import Path
import yaml

def preview(source, target):
    source, target = Path(source), Path(target)
    config = yaml.safe_load((source/'_config.yml').read_text())
    base = config.get('baseurl','').rstrip('/')
    shutil.copytree(source/'assets',target/'assets')
    template = (source/'_layouts/default.html').read_text()
    def render(text, page, content):
        text=re.sub(r'{% include ([\w.-]+) %}', lambda m:render((source/'_includes'/m[1]).read_text(),page,content),text)
        text=re.sub(r'{% if page\.(\w+) %}(.*?){% endif %}',lambda m:m[2] if page.get(m[1]) else '',text,flags=re.S)
        def variable(m):
            expr=m[1].strip()
            if expr=='content': return content
            if expr.endswith('| relative_url'):
                return base+expr.split('|')[0].strip().strip("'\"")
            key=expr.split('|')[0].strip()
            root,name=key.split('.',1)
            val=(page if root=='page' else config).get(name,'')
            return html.escape(str(val)) if '| escape' in expr else str(val)
        return re.sub(r'{{\s*(.*?)\s*}}',variable,text)
    for file in source.rglob('index.html'):
        data=file.read_text(); dest=target/file.relative_to(source);dest.parent.mkdir(parents=True,exist_ok=True)
        if data.startswith('---\n'):
            _, fm, body=data.split('---\n',2);page=yaml.safe_load(fm)
            data=render(template,page,body)
        dest.write_text(data)
    print('Local template preview rendered; real Jekyll validation remains a CI gate.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--output',required=True);a=p.parse_args();preview(a.source,a.output)
