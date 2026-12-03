import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t: f"<div style='position:absolute;bottom:230px;left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('اكتب موضوعك','وتطلع لك 100 هوك 🔥'),'d15/ov/h1.png',True),
        (pill(f'اكتب {B}موضوعك</span> وتتعبّى الهوكات'),'d15/ov/a1.png',True),
        (pill(f'احفظ {B}اللي يعجبك</span> ★'),'d15/ov/a2.png',True),
        (pill(f'افتحه في {B}ريل</span> جاهز'),'d15/ov/a3.png',True),
        (box('تعرف ايش تنشر اليوم','وايش تجهّز بكرة 📅'),'d15/ov/h4.png',True),
        (pill(f'{B}خطة 30 يوم</span> بضغطة'),'d15/ov/b1.png',True),
        (pill(f'اليوم وبكرة {B}قدامك</span>'),'d15/ov/b2.png',True),
        (pill(f'خلصت؟ {B}علّم عليه</span> ✓'),'d15/ov/b3.png',True)])
