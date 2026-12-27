exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('أرقام الأحد',ltr('7.9%'),f'عائد الإيجار<br>في {g("أبوظبي")}… وين أعلى؟','شقق وفلل — الربع الثالث 2026',T)
A['post-2']=(page(head('١',f'شو يعني {g("العائد")}؟','الإيجار السنوي مقسوم على سعر العقار')+bigstat(ltr('7%'),'عائد إجمالي','مثال توضيحي',560)+note(f'مثال: شقة سعرها {ltr("1,000,000")} درهم وتأجرها بـ{ltr("70,000")} في السنة… العائد {ltr("7%")} قبل رسوم الخدمات والصيانة.',860)+src('مثال توضيحي — مب سعر وحدة معيّنة'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'أعلى عائد {g("للشقق")}','فئة الأسعار المناسبة… العائد فيها أعلى')+binarqam([(ltr('7.9%'),'الريف'),(ltr('7.6%'),'ربدان'),(ltr('7.4%'),'الغدير')],540)+src('المصدر: تقرير بيوت للربع الثالث 2026 — مبني على الأسعار المعروضة'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'المناطق {g("المعروفة")}','عائد الشقق الإجمالي')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('السمحة','فئة متوسطة',ltr('7.1%'))}
{row('جزيرة الماريه','فئة فاخرة',ltr('7.0%'))}
{row('جزيرة الريم','فئة متوسطة',ltr('6.1%'))}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">جزيرة السعديات</div><div style="font-size:24px;color:{MUTE}">فئة فاخرة جداً</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">4.6%</div></div></div>'''+src('المصدر: تقرير بيوت للربع الثالث 2026 — مبني على الأسعار المعروضة'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'والفلل؟','أعلى عائد للفلل كان في منطقة الظفرة (فئة متوسطة)')+bigstat(ltr('11.5%'),'الظفرة','أعلى عائد للفلل',560)+note(f'بعدها ربدان {ltr("10.1%")}، وفلل جزيرة الريم {ltr("8.5%")}. والفلل الفاخرة عائدها أقل، مثل السعديات {ltr("4.3%")}.',860)+src('المصدر: تقرير بيوت للربع الثالث 2026 — مبني على الأسعار المعروضة'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'العائد العالي<br><span style="color:{MAR}">مب كل شي</span>','المنطقة والطلب والرسوم…<br>كلها تفرق في ربحك الحقيقي.','تبي تحسب عائد عقار معيّن؟ راسلني','المصدر: تقرير بيوت للربع الثالث 2026 — عوائد إجمالية مبنية على أسعار معروضة مب صفقات فعلية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">عائد {g("أعلى")}…<br>ولا منطقة {g("أرقى")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">11.5%</div>
<div style="{H};font-size:54px;line-height:1.5">أعلى عائد إيجار للفلل<br>في أبوظبي — الظفرة</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">الربع الثالث 2026 · بيوت</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">9:00</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">ياس باي بتسوي ألعاب نارية<br>بدري للعوايل والصغار…<br>والثانية الساعة 12</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">ليلة رأس السنة · The National</div></div>''',True)
render(A,'outA1227','/mnt/user-data/outputs/2026-12-27a'); shutil.copy('sheet.jpg','sheet_1227a.jpg')

T=True; B={}
B['post-1']=cover_dark('وجهة أبوظبي','70',f'دقيقة ألعاب نارية<br>ليلة رأس السنة','وين تستقبل 2027 في أبوظبي؟')
B['post-2']=(page(head('١',f'مهرجان الشيخ {g("زايد")}','في الوثبة — أكبر احتفال في أبوظبي')+binarqam([('70','دقيقة<br>ألعاب نارية'),('7,000','طائرة درون<br>في عرض واحد'),('7','محاولات<br>لأرقام قياسية')],540)+src('المصادر: Gulf News · Khaleej Times'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'جدول {g("الليلة")}','الخميس 31 ديسمبر')+timeline([
 ('3 العصر','المهرجان في الوثبة يفتح أبوابه'),
 ('9 الليل','ألعاب نارية بدري في ياس باي للعوايل'),
 ('12 الليل','العرض الكبير في الوثبة والكورنيش وياس باي'),
 ('2 الفجر','المهرجان يسكّر')],520)+src('المصادر: What\'s On · The National · Gulf News'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'وين {g("تروح")}؟')+stack([
 item('cal','الوثبة','مهرجان الشيخ زايد: ألعاب نارية ودرون وأنشطة للعايلة'),
 item('search','الكورنيش','مهرجان أم الإمارات، وأماكن مشاهدة مجانية على الواجهة البحرية'),
 item('up','ياس باي','عرضين: الساعة 9 للعوايل، والثاني الساعة 12')],520)+src('المصادر: The National · Gulf News'),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · نصيحتي</b></div>
<div style="{H};font-size:72px;line-height:1.45;margin-top:50px;color:#fff">روح بدري…<br>واطلع بدري.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">زحمة ليلة رأس السنة قوية،<br>خطط للمواقف والطريق قبل لا تطلع،<br>وخل عيالك قريبين منك.</div></div>''',5,6),1350)
B['post-6']=closing(6,'سنة جديدة',f'وين بتستقبل<br><span style="color:{MAR}">2027؟</span>','الوثبة، الكورنيش، ولا ياس؟<br>قول لنا في التعليقات.','منشن اللي بتسهر معاه 👇','المصادر: Gulf News · The National · Khaleej Times · What\'s On — المواعيد حسب المنظمين',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">وين تستقبل 2027؟</div></div>
<img src="file:///home/claude/v3/outB1227/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1227','/mnt/user-data/outputs/2026-12-27b'); shutil.copy('sheet.jpg','sheet_1227b.jpg')
print('ok')
