import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t: f"<div style='position:absolute;bottom:230px;left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('ما تعرف ايش تنشر اليوم؟','اكتب موضوعك في كلمتين 🤯'),'d11/ov/h1.png',True),
        (pill(f'تكتب {B}موضوعك</span> بس'),'d11/ov/a1.png',True),
        (pill(f'{B}5 افتتاحيات</span> جاهزة'),'d11/ov/a2.png',True),
        (pill(f'تختار وحدة و{B}تفتح في الريل</span>'),'d11/ov/a3.png',True),
        (box('ريل بألوانك أنت','بدون مونتاج 🎨'),'d11/ov/h4.png',True),
        (pill(f'تكتب {B}النقاط</span> مرة وحدة'),'d11/ov/b1.png',True),
        (pill(f'تغيّر {B}اللون</span> بضغطة'),'d11/ov/b2.png',True),
        (pill(f'و{B}الخط</span> بضغطة ثانية'),'d11/ov/b3.png',True)])
