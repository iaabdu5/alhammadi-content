from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: ADREC & ADGM Registration Authority, via Khaleej Times / The National / Gulf News, 29 Dec 2026 · General guidance'
S2='Source: NCM forecast via Gulf News & Gulf Business, 28 Dec 2026 · General guidance · Drawing is an illustration'
H='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}'

# ---------- POST A (12:30): Abu Dhabi Rental Index from 1 Jan 2027 ----------
# a1: centred headline, big thin "0–20%" + date chip, balance scale scene at bottom
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}
.h{left:0;right:0;top:255px;text-align:center;font:800 66px/1.22 TJ,MS}.h span{color:#B99A5B}
.big{left:0;right:0;top:440px;text-align:center;font:300 150px/1 MS;letter-spacing:-4px}
.big small{display:block;font:500 14px MS;letter-spacing:6px;color:#B99A5B;margin-top:12px}
.chip{left:0;right:0;top:660px;text-align:center}.chip>span{display:inline-block;border:1.5px solid #B99A5B;padding:8px 26px;font:700 26px TJ,MS;color:#111}
.sv{left:0;top:740px}
''',f'''<div class="abs k"><span class="kick">NEW RENT RULES · ABU DHABI</span></div>
<div class="abs h a">مؤشر الإيجارات في أبوظبي<br><span>كم ممكن يزيد إيجارك في {N('2027')}؟</span></div>
<div class="abs big" dir="ltr">0–20%<small>MAXIMUM INCREASE ON RENEWAL</small></div>
<div class="abs chip a"><span>للعقود السكنية · من {N("1 Jan 2027")}</span></div>
<div class="abs sv">{rent_scale_scene(1080,530)}</div>
<div class="src">{S1}</div>''')

# a2: five band rows: big thin max % left, gap bar in the middle (proportional to how far below the index), Arabic condition right
bands=[('0%','إيجارك عند المؤشر أو أعلى','أو أقل منه بـ '+N('5%')+' وأقل',0.05,'AT / ABOVE INDEX OR ≤5% BELOW'),
       ('5%','أقل من المؤشر','بأكثر من '+N('5%')+' ولين '+N('15%'),0.15,'5–15% BELOW'),
       ('10%','أقل من المؤشر','بأكثر من '+N('15%')+' ولين '+N('25%'),0.25,'15–25% BELOW'),
       ('15%','أقل من المؤشر','بأكثر من '+N('25%')+' ولين '+N('40%'),0.40,'25–40% BELOW'),
       ('20%','أقل من المؤشر','بأكثر من '+N('40%'),0.55,'MORE THAN 40% BELOW')]
rw=''.join(f'''<div class="abs rw" style="top:{420+i*150}px"><em dir="ltr">{p}</em><div class="br"><s style="width:{int(w*400)}px"></s></div><div class="a tx"><b>{a} <u>{b}</u></b><i>{e}</i></div></div>''' for i,(p,a,b,w,e) in enumerate(bands))
page('a2.html',H+'''
.rw{left:90px;right:90px;height:130px;border-bottom:1px solid #EEE3CC;display:flex;align-items:center}
.rw em{width:190px;font:300 74px MS;letter-spacing:-2px;font-style:normal}
.rw:last-of-type em{color:#B99A5B}
.br{position:absolute;left:200px;width:230px;height:14px;background:#F5EEDF;top:58px;overflow:hidden}
.br s{position:absolute;right:0;top:0;height:14px;background:#B99A5B;text-decoration:none}
.tx{position:absolute;right:0;left:460px;text-align:right}
.tx b{display:block;font:800 29px/1.35 TJ,MS}.tx b u{display:block;text-decoration:none;font:500 25px TJ,MS;color:#666}
.tx i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.lg{left:290px;top:1190px;font:500 12px MS;letter-spacing:2px;color:#999}
.nt{right:90px;top:1186px;font:500 22px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">5 BANDS · RENEWALS FROM 1 JAN 2027</span></div>
<div class="abs h a">أقصى زيادة<br><span>حسب فرق إيجارك عن المؤشر</span></div>
{rw}
<div class="abs lg" dir="ltr">← GAP BELOW THE INDEX</div>
<div class="abs nt a">حد أقصى، مو زيادة إلزامية</div>
<div class="src">{S1}</div>''')

# a3: worked example: two proportional bars (current vs index) + result card; right column: 3 inputs to check + where; pill
page('a3.html',H+'''
.ex{left:90px;width:900px;top:430px;border:1.5px solid #E6DAC0;padding:40px 46px 36px}
.ex .tb{position:absolute;right:40px;top:-15px;background:#fff;padding:0 14px;font:500 13px MS;letter-spacing:5px;color:#B99A5B}
.bar{position:relative;height:56px;margin:0 0 22px}
.bar s{position:absolute;right:0;top:0;height:56px;text-decoration:none}
.bar b{position:absolute;right:20px;top:12px;font:700 25px TJ,MS;color:#fff;direction:rtl}
.bar em{position:absolute;left:0;top:12px;font:400 26px MS;font-style:normal;color:#111}
.res{margin-top:18px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #EEE3CC;padding-top:22px}
.res div{font:500 24px/1.5 TJ,MS;color:#555;text-align:right;direction:rtl}
.res strong{font:300 64px MS;letter-spacing:-1px;color:#111}
.ck{right:90px;top:870px;width:900px;text-align:right}
.ck h3{font:800 32px TJ,MS;margin-bottom:18px}
.in{display:flex;gap:18px;flex-direction:row-reverse}
.in div{flex:1;border-top:3px solid #B99A5B;padding-top:14px;text-align:right}
.in b{display:block;font:700 25px TJ,MS}.in i{display:block;font:500 11px MS;letter-spacing:2px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.wh{right:90px;top:1110px;font:500 23px TJ,MS;color:#555;text-align:right}
.cta{left:90px;top:1100px}
''',f'''<div class="abs k"><span class="kick">EXAMPLE · HOW TO CHECK</span></div>
<div class="abs h a">مثال سريع<br><span>واحسبها بنفسك</span></div>
<div class="abs ex"><div class="tb">EXAMPLE</div>
<div class="bar"><s style="width:100%;background:#D9C7A0"></s><b>مؤشر الإيجار</b><em>AED 100,000</em></div>
<div class="bar"><s style="width:70%;background:#B99A5B"></s><b>إيجارك الحالي</b><em>AED 70,000</em></div>
<div class="res"><strong dir="ltr">80,500</strong><div>أقل من المؤشر بـ {N("30%")} → أقصى زيادة {N("15%")}<br>يعني أعلى إيجار عند التجديد: {N("AED 80,500")}</div></div></div>
<div class="abs ck a"><h3>الحاسبة الرسمية تطلب منك 3 أشياء</h3>
<div class="in"><div><b>رقم عقد الإيجار</b><i>CONTRACT NO.</i></div><div><b>تاريخ انتهاء العقد</b><i>EXPIRY DATE</i></div><div><b>قيمة العقد الحالية</b><i>CURRENT VALUE</i></div></div></div>
<div class="abs wh a">موقع {N("ADREC")} أو منصة {N("ADGM AccessRP")}<br>للريم والمارية</div>
<div class="abs cta a"><span class="pill">عندك سؤال؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# ---------- POST B (19:30): rain on New Year's Day: home checks ----------
# b1: headline right + big thin "40 km/h" left + rain_house_scene full width
page('b1.html','''
.k{right:90px;top:205px}
.h{right:90px;top:245px;text-align:right;font:800 64px/1.22 TJ,MS}.h span{color:#B99A5B}
.n{left:90px;top:225px}.n b{display:block;font:300 104px/1 MS;letter-spacing:-3px}.n i{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:10px}
.sv{left:0;top:470px}
.sb{right:90px;left:90px;top:1150px;text-align:right;font:500 26px/1.55 TJ,MS;color:#555;border-top:1px solid #E6DAC0;padding-top:22px}
''',f'''<div class="abs k"><span class="kick">NEW YEAR'S DAY · WEATHER</span></div>
<div class="abs h a">مطر أول يوم في {N('2027')}؟<br><span>جهّز بيتك من اليوم</span></div>
<div class="abs n" dir="ltr"><b>40</b><i>KM/H WINDS · 1 JAN</i></div>
<div class="abs sv">{rain_house_scene(1080,660)}</div>
<div class="abs sb a">الأرصاد تتوقع فرص أمطار ورياح تصل {N("40 km/h")} مع غبار يوم {N("1")} يناير ← 6 فحوصات سريعة</div>
<div class="src">{S2}</div>''')

# b2: six checks in two columns, each with a water-drop number marker
ch=[('نظّف مصارف السطح والبلكونة','أوراق وغبار تسد المجرى','ROOF & BALCONY DRAINS'),
    ('افحص إطارات الشبابيك','أي فتحة أو سيليكون متشقق','WINDOW SEALS'),
    ('ثبّت أو دخّل أثاث البلكونة','الرياح ممكن توصل '+N('40 km/h'),'SECURE OUTDOOR ITEMS'),
    ('غطِّ الأفياش الخارجية','وابعد الأسلاك عن الماي','OUTDOOR SOCKETS'),
    ('شيّك على عتبة الباب','فوطة أو حاجز للماي إذا تحتاج','DOOR THRESHOLDS'),
    ('صوّر أي تسريب وبلّغ','المالك أو إدارة المبنى بسرعة','PHOTO & REPORT LEAKS')]
cells=''
for i,(a,b,e) in enumerate(ch):
    col=i%2; row=i//2
    x=560 if col==0 else 90; y=440+row*230
    cells+=f'<div class="abs ce a" style="left:{x}px;top:{y}px"><b>{a}</b><span>{b}</span><i>{e}</i></div>'
drops=''.join(drop(560+430-0 if i%2==0 else 90+430, 440+(i//2)*230+52, 22, '#B99A5B' if i==5 else '#fff') for i in range(6))
nums=''.join(f'<div class="abs dn" style="left:{(990 if i%2==0 else 520)-20}px;top:{440+(i//2)*230+34}px;color:{"#fff" if i==5 else "#B99A5B"}">{i+1}</div>' for i in range(6))
page('b2.html',H+'''
.ce{width:370px;text-align:right}
.ce b{display:block;font:800 28px/1.3 TJ,MS}.ce span{display:block;font:500 22px/1.45 TJ,MS;color:#666;margin-top:6px}
.ce i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:8px;direction:ltr;text-align:right}
.dn{width:40px;text-align:center;font:500 22px MS}
.sv{left:0;top:0}
.vl{left:540px;top:440px;width:1px;height:660px;background:#EEE3CC}
.bt{left:90px;right:90px;top:1130px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #E6DAC0;padding-top:24px}
.bt div{font:500 22px TJ,MS;color:#777;direction:rtl}
''',f'''<div class="abs k"><span class="kick">6 QUICK CHECKS · BEFORE THE RAIN</span></div>
<div class="abs h a">قبل المطر<br><span>6 أشياء تشيّك عليها</span></div>
<div class="abs vl"></div>
<div class="abs sv">{_svg(1080,1350,drops)}</div>{nums}
{cells}
<div class="abs bt"><span class="pill">احفظ البوست 🤍</span><div>تابع تحديثات المركز الوطني للأرصاد</div></div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
# s1 good morning: rain cloud + soft sun over skyline, "last Wednesday of 2026"
page('s1.html',SC+'''.sv{left:0;top:560px}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 84px/1.2 TJ,MS}.h span{color:#B99A5B}
.t{left:0;right:0;top:1460px;text-align:center;font:500 34px/1.6 TJ,MS;color:#555}.t i{display:block;font:500 30px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · ABU DHABI</span></div>
<div class="abs h a">صباح الخير<br><span>آخر أربعاء في 2026</span></div>
<div class="abs sv">{_svg(1080,860,DEFS+sun(760,170,170)+rain_cloud(500,230,440,True,9,46,5)+etihad(80,780,0.9)+aldarhq(430,780,68)+tower(560,780,60,280)+tower(640,780,48,220,1)+louvre(720,780,230)+palm(40,780,100)+palm(1040,780,110,-1)+'<path d="M20 780 H1060"/>')}</div>
<div class="abs t a">جوّ حلو وغيوم، وأحلى بداية ليومك 🤍<i>Cool skies, warm plans</i></div>''',story=True)

# s2 word of the day: RENTAL INDEX on a tape measure
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:90px;top:360px}.w{left:90px;top:410px;font:300 104px/1.05 MS;letter-spacing:-2px}
.ph{left:96px;top:650px;font:500 28px CG;font-style:italic;color:#999}
.ar{right:90px;top:1180px;text-align:right;font:800 72px TJ,MS;color:#B99A5B}
.m{right:90px;left:90px;top:1300px;text-align:right;font:500 34px/1.65 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs w">RENTAL<br>INDEX</div>
<div class="abs ph">/ˈrɛn.təl ˈɪn.dɛks/ · noun</div>
<div class="abs sv">{_svg(1080,1920,tape_measure(240,860,700,120,0,5,5))}</div>
<div class="abs ar a">مؤشر الإيجارات</div>
<div class="abs m a">مرجع رسمي مبني على عقود الإيجار المسجلة لنفس المبنى أو المنطقة. في أبوظبي من {N("1")} يناير {N("2027")} يحدد أقصى زيادة مسموحة عند تجديد عقدك.</div>''',story=True)

# s3 teaser post A: scale + giant 0–20% + pill
page('s3.html',SC+'''.sv{left:0;top:620px}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1270px;text-align:center}.n b{display:block;font:300 190px/1 MS;letter-spacing:-5px}.n i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1620px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · RENT RULES 2027</span></div>
<div class="abs h a">إيجارك بيزيد<br><span>ولا لا؟</span></div>
<div class="abs sv">{_svg(1080,620,balance_scale(540,40,480,520,-6,lambda x,y:mini_house(x,y,0.9),lambda x,y:mini_key(x,y,1.2)))}</div>
<div class="abs n"><b dir="ltr">0–20%</b><i>THE NEW RENTAL INDEX</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: giant 0% in a thin circle + two thin bars
page('s4.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:830px;text-align:center;font:300 230px/1 MS;letter-spacing:-6px}
.t{left:120px;right:120px;top:1330px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
.e{left:0;right:0;top:1560px;text-align:center;font:500 28px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">تعرف إن الزيادة<br><span>ممكن تكون صفر؟</span></div>
<div class="abs sv">{_svg(1080,1920,'<circle cx="540" cy="945" r="290" stroke-width="1.6"/><circle cx="540" cy="945" r="310" stroke="#D9C7A0" stroke-width="1" stroke-dasharray="2 10"/>')}</div>
<div class="abs n" dir="ltr">0%</div>
<div class="abs t a">إذا إيجارك عند المؤشر أو أعلى، أو أقل منه بـ {N("5%")} وأقل، ما في زيادة عند التجديد من {N("2027")}</div>
<div class="abs e">If your rent is at, above or within 5% of the index: no increase</div>''',story=True)

# s5 checklist inside a phone frame: before renewing in 2027
it=[('اعرف رقم عقدك وتاريخ انتهائه','CONTRACT NO. & EXPIRY'),('افتح الحاسبة الرسمية','ADREC / ADGM ACCESSRP'),('قارن إيجارك بالمؤشر','YOUR GAP TO THE INDEX'),('تكلّم مع المالك بدري','TALK EARLY'),('اتفقوا كتابياً','PUT IT IN WRITING')]
rows=''.join(f'<div class="abs ir a" style="top:{720+i*170}px"><s></s><b>{a}</b><i>{e}</i></div>' for i,(a,e) in enumerate(it))
page('s5.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 64px/1.25 TJ,MS}.h span{color:#B99A5B}
.ir{right:300px;width:480px;text-align:right;padding-right:70px;border-bottom:1px solid #EEE3CC;padding-bottom:22px}
.ir s{position:absolute;right:0;top:2px;width:40px;height:40px;border:2px solid #B99A5B;border-radius:8px}
.ir b{display:block;font:800 30px/1.3 TJ,MS}.ir i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:8px;direction:ltr;text-align:right}
.ft{left:0;right:0;top:1660px;text-align:center;font:500 26px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · RENEWING IN 2027</span></div>
<div class="abs h a">قبل ما تجدد عقدك<br><span>سوّ هالخطوات</span></div>
<div class="abs sv">{_svg(1080,1920,phone_frame(260,590,560,1010))}</div>
{rows}
<div class="abs ft a">إرشادات عامة · احفظها 🤍</div>''',story=True)

# s6 teaser post B: big umbrella in rain + "6"
page('s6.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:640px;top:1250px}.n b{display:block;font:300 210px/1 MS}.n i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:8px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · BEFORE THE RAIN</span></div>
<div class="abs h a">مطر رأس السنة؟<br><span>بيتك جاهز؟</span></div>
<div class="abs sv">{_svg(1080,1920,rain_cloud(540,700,520,True,11,50,7)+umbrella(380,1560,520,210)+drop(760,1060,20)+drop(840,1160,14))}</div>
<div class="abs n" dir="ltr"><b>6</b><i>QUICK HOME CHECKS</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
