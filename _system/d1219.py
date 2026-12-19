exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_dark('دليل البايع','قبل التسليم',f'تبيع عقدك<br>الأوف بلان؟','شو لازم تعرف قبل لا تعلن')
A['post-2']=(page(head('١',f'السوق {g("يتحرك")}','إعادة بيع الأوف بلان في أبوظبي — نوفمبر')+bigstat('329','صفقة','كانت 103 في نوفمبر 2025',560)+note('وقيمتها وصلت 1.39 مليار درهم — كانت 253 مليون.',900)+src('المصدر: تقرير سوق نوفمبر عبر Zawya'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'خرافة {g("شايعة")}')+mythfact('أبيع العقد بورقة بيني وبين المشتري وخلاص','التنازل لازم يتسجل في السجل العقاري المبدئي عن طريق منصة داري — وبدونه ما يُعتد فيه قانونياً',500)+src('المصادر: Bayut · King & Spalding'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'الخطوات')+steps([
 ('راجع عقد البيع','بنود التنازل والرسوم والأقساط'),
 ('خلّص المستحق عليك','واطلب شهادة عدم ممانعة من المطور'),
 ('سجّل التنازل','في السجل المبدئي عن طريق منصة داري'),
 ('المشتري يكمل الأقساط','حسب خطة الدفع في العقد')],520)+src('المصادر: Bayut · dubizzle'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'حسّب {g("قبل")} السعر')+stack([
 item('tag','رسوم عدم الممانعة','تختلف من مطور لمطور'),
 item('chat','عمولة الوسيط','إذا بعت عن طريق وسيط'),
 item('alert','أقساط متأخرة؟','لازم تخلص قبل التنازل')],560)+src('المصادر: Bayut · dubizzle'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'سجّل<br><span style="color:{MAR}">صح</span>','الصفقة اللي ما تتسجل…<br>ما تحميك.','تبي تبيع عقدك؟ راسلني','المصادر: Bayut · dubizzle · King & Spalding · تقرير سوق نوفمبر عبر Zawya — توعية عامة مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:76px;line-height:1.5;margin-top:44px;color:{INK}">تبيع قبل<br>{g("التسليم")}<br>ولا تصبر؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px">14,000+</div>
<div style="{H};font-size:54px;line-height:1.5">بيت في مشروع المركز سوق أبوظبي العالمي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">Arabian Business · Gulf News</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">30 دقيقة</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">بالقطار السريع من مشروع المركز لمركز دبي المالي</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Arabian Business</div></div>''',True)
render(A,'outA1219','/mnt/user-data/outputs/2026-12-19a'); shutil.copy('sheet.jpg','sheet_1219a.jpg')

T=True; B={}
B['post-1']=cover_type('أخبار الأسبوع',ltr('14,000+'),f'بيت في {g("مشروع واحد")}','أكبر الإعلانات العقارية في أبوظبي هالأسبوعين',T,tot=5)
B['post-2']=(page(head('١',f'المركز {g("ADGM")}','مشروع مدن الجديد في قلب أبوظبي')+timeline([
 ('1.3 مليون م²','مساحة المخطط الرئيسي'),
 ('+14,000 بيت','لأكثر من 50 ألف ساكن و40 ألف موظف'),
 ('7 فنادق','ومارينا ومحطة قطار سريع')],520)+src('المصادر: Arabian Business · Gulf News'),2,5,1350,T),1350)
B['post-3']=dstat(3,'٢','60','مليار درهم','توسعة جزيرة المارية من مبادلة والدار<br>وبتنفذ على مراحل.','المصادر: The National · Time Out Abu Dhabi',tot=5)
B['post-4']=(page(head('٣',f'شو في {g("التوسعة")}؟')+stack([
 item('build','أكثر من 460 ألف م²','مكاتب فئة أولى'),
 item('key','أكثر من 1,100 بيت','على الواجهة البحرية'),
 item('tag','3 فنادق','و19 ألف م² محلات ومطاعم')],560)+src('المصدر: Time Out Abu Dhabi'),4,5,1350,T),1350)
B['post-5']=closing(5,'الخلاصة',f'أبوظبي<br><span style="color:{MAR}">تبني</span>','مشاريع ضخمة…<br>وفرص جديدة للسكن والاستثمار.','تبي تعرف أكثر؟ راسلني','المصادر: Arabian Business · Gulf News · The National · Time Out Abu Dhabi',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">أخبار الأسبوع العقارية</div></div>
<img src="file:///home/claude/v3/outB1219/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1219','/mnt/user-data/outputs/2026-12-19b'); shutil.copy('sheet.jpg','sheet_1219b.jpg')
print('ok')
