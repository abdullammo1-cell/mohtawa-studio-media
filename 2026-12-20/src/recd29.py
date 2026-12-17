# r1 demo: ملفي -> هويتك البصرية -> upload logo (avatar-file) -> nav car -> logo beside handle on every slide + big on last -> pngAll ZIP -> unzipped slides shown as a grid
import os,json,sys,time,zipfile,base64
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
from screencast import Rec
TAP=open('/home/claude/work/tap.js').read()
S=json.load(open('state_r1.json')); S['view']='me'; S.setdefault('design',{}); S['design']['avatar']=''
OUT='d29'; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720}, device_scale_factor=2.667, accept_downloads=True)
    ctx.add_init_script("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('content_studio_v1',%s)}"%json.dumps(json.dumps(S,ensure_ascii=False)))
    ctx.add_init_script(TAP)
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1500)
    T=[]; t0=time.time(); mark=lambda k: T.append((k,round(time.time()-t0,2)))
    rec=Rec(pg,f'{OUT}/fr_r1'); rec.start(); pg.wait_for_timeout(1200)
    fb=pg.locator('#avatar-file')
    mark('scroll'); fb.evaluate("e=>{const d=e.closest('details'); if(d&&!d.open) d.querySelector('summary').click()}"); pg.wait_for_timeout(600)
    fb.evaluate("e=>(e.closest('label')||e.parentElement).scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1400)
    pg.screenshot(path=f'{OUT}/a.png')
    mark('up'); pg.set_input_files('#avatar-file','logo.png'); pg.wait_for_timeout(1500)
    pg.locator('#avatar-file').evaluate("e=>(e.closest('label')||e.parentElement).scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1300)
    pg.screenshot(path=f'{OUT}/b.png')
    mark('car'); pg.evaluate("document.querySelector('[data-act=nav][data-val=car]').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelector('[data-act=previewSize]')&&document.querySelector('[data-act=previewSize]').click()"); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{OUT}/c.png')
    mark('flip')
    for i in [1,2,3,6]:
        pg.evaluate(f"document.querySelector('[data-act=selSlide][data-val=\"{i}\"]').click()"); pg.wait_for_timeout(1300)
    pg.screenshot(path=f'{OUT}/d.png')
    z=pg.locator('[data-act=pngAll]').first
    z.evaluate("e=>e.scrollIntoView({behavior:'smooth',block:'center'})"); pg.wait_for_timeout(1300)
    mark('zip')
    with pg.expect_download(timeout=40000) as dl:
        z.evaluate("e=>e.click()"); pg.wait_for_timeout(1800)
    d=dl.value; zp=f'{OUT}/'+d.suggested_filename; d.save_as(zp); print('DL',d.suggested_filename)
    pg.screenshot(path=f'{OUT}/e.png'); pg.wait_for_timeout(800)
    names=sorted(n for n in zipfile.ZipFile(zp).namelist() if n.endswith('.png'))
    imgs=''.join(f"<div class=c><img src='data:image/png;base64,{base64.b64encode(zipfile.ZipFile(zp).read(n)).decode()}'><span>{n}</span></div>" for n in names)
    page=f"""<html dir=rtl><head><link rel=stylesheet href='https://fonts.googleapis.com/x'><style>body{{margin:0;background:#eef1f6;font-family:Cairo}}
    .bar{{background:#0b1630;color:#fff;padding:18px 16px;font:800 18px Cairo}}.bar small{{display:block;font:600 13px Cairo;color:#9fb3d9}}
    .g{{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:12px}}.c{{background:#fff;border-radius:10px;padding:6px;box-shadow:0 2px 8px rgba(0,0,0,.12)}}
    .c img{{width:100%;display:block;border-radius:6px}}.c span{{display:block;direction:ltr;text-align:center;font:600 11px monospace;color:#555;margin-top:4px}}</style></head>
    <body><div class=bar>carousel.zip<small>{len(names)} شرائح PNG · جاهزة لإنستقرام</small></div><div class=g>{imgs}</div></body></html>"""
    mark('grid'); pg.set_content(page); pg.wait_for_timeout(2200)
    pg.evaluate("window.scrollTo({top:document.body.scrollHeight,behavior:'smooth'})"); pg.wait_for_timeout(2500)
    pg.screenshot(path=f'{OUT}/f.png'); mark('end')
    rec.stop(f'{OUT}/raw_r1.mp4'); ctx.close(); b.close()
    print(T)
