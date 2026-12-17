import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t,pos='bottom:230px': f"<div style='position:absolute;{pos};left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('شعارك في','كل شريحة 🎯',top=1330),'h1.png',True),
        (pill(f'ارفع {B}شعارك</span> مرة وحدة','top:130px'),'ov/a1.png',True),
        (pill(f'يطلع {B}جنب حسابك</span>','top:1560px'),'ov/a2.png',True),
        (pill(f'{B}كل الشرائح</span> بضغطة','top:1560px'),'ov/a3.png',True),
        (pill(f'7 شرائح {B}جاهزة للنشر</span> ✅','top:1560px'),'ov/a4.png',True)])
