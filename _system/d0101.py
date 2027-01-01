exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('من الميدان — الجمعة','5',f'أسئلة سمعتها أكثر<br>شي في {g("2026")}','وجوابي المختصر على كل واحد',T,tot=5,fs=200)
A['post-2']=(page(head('١',f'أول {g("ثلاث")} أسئلة')+steps([
 ('الأسعار بتطيح؟','ما أحد يضمن… بس 2026 كانت سنة قوية: 171.26 مليار درهم صفقات في 9 شهور'),
 ('الأجانب يقدرون يشترون؟','إيه، في مناطق الاستثمار… وصارت 50 منطقة'),
 ('كم أحتاج كاش؟','المقدم + الرسوم + هامش لفرق تقييم البنك')],470)+src('المصادر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي'),2,5,1350,T),1350)
A['post-3']=(page(head('٢',f'وآخر {g("سؤالين")}')+steps([
 ('أوف بلان ولا جاهز؟','حسب هدفك… والأوف بلان كان حوالي '+ltr('82%')+' من صفقات السكن في 2026'),
 ('الإيجار بيزيد؟','من 1 يناير 2027 الزيادة صارت حسب مؤشر الإيجارات… التفاصيل في بوست الليلة')],500)+src('المصادر: مركز أبوظبي العقاري · Metropolitan عبر Khaleej Times'),3,5,1350,T),1350)
A['post-4']=(dpage(f'''<div style="position:absolute;right:84px;left:84px;top:300px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">٣ · اللي تعلمته</b></div>
<div style="{H};font-size:68px;line-height:1.45;margin-top:50px;color:#fff">أغلب الناس<br>ما تبي بيت…<br>تبي تطمّن.</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:40px">الأرقام الواضحة والمصدر الموثوق<br>أهم من أي إعلان.</div></div>''',4,5),1350)
A['post-5']=closing(5,'سؤالك؟',f'اسألني<br><span style="color:{MAR}">في التعليقات</span>','شو السؤال اللي ودك تعرف جوابه في 2027؟','اكتب سؤالك أو راسلني','المصادر: مركز أبوظبي العقاري عبر المكتب الإعلامي لأبوظبي · Metropolitan عبر Khaleej Times',T,tot=5)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:72px;line-height:1.5;margin-top:44px;color:{INK}">إيجارك…<br>أقل من السوق<br>ولا {g("أعلى")}؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">20%</div>
<div style="{H};font-size:52px;line-height:1.5">أقصى زيادة إيجار سكني<br>عند التجديد في أبوظبي من اليوم</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مركز أبوظبي العقاري · سوق أبوظبي العالمي</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:110px;line-height:1.2;color:{MAR}">90</div></div>
<div style="{H};font-size:50px;line-height:1.5;margin-top:44px;color:{INK}">يوم قبل نهاية عقدك…<br>تثبت لك أقصى زيادة<br>في حاسبة مؤشر الإيجارات</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times</div></div>''',True)
render(A,'outA0101','/mnt/user-data/outputs/2027-01-01a'); shutil.copy('sheet.jpg','sheet_0101a.jpg')

T=True; B={}
B['post-1']=cover('نظام جديد — من اليوم',f'زيادة الإيجار<br>صارت {g("بالمؤشر")}','مؤشر الإيجارات السكنية في أبوظبي — من 1 يناير 2027',T)
B['post-2']=(page(head('١',f'شو {g("تغيّر")}؟','تجميد الزيادة اللي بدأ في يونيو 2026 انتهى')+bigstat(ltr('20%'),'الحد الأعلى','للزيادة عند التجديد… والأدنى صفر',560)+note('الحد الأقصى للزيادة يعتمد على مقارنة إيجارك الحالي بمؤشر الإيجارات لعقارات مشابهة.',860)+src('المصادر: مركز أبوظبي العقاري وسوق أبوظبي العالمي عبر المكتب الإعلامي لأبوظبي · The National'),2,6,1350,T),1350)
def r5(t,v,last=False): return f'<div style="display:flex;align-items:center;justify-content:space-between;padding:16px 30px;{"" if last else "border-bottom:1px solid "+LINE}"><div style="font-family:Kufi;font-weight:500;font-size:27px;color:{INK}">{t}</div><div dir="ltr" style="{H};font-size:38px;color:{MAR}">{v}</div></div>'
B['post-3']=(page(head('٢',f'الشرائح {g("الخمس")}','إيجارك الحالي مقارنة بالمؤشر ← أقصى زيادة')+f'''<div style="position:absolute;right:84px;left:84px;top:500px;{CARD};padding:4px 0">
{r5('مساوي أو أعلى، أو أقل لين '+ltr('5%'),'0%')}
{r5('أقل بأكثر من '+ltr('5%')+' لين '+ltr('15%'),'5%')}
{r5('أقل بأكثر من '+ltr('15%')+' لين '+ltr('25%'),'10%')}
{r5('أقل بأكثر من '+ltr('25%')+' لين '+ltr('40%'),'15%')}
{r5('أقل بأكثر من '+ltr('40%'),'20%',True)}</div>'''+src('المصدر: مركز أبوظبي العقاري وسوق أبوظبي العالمي عبر المكتب الإعلامي لأبوظبي'),3,6,1350,T),1350)
B['post-4']=(page(head('٣',f'كيف {g("تعرف")} زيادتك؟')+steps([
 ('الحاسبة الرسمية','على موقع مركز أبوظبي العقاري، أو AccessRP لسوق أبوظبي العالمي'),
 ('ثلاث معلومات','رقم العقد، تاريخ الانتهاء، وقيمة العقد الحالية'),
 ('النتيجة تثبت','قبل 90 يوم من نهاية العقد')],500)+src('المصادر: المكتب الإعلامي لأبوظبي · Khaleej Times'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'انتبه {g("لهذي")}')+stack([
 item('search','الريم والماريه','تحت سوق أبوظبي العالمي… ومؤشرها عبر AccessRP'),
 item('tag','العقود غير السكنية','الحد الأقصى للزيادة 5% سنوياً'),
 item('alert','المؤشر مب سعر','ما يحدد إيجار عقارك… يحدد أقصى زيادة عند التجديد')],520)+src('المصادر: Khaleej Times · Gulf News'),5,6,1350,T),1350)
B['post-6']=closing(6,'مستأجر أو مالك؟',f'شيّك المؤشر<br><span style="color:{MAR}">قبل التجديد</span>','اعرف حقك قبل لا تتفاوض…<br>الحاسبة مجانية.','عندك سؤال عن عقدك؟ راسلني','المصادر: مركز أبوظبي العقاري وسوق أبوظبي العالمي عبر المكتب الإعلامي لأبوظبي · The National · Khaleej Times · Gulf News',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:66px;line-height:1.4;margin-top:24px;color:{INK}">زيادة الإيجار صارت بالمؤشر</div></div>
<img src="file:///home/claude/v3/outB0101/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB0101','/mnt/user-data/outputs/2027-01-01b'); shutil.copy('sheet.jpg','sheet_0101b.jpg')
print('ok')
