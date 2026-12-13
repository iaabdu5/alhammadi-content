exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('أرقام الأحد',ltr('+8'),f'مراتب قفزتها أبوظبي<br>في {g("شفافية")} العقار','أكثر سوق تحسّن في العالم 2026',T)
A['post-2']=dstat(2,'١','33','ترتيب أبوظبي عالمياً','في مؤشر JLL للشفافية العقارية 2026 —<br>بعد ما تقدمت 8 مراتب، أكبر تحسّن بين كل الأسواق.','المصادر: وام · Entrepreneur Middle East')
A['post-3']=(page(head('٢',f'التمويل {g("ينمو")}','أول 9 شهور من 2026')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('صفقات الرهن العقاري','عدد','14,390')}
{row('قيمتها','مليار درهم','45.92')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">النمو في القيمة</div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">+30.2%</div></div></div>'''+src('المصدر: مركز أبوظبي العقاري عبر وام · Khaleej Times'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'الوسطاء {g("أكثر")}… وأدق')+stack([
 item('key','3,677 رخصة','لمهنيين عقاريين في 9 شهور'),
 item('up',f'{ltr("+32%")} عن 2025','مقارنة بنفس الفترة'),
 item('shield','دورة إلزامية جديدة','لترخيص الوسطاء بدل الدورة السابقة')],560)+src('المصادر: مركز أبوظبي العقاري عبر وام · TradeArabia'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'شو يعني {g("لك")}؟')+mythfact('كل الأسواق نفس الشي — الشفافية ما تفرق','سوق أوضح يعني معلومات أدق عن الأسعار والصفقات… وقرار أسهل لك كمشتري أو مستثمر',500)+src('رأي توعوي عام'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'سوق<br><span style="color:{MAR}">أوضح</span>','ترتيب أعلى، تمويل أكثر…<br>ووسطاء مرخصين أكثر.','تتعامل بس مع وسيط مرخّص؟','المصادر: مركز أبوظبي العقاري عبر وام · Khaleej Times · TradeArabia · Entrepreneur Middle East',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">بيتك الجاي…<br>{g("كاش")}<br>ولا {g("تمويل")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px">14,390</div>
<div style="{H};font-size:54px;line-height:1.5">صفقة رهن عقاري في أبوظبي خلال 9 شهور</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:120px;line-height:1.1;color:{MAR}">#33</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">ترتيب أبوظبي عالمياً في الشفافية العقارية — وأكثر سوق تحسّن هالسنة</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">JLL · وام</div></div>''',True)
render(A,'outA1213','/mnt/user-data/outputs/2026-12-13a'); shutil.copy('sheet.jpg','sheet_1213a.jpg')

T=True; B={}
B['post-1']=cover_dark('منطقة الأسبوع','العين','المربعة<br>قلب مدينة العين','الإيجارات · الموقع · الخدمات')
B['post-2']=(page(head('١',f'وين {g("المربعة")}؟')+stack([
 item('build','وسط مدينة العين','منطقة قريبة من الحدود مع عمان'),
 item('send','طرق رئيسية','وصول مباشر لشارع زايد بن سلطان'),
 item('key','أغلبها للإيجار','فلل وشقق — ومباني تجارية')],560)+src('المصادر: Bayut · Square Yards'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'كم {g("الإيجارات")}؟','متوسط آخر 12 شهر')+f'''<div style="position:absolute;right:84px;left:84px;top:580px;{CARD};padding:6px 0">
{row('غرفة وصالة','درهم سنوياً','30,000')}
{row('غرفتين','درهم سنوياً','35,000')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px">ثلاث غرف</div><div style="font-size:24px;color:{MUTE}">درهم سنوياً</div></div><div dir="ltr" style="{H};font-size:42px">52,000</div></div></div>'''+src('المصدر: Property Finder — متوسطات للمنطقة، مب سعر وحدة معينة'),3,6,1350,T),1350)
B['post-4']=dstat(4,'٣','30','ألف درهم تقريباً — متوسط الغرفة والصالة','إيجارات العين تعتبر أخف<br>مقارنة بمتوسط الإمارات.','المصدر: Property Finder')
B['post-5']=(page(head('٤',f'شو {g("قريب")} منك؟')+stack([
 item('tag','العين مول','قريب من المنطقة'),
 item('build','قلعة المربعة التراثية','وتستضيف مهرجانات طول السنة'),
 item('search','قلب المدينة','محلات ومطاعم وسوبرماركتات حولك')],560)+src('المصادر: Bayut · Square Yards'),5,6,1350,T),1350)
B['post-6']=closing(6,'تدور بيت؟',f'المربعة<br><span style="color:{MAR}">العين</span>','قلب المدينة…<br>وإيجار أخف.','تدور شقة في المربعة؟ راسلني','المصادر: Property Finder · Bayut · Square Yards · أرقام الإيجار متوسطات للمنطقة — مب سعر وحدة معينة',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">منطقة الأسبوع: المربعة في العين</div></div>
<img src="file:///home/claude/v3/outB1213/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',False,skyline=False)
render(B,'outB1213','/mnt/user-data/outputs/2026-12-13b'); shutil.copy('sheet.jpg','sheet_1213b.jpg')
print('ok')
