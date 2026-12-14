exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('فلوسك — الاثنين',ltr('4.15%'),f'الفايدة {g("ارتفعت")}…<br>شو يعني لقرضك؟','قرار المصرف المركزي — 10 ديسمبر',T,fs=170)
A['post-2']=dstat(2,'١',ltr('+0.25%'),f'من {ltr("3.9%")} إلى {ltr("4.15%")}','المصرف المركزي رفع سعر الأساس بعد قرار<br>الفيدرالي الأمريكي — ومن الخميس 10 ديسمبر.','المصادر: مصرف الإمارات المركزي · The National · Gulf News')
A['post-3']=(page(head('٢',f'ليش {g("نتأثر")}؟')+stack([
 item('scale','الدرهم مربوط بالدولار','عشان كذا المركزي يمشي مع قرارات الفيدرالي'),
 item('up','الفيدرالي رفع','وأشّر لزيادات ثانية السنة الجاية'),
 item('cal','قروض المتغير','تتأثر في تاريخ المراجعة المكتوب في عقدك — مب فوراً')],540)+src('المصادر: The National · Khaleej Times'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'مثال {g("توضيحي")}','قرض مليون درهم على 25 سنة — متغير')+f'''<div style="position:absolute;right:84px;left:84px;top:580px;{CARD};padding:6px 0">
{row('قبل',ltr('5.7%')+' — مثال','6,261')}
{row('بعد '+ltr('+0.25%'),ltr('5.95%')+' — مثال','6,412')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">الفرق الشهري</div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">≈ 151</div></div></div>'''+note('القسط الشهري بالدرهم تقريباً. أرقام للتوضيح فقط — مب عرض بنك.',1010),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'شو {g("تسوي")}؟')+mythfact('قرضي ثابت… يعني ما يتأثر أبداً','الثابت ما يتأثر لين تخلص فترة التثبيت — بعدها يتحول لمتغير ويمشي مع السوق. اعرف متى تخلص فترتك',500)+src('توعية عامة'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'اعرف<br><span style="color:{MAR}">تاريخك</span>','تاريخ مراجعة قرضك…<br>أهم من الخبر نفسه.','قرضك ثابت ولا متغير؟','المصادر: مصرف الإمارات المركزي · The National · Gulf News · Khaleej Times · محتوى توعوي — مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:76px;line-height:1.5;margin-top:44px;color:{INK}">الفايدة ارتفعت…<br>بتأجل قرار<br>{g("الشراء")} ولا لا؟</div></div>''',True)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:220px;line-height:1.2;margin-top:30px">4.15%</div>
<div style="{H};font-size:54px;line-height:1.5">سعر الأساس الجديد في مصرف الإمارات المركزي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">من 10 ديسمبر 2026</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">مب فوراً</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">قرضك المتغير يتأثر في تاريخ المراجعة المكتوب في عقدك</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times</div></div>''',False)
render(A,'outA1214','/mnt/user-data/outputs/2026-12-14a'); shutil.copy('sheet.jpg','sheet_1214a.jpg')

T=True; B={}
B['post-1']=cover('خطط من الحين',f'إجازات {g("2027")}<br>في الإمارات','التواريخ المتوقعة — حسب رؤية الهلال',T,tot=5)
B['post-2']=(page(head('١',f'النص الأول من {g("السنة")}')+timeline([
 ('1 يناير','رأس السنة — الجمعة (عطلة 3 أيام مع الويكند)'),
 ('9 مارس','عيد الفطر — 3 أيام، أو 4 لو رمضان 30 يوم'),
 ('15–18 مايو','يوم عرفة وعيد الأضحى — 4 أيام')],520),2,5,1350,T),1350)
B['post-3']=(page(head('٢',f'النص الثاني من {g("السنة")}')+timeline([
 ('6 يونيو','رأس السنة الهجرية — الأحد'),
 ('14 أغسطس','المولد النبوي — السبت'),
 ('2–3 ديسمبر','عيد الاتحاد — 4 أيام مع الويكند')],520)+note('السنة الهجرية والمولد متوقع يجون في الويكند.',1030),3,5,1350,T,**SK3),1350)
B['post-4']=dstat(4,'٣','6','أيام إجازة متواصلة','أطول بريك متوقع: عيد الفطر<br>لو رمضان كمّل 30 يوم.','المصادر: Gulf News · Khaleej Times · قرار مجلس الوزراء 27/2024',tot=5)
B['post-5']=closing(5,'خطط من الحين',f'وين<br><span style="color:{MAR}">بتسافر؟</span>','التواريخ الإسلامية حسب رؤية الهلال…<br>وتتأكد رسمياً قبلها.','منشن اللي بتسافر معاه','المصادر: Gulf News · Khaleej Times · قرار مجلس الوزراء 27/2024 — تواريخ متوقعة',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">إجازات 2027 في الإمارات</div></div>
<img src="file:///home/claude/v3/outB1214/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1214','/mnt/user-data/outputs/2026-12-14b'); shutil.copy('sheet.jpg','sheet_1214b.jpg')
print('ok')
