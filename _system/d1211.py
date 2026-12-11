exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('من الميدان — الجمعة',ltr('+3%'),f'إيجارك الحقيقي<br>{g("أكثر")} من المكتوب؟','تكاليف الإيجار اللي ما ينتبه لها كثير ناس',T)
A['post-2']=dstat(2,'١','3%','من الإيجار السنوي — رسوم السكن','تنضاف على فاتورة الماي والكهرباء<br>مقسّمة على 12 شهر، بعد تسجيل العقد.','المصادر: البوابة الرسمية لحكومة الإمارات u.ae · التميمي ومشاركوه')
A['post-3']=(page(head('٢',f'مثال {g("توضيحي")}','إيجار سنوي 90 ألف درهم')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('رسوم السكن السنوية',ltr('3%')+' من الإيجار','2,700')}
{row('بالشهر على الفاتورة','مقسّمة على 12 شهر','225')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">يعني إيجارك فعلياً</div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">92,700</div></div></div>'''+note('أرقام بالدرهم للتوضيح فقط — قبل الماي والكهرباء.',1000)+src('حساب تقريبي على نسبة 3% الرسمية'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'وغير {g("الرسوم")}؟')+stack([
 item('key','مبلغ التأمين','مسترد في آخر العقد — قيمته يحددها العقد'),
 item('build','رسوم التبريد','بعض الأبراج تحسب التكييف المركزي بفاتورة منفصلة'),
 item('tag','عمولة الوسيط','لو فيه وسيط، اتفق عليها مكتوب قبل الدفع')],520)+src('نصايح عامة — تختلف من عقار لعقار'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'قبل لا {g("توقّع")}')+steps([
 ('اسأل عن كل الرسوم','الإيجار + التبريد + الصيانة + أي مبالغ ثانية'),
 ('تأكد من تسجيل العقد','التسجيل الرسمي يحمي حقك كمستأجر'),
 ('صوّر الشقة يوم الاستلام','يحفظ حقك في مبلغ التأمين')],520)+src('نصايح عامة'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'احسبها<br><span style="color:{MAR}">كاملة</span>','الإيجار مب بس الرقم في العقد…<br>اسأل قبل لا توقّع.','تدور شقة وتبي تعرف التكلفة كاملة؟ راسلني','المصادر: البوابة الرسمية لحكومة الإمارات u.ae · التميمي ومشاركوه · محتوى توعوي — مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:78px;line-height:1.5;margin-top:44px;color:{INK}">كنت تعرف إن<br>فيه {g("رسوم سكن")}<br>على فاتورتك؟</div></div>''',True)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:260px;line-height:1.2;margin-top:30px">3%</div>
<div style="{H};font-size:54px;line-height:1.5">رسوم السكن من الإيجار السنوي في أبوظبي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">u.ae</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">÷ 12</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">رسوم السكن ما تندفع مرة وحدة… تتقسم على فواتير الماي والكهرباء طول السنة</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">u.ae</div></div>''',False)
render(A,'outA1211','/mnt/user-data/outputs/2026-12-11a'); shutil.copy('sheet.jpg','sheet_1211a.jpg')

T=True; B={}
B['post-1']=cover_dark('أخبار الأسبوع','57','اتفاقية في 3 أيام<br>شو طلع من أسبوع أبوظبي للمال؟','الدورة الخامسة · 7–10 ديسمبر')
B['post-2']=(page(head('١',f'الأسبوع {g("بالأرقام")}')+stack([
 item('cal','أكثر من 80 فعالية','وأكثر من 530 جلسة'),
 item('search','أكثر من 1,000 متحدث','من كبار المستثمرين والمؤسسات المالية'),
 item('scale','57 مذكرة تفاهم','لين نهاية اليوم الثالث')],560)+src('المصادر: سوق أبوظبي العالمي عبر PR Newswire · EconoTimes'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'أبوظبي {g("عالمياً")}')+bigstat('11','عالمياً','في مؤشر تنافسية المراكز المالية 2026',600)+note('المؤشر من كلية ستيرن للأعمال في جامعة نيويورك أبوظبي، وانكشف في أول يوم من الأسبوع.',920)+src('المصدر: GDN Online'),3,6,1350,T,**SK3),1350)
B['post-4']=dstat(4,'٣','+50%','نمو الأصول المُدارة في ADGM','على أساس سنوي في الربع الثالث 2026 —<br>و26 مؤسسة مالية كبرى انضمت من بداية السنة.','المصادر: سوق أبوظبي العالمي عبر GDN Online · EconoTimes')
B['post-5']=(page(head('٤',f'والعقار؟')+stack([
 item('build','أول قمة أبوظبي العقارية','انطلقت 8 ديسمبر ضمن الأسبوع'),
 item('key','مستثمرين وقادة القطاع','ناقشوا دور العقار في المحافظ ومكانة أبوظبي عالمياً'),
 item('tag','مشاركة مطورين','منهم أمنيات كشريك مستضيف للقمة، ومدن')],560)+src('المصادر: سوق أبوظبي العالمي عبر PR Newswire · المكتب الإعلامي لأبوظبي'),5,6,1350,T),1350)
B['post-6']=closing(6,'الخلاصة',f'رأس المال<br><span style="color:{MAR}">يجي أبوظبي</span>','مؤسسات أكثر وأموال أكثر…<br>والعقار صار جزء من الحوار.','تشوف هالشي ينعكس على العقار؟','المصادر: سوق أبوظبي العالمي عبر PR Newswire · GDN Online · EconoTimes · المكتب الإعلامي لأبوظبي',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">شو طلع من أسبوع أبوظبي للمال؟</div></div>
<img src="file:///home/claude/v3/outB1211/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1211','/mnt/user-data/outputs/2026-12-11b'); shutil.copy('sheet.jpg','sheet_1211b.jpg')
print('ok')
