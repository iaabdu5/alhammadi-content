exec(open('/home/claude/v3/h4.py').read())
rowc=lambda t,d,v,c=INK,last=False: f'<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;padding:15px 30px;{"" if last else "border-bottom:1px solid "+LINE}"><div><div style="font-family:Kufi;font-weight:700;font-size:30px;color:{c}">{t}</div><div style="font-size:23px;color:{MUTE}">{d}</div></div><div dir="ltr" style="{H};font-size:40px;color:{c}">{v}</div></div>'
T=False; A={}
A['post-1']=cover_split('خرافة الأربعاء',ltr('20%'),f'فلوس الأوف بلان<br>تروح {g("للمطور")} على طول؟','القانون في أبوظبي يقول غير',T,fs=190)
A['post-2']=(page(head('١',f'الخرافة {g("والحقيقة")}')+mythfact('أول ما تدفع القسط… الفلوس تروح للمطور يصرفها مثل ما يبي','كل مشروع أوف بلان لازم يكون له حساب ضمان (Escrow) خاص فيه في بنك معتمد — وكل أقساط المشترين تنحط فيه، وتنصرف بس على بناء نفس المشروع',500)+src('المصادر: قانون رقم 2 لسنة 2025 عبر Mondaq · King & Spalding · Gulf News'),2,6,1350,T),1350)
A['post-3']=dstat(3,'٢',ltr('20%'),'إنجاز قبل أي سحب','المطور ما يقدر يسحب من حساب الضمان قبل ما يخلص<br>'+ltr('20%')+' من البناء — إلا بضمان بنكي بديل يعتمده القانون.','المصادر: Mondaq · King & Spalding')
A['post-4']=(page(head('٣',f'لو {g("انلغى")} العقد؟','لو المشتري ما كمّل الدفع — الخصم حسب الإنجاز')+f'''<div style="position:absolute;right:84px;left:84px;top:500px;{CARD};padding:4px 0">
{rowc('المشروع ما بدأ','لأسباب خارج إرادة المطور — يرجع كامل المبلغ','0%')}
{rowc('إنجاز لين '+ltr('10%'),'يخصم المطور','10%')}
{rowc('من '+ltr('10%')+' لين '+ltr('30%'),'يخصم المطور','15%')}
{rowc('من '+ltr('30%')+' لين '+ltr('60%'),'يخصم المطور','25%')}
{rowc('أكثر من '+ltr('60%'),'يخصم المطور','40%',MAR,True)}</div></div>'''+src('المصادر: القرار الإداري 165 لسنة 2025 عبر Mondaq · Al Tamimi'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'شو {g("تسوي")} أنت؟')+steps([
 ('ادفع بس في حساب الضمان','رقم الحساب مكتوب في عقد المشروع'),
 ('لا تدفع كاش برا الحساب','وأي مبلغ انأخذ برا الحساب بالمخالفة يرجع لك خلال 30 يوم'),
 ('تأكد من تسجيل العقد','عند مركز أبوظبي العقاري قبل لا تكمل')],520)+src('المصادر: Mondaq · Al Tamimi · Gulf News'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'فلوسك<br><span style="color:{MAR}">محمية</span>','بس لازم تدفع<br>في المكان الصح.','تبي تتأكد من مشروع؟ راسلني','المصادر: قانون أبوظبي رقم 3 لسنة 2015 المعدّل بالقانون 2 لسنة 2025 والقرار 165 لسنة 2025 عبر Mondaq · King & Spalding · Al Tamimi · Gulf News — توعية عامة مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">تشتري<br>{g("أوف بلان")}<br>ولا {g("جاهز")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:220px;line-height:1.2;margin-top:30px">20%</div>
<div style="{H};font-size:54px;line-height:1.5">إنجاز لازم قبل ما يسحب المطور من حساب الضمان</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">قانون أبوظبي رقم 2 لسنة 2025</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">6 شهور</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">تصريح تعلّم السياقة صار لين 6 شهور — بدل 3</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times</div></div>''',True)
render(A,'outA1216','/mnt/user-data/outputs/2026-12-16a'); shutil.copy('sheet.jpg','sheet_1216a.jpg')

T=True; B={}
B['post-1']=cover('من 1 يناير 2027',f'قوانين {g("جديدة")}<br>لازم تعرفها','سواقة · رخص · سوبرماركت',T,tot=6)
B['post-2']=(page(head('١',f'رخصتك {g("ومدتها")}')+stack([
 item('key','من سنة لين 10 سنوات','مدة الرخصة حسب عمرك ونوع إقامتك'),
 item('alert','منتهية أكثر من 10 سنوات؟','لازم تعيد الاختبار النظري والعملي'),
 item('cal','تصريح التعلم 6 شهور','قابل للتجديد — بدل 3 شهور قبل')],560)+src('المصادر: Gulf News · Khaleej Times — قرار مجلس الوزراء 174 لسنة 2026'),2,6,1350,T),1350)
B['post-3']=dstat(3,'٢',ltr('75%'),'مب دايماً كافية','في الاختبار العملي الجديد — ممكن تجيب '+ltr('75%')+'<br>وترسب لو سويت غلطة خطيرة.','المصدر: Khaleej Times',tot=6)
B['post-4']=(page(head('٣',f'السوبرماركت {g("يتغير")}','في أبوظبي — المحلات أكبر من 4,000 قدم مربع')+mythfact('الأكل غير الصحي بينمنع من السوبرماركت','ما بينمنع بيعه — بس ما يتحط عند المداخل والكاشير ونهاية الممرات، ولا يطلع بارز في التطبيقات والمواقع',520)+src('المصادر: المكتب الإعلامي لأبوظبي · The National'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'كلها تبدأ {g("مع السنة")}')+timeline([
 ('1 يناير 2027','لائحة المرور التنفيذية الجديدة'),
 ('1 يناير 2027','سياسة عرض الأغذية في سوبرماركتات أبوظبي'),
 ('قبلها','إذا تتعلم سياقة أو رخصتك منتهية… جهّز نفسك')],520)+src('المصادر: Gulf News · Khaleej Times · المكتب الإعلامي لأبوظبي'),5,6,1350,T),1350)
B['post-6']=closing(6,'شارك المعلومة',f'سنة<br><span style="color:{MAR}">جديدة</span>','قوانين جديدة…<br>خلك أول من يعرف.','أرسلها لأحد يتعلم سياقة','المصادر: Gulf News · Khaleej Times · المكتب الإعلامي لأبوظبي · The National — قرار مجلس الوزراء 174 لسنة 2026',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">قوانين تبدأ مع 2027</div></div>
<img src="file:///home/claude/v3/outB1216/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1216','/mnt/user-data/outputs/2026-12-16b'); shutil.copy('sheet.jpg','sheet_1216b.jpg')
print('ok')
