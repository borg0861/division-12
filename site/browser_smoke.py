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
            assert page.locator('#st-rule-search-results details').first.get_attribute('data-record-id')=='asset.mind-meld'
            page.locator('#st-rule-search-results details').first.locator('summary').click()
            assert page.locator('#st-rule-search-results details').first.get_by_text('Full entry',exact=True).get_attribute('href').endswith('/records/asset.mind-meld/')
            page.locator('#st-rule-search').fill('Mind Mled')
            assert page.locator('#st-rule-search-results details').first.get_attribute('data-record-id')=='asset.mind-meld'
            home=url.split('records/')[0]
            page.goto(home,wait_until='networkidle')
            assert page.locator('#st-home-expanded').is_visible()
            page.reload(wait_until='networkidle');assert not page.locator('#st-home-expanded').is_visible()
            page.locator('[data-home-toggle]').click();page.reload(wait_until='networkidle');assert page.locator('#st-home-expanded').is_visible()
            page.goto(home+'rulebook/character/creation/',wait_until='networkidle')
            assert page.locator('[data-creation-step]').count()==9
            page.locator('[data-creation-step]').first.check();page.reload(wait_until='networkidle');assert page.locator('[data-creation-step]').first.is_checked()
            page.goto(home+'field-guide/species/',wait_until='networkidle')
            page.locator('[data-catalog-query]').fill('Vulcan')
            assert page.locator('[data-catalog-entry]:visible').count()>=1
            entry=page.locator('[data-record-id="species.vulcan"]')
            entry.locator('summary').click();assert entry.get_by_text('Full entry',exact=True).is_visible()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            page.goto(home+'records/rule.action-resolution/',wait_until='networkidle')
            link=page.locator('main a[data-record-ref]').first
            link.focus();assert page.locator('.st-preview').is_visible()
            page.keyboard.press('Escape');assert not page.locator('.st-preview').is_visible()
            # Explore is a curated path; an intentional rules link does not reset preference.
            page.goto(home,wait_until='networkidle')
            page.locator('[data-reader-choice="explore"]').click()
            page.wait_for_load_state('networkidle')
            assert page.url.endswith('/universe/')
            assert page.locator('html').get_attribute('data-reading-mode')=='explore'
            page.locator('[data-st-menu]').click()
            assert not page.locator('#st-menu .st-menu-branch[data-reader-view="play"]').is_visible()
            assert not page.locator('[data-reader-toggle]').is_checked()
            page.goto(home+'field-guide/',wait_until='networkidle')
            assert page.locator('.st-portal a:visible').count()==9
            page.goto(home+'field-guide/civilizations/',wait_until='networkidle')
            page.locator('[data-catalog-query]').fill('Ni\'Var')
            assert page.locator('[data-record-id="civilization.nivar"]').is_visible()
            page.locator('[data-record-id="civilization.nivar"] summary').click()
            assert page.locator('[data-record-id="civilization.nivar"]').get_by_text('Full entry',exact=True).is_visible()
            page.goto(home+'records/civilization.vulcan/',wait_until='networkidle')
            assert page.get_by_role('link',name='Vulcan artifact program',exact=True).is_visible()
            page.locator('[data-st-search-toggle]').click()
            page.locator('#st-rule-search').fill('Commission for Exceptional Claims')
            assert page.locator('#st-rule-search-results [data-record-id="organization.commission-for-exceptional-claims"]').count()>0
            page.goto(url,wait_until='networkidle')
            assert not page.locator('.st-trait-entry').first.is_visible()
            assert page.locator('main .st-content > [data-reader-view="explore"]').get_by_text('A body adapted to Vulcan',exact=True).is_visible()
            assert page.locator('main [data-reader-view="explore"] a[data-glossary-term="Mind Meld"]').count()>0
            page.locator('[data-st-search-toggle]').click()
            page.locator('#st-rule-search').fill('Mind Meld')
            assert not page.locator('#st-rule-search-results [data-record-id="asset.mind-meld"]').count()
            assert page.locator('#st-rule-search-results').get_by_text('Mind Meld',exact=True).count()>0
            page.goto(home+'records/rule.action-resolution/',wait_until='networkidle')
            assert page.locator('main[data-full-content]').is_visible()
            assert page.locator('html').get_attribute('data-reading-mode')=='explore'
            page.goto(url,wait_until='networkidle')
            page.locator('[data-st-menu]').click()
            page.locator('[data-reader-toggle]').check()
            assert page.locator('.st-trait-entry').first.is_visible()
            page.reload(wait_until='networkidle')
            assert page.locator('html').get_attribute('data-reading-mode')=='play'
            assert not errors,errors
            print(f'{width}px: native disclosure, keyboard, menu, glossary, search and Explore/Play persistence passed')
            page.close()
        touch=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
        touch.goto(url.split('records/')[0]+'records/rule.action-resolution/',wait_until='networkidle')
        touch.locator('main a[data-record-ref]').first.tap()
        assert touch.locator('.st-preview').is_visible()
        touch.locator('.st-preview [data-preview-close]').tap()
        assert not touch.locator('.st-preview').is_visible()
        print('Touch reference preview and close passed')
        touch.close()
        b.close()
    server.shutdown()
