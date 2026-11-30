import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t: f"<div style='position:absolute;bottom:230px;left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('أفكار المحتوى ما تناسب مجالك؟','اختار مجالك وخلاص 🎯'),'d12/ov/h1.png',True),
        (pill(f'تختار {B}مجالك</span> من 20 مجال'),'d12/ov/a1.png',True),
        (pill(f'أفكار جاهزة {B}لمجالك أنت</span>'),'d12/ov/a2.png',True),
        (pill(f'تضغط و{B}تفتح في القالب</span>'),'d12/ov/a3.png',True),
        (box('البايو أول شيء ينقرا في حسابك','صيغ جاهزة بضغطة ✍🏻'),'d12/ov/h4.png',True),
        (pill(f'تكتب {B}جمهورك</span> والنتيجة'),'d12/ov/b1.png',True),
        (pill(f'صيغ {B}بايو</span> جاهزة'),'d12/ov/b2.png',True),
        (pill(f'تنسخ و{B}تحطها في حسابك</span>'),'d12/ov/b3.png',True)])
