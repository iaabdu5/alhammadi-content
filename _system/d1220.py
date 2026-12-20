exec(open('/home/claude/v3/h4.py').read())
T=False; A={}
A['post-1']=cover_split('أرقام الأحد','121',f'جنسية تشتري<br>عقار في {g("أبوظبي")}','مين يستثمر في سوق العاصمة؟',T,tot=5,fs=230)
A['post-2']=(page(head('١',f'الجنسيات {g("تزيد")}','عدد جنسيات المستثمرين غير المقيمين')+timeline([
 ('النص الأول 2025','82 جنسية'),
 ('النص الأول 2026','116 جنسية'),
 ('أول 9 شهور 2026','121 جنسية')],520)+src('المصادر: Gulf News · The National · Khaleej Times — بيانات مركز أبوظبي العقاري'),2,5,1350,T),1350)
A['post-3']=dstat(3,'٢','17.22','مليار درهم','استثمار مباشر من أفراد غير مقيمين خلال أول 9 شهور<br>من السنة، يعني أكثر من ضعف إجمالي 2025 كله.','المصدر: المكتب الإعلامي لأبوظبي — مركز أبوظبي العقاري',tot=5)
A['post-4']=(page(head('٣',f'مين {g("يتصدر")}؟','أبرز مصادر الاستثمار بالقيمة')+stack([
 item('up','بريطانيا · الصين · روسيا','في مقدمة القائمة'),
 item('scale','أمريكا · فرنسا · ألمانيا','من أبرز المصادر بعد'),
 item('key','المناطق الاستثمارية','استثمار أجنبي بـ 86.11 مليار درهم')],560)+src('المصادر: Khaleej Times · Arab News · المكتب الإعلامي لأبوظبي'),4,5,1350,T),1350)
A['post-5']=closing(5,'الخلاصة',f'سوق<br><span style="color:{MAR}">عالمي</span>','121 جنسية…<br>وأبوظبي على خريطة المستثمرين.','تبي تستثمر؟ راسلني','المصادر: المكتب الإعلامي لأبوظبي · Gulf News · The National · Khaleej Times · Arab News — بيانات مركز أبوظبي العقاري',T,tot=5)
A['story-1']=story(f'''<div style="position:absolute;right:100px;left:100px;top:420px;text-align:center"><div>{pill('سؤال اليوم')}</div>
<div style="{H};font-size:74px;line-height:1.5;margin-top:44px;color:{INK}">تتوقع أي<br>{g("جنسية")} تستثمر<br>أكثر في أبوظبي؟</div></div>''',False)
A['story-2']=dstory(f'''<div style="position:absolute;right:100px;left:100px;top:470px;text-align:center">
<div style="font-family:Kufi;font-weight:700;font-size:36px;color:{GOLD[3]}">رقم اليوم</div>
<div dir="ltr" style="{H};font-size:230px;line-height:1.2;margin-top:30px">121</div>
<div style="{H};font-size:54px;line-height:1.5">جنسية استثمرت في عقار أبوظبي<br>خلال أول 9 شهور من 2026</div>
<div style="font-size:30px;color:{GOLD[4]};margin-top:22px">مركز أبوظبي العقاري</div></div>''')
A['story-3']=story(f'''<div style="position:absolute;right:100px;left:100px;top:380px;text-align:center"><div>{pill('تعرف؟')}</div>
<div style="{CARD};display:inline-block;padding:40px 70px;margin-top:50px"><div style="{H};font-size:110px;line-height:1.1;color:{MAR}">النسخة 10</div></div>
<div style="{H};font-size:52px;line-height:1.5;margin-top:44px;color:{INK}">مهرجان أم الإمارات على كورنيش أبوظبي لين 3 يناير</div>
<div style="font-size:30px;color:{MUTE};margin-top:12px">Khaleej Times · Gulf News</div></div>''',True)
render(A,'outA1220','/mnt/user-data/outputs/2026-12-20a'); shutil.copy('sheet.jpg','sheet_1220a.jpg')

T=True; B={}
B['post-1']=cover('وجهة أبوظبي',f'مهرجان أم الإمارات<br>على {g("الكورنيش")}','النسخة العاشرة — لين 3 يناير 2027',T,tot=5)
B['post-2']=(page(head('١',f'متى {g("ووين")}؟')+timeline([
 ('9 ديسمبر','بداية المهرجان على كورنيش أبوظبي'),
 ('كل يوم','من 4 العصر لين 12 الليل'),
 ('3 يناير 2027','آخر يوم')],520)+src('المصادر: Gulf News · Khaleej Times'),2,5,1350,T),1350)
B['post-3']=(page(head('٢',f'شو {g("تلقى")}؟','3 مناطق على الكورنيش')+stack([
 item('up','ألعاب وملاهي','وألعاب أركيد'),
 item('build','سينما في الهوا الطلق','وعروض حيّة'),
 item('tag','تسوق ومطاعم','الدفع إلكتروني فقط — بدون كاش')],560)+src('المصادر: Gulf News · Khaleej Times'),3,5,1350,T),1350)
B['post-4']=dstat(4,'٣','266','ألف زائر في النسخة الماضية','وأكثر من 490 عرض خلال المهرجان.<br>والنسخة هاذي فيها احتفال ليلة رأس السنة.','المصادر: Khaleej Times · Gulf News',tot=5)
B['post-5']=closing(5,'ويكند العيلة',f'الكورنيش<br><span style="color:{MAR}">يناديك</span>','ألعاب، أكل، وعروض…<br>كل ليلة لين نص الليل.','منشن اللي بتروح معاه','المصادر: Gulf News · Khaleej Times',T,tot=5)
B['story-4']=story(f'''<div style="position:absolute;right:100px;left:100px;top:250px;text-align:center"><div>{pill('بوست جديد')}</div>
<div style="{H};font-size:70px;line-height:1.4;margin-top:24px;color:{INK}">مهرجان أم الإمارات</div></div>
<img src="file:///home/claude/v3/outB1220/post-1.png" style="position:absolute;left:230px;top:620px;width:620px;height:775px;object-fit:cover;border-radius:36px;box-shadow:0 30px 70px rgba(120,70,30,.18)">
<div style="position:absolute;right:100px;left:100px;top:1440px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{ic('arrowd',MAR,40,1.8)}البوست في البروفايل</div>''',True,skyline=False)
render(B,'outB1220','/mnt/user-data/outputs/2026-12-20b'); shutil.copy('sheet.jpg','sheet_1220b.jpg')
print('ok')
