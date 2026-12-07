exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover('فلوسك — الاثنين',f'فايدة التمويل:<br>{g("ثابتة")} ولا {g("متغيرة")}؟','شو الفرق… وكيف تختار',T)
A['post-2']=(page(head('١',f'المتغيرة {g("كيف")} تنحسب؟',f'إيبور 3 شهور + هامش البنك')+stack([
 item('up','إيبور (EIBOR)','سعر الإقراض بين البنوك — يتحرك مع قرارات الفائدة'),
 item('key','هامش البنك','نسبة ثابتة يحطها البنك فوق الإيبور'),
 item('cal','المراجعة','غالباً كل 3 شهور حسب عقدك')],600)+src('المصادر: Khaleej Times · HSBC · Property Finder'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'والثابتة {g("شو")} تعني؟')+stack([
 item('shield','سعر مقفل لفترة','عادة من سنة إلى 5 سنوات'),
 item('alert','بعد الفترة؟','يتحول تلقائياً لمتغير: إيبور + هامش البنك'),
 item('tag','العروض الأخيرة',f'ثابت من حوالي {ltr("3.75%")} إلى {ltr("4%")} حسب البنك والمدة')],520)+src('المصادر: Khaleej Times · Sobha Realty · Holo'),3,6,1350,T,**SK3),1350)
A['post-4']=(page(head('٣',f'وين الفايدة {g("الحين")}؟')+bigstat('3.9%','سعر الأساس','المصرف المركزي — رفعه في سبتمبر 2026 وثبّته في أكتوبر',560)+note(f'إيبور 3 شهور كان حوالي {ltr("4.2%")} في 19 أكتوبر… والأسواق كانت تتوقع رفع جديد في ديسمبر.',900)+src('المصادر: مصرف الإمارات المركزي · Khaleej Times'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'مثال {g("توضيحي")}','قرض مليون درهم على 25 سنة')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('ثابت',ltr('4%')+' — مثال','5,278')}
{row('متغير',ltr('4.2%')+' إيبور + '+ltr('1.5%')+' هامش — مثال','6,261')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">الفرق الشهري</div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">≈ 983</div></div></div>'''+note('القسط الشهري بالدرهم تقريباً. أرقام للتوضيح فقط — مب عرض بنك.',990)+src('حساب تقريبي بمعادلة القسط الثابت'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'ثبّت<br><span style="color:{MAR}">ولا خلّها؟</span>','الثابت يعطيك راحة بال لفترة…<br>والمتغير يتحرك مع السوق.','أنت مثبّت ولا متغير؟','المصادر: مصرف الإمارات المركزي · Khaleej Times · HSBC · Property Finder · محتوى توعوي — مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">لو بتاخذ تمويل<br>اليوم… تثبّت<br>{g("الفايدة")} ولا لا؟</div></div>''',False)
A['story-2']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('رقم اليوم')}</div>
<div dir="ltr" style="{H};font-size:220px;line-height:1.2;margin-top:30px;color:{MAR}">3.9%</div>
<div style="{H};font-size:56px;line-height:1.5;color:{INK}">سعر الأساس في مصرف الإمارات المركزي</div>
<div style="font-size:30px;color:{MUTE};margin-top:18px">من سبتمبر 2026</div></div>''',True)
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:120px;line-height:1.1;color:{MAR}">EIBOR</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">الدرهم مربوط بالدولار… عشان كذا الفايدة عندنا تمشي مع الفيدرالي الأمريكي</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times · Property Finder</div></div>''',False)
render(A,'outA1207','/mnt/user-data/outputs/2026-12-07a'); shutil.copy('sheet.jpg','sheet_1207a.jpg')

T=True; B={}
B['post-1']=cover('أجندة الأسبوع',f'أسبوع {g("مزحوم")}<br>في أبوظبي','من 7 إلى 11 ديسمبر',T)
B['post-2']=(page(head('١',f'أسبوع أبوظبي {g("للمال")}','الدورة الخامسة')+stack([
 item('cal','من 7 إلى 10 ديسمبر','في جزيرة الماريه — يستضيفه سوق أبوظبي العالمي'),
 item('build','أكثر من 35 ألف مشارك','من 175 دولة على الأقل'),
 item('tag','جديد هالسنة','قمة أبوظبي العقارية ضمن البرنامج')],560)+src('المصادر: وام · المكتب الإعلامي لأبوظبي · The National'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'مؤتمر الأمم المتحدة {g("للمياه")}')+stack([
 item('cal','من 8 إلى 10 ديسمبر','في أدنيك أبوظبي'),
 item('shield','استضافة مشتركة','الإمارات والسنغال'),
 item('search','شو يناقش؟','6 حوارات عن المياه للناس والاقتصاد والكوكب')],560)+src('المصادر: الأمم المتحدة · Khaleej Times · Gulf News'),3,6,1350,T,**SK3),1350)
B['post-4']=(page(head('٣',f'جوجنهايم {g("يفتح")}')+bigstat('11','ديسمبر','الجمعة — في المنطقة الثقافية بالسعديات',600)+note('ينضم للوفر أبوظبي ومتحف زايد الوطني ومتحف التاريخ الطبيعي في نفس المنطقة.',920)+src('المصادر: Khaleej Times · Emirates 24|7'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'مهرجان ليوا {g("الدولي")}')+stack([
 item('cal','من 11 ديسمبر إلى 2 يناير','في تل مرعب — منطقة الظفرة'),
 item('up','رياضات محركات','وأنشطة صحراوية وتراثية'),
 item('tag','قرية ليوا','أكل وتسوق وألعاب وحرف إماراتية')],560)+src('المصادر: TradeArabia · Gulf News'),5,6,1350,T),1350)
B['post-6']=closing(6,'الخلاصة',f'مال · مياه<br><span style="color:{MAR}">فن · صحراء</span>','كل هذا في أسبوع واحد…<br>في أبوظبي.','وين بتروح هالأسبوع؟','المصادر: وام · المكتب الإعلامي لأبوظبي · الأمم المتحدة · Khaleej Times · Gulf News · TradeArabia',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">أجندة أبوظبي هالأسبوع</div></div>
<img src="file:///home/claude/v3/outB1207/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1207','/mnt/user-data/outputs/2026-12-07b'); shutil.copy('sheet.jpg','sheet_1207b.jpg')
print('ok')
