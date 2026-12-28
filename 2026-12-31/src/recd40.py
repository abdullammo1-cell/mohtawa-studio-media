# r1 demo: hooks library -> type topic 'العطور' -> 100 hooks fill -> hookFav 7,8 -> محفوظاتي -> hookUse video -> previewSize -> playReel (copy of 2026-12-25 recd34.py, topic تصوير المنتجات)
import os,json,sys,time
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"تصوير منتجات","audience":"أصحاب المتاجر","problem":"صور منتجاتهم ما تبيع","result":"صور تجيب طلبات","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"lib","libTab":"hooks","profile":prof}
TOPIC='تصوير المنتجات'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667)
    ctx.add_init_script("if(!localStorage.getItem('content_studio_v1'))localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1200)
    pg.click('[data-act=nav][data-val=lib]'); pg.wait_for_timeout(600)
    pg.click('[data-act=libTab][data-val=hooks]'); pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('[data-bind=subject]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1000)
    def scroll(n,dy=170,w=330):
        for _ in range(n): pg.mouse.move(200,400); pg.mouse.wheel(0,dy); pg.wait_for_timeout(w)
    item=lambda n: pg.locator('main .item').nth(n-1)
    mark('type'); inp=pg.locator('[data-bind=subject]'); inp.click(); pg.wait_for_timeout(300)
    pg.keyboard.type(TOPIC,delay=110); pg.wait_for_timeout(1300)
    pg.screenshot(path='r1_a.png')
    mark('fill'); scroll(6); pg.wait_for_timeout(300)
    for n in [7,8]:
        it=item(n); it.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
        if n==7: mark('fav')
        it.locator('[data-act=hookFav]').click(); pg.wait_for_timeout(800)
    pg.screenshot(path='r1_b.png')
    f=pg.locator('[data-act=hookCat][data-val=محفوظاتي]')
    f.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    mark('saved'); f.click(); pg.wait_for_timeout(1300)
    pg.evaluate("document.querySelector('main .item').scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1200)
    pg.screenshot(path='r1_c.png')
    mark('use'); pg.locator('main .item').first.locator('[data-act=hookUse][data-val=video]').click(); pg.wait_for_timeout(1800)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1000)
    try: pg.get_by_text('لون',exact=True).first.click(); pg.wait_for_timeout(700)
    except Exception as e: print('no colour',e)
    pz=pg.locator('[data-act=previewSize]')
    if pz.count(): pg.evaluate("document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(900)
    pg.screenshot(path='r1_d.png')
    mark('play'); pl=pg.locator('[data-act=playReel]').first
    if pl.count(): pg.evaluate("document.querySelector('[data-act=playReel]').click()")
    pg.wait_for_timeout(2500); pg.screenshot(path='r1_e.png'); pg.wait_for_timeout(2500)
    mark('end')
    print(pg.evaluate("document.querySelector('main').innerText.slice(0,300)"))
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T)
