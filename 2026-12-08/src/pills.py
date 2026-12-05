import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t,pos='bottom:230px': f"<div style='position:absolute;{pos};left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('ناقصك شريحة؟','أو الترتيب غلط؟ 🔀'),'d17/ov/h1.png',True),
        (pill(f'{B}قدّم</span> و{B}أخّر</span> الشريحة'),'d17/ov/a1.png',True),
        (pill(f'{B}انسخ</span>، احذف، أو {B}أضف</span>'),'d17/ov/a2.png',True),
        (pill(f'غلطت؟ {B}تراجع</span> بضغطة ↩'),'d17/ov/a3.png',True),
        (box('ريلز خطأ وصح','كذا أسويها ⚖️'),'d17/ov/h4.png',True),
        (pill(f'اكتب {B}الخطأ | الصح</span> سطر سطر','top:1020px'),'d17/ov/b1.png',True),
        (pill(f'اضغط {B}تشغيل</span>، والريل جاهز ▶','top:1020px'),'d17/ov/b2.png',True)])
