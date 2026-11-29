import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع ومقدمي الخدمات","problem":"ما يعرفون ايش ينشرون","result":"محتوى منتظم يجيب عملاء","offer":"","keyword":"","context":"","auto":{}}
state={"onboarded":True,"view":"home" if which=='r1' else "video","profile":prof}
TAP=open('/home/claude/work/tap.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(state)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    rec=Rec(pg,f'd11/fr_{which}'); rec.start(); pg.wait_for_timeout(800)
    if which=='r1':
        inp=pg.locator('main input').first; inp.click(); pg.wait_for_timeout(300)
        inp.type('بيع العطور',delay=90); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
        pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim().startsWith('افتتاحيات جاهزة')).pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1800)
        for _ in range(3): pg.mouse.move(200,400); pg.mouse.wheel(0,140); pg.wait_for_timeout(600)
        pg.wait_for_timeout(600)
        btn=pg.locator('main [data-act=startUse][data-val^="video"]').nth(4)
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(700); btn.click(); pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(6500)
    else:
        pg.click('[data-act=reelStyle][data-val=list]'); pg.wait_for_timeout(900)
        ta=pg.locator('main textarea').nth(0); ta.scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        ta.click(); ta.fill(''); ta.type(open(sys.argv[2]).read().strip(), delay=40); pg.wait_for_timeout(600)
        pg.click('[data-act=reelBg][data-val=color]'); pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('[data-act=dPal]').closest('details')&&(document.querySelector('[data-act=dPal]').closest('details').open=true)"); pg.wait_for_timeout(300)
        pg.locator('[data-act=dPal]').first.scroll_into_view_if_needed(); pg.wait_for_timeout(600)
        for i in [1,3,5,2]:
            pg.click(f'[data-act=dPal][data-val="{i}"]'); pg.wait_for_timeout(1100)
        for f in ['El Messiri','Tajawal','Cairo']:
            pg.click(f'[data-act=dFont][data-val="{f}"]'); pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(7500)
    pg.screenshot(path=f'd11/{which}_end.png')
    rec.stop(f'd11/raw_{which}.mp4'); ctx.close(); b.close()
