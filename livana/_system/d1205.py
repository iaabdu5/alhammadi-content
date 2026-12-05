from v4 import *
from art import _svg
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Abu Dhabi Media Office / ADGM — Abu Dhabi Finance Week 2026 programme'

# ---------- X1: cover, stage drawing band on top, date block + headline below ----------
page('x1.html','''
.band{left:0;right:0;top:190px;height:560px}
.l1{left:90px;right:90px;top:760px}
.k{right:90px;top:800px}
.h{right:90px;top:845px;text-align:right;font:800 58px/1.35 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:1030px;font:500 28px CG;font-style:italic;color:#888}
.dt{left:86px;top:845px;font:300 100px/1 MS;letter-spacing:-2px}
.dm{left:96px;top:965px;font:500 20px MS;letter-spacing:8px;color:#B99A5B}
.dv{left:96px;top:1002px;font:500 20px MS;letter-spacing:4px;color:#666}
.sw{left:90px;top:1150px;font:500 18px MS;letter-spacing:5px;color:#B99A5B}
''',f'''<div class="abs band">{stage_scene(1080,560)}</div>
<div class="abs hl l1"></div>
<div class="abs k"><span class="kick">THE WEEK AHEAD</span></div>
<div class="abs h a">أسبوع أبوظبي المالي<br><span>يبدأ الإثنين</span></div>
<div class="abs en">Abu Dhabi Finance Week returns</div>
<div class="abs dt">7—10</div>
<div class="abs dm">DECEMBER 2026</div>
<div class="abs dv">ADFW · HOSTED BY ADGM</div>
<div class="abs sw">4 DAYS · SWIPE</div>
<div class="src">{SRC}</div>''')

# ---------- X2: agenda with vertical rail, day blocks ----------
DAYS=[('MON','7','الاقتصاد والأسواق العالمية','اقتصاد أبوظبي، الأسواق العالمية والتوجهات الكبرى','Falcon Economy · global markets'),
      ('TUE','8','الأصول والثروات','إدارة الأصول، الأسواق الخاصة والثروات','Asset management · private markets · wealth'),
      ('WED','9','التقنية والابتكار','الذكاء الاصطناعي، التكنولوجيا المالية والأصول الرقمية','AI · fintech · digital assets'),
      ('THU','10','الاستدامة','التمويل المستدام والمرونة الاقتصادية طويلة المدى','Sustainable finance · resilience')]
rows=''
for i,(d,n,t,s,e) in enumerate(DAYS):
    y=420+i*215
    rows+=f'''<div class="abs dd" style="top:{y}px"><b>{n}</b><span>{d} · DEC</span></div>
<div class="abs dot{' on' if i==0 else ''}" style="top:{y+34}px"></div>
<div class="abs tx a" style="top:{y}px"><small>{N('DAY 0'+str(i+1))}</small><div>{t}</div><p>{s}</p><i>{e}</i></div>'''
page('x2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 66px TJ,MS}.h span{color:#B99A5B}
.rail{left:300px;top:440px;height:700px;width:0;border-left:2px solid #E6DAC0}
.dd{left:90px;width:170px;text-align:left}
.dd b{display:block;font:300 96px/1 MS}
.dd span{font:500 17px MS;letter-spacing:5px;color:#B99A5B}
.dot{left:290px;width:22px;height:22px;border-radius:50%;border:2px solid #B99A5B;background:#fff}
.dot.on{background:#B99A5B}
.tx{right:90px;width:640px;text-align:right}
.tx small{font:600 15px MS;letter-spacing:5px;color:#B99A5B}
.tx div{font:800 38px/1.3 TJ,MS;margin-top:4px}
.tx p{font:500 26px/1.45 TJ,MS;color:#555;margin-top:6px}
.tx i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#999;margin-top:2px}
''',f'''<div class="abs k"><span class="kick">AGENDA · 4 DAYS</span></div>
<div class="abs h a">كل يوم <span>له محور</span></div>
<div class="abs rail"></div>{rows}
<div class="src">{SRC}</div>''')

# ---------- X3: three numbers in big rings + real-estate summit note + CTA ----------
NUMS=[('75','فعالية','EVENTS'),('8','مسارح','STAGES'),('10','جديدة هالسنة','NEW EVENTS')]
rings=''.join(f'''<div class="abs rg" style="left:{90+i*310}px"><b>{n}</b><span class="a">{a}</span><i>{e}</i></div>''' for i,(n,a,e) in enumerate(NUMS))
page('x3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.rg{top:440px;width:280px;height:280px;border-radius:50%;border:1.5px solid #B99A5B;box-shadow:0 0 0 10px #fff,0 0 0 11.5px #E6DAC0;text-align:center;padding-top:52px}
.rg b{display:block;font:300 110px/1 MS}
.rg span{display:block;font:700 26px/1.2 TJ,MS;margin-top:8px;padding:0 30px}
.rg i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;margin-top:6px;font-style:normal}
.bx{left:90px;right:90px;top:800px;border:1.5px solid #E6DAC0;padding:46px 50px 40px;text-align:right}
.bx .lb{direction:ltr;position:absolute;top:-14px;right:40px;background:#fff;padding:0 14px;font:600 16px MS;letter-spacing:6px;color:#B99A5B}
.bx div{font:800 40px/1.4 TJ,MS}.bx div span{color:#B99A5B}
.bx p{font:500 28px/1.55 TJ,MS;color:#555;margin-top:12px}
.ct{right:90px;top:1120px;text-align:right}
.ct p{font:500 28px TJ,MS;color:#666;margin-top:16px}
.bd{left:96px;top:1080px}
''',f'''<div class="abs k"><span class="kick">BY THE NUMBERS</span></div>
<div class="abs h a">أكبر نسخة <span>لحد الحين</span></div>
{rings}
<div class="abs bx a"><span class="lb">NEW THIS YEAR</span><div>ضمن البرنامج الجديد: <span>قمة أبوظبي للعقار</span></div><p>Abu Dhabi Real Estate Summit، وحدة من {N('10')} فعاليات ومنصات تنضاف هالسنة</p></div>
<div class="abs ct a"><span class="pill" style="font-size:28px;padding:10px 26px">تابعنا لأهم أخبار عقار أبوظبي</span><p>أي سؤال عن السوق؟ راسلنا</p></div>
<div class="src">{SRC} · Programme as announced; details may change</div>''')

# ---------- B1 (backup): payment plan explained, segmented bar ----------
SEG=[('الحجز والدفعة الأولى','Booking & down payment','عند توقيع الحجز واتفاقية البيع'),
     ('أثناء البناء','During construction','دفعات مرتبطة بمراحل الإنجاز أو بتواريخ'),
     ('عند التسليم','On handover','الدفعة الأخيرة مع استلام المفتاح')]
segs=''.join(f'<div class="sg{" on" if i==0 else ""}" style="flex:{[1,2,1.4][i]}"><b>{N("0"+str(i+1))}</b></div>' for i in range(3))
items=''.join(f'''<div class="abs it a" style="top:{760+i*150}px"><b>{N("0"+str(i+1))}</b><div>{a}<i>{e}</i><p>{s}</p></div></div>''' for i,(a,e,s) in enumerate(SEG))
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.bar{left:90px;right:90px;top:540px;height:110px;display:flex;gap:10px;direction:rtl}
.sg{border:1.5px solid #B99A5B;display:flex;align-items:center;justify-content:center}
.sg b{font:300 44px MS;color:#B99A5B}.sg.on{background:#B99A5B}.sg.on b{color:#fff}
.lb{left:90px;right:90px;top:670px;display:flex;justify-content:space-between;font:500 15px MS;letter-spacing:4px;color:#999}
.it{right:90px;width:900px;display:flex;gap:24px;text-align:right}
.it b{font:300 54px/1 MS;color:#B99A5B;order:2}
.it div{order:1;flex:1;font:800 36px/1.3 TJ,MS}
.it i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#999}
.it p{font:500 26px TJ,MS;color:#555;margin-top:4px}
.nt{right:90px;top:1220px;font:500 22px TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">OFF-PLAN BASICS</span></div>
<div class="abs h a">جدول الدفعات<br><span>كيف ينقسم؟</span></div>
<div class="abs bar">{segs}</div>
<div class="abs lb"><span>HANDOVER</span><span>CONSTRUCTION</span><span>BOOKING</span></div>
{items}
<div class="abs nt a">النسب تختلف من مشروع لمشروع، اقرأها في العقد · إرشاد عام</div>''')

# ---------- S1: good morning from the Corniche, hexagon frame ----------
import math
hx=[(540+430*math.cos(math.radians(a)),980+430*math.sin(math.radians(a))) for a in range(-90,270,60)]
hp=' '.join(f'{x:.0f},{y:.0f}' for x,y in hx)
hx2=[(540+452*math.cos(math.radians(a)),980+452*math.sin(math.radians(a))) for a in range(-90,270,60)]
hp2=' '.join(f'{x:.0f},{y:.0f}' for x,y in hx2)
page('s1.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.hx{left:0;top:0}
.sc{left:110px;top:640px;width:860px;height:700px;clip-path:polygon(50% 0%, 100% 24%, 100% 76%, 50% 100%, 0% 76%, 0% 24%);display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.t{left:0;right:0;top:1480px;text-align:center;font:600 40px/1.5 TJ,MS}
.en{left:0;right:0;top:1550px;text-align:center;font:500 30px CG;font-style:italic;color:#888}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · SATURDAY</span></div>
<div class="abs h a">صباح الخير<br><span>من الكورنيش</span></div>
<div class="abs hx">{_svg(1080,1920,f'<polygon points="{hp2}" stroke="#D9C7A0" stroke-width="1.5"/><polygon points="{hp}"/>')}</div>
<div class="abs" style="left:110px;top:550px;width:860px;height:860px;clip-path:polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);overflow:hidden;display:flex;align-items:center;justify-content:center"><div style="transform:scale(0.96);margin-top:120px">{corniche_scene(1080,560)}</div></div>
<div class="abs t a">سبت هادي وبداية أسبوع جديد</div>
<div class="abs en">Have a lovely weekend from Livana</div>''',story=True)

# ---------- S2: word of the day TOWNHOUSE, ribbon banner ----------
rib=f'<path d="M170 0 L910 0 L910 120 L170 120 Z" fill="#B99A5B" stroke="none"/><path d="M170 30 L60 30 L100 90 L60 150 L200 150 L200 120 L170 120 Z" fill="#fff"/><path d="M910 30 L1020 30 L980 90 L1020 150 L880 150 L880 120 L910 120 Z" fill="#fff"/><path d="M170 120 L200 150 M910 120 L880 150"/>'
page('s2.html',SC+'''
.k{right:90px;top:300px}
.hh{right:90px;top:345px;font:800 70px TJ,MS}
.th{left:0;right:0;top:500px;display:flex;justify-content:center}
.w{left:0;right:0;top:860px;text-align:center;font:300 112px/1 MS;letter-spacing:14px;padding-left:14px}
.ph{left:0;right:0;top:1000px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.rb{left:0;top:1060px}
.rbt{left:0;right:0;top:1078px;text-align:center;font:800 62px TJ,MS;color:#fff}
.mn{left:120px;right:120px;top:1260px;text-align:center;font:500 36px/1.6 TJ,MS;color:#333}
.ex{left:120px;right:120px;top:1470px;text-align:center;font:500 28px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:30px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs hh a">كلمة اليوم</div>
<div class="abs th">{_svg(760,320,townhouse_row(80,280,4,150,220))}</div>
<div class="abs w">TOWNHOUSE</div>
<div class="abs ph">/ TOWN-HOUS /</div>
<div class="abs rb">{_svg(1080,160,rib)}</div>
<div class="abs rbt a">تاون هاوس</div>
<div class="abs mn a">بيت متلاصق مع جيرانه بجدار مشترك، عادة من طابقين أو أكثر، وله مدخل خاص</div>
<div class="abs ex a">بين الشقة والفيلا: خصوصية بيت مستقل<br>بمساحة أرض أصغر</div>''',story=True)

# ---------- S4: did you know, lanyard badge with 75 ----------
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 74px/1.25 TJ,MS}.h span{color:#B99A5B}
.bg{left:0;top:0}
.b1{left:0;right:0;top:1000px;text-align:center;font:500 20px MS;letter-spacing:8px;color:#B99A5B}
.b2{left:0;right:0;top:1050px;text-align:center;font:300 200px/1 MS}
.b3{left:0;right:0;top:1270px;text-align:center;font:700 34px TJ,MS}
.b4{left:0;right:0;top:1385px;text-align:center;font:600 22px MS;letter-spacing:6px;color:#fff}
.t{left:120px;right:120px;top:1520px;text-align:center;font:500 34px/1.6 TJ,MS;color:#333}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">تعرف <span>كم فعالية</span><br>في أسبوع أبوظبي المالي؟</div>
<div class="abs bg">{_svg(1080,1920,badge(540,640,460,480,320))}</div>
<div class="abs b1">ADFW 2026</div>
<div class="abs b2">75</div>
<div class="abs b3 a">فعالية على {N('8')} مسارح</div>
<div class="abs b4">7—10 DEC · ADGM</div>
<div class="abs t a">من {N('7')} إلى {N('10')} ديسمبر، ومن ضمنها قمة جديدة للعقار</div>
<div class="src" style="bottom:40px">Source: Abu Dhabi Media Office / ADGM</div>''',story=True)

# ---------- S5: townhouse viewing checklist as toggle switches ----------
CL=[('الجدار المشترك','اسأل عن العزل الصوتي'),('طرفية ولا وسط؟','الطرفية أخصّ وفيها شبابيك أكثر'),('المواقف','كم سيارة داخل حدود الوحدة؟'),('الحديقة والشمس','اتجاهها ووقت الظل'),('المرافق','المدارس والمسجد والحديقة العامة')]
rows=''.join(f'''<div class="tg a"><span class="sw{' on' if i<2 else ''}"><i></i></span><div>{a}<p>{b}</p></div></div>''' for i,(a,b) in enumerate(CL))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.th{left:90px;top:560px}
.box{left:90px;right:90px;top:820px}
.tg{display:flex;align-items:center;gap:30px;padding:26px 0;border-bottom:1px solid #EFE6D3}
.tg div{flex:1;font:800 36px TJ,MS}.tg p{font:500 26px TJ,MS;color:#666;margin-top:4px}
.sw{flex:none;width:96px;height:52px;border-radius:26px;border:1.5px solid #B99A5B;position:relative;order:2}
.sw i{position:absolute;top:6px;left:6px;width:38px;height:38px;border-radius:50%;border:1.5px solid #B99A5B;background:#fff}
.sw.on{background:#B99A5B}.sw.on i{left:auto;right:6px;border-color:#fff}
.nt{left:0;right:0;top:1640px;text-align:center;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">TOWNHOUSE VIEWING</span></div>
<div class="abs h a">معاينة تاون هاوس؟<br><span>شغّل هالخمس</span></div>
<div class="abs th">{_svg(900,240,townhouse_row(150,220,4,150,180))}</div>
<div class="abs box">{rows}</div>
<div class="abs nt">CHECKLIST · 5 POINTS</div>''',story=True)

# ---------- S6: teaser, stage drawing + giant 4 ----------
page('s6.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.st{left:0;top:600px}
.n{left:90px;top:1220px;font:300 230px/1 MS}
.nl{left:96px;top:1460px;font:500 20px MS;letter-spacing:7px;color:#B99A5B}
.t{right:90px;top:1250px;width:560px;text-align:right;font:700 40px/1.5 TJ,MS}
.cta{right:90px;top:1460px}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">أسبوع مالي<br><span>في أبوظبي</span></div>
<div class="abs st">{stage_scene(1080,560)}</div>
<div class="abs n">4</div>
<div class="abs nl">DAYS · 7—10 DEC</div>
<div class="abs t a">وش محور كل يوم؟<br>كل التفاصيل بالمنشور</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">المنشور نزل الحين</span></div>''',story=True)
