exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover('دليل المشتري — الخميس',f'تشتري عقار<br>من {g("مزاد")}؟','خطوات مزادات دائرة القضاء في أبوظبي',T)
A['post-2']=(page(head('١',f'من وين {g("تبدأ")}؟')+stack([
 item('search','تطبيق مزادات دائرة القضاء','التطبيق الرسمي — عقارات وسيارات ولوحات ومنقولات'),
 item('key','حساب موثّق','بالهوية الرقمية UAE PASS أو حساب يتحقق منه الفريق المختص'),
 item('build','مين يقدر يشارك؟','المواطنين — وغيرهم في العقارات اللي يسمح القانون بتملّكها')],560)+src('المصدر: الموقع الرسمي لدائرة القضاء – أبوظبي'),2,6,1350,T),1350)
A['post-3']=dstat(3,'٢','20%','على الأقل من السعر الأساسي','هذا مبلغ التأمين اللي تودعه قبل لا تزايد —<br>بطاقة أو تحويل بنكي أو شيك.','المصادر: دائرة القضاء – أبوظبي · Khaleej Times')
A['post-4']=(page(head('٣',f'لو {g("رسى")} عليك المزاد')+steps([
 ('زايد من التطبيق','مباشرة أو بخيارات المزايدة التلقائية'),
 ('ادفع الباقي خلال 10 أيام','كحد أقصى من تاريخ رسو المزاد'),
 ('التسجيل باسمك','بعد استكمال الإجراءات القانونية في الدائرة')],520)+src('المصدر: دائرة القضاء – أبوظبي · App Store'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'قبل لا {g("تزايد")}')+stack([
 item('alert','المواعيد ممكن تتغير','الدائرة غير مسؤولة عن تغيير موعد المزاد أو سحب أي عقار'),
 item('search','اعرف العقار زين','شوف الموقع والحالة والسعر بالسوق قبل لا تحدد سقفك'),
 item('scale','حط سقف وتقيّد فيه','حماس المزاد ممكن يخليك تدفع أكثر من القيمة')],520)+src('المصدر: دائرة القضاء – أبوظبي · النقطتين الأخيرتين نصيحة عامة'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'مزاد؟<br><span style="color:{MAR}">بخطة</span>','فرصة لعقار بسعر مختلف…<br>بس اعرف القوانين قبل.','تبي مساعدة تقيّم عقار في مزاد؟ راسلني','المصادر: الموقع الرسمي لدائرة القضاء – أبوظبي · Khaleej Times · محتوى توعوي — مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:78px;line-height:1.5;margin-top:44px;color:{INK}">لو لقيت عقار<br>في {g("مزاد")}…<br>تدخل ولا تخاف؟</div></div>''',False)
A['story-2']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('رقم اليوم')}</div>
<div dir="ltr" style="{H};font-size:240px;line-height:1.2;margin-top:30px;color:{MAR}">20%</div>
<div style="{H};font-size:56px;line-height:1.5;color:{INK}">تأمين المشاركة في مزاد عقارات دائرة القضاء — على الأقل</div>
<div style="font-size:30px;color:{MUTE};margin-top:18px">دائرة القضاء – أبوظبي</div></div>''',True)
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">10 أيام</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">مهلتك القصوى تدفع باقي المبلغ بعد ما يرسى عليك المزاد</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">دائرة القضاء – أبوظبي</div></div>''',False)
render(A,'outA1210','/mnt/user-data/outputs/2026-12-10a'); shutil.copy('sheet.jpg','sheet_1210a.jpg')

T=True; B={}
B['post-1']=cover_split('اختبر نفسك','5 أسئلة',f'شكثر تابعت<br>أخبار أبوظبي هالأسبوع؟','الإجابات في آخر شريحة',T)
B['post-2']=(page(head('١',f'أول {g("سؤالين")}')+f'<div style="position:absolute;right:84px;left:84px;top:470px;display:flex;flex-direction:column;gap:30px">'
 +qcard(1,'كم سعر تذكرة جوجنهايم أبوظبي؟',['50 درهم','70 درهم','120 درهم'])
 +qcard(2,'وين يقام مهرجان ليوا الدولي؟',['تل مرعب','الوثبة','جزيرة ياس'])+'</div>',2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'سؤالين {g("بعد")}')+f'<div style="position:absolute;right:84px;left:84px;top:470px;display:flex;flex-direction:column;gap:30px">'
 +qcard(3,'وين يقام مؤتمر الأمم المتحدة للمياه 2026؟',['أدنيك أبوظبي','جزيرة الماريه','السعديات'])
 +qcard(4,'كم سعر الأساس في مصرف الإمارات المركزي؟',[ltr('2.5%'),ltr('3.9%'),ltr('5%')])+'</div>',3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'السؤال {g("الأخير")}')+f'<div style="position:absolute;right:84px;left:84px;top:470px">'
 +qcard(5,'أسبوع أبوظبي للمال هالسنة… أي دورة؟',['الثالثة','الخامسة','العاشرة'])+'</div>'+note('جاوبت؟ اسحب للشريحة الجاية وشوف الإجابات 👈'.replace(' 👈',''),760),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:250px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">الإجابات</b></div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:22px;font-size:36px;line-height:1.5">
<div><b style="color:{GOLD[3]}">السؤال ١</b> — ب) 70 درهم</div><div><b style="color:{GOLD[3]}">السؤال ٢</b> — أ) تل مرعب</div><div><b style="color:{GOLD[3]}">السؤال ٣</b> — أ) أدنيك أبوظبي</div><div><b style="color:{GOLD[3]}">السؤال ٤</b> — ب) {ltr('3.9%')}</div><div><b style="color:{GOLD[3]}">السؤال ٥</b> — ب) الخامسة</div></div></div>
<div style="position:absolute;right:84px;left:84px;bottom:125px;font-size:19px;color:{GOLD[4]}">المصادر: Gulf News · Khaleej Times · مصرف الإمارات المركزي · المكتب الإعلامي لأبوظبي · TradeArabia</div>''',5,6),1350)
B['post-6']=closing(6,'كم جبت؟',f'5 من 5؟<br><span style="color:{MAR}">اكتبها</span>','اكتب نتيجتك في التعليقات…<br>وتحدّى ربعك.','منشن واحد يحسب نفسه يعرف كل شي','المصادر: Gulf News · Khaleej Times · مصرف الإمارات المركزي · المكتب الإعلامي لأبوظبي · TradeArabia',T)
B['story-4']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">بوست جديد</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px">اختبر نفسك: 5 أسئلة</div></div>
<img src="file:///home/claude/v3/outB1210/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(0,0,0,.3)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:#fff">{ic('arrowd','#fff',40,1.8)}البوست في البروفايل</div>''')
render(B,'outB1210','/mnt/user-data/outputs/2026-12-10b'); shutil.copy('sheet.jpg','sheet_1210b.jpg')
print('ok')
