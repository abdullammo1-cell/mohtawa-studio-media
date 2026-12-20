# r1 demo: 30-day plan genCal (sweets shop niche, January framing) -> scroll days -> doneIdea -> csvCal download -> exported CSV shown as a sheet
import os,json,sys,time,csv,io,html
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
prof={"name":"عبدالله","handle":"mohtawa_studio","niche":"محل حلويات","audience":"أصحاب المناسبات","problem":"قلة الطلبات","result":"طلبات أكثر للمناسبات","offer":"","keyword":"","context":"","auto":{}}
S={"onboarded":True,"view":"cal","profile":prof}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667, accept_downloads=True)
    ctx.add_init_script("if(!localStorage.getItem('content_studio_v1'))localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(S)))
    ctx.add_init_script("(()=>{const R=Date;const off=new R('2027-01-01T09:00:00').getTime()-R.now();class D extends R{constructor(...a){if(a.length===0)super(R.now()+off);else super(...a)}static now(){return R.now()+off}};window.Date=D})()")  # plan starts 1 Jan (January framing)
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,'fr_r1'); rec.start(); pg.wait_for_timeout(1200)
    def scroll(n,dy=170,w=330):
        for _ in range(n): pg.mouse.move(200,400); pg.mouse.wheel(0,dy); pg.wait_for_timeout(w)
    pg.screenshot(path='r1_a.png')
    g=pg.locator('[data-act=genCal]').first
    g.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(800)
    mark('gen'); g.click(); pg.wait_for_timeout(1600)
    pg.screenshot(path='r1_b.png')
    scroll(10); pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1200)
    d=pg.locator('[data-act=doneIdea]').first
    d.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(800)
    mark('done'); d.click(); pg.wait_for_timeout(1300)
    pg.screenshot(path='r1_c.png')
    c=pg.locator('[data-act=csvCal]').first
    c.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1000)
    mark('csv')
    with pg.expect_download() as dl: c.click()
    path=dl.value.path(); pg.wait_for_timeout(900)
    raw=open(path,encoding='utf-8-sig').read(); open('content-calendar.csv','w').write(raw)
    rows=list(csv.reader(io.StringIO(raw)))
    pg.screenshot(path='r1_d.png')
    cols=[0,2,4]
    tr=''.join('<tr>'+''.join(f'<{"th" if i==0 else "td"}>{html.escape(r[j])}</{"th" if i==0 else "td"}>' for j in cols)+'</tr>' for i,r in enumerate(rows[:16]))
    page=f"""<html dir=rtl><head><meta charset=utf-8><link rel=stylesheet href='https://fonts.googleapis.com/x'><style>
    body{{margin:0;font-family:Cairo;background:#f3f4f6}} .bar{{background:#107c41;color:#fff;font:800 15px Cairo;padding:12px 14px}}
    .fn{{font:600 12px Cairo;opacity:.85}} table{{border-collapse:collapse;width:100%;background:#fff;font-size:12px}}
    th{{background:#e8f3ec;font-weight:800;position:sticky;top:0}} td,th{{border:1px solid #d1d5db;padding:6px 7px;text-align:right;vertical-align:top}}
    td:first-child,th:first-child{{width:44px;text-align:center}}</style></head><body>
    <div class=bar>content-calendar.csv<div class=fn>خطة يناير · 30 يوم · تفتحها في إكسل</div></div><table>{tr}</table></body></html>"""
    mark('sheet'); pg.set_content(page); pg.wait_for_timeout(2200)
    pg.screenshot(path='r1_e.png'); scroll(4,120,450); pg.wait_for_timeout(800)
    mark('end')
    rec.stop('raw_r1.mp4'); ctx.close(); b.close()
    print(T); print(len(rows), rows[:3])
