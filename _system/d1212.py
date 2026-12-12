exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('السبت — تعرف مدينتك','30 دقيقة',f'القطار السريع<br>وين بيوقف في {g("أبوظبي")}؟','أبوظبي ↔ دبي',T,fs=150)
A['post-2']=dstat(2,'١','350','كم/ساعة — السرعة القصوى','خط كهربائي منفصل يربط أبوظبي ودبي<br>بحوالي 30 دقيقة.','المصادر: وام · Gulf News')
A['post-3']=(page(head('٢',f'المحطات في {g("أبوظبي")}','وفي دبي: قرب مطار آل مكتوم، والجداف قرب خور دبي')+timeline([
 ('١','جزيرة الريم'),('٢','جزيرة السعديات'),('٣','جزيرة ياس'),('٤','مطار زايد الدولي')],540)+src('المصادر: Khaleej Times · Entrepreneur Middle East'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'لا {g("تخلط")} بينهم')+mythfact('القطار السريع بين أبوظبي ودبي اشتغل','اللي انطلق هو قطار الركاب العادي (لين 200 كم/س و57 دقيقة لدبي). السريع خط منفصل وموعد تشغيله للحين ما انعلن',500)+src('المصادر: Gulf News · وام'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'شو يعني {g("لك")}؟')+stack([
 item('search','تابع المناطق القريبة','الريم والسعديات وياس كلها على خط المحطات'),
 item('alert','لا تستعجل','موعد التشغيل ما انعلن — لا تبني قرارك على وعود'),
 item('scale','قارن بالأرقام','سعر المنطقة اليوم مقابل القرب من المحطة والتسليم')],520)+src('نصايح عامة — مب توقعات أسعار'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'دبي<br><span style="color:{MAR}">على بعد 30 دقيقة</span>','لما يشتغل… الريم وياس والسعديات<br>بتكون على الخط.','تسكن أبوظبي وتداوم دبي؟','المصادر: وام · Gulf News · Khaleej Times · Entrepreneur Middle East · محتوى توعوي — مب استشارة استثمارية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:400px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">لو دبي صارت<br>{g("30 دقيقة")} بالقطار…<br>تسكن أبوظبي<br>وتداوم دبي؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:260px;line-height:1.2;margin-top:30px">350</div>
<div style="{H};font-size:54px;line-height:1.5">كم/ساعة سرعة القطار السريع بين أبوظبي ودبي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">وام</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">٤ محطات</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">للقطار السريع في أبوظبي: الريم، السعديات، ياس، ومطار زايد</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times</div></div>''',True)
render(A,'outA1212','/mnt/user-data/outputs/2026-12-12a'); shutil.copy('sheet.jpg','sheet_1212a.jpg')

T=True; B={}
B['post-1']=cover('أخبار الأسبوع',f'3 أخبار عقارية<br>{g("كبيرة")} هالأسبوع','الماريه · المركز · صندوق عقاري جديد',T,tot=5)
B['post-2']=dstat(2,'١',ltr('+60'),'مليار درهم — توسعة جزيرة الماريه','مبادلة والدار بيطورون آخر قطعة كبيرة<br>في الجزيرة — والأعمال تبدأ 2027.','المصادر: The National · Property Time',tot=5)
B['post-3']=(page(head('٢',f'مدن تكشف {g("المركز")}','مخطط المركز ADGM')+stack([
 item('build','1.3 مليون متر مربع','3 أحياء و7 فنادق'),
 item('key','14 ألف بيت','لأكثر من 50 ألف ساكن'),
 item('send','محطة قطار سريع','على شبكة الاتحاد للقطارات المخططة')],560)+src('المصدر: Gulf Business'),3,5,1350,T),1350)
B['post-4']=(page(head('٣',f'صندوق {g("عقاري")} جديد')+bigstat('400','مليون دولار','جمعتها الدار كابيتال لأول صندوق لها',600)+note('الشركة — مشروع مشترك بين الدار ومبادلة كابيتال — تستهدف 10 مليار دولار أصول خلال 5 سنوات.',920)+src('المصدر: Semafor'),4,5,1350,T,**SK3),1350)
B['post-5']=closing(5,'الخلاصة',f'الماريه<br><span style="color:{MAR}">تكبر</span>','مشاريع بالمليارات حول المركز المالي…<br>والعين على المنطقة.','أي خبر لفت انتباهك أكثر؟','المصادر: The National · Gulf Business · Semafor · Property Time',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">3 أخبار عقارية كبيرة هالأسبوع</div></div>
<img src="file:///home/claude/v3/outB1212/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',False,skyline=False)
render(B,'outB1212','/mnt/user-data/outputs/2026-12-12b'); shutil.copy('sheet.jpg','sheet_1212b.jpg')
print('ok')
