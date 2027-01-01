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
        # A constrained-height, deeply opened mobile menu must remain a single
        # scrollable column. Checking closed pages alone missed the wrap bug.
        for width in (320,390,768):
            page=browser.new_page(viewport={'width':width,'height':700},reduced_motion='reduce')
            page.goto(base+ROUTES['rules'],wait_until='networkidle')
            page.locator('[data-st-menu]').click()
            menu=page.locator('#st-menu')
            assert menu.is_visible()
            for title in ('Rulebook','Playing the Game','Core Mechanics'):
                summary=menu.locator('summary').filter(has_text=title).first
                if summary.evaluate('e=>!e.parentElement.open'):
                    summary.click()
            menu.locator('summary').filter(has_text='Field Guide').first.click()
            assert menu.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
            assert menu.evaluate('e=>e.scrollHeight>e.clientHeight'),width
            assert menu.evaluate("""e=>[...e.querySelectorAll('summary,a')].filter(n=>n.checkVisibility()&&n.getClientRects().length).every(n=>{const a=n.getBoundingClientRect(),b=e.getBoundingClientRect();return a.left>=b.left-1&&a.right<=b.right+1})"""),width
            menu.evaluate('e=>e.scrollTop=0')
            page.screenshot(path=a.output/f'menu-open-{width}.png')
            menu.evaluate('e=>e.scrollTop=e.scrollHeight')
            assert menu.evaluate('e=>Math.abs(e.scrollHeight-e.clientHeight-e.scrollTop)<=2'),width
            page.screenshot(path=a.output/f'menu-bottom-{width}.png')
            page.locator('[data-st-menu]').click()
            assert not menu.is_visible()
            page.close()
            print(f'{width}px: expanded menu fits viewport and scrolls vertically to the end')
        browser.close()
    server.shutdown()
