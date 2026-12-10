import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"car","profile":prof}
PTS=['اختر حبوب طازجة: تاريخ التحميص أهم من الماركة','اطحنها قبل التحضير: الريحة تروح بعد ساعة','الماء مش مغلي: 92 درجة تكفي']
os.makedirs('fr_r1',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    pg.locator('main input').first.fill('قهوة مختصة في البيت')
    pg.locator('main textarea').first.fill('\n'.join(PTS))
    pg.click('[data-act=genCar]'); pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1500)
    tpl=pg.locator('[data-act=carTpl][data-val=photo]')
    mark('tpl'); tpl.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1100)
    tpl.click(); pg.wait_for_timeout(1000)
    fb=pg.locator('#car-img-file')
    mark('up'); fb.evaluate("e=>(e.closest('label')||e.parentElement).scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1100)
    pg.set_input_files('#car-img-file','bg.jpg'); pg.wait_for_timeout(900)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1800)
    pg.screenshot(path='r1_a.png')
    al=pg.locator('[data-act=carImgAll]')
    mark('all'); al.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    al.click(); pg.wait_for_timeout(700)
    pg.evaluate("window.scrollTo({top:250,behavior:'smooth'})"); pg.wait_for_timeout(1800)
    pg.screenshot(path='r1_b.png')
    rng=pg.locator('input[type=range][data-bind="car.dim"]')
    mark('dim'); rng.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    for v in [0.4,0.5,0.6]:
        rng.evaluate(f"(e)=>{{e.value={v};e.dispatchEvent(new Event('input',{{bubbles:true}}));e.dispatchEvent(new Event('change',{{bubbles:true}}))}}"); pg.wait_for_timeout(350)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1200)
    pg.screenshot(path='r1_c.png')
    mark('flip')
    for i in [2,3,4]:
        pg.evaluate(f"document.querySelector('[data-act=selSlide][data-val=\"{i}\"]').click()"); pg.wait_for_timeout(1500)
    pg.screenshot(path='r1_d.png'); mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
