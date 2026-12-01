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
    if which=='r1':
        S=json.loads(open('d13/state_r1.json').read()); S['view']='car'
    else:
        S={"onboarded":True,"view":"me","profile":{"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"","result":"","offer":"","keyword":"","context":"","auto":{}}}
        if os.path.exists('d13/state_r1.json'):
            S1=json.loads(open('d13/state_r1.json').read()); S['car']=S1.get('car')
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    rec=Rec(pg,f'd13/fr_{which}'); rec.start(); pg.wait_for_timeout(1000)
    if which=='r1':
        pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim()==='1. الستايل').pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1500)
        pg.screenshot(path='d13/r1_a.png')
        for t in ['dark','light','notes','tweet','classic']:
            el=pg.locator(f'[data-act=carTpl][data-val={t}]')
            el.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'nearest',inline:'center'})"); pg.wait_for_timeout(700)
            el.click(); pg.wait_for_timeout(1700)
            pg.screenshot(path=f'd13/r1_{t}.png')
    else:
        pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim()==='هويتك البصرية').pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1500)
        pg.screenshot(path='d13/r4_a.png')
        for sel,w in [('[data-act=dStyle][data-val=card]',1300),('[data-act=dPal][data-val="4"]',1300),('[data-act=dFont][data-val="El Messiri"]',1300)]:
            pg.locator(sel).scroll_into_view_if_needed(); pg.wait_for_timeout(500); pg.click(sel); pg.wait_for_timeout(w)
        pg.screenshot(path='d13/r4_b.png')
        pg.click('[data-act=nav][data-val=car]'); pg.wait_for_timeout(1500)
        pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1500)
        pg.screenshot(path='d13/r4_car.png')
        pg.click('[data-act=nav][data-val=video]'); pg.wait_for_timeout(1500)
        pg.click('[data-act=reelStyle][data-val=list]'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(5000)
        pg.screenshot(path='d13/r4_reel.png')
    pg.wait_for_timeout(800)
    rec.stop(f'd13/raw_{which}.mp4'); ctx.close(); b.close()
