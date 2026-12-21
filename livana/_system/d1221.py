from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Aldar / Arada announcement, 17 Dec 2026 (WAM, MEED, Masdarak) · Drawing is an impression'
S2='Source: Abu Dhabi Media Office (island masterplan, 13 Jun 2023), Modon (island guide, 2026) · Drawing is an impression'
KC='.k{left:0;right:0;top:300px;text-align:center}.h{left:0;right:0;top:345px;text-align:center;font:800 82px/1.28 TJ,MS}.h span{color:#B99A5B}.cta{left:0;right:0;top:1620px;text-align:center}'

# A1 heartbeat line broken by a giant 100, hospital scene below
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}.h{left:0;right:0;top:252px;text-align:center;font:800 76px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:455px;text-align:center;font:500 31px CG;font-style:italic;color:#888}
.e{left:0;top:500px}.big{left:0;right:0;top:540px;text-align:center;font:300 210px/1 MS;color:#B99A5B;letter-spacing:-6px}
.u{left:0;right:0;top:748px;text-align:center}.u b{font:500 19px MS;letter-spacing:9px}.u span{font:700 30px TJ;color:#555;margin-left:18px}
.sv{left:0;top:745px}
''',f'''<div class="abs k"><span class="kick">YAS ISLAND · NEWS</span></div>
<div class="abs h a">جزيرة ياس<br><span>بيصير فيها مستشفى جديد</span></div>
<div class="abs en">A new multi-specialty hospital is coming to Yas Island</div>
<div class="abs e">{_svg(1080,260,ecg(-10,310,150,1,1)+ecg(770,1090,150,1,1))}</div>
<div class="abs big">100</div><div class="abs u"><b>BEDS</b><span class="a">سرير</span></div>
<div class="abs sv">{_svg(1080,500,hospital_scene(1080,500))}</div>
<div class="src">{S1}</div>''')

# A2 infographic shaped as a big medical cross
cx,cy,t=540,440,142
sv=plus(cx,cy,3*t,t,'#fff',2.4)+plus(cx,cy,3*t-14,t-14,'none',1.2,L)+f'<rect x="{cx-t+14}" y="{cy-t+14}" width="{2*t-28}" height="{2*t-28}" fill="{G}" stroke="none"/>'
sv+=f'<path d="M{cx} {cy+66} C{cx-110} {cy-10} {cx-74} {cy-84} {cx} {cy-34} C{cx+74} {cy-84} {cx+110} {cy-10} {cx} {cy+66} Z" stroke="#fff" stroke-width="3"/><path d="M{cx-66} {cy+4} H{cx-26} l10 -22 l18 44 l12 -22 H{cx+66}" stroke="#fff" stroke-width="3"/>'
cell=lambda x,y,n,e,a:f'<div class="abs c" style="left:{x-142}px;top:{y+335-80}px"><b>{n}</b><i>{e}</i><p class="a">{a}</p></div>'
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:335px}.c{width:284px;text-align:center}.c b{display:block;font:300 88px/1 MS;letter-spacing:-3px}.c i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:8px 0 6px}.c p{font:700 27px/1.25 TJ,MS}
''',f'''<div class="abs k"><span class="kick">REEM HOSPITAL · YAS</span></div>
<div class="abs h a">المستشفى <span>بالأرقام</span></div>
<div class="abs sv">{_svg(1080,880,sv)}</div>
{cell(540,156,'100','BEDS','سرير')}{cell(824,440,'5','OPERATING ROOMS','غرف عمليات')}{cell(256,440,'75+','CLINICS &amp; THERAPY','عيادة وغرفة علاج')}{cell(540,724,'2030','TARGET OPENING','الافتتاح المستهدف')}
<div class="src">{S1}</div>''')

# A3 three linked rings (who does what) + three "what it means" lines
sv=''.join(f'<circle cx="{x}" cy="190" r="168" stroke-width="{3 if i==1 else 2.4}" fill="{f}" fill-opacity=".6"/><circle cx="{x}" cy="190" r="154" stroke="{L}"/>' for i,(x,f) in enumerate(((240,'#fff'),(540,'#FBF5E6'),(840,'#fff'))))
R=[(840,'الدار','ALDAR','الأرض والتمويل،<br>وتبقى المالك'),(540,'أرادَ','ARADA','إدارة التطوير<br>والتسليم'),(240,'مستشفى ريم','REEM HOSPITAL','التشغيل بعقد<br>إيجار طويل')]
rg=''.join(f'<div class="abs r" style="left:{x-140}px"><p class="a">{a}</p><i>{e}</i><span class="a">{d}</span></div>' for x,a,e,d in R)
M=[('خدمة طبية متخصصة داخل ياس','لما يفتح، مو لازم تطلع من الجزيرة لكل موعد'),('جيران جدد','الموقع بجوار 3 أراضي سكنية استحوذت عليها أرادَ'),('خلّ الموعد في بالك','الافتتاح المستهدف 2030، فلا تحسبه خدمة جاهزة اليوم')]
ms=''.join(f'<div class="abs m a" style="top:{825+i*92}px"><em>{_svg(34,34,plus(17,17,15,5,G,0,"none"))}</em><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(M))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 54px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:335px}.r{width:280px;top:445px;text-align:center}.r p{font:800 38px/1.2 TJ,MS}.r i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:6px 0 10px}.r span{font:500 24px/1.4 TJ,MS;color:#555;display:block}
.h2{right:90px;top:745px;font:800 40px TJ,MS}
.m{left:90px;right:90px;display:flex;gap:22px;align-items:flex-start}.m em{margin-top:8px}.m p{font:800 29px/1.3 TJ,MS}.m span{font:500 24px/1.35 TJ,MS;color:#666}
.cta{left:0;right:0;top:1140px;text-align:center}
''',f'''<div class="abs k"><span class="kick">WHO DOES WHAT</span></div>
<div class="abs h a">مين يسوي <span>شو؟</span></div>
<div class="abs sv">{_svg(1080,380,sv)}</div>{rg}
<div class="abs h2 a">وشو يعني <span class="gold">لساكن ياس؟</span></div>{ms}
<div class="abs cta"><span class="pill a">تدوّر بيت في ياس؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# B1 Hudayriyat cover: giant wave + surfer, bridge on horizon
page('b1.html','''
.k{right:90px;top:212px}.h{right:90px;top:250px;text-align:right;font:800 78px/1.22 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:450px;font:500 31px CG;font-style:italic;color:#888}
.big{left:84px;top:235px;font:300 220px/1 MS;color:#B99A5B;letter-spacing:-8px}.yl{left:92px;top:462px}.yl b{display:block;font:500 17px MS;letter-spacing:5px}.yl span{font:700 28px TJ;color:#555}
.sv{left:0;top:560px}
''',f'''<div class="abs k"><span class="kick">DISCOVER WITH LIVANA</span></div>
<div class="abs h a">اكتشف<br><span>جزيرة الحديريات</span></div>
<div class="abs en">Al Hudayriyat Island, Abu Dhabi</div>
<div class="abs big">51</div><div class="abs yl"><b>MILLION SQ M</b><span class="a">مليون متر مربع</span></div>
<div class="abs sv">{_svg(1080,660,DEFS+sun(880,250,230)+susp_bridge(760,1100,300,120)+big_wave(1080,640)+surfer(700,556,.95,14))}</div>
<div class="src">{S2}</div>''',corners=False)

# B2 bicycle with numbers in the wheels + "open now" grid
O=[('سيرف أبوظبي','SURF ABU DHABI','مسبح أمواج'),('مرسانا','MARSANA','شاطئ ومطاعم'),('سيركت إكس','CIRCUIT X','سكيت وBMX ومائيات'),('تريل إكس','TRAIL X','15 كم دراجات جبلية'),('منتزه OCR','OCR PARK','مسار حواجز رياضي'),('باب النجوم','BAB AL NOJOUM','تخييم فاخر')]
g=''.join(f'<div class="abs o" style="right:{90+(i%2)*460}px;top:{905+(i//2)*88}px"><em>{_svg(44,44,tick_circle(22,22,20))}</em><div class="a"><p>{a} <u>{d}</u></p><i>{e}</i></div></div>' for i,(a,e,d) in enumerate(O))
page('b2.html','''
.k{right:90px;top:200px}.h{right:90px;top:234px;text-align:right;font:800 54px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:280px}.w{width:300px;text-align:center;top:560px}.w b{display:block;font:300 92px/1 MS;letter-spacing:-3px}.w i{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin:6px 0}.w span{font:700 25px/1.3 TJ,MS;display:block}
.h2{right:90px;top:832px;font:800 36px TJ,MS}
.o{width:440px;display:flex;gap:16px;direction:rtl;align-items:flex-start}.o p{font:800 26px/1.3 TJ,MS;white-space:nowrap}.o u{text-decoration:none;font:500 20px TJ,MS;color:#666;margin-right:4px}.o i{font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
''',f'''<div class="abs k"><span class="kick">LIFE ON THE ISLAND</span></div>
<div class="abs h a">جزيرة <span>تتحرك فيها</span></div>
<div class="abs sv">{_svg(1080,540,bicycle(290,330,195,500))}</div>
<div class="abs w" style="left:140px"><b>220</b><i>KM</i><span class="a">شبكة مسارات<br>الدراجات</span></div>
<div class="abs w" style="left:640px"><b>16</b><i>KM</i><span class="a">شواطئ حسب<br>المخطط الرئيسي</span></div>
<div class="abs h2 a">شو تقدر تزور <span class="gold">الحين؟</span></div>{g}
<div class="src">{S2}</div>''')

# B3 four surfboards
B=[('المشوار','COMMUTE','جرّب الطريق لدوامك وقت الزحمة'),('المرافق','AMENITIES','شو مفتوح الحين، وشو لسا مخطط له؟'),('التسليم','HANDOVER','اعتمد التاريخ المكتوب في العقد'),('التملك','OWNERSHIP','تملك حر لكل الجنسيات، حسب مدن')]
sv='';tx=''
for i,(a,e,d) in enumerate(B):
    x=1080-(186+i*236); y=[40,0,40,0][i]
    sv+=surfboard(x,y,196,570,'#FBF5E6' if i%2 else '#fff')
    tx+=f'<div class="abs n" style="left:{x-98}px;top:{390+y+190}px"><b>{i+1}</b><p class="a">{a}</p><i>{e}</i></div><div class="abs d a" style="left:{x-104}px">{d}</div>'
page('b3.html','''
.k{left:0;right:0;top:205px;text-align:center}.h{left:0;right:0;top:240px;text-align:center;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:390px}.n{width:196px;text-align:center}.n b{display:block;font:300 100px/1 MS;color:#B99A5B}.n p{font:800 35px/1.2 TJ,MS;margin-top:10px}.n i{font:500 11px MS;letter-spacing:3px;color:#999;font-style:normal}
.d{width:208px;top:1015px;text-align:center;font:500 23px/1.45 TJ,MS;color:#444}
.cta{left:0;right:0;top:1160px;text-align:center}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU BUY ON THE ISLAND</span></div>
<div class="abs h a">عجبتك؟ <span>اسأل عن هالـ 4 أول</span></div>
<div class="abs sv">{_svg(1080,630,sv+f'<path d="M50 612 q60 -16 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" stroke="{L}"/>')}</div>{tx}
<div class="abs cta"><span class="pill a">تبي بيت في الحديريات؟ راسلنا</span></div>
<div class="src">Source: Modon (ownership) · General guidance · Livana Real Estate</div>''')

# ===== STORIES
sp=''.join(star4(x,y,r) for x,y,r in ((360,420,9),(480,300,12),(640,260,8),(720,400,11),(560,190,9),(330,560,7),(800,540,8)))
page('s1.html',SC+'''
.sv{left:0;top:290px}.h{left:0;right:0;top:1360px;text-align:center;font:800 100px/1.2 TJ,MS;color:#B99A5B}
.d{left:110px;right:110px;top:1500px;text-align:center;font:700 40px/1.6 TJ,MS}.en{left:0;right:0;top:1650px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,1040,snow_globe(540,440,400)+sp)}</div>
<div class="abs h a">صباح الخير</div><div class="abs d a">شتانا في أبوظبي: شمس حلوة ونهار قصير<br>ناوي تعاين بيت؟ روح الصبح</div><div class="abs en">Good morning, Abu Dhabi · Monday</div>''',story=True)

page('s2.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.w{left:0;right:0;top:340px;text-align:center;font:300 84px/1.1 MS;letter-spacing:8px}.ph{left:0;right:0;top:450px;text-align:center;font:500 30px CG;font-style:italic;color:#999}
.sv{left:0;top:530px}.wa{left:0;right:0;top:1270px;text-align:center;font:800 78px TJ,MS;color:#B99A5B}
.m{left:140px;right:140px;top:1390px;text-align:center;font:500 38px/1.6 TJ,MS}
.ex{left:140px;right:140px;top:1560px;text-align:center;font:500 30px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:24px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs w">CATCHMENT</div><div class="abs ph">/ˈkætʃ.mənt/</div>
<div class="abs sv">{_svg(1080,720,catchment(540,355,345))}</div>
<div class="abs wa a">نطاق الخدمة</div>
<div class="abs m a">المنطقة اللي يخدمها مستشفى أو مدرسة أو مول، والبيوت اللي حواليه</div>
<div class="abs ex a">اسأل: بيتي داخل نطاق أقرب مدرسة ومستشفى؟</div>''',story=True)

page('s3.html',SC+KC+'''
.sv{left:0;top:620px}.n{left:0;right:0;top:850px;text-align:center;font:300 200px/1 MS;color:#111;letter-spacing:-6px}.u{left:0;right:0;top:1055px;text-align:center;font:500 22px MS;letter-spacing:10px;color:#B99A5B}
.t{left:0;right:0;top:1490px;text-align:center;font:700 42px TJ,MS}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">جزيرة ياس<br><span>ومستشفى جديد</span></div>
<div class="abs sv">{_svg(1080,820,plus(540,365,350,190,'#FDFAF3',3)+plus(540,365,332,172,'none',1.3,L)+ecg(-10,1090,640,3,.8,3))}</div>
<div class="abs n">100</div><div class="abs u">BEDS</div>
<div class="abs t a">متى يفتح؟ ومين يشغّله؟</div>
<div class="abs cta"><span class="pill a">التفاصيل في آخر بوست</span></div>''',story=True)

page('s4.html',SC+KC+'''
.h{font-size:70px}svg{overflow:visible}
.sv{left:0;top:660px}.n{left:0;right:0;top:1200px;text-align:center;font:300 230px/1 MS;color:#B99A5B;letter-spacing:-8px}.u{left:0;right:0;top:1440px;text-align:center;font:500 20px MS;letter-spacing:8px}
.d{left:130px;right:130px;top:1500px;text-align:center;font:500 38px/1.55 TJ,MS;color:#444}.s{left:0;right:0;top:1700px;text-align:center;font:400 15px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW · هل تعلم</span></div>
<div class="abs h a">كم طول مسارات الدراجات<br><span>في جزيرة الحديريات؟</span></div>
<div class="abs sv">{_svg(1080,540,DEFS+sun(540,220,260)+bicycle(290,300,190,500)+f'<path d="M40 492 H1040"/><path d="M90 516 H990" stroke="{L}" stroke-dasharray="30 20"/>')}</div>
<div class="abs n">220</div><div class="abs u">KM CYCLING NETWORK</div>
<div class="abs d a">كيلومتر، أطول من الطريق<br>بين أبوظبي ودبي</div>
<div class="abs s">Source: Abu Dhabi Media Office, Modon</div>''',story=True)

I=[('أقرب طوارئ','كم دقيقة وقت الزحمة؟'),('عيادة وصيدلية','مشي ولا سيارة؟'),('مدرسة وحضانة','فيها مكان لعيالك؟'),('سوبرماركت','مفتوح الحين أو قريباً؟'),('طريق الدوام','جربه الساعة 7 الصبح')]
li=''.join(f'<div class="abs it a" style="top:{800+i*150}px"><b></b><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(I))
page('s5.html',SC+KC+'''
.h{font-size:72px}
.sv{left:0;top:600px}.pl{left:0;top:600px}
.it{left:190px;right:190px;display:flex;gap:28px;align-items:center;border-bottom:1px solid #E6DAC0;height:138px}.it b{flex:none;width:54px;height:54px;border:2.5px solid #B99A5B;border-radius:50%}
.it p{font:800 40px/1.25 TJ,MS}.it span{font:500 30px TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · قائمة</span></div>
<div class="abs h a">قبل لا تشتري<br><span>شيّك على الخدمات القريبة</span></div>
<div class="abs sv">{_svg(1080,1060,first_aid(110,110,860,870))}</div>
{li}''',story=True)

page('s6.html',SC+KC+'''
.sv{left:0;top:640px}.n{left:0;right:0;top:850px;text-align:center;font:300 150px/1 MS;color:#111}.t{left:0;right:0;top:1500px;text-align:center;font:700 42px TJ,MS}
''',f'''<div class="abs k"><span class="kick">DISCOVER WITH LIVANA</span></div>
<div class="abs h a">بوست الليلة<br><span>جزيرة الحديريات</span></div>
<div class="abs sv">{_svg(1080,800,DEFS+sun(540,330,330)+'<g transform="rotate(-16 330 700)">'+surfboard(330,90,200,640)+'</g><g transform="rotate(16 750 700)">'+surfboard(750,90,200,640,'#FBF5E6')+'</g>'+surfboard(540,30,220,720)+f'<path d="M80 748 q60 -40 230 -30 t230 6 t230 -4 t230 26 V800 H80 Z" fill="#FBF5E6"/>'+umbrella(930,730,170,90))}</div>
<div class="abs t a">أرقامها، وشو تزور فيها، وشو تسأل قبل الشراء</div>
<div class="abs cta"><span class="pill a">شوف البوست الجديد</span></div>''',story=True)
