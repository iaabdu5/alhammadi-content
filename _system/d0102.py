exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_dark('درس اليوم',ltr('÷'),f'سعر القدم المربع…<br>كيف تقارن صح؟','مثال توضيحي بالأرقام')
A['post-2']=(page(head('١',f'المعادلة','السعر الكلي مقسوم على المساحة')+bigstat(ltr('1,000'),'درهم للقدم','مثال توضيحي',560)+note(f'شقة بـ{ltr("1,200,000")} درهم ومساحتها {ltr("1,200")} قدم مربع… سعر القدم {ltr("1,000")} درهم.',860)+src('مثال توضيحي — مب سعر وحدة معيّنة'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'قارن {g("شقتين")}','الأرخص في السعر… مب دايماً الأرخص فعلياً')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('شقة أ','1,100,000 ÷ 1,000 قدم',ltr('1,100'))}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">شقة ب</div><div style="font-size:24px;color:{MUTE}">1,250,000 ÷ 1,300 قدم</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">962</div></div></div>'''+note('شقة ب أغلى بـ150 ألف… بس سعر القدم فيها أقل.',900)+src('مثال توضيحي — الأرقام بالدرهم'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'بس {g("انتبه")}','سعر القدم أداة مقارنة… مب الحكم النهائي')+stack([
 item('search','نفس المنطقة','قارن داخل نفس المجتمع ونفس الفئة'),
 item('build','نوع المساحة','البلكونة والتراس ما تساوي مساحة داخلية'),
 item('tag','رسوم الخدمات','تنحسب غالباً على المساحة… تأثر على تكلفتك السنوية')],540)+src('محتوى توعوي — مب استشارة مالية'),4,6,1350,T),1350)
A['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · نصيحتي</b></div>
<div style="{H};font-size:68px;line-height:1.45;margin-top:50px;color:#fff">اسأل دايماً:<br>المساحة هذي<br>شو تشمل؟</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">الداخلية بس؟ ولا مع البلكونة؟<br>الفرق يغير الحسبة كلها.</div></div>''',5,6),1350)
A['post-6']=closing(6,'الخلاصة',f'قارن بالقدم<br><span style="color:{MAR}">مب بالسعر بس</span>','احسبها قبل لا تقرر…<br>أرقام بسيطة توفر عليك كثير.','تبي أحسب لك مقارنة؟ راسلني','مثال توضيحي — محتوى توعوي مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:72px;line-height:1.5;margin-top:44px;color:{INK}">تتوقع الأسعار<br>في 2027…<br>{g("تزيد")} ولا تهدى؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">+9%</div>
<div style="{H};font-size:52px;line-height:1.5">ارتفاع أسعار الشقق في أبوظبي<br>سنوياً — الربع الثالث 2026</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">Savills عبر Khaleej Times</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">÷</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">الشقة الأغلى سعراً…<br>ممكن تكون الأرخص<br>بسعر القدم</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">مثال في بوست اليوم</div></div>''',True)
render(A,'outA0102','/mnt/user-data/outputs/2027-01-02a'); shutil.copy('sheet.jpg','sheet_0102a.jpg')

T=True; B={}
B['post-1']=cover_type('أخبار السوق','2027',f'شو متوقع لعقار<br>{g("أبوظبي")}؟','آراء خبراء السوق — مب ضمانات',T)
B['post-2']=(page(head('١',f'من {g("وين")} بدأنا؟','أسعار سنوية — الربع الثالث 2026')+binarqam([(ltr('+9%'),'الشقق'),(ltr('+8%'),'الفلل والتاون هاوس')],560)+src('المصدر: Savills عبر Khaleej Times'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'التوقع {g("العام")}','حسب خبير نقلت عنه Khaleej Times')+stack([
 item('up','نمو أهدأ','للأسعار والإيجارات في 2027'),
 item('key','خيارات أكثر للمشتري','مع دخول وحدات جديدة للسوق'),
 item('scale','الإيجارات','زيادة معتدلة… خصوصاً وين البدائل قليلة')],540)+src('المصدر: Khaleej Times'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'وين {g("الطلب")}؟','مناطق متوقع يكون عليها طلب قوي')+stack([
 item('search','السعديات وياس','والمجتمعات الفلل المخططة'),
 item('build','قرب سوق أبوظبي العالمي','طلب من العاملين في القطاع المالي'),
 item('cal','الجاهز للفلل','اللي يبي يسكن بسرعة ويعاين قبل')],540)+src('المصدر: Khaleej Times'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'والرأي {g("الثاني")}؟','مب كل التوقعات متفقة')+mythfact('الأسعار بتظل ترتفع بنفس السرعة','تقرير Cushman & Wakefield يتوقع تراجع محسوب في الأسعار والإيجارات مع زيادة المعروض',520)+src('المصادر: Zawya · Gulf News'),5,6,1350,T),1350)
B['post-6']=closing(6,'سوق 2027',f'اشتر بخطة<br><span style="color:{MAR}">مب بتوقع</span>','التوقعات تتغير…<br>اللي ما يتغير هو حساباتك.','شو توقعك أنت؟ قول في التعليقات 👇','المصادر: Savills و Khaleej Times · Cushman & Wakefield عبر Zawya · Gulf News — آراء خبراء مب ضمانات',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:66px;line-height:1.4;margin-top:24px;color:{INK}">شو متوقع لعقار أبوظبي؟</div></div>
<img src="file:///home/claude/v3/outB0102/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB0102','/mnt/user-data/outputs/2027-01-02b'); shutil.copy('sheet.jpg','sheet_0102b.jpg')
print('ok')
