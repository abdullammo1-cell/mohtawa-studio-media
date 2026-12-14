# python3 render.py -> out/*.pdf  (Cairo font from /home/claude/fonts via pw.setup routing)
import sys,os,html; sys.path.insert(0,'/home/claude/work'); sys.path.insert(0,os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from pw import setup
from content import PLAN,HOOKS,SELL,LINK
e=html.escape
def hl(t): # highlight [brackets]
    return e(t).replace('[','<b class=br>[').replace(']',']</b>')
CSS="""@import url('https://fonts.googleapis.com/css2?family=Cairo');
@page{size:600px 850px;margin:0}*{box-sizing:border-box;margin:0}
body{font-family:Cairo;direction:rtl;color:#0b1630;background:#fff}
.pg{width:600px;height:850px;padding:46px 44px;position:relative;page-break-after:always;overflow:hidden}
.cover{background:#0b1630;color:#fff;display:flex;flex-direction:column;justify-content:center}
.cover h1{font-size:52px;font-weight:900;line-height:1.25}.cover h1 span{color:#60a5fa}
.cover p{font-size:21px;line-height:1.7;margin-top:18px;color:#cbd5e1}
.tag{display:inline-block;background:#2563eb;color:#fff;border-radius:99px;padding:6px 18px;font-weight:700;font-size:15px;margin-bottom:22px;align-self:flex-start}
.brand{position:absolute;bottom:34px;right:44px;font-size:14px;color:#94a3b8}
h2{font-size:28px;font-weight:900;margin-bottom:18px}h2 span{color:#2563eb}
.row{display:flex;gap:12px;padding:9px 0;border-bottom:1px solid #e5e7eb;align-items:flex-start}
.d{min-width:44px;height:44px;border-radius:12px;background:#eff6ff;color:#2563eb;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:17px}
.f{font-size:12px;font-weight:700;color:#fff;background:#0b1630;border-radius:6px;padding:1px 8px;margin-left:6px}
.i{font-size:15.5px;font-weight:700;line-height:1.5}.h{font-size:14px;color:#475569;line-height:1.55}
.br{color:#2563eb;font-weight:700}
.lst li{font-size:16.5px;line-height:1.55;padding:7px 0;border-bottom:1px solid #eef2f7;list-style:none}
.lst li:before{content:'•';color:#2563eb;font-weight:900;margin-left:8px}
.card{background:#f8fafc;border:1px solid #e2e8f0;border-radius:16px;padding:14px 16px;margin-bottom:12px}
.card b.t{font-size:17px;font-weight:900;display:block}.card .n{font-size:13.5px;color:#64748b;margin:2px 0 6px}
.card .x{font-size:15px;line-height:1.65}
.intro p{font-size:18px;line-height:1.8;margin-bottom:12px}
.cta{background:#2563eb;color:#fff;display:flex;flex-direction:column;justify-content:center}
.cta h2{color:#fff;font-size:36px;line-height:1.35}.cta p{font-size:19px;line-height:1.75;margin-top:10px}
.cta ul{margin-top:14px}.cta li{font-size:18px;line-height:1.8;list-style:none}.cta li:before{content:'✓ ';font-weight:900}
.price{background:#fff;color:#0b1630;border-radius:16px;padding:16px;margin-top:20px;font-size:18px;line-height:1.7;font-weight:700}
.link{display:block;color:#fff;text-decoration:none;margin-top:16px;font-size:20px;font-weight:900;direction:ltr;text-align:center;background:#0b1630;border-radius:12px;padding:12px}
"""
def cover(tag,t1,t2,sub): return f"<div class='pg cover'><div class=tag>{e(tag)}</div><h1>{e(t1)} <span>{e(t2)}</span></h1><p>{e(sub)}</p><div class=brand>@mohtawa_studio</div></div>"
def cta(line):
    return f"""<div class='pg cta'><h2>تريد هذا كله يطلع لك جاهز؟</h2><p>{e(line)}</p>
<ul><li>خطة 30 يوم بضغطة</li><li>100 هوك جاهز</li><li>100 فكرة محتوى جاهزة</li><li>صانع ريلز وكاروسيل بدون برامج تصميم</li><li>بايو وكابشن جاهزين من معلوماتك</li></ul>
<div class=price><bdi dir=ltr>$50</bdi> لأول 100 شخص، بعدها <bdi dir=ltr>$97</bdi><br>تدفع مرة وحدة، بدون اشتراك شهري، ومعاه حقوق إعادة البيع</div>
<a class=link href='https://{LINK}'>{LINK} ←</a><div style='text-align:center;margin-top:8px;font-size:14px;color:#dbeafe'>اضغط على الرابط</div><div class=brand style='color:#dbeafe'>@mohtawa_studio</div></div>"""
def doc_plan():
    P=PLAN; out=[cover('مجاناً من ستوديو المحتوى','خطة محتوى','30 يوم',P['sub'])]
    out.append("<div class=pg><h2>كيف تستخدم <span>الخطة</span></h2><div class=intro>"+''.join(f'<p>{e(x)}</p>' for x in P['intro'])+"<p>الصيغ: <b class=br>ريل</b> فيديو قصير، <b class=br>كاروسيل</b> شرائح، <b class=br>ستوري</b> تفاعل يومي.</p></div><div class=brand>@mohtawa_studio</div></div>")
    n=1
    for w,(title,items) in enumerate(P['weeks']):
        rows=''
        for f,i,h in items: rows+=f"<div class=row><div class=d>{n}</div><div><div class=i><span class=f>{e(f)}</span>{e(i)}</div><div class=h>{hl(h)}</div></div></div>"; n+=1
        if w==3:
            for f,i,h in P['extra']: rows+=f"<div class=row><div class=d>{n}</div><div><div class=i><span class=f>{e(f)}</span>{e(i)}</div><div class=h>{hl(h)}</div></div></div>"; n+=1
        out.append(f"<div class=pg><h2>{e(title.split(':')[0])}: <span>{e(title.split(':')[1].strip())}</span></h2>{rows}<div class=brand>@mohtawa_studio</div></div>")
    out.append(cta('في ستوديو المحتوى تكتب مجالك، وتطلع لك خطة 30 يوم كاملة، وكل فكرة فيها تفتح لك ريل أو كاروسيل جاهز تعدّله وتنزّله.'))
    return out
def doc_hooks():
    H=HOOKS; out=[cover('مجاناً من ستوديو المحتوى','50 هوك','جاهز',H['sub'])]
    gs=H['groups']; k=1
    for a in range(0,len(gs),2):
        body=''
        for g,items in gs[a:a+2]:
            body+=f"<h2 style='margin-top:6px;font-size:24px'><span>{e(g)}</span></h2><ul class=lst>"
            for t in items: body+=f"<li><b>{k}.</b> {hl(t)}</li>"; k+=1
            body+="</ul>"
        out.append(f"<div class=pg>{body}<div class=brand>@mohtawa_studio</div></div>")
    out.append("<div class=pg><h2>هوك <span>بونص</span></h2><ul class=lst><li><b>50.</b> احفظ هذا الريل، بترجع له</li></ul><h2 style='margin-top:28px'>3 نصائح <span>قبل ما تنسخ</span></h2><ul class=lst>"+''.join(f'<li>{e(t)}</li>' for t in H['tips'])+"</ul><div class=brand>@mohtawa_studio</div></div>")
    out.append(cta('في ستوديو المحتوى 100 هوك في 9 أنواع، تكتب موضوعك وتتعبّى كلها على مجالك، وتفتح الهوك مباشرة في ريل أو كاروسيل.'))
    return out
def doc_sell():
    S=SELL; out=[cover('مجاناً من ستوديو المحتوى','منشورات البيع','وردود الخاص',S['sub'])]
    ps=S['posts']
    for a,z in [(0,4),(4,7)]:
        body=''.join(f"<div class=card><b class=t>{e(t)}</b><div class=n>{e(n)}</div><div class=x>{hl(x)}</div></div>" for t,n,x in ps[a:z])
        out.append(f"<div class=pg><h2>قوالب <span>منشورات البيع</span></h2>{body}<div class=brand>@mohtawa_studio</div></div>")
    ds=S['dms']
    for a in range(0,len(ds),3):
        body=''.join(f"<div class=card><b class=t>{e(t)}</b><div class=x style='margin-top:6px'>{hl(x)}</div></div>" for t,x in ds[a:a+3])
        out.append(f"<div class=pg><h2>ردود <span>الخاص</span></h2>{body}<div class=brand>@mohtawa_studio</div></div>")
    out.append(cta('في ستوديو المحتوى تكتب عرضك مرة وحدة، وتطلع لك أفكار ومنشورات البيع والكابشن جاهزة على مجالك.'))
    return out
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); setup(pg)
    for M,fn in [(PLAN,doc_plan),(HOOKS,doc_hooks),(SELL,doc_sell)]:
        h=f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{''.join(fn())}</body></html>"
        pg.set_content(h); pg.wait_for_timeout(1200)
        pg.pdf(path=f"out/{M['file']}.pdf",width='600px',height='850px',print_background=True)
        print('ok',M['file'])
    b.close()
