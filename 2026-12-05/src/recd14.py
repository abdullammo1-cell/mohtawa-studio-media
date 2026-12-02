import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    S=json.loads(open(f'd14/state_{which}.json').read())
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    rec=Rec(pg,f'd14/fr_{which}'); rec.start(); pg.wait_for_timeout(1200)
    if which=='r1':
        pg.evaluate("window.scrollTo({top:180,behavior:'smooth'})"); pg.wait_for_timeout(1200)
        pg.locator('[data-act=selSlide]').nth(2).click(); pg.wait_for_timeout(1300)
        pg.evaluate("window.scrollTo({top:[...document.querySelectorAll('main h2')].find(e=>e.innerText.startsWith('3.')).getBoundingClientRect().top+scrollY-260,behavior:'smooth'})"); pg.wait_for_timeout(1300)
        ta=pg.locator('[data-bind="car.slides.2.body"]')
        ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(300)
        pg.keyboard.type('يفهم ايش يحصل في 5 ثواني', delay=90); pg.wait_for_timeout(900)
        pg.screenshot(path='d14/r1_a.png')
        pg.evaluate("document.activeElement.blur()")
        pg.evaluate("document.querySelector('[data-act=elSel][data-val=title]').scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
        pg.click('[data-act=elSel][data-val=title]'); pg.wait_for_timeout(900)
        sl=pg.locator('#el-panel input[type=range]').first
        sl.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(800)
        for v in [1.1,1.2,1.3,1.4,1.5]:
            sl.evaluate(f"e=>{{e.value={v};e.dispatchEvent(new Event('input',{{bubbles:true}}));e.dispatchEvent(new Event('change',{{bubbles:true}}))}}"); pg.wait_for_timeout(220)
        pg.wait_for_timeout(700)
        c=pg.locator('#el-panel [data-act=elAlign][data-val=center]')
        if c.count(): c.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(700); c.click(); pg.wait_for_timeout(1000)
        pg.screenshot(path='d14/r1_b.png')
        a=pg.locator('#el-panel [data-act=elAll]')
        a.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(700); a.click(); pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('[data-act=elSel][data-val=title]').click()"); pg.wait_for_timeout(300)
        pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(1000)
        pg.screenshot(path='d14/r1_big.png')
        for i in [0,1,3,4]:
            pg.evaluate(f"document.querySelectorAll('[data-act=selSlide]')[{i}].click()"); pg.wait_for_timeout(1100)
        pg.screenshot(path='d14/r1_c.png')
    else:
        def sc(y): pg.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); pg.wait_for_timeout(1100)
        sc(350); sc(800); sc(0)
        pg.click('[data-act=projKind][data-val=video]'); pg.wait_for_timeout(1300)
        pg.click('[data-act=projKind][data-val=car]'); pg.wait_for_timeout(1300)
        pg.screenshot(path='d14/r4_a.png')
        n=pg.locator('[data-act=dupProj]')
        idx=[i for i in range(n.count()) if 'تسحب' in n.nth(i).evaluate("e=>e.closest('.pinfo').innerText")][0]
        n.nth(idx).evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
        n.nth(idx).click(); pg.wait_for_timeout(1300)
        sc(0); pg.wait_for_timeout(600)
        pg.screenshot(path='d14/r4_b.png')
        pg.locator('[data-act=openProj]').first.click(); pg.wait_for_timeout(1500)
        pg.screenshot(path='d14/r4_c.png')
        t=pg.locator('[data-act=carTpl][data-val=light]')
        t.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'nearest',inline:'center'})"); pg.wait_for_timeout(800)
        t.click(); pg.wait_for_timeout(1500)
        sc(0)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(1200)
        for i in [1,2]:
            pg.evaluate(f"document.querySelectorAll('[data-act=selSlide]')[{i}].click()"); pg.wait_for_timeout(1000)
        pg.screenshot(path='d14/r4_d.png')
    pg.wait_for_timeout(800)
    rec.stop(f'd14/raw_{which}.mp4'); ctx.close(); b.close()
