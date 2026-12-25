exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('من الميدان — الجمعة',ltr('7'),f'أشياء أشيّكها<br>في {g("المعاينة")}','قبل لا تقرر تشتري أو تستأجر',T)
A['post-2']=(page(head('١',f'قبل لا {g("تروح")}','ثلاث خطوات توفر عليك مشاوير على الفاضي')+steps([
 ('رقم تصريح الإعلان','أي إعلان عقاري في أبوظبي لازم يكون عليه تصريح'),
 ('المخطط ورسوم الخدمات','اطلبها قبل المعاينة… مب بعدها'),
 ('روح وقت الزحمة','عشان تعرف الطريق والمواقف على حقيقتها')],500)+src('المصدر: مركز أبوظبي العقاري — منصة مدموج · نصايح من تجربتي في المعاينات'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'داخل {g("البيت")}','لا تنبهر بالأثاث… شيّك الأساس')+stack([
 item('search','الرطوبة والتشققات','تحت الشبابيك وفي الحمامات وفوق الكبتات'),
 item('key','ضغط الماي والمكيفات','افتح الحنفيات وشغّل كل مكيف دقيقتين'),
 item('up','الشمس والإزعاج','اتجاه الشقة وصوت الشارع يفرقون في الفاتورة والراحة')],560)+src('نصايح من تجربتي في المعاينات'),3,6,1350,T),1350)
A['post-4']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٣ · نصيحتي</b></div>
<div style="{H};font-size:76px;line-height:1.45;margin-top:50px;color:#fff">زور المكان<br>مرتين…<br>مرة الصبح،<br>ومرة بالليل.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">الصبح تشوف الإضاءة والزحمة،<br>وبالليل تشوف الهدوء والمواقف.</div></div>''',4,6),1350)
A['post-5']=(page(head('٤',f'الأوراق {g("أول")}','قبل أي عربون أو توقيع')+steps([
 ('الملكية','تأكد إن اللي قدامك هو المالك أو مفوّض رسمياً'),
 ('الوسيط','اسأله عن رقم ترخيصه… الوسيط المرخّص ما يزعل'),
 ('حالة الوحدة','فاضية ولا مؤجرة؟ وإذا مؤجرة متى ينتهي العقد؟')],500)+src('محتوى توعوي من تجربتي — مب استشارة قانونية'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'المعاينة<br><span style="color:{MAR}">نص القرار</span>','لا تستعجل…<br>البيت الصح يستاهل مشوارين.','تبي أحد يعاين معاك؟ راسلني','المصادر: مركز أبوظبي العقاري — منصة مدموج · نصايح من تجربتي — محتوى توعوي',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:76px;line-height:1.5;margin-top:44px;color:{INK}">وقت المعاينة…<br>شو أول شي<br>{g("تشيّكه")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:210px;line-height:1.2;margin-top:30px">2,340</div>
<div style="{H};font-size:54px;line-height:1.5">متر مربع… أراضي متجاورة<br>للأب وولدين في أبوظبي</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">هيئة أبوظبي للإسكان · Gulf News</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:96px;line-height:1.2;color:{MAR}">مرتين</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">زور البيت الصبح وبالليل…<br>كل وقت يكشف لك شي</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">نصيحة من الميدان</div></div>''',True)
render(A,'outA1225','/mnt/user-data/outputs/2026-12-25a'); shutil.copy('sheet.jpg','sheet_1225a.jpg')

T=True; B={}
B['post-1']=cover_dark('خبر الأسبوع','2,340',f'متر مربع… أراضي<br>للأب وولدين جنب بعض','خدمة جديدة من هيئة أبوظبي للإسكان')
B['post-2']=(page(head('١',f'شو {g("الخدمة")}؟','منحة الأرض السكنية للأسرة: ثلاث أراضي متجاورة')+f'''<div style="position:absolute;right:84px;left:84px;top:600px;{CARD};padding:6px 0">
{row('أرض الأب','متر مربع · تتسجل منحة باسمه','900')}
{row('أرض الولد الأول','متر مربع · بيت مستقل','720')}
<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 30px"><div><div style="font-family:Kufi;font-weight:700;font-size:31px;color:{MAR}">أرض الولد الثاني</div><div style="font-size:24px;color:{MUTE}">متر مربع · بيت مستقل</div></div><div dir="ltr" style="{H};font-size:42px;color:{MAR}">720</div></div></div>'''+src('المصادر: هيئة أبوظبي للإسكان عبر Gulf News · The National'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'منو يقدر {g("يقدّم")}؟','الهيئة ممكن تراجع شرط عمر الولد الثاني')+stack([
 item('key','أب مواطن مستحق','للخدمة حسب شروط الهيئة'),
 item('up','عنده ولدين','الكبير عمره 15 سنة، والثاني 10 على الأقل'),
 item('tag','أو ولد وبنت','إذا البنت مستحقة منحة أرض سكنية')],560)+src('المصادر: هيئة أبوظبي للإسكان عبر Gulf News · The National'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'الشروط {g("المهمة")}')+steps([
 ('للسكن بس','وللمستفيدين المحددين'),
 ('الأب يقرر','أرضه تتسجل منحة، وهو يحدد أي أرض لأي ولد'),
 ('العيال ينتفعون أول','لين الزواج أو سن الاستحقاق… بعدها الملكية'),
 ('قرض البناء','كل مستفيد يقدر يطلبه إذا مستحق')],440)+src('المصادر: هيئة أبوظبي للإسكان عبر Gulf News'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'متى {g("تبدأ")}؟','وأصحاب الأراضي الغير مطوّرة بيقدرون يبدلونها لاحقاً')+timeline([
 ('ديسمبر 2026','إعلان الخدمة ضمن عام الأسرة'),
 ('2027','الإعلان عن موعد التفعيل والإجراءات'),
 ('2028','بداية توزيع الأراضي في المشاريع')],560)+src('المصادر: هيئة أبوظبي للإسكان عبر Gulf News · The National'),5,6,1350,T),1350)
B['post-6']=closing(6,'العايلة جنب بعض',f'بيت العود<br><span style="color:{MAR}">يرجع</span>','الأب وعياله…<br>كل واحد ببيته، والجيرة وحدة.','منشن أبوك أو أخوك 👇','المصادر: هيئة أبوظبي للإسكان عبر Gulf News · The National — التفاصيل والإجراءات تعلنها الهيئة في 2027',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">أراضي للأب وعياله</div></div>
<img src="file:///home/claude/v3/outB1225/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1225','/mnt/user-data/outputs/2026-12-25b'); shutil.copy('sheet.jpg','sheet_1225b.jpg')
print('ok')
