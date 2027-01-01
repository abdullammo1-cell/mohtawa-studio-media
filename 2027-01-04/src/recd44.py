# r1 demo: reel maker list typed -> previewSize -> safe-zone checkbox (what Instagram UI covers) -> playReel -> recReel (download MP4) -> status
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"video","profile":prof}
LINES=['*أول ريل* في الأسبوع','هوك في أول ثانية','نص بعيد عن الأزرار','خطوة وحدة في النهاية']
OUT=sys.argv[1] if len(sys.argv)>1 else 'd44'
os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667, accept_downloads=True)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    def center(sel,w=1000,block='center'): pg.locator(sel).first.evaluate(f"e=>e.scrollIntoView({{behavior:'smooth',block:'{block}'}})"); pg.wait_for_timeout(w)
    rec=Rec(pg,f'{OUT}/fr_r1'); rec.start(); pg.wait_for_timeout(900)
    mark('style'); pg.click('[data-act=reelStyle][data-val=list]'); pg.wait_for_timeout(900)
    try: pg.get_by_text('لون',exact=True).first.click(); pg.wait_for_timeout(700)
    except Exception as e: print('nocolor',e)
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    ta=pg.locator('main textarea').first
    ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'end'})"); pg.wait_for_timeout(900)
    mark('type'); ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(500)
    for k,l in enumerate(LINES):
        if k: pg.keyboard.press('Enter')
        pg.keyboard.type(l,delay=70); pg.wait_for_timeout(500)
    pg.screenshot(path=f'{OUT}/r1_a.png')
    cb=pg.locator('[data-bind="video.safe"]')
    print('DET',cb.evaluate("e=>{const d=e.closest('details'); if(d&&!d.open){d.querySelector('summary').scrollIntoView({behavior:'smooth',block:'center'}); return 'closed'} return d?'open':'none'}"))
    pg.wait_for_timeout(900)
    cb.evaluate("e=>{const d=e.closest('details'); if(d&&!d.open) d.querySelector('summary').click()}"); pg.wait_for_timeout(700)
    cb.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1200)
    bb=cb.bounding_box(); print('BB',bb)
    mark('safe'); pg.mouse.move(bb['x']+bb['width']/2, bb['y']+bb['height']/2); cb.evaluate("e=>e.click()"); print('SAFE',cb.evaluate('e=>e.checked')); pg.wait_for_timeout(900)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1300)
    pg.screenshot(path=f'{OUT}/r1_b.png'); pg.wait_for_timeout(1500)
    center('[data-act=playReel]',1100)
    mark('play'); pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(2500)
    pg.screenshot(path=f'{OUT}/r1_c.png'); pg.wait_for_timeout(2500)
    mark('rec')
    try:
        with pg.expect_download(timeout=40000) as dl:
            pg.evaluate("document.querySelector('[data-act=recReel]').click()")
            for i in range(6):
                pg.wait_for_timeout(1500)
                if i==1: pg.screenshot(path=f'{OUT}/r1_d.png')
        d=dl.value; d.save_as(f'{OUT}/dl_'+d.suggested_filename); print('DL',d.suggested_filename)
    except Exception as e: print('nodl',e)
    mark('done'); center('#reel-status',1300); pg.wait_for_timeout(1500)
    print('STATUS:',pg.evaluate("(document.querySelector('#reel-status')||{}).innerText"))
    pg.screenshot(path=f'{OUT}/r1_e.png'); pg.wait_for_timeout(1200)
    rec.stop(f'{OUT}/raw_r1.mp4'); ctx.close(); b.close()
    print(T)
