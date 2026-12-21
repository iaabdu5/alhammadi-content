exec(open('/home/claude/v3/h4.py').read())
QW=f'<div style="position:absolute;right:84px;left:84px;top:470px;display:flex;flex-direction:column;gap:30px">'
T=False; A={}
A['post-1']=cover_dark('فلوسك — الاثنين',ltr('1%'),'تبي تسدد قرضك<br>بدري؟','كم يقدر البنك ياخذ رسوم؟')
A['post-2']=(page(head('١',f'السقف {g("الرسمي")}','رسوم السداد المبكر للقرض السكني')+bigstat(ltr('1%'),'حد أقصى','من المتبقي أو 10 آلاف درهم<br>(أيهم أقل)',560)+note('نفس السقف ينطبق على السداد الجزئي — وتنضاف عليه ضريبة القيمة المضافة.',900)+src('المصادر: دليل قواعد مصرف الإمارات المركزي · Gulf News · dubizzle'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'أمثلة {g("توضيحية")}','المبلغ المتبقي ← أقصى رسوم (قبل الضريبة)')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('متبقي 750,000','درهم','7,500')}
{row('متبقي 1,000,000','درهم','10,000')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">متبقي 2,000,000</div><div style="font-size:24px;color:{MUTE}">درهم — السقف 10 آلاف</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">10,000</div></div></div>'''+src('أمثلة حسابية للتوضيح — حسب سقف المصرف المركزي'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'خرافة {g("شايعة")}')+mythfact('لو سددت بدري… البنك ياخذ الرسوم اللي يبيها','المصرف المركزي حط سقف: '+ltr('1%')+' من المتبقي أو 10 آلاف درهم أيهم أقل — زائد الضريبة',500)+src('المصدر: دليل قواعد مصرف الإمارات المركزي'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'الخطوات')+steps([
 ('طلب كتابي للبنك','إنك تبي تسدد كامل أو جزء'),
 ('اطلب كشف بالمتبقي','مع الرسوم بالتفصيل'),
 ('سدد واطلب إخلاء طرف','رسالة رسمية من البنك'),
 ('فك الرهن','عن العقار بعد السداد الكامل')],520)+src('المصدر: dubizzle — خطوات عامة تختلف شوي من بنك لبنك'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'اعرف<br><span style="color:{MAR}">حقك</span>','السداد المبكر له سقف…<br>لا تدفع أكثر منه.','عندك سؤال عن قرضك؟ راسلني','المصادر: دليل قواعد مصرف الإمارات المركزي · Gulf News · dubizzle — توعية عامة مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">عندك فلوس زيادة…<br>{g("تسدد")} القرض<br>ولا {g("تستثمر")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:210px;line-height:1.2;margin-top:30px">10,000</div>
<div style="{H};font-size:54px;line-height:1.5">درهم… أقصى رسوم سداد مبكر<br>للقرض السكني قبل الضريبة</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مصرف الإمارات المركزي</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">نفس السقف</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">حتى لو سددت جزء من القرض… الرسوم ما تتعدى '''+ltr('1%')+''' أو 10 آلاف</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">مصرف الإمارات المركزي</div></div>''',True)
render(A,'outA1221','/mnt/user-data/outputs/2026-12-21a'); shutil.copy('sheet.jpg','sheet_1221a.jpg')

T=True; B={}
B['post-1']=cover_type('اختبر نفسك','5',f'أسئلة عن {g("أبوظبي")}','تابعت أخبار هالأسبوعين؟ الإجابات في آخر شريحة',T)
B['post-2']=(page(head('١',f'أول {g("سؤالين")}')+QW
 +qcard(1,'كم ارتفاع تل مرعب في ليوا تقريباً؟',['100 م','200 م','أكثر من 300 م'])
 +qcard(2,'كم جنسية استثمرت في عقار أبوظبي أول 9 شهور من 2026؟',['82','121','200'])+'</div>',2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'سؤالين {g("بعد")}')+QW
 +qcard(3,'كم سعر الأساس الجديد في مصرف الإمارات المركزي؟',[ltr('3.9%'),ltr('4.15%'),ltr('5%')])
 +qcard(4,'مهرجان أم الإمارات على الكورنيش لين متى؟',['31 ديسمبر','3 يناير','15 يناير'])+'</div>',3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'السؤال {g("الأخير")}')+f'<div style="position:absolute;right:84px;left:84px;top:470px">'
 +qcard(5,'أطول بريك متوقع في إجازات 2027؟',['عيد الفطر','عيد الأضحى','عيد الاتحاد'])+'</div>'+note('جاوبت؟ اسحب للشريحة الجاية وشوف الإجابات',760),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:250px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">الإجابات</b></div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:22px;font-size:36px;line-height:1.5">
<div><b style="color:{GOLD[3]}">السؤال ١</b>: ج) أكثر من 300 م</div><div><b style="color:{GOLD[3]}">السؤال ٢</b>: ب) 121 جنسية</div><div><b style="color:{GOLD[3]}">السؤال ٣</b>: ب) {ltr('4.15%')}</div><div><b style="color:{GOLD[3]}">السؤال ٤</b>: ب) 3 يناير 2027</div><div><b style="color:{GOLD[3]}">السؤال ٥</b>: أ) عيد الفطر</div></div></div>
<div style="position:absolute;right:84px;left:84px;bottom:125px;font-size:19px;color:{GOLD[4]}">المصادر: Khaleej Times · Visit Abu Dhabi · مصرف الإمارات المركزي · المكتب الإعلامي لأبوظبي · Gulf News</div>''',5,6),1350)
B['post-6']=closing(6,'كم جبت؟',f'5 من 5؟<br><span style="color:{MAR}">اكتبها</span>','اكتب نتيجتك في التعليقات…<br>وتحدّى ربعك.','منشن واحد يحسب نفسه يعرف كل شي','المصادر: Khaleej Times · Visit Abu Dhabi · مصرف الإمارات المركزي · المكتب الإعلامي لأبوظبي · Gulf News',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">اختبر نفسك: 5 أسئلة</div></div>
<img src="file:///home/claude/v3/outB1221/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1221','/mnt/user-data/outputs/2026-12-21b'); shutil.copy('sheet.jpg','sheet_1221b.jpg')
print('ok')
