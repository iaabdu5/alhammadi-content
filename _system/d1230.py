exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('خرافة ولا حقيقة؟',ltr('99'),f'سنة انتفاع…<br>يعني {g("تملّكت")}؟','تملك حر ولا انتفاع ولا مساطحة؟',T,fs=170)
A['post-2']=(page(head('١',f'الخرافة {g("الشائعة")}','في الإمارات خمس أنواع رئيسية لحقوق العقار')+mythfact('حق الانتفاع والمساطحة نفس التملك الحر','التملك الحر ملكية كاملة بدون مدة… الانتفاع والمساطحة حقوق لمدة يحددها العقد',520)+src('المصدر: Chambers Real Estate Guide (DLA Piper)'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'الفرق {g("ببساطة")}')+stack([
 item('key','التملك الحر','ملكية كاملة للعقار بدون مدة'),
 item('cal','حق الانتفاع','تسكن أو تأجر وتاخذ الدخل… لمدة محددة'),
 item('build','المساطحة','حق تبني على أرض غيرك وتنتفع بالمبنى لمدة')],520)+src('المصادر: Chambers · Al Tamimi & Co.'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'حقيقة {g("تفيدك")}','حسب قانون أبوظبي العقاري المعدّل في 2019')+bigstat(ltr('10+'),'سنوات','مدة الحق',560)+note('إذا حق الانتفاع أو المساطحة أكثر من 10 سنوات، تقدر تتصرف فيه وترهنه بدون موافقة المالك.',860)+src('المصدر: البوابة الرسمية لحكومة الإمارات u.ae'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'قبل لا {g("تشتري")}','المدة اليوم حسب العقد والتسجيل')+steps([
 ('نوع الحق','تملك حر ولا انتفاع ولا مساطحة؟ شوفه في العقد'),
 ('المدة الباقية','كم سنة باقية فعلياً على الحق؟'),
 ('التسجيل','الحق لازم يكون مسجل عشان يكون نافذ'),
 ('التجديد','هل فيه بند تجديد؟ وبأي شروط؟')],500)+src('المصادر: Chambers 2026 · UAE Expert Hub — محتوى توعوي مب استشارة قانونية'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'اقرأ نوع الحق<br><span style="color:{MAR}">قبل السعر</span>','نفس الشقة… بس حقك فيها يفرق.','تبي تتأكد من نوع الملكية؟ راسلني','المصادر: Chambers · Al Tamimi & Co. · u.ae — محتوى توعوي مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:72px;line-height:1.5;margin-top:44px;color:{INK}">شو توقعك<br>لسوق العقار<br>في {g("2027")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px">171.26</div>
<div style="{H};font-size:54px;line-height:1.5">مليار درهم صفقات عقارية<br>في أبوظبي خلال 9 شهور</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">2026 · مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">10+</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">حق انتفاع أكثر من 10 سنوات؟<br>تقدر ترهنه وتتصرف فيه<br>بدون موافقة المالك</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">u.ae</div></div>''',True)
render(A,'outA1230','/mnt/user-data/outputs/2026-12-30a'); shutil.copy('sheet.jpg','sheet_1230a.jpg')

T=True; B={}
B['post-1']=cover('حصاد 2026',f'سنة عقار أبوظبي<br>{g("بالأرقام")}','أرقام مركز أبوظبي العقاري',T)
B['post-2']=(page(head('١',f'قيمة {g("الصفقات")}','أول 9 شهور من 2026')+bigstat(ltr('171.26'),'مليار درهم','قيمة الصفقات العقارية',560)+note(f'ارتفاع {ltr("76.1%")} عن نفس الفترة من 2025، في {ltr("38,483")} صفقة.',860)+src('المصدر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي · Arab News'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'السوق {g("يكبر")}','أول 9 شهور من 2026')+binarqam([(ltr('17.22'),'مليار درهم استثمار<br>أجنبي مباشر'),('54','مشروع تطوير<br>جديد'),(ltr('3,677'),'رخصة لمهنيين<br>عقاريين')],540)+src('المصدر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'السنة {g("بالتسلسل")}')+timeline([
 ('النصف الأول','صفقات بقيمة 117 مليار درهم'),
 ('أول 9 شهور','171.26 مليار درهم'),
 ('نوفمبر','مبيعات بقيمة 12.50 مليار درهم')],560)+src('المصادر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي · Zawya'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'الشفافية {g("تتحسن")}','مؤشر JLL العالمي للشفافية العقارية 2026')+bigstat('33','عالمياً','ترتيب أبوظبي',560)+note('تقدمت 8 مراكز… أكبر تحسن بين كل الأسواق في المؤشر.',860)+src('المصادر: المكتب الإعلامي لأبوظبي · Arab News'),5,6,1350,T),1350)
B['post-6']=closing(6,'حصاد 2026',f'شو تتوقع<br><span style="color:{MAR}">لـ2027؟</span>','قول توقعك في التعليقات…<br>ونرجع نشوف آخر السنة.','تبي تدخل السوق في 2027؟ راسلني','المصادر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي · Arab News · Zawya',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">حصاد 2026 بالأرقام</div></div>
<img src="file:///home/claude/v3/outB1230/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1230','/mnt/user-data/outputs/2026-12-30b'); shutil.copy('sheet.jpg','sheet_1230b.jpg')
print('ok')
