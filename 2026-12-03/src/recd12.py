import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"","problem":"","result":"","offer":"","keyword":"","context":"","auto":{}}
state={"onboarded":True,"view":"me","profile":prof}
TAP=open('/home/claude/work/tap.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    if which=='r4': ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(state)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    rec=Rec(pg,f'd12/fr_{which}'); rec.start(); pg.wait_for_timeout(1000)
    if which=='r1':
        ch=pg.locator('[data-act=pickNiche]').nth(7); ch.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
        ch.click(); pg.wait_for_timeout(1200)
        pg.locator('[data-act=welcomeDone]').scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        pg.click('[data-act=welcomeDone]'); pg.wait_for_timeout(2200)
        pg.screenshot(path='d12/r1_home.png')
        for _ in range(4): pg.mouse.move(200,400); pg.mouse.wheel(0,130); pg.wait_for_timeout(550)
        pg.wait_for_timeout(1200)
        pg.screenshot(path='d12/r1_ideas.png')
        btn=pg.locator('main [data-act=startUse][data-text*="تعليق كتبه"]').first
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(700); btn.click(); pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(7000)
    else:
        aud=pg.locator('[data-bind="profile.audience"]'); aud.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
        aud.click(); aud.type('أصحاب المشاريع',delay=80); pg.wait_for_timeout(400)
        res=pg.locator('[data-bind="profile.result"]'); res.click(); res.type('محتوى يجيب عملاء',delay=80); pg.wait_for_timeout(600)
        pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim()==='البايو').pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1800)
        pg.get_by_text('البايو',exact=True).first.click(); pg.wait_for_timeout(1000)
        pg.evaluate("window.scrollBy({top:-70,behavior:'smooth'})"); pg.wait_for_timeout(1200)
        for _ in range(3): pg.mouse.move(200,400); pg.mouse.wheel(0,120); pg.wait_for_timeout(700)
        pg.wait_for_timeout(800)
        pg.screenshot(path='d12/r4_bios.png')
        cp=pg.locator('main [data-act=copy]').nth(1)
        cp.scroll_into_view_if_needed(); pg.wait_for_timeout(600); cp.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path=f'd12/{which}_end.png')
    rec.stop(f'd12/raw_{which}.mp4'); ctx.close(); b.close()
