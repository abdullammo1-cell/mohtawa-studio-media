import json,sys
sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
topic,kind,tpl,src,out=sys.argv[1:6]
state={"onboarded":True,"view":"car","profile":{"name":"عبدالله","handle":"mohtawa_studio","niche":"صناعة المحتوى","audience":"أصحاب المشاريع","problem":"","result":"","offer":"","keyword":"","context":"","auto":{}}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':405,'height':720})
    ctx.add_init_script("if(!localStorage.getItem('content_studio_v1'))localStorage.setItem('content_studio_v1',%s)"%json.dumps(json.dumps(state)))
    pg=ctx.new_page(); setup(pg)
    pg.goto('file:///home/claude/work/tool.html'); pg.wait_for_timeout(1000)
    pg.get_by_text(tpl,exact=True).first.click(); pg.wait_for_timeout(300)
    pg.locator('main input, main textarea').nth(0).fill(topic)
    pg.get_by_text(kind,exact=True).first.click()
    pg.get_by_text('اكتبه لي كاملاً').click(); pg.wait_for_timeout(600)
    pg.get_by_text('أو الصقه يدوياً').click()
    pg.fill('#ai-paste', open(src).read())
    pg.click('[data-act=aiImport]'); pg.wait_for_timeout(1500)
    S=json.loads(pg.evaluate("localStorage.getItem('content_studio_v1')"))
    S['car']['slides'][-1]['kicker']='اكتب ستوديو 👇'
    open(out,'w').write(json.dumps(S,ensure_ascii=False))
    print(S['car'].keys(), len(S['car']['slides']))
    b.close()
