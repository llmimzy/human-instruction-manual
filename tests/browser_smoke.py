"""Optional browser smoke test. Install Python Playwright and Chromium separately.
The embedded harness exercises the exact static files without an external network.
Storage and API responses are simulated. This is not a hosted integration test.
"""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1] / 'public'
html = (root / 'index.html').read_text().replace('<link rel="stylesheet" href="style.css">', '<style>' + (root / 'style.css').read_text() + '</style>')
for name in ('data','core','app'):
    html = html.replace(f'<script defer src="{name}.js"></script>', '')
shim = '''<script>const storage = new Map(); Object.defineProperty(window,'localStorage',{value:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)}}); window.print=()=>window.printRequested=true; </script>'''
html = html.replace('</body>', shim + ''.join('<script>'+(root/(name+'.js')).read_text()+'</script>' for name in ('data','core','app'))+'</body>')

def verify_wheel(page):
    # Every corner of every visible label must stay within its sector, inside the rim and outside the hub.
    return page.evaluate('''() => {const svg=document.querySelector('.wheel-wrap svg'), inv=svg.getScreenCTM().inverse(), rotor=document.querySelector('.wheel-rotor');const angle=Math.atan2(rotor.getScreenCTM().b,rotor.getScreenCTM().a)*180/Math.PI;const failures=[];for(const node of svg.querySelectorAll('.wheel-label')){const b=node.getBBox(),m=node.getScreenCTM(), i=Number(node.parentElement.dataset.index);const target=i*36-90+angle;for(const [x,y] of [[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]]){const p=new DOMPoint(x,y).matrixTransform(m).matrixTransform(inv);const r=Math.hypot(p.x-200,p.y-200);const a=Math.atan2(p.y-200,p.x-200)*180/Math.PI;const delta=Math.abs((((a-target+180)%360)+360)%360-180);if(r<56||r>168||delta>17)failures.push({text:node.textContent,r,delta});}}return failures;}''')

with sync_playwright() as p:
    executable=os.environ.get('CHROMIUM_PATH')
    browser=p.chromium.launch(**({'executable_path':executable} if executable else {}),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1100},reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.set_content(html)
    assert page.locator('h1').inner_text().endswith('MANUAL.')
    for width in [320,390,768,1024,1440]:
        page.set_viewport_size({'width':width,'height':1000})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow at {width}'
        assert not verify_wheel(page),verify_wheel(page)
    for cat in ['brain','decisions','biology','social','love','home','money','food','tech','existential']:
        page.select_option('#wheel-category',cat)
        page.click('#spin')
        page.locator('#spin-result').wait_for(state='visible')
        assert not verify_wheel(page),verify_wheel(page)
        mid=page.locator('#spin-result a').get_attribute('href').split('/')[-1]
        assert page.evaluate('(id)=>HIM_DATA.manuals.find(m=>m.id===id).category',mid)==cat
    assert page.locator('#spin').evaluate("x=>getComputedStyle(x).borderRadius")=='0px'
    page.fill('#question','Does soap need to be washed?');page.locator('#question-form button[type=submit]').click();page.locator('.book').wait_for()
    assert 'soap' in page.locator('h1').inner_text().lower()
    page.click('[data-quiz="2"]');assert 'Correct.' in page.locator('.quiz-feedback').inner_text()
    page.click('#save');assert 'Saved' in page.locator('#save').inner_text()
    page.click('#pdf');assert page.evaluate('window.printRequested')
    page.emulate_media(media='print');assert page.locator('.print-answer').is_visible();page.emulate_media(media='screen')
    page.click('nav a[data-nav=library]');page.locator('#shelf').wait_for()
    assert page.locator('.volume').count()==20
    page.check('#saved-only');assert page.locator('.volume').count()==1
    page.uncheck('#saved-only');page.fill('#library-search','cloud');assert page.locator('.volume').count()==1
    page.fill('#library-search','zzzzzz');assert page.locator('.volume').count()==0
    page.click('nav a[data-nav=home]');page.fill('#question','a completely unknown example question');page.locator('#question-form button[type=submit]').click();page.locator('#generate').wait_for()
    assert 'No exact manual' in page.locator('#question-result').inner_text()
    page.click('#generate');assert 'Enter the access code' in page.locator('#generate-status').inner_text()
    page.evaluate('''() => {window.fetch=async()=>({ok:true,json:async()=>({manual:{...HIM_DATA.manuals[0],title:'A simulated custom question?',researchTerms:['memory research']}})})}''')
    page.fill('#access-code','private-test-code');page.click('#generate');page.locator('.draft-note').wait_for();assert 'simulated custom question' in page.locator('h1').inner_text().lower()
    assert 'research leads (unverified)' in page.locator('.page.right').inner_text().lower()
    page.click('nav a[data-nav=library]');page.locator('#shelf').wait_for();assert page.locator('.volume').count()==21
    page.click('nav a[data-nav=about]');page.once('dialog',lambda d:d.accept());page.click('#clear-storage');assert page.evaluate('localStorage.getItem("him-library-v1")') is None
    for width in [320,390,768,1024,1440]:
        page.set_viewport_size({'width':width,'height':1000});page.evaluate("location.hash='manual/soap'");page.locator('.book').wait_for();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'reader overflow at {width}'
    assert not errors,errors
    print('PASS: 5 viewport widths, 10 category stops and wheel bounds, square controls, exact question routing, quiz, save/filter, print, mock generation, draft label and storage deletion; no browser errors.')
    output=os.environ.get('PREVIEW_DIR')
    if output:
        dest=Path(output);dest.mkdir(exist_ok=True,parents=True)
        page.set_viewport_size({'width':1440,'height':1100});page.evaluate("location.hash='home'");page.locator('#spin').wait_for();page.screenshot(path=str(dest/'him-home.png'),full_page=True)
        page.evaluate("location.hash='manual/soap'");page.locator('.book').wait_for();page.screenshot(path=str(dest/'him-reader.png'),full_page=True)
        page.set_viewport_size({'width':390,'height':844});page.evaluate("location.hash='home'");page.locator('#spin').wait_for();page.screenshot(path=str(dest/'him-mobile.png'),full_page=True)
    browser.close()
