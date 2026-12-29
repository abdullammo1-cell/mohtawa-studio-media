# day 41 r1 demo: reel maker, style هوك ثابت -> upload own B-roll video -> type hook -> type caption -> previewSize -> playReel
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"video","profile":prof}
HOOK='أول يوم في 2027\n*انشر* ولا تنتظر'
CAP='لا تنتظر الخطة الكاملة، انشر أول ريل اليوم.'
VID=os.path.abspath('broll.mp4')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1200)
    st=pg.locator('[data-act=reelStyle][data-val=hook]')
    mark('style'); st.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    st.click(); pg.wait_for_timeout(1000)
    pg.screenshot(path='r1_a.png')
    fb=pg.locator('#reel-video-file')
    mark('up'); fb.evaluate("e=>(e.closest('label')||e.parentElement).scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    pg.set_input_files('#reel-video-file',VID); pg.wait_for_timeout(2000)
    pg.screenshot(path='r1_b.png')
    ta=pg.locator('main textarea').first
    mark('type'); ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(400)
    for k,l in enumerate(HOOK.split('\n')):
        if k: pg.keyboard.press('Enter')
        pg.keyboard.type(l,delay=75); pg.wait_for_timeout(400)
    pg.screenshot(path='r1_c.png')
    cp=pg.locator('[data-bind="video.caption"]')
    if cp.count():
        mark('cap'); cp.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
        cp.click(); pg.keyboard.type(CAP,delay=40); pg.wait_for_timeout(700)
        pg.screenshot(path='r1_d.png')
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    mark('play'); pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(2500)
    pg.screenshot(path='r1_e.png'); pg.wait_for_timeout(3000)
    pg.screenshot(path='r1_f.png'); mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
