exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('فلوسك — الاثنين',ltr('+80,000'),f'درهم زيادة… لأن<br>{g("تقييم البنك")} طلع أقل','شو يصير لو البنك قيّم البيت أقل من سعرك؟',T,fs=130)
A['post-2']=(page(head('١',f'القاعدة {g("اللي")} ما يقولونها','نسبة التمويل تنحسب على قيمة واحدة بس')+mythfact('البنك يمولك على السعر اللي اتفقت عليه مع البائع','البنك يحسب التمويل على الأقل: السعر المتفق عليه أو تقييمه هو للعقار',520)+src('المصادر: Property Finder · Engel & Völkers'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'مثال {g("بالأرقام")}',f'تمويل {ltr("80%")} — مثال توضيحي مب سعر وحدة معيّنة')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('سعر الشراء','المتفق عليه مع البائع','2,000,000')}
{row('تقييم البنك','أقل من السعر','1,900,000')}
{row('التمويل',ltr('80%')+' من التقييم','1,520,000')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">اللي تدفعه أنت</div><div style="font-size:24px;color:{MUTE}">بدل 400,000</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">480,000</div></div></div>'''+src('مثال توضيحي — الأرقام بالدرهم وقبل الرسوم'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'شو {g("تسوي")}؟','البائع مب ملزم ينزل السعر عشان تقييم البنك')+steps([
 ('فاوض البائع','التقييم ورقة قوية في التفاوض'),
 ('غطِّ الفرق كاش','إذا العقار يستاهل وعندك السيولة'),
 ('راجع خيارات التمويل','بنك ثاني أو هيكلة مختلفة'),
 ('شرط التقييم في الاتفاقية','قبل التوقيع… مب بعده')],460)+src('المصادر: Property Finder · Engel & Völkers — محتوى توعوي مب استشارة'),4,6,1350,T),1350)
A['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · نصيحتي</b></div>
<div style="{H};font-size:70px;line-height:1.45;margin-top:50px;color:#fff">لا تحسب<br>المقدم بالضبط…<br>خل لك هامش.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">إذا ميزانيتك على الحد،<br>أي فرق في التقييم يوقف الصفقة.</div></div>''',5,6),1350)
A['post-6']=closing(6,'الخلاصة',f'السعر شي<br><span style="color:{MAR}">والتقييم شي</span>','اعرف تقييم البنك<br>قبل لا تلتزم.','تبي تعرف كم تحتاج كاش؟ راسلني','المصادر: Property Finder · Engel & Völkers — مثال توضيحي، مب استشارة مالية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">كم نسبة<br>اللي {g("تدّخره")}<br>من راتبك؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">20%</div>
<div style="{H};font-size:54px;line-height:1.5">من راتبك للادخار<br>حسب قاعدة 50/30/20</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">البوست الليلة</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:96px;line-height:1.2;color:{MAR}">الأقل</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">البنك يمولك على الأقل:<br>سعر الشراء… أو تقييمه</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Property Finder · Engel &amp; Völkers</div></div>''',True)
render(A,'outA1228','/mnt/user-data/outputs/2026-12-28a'); shutil.copy('sheet.jpg','sheet_1228a.jpg')

T=True; B={}
B['post-1']=cover('مال وحياة',f'ميزانيتك في 2027<br>بقاعدة {g(ltr("50/30/20"))}','طريقة بسيطة تقسم فيها راتبك',T)
B['post-2']=(page(head('١',f'شو {g("القاعدة")}؟','تقسم دخلك الصافي على ثلاث خانات')+binarqam([(ltr('50%'),'الأساسيات'),(ltr('30%'),'الكماليات'),(ltr('20%'),'الادخار')],540)+src('قاعدة معروفة لتنظيم الميزانية الشخصية — محتوى توعوي'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'مثال {g("براتب")} 20 ألف','مثال توضيحي — عدّل النسب على وضعك')+f'''<div style="position:absolute;right:84px;left:84px;top:560px;{CARD};padding:6px 0">
{row('الأساسيات','السكن، الأكل، الفواتير','10,000')}
{row('الكماليات','مطاعم، سفر، اشتراكات','6,000')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">الادخار</div><div style="font-size:24px;color:{MUTE}">طوارئ، استثمار، مقدم بيت</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">4,000</div></div></div>'''+src('مثال توضيحي بالدرهم'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'وين يروح {g("الادخار")}؟','رتّبها بالأولوية')+steps([
 ('صندوق الطوارئ','مصاريف كم شهر على جنب'),
 ('سداد الديون الغالية','مثل رصيد البطاقة'),
 ('هدف كبير','مقدم بيت أو استثمار طويل')],520)+src('محتوى توعوي — مب استشارة مالية'),4,6,1350,T),1350)
B['post-5']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٤ · نصيحتي</b></div>
<div style="{H};font-size:70px;line-height:1.45;margin-top:50px;color:#fff">ادّخر أول…<br>واصرف اللي<br>يتبقى.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">حوّل الادخار أول ما ينزل الراتب،<br>مب آخر الشهر.</div></div>''',5,6),1350)
B['post-6']=closing(6,'سنة جديدة',f'2027<br><span style="color:{MAR}">سنة الادخار</span>','ابدأ بالنسبة اللي تقدر عليها…<br>المهم تستمر.','كم تدخر من راتبك؟ قول في التعليقات 👇','قاعدة 50/30/20 — محتوى توعوي، مب استشارة مالية',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">ميزانيتك في 2027</div></div>
<img src="file:///home/claude/v3/outB1228/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1228','/mnt/user-data/outputs/2026-12-28b'); shutil.copy('sheet.jpg','sheet_1228b.jpg')
print('ok')
