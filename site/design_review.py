"""Capture six representative rendered surfaces at desktop, tablet and mobile."""
import argparse, functools, http.server, os, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROUTES={
    'home':'','explore':'universe/','rules':'rulebook/playing/core/tests-and-dice/',
    'creation':'rulebook/character/creation/','vulcan':'records/species.vulcan/',
    'catalog':'field-guide/species/',
}
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as root:
    (Path(root)/'division-12').symlink_to(a.site.resolve(),target_is_directory=True)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=root))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}/division-12/'
    with sync_playwright() as pw:
        browser=pw.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if 'CHROMIUM_PATH' in os.environ else {}))
        for width in (390,768,1440):
            page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
            errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            for name,route in ROUTES.items():
                response=page.goto(base+route,wait_until='networkidle')
                assert response.status==200,(name,response.status)
                assert page.locator('h1').count()==1,name
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(name,width)
                assert page.locator('main').is_visible()
                page.evaluate('Promise.all([...document.images].filter(i=>i.loading!=="lazy").map(i=>i.decode().catch(()=>{})))')
                assert not page.locator('.st-side-nav').count() or page.locator('.st-side-nav a').count()
                page.screenshot(path=a.output/f'{name}-{width}.png')
                if name=='home':
                    for choice in ('explore','play'):
                        box=page.locator(f'[data-reader-choice="{choice}"]').bounding_box(); assert box and box["y"]+box["height"]<=900,(choice,width,box)
                if name=='vulcan':
                    row=page.locator('.st-trait-entry').first
                    row.locator('summary').click()
                    assert row.locator('.st-trait-detail').is_visible()
                    row.screenshot(path=a.output/f'vulcan-disclosure-{width}.png')
            assert not errors,errors
            print(f'{width}px: six pages, no horizontal overflow, visible route choices and disclosure')
            page.close()
        browser.close()
    server.shutdown()
