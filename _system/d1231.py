exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('دليل المشتري — الخميس','5',f'بنود لازم تقراها<br>في {g("عقد الشراء")}','قبل لا توقّع على أي عقد عقاري',T)
A['post-2']=(page(head('١',f'أول شي: {g("التسجيل")}','في أبوظبي، عقود بيع العقار تحت الإنشاء لازم تتسجل في السجل العقاري المبدئي')+note('تأكد إن عقدك مسجّل رسمياً… مب بس ورقة موقّعة بينك وبين المطور.',620)+src('المصدر: Chambers Real Estate Guide 2025'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'البنود {g("الخمسة")}')+steps([
 ('موعد التسليم','ومتى يعتبر المطور متأخر؟'),
 ('جدول الدفعات','كل دفعة مربوطة بتاريخ ولا بنسبة إنجاز؟'),
 ('رسوم الخدمات','تقدير السنة الأولى وكيف تتغير'),
 ('الإلغاء والاسترداد','شو يصير لو أنت أو المطور انسحب؟'),
 ('العيوب بعد التسليم','منو يصلحها وإلى متى؟')],420)+src('محتوى توعوي — مب استشارة قانونية'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'المواصفات {g("مكتوبة")}؟','اللي ما ينكتب في العقد… صعب تطالب فيه')+mythfact('البروشور والفيديو يكفون كإثبات للمواصفات','المرجع هو العقد وملاحقه… اطلب المواصفات والمساحة تكون مكتوبة فيه',520)+src('محتوى توعوي — مب استشارة قانونية'),4,6,1350,T),1350)
A['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · نصيحتي</b></div>
<div style="{H};font-size:70px;line-height:1.45;margin-top:50px;color:#fff">لا توقّع<br>في نفس اليوم.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">خذ نسخة من العقد البيت،<br>اقراها على راحتك،<br>واسأل عن أي بند مب واضح.</div></div>''',5,6),1350)
A['post-6']=closing(6,'الخلاصة',f'العقد هو<br><span style="color:{MAR}">حمايتك</span>','اقراه كامل…<br>قبل لا تدفع أي شي.','تبي أحد يراجع العقد معاك؟ راسلني','المصدر: Chambers Real Estate Guide 2025 · محتوى توعوي — مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:72px;line-height:1.5;margin-top:44px;color:{INK}">شو أمنيتك<br>{g("العقارية")}<br>في 2027؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div style="{H};font-size:230px;line-height:1.2;margin-top:30px">5</div>
<div style="{H};font-size:54px;line-height:1.5">بنود لازم تقراها<br>قبل توقيع عقد الشراء</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">التفاصيل في بوست اليوم</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:96px;line-height:1.2;color:{MAR}">مسجّل؟</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">عقود البيع على الخارطة في أبوظبي<br>لازم تتسجل في<br>السجل العقاري المبدئي</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Chambers Real Estate Guide</div></div>''',True)
render(A,'outA1231','/mnt/user-data/outputs/2026-12-31a'); shutil.copy('sheet.jpg','sheet_1231a.jpg')

T=True; B={}
B['post-1']=cover_dark('سنة جديدة','2027',f'سنة بيتك؟<br>ابدأها صح','3 خطوات بسيطة لو ناوي تشتري هالسنة',tot=5)
B['post-2']=(page(head('١',f'حدد {g("ميزانيتك")}','قبل لا تشوف أي إعلان')+stack([
 item('scale','كم المقدم اللي عندك؟','وكم تقدر تدفع شهرياً براحة'),
 item('alert','لا تنسى الرسوم','التسجيل والوسيط والتمويل… فوق السعر'),
 item('key','خل لك هامش','للطوارئ أو لفرق تقييم البنك')],540)+src('محتوى توعوي — مب استشارة مالية'),2,5,1350,T),1350)
B['post-3']=(page(head('٢',f'جهّز {g("تمويلك")}','الموافقة المبدئية تعرّفك حدودك قبل لا تفاوض')+mythfact('أدور البيت أول… والتمويل بعدين','اعرف كم البنك بيمولك أول… عشان تدور في حدود ميزانيتك',540)+src('محتوى توعوي — مب استشارة مالية'),3,5,1350,T),1350)
B['post-4']=(page(head('٣',f'تابع {g("السوق")}','اعرف الأسعار والإيجارات في المنطقة اللي تبيها')+steps([
 ('اختر منطقتين أو ثلاث','لا تشتت نفسك في كل أبوظبي'),
 ('قارن الأسعار والإيجارات','من مصادر موثوقة مثل مركز أبوظبي العقاري'),
 ('عاين أكثر من وحدة','قبل لا تحب أول بيت تشوفه')],500)+src('محتوى توعوي — مب استشارة مالية'),4,5,1350,T),1350)
B['post-5']=closing(5,'كل عام وأنتم بخير',f'2027<br><span style="color:{MAR}">سنة الإنجاز</span>','أي خطوة بتبدأ فيها؟<br>قول لي في التعليقات.','تبي تبدأ رحلة بيتك؟ راسلني','محتوى توعوي — مب استشارة مالية',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">2027… سنة بيتك؟</div></div>
<img src="file:///home/claude/v3/outB1231/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1231','/mnt/user-data/outputs/2026-12-31b'); shutil.copy('sheet.jpg','sheet_1231b.jpg')
print('ok')
