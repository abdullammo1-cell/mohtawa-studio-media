import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
if which=='r1':
    S=json.loads(open('d17/state_r1.json').read()); S['view']='car'; S['profile']=prof; S['car']['cur']=0
else:
    S={"onboarded":True,"view":"video","profile":prof}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    def center(sel,w=1000,block='center'): pg.locator(sel).first.evaluate(f"e=>e.scrollIntoView({{behavior:'smooth',block:'{block}'}})"); pg.wait_for_timeout(w)
    rec=Rec(pg,f'd17/fr_{which}'); rec.start(); pg.wait_for_timeout(900)
    if which=='r1':
        pg.locator("[data-act=selSlide][data-val='3']").click(); pg.wait_for_timeout(1100)
        pg.screenshot(path='d17/r1_a.png')
        center('[data-act=slideAdd]',1300)
        pg.locator('[data-act=slideMove][data-val="-1"]').click(); pg.wait_for_timeout(900)
        pg.locator('[data-act=slideMove][data-val="-1"]').click(); pg.wait_for_timeout(1000)
        pg.screenshot(path='d17/r1_b.png')
        pg.locator('[data-act=slideDup]').click(); pg.wait_for_timeout(1200)
        pg.screenshot(path='d17/r1_c.png')
        pg.locator('[data-act=slideDel]').click(); pg.wait_for_timeout(1200)
        center('[data-act=slideAdd]',600)
        pg.locator('[data-act=slideAdd]').click(); pg.wait_for_timeout(1000)
        ta=pg.locator('[data-act=slideAdd]').locator('xpath=ancestor::div[contains(@class,"card")][1]').locator('textarea, input[type=text]').first
        ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
        ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.type('مثال من شغلي',delay=80); pg.wait_for_timeout(1200)
        pg.screenshot(path='d17/r1_d.png')
        pg.locator('.undo').first.click(); pg.wait_for_timeout(900)
        pg.locator('.undo').first.click(); pg.wait_for_timeout(1000)
        pg.screenshot(path='d17/r1_e.png')
        pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1800)
        pg.screenshot(path='d17/r1_f.png')
    else:
        pg.click('[data-act=reelStyle][data-val=versus]'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.screenshot(path='d17/r4_a.png')
        ta=pg.locator('main textarea').first
        ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'end'})"); pg.wait_for_timeout(900)
        ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(500)
        lines=['*اكتبها* كذا','تابعني | احفظه وارجع له','اشتري الآن | اكتب ستوديو وأرسل لك']
        for k,l in enumerate(lines):
            if k: pg.keyboard.press('Enter')
            pg.keyboard.type(l,delay=70); pg.wait_for_timeout(600)
        pg.screenshot(path='d17/r4_b.png')
        center('[data-act=playReel]',1200)
        pg.screenshot(path='d17/r4_c.png')
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
        pg.screenshot(path='d17/r4_d.png'); pg.wait_for_timeout(6000)
        pg.screenshot(path='d17/r4_e.png')
    pg.wait_for_timeout(800)
    rec.stop(f'd17/raw_{which}.mp4'); ctx.close(); b.close()
