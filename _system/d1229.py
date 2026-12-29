exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_dark('منطقة الأسبوع — الثلاثاء',ltr('3–6'),f'غرف… فلل فاي الريمان<br>في الشامخة','دليل المنطقة: الموقع والخدمات والعائد')
A['post-2']=(page(head('١',f'وين {g("بالضبط")}؟','مجتمع فاي الريمان من الدار — ضمن الريمان ٢ في الشامخة')+stack([
 item('search','الشامخة','منطقة سكنية في ضواحي أبوظبي'),
 item('send','شارع الشيخ محمد بن زايد','الشامخة محاذية له من جهة الشمال الشرقي'),
 item('build','قريبة من مصفح','المنطقة الصناعية ومراكز الخدمات')],540)+src('المصادر: الدار · Property Finder · LuxHabitat'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'شو {g("فيه")}؟','خدمات المجتمع حسب صفحة المشروع')+stack([
 item('key','فلل من 3 لين 6 غرف','تصاميم قابلة للتخصيص'),
 item('cal','مسجد ومدرسة','ومحلات تجارية داخل المجتمع'),
 item('up','للعايلة','ملاعب أطفال ومساحات خضراء')],540)+src('المصادر: Property Finder · LuxHabitat'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'العائد في {g("الشامخة")}','عائد إيجار إجمالي — الربع الثالث 2026')+binarqam([(ltr('5.5%'),'الفلل'),(ltr('7.2%'),'الشقق')],560)+src('المصدر: تقرير بيوت للربع الثالث 2026 — مبني على أسعار معروضة مب صفقات فعلية'),4,6,1350,T),1350)
A['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · رأيي</b></div>
<div style="{H};font-size:66px;line-height:1.5;margin-top:50px;color:#fff">تناسب العايلة<br>اللي تبي مساحة<br>وفيلا جديدة.</div>
<div style="font-size:32px;line-height:1.7;color:#F3E6D6;margin-top:36px">احسب مشوارك اليومي للدوام،<br>وزورها وقت الزحمة قبل تقرر.</div></div>''',5,6),1350)
A['post-6']=closing(6,'منطقة الأسبوع',f'الشامخة<br><span style="color:{MAR}">فاي الريمان</span>','فلل عائلية في ضواحي أبوظبي…<br>بعيد عن زحمة المدينة.','تدور فيلا في الشامخة؟ راسلني','المصادر: الدار · Property Finder · LuxHabitat · تقرير بيوت للربع الثالث 2026 — معلومات عامة عن المنطقة',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:72px;line-height:1.5;margin-top:44px;color:{INK}">فيلا في الضواحي…<br>ولا شقة<br>في {g("المدينة")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">7.2%</div>
<div style="{H};font-size:54px;line-height:1.5">عائد إيجار الشقق<br>في الشامخة</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">الربع الثالث 2026 · بيوت</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">3–6</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">فلل فاي الريمان في الشامخة<br>من 3 لين 6 غرف…<br>وتصاميمها قابلة للتخصيص</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Property Finder · LuxHabitat</div></div>''',True)
render(A,'outA1229','/mnt/user-data/outputs/2026-12-29a'); shutil.copy('sheet.jpg','sheet_1229a.jpg')

T=True; B={}
B['post-1']=cover_type('اختبر نفسك','5',f'أسئلة من محتوى<br>{g("هالأسبوع")}','الإجابات في آخر شريحة',T)
W=lambda a,b: f'<div style="position:absolute;right:84px;left:84px;top:470px;display:flex;flex-direction:column;gap:30px">{a}{b}</div>'
B['post-2']=(page(head('١',f'أول {g("سؤالين")}')+W(qcard(1,'كم مساحة أراضي الأسرة المتجاورة للأب وولدين؟',[ltr('1,800'),ltr('2,340'),ltr('3,000')]),qcard(2,'كم دقيقة ألعاب نارية في مهرجان الشيخ زايد ليلة رأس السنة؟',['30','50','70'])),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'سؤالين {g("بعد")}')+W(qcard(3,'الإقامة الذهبية العقارية في أبوظبي تحتاج رأس مال كم؟',['مليون','2 مليون','5 ملايين']),qcard(4,'كم ارتفعت قيمة مبيعات شقق البراند في أبوظبي؟',[ltr('65%'),ltr('195%'),ltr('316%')])),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'السؤال {g("الأخير")}')+f'<div style="position:absolute;right:84px;left:84px;top:470px">'+qcard(5,'وين كان أعلى عائد إيجار للفلل في الربع الثالث 2026؟',['السعديات','الظفرة','الريم'])+'</div>'+note('جاوبت؟ اسحب للشريحة الجاية وشوف الإجابات',760),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:250px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">الإجابات</b></div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:22px;font-size:36px;line-height:1.5">
<div><b style="color:{GOLD[3]}">السؤال ١</b> — ب) {ltr('2,340')} متر مربع</div><div><b style="color:{GOLD[3]}">السؤال ٢</b> — ج) 70 دقيقة</div><div><b style="color:{GOLD[3]}">السؤال ٣</b> — ب) 2 مليون درهم</div><div><b style="color:{GOLD[3]}">السؤال ٤</b> — ج) {ltr('316%')}</div><div><b style="color:{GOLD[3]}">السؤال ٥</b> — ب) الظفرة</div></div></div>
<div style="position:absolute;right:84px;left:84px;bottom:125px;font-size:19px;color:{GOLD[4]}">المصادر: هيئة أبوظبي للإسكان عبر Gulf News · Gulf News · دائرة التنمية الاقتصادية · CBRE · بيوت</div>''',5,6),1350)
B['post-6']=closing(6,'كم جبت؟',f'5 من 5؟<br><span style="color:{MAR}">اكتبها</span>','اكتب نتيجتك في التعليقات…<br>وتحدّى ربعك.','منشن واحد يحسب نفسه يعرف كل شي','المصادر: هيئة أبوظبي للإسكان عبر Gulf News · Gulf News · دائرة التنمية الاقتصادية · CBRE · بيوت',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">اختبر نفسك… 5 أسئلة</div></div>
<img src="file:///home/claude/v3/outB1229/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1229','/mnt/user-data/outputs/2026-12-29b'); shutil.copy('sheet.jpg','sheet_1229b.jpg')
print('ok')
