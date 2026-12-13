# r1 demo: ملفي -> معلوماتك card -> ctxTemplate (أدرج عناوين جاهزة) -> type answers under 3 headings -> ctx-stats word count -> bio AI modal shows "الطلب يحمل معلوماتك"
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"قلة الطلبات","result":"طلبات أكثر من المحتوى","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"me","profile":prof}
ANS=[('من أنا وماذا أعمل:\n','أبيع قهوة مختصة أونلاين، وأعلّم الناس يحضّرونها في البيت.'),
     ('قصتي باختصار (كيف بدأت ولماذا):\n','بديت من مطبخ بيتي بمكينة صغيرة.'),
     ('أسئلة تتكرر عليّ من جمهوري:\n','كم ملعقة لكل كوب؟ وايش أحسن مطحنة للبداية؟')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1200)
    mark('card'); pg.locator('#ctx-card').evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'start'})"); pg.wait_for_timeout(1300)
    pg.screenshot(path='r1_a.png')
    btn=pg.locator('[data-act=ctxTemplate]')
    btn.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    mark('tpl'); btn.click(); pg.wait_for_timeout(1200)
    ta=pg.locator('[data-bind="profile.context"]')
    ta.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    pg.screenshot(path='r1_b.png')
    mark('type')
    for h,a in ANS:
        ta.evaluate("(e,h)=>{const i=e.value.indexOf(h)+h.length; e.focus(); e.setSelectionRange(i,i); const lh=parseFloat(getComputedStyle(e).lineHeight)||22; e.scrollTop=Math.max(0,e.value.slice(0,i).split('\\n').length*lh-60);}",h)
        pg.wait_for_timeout(500)
        pg.keyboard.type(a,delay=45); pg.wait_for_timeout(600)
    pg.screenshot(path='r1_c.png')
    st=pg.locator('#ctx-card h2'); mark('stats'); st.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1800)
    pg.screenshot(path='r1_d.png')
    fs=pg.locator('details[data-fold=bio] > summary')
    fs.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
    mark('bio'); fs.click(); pg.wait_for_timeout(900)
    ai=pg.locator('[data-act=ai][data-val=bio]')
    print('ai count',ai.count())
    if ai.count():
        ai.first.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(900)
        mark('ai'); ai.first.click(); pg.wait_for_timeout(1500)
        pg.screenshot(path='r1_e.png'); pg.wait_for_timeout(1500)
    mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
