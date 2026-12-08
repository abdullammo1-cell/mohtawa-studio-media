import os,json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"car","profile":prof}
PTS=['تبدأ بالسلام: ابدأ بالمشكلة','عنوان عام: رقم ونتيجة واضحة','تشرح كثير: جملة وحدة توقف السحب']
os.makedirs('d20/fr_r1',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    rec=Rec(pg,'d20/fr_r1'); rec.start(); pg.wait_for_timeout(900)
    T=[]; import time; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    inp=pg.locator('main input').first; inp.click(); pg.wait_for_timeout(300)
    mark('type'); inp.type('الهوك',delay=120); pg.wait_for_timeout(500)
    ta=pg.locator('main textarea').first
    ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    ta.click()
    for k,l in enumerate(PTS):
        if k: pg.keyboard.press('Enter')
        pg.keyboard.type(l,delay=55); pg.wait_for_timeout(300)
    pg.wait_for_timeout(500)
    mark('gen'); pg.click('[data-act=genCar]'); pg.wait_for_timeout(1800)
    pg.screenshot(path='d20/r1_a.png')
    for v in ['mistakes','myths','compare']:
        chip=pg.locator(f'[data-act=carStruct][data-val={v}]')
        chip.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
        mark(v); chip.click(); pg.wait_for_timeout(600)
        pg.click('[data-act=genCar]'); pg.wait_for_timeout(2000)
        pg.screenshot(path=f'd20/r1_{v}.png')
    mark('flip')
    for i in [2,3]:
        pg.evaluate(f"document.querySelector('[data-act=selSlide][data-val=\"{i}\"]').click()"); pg.wait_for_timeout(1600)
    pg.screenshot(path='d20/r1_e.png'); mark('end')
    rec.stop('d20/raw_r1.mp4'); ctx.close(); b.close()
    print(T)
