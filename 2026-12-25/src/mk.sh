cd /home/claude/work
D=/home/claude/mohtawa-studio-media/2026-12-25/src
python3 makereel.py "خطأ وصح" $D/r2.txt $D/raw_r2.mp4
python3 makereel.py "محادثة" $D/r3.txt $D/raw_r3.mp4
python3 makereel.py "قائمة تتكشّف" $D/r5.txt $D/raw_r5.mp4
python3 makereel.py "قائمة تتكشّف" $D/r6.txt $D/raw_r6.mp4
python3 makecar.py "كابشن كامل في 5 دقائق" "خطوات" "كلاسيك" $D/c1.txt $D/car1
python3 makecar.py "أخطاء في الرد على التعليقات" "أخطاء" "أسود ونص فقط" $D/c2.txt $D/car2
python3 makecar.py "5 أفكار كاروسيل تنحفظ" "نصائح" "ملاحظات" $D/c3.txt $D/car3
python3 makecar.py "100 هوك على مجالك" "خطوات" "أبيض ونص فقط" $D/c4.txt $D/car4
python3 reccar.py "رد على «غالي» بدون خصم" $D/r4pts.txt $D/raw_r4 1
echo ALLDONE
