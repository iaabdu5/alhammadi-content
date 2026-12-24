exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('منطقة الأسبوع','ياس',f'جزيرة الترفيه…<br>وصارت {g("للسكن")}','الإيجارات · الموقع · شو قريب',T,fs=230)
A['post-2']=(page(head('١',f'كم {g("الإيجار")}؟','متوسط الإيجار السنوي في جزيرة ياس')+f'''<div style="position:absolute;right:84px;left:84px;top:580px;{CARD};padding:6px 0">
{row('غرفة وصالة','درهم سنوياً','90,800')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">غرفتين وصالة</div><div style="font-size:24px;color:{MUTE}">درهم سنوياً</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">134,900</div></div></div>'''+note('متوسطات للمنطقة… مب سعر وحدة معيّنة.',900)+src('المصدر: بيانات مركز أبوظبي العقاري عبر Engel & Völkers'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'شو {g("حولك")}؟','وجهة الترفيه الأكبر في أبوظبي')+stack([
 item('up','فيراري وورلد · وارنر براذرز','وياس ووترورلد وسي وورلد'),
 item('build','حلبة مرسى ياس','وقاعة الاتحاد أرينا'),
 item('tag','ياس باي على البحر','ممشى ومطاعم وفنادق')],560)+src('المصدر: المكتب الإعلامي لأبوظبي'),3,6,1350,T),1350)
A['post-4']=dstat(4,'٣',ltr('12+'),'مليار درهم','استثمارات جديدة تخطط لها ميرال في ياس<br>خلال 5 سنوات: ألعاب وفنادق وتطوير.','المصادر: Gulf News · المكتب الإعلامي لأبوظبي')
A['post-5']=(page(head('٤',f'التنقل {g("أسهل")}')+timeline([
 ('شارع الشيخ خليفة','يربط ياس بالمدينة والسعديات'),
 ('محطة قطار الاتحاد','في مدينة محمد بن زايد'),
 ('باص ياس إكسبريس','اتفاقية لربط المحطة بالجزيرة مجاناً')],520)+src('المصادر: وام · Khaleej Times · The National'),5,6,1350,T),1350)
A['post-6']=closing(6,'تدور بيت؟',f'ياس<br><span style="color:{MAR}">تنتظرك</span>','ترفيه وبحر…<br>وتنقل أسهل.','تدور شقة في ياس؟ راسلني','المصادر: مركز أبوظبي العقاري عبر Engel & Völkers · المكتب الإعلامي لأبوظبي · Gulf News · وام — متوسطات للمنطقة',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:78px;line-height:1.5;margin-top:44px;color:{INK}">جزيرة ياس…<br>{g("للسكن")}<br>ولا {g("للاستثمار")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px">134,900</div>
<div style="{H};font-size:54px;line-height:1.5">درهم… متوسط إيجار غرفتين<br>سنوياً في جزيرة ياس</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">بيانات مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">7,000 سنة</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">من تاريخ البعير… في معرض جديد بمتحف زايد الوطني</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Gulf News · Khaleej Times</div></div>''',True)
render(A,'outA1224','/mnt/user-data/outputs/2026-12-24a'); shutil.copy('sheet.jpg','sheet_1224a.jpg')

T=True; B={}
B['post-1']=cover('وجهة أبوظبي',f'7,000 سنة<br>من تاريخ {g("البعير")}','معرض جديد في متحف زايد الوطني',T,tot=5)
B['post-2']=(page(head('١',f'شو {g("المعرض")}؟','مسارات عبر الزمن: الإبل في المجتمع والتجارة والفن')+timeline([
 ('3 ديسمبر 2026','افتتاح أول معرض مؤقت في المتحف'),
 ('أول مرة','أول معرض في العالم يغطي أكثر من 7,000 سنة من تاريخ الإبل'),
 ('مع ذكرى','السنة الأولى على افتتاح المتحف')],540)+src('المصادر: Gulf News · Khaleej Times'),2,5,1350,T),1350)
B['post-3']=(page(head('٢',f'شو {g("بتشوف")}؟')+stack([
 item('search','بقايا إبل برية قديمة','عاشت في الإمارات قبل آلاف السنين'),
 item('build','قطع أثرية','معارة من متحف التاريخ الطبيعي وهيئة دبي للثقافة'),
 item('key','برنامج للعايلة','ورش وجولات وأنشطة للصغار')],560)+src('المصادر: The National · Khaleej Times'),3,5,1350,T),1350)
B['post-4']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">تعرف؟</b></div>
<div style="{H};font-size:64px;line-height:1.5;margin-top:50px;color:#fff">نوع من الإبل البرية<br>عاش في الإمارات…<br>والمتحف يشتغل على<br>تسميته علمياً.</div></div>
<div style="position:absolute;right:84px;left:84px;bottom:125px;font-size:19px;color:{GOLD[4]}">المصادر: Gulf News · Khaleej Times</div>''',4,5),1350)
B['post-5']=closing(5,'ويكند ثقافي',f'السعديات<br><span style="color:{MAR}">تناديك</span>','قصة البعير…<br>من البر لقلب الثقافة الإماراتية.','منشن اللي بتروح معاه','المصادر: Gulf News · Khaleej Times · The National · وام',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">معرض البعير في متحف زايد</div></div>
<img src="file:///home/claude/v3/outB1224/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1224','/mnt/user-data/outputs/2026-12-24b'); shutil.copy('sheet.jpg','sheet_1224b.jpg')
print('ok')
