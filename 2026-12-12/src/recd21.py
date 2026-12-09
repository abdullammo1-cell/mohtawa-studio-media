import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"video","profile":prof}
HOOK='عميلك *يدورك* الآن، وأنت ما تنشر'
os.makedirs('fr_r1',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1200)
    pg.click('[data-act=reelBg][data-val=color]'); pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo(0,0)")
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1500)
    bb=pg.locator('#reel-cv').bounding_box()
    mark('tap'); pg.mouse.click(bb['x']+bb['width']/2, bb['y']+bb['height']*0.45); pg.wait_for_timeout(900)
    pg.screenshot(path='r1_a.png')
    ta=pg.locator('#cv-ta'); ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(400)
    mark('type'); pg.keyboard.type(HOOK,delay=90); pg.wait_for_timeout(700)
    pg.screenshot(path='r1_b.png')
    mark('size')
    rng=pg.locator('.cvedit input[type=range], #cv-ta ~ * input[type=range]').first
    if rng.count()==0: rng=pg.locator('input[type=range]').nth(1)
    for v in [1.1,1.2,1.3]:
        rng.evaluate(f"(e)=>{{e.value={v};e.dispatchEvent(new Event('input',{{bubbles:true}}))}}"); pg.wait_for_timeout(450)
    pg.screenshot(path='r1_c.png')
    bb=pg.locator('#reel-cv').bounding_box()
    mark('del'); pg.mouse.click(bb['x']+bb['width']/2, bb['y']+bb['height']*0.04); pg.wait_for_timeout(900)
    pg.screenshot(path='r1_d.png')
    pg.click('[data-act=reelDel]'); pg.wait_for_timeout(900)
    pg.click('[data-act=cvDone]') if pg.locator('[data-act=cvDone]').count() else None
    pg.wait_for_timeout(500)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(600)
    if 'كبّر' in pg.locator('[data-act=previewSize]').inner_text(): pg.evaluate("document.querySelector('[data-act=previewSize]').click()")
    pg.wait_for_timeout(900)
    pg.screenshot(path='r1_e.png')
    mark('play'); pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(4000)
    pg.screenshot(path='r1_f.png'); mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
