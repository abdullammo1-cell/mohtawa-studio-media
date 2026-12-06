import sys; sys.path.insert(0,'/home/claude/work')
from overlay import render
box=lambda l1,l2,top=700: f"<div style='position:absolute;top:{top}px;left:110px;right:110px;background:#fff;border-radius:36px;padding:38px 30px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.35)'><div style='font:900 74px/1.25 Cairo;color:#0b1630'>{l1}</div><div style='font:900 74px/1.25 Cairo;color:#2563eb'>{l2}</div></div>"
pill=lambda t,pos='bottom:230px': f"<div style='position:absolute;{pos};left:80px;right:80px;background:#0b1630;border-radius:30px;padding:30px 24px;text-align:center;box-shadow:0 16px 50px rgba(0,0,0,.35)'><div style='font:900 64px/1.3 Cairo;color:#fff'>{t}</div></div>"
B='<span style="color:#60a5fa">'
render([(box('ريلز القائمة','كذا أسويها 📋'),'d18/ov/h1.png',True),
        (pill(f'اكتب {B}العنوان</span>، وكل نقطة في سطر','top:1020px'),'d18/ov/a1.png',True),
        (pill(f'اضغط {B}تشغيل</span>، والنقاط تطلع وحدة وحدة','top:1020px'),'d18/ov/a2.png',True),
        (box('4 نقاط','تصير كاروسيل وريل 🤯'),'d18/ov/h4.png',True),
        (pill(f'اكتب نقاطك، و{B}الكاروسيل</span> جاهز'),'d18/ov/b1.png',True),
        (pill(f'اضغط {B}حوّله إلى ريل</span>'),'d18/ov/b2.png',True),
        (pill(f'ريل جاهز، {B}بدون مونتاج</span> ▶'),'d18/ov/b3.png',True)])
