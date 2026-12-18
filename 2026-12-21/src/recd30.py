# r1 demo: reel maker list typed -> upload own voice file (#reel-audio-file) -> durAudio (اجعلها بطول الصوت) -> previewSize -> playReel
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"video","profile":prof}
TXT='*3 أشياء* قبل ما تنشر\nالهوك واضح\nالغلاف ينقرا\nالطلب في الآخر'
AUD=os.path.abspath(sys.argv[1]); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('content_studio_v1',%s)}"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,f'{OUT}/fr_r1'); rec.start(); pg.wait_for_timeout(1200)
    st=pg.locator('[data-act=reelStyle][data-val=list]')
    mark('style'); st.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    st.click(); pg.wait_for_timeout(900)
    pg.get_by_text('لون',exact=True).first.click(); pg.wait_for_timeout(700)
    ta=pg.locator('main textarea').first
    mark('type'); ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(800)
    ta.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete'); pg.wait_for_timeout(300)
    for k,l in enumerate(TXT.split('\n')):
        if k: pg.keyboard.press('Enter')
        pg.keyboard.type(l,delay=70); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/a.png')
    fb=pg.locator('#reel-audio-file')
    mark('up'); fb.evaluate("e=>(e.closest('.card')||e.parentElement).scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{OUT}/b.png')
    pg.set_input_files('#reel-audio-file',AUD); pg.wait_for_timeout(2000)
    pg.locator('#vo-card').evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    pg.screenshot(path=f'{OUT}/c.png')
    da=pg.locator('[data-act=durAudio]')
    mark('dur'); da.evaluate("e=>{const d=e.closest('details'); if(d&&!d.open) d.querySelector('summary').click()}"); pg.wait_for_timeout(700)
    da.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{OUT}/d.png')
    da.click(); pg.wait_for_timeout(1500)
    pg.screenshot(path=f'{OUT}/e.png')
    print('dur', pg.evaluate("JSON.parse(localStorage.getItem('content_studio_v1')).video.dur"), pg.locator('#reel-dur').inner_text())
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    mark('play'); pg.evaluate("document.querySelector('[data-act=playReel]').click()"); pg.wait_for_timeout(3000)
    pg.screenshot(path=f'{OUT}/f.png'); pg.wait_for_timeout(4000)
    pg.screenshot(path=f'{OUT}/g.png'); mark('end')
    rec.stop(f'{OUT}/raw_r1.mp4'); ctx.close(); b.close()
    print(T)
