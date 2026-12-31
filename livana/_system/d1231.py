from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: ADREC off-plan mortgage framework, via Khaleej Times, Gulf News (4 Sep 2026) & The National (13 Sep 2026) · General guidance, not financial advice'

# ---------- POST A (12:30): mortgage on off-plan after 50% paid ----------
# a1: headline top-right, tall tower under construction on the left (half built), giant thin 50% on the right
page('a1.html','''
.k{right:90px;top:215px}
.h{right:90px;top:250px;text-align:right;font:800 64px/1.22 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.big{right:90px;top:640px;text-align:right;font:300 210px/1 MS;letter-spacing:-6px}
.big small{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;margin-top:14px}
.t{right:90px;top:930px;width:480px;text-align:right;font:500 30px/1.6 TJ,MS;color:#444}
.ln{right:90px;top:1150px;width:480px}
.e{right:90px;top:1172px;width:480px;text-align:right;font:500 24px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">OFF-PLAN · ABU DHABI</span></div>
<div class="abs h a">شاري على الخريطة؟<br><span>تقدر تاخذ تمويل<br>قبل التسليم</span></div>
<div class="abs sv">{_svg(1080,1350,build_tower(120,1180,250,700,0.5,20)+'<path d="M400 830 H470" stroke-width="1.4" stroke-dasharray="3 6"/><circle cx="400" cy="830" r="6" fill="#B99A5B" stroke="none"/>')}</div>
<div class="abs big" dir="ltr">50%<small>PAID · THEN MORTGAGE THE REST</small></div>
<div class="abs t a">إذا دفعت {N("50%")} من سعر الوحدة، البنك يقدر يموّل الباقي والمشروع بعده تحت الإنشاء</div>
<div class="abs hl ln"></div>
<div class="abs e">Mortgage your off-plan home during construction</div>
<div class="src">{S1}</div>''')

# a2: full-width split bar 50/50 + three tall step columns side by side
steps=[('01','تدفع للمطور',N('50%')+' من سعر الوحدة','YOU PAY 50%'),
       ('02','البنك يموّل','الأقساط الباقية + دفعة التسليم','BANK FUNDS THE REST'),
       ('03','يتسجّل الرهن','في السجل العقاري المبدئي لدى مركز أبوظبي العقاري','REGISTERED WITH ADREC')]
cols=''.join(f'''<div class="abs col a" style="right:{90+i*310}px"><em dir="ltr">{n}</em><b>{t}</b><p>{d}</p><i>{e}</i></div>''' for i,(n,t,d,e) in enumerate(steps))
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}
.bar{left:90px;right:90px;top:470px;height:74px;display:flex;flex-direction:row-reverse;border:1.5px solid #B99A5B}
.bar div{flex:1;display:flex;align-items:center;justify-content:center;font:700 26px TJ,MS;direction:rtl}
.bar .y{background:#B99A5B;color:#fff}
.bar .b{background:repeating-linear-gradient(135deg,#fff 0 10px,#F1E6CE 10px 12px);color:#111}
.sc{left:90px;right:90px;top:556px;display:flex;justify-content:space-between;font:500 13px MS;letter-spacing:2px;color:#999}
.col{top:650px;width:280px;height:500px;border-top:3px solid #B99A5B;padding-top:26px;text-align:right}
.col em{display:block;font:300 84px/1 MS;font-style:normal;color:#D9C7A0;text-align:right}
.col b{display:block;font:800 36px TJ,MS;margin-top:22px}
.col p{font:500 26px/1.55 TJ,MS;color:#555;margin-top:12px}
.col i{position:absolute;bottom:0;right:0;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;direction:ltr}
.col:last-of-type em{color:#B99A5B}
.nt{right:90px;top:1190px;font:500 22px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">HOW IT WORKS · 3 STEPS</span></div>
<div class="abs h a">كيف يشتغل<br><span>تمويل الوحدة على الخريطة؟</span></div>
<div class="abs bar"><div class="y">أنت · {N("50%")}</div><div class="b">البنك · الباقي</div></div>
<div class="abs sc" dir="ltr"><span>100%</span><span>50%</span><span>0%</span></div>
{cols}
<div class="abs nt a">الإطار من مركز أبوظبي العقاري، للوحدات المؤهلة والبنوك المشاركة</div>
<div class="src">{S1}</div>''')

# a3: 2x2 question cards with number circle cut into the top-left corner + fact strip + pill
qs=[('الوحدة مؤهلة؟','اسأل المطور إذا مشروعك ضمن الإطار','IS THE UNIT ELIGIBLE?'),
    ('بنكك مشارك؟','مو كل البنوك، شيّك قبل','IS YOUR BANK IN?'),
    ('دفعت '+N('50%')+'؟','الشرط نص سعر الوحدة مدفوع','HAVE YOU PAID HALF?'),
    ('القسط الشهري؟','احسبه قبل التسليم وبعده','MONTHLY PAYMENT?')]
cards=''.join(f'''<div class="abs cd a" style="right:{90 if i%2==0 else 555}px;top:{440+(i//2)*300}px"><u dir="ltr">{i+1}</u><b>{t}</b><p>{d}</p><i>{e}</i></div>''' for i,(t,d,e) in enumerate(qs))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}
.cd{width:435px;height:260px;border:1.5px solid #E6DAC0;padding:46px 34px 0;text-align:right}
.cd u{position:absolute;left:26px;top:-28px;width:56px;height:56px;border-radius:50%;background:#fff;border:1.5px solid #B99A5B;text-decoration:none;font:300 30px/53px MS;text-align:center;color:#B99A5B}
.cd:nth-of-type(4) u{background:#B99A5B;color:#fff}
.cd b{display:block;font:800 36px TJ,MS}
.cd p{font:500 25px/1.5 TJ,MS;color:#555;margin-top:10px}
.cd i{position:absolute;right:34px;bottom:24px;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;direction:ltr}
.fs{left:90px;right:90px;top:1060px;border-top:1px solid #E6DAC0;border-bottom:1px solid #E6DAC0;padding:18px 0;text-align:right;font:500 25px TJ,MS;color:#444}
.fs b{color:#B99A5B}
.cta{left:90px;top:1170px}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU APPLY</span></div>
<div class="abs h a">قبل ما تقدّم<br><span>اسأل هالـ {N("4")} أسئلة</span></div>
{cards}
<div class="abs fs a"><b>أول تسجيل:</b> الدار وبنك أبوظبي التجاري، سبتمبر {N("2026")} · {N("Aldar × ADCB")}</div>
<div class="abs cta a"><span class="pill">تبي تحسبها؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# ---------- POST B (19:30): New Year greeting, single image ----------
page('b1.html','''
.sv{left:0;top:0}
.k{left:0;right:0;top:215px;text-align:center}
.h{left:0;right:0;top:255px;text-align:center;font:800 76px/1.2 TJ,MS}.h span{color:#B99A5B}
.yr{left:0;right:0;top:1000px;text-align:center;font:300 120px/1 MS;letter-spacing:14px}
.t{left:0;right:0;top:1140px;text-align:center;font:500 28px/1.5 TJ,MS;color:#555}
.t i{display:block;font:500 24px CG;font-style:italic;color:#999}
''',f'''<div class="abs sv">{_svg(1080,1350,'<g transform="translate(0,470)">'+confetti(1080,470,40,31)+'</g>'+gift_key(540,560,0.8))}</div>
<div class="abs k"><span class="kick">HAPPY NEW YEAR</span></div>
<div class="abs h a">كل عام وأنتم بخير<br><span>وبيتكم مليان فرح</span></div>
<div class="abs yr" dir="ltr">2027</div>
<div class="abs t a">شكراً لثقتكم في {N("2026")}، ونتمنى لكم سنة جديدة سعيدة 🤍<i>Thank you for 2026 · Wishing you a happy new year</i></div>''')

# ---------- STORIES ----------
# s1 good morning: big clock at 9:30 + sun + low skyline
page('s1.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 84px/1.2 TJ,MS}.h span{color:#B99A5B}
.t{left:0;right:0;top:1520px;text-align:center;font:500 34px/1.6 TJ,MS;color:#555}.t i{display:block;font:500 30px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · LAST DAY OF 2026</span></div>
<div class="abs h a">صباح الخير<br><span>آخر يوم في {N("2026")}</span></div>
<div class="abs sv">{_svg(1080,1920,DEFS+sun(860,820,150)+clock(540,930,250,9,0,270)+etihad(90,1430,0.55)+tower(330,1430,50,190)+aldarhq(470,1430,48)+tower(600,1430,44,230,1)+louvre(680,1430,200)+palm(1000,1430,90,-1)+'<path d="M40 1430 H1040"/>'+water(1455,1080,3,12))}</div>
<div class="abs t a">يوم أخير، وخطط جديدة 🤍<i>One last morning of 2026</i></div>''',story=True)

# s2 word of the day: INITIAL REGISTER on an open ledger
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:340px;text-align:center}.w{left:0;right:0;top:395px;text-align:center;font:300 96px/1.05 MS;letter-spacing:-1px}
.ph{left:0;right:0;top:620px;text-align:center;font:500 28px CG;font-style:italic;color:#999}
.ar{left:0;right:0;top:1260px;text-align:center;font:800 66px TJ,MS;color:#B99A5B}
.m{right:110px;left:110px;top:1380px;text-align:center;font:500 33px/1.65 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs w">INITIAL<br>REGISTER</div>
<div class="abs ph">/ɪˈnɪʃ.əl ˈrɛdʒ.ɪ.stər/ · noun</div>
<div class="abs sv">{_svg(1080,1920,ledger(220,760,640,420))}</div>
<div class="abs ar a">السجل العقاري المبدئي</div>
<div class="abs m a">سجل لدى مركز أبوظبي العقاري للوحدات على الخريطة قبل اكتمالها، وفيه يتسجّل رهن البنك على الوحدات المؤهلة.</div>''',story=True)

# s3 teaser post A: tower under construction centred + 50%
page('s3.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 76px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:600px;top:1060px}.n b{display:block;font:300 180px/1 MS;letter-spacing:-5px}.n i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:10px}
.cta{left:0;right:0;top:1680px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · OFF-PLAN MORTGAGE</span></div>
<div class="abs h a">تمويل قبل التسليم؟<br><span>إيه، بشرط</span></div>
<div class="abs sv">{_svg(1080,1920,build_tower(230,1560,230,780,0.5,20))}</div>
<div class="abs n" dir="ltr"><b>50%</b><i>PAID FIRST</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: "1 JAN" inside a 12-dot clock ring — rental index starts tomorrow
import math
ring=''.join(f'<circle cx="{540+300*math.sin(math.radians(k*30)):.1f}" cy="{960-300*math.cos(math.radians(k*30)):.1f}" r="{12 if k==0 else 6}" fill="{"#B99A5B" if k==0 else "#D9C7A0"}" stroke="none"/>' for k in range(12))
page('s4.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:860px;text-align:center;font:300 150px/1 MS;letter-spacing:-3px}
.n small{display:block;font:500 16px MS;letter-spacing:8px;color:#B99A5B;margin-top:14px}
.t{left:120px;right:120px;top:1340px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
.e{left:0;right:0;top:1580px;text-align:center;font:500 28px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">من بكرة<br><span>قواعد التجديد تتغيّر</span></div>
<div class="abs sv">{_svg(1080,1920,ring+'<circle cx="540" cy="960" r="250" stroke="#D9C7A0" stroke-width="1"/>')}</div>
<div class="abs n" dir="ltr">1 JAN<small>2027</small></div>
<div class="abs t a">يبدأ مؤشر الإيجارات في أبوظبي، ويحدد أقصى زيادة عند تجديد العقود السكنية</div>
<div class="abs e">Abu Dhabi's Rental Index applies to renewals from tomorrow</div>''',story=True)

# s5 checklist: 5 home resolutions for 2027 — star bullets on a dashed vertical line, left-aligned english
it=[('شيّك تاريخ انتهاء عقدك','CHECK YOUR CONTRACT EXPIRY'),('احسب إيجارك على المؤشر','RUN THE RENTAL INDEX CALCULATOR'),('نظّف فلاتر المكيف','CLEAN THE AC FILTERS'),('جرّب كاشف الدخان','TEST THE SMOKE DETECTOR'),('رتّب أوراق البيت في ملف واحد','ONE FOLDER FOR HOME PAPERS')]
stars=''.join(star4(900,700+i*190,22) for i in range(5))
rows=''.join(f'<div class="abs ir a" style="top:{668+i*190}px"><b>{a}</b><i>{e}</i></div>' for i,(a,e) in enumerate(it))
page('s5.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.ir{right:220px;width:700px;text-align:right}
.ir b{display:block;font:800 38px/1.3 TJ,MS}.ir i{display:block;font:500 12px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:10px;direction:ltr;text-align:right}
.ft{left:0;right:0;top:1660px;text-align:center;font:500 26px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · HOME RESOLUTIONS 2027</span></div>
<div class="abs h a">{N("5")} قرارات لبيتك<br><span>في السنة الجديدة</span></div>
<div class="abs sv">{_svg(1080,1920,'<path d="M900 640 V1520" stroke="#D9C7A0" stroke-dasharray="4 10" stroke-width="1.6"/>'+stars.replace('fill="#fff"','fill="#fff"'))}</div>
{rows}
<div class="abs ft a">إرشادات عامة · احفظها 🤍</div>''',story=True)

# s6 teaser post B: flip cards 2027 + confetti
digs=''.join(f'<div class="abs dg" style="left:{110+i*(190+22)}px">{d}</div>' for i,d in enumerate('2027'))
page('s6.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.dg{top:860px;width:190px;height:260px;text-align:center;font:300 190px/260px MS;color:#111}
.t{left:0;right:0;top:1250px;text-align:center;font:500 34px/1.6 TJ,MS;color:#555}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs sv">{_svg(1080,1920,'<g transform="translate(0,600)">'+confetti(1080,230,26,5)+'</g>'+'<g transform="translate(0,1320)">'+confetti(1080,300,24,9)+'</g>'+countdown_flip(110,860,'2027',190,260,22))}</div>
<div class="abs k"><span class="kick">NEW POST · HAPPY NEW YEAR</span></div>
<div class="abs h a">باقي ساعات<br><span>على {N("2027")}</span></div>
{digs}
<div class="abs t a">رسالتنا لكم الليلة 🤍</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
