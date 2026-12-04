import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
if which=='r1':
    S=json.loads(open('d16/state_r1.json').read()); S['view']='car'; S['profile']=prof
    S['car']['cur']=0
else:
    S={"onboarded":True,"view":"video","profile":prof}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    def sc(y,w=1100): pg.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); pg.wait_for_timeout(w)
    def center(sel,w=1000): pg.locator(sel).first.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(w)
    if which=='r1':
        pg.evaluate("document.querySelectorAll('details[data-fold]').forEach(d=>{if((d.innerText||'').includes('التصميم والمقاس'))d.open=true})")
        pg.wait_for_timeout(300)
    rec=Rec(pg,f'd16/fr_{which}'); rec.start(); pg.wait_for_timeout(800)
    if which=='r1':
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        center('[data-act=previewSize]',900)
        pg.screenshot(path='d16/r1_a.png')
        for i in [1,2]:
            pg.evaluate("i=>document.querySelector(`[data-act=selSlide][data-val='${i}']`).click()", i); pg.wait_for_timeout(900)
        center('[data-act=carRatio][data-val="1:1"]',1200)
        pg.locator('[data-act=carRatio][data-val="1:1"]').click(); pg.wait_for_timeout(900)
        center('[data-act=previewSize]',1300)
        pg.screenshot(path='d16/r1_b.png')
        for i in [0,3]:
            pg.evaluate("i=>document.querySelector(`[data-act=selSlide][data-val='${i}']`).click()", i); pg.wait_for_timeout(900)
        center('[data-act=carRatio][data-val="9:16"]',1200)
        pg.locator('[data-act=carRatio][data-val="9:16"]').click(); pg.wait_for_timeout(900)
        center('[data-act=previewSize]',1300)
        pg.screenshot(path='d16/r1_c.png')
        for i in [0,4,6]:
            pg.evaluate("i=>document.querySelector(`[data-act=selSlide][data-val='${i}']`).click()", i); pg.wait_for_timeout(1000)
        pg.screenshot(path='d16/r1_d.png')
    else:
        pg.click('[data-act=reelStyle][data-val=chat]'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.screenshot(path='d16/r4_a.png')
        ta=pg.locator('main textarea').first
        ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'end'})"); pg.wait_for_timeout(900)
        ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(500)
        lines=['كم يأخذ منك الريل؟','ساعة وأكثر 😩','وأنا دقيقة','+أكتب المحادثة وتطلع جاهزة','كيف؟!']
        for k,l in enumerate(lines):
            if k: pg.keyboard.press('Enter')
            pg.keyboard.type(l,delay=70); pg.wait_for_timeout(500)
        pg.screenshot(path='d16/r4_b.png')
        center('[data-act=playReel]',1200)
        pg.screenshot(path='d16/r4_c.png')
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
        pg.screenshot(path='d16/r4_d.png'); pg.wait_for_timeout(6000)
        pg.screenshot(path='d16/r4_e.png')
    pg.wait_for_timeout(800)
    rec.stop(f'd16/raw_{which}.mp4'); ctx.close(); b.close()
