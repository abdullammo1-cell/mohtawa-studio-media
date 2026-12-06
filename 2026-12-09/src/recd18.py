import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
which=sys.argv[1]
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"video","profile":prof}
CFG={'r1':('list',['*3 أشياء* قبل ما تنشر','هوك يوقف السحب','فكرة وحدة بس','قل لهم ايش يسوون']),
     'r4':('hook',['*وقف* تأجل، انشر اليوم'])}
style,lines=CFG[which]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    def center(sel,w=1000,block='center'): pg.locator(sel).first.evaluate(f"e=>e.scrollIntoView({{behavior:'smooth',block:'{block}'}})"); pg.wait_for_timeout(w)
    rec=Rec(pg,f'd18/fr_{which}'); rec.start(); pg.wait_for_timeout(900)
    pg.click(f'[data-act=reelStyle][data-val={style}]'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    pg.screenshot(path=f'd18/{which}_a.png')
    ta=pg.locator('main textarea').first
    ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'end'})"); pg.wait_for_timeout(900)
    ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(500)
    for k,l in enumerate(lines):
        if k: pg.keyboard.press('Enter')
        pg.keyboard.type(l,delay=75); pg.wait_for_timeout(600)
    pg.screenshot(path=f'd18/{which}_b.png')
    center('[data-act=playReel]',1200)
    pg.screenshot(path=f'd18/{which}_c.png')
    pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
    pg.screenshot(path=f'd18/{which}_d.png'); pg.wait_for_timeout(5000)
    pg.screenshot(path=f'd18/{which}_e.png')
    pg.wait_for_timeout(800)
    rec.stop(f'd18/raw_{which}.mp4'); ctx.close(); b.close()
