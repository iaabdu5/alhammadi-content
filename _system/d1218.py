exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('من الميدان',ltr('5'),f'نصايح {g("تفاوض")}<br>قبل لا توقّع','شراء أو إيجار — من الشغل اليومي',T,fs=210)
A['post-2']=(page(head('١',f'قبل {g("أول")} كلمة')+steps([
 ('اعرف السعر الحقيقي','قارن بصفقات مسجلة فعلاً — مب بأسعار الإعلانات'),
 ('لا تبيّن إنك مستعجل','الاستعجال يضعّف موقفك'),
 ('فاوض على أكثر من السعر','الدفعات، الصيانة، موعد التسليم أو الدخول')],520)+src('نصايح عامة من الميدان'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'خرافة {g("شايعة")}')+mythfact('السعر اللي في الإعلان هو السعر النهائي','الإعلان بداية النقاش — السعر النهائي يطلع من الصفقات المسجلة وظروف البايع أو المالك',500)+src('نصايح عامة من الميدان'),3,6,1350,T),1350)
A['post-4']=(page(head('٣',f'قوّي {g("موقفك")}')+stack([
 item('key','جهّز تمويلك من قبل','الموافقة المبدئية تخلي عرضك جدّي'),
 item('scale','قدّم عرض واضح ومكتوب','مع مدة للرد'),
 item('shield','كل اتفاق في العقد','الكلام الشفهي ما يحميك')],560)+src('نصايح عامة من الميدان'),4,6,1350,T),1350)
A['post-5']=dstat(5,'٤',ltr('0%'),'زيادة الإيجار عند التجديد','في أبوظبي الزيادة السنوية صارت صفر من يونيو 2026<br>لين إشعار آخر — الإيجار السابق هو المرجع.','المصادر: Gulf News · Khaleej Times — قرار مركز أبوظبي العقاري')
A['post-6']=closing(6,'الخلاصة',f'فاوض<br><span style="color:{MAR}">بهدوء</span>','المعلومة قوتك…<br>والعقد ضمانك.','تبي أحد يفاوض عنك؟ راسلني','المصادر: Gulf News · Khaleej Times — نصايح عامة من الميدان، مب استشارة قانونية',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:78px;line-height:1.5;margin-top:44px;color:{INK}">{g("تفاوض")}<br>ولا تدفع<br>اللي ينطلب؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:210px;line-height:1.2;margin-top:30px">3,302</div>
<div style="{H};font-size:54px;line-height:1.5">وسيط عقاري مرخّص في أبوظبي<br>حسب أرقام النص الأول من 2026</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:130px;line-height:1.1;color:{MAR}">0%</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">زيادة الإيجار المسموحة عند التجديد في أبوظبي — لين إشعار آخر</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Gulf News · Khaleej Times</div></div>''',True)
render(A,'outA1218','/mnt/user-data/outputs/2026-12-18a'); shutil.copy('sheet.jpg','sheet_1218a.jpg')

T=True; B={}
B['post-1']=cover('أخبار المهنة',f'الوسيط العقاري<br>{g("يتغير")} في أبوظبي','منهج ترخيص إلزامي جديد من مركز أبوظبي العقاري',T,tot=5)
B['post-2']=(page(head('١',f'شو {g("الجديد")}؟','منهج إلزامي يبدل كورس الوساطة القديم')+stack([
 item('build','قانون، تشغيل، أخلاقيات، سوق','كل اللي يحتاجه الوسيط'),
 item('search','محاكاة صفقة + اختبار نهائي','قبل ما ينجح'),
 item('shield','شهادة وسيط معتمد','تتجدد كل سنة مع تغيّر الأنظمة')],560)+src('المصدر: مركز أبوظبي العقاري'),2,5,1350,T),1350)
B['post-3']=dstat(3,'٢','3,677','رخصة لمهنيين عقاريين','خلال أول 9 شهور من 2026<br>بزيادة '+ltr('32%')+' عن نفس الفترة من 2025.','المصدر: وام — بيانات مركز أبوظبي العقاري',tot=5)
B['post-4']=(page(head('٣',f'مع {g("مين")}؟','مذكرات تفاهم وقّعها المركز')+timeline([
 ('مواهب','برنامج تجريبي لـ 60 مواطن في الوساطة العقارية'),
 ('ThinkProp','تحويل المنهج لتدريب عملي'),
 ('كلية أبوظبي للإدارة','ربط الدراسة بمعايير السوق والأبحاث')],520)+src('المصدر: مركز أبوظبي العقاري'),4,5,1350,T),1350)
B['post-5']=closing(5,'الخلاصة',f'مهنة<br><span style="color:{MAR}">تكبر</span>','سوق أكبر…<br>ومعايير أعلى للوسطاء.','عندك سؤال عن السوق؟ راسلني','المصادر: مركز أبوظبي العقاري · وام',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">الوسيط العقاري يتغير</div></div>
<img src="file:///home/claude/v3/outB1218/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1218','/mnt/user-data/outputs/2026-12-18b'); shutil.copy('sheet.jpg','sheet_1218b.jpg')
print('ok')
