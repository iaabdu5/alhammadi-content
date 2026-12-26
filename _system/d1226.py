exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('خرافة ولا حقيقة؟',ltr('2,000,000'),f'أي بيت بـ2 مليون<br>يعطيك {g("الإقامة الذهبية")}؟','العقار والإقامة الذهبية في أبوظبي',T,fs=150)
A['post-2']=(page(head('١',f'بالقرض {g("يمشي")}؟','الإقامة الذهبية للمستثمر العقاري: 10 سنوات وتشمل الزوجة والعيال')+mythfact('أي عقار قيمته 2 مليون يكفي… حتى لو أغلبه قرض','القرض من بنك وطني مسموح، بس رأس مالك أنت في العقار لازم يكون 2 مليون على الأقل',520)+src('المصدر: دائرة التنمية الاقتصادية – أبوظبي'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'مثال {g("يوضّح")}','المثال من موقع دائرة التنمية الاقتصادية')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('قيمة العقار','درهم','5,000,000')}
{row('أقصى قرض متبقي','درهم','3,000,000')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">رأس مالك</div><div style="font-size:24px;color:{MUTE}">الحد الأدنى</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">2,000,000</div></div></div>'''+src('المصدر: دائرة التنمية الاقتصادية – أبوظبي'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'والأوف {g("بلان")}؟','في أبوظبي الشرط على المدفوع… مب على قيمة العقد بس')+mythfact('تحجز أوف بلان بعربون… وتطلع لك الإقامة','لازم تكون دافع 2 مليون على الأقل للمطور المعتمد لين تاريخ الطلب',520)+src('المصدر: دائرة التنمية الاقتصادية – أبوظبي'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'الأوراق {g("المطلوبة")}')+steps([
 ('عقار مملوك بالكامل','عقد شراء مسجل أو شهادة قيمة الوحدة العقارية'),
 ('عقار مرهون','شهادة قيمة + شهادة بحث إنه ما عليه حجز'),
 ('أوف بلان','عقد مع مطور معتمد + إثبات دفع 2 مليون'),
 ('التقديم','المقيمين عبر بوابة مكتب أبوظبي للمقيمين')],460)+src('المصدر: دائرة التنمية الاقتصادية – أبوظبي — الشروط ممكن تتغير، تأكد قبل التقديم'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'مب القيمة…<br><span style="color:{MAR}">اللي دفعته</span>','الإقامة الذهبية تحسبها على رأس مالك<br>في العقار.','تبي عقار يأهلك للإقامة؟ راسلني','المصدر: دائرة التنمية الاقتصادية – أبوظبي · محتوى توعوي — مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">تدفع زيادة<br>عشان {g("اسم براند")}<br>على عمارتك؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:220px;line-height:1.2;margin-top:30px">+316%</div>
<div style="{H};font-size:54px;line-height:1.5">قفزة قيمة مبيعات الشقق<br>اللي تحمل براند في أبوظبي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">أول 9 شهور من 2026 · CBRE</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 60px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">2,000,000</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">للإقامة الذهبية في أبوظبي…<br>تنحسب من رأس مالك،<br>مب من قيمة القرض</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">دائرة التنمية الاقتصادية</div></div>''',True)
render(A,'outA1226','/mnt/user-data/outputs/2026-12-26a'); shutil.copy('sheet.jpg','sheet_1226a.jpg')

T=True; B={}
B['post-1']=cover('أخبار السوق',f'شقق تحمل<br>{g("اسم براند")} عالمي','أسرع سوق في الإمارات — تقرير CBRE 2026',T)
B['post-2']=(page(head('١',f'كم {g("انباع")}؟','مبيعات الشقق والبيوت اللي تحمل براند في أبوظبي')+bigstat(ltr('12.1+'),'مليار درهم','أول 9 شهور من 2026',600)+note(f'ارتفاع {ltr("316%")} عن نفس الفترة من 2025… وأقوى أداء لأبوظبي في هالفئة.',900)+src('المصادر: CBRE عبر Khaleej Times · Zawya'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'الصورة {g("كاملة")}')+binarqam([(ltr('316%'),'نمو قيمة<br>الصفقات'),(ltr('195%'),'نمو عدد<br>الصفقات'),(ltr('65%'),'زيادة السعر عن<br>غير البراند')],520)+src('المصدر: تقرير CBRE للشقق ذات العلامات التجارية 2026 عبر Zawya — مقارنة بنفس المنطقة'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'وين {g("الجاي")}؟','حوالي 6,850 وحدة براند جديدة بين 2027 و2031')+f'''<div style="position:absolute;right:84px;left:84px;top:600px;{CARD};padding:6px 0">
{row('جزيرة الريم','من المعروض الجاي',ltr('36%'))}
{row('جزيرة الماريه','من المعروض الجاي',ltr('22%'))}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">جزيرة السعديات</div><div style="font-size:24px;color:{MUTE}">من المعروض الجاي</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">13%</div></div></div>'''+src('المصدر: CBRE عبر Khaleej Times'),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · رأيي</b></div>
<div style="{H};font-size:66px;line-height:1.5;margin-top:50px;color:#fff">البراند يرفع السعر…<br>بس اسأل:<br>شو الخدمات اللي<br>بتدفع حقها؟</div>
<div style="font-size:32px;line-height:1.7;color:#F3E6D6;margin-top:36px">شيّك رسوم الخدمات،<br>ومنو بيدير المبنى فعلياً.</div></div>''',5,6),1350)
B['post-6']=closing(6,'سوق يكبر',f'اسم البراند<br><span style="color:{MAR}">له سعره</span>','قبل لا تدفع الزيادة…<br>اعرف شو تشتري.','تفكر في شقة براند؟ راسلني','المصادر: تقرير CBRE للشقق ذات العلامات التجارية 2026 عبر Khaleej Times · Zawya',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">شقق البراند في أبوظبي</div></div>
<img src="file:///home/claude/v3/outB1226/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1226','/mnt/user-data/outputs/2026-12-26b'); shutil.copy('sheet.jpg','sheet_1226b.jpg')
print('ok')
