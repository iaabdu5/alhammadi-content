exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('دليل المشتري',ltr('50%'),f'قبل لا تدور بيت:<br>{g("الموافقة المبدئية")}','كم تقدر تقترض؟ — اعرفها من البداية',T)
A['post-2']=(page(head('١',f'شو {g("هي")}؟')+stack([
 item('search','موافقة مبدئية من البنك','تقول لك أقصى مبلغ ومدة يقدر يعطيك'),
 item('alert','مب موافقة نهائية','النهائية تجي بعد تقييم العقار والأوراق'),
 item('cal','صلاحيتها محدودة','المدة تختلف من بنك لبنك')],560)+src('المصادر: Bayut · ADCB'),2,6,1350,T),1350)
A['post-3']=dstat(3,'٢',ltr('50%'),'حد أقصى لأقساطك','كل أقساطك الشهرية (بيت، سيارة، بطاقات)<br>ما تتعدى نص راتبك — حسب قواعد المصرف المركزي.','المصدر: دليل قواعد مصرف الإمارات المركزي')
A['post-4']=(page(head('٣',f'كم {g("يمولك")} البنك؟','أول بيت — قيمته لين 5 ملايين درهم')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('المواطن','أقصى تمويل من قيمة البيت','85%')}
{row('المقيم','أقصى تمويل من قيمة البيت','80%')}
{row('أقصى مدة','سنة — للقرض السكني','25')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">أقصى مبلغ</div><div style="font-size:24px;color:{MUTE}">أضعاف الدخل السنوي (مواطن / مقيم)</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">8× / 7×</div></div></div>'''+src('المصادر: دليل قواعد مصرف الإمارات المركزي · ADCB · Bayut'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'جهّز {g("أوراقك")}','القائمة تختلف شوي من بنك لبنك')+steps([
 ('الهوية والجواز','نسخ سارية المفعول'),
 ('شهادة راتب','من جهة عملك'),
 ('كشف حساب بنكي','لآخر كم شهر حسب طلب البنك'),
 ('قارن بين بنوك','الرسوم والفايدة تختلف')],520)+src('المصادر: Bayut · ADCB'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'اعرف<br><span style="color:{MAR}">ميزانيتك</span>','الموافقة المبدئية أول…<br>وبعدها دوّر على البيت.','تبي تبدأ؟ راسلني','المصادر: دليل قواعد مصرف الإمارات المركزي · ADCB · Bayut — توعية عامة مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:78px;line-height:1.5;margin-top:44px;color:{INK}">تشتري بيتك<br>{g("كاش")}<br>ولا {g("بقرض")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px">14,390</div>
<div style="{H};font-size:54px;line-height:1.5">رهن عقاري في أبوظبي خلال أول 9 شهور من 2026</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">329 صفقة</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">إعادة بيع أوف بلان في أبوظبي في نوفمبر — كانت 103 السنة اللي طافت</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">تقرير السوق عبر Zawya</div></div>''',True)
render(A,'outA1217','/mnt/user-data/outputs/2026-12-17a'); shutil.copy('sheet.jpg','sheet_1217a.jpg')

T=True; B={}
B['post-1']=cover_dark('أخبار السوق',ltr('12.5'),'مليار درهم مبيعات<br>أبوظبي في نوفمبر','أرقام الشهر — ومقارنة بالسنة اللي طافت',tot=5)
B['post-2']=(page(head('١',f'نوفمبر {g("بالأرقام")}','مقارنة بنوفمبر 2025')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('إجمالي المبيعات','مليار درهم — 2,827 صفقة','12.50')}
{row('نمو القيمة','مقارنة بنوفمبر 2025','+29.7%')}
{row('مبيعات السكني','مليار درهم — 2,630 صفقة','11.22')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">نمو قيمة السكني</div><div style="font-size:24px;color:{MUTE}">مقارنة بنوفمبر 2025</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">+50.7%</div></div></div>'''+src('المصدر: تقرير سوق أبوظبي لنوفمبر المبني على بيانات مركز أبوظبي العقاري — عبر Zawya'),2,5,1350,T),1350)
B['post-3']=dstat(3,'٢',ltr('74.8%'),'من قيمة مبيعات السكني أوف بلان','8.40 مليار درهم عبر 1,900 صفقة<br>من المطورين في شهر واحد.','المصدر: تقرير سوق نوفمبر عبر Zawya',tot=5)
B['post-4']=(page(head('٣',f'شو {g("تغيّر")}؟')+timeline([
 ('متوسط البيعة','من 3.60 مليون لـ 4.27 مليون درهم للوحدة السكنية'),
 ('إعادة بيع الأوف بلان','من 103 صفقات لـ 329 صفقة'),
 ('قيمتها','من 253 مليون لـ 1.39 مليار درهم')],520)+src('المصدر: تقرير سوق نوفمبر عبر Zawya — مقارنة نوفمبر 2025 بنوفمبر 2026'),4,5,1350,T),1350)
B['post-5']=closing(5,'الخلاصة',f'السوق<br><span style="color:{MAR}">نشيط</span>','صفقات أكثر… ومبالغ أكبر<br>وإعادة بيع الأوف بلان تكبر.','تبي تفهم وين السوق رايح؟ راسلني','المصدر: تقرير سوق أبوظبي لنوفمبر 2026 المبني على بيانات مركز أبوظبي العقاري — عبر Zawya',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">سوق أبوظبي في نوفمبر</div></div>
<img src="file:///home/claude/v3/outB1217/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1217','/mnt/user-data/outputs/2026-12-17b'); shutil.copy('sheet.jpg','sheet_1217b.jpg')
print('ok')
