import sys; sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from pw import setup
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':600,'height':600}); setup(pg)
    pg.set_content("<html dir=rtl><head><link rel=stylesheet href='https://fonts.googleapis.com/x'></head><body style='margin:0;width:600px;height:600px;background:#f5b301;display:flex;align-items:center;justify-content:center'><div style='width:440px;height:440px;border-radius:50%;background:#0b1630;display:flex;align-items:center;justify-content:center;font:900 300px/1 Cairo;color:#f5b301'>م</div></body></html>")
    pg.wait_for_timeout(700); pg.screenshot(path='logo.png'); b.close()
