exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_dark('منطقة الأسبوع','السعديات',f'جزيرة الثقافة<br>والبحر','الإيجارات · الموقع · شو قريب')
A['post-2']=(page(head('١',f'وين {g("السعديات")}؟')+stack([
 item('build','جزيرة جنب قلب المدينة','على البحر — شواطئ ومنتجعات'),
 item('send','شارع الشيخ خليفة بن زايد','يربطك بالمدينة وجزيرة ياس'),
 item('key','منطقة تملّك حر','سكن فاخر — شقق وفلل')],560)+src('توعية عامة'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'كم {g("الإيجار")}؟','متوسط إيجار غرفتين سنوياً — مقارنة')+f'''<div style="position:absolute;right:84px;left:84px;top:580px;{CARD};padding:6px 0">
{row('جزيرة الريم','درهم سنوياً','104,100')}
{row('جزيرة ياس','درهم سنوياً','134,900')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">السعديات</div><div style="font-size:24px;color:{MUTE}">درهم سنوياً</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">142,700</div></div></div>'''+note('متوسطات للمنطقة — مب سعر وحدة معيّنة.',1050)+src('المصدر: بيانات مركز أبوظبي العقاري عبر Engel & Völkers'),3,6,1350,T),1350)
A['post-4']=dstat(4,'٣','5','متاحف في المنطقة الثقافية','اللوفر · متحف زايد الوطني · التاريخ الطبيعي<br>teamLab Phenomena · وغوغنهايم أبوظبي.','المصادر: المكتب الإعلامي لأبوظبي · The National')
A['post-5']=(page(head('٤',f'شو {g("قريب")} منك؟')+stack([
 item('search','المنطقة الثقافية','متاحف وممشى يربط بينها'),
 item('shield','عيادة صحة المجتمعية','افتتحت في السعديات'),
 item('build','جامعة نيويورك أبوظبي','وشاطئ السعديات قريب')],560)+src('المصادر: المكتب الإعلامي لأبوظبي · The National'),5,6,1350,T),1350)
A['post-6']=closing(6,'تدور بيت؟',f'السعديات<br><span style="color:{MAR}">تنتظرك</span>','ثقافة وبحر…<br>وقريبة من كل شي.','تدور شقة في السعديات؟ راسلني','المصادر: مركز أبوظبي العقاري عبر Engel & Völkers · المكتب الإعلامي لأبوظبي · The National — متوسطات للمنطقة',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">{g("السعديات")}<br>ولا {g("ياس")}…<br>وين تسكن؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:190px;line-height:1.2;margin-top:30px">142,700</div>
<div style="{H};font-size:54px;line-height:1.5">درهم — متوسط إيجار غرفتين سنوياً في السعديات</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">بيانات مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:120px;line-height:1.1;color:{MAR}">300m+</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">ارتفاع تل مرعب في ليوا — أعلى كثيب رملي في الإمارات</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times · Visit Abu Dhabi</div></div>''',True)
render(A,'outA1215','/mnt/user-data/outputs/2026-12-15a'); shutil.copy('sheet.jpg','sheet_1215a.jpg')

T=True; B={}
B['post-1']=cover_type('وجهة أبوظبي','23',f'يوم في قلب {g("الظفرة")}','مهرجان ليوا الدولي — بدأ 11 ديسمبر',T,tot=5)
B['post-2']=(page(head('١',f'متى ووين؟')+timeline([
 ('11 ديسمبر','افتتاح المهرجان — عند تل مرعب في ليوا'),
 ('كل يوم','من 4 العصر لين 12 الليل'),
 ('2 يناير 2027','آخر يوم — 23 يوم فعاليات')],520)+note('ليوا في منطقة الظفرة — تقريباً 220 كم عن أبوظبي.',1030)+src('المصادر: Visit Abu Dhabi · المكتب الإعلامي لأبوظبي · Gulf News'),2,5,1350,T),1350)
B['post-3']=dstat(3,'٢','300+','متر ارتفاع تل مرعب','أعلى كثيب رملي في الإمارات — وميلانه<br>قرابة 50 درجة. هنا تصير سباقات السيارات.','المصادر: Visit Abu Dhabi · Khaleej Times',tot=5)
B['post-4']=(page(head('٣',f'شو {g("تلقى")}؟','النسخة الماضية: أكثر من 700 ألف زائر')+stack([
 item('up','بطولات رياضات المحركات','على تل مرعب'),
 item('build','قرية ليوا بحلّة جديدة','وعرض ترفيهي عالمي'),
 item('key','تراث وفعاليات عائلية','تجارب للكبار والصغار')],560)+src('المصادر: Khaleej Times · المكتب الإعلامي لأبوظبي'),4,5,1350,T),1350)
B['post-5']=closing(5,'ويكند الشتا',f'ليوا<br><span style="color:{MAR}">تناديك</span>','رمل، سباقات، وسهرة<br>تحت نجوم الظفرة.','منشن اللي بيروح معاك','المصادر: Visit Abu Dhabi · المكتب الإعلامي لأبوظبي · Khaleej Times · Gulf News',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">دليلك لمهرجان ليوا</div></div>
<img src="file:///home/claude/v3/outB1215/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1215','/mnt/user-data/outputs/2026-12-15b'); shutil.copy('sheet.jpg','sheet_1215b.jpg')
print('ok')
