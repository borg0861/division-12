"""Check native disclosure structure, layout, and keyboard behavior in real Chromium."""
from pathlib import Path
import argparse,os
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('page',type=Path);p.add_argument('--count',type=int,required=True);a=p.parse_args()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    for width in (320,390,768,1440):
        page=b.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(a.page.resolve().as_uri())
        entries=page.locator('.st-trait-entry')
        assert entries.count()==a.count
        for entry in entries.all():
            summary=entry.locator(':scope > summary');detail=entry.locator(':scope > .st-trait-detail')
            assert summary.count()==detail.count()==1
            assert not detail.is_visible()
            assert summary.evaluate('e=>e.getBoundingClientRect().height>=44')
            summary.focus();page.keyboard.press('Enter')
            assert detail.is_visible()
            assert entry.evaluate('e=>{let d=e.querySelector(".st-trait-detail").getBoundingClientRect(), r=e.getBoundingClientRect();return Math.abs(d.width-r.width)<1 && Math.abs(d.left-r.left)<1 && d.top>=e.querySelector("summary").getBoundingClientRect().bottom-1}')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
            page.keyboard.press('Space');assert not detail.is_visible()
        first=entries.first;first.locator('summary').click();assert first.locator('.st-trait-detail').is_visible()
        if a.count>1:
            entries.nth(1).locator('summary').click();assert first.locator('.st-trait-detail').is_visible()
        assert not errors,errors
        print(f'{width}px: all {a.count} disclosures render full-width; keyboard, click, and viewport overflow pass')
        page.close()
    b.close()
