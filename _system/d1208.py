exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover('منطقة الثلاثاء',f'جزيرة {g("الماريه")}<br>قلب المال في أبوظبي','شو يميزها… وكم إيجاراتها؟',T)
A['post-2']=(page(head('١',f'ليش {g("مختلفة")}؟')+stack([
 item('scale','تحت سوق أبوظبي العالمي','الماريه والريم ضمن نطاق المركز المالي ADGM'),
 item('key','تسجيل عقاري خاص','عقاراتها تتسجل عبر منصة ADGM الرقمية AccessRP'),
 item('build','هالأسبوع','تستضيف أسبوع أبوظبي للمال من 7 إلى 10 ديسمبر')],560)+src('المصادر: ADGM · المكتب الإعلامي لأبوظبي · Zawya'),2,6,1350,T),1350)
A['post-3']=(page(head('٢',f'تعرف هالنقطة؟',f'تجميد الإيجارات… والاستثناء')+note(f'قرار عدم زيادة الإيجارات في أبوظبي "لين إشعار آخر" <b>يستثني المجتمعات اللي يديرها سوق أبوظبي العالمي</b>، ومنها الماريه والريم.',600)+note('يعني لو أنت مستأجر هناك، اقرا عقدك زين واسأل قبل التجديد.',860)+src('المصدر: The National'),3,6,1350,T,**SK3),1350)
A['post-4']=(page(head('٣',f'كم {g("الإيجارات")}؟','متوسطات أسعار معروضة')+bigstat('68','ألف درهم سنوياً','متوسط إيجار الاستوديو المعروض',600)+note('متوسط الشقق بشكل عام حوالي 156 ألف — والرقم يرتفع لأن الجزيرة فيها مشاريع فاخرة.',920)+src('المصدر: Property Finder — متوسطات المعروض وقت النشر'),4,6,1350,T),1350)
A['post-5']=(page(head('٤',f'شو {g("قريب")} منك؟')+stack([
 item('tag','ذا جاليريا','مول الجزيرة — مطاعم ومحلات على الواجهة البحرية'),
 item('shield','كليفلاند كلينك أبوظبي','داخل الجزيرة'),
 item('send','دقايق عن الريم ووسط البلد','حوالي 5 دقايق بالسيارة لأبوظبي مول والريم')],560)+src('المصادر: Property Finder'),5,6,1350,T),1350)
A['post-6']=closing(6,'الخلاصة',f'شغل · سكن<br><span style="color:{MAR}">على البحر</span>','جزيرة صغيرة…<br>بس قلب المال في العاصمة.','تدور شقة في الماريه؟ راسلني','المصادر: ADGM · The National · Property Finder · المكتب الإعلامي لأبوظبي · أرقام الإيجار متوسطات معروضة للمنطقة — مب سعر وحدة معينة',T)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:80px;line-height:1.5;margin-top:44px;color:{INK}">تسكن {g("قريب")}<br>من دوامك…<br>ولا تتحمل<br>{g("المشوار")}؟</div></div>''',False)
A['story-2']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('رقم اليوم')}</div>
<div dir="ltr" style="{H};font-size:200px;line-height:1.2;margin-top:30px;color:{MAR}">35,000+</div>
<div style="{H};font-size:56px;line-height:1.5;color:{INK}">مشارك متوقع في أسبوع أبوظبي للمال في جزيرة الماريه</div>
<div style="font-size:30px;color:{MUTE};margin-top:18px">من 175 دولة على الأقل · The National</div></div>''',True)
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div dir="ltr" style="{H};font-size:120px;line-height:1.1;color:{MAR}">ADGM</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">الماريه والريم تحت نطاق سوق أبوظبي العالمي… وعقاراتها تتسجل عبره</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">ADGM · Zawya</div></div>''',False)
render(A,'outA1208','/mnt/user-data/outputs/2026-12-08a'); shutil.copy('sheet.jpg','sheet_1208a.jpg')

T=True; B={}
B['post-1']=cover('قراءة السوق',f'صفقات {g("أقل")}…<br>بس {g("أغلى")}','شو صار في الربع الثالث 2026؟',T)
B['post-2']=(page(head('١',f'عدد الصفقات {g("نزل")}')+bigstat('6,085','صفقة سكنية','في الربع الثالث 2026',600)+note(f'أقل بـ {ltr("19%")} عن الربع الثاني، و{ltr("7%")} عن نفس الفترة من 2025.',900)+src('المصدر: سافيلز عبر Khaleej Times · Gulf News'),2,6,1350,T),1350)
B['post-3']=(page(head('٢',f'بس القيمة {g("ارتفعت")}')+bigstat('21.5','مليار درهم','قيمة المبيعات السكنية في الربع الثالث',600)+note(f'أعلى بـ {ltr("32%")} من الربع الثالث 2025.',900)+src('المصدر: سافيلز عبر Khaleej Times · Gulf News'),3,6,1350,T,**SK3),1350)
B['post-4']=(page(head('٣',f'الصفقات {g("الفخمة")} تضاعفت')+bigstat('582','صفقة','فوق 10 ملايين درهم في الربع الثالث',600)+note(f'{ltr("+104%")} عن السنة اللي طافت، و{ltr("95%")} منها على الخارطة.',900)+src('المصدر: سافيلز عبر Khaleej Times'),4,6,1350,T),1350)
B['post-5']=(page(head('٤',f'والأسعار؟')+stack([
 item('up','الشقق',f'متوسط القيمة {ltr("+9%")} على أساس سنوي'),
 item('up','الفلل والتاون هاوس',f'{ltr("+8%")} — حوالي 18,200 درهم للمتر المربع'),
 item('build','على الخارطة',f'{ltr("81%")} من الصفقات السكنية في الربع الثالث')],560)+src('المصادر: سافيلز · Gulf News'),5,6,1350,T),1350)
B['post-6']=closing(6,'الخلاصة',f'المشتري<br><span style="color:{MAR}">صار أدق</span>','صفقات أقل… بس على عقارات أغلى<br>وأغلبها على الخارطة.','تشوفها فقاعة ولا نضج سوق؟','المصادر: تقرير سافيلز للربع الثالث 2026 عبر Khaleej Times · Gulf News · محتوى توعوي — مب استشارة استثمارية',T)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">صفقات أقل… بس أغلى</div></div>
<img src="file:///home/claude/v3/outB1208/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1208','/mnt/user-data/outputs/2026-12-08b'); shutil.copy('sheet.jpg','sheet_1208b.jpg')
print('ok')
