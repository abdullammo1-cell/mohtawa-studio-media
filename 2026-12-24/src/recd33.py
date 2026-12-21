# r1 demo: home topic box 'مدرب لياقة' -> افتتاحيات جاهزة -> startUse video nth(N) -> previewSize -> playReel
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
TOPIC=sys.argv[1] if len(sys.argv)>1 else 'مدرب لياقة'
N=int(sys.argv[2]) if len(sys.argv)>2 else 0
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"home","profile":prof}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    def scroll(n,dy=160,w=450):
        for _ in range(n): pg.mouse.move(200,400); pg.mouse.wheel(0,dy); pg.wait_for_timeout(w)
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(900)
    mark('type')
    inp=pg.locator('main input').first; inp.click(); pg.wait_for_timeout(300)
    inp.type(TOPIC,delay=110); pg.wait_for_timeout(500); pg.keyboard.press('Enter'); pg.wait_for_timeout(1300)
    mark('openers')
    pg.evaluate("[...document.querySelectorAll('main *')].filter(e=>(e.innerText||'').trim().startsWith('افتتاحيات جاهزة')).pop().scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1800)
    scroll(3,140,700)
    pg.screenshot(path='r1_a.png')
    L=pg.evaluate("[...document.querySelectorAll('main [data-act=startUse][data-val^=video]')].map(e=>{let c=e;while(c&&!(c.innerText||'').includes('كاروسيل')||c.innerText.length<25)c=c.parentElement;return c.innerText.split('\\n')[0]})")
    print(L)
    if len(sys.argv)>3: N=[i for i,t in enumerate(L) if sys.argv[3] in t][0]
    btn=pg.locator('main [data-act=startUse][data-val^="video"]').nth(N)
    btn.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
    mark('use'); btn.click(); pg.wait_for_timeout(1500)
    try: pg.get_by_text('لون',exact=True).first.click(); pg.wait_for_timeout(700)
    except Exception as e: print('no colour',e)
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    print('TEXT:',pg.evaluate("(document.querySelector('main textarea')||{}).value"))
    pg.screenshot(path='r1_b.png')
    pg.evaluate("document.querySelector('[data-act=playReel]').scrollIntoView({block:'center',behavior:'smooth'})"); pg.wait_for_timeout(1200)
    mark('play'); pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
    pg.screenshot(path='r1_c.png'); pg.wait_for_timeout(3500)
    pg.screenshot(path='r1_d.png'); pg.wait_for_timeout(800)
    mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
