cd /home/claude/work
D=/home/claude/mohtawa-studio-media/2027-01-03/src
python3 makereel.py "خطأ وصح" $D/r2.txt $D/raw_r2.mp4
python3 makereel.py "محادثة" $D/r3.txt $D/raw_r3.mp4
python3 makereel.py "قائمة تتكشّف" $D/r5.txt $D/raw_r5.mp4
python3 makereel.py "قائمة تتكشّف" $D/r6.txt $D/raw_r6.mp4
python3 makecar.py "خلف الكواليس" "خطوات" "كلاسيك" $D/c1.txt $D/car1
python3 makecar.py "أخطاء في صوت الريل" "أخطاء" "أسود ونص فقط" $D/c2.txt $D/car2
python3 makecar.py "ردود على أرخص" "نصائح" "ملاحظات" $D/c3.txt $D/car3
python3 makecar.py "ريل من صورك" "خطوات" "أبيض ونص فقط" $D/c4.txt $D/car4
python3 reccar.py "متابع جديد؟ خلّه يشوف هذي الأربع" $D/r4pts.txt $D/raw_r4 1
cd $D && python3 recd43.py
echo ALLDONE
