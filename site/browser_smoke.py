"""Run against a generated site using a local HTTP server and real Chromium."""
import argparse, functools, http.server, os, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,required=True);a=p.parse_args()
with tempfile.TemporaryDirectory() as root:
    (Path(root)/'division-12').symlink_to(a.site.resolve(),target_is_directory=True)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=root))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/division-12/records/species.vulcan/'
    with sync_playwright() as pw:
        b=pw.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if 'CHROMIUM_PATH' in os.environ else {}))
        for width in (390,1440):
            page=b.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
            errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(url,wait_until='networkidle')
            entries=page.locator('.st-trait-entry')
            assert entries.count()==12
            for entry in entries.all():
                summary=entry.locator('summary');detail=entry.locator('.st-trait-detail')
                summary.focus();page.keyboard.press('Enter');assert detail.is_visible()
                assert detail.evaluate('e=>Math.abs(e.getBoundingClientRect().width-e.parentElement.getBoundingClientRect().width)<1')
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
                page.keyboard.press('Space');assert not detail.is_visible()
            page.locator('[data-st-menu]').click();assert page.locator('#st-menu').is_visible()
            page.locator('#st-menu [data-st-glossary]').click();assert page.locator('#st-overlay').is_visible()
            page.locator('#st-glossary-search').fill('Plot points');assert page.locator('#st-results a').count()>0
            page.keyboard.press('Escape')
            page.locator('[data-st-search-toggle]').click();page.locator('#st-rule-search').fill('Mind Meld')
            assert page.locator('#st-rule-search-results a').first.get_attribute('href').endswith('/records/asset.mind-meld/')
            assert not errors,errors
            print(f'{width}px: native disclosure, width, keyboard, menu, glossary and canonical search passed')
            page.close()
        b.close()
    server.shutdown()
