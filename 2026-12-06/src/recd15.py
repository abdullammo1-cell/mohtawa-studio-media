import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
state={"onboarded":True,"view":"lib","libTab":"hooks","profile":{"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}}
if which=='r4': state['view']='cal'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("if(!localStorage.getItem('content_studio_v1'))localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(state)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1200)
    if which=='r1':
        pg.click('[data-act=nav][data-val=lib]'); pg.wait_for_timeout(600)
        pg.click('[data-act=libTab][data-val=hooks]'); pg.wait_for_timeout(800)
        pg.evaluate("document.querySelector('[data-bind=subject]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    rec=Rec(pg,f'd15/fr_{which}'); rec.start(); pg.wait_for_timeout(1000)
    def sc(y,w=1100): pg.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); pg.wait_for_timeout(w)
    def scroll(n,dy=170,w=330):
        for _ in range(n): pg.mouse.move(200,400); pg.mouse.wheel(0,dy); pg.wait_for_timeout(w)
    def item(n): return pg.locator('main .item').nth(n-1)
    if which=='r1':
        inp=pg.locator('[data-bind=subject]')
        inp.click(); pg.wait_for_timeout(300); pg.keyboard.type('البيع بالمحتوى',delay=110); pg.wait_for_timeout(1200)
        pg.screenshot(path='d15/r1_a.png')
        for n in [4,12]:
            it=item(n); it.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
            it.locator('[data-act=hookFav]').click(); pg.wait_for_timeout(800)
        scroll(10)
        it=item(91); it.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
        it.locator('[data-act=hookFav]').click(); pg.wait_for_timeout(800)
        pg.screenshot(path='d15/r1_b.png')
        f=pg.locator('[data-act=hookCat][data-val=محفوظاتي]')
        f.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
        f.click(); pg.wait_for_timeout(1300)
        pg.evaluate("document.querySelector('main .item').scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1200)
        pg.screenshot(path='d15/r1_c.png')
        pg.locator('main .item').first.locator('[data-act=hookUse][data-val=video]').click(); pg.wait_for_timeout(1800)
        sc(0); pg.wait_for_timeout(1500)
        pg.screenshot(path='d15/r1_d.png')
        pl=pg.locator('[data-act=playReel]').first
        if pl.count(): pl.click(); pg.wait_for_timeout(3500)
        print(pg.evaluate("document.querySelector('main').innerText.slice(0,500)"))
    else:
        g=pg.locator('[data-act=genCal]'); g.click(); pg.wait_for_timeout(1500)
        pg.screenshot(path='d15/r4_a.png')
        scroll(12); pg.wait_for_timeout(400)
        sc(0,1300)
        pg.locator('[data-act=doneIdea]').first.click(); pg.wait_for_timeout(1500)
        pg.screenshot(path='d15/r4_b.png')
        print(pg.evaluate("document.querySelector('main').innerText.slice(0,500)"))
        scroll(5); pg.wait_for_timeout(500)
    pg.wait_for_timeout(800)
    rec.stop(f'd15/raw_{which}.mp4'); ctx.close(); b.close()
