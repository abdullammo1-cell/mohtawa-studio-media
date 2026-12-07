import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"lib" if which=='r1' else "home","profile":prof}
LINES=['*3 أسباب* تبدأ اليوم','الفكرة جاهزة من المكتبة','الريل جاهز بدون مونتاج','وتنشر اليوم مش بكرة']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    def scroll(n,dy=160,w=450):
        for _ in range(n): pg.mouse.move(200,400); pg.mouse.wheel(0,dy); pg.wait_for_timeout(w)
    rec=Rec(pg,f'd19/fr_{which}'); rec.start(); pg.wait_for_timeout(900)
    if which=='r1':
        scroll(5); pg.mouse.wheel(0,-3000); pg.wait_for_timeout(700)
        pg.click('[data-act=ideaCat][data-val=بيع]'); pg.wait_for_timeout(900)
        pg.click('[data-act=ideaFmt][data-val=ريل]'); pg.wait_for_timeout(900)
        btn=pg.locator('main [data-act=ideaUse]').nth(6)
        btn.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1400)
        pg.screenshot(path=f'd19/{which}_a.png')
        btn.click(); pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        ta=pg.locator('main textarea').first
        ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'end'})"); pg.wait_for_timeout(1000)
        pg.screenshot(path=f'd19/{which}_b.png')
        ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(400)
        for k,l in enumerate(LINES):
            if k: pg.keyboard.press('Enter')
            pg.keyboard.type(l,delay=70); pg.wait_for_timeout(500)
        pg.screenshot(path=f'd19/{which}_c.png')
    else:
        inp=pg.locator('main input').first; inp.click(); pg.wait_for_timeout(300)
        inp.type('محل قهوة',delay=110); pg.wait_for_timeout(500); pg.keyboard.press('Enter'); pg.wait_for_timeout(1300)
        pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim().startsWith('افتتاحيات جاهزة')).pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1800)
        scroll(3,140,700)
        pg.screenshot(path=f'd19/{which}_a.png')
        print(pg.evaluate("[...document.querySelectorAll('main [data-act=startUse][data-val^=video]')].map((e,i)=>i+':'+e.closest('div').parentElement.innerText.slice(0,60))"))
        btn=pg.locator('main [data-act=startUse][data-val^="video"]').nth(int(sys.argv[2]) if len(sys.argv)>2 else 4)
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(800); btn.click(); pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        print('TEXT:',pg.evaluate("(document.querySelector('main textarea')||{}).value"))
    pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
    pg.screenshot(path=f'd19/{which}_d.png'); pg.wait_for_timeout(5000 if which=='r1' else 2500)
    pg.screenshot(path=f'd19/{which}_e.png'); pg.wait_for_timeout(800)
    rec.stop(f'd19/raw_{which}.mp4'); ctx.close(); b.close()
