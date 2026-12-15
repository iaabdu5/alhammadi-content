from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Sources: CBUAE statement 9 Dec 2026 · Gulf News · General information, not financial advice'
HEAD='''.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}'''
# A1 split-flap rate board
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}
.h{left:0;right:0;top:255px;text-align:center;font:800 70px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.o{left:0;top:490px}
.was,.now{font:700 26px TJ,MS;color:#999;direction:rtl}
.was{right:90px;top:528px}.now{left:0;right:0;top:850px;text-align:center;color:#555;font-weight:500}
.sc{left:0;top:905px}
''',f'''<div class="abs k"><span class="kick">INVESTMENT TIP · نصيحة الثلاثاء</span></div>
<div class="abs h a">الفايدة ارتفعت<br><span class="g">شو يتغيّر على المشتري؟</span></div>
<div class="abs o">{_svg(1080,360,flap_row(90,8,'3.90%',62,88,10,True)+f'<path d="M420 52 H700" stroke="{L}" stroke-dasharray="5 8"/><path d="M688 42 L702 52 L688 62" stroke="{L}"/>'+flap_row(90,130,'4.15%',184,214,20))}</div>
<div class="abs was">كان سعر الأساس</div>
<div class="abs now">سعر الأساس في مصرف الإمارات المركزي من {N('10')} ديسمبر {N('2026')}</div>
<div class="abs sc">{bank_scene(1080,360)}</div>
<div class="src">{SRC}</div>''')
# A2 fixed vs variable paths
fx=_svg(880,190,f'<path d="M20 150 H860" stroke="{L}"/><path d="M60 84 H560" stroke-width="5"/><path d="M560 84 H640 V48 H740 V66 H850" stroke-width="3" stroke-dasharray="3 10"/><path d="M560 30 V150" stroke="{L}" stroke-dasharray="4 6"/><circle cx="560" cy="84" r="11" fill="#fff" stroke-width="3"/>'+padlock(300,72,0.8))
vr=_svg(880,190,f'<path d="M20 150 H860" stroke="{L}"/><path d="M60 120 H250 V92 H440 V64 H630 V84 H850" stroke-width="5"/>'+''.join(f'<path d="M{x} 24 V150" stroke="{L}" stroke-dasharray="4 6"/><circle cx="{x}" cy="{y}" r="11" fill="{G}"/>' for x,y in((250,106),(440,78),(630,74))))
page('a2.html',HEAD+'''
.p{left:90px;right:90px;height:340px}.p1{top:480px}.p2{top:850px;border-top:1px solid #E6DAC0;padding-top:30px}
.p h3{font:800 38px TJ,MS;text-align:right;direction:rtl}.p h3 i{float:left;font:500 15px/50px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}
.p p{font:500 26px/1.5 TJ,MS;color:#444;direction:rtl;text-align:right;margin-top:8px}
.p svg{display:block;margin:6px 10px 0}
''',f'''<div class="abs k"><span class="kick">FIXED OR VARIABLE?</span></div>
<div class="abs h a">قسطك بيتغيّر؟<br><span class="g">على حسب نوع قرضك</span></div>
<div class="abs en">It depends on the type of your mortgage</div>
<div class="abs p p1"><h3><i>FIXED</i>فايدة ثابتة</h3><p>غالباً تدفع نفس السعر لين تخلص فترة التثبيت، وبعدها السعر ممكن يختلف</p>{fx}</div>
<div class="abs p p2"><h3><i>VARIABLE</i>فايدة متغيّرة</h3><p>مرتبطة بمؤشر مثل {N('EIBOR')}، وتتأثر في مواعيد المراجعة المكتوبة في عقدك، مو فوراً</p>{vr}</div>
<div class="src">{SRC} · Illustrative lines</div>''')
# A3 abacus + example
R=[('5.00%','8,769'),('5.25%','8,989'),('5.50%','9,211')]
page('a3.html',HEAD+'''
.ab{left:0;top:445px}
.tb{left:90px;right:90px;top:730px}
.hd,.rw{display:flex;justify-content:space-between;align-items:center;direction:rtl}
.hd{font:700 24px TJ,MS;color:#B99A5B;padding-bottom:12px}
.rw{border-top:1px solid #E6DAC0;height:100px}
.rw b{font:300 48px MS;color:#B99A5B}.rw em{font:300 66px MS;font-style:normal}.rw em small{font:500 15px MS;letter-spacing:3px;color:#999}
.df{left:90px;right:90px;top:1095px;background:#FBF7EE;border-right:6px solid #B99A5B;padding:20px 28px;font:700 28px/1.45 TJ,MS;direction:rtl}
''',f'''<div class="abs k"><span class="kick">ILLUSTRATIVE EXAMPLE</span></div>
<div class="abs h a">ربع نقطة، كم تفرق؟<br><span class="g">قرض {N('1,500,000')} على {N('25')} سنة</span></div>
<div class="abs en">What a quarter point does to the monthly payment</div>
<div class="abs ab">{_svg(1080,270,abacus(90,20,900,220))}</div>
<div class="abs tb"><div class="hd"><span>سعر الفايدة</span><span>القسط الشهري تقريباً</span></div>{''.join(f'<div class="rw"><b dir="ltr">{a}</b><em dir="ltr">{b} <small>AED</small></em></div>' for a,b in R)}</div>
<div class="abs df">كل {N('0.25%')} زيادة تعني حوالي {N('220')} درهم أكثر في الشهر في هالمثال</div>
<div class="src">Own calculation, standard amortisation. Example rates only, not a bank offer · General information</div>''')
# A4 queue tickets with questions
Q=[('متى تخلص فترة التثبيت؟','وكم بيصير السعر بعدها؟'),('كم هامش البنك فوق المؤشر؟',f'مثال: {N("EIBOR")} زائد نسبة ثابتة'),('كل كم شهر تتم المراجعة؟','واكتب التاريخ عندك'),('كم رسوم السداد المبكر؟','ولو حبيت تنقل القرض لبنك ثاني'),('كم القسط لو زادت الفايدة؟','اطلب رقم مكتوب قبل لا توقّع')]
page('a4.html',HEAD+'''
.rs{left:90px;right:90px;top:465px}
.r{display:flex;direction:rtl;align-items:center;gap:34px;height:136px}
.t{position:relative;width:110px;height:112px;flex:none}.t svg{position:absolute;inset:0}.t b{position:absolute;left:0;right:0;top:26px;text-align:center;font:300 44px MS}
.x p{font:800 34px TJ,MS}.x span.s{font:500 25px TJ,MS;color:#666;display:block;margin-top:6px}
.cta{left:0;right:0;top:1180px;text-align:center}
''',f'''<div class="abs k"><span class="kick">ASK YOUR BANK</span></div>
<div class="abs h a">دورك عند البنك؟<br><span class="g">اسأل هالـ {N('5')} أسئلة</span></div>
<div class="abs en">Five questions before you sign a mortgage</div>
<div class="abs rs">{''.join(f'<div class="r a"><div class="t">{_svg(110,112,queue_ticket(4,4,102,92))}<b>{i+1:02d}</b></div><div class="x"><p>{a}</p><span class="s">{b}</span></div></div>' for i,(a,b) in enumerate(Q))}</div>
<div class="abs cta"><span class="pill a" style="font-size:26px;padding:12px 30px">تبي تعرف ميزانيتك قبل تدور؟ راسلنا</span></div>
<div class="src">{SRC}</div>''')
# B1 price tags
T=[('طريقة الدفع وموعدها','PAYMENT TERMS','كاش ولا تمويل؟ وكم العربون ومتى الباقي؟'),('موعد التسليم','HANDOVER DATE','متى تفضى الوحدة وتستلم المفتاح؟'),('الأثاث والأجهزة','WHAT STAYS','المكيفات والمطبخ والستاير: شو يبقى؟'),('الإصلاحات','REPAIRS','منو يصلّح الملاحظات قبل نقل الملكية؟')]
sv='';tx=''
for i,(a,e,d) in enumerate(T):
    y=20+i*178; rt=i%2==0; x=90 if rt else 190
    sv+=price_tag(x,y,800,150,'right' if rt else 'left',fill='#FDFBF6' if rt else '#fff')
    tx+=f'<div class="t a" style="top:{450+y}px;'+(f'right:{1080-890+100}px' if rt else 'right:130px')+f'"><p>{a}</p><span>{d}</span><i>{e}</i></div>'
page('b1.html',HEAD+'''
.sv{left:0;top:450px}
.t{position:absolute;width:640px;height:150px;text-align:right;padding-top:17px}
.t p{font:800 32px TJ,MS}.t span{display:block;font:500 24px TJ,MS;color:#555;margin-top:5px}
.t i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:9px;direction:ltr;text-align:right}
.n{left:90px;right:90px;top:1182px;text-align:center;font:700 27px TJ,MS;color:#B99A5B;direction:rtl}
''',f'''<div class="abs k"><span class="kick">NEGOTIATION</span></div>
<div class="abs h a">السعر مو كل شي<br><span class="g">{N('4')} أشياء ثانية تتفاوض عليها</span></div>
<div class="abs en">Four things to negotiate besides the price</div>
<div class="abs sv">{_svg(1080,740,sv)}</div>{tx}
<div class="abs n">واللي تتفقون عليه، خلوه مكتوب في العقد</div>
<div class="src">General guidance · Livana Real Estate</div>''')
# ===== STORIES
page('s1.html',SC+'''
.w{left:0;top:300px}.in{left:220px;top:420px;width:640px;height:860px;border-radius:269px;overflow:hidden;background:#fff}
.in svg{overflow:visible}.in>svg{position:absolute;left:-220px;top:150px}.in .wg svg{position:absolute;left:0;top:560px}
.h{left:0;right:0;top:1440px;text-align:center;font:800 80px/1.2 TJ,MS}
.h2{left:0;right:0;top:1550px;text-align:center;font:700 42px TJ,MS;color:#B99A5B}
.en{left:0;right:0;top:1625px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs w">{_svg(1080,1120,plane_window(540,550))}</div>
<div class="abs in">{skyline(1080,520)}<div class="wg">{_svg(640,300,f'<path d="M0 0 H640 V300 H0 Z" fill="#fff" stroke="none"/><path d="M60 60 q30 -40 70 -10 q40 -40 80 0 q40 0 40 30 H50 q-20 0 10 -20 M400 110 q30 -34 64 -8 q40 -30 70 4 q36 2 34 28 H390" stroke="{L}"/>'+wing(0,40,1.1))}</div></div>
<div class="abs h a">صباح الخير</div><div class="abs h2 a">أبوظبي من فوق أحلى</div><div class="abs en">Good morning, Abu Dhabi</div>''',story=True)
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.cd{left:110px;top:430px;width:860px;height:540px;border:3px solid #B99A5B;border-radius:40px;background:#FDFBF6;box-shadow:inset 0 0 0 12px #fff,inset 0 0 0 13px #E6DAC0}
.cp{left:180px;top:520px}
.w{left:180px;top:660px;font:300 130px/1 MS;letter-spacing:14px}
.f{left:184px;top:830px;font:500 22px MS;letter-spacing:2px;color:#777}
.wa{left:0;right:0;top:1050px;text-align:center;font:800 62px TJ,MS;color:#B99A5B}
.m{left:120px;right:120px;top:1170px;text-align:center;font:500 38px/1.6 TJ,MS}
.ex{left:150px;right:150px;top:1440px;text-align:center;font:500 30px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:28px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div><div class="abs cd"></div>
<div class="abs cp">{_svg(720,100,f'<rect x="4" y="4" width="112" height="84" rx="14" fill="#E9DCBF"/><path d="M4 32 H40 V60 H4 M116 32 H80 V60 H116 M40 4 V88 M80 4 V88"/>'+''.join(f'<path d="M{640+k*18} {20-k*4+4} q{22+k*5} {26+k*4} 0 {52+k*8}"/>' for k in range(3)))}</div>
<div class="abs w">EIBOR</div><div class="abs f">EMIRATES INTERBANK OFFERED RATE</div>
<div class="abs wa a">سعر الفايدة بين البنوك</div>
<div class="abs m a">المؤشر اللي تستخدمه بنوك الإمارات لتسعير القروض بالفايدة المتغيّرة</div>
<div class="abs ex a">مثال: {N('EIBOR')} + هامش البنك = سعر الفايدة على قرضك</div>''',story=True)
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 78px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.fl{left:0;top:640px}.d{left:0;right:0;top:1000px;text-align:center;font:500 32px TJ,MS;color:#666}
.sc{left:0;top:1080px}.cta{left:0;right:0;top:1580px;text-align:center}
''',f'''<div class="abs k"><span class="kick">UAE BASE RATE</span></div>
<div class="abs h a">الفايدة ارتفعت<br><span class="g">وقسطك؟</span></div>
<div class="abs fl">{_svg(1080,320,flap_row(90,30,'4.15%',184,250,20))}</div>
<div class="abs d a">سعر الأساس من {N('10')} ديسمبر</div><div class="abs sc">{bank_scene(1080,440)}</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">الشرح في البوست الجديد</span></div>''',story=True)
page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 62px/1.35 TJ,MS}.h span.g{color:#B99A5B}
.th{left:0;top:600px}
.m{position:absolute;left:370px;font:300 44px/1 MS}.m{font-family:MS,TJ}.m.b{font-size:100px;color:#B99A5B}
.x{right:100px;top:930px;width:360px;text-align:right;font:500 34px/1.6 TJ,MS}
.s{left:100px;right:100px;top:1600px;text-align:center;font:500 22px/1.5 MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div>
<div class="abs h a">البنك يختبر قدرتك<br><span class="g">على فايدة أعلى من اليوم</span></div>
<div class="abs th">{_svg(1080,980,thermometer(250,10,780,84,5,0.0,(0.5,1)))}</div>
{''.join(f'<div class="m{" b" if k in(2,4) else ""}" style="top:{600+750-690*k/4-(50 if k in(2,4) else 22)+0:.0f}px">{"+"+str(k)+"%" if k else "اليوم"}</div>' for k in range(5))}
<div class="abs x a">حسب لوائح المصرف المركزي، البنك يحسب قدرتك على السداد بفايدة أعلى بـ {N('2')} إلى {N('4')} نقاط مئوية من السعر الحالي</div>
<div class="abs s">Source: CBUAE Rulebook, Regulations Regarding Mortgage Loans, Article 3</div>''',story=True)
K=['راتبك ودخلك الثابت','أقساطك الحالية','الدفعة الأولى','رسوم الشراء','مدة القرض','الفايدة بعد التثبيت']
page('s5.html',SC+'''
.c{left:130px;top:300px;width:820px;height:1340px;border:3px solid #B99A5B;border-radius:60px;background:#fff;box-shadow:inset 0 0 0 14px #fff,inset 0 0 0 15px #E6DAC0}
.sn{left:190px;top:365px;width:700px;height:260px;border:1.5px solid #B99A5B;border-radius:20px;background:#FBF7EE;text-align:right;padding:38px 40px;font:800 54px/1.4 TJ,MS}.sn span{color:#B99A5B}
.ky{position:absolute;width:330px;height:270px;border:1.5px solid #D9C7A0;border-radius:28px;text-align:center;padding:38px 24px 0;direction:rtl}
.ky b{display:block;width:56px;height:56px;border:2px solid #B99A5B;border-radius:10px;margin:0 auto 28px}
.ky p{font:700 34px/1.35 TJ,MS}
''',f'''<div class="abs c"></div><div class="abs sn a">قبل تكلم البنك<br><span>جهّز هالأرقام</span></div>
{''.join(f'<div class="ky" style="top:{670+(i//2)*305}px;{"right" if i%2==0 else "left"}:190px"><b></b><p>{t}</p></div>' for i,t in enumerate(K))}''',story=True)
page('s6.html',SC+'''
.tg{left:0;top:330px}
.k{left:0;right:0;top:730px;text-align:center}
.n{left:0;right:0;top:770px;text-align:center;font:300 240px/1 MS}
.h{left:0;right:0;top:1050px;text-align:center;font:800 66px/1.4 TJ,MS}.h span.g{color:#B99A5B}
.cta{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs tg">{_svg(1080,1120,big_tag(540,210,640,830))}</div>
<div class="abs k"><span class="kick">NOT JUST THE PRICE</span></div><div class="abs n">4</div>
<div class="abs h a">غير السعر<br><span class="g">على شو تتفاوض؟</span></div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">الجواب في البوست الجديد</span></div>''',story=True)
