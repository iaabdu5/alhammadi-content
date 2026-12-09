exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_type('الأربعاء — خرافة ولا حقيقة؟','خرافة',f'تأجر شقتك {g("يومي")}<br>بدون ترخيص؟','بيوت العطلات في أبوظبي',T)
A['post-2']=(page(head('١',f'التطبيقات {g("مفتوحة")} للكل؟')+mythfact('أي أحد يقدر يعرض شقته للإيجار اليومي على التطبيقات','من 1 يناير 2026 ما يُسمح بعرض أي وحدة سكنية على تطبيقات الإيجار القصير بدون ترخيص من دائرة الثقافة والسياحة',500)+src('المصادر: تعميم دائرة الثقافة والسياحة 8/2025 عبر Gulf Today · Gulf News'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'والمستأجر؟')+mythfact('المستأجر ما يقدر يشغّل بيت عطلات أبداً','التعديلات الجديدة سمحت للملّاك والمستأجرين ومن يفوّضهم المالك — بشروط الدائرة. وعقد الإيجار بروحه ما يكفي',500)+src('المصادر: Khaleej Times · The National · Gulf News'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'كيف تبدأ {g("صح")}؟')+steps([
 ('حساب في نظام بيوت العطلات','سجّل على منصة الدائرة وقدّم الطلب'),
 ('رخصة اقتصادية','مطلوبة عشان تزاول النشاط قانونياً'),
 ('موافقة الدائرة','لازم تنتظر الموافقة قبل لا تبدأ'),
 ('رقم الترخيص في الإعلان','لازم يكون واضح على أي منصة')],470)+src('المصادر: The National · Khaleej Times'),4,6,1350,T),1350)
A['post-5']=dstat(5,'٤','+77%','نمو بيوت العطلات في 2025','4,771 وحدة مؤهلة بنهاية 2025…<br>والضيوف حوالي 335 ألف.','المصدر: بيانات دائرة الثقافة والسياحة عبر Gulf News')
A['post-6']=closing(6,'الخلاصة',f'يومي؟<br><span style="color:{MAR}">بترخيص بس</span>','الإيجار القصير ممكن يكون فرصة…<br>بس بدون ترخيص مخالفة.','تفكر تأجر شقتك يومي؟ راسلني','المصادر: دائرة الثقافة والسياحة – أبوظبي · Khaleej Times · The National · Gulf News · محتوى توعوي — مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">لو عندك شقة…<br>تأجرها {g("سنوي")}<br>ولا {g("يومي")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:220px;line-height:1.2;margin-top:30px">4,771</div>
<div style="{H};font-size:54px;line-height:1.5">وحدة بيوت عطلات مؤهلة في أبوظبي بنهاية 2025</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">دائرة الثقافة والسياحة · Gulf News</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 60px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.1;color:{MAR}">1.1.2026</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">من هالتاريخ… أي شقة بدون ترخيص ممنوعة على تطبيقات الإيجار القصير</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">دائرة الثقافة والسياحة – أبوظبي</div></div>''',False)
render(A,'outA1209','/mnt/user-data/outputs/2026-12-09a'); shutil.copy('sheet.jpg','sheet_1209a.jpg')

T=True; B={}
B['post-1']=cover_dark('وجهة الأسبوع','11.12','جوجنهايم أبوظبي<br>يفتح الجمعة','في المنطقة الثقافية بالسعديات')
B['post-2']=(page(head('١',f'شو لازم {g("تعرف")}؟')+stack([
 item('build','الأكبر في شبكة جوجنهايم','أكبر من نيويورك والبندقية وبلباو'),
 item('key','تصميم فرانك جيري','المعماري الحائز على جائزة بريتزكر'),
 item('search','فن حديث ومعاصر','بالشراكة مع مؤسسة سولومون غوغنهايم')],560)+src('المصادر: المكتب الإعلامي لأبوظبي · Gulf News · Dezeen'),2,6,1350,T),1350)
B['post-3']=dstat(3,'٢','70','درهم — تذكرة الدخول العامة','والدخول مجاني لأقل من 18 سنة،<br>والطلاب، وفوق 60. الحجز من الموقع الرسمي.','المصادر: Gulf News · Khaleej Times')
B['post-4']=(page(head('٣',f'20 سنة… {g("ووصل")}')+timeline([
 ('2006','الإعلان عن المشروع'),('2011','بداية البناء'),('2019','رجعت الأعمال بعد توقف'),('11.12.2026','الافتتاح للجمهور')],500)+src('المصادر: Dezeen · artnet · Gulf News'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'جيرانه في {g("السعديات")}')+stack([
 item('build','اللوفر أبوظبي','في المنطقة الثقافية بالسعديات'),
 item('build','متحف زايد الوطني','في نفس المنطقة'),
 item('build','تيم لاب فينومينا · متحف التاريخ الطبيعي','في نفس المنطقة')],560)+src('المصدر: The National'),5,6,1350,T),1350)
B['post-6']=closing(6,'وجهة الأسبوع',f'بتروح<br><span style="color:{MAR}">الافتتاح؟</span>','فن ومعمار عالمي…<br>في السعديات.','منشن اللي بتاخذه معاك','المصادر: المكتب الإعلامي لأبوظبي · Gulf News · Khaleej Times · The National · Dezeen',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">جوجنهايم أبوظبي يفتح الجمعة</div></div>
<img src="file:///home/claude/v3/outB1209/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1209','/mnt/user-data/outputs/2026-12-09b'); shutil.copy('sheet.jpg','sheet_1209b.jpg')
print('ok')
