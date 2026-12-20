from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Abu Dhabi Department of Economic Development (ADDED), Golden Visa for real estate investors, page updated 25 Nov 2026 · General guidance'

# ===== A1 cover: headline right top, passport + card drawing left-bottom, giant thin 10 YEARS
sv=passport(90,120,360,500,-8)+residence_card(230,400,420,270,6)
page('a1.html','''
.k{right:90px;top:210px}
.h{right:90px;top:250px;text-align:right;font:800 74px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:500px;font:500 32px CG;font-style:italic;color:#888}
.sv{left:0;top:470px}
.big{right:90px;top:820px;font:300 230px/1 MS;color:#B99A5B;letter-spacing:-6px}
.yl{right:96px;top:1060px;text-align:right}.yl b{display:block;font:500 22px MS;letter-spacing:8px;color:#111}.yl span{font:700 34px TJ;color:#555}
''',f'''<div class="abs k"><span class="kick">GOLDEN VISA · ABU DHABI</span></div>
<div class="abs h a">الإقامة الذهبية<br><span>عن طريق العقار</span></div>
<div class="abs en">How property can get you a 10-year visa</div>
<div class="abs sv">{_svg(900,800,sv)}</div>
<div class="abs big">10</div>
<div class="abs yl"><b>YEARS</b><span class="a">سنوات إقامة</span></div>
<div class="src">{SRC}</div>''')

# ===== A2 2x2 rule cards with number cut into top-right corner + line icon
icons=[ _svg(120,120,f'<rect x="20" y="30" width="80" height="70" rx="6"/><path d="M20 50 H100 M45 30 V18 H75 V30" stroke="{L}"/><circle cx="60" cy="74" r="12"/>'),
        _svg(120,120,frame_tower(30,108,60,90,3) if False else f'<rect x="34" y="20" width="52" height="88"/><path d="M34 44 H86 M34 68 H86 M34 92 H86" stroke="{L}" stroke-dasharray="6 6"/><path d="M60 20 V8 M50 8 H96" />'),
        _svg(120,120,f'<path d="M14 52 L60 18 L106 52"/><rect x="26" y="52" width="68" height="54"/><path d="M48 106 V78 H72 V106" stroke="{L}"/><path d="M14 52 H106"/>'),
        _svg(140,120,family(20,112,0.55))]
R=[('الحد الأدنى للقيمة','MINIMUM VALUE · AED 2,000,000','القيمة الإجمالية للعقار أو العقارات اللي تملكها، خارج الرهن'),
   ('على الخريطة؟ ينفع','OFF-PLAN · AED 2,000,000 PAID','عقد من مطوّر معتمد + إثبات إنك دفعت للمطوّر مليوني درهم على الأقل'),
   ('عليه تمويل؟ ينفع','MORTGAGED','تمويل من بنك وطني، بشرط إن رأس مالك أنت في العقار مليونين درهم على الأقل'),
   ('تشمل العائلة','FAMILY','الإقامة تشمل الزوج أو الزوجة والأبناء')]
cards=''
for i,(a,e,d) in enumerate(R):
    r=90+(i%2)*470; t=380+(i//2)*420
    cards+=f'<div class="abs cd" style="right:{r}px;top:{t}px"><em>{i+1:02d}</em><div class="ic">{icons[i]}</div><p class="a">{a}</p><i>{e}</i><span class="a">{d}</span></div>'
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.cd{width:430px;height:390px;border:1.5px solid #D9C7A0;padding:26px 30px;text-align:right}
.cd em{position:absolute;right:26px;top:-17px;background:#fff;padding:0 10px;font:300 30px/1 MS;color:#B99A5B;font-style:normal}
.cd .ic{position:absolute;left:22px;top:20px}
.cd p{margin-top:120px;font:800 33px/1.25 TJ,MS}.cd i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin:8px 0}.cd span{display:block;font:500 23px/1.45 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">THE RULES IN 4 CARDS</span></div>
<div class="abs h a">الشروط <span>باختصار</span></div>
{cards}
<div class="src">{SRC}</div>''')

# ===== A3 mortgage example: tall equity column left, explanation right
sv=equity_column(110,40,240,820,0.6)+dim_line(400,40,400,532)+dim_line(400,532,400,860)
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:390px;font:500 28px CG;font-style:italic;color:#888}
.sv{left:0;top:330px}
.tot{left:110px;top:300px;font:500 13px MS;letter-spacing:4px;color:#888}
.lab{left:440px;width:520px}
.lab b{display:block;font:300 72px/1 MS;letter-spacing:-1px}.lab i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:10px 0}.lab p{font:700 30px/1.4 TJ,MS;text-align:left;direction:rtl}
.note{left:400px;right:90px;top:1110px;background:#FBF7EE;border-right:4px solid #B99A5B;padding:18px 26px;font:500 24px/1.5 TJ,MS;text-align:right}
''',f'''<div class="abs k"><span class="kick">MORTGAGE EXAMPLE</span></div>
<div class="abs h a">عقار عليه تمويل؟<br><span>المهم رأس مالك</span></div>
<div class="abs en">Your own capital must be at least AED 2,000,000</div>
<div class="abs tot">PROPERTY · AED 5,000,000</div>
<div class="abs sv">{_svg(1080,900,sv)}</div>
<div class="abs lab" style="top:530px"><b>3,000,000</b><i>MAX MORTGAGE · AED</i><p class="a">أقصى رصيد تمويل متبقي</p></div>
<div class="abs lab" style="top:930px"><b class="gold">2,000,000</b><i>YOUR CAPITAL · AED</i><p class="a">رأس مالك في العقار</p></div>
<div class="abs note a">مثال من الموقع الرسمي: عقار قيمته {N("5,000,000")} درهم، التمويل المتبقي ما يزيد عن {N("3,000,000")} درهم</div>
<div class="src">{SRC}</div>''')

# ===== A4 how to apply: two routes as passport-stamp circles + pill CTA
st=lambda t1,t2:_svg(260,260,f'<circle cx="130" cy="130" r="112" stroke-dasharray="4 6"/><circle cx="130" cy="130" r="96"/><circle cx="130" cy="130" r="88" stroke="{L}" stroke-width="1.2"/><text x="130" y="122" text-anchor="middle" font-family="MS" font-size="30" font-weight="300" fill="#B99A5B" stroke="none">{t1}</text><text x="130" y="158" text-anchor="middle" font-family="MS" font-size="13" letter-spacing="3" font-weight="500" fill="#888" stroke="none">{t2}</text>')
page('a4.html','''
.k{left:0;right:0;top:205px;text-align:center}.h{left:0;right:0;top:240px;text-align:center;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.rt{left:90px;right:90px;height:300px;display:flex;align-items:center;gap:40px;direction:rtl;border-top:1px solid #E6DAC0}
.rt .tx{text-align:right}.rt p{font:800 36px/1.25 TJ,MS}.rt i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin:8px 0}.rt span{font:500 25px/1.5 TJ,MS;color:#555}
.cta{left:0;right:0;top:1100px;text-align:center}.sub{left:0;right:0;top:1170px;text-align:center;font:500 24px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">HOW TO APPLY</span></div>
<div class="abs h a">وين <span>تقدّم؟</span></div>
<div class="abs rt" style="top:400px">{st("TAMM","IN THE UAE")}<div class="tx a"><p>داخل الدولة</p><i>UAE RESIDENTS</i><span>عن طريق منصة تم، خدمة مكتب أبوظبي للمقيمين</span></div></div>
<div class="abs rt" style="top:720px">{st("ADIO","OUTSIDE UAE")}<div class="tx a"><p>من خارج الدولة</p><i>NON-RESIDENTS</i><span>التواصل مع مكتب أبوظبي للاستثمار</span></div></div>
<div class="abs cta"><span class="pill a">تبي عقار يأهلك للإقامة الذهبية؟ راسلنا</span></div>
<div class="abs sub a">الشروط قد تتغير، تأكد من الجهة الرسمية قبل الشراء</div>
<div class="src">{SRC}</div>''')

# ===== B1 (19:30 single) read a floor plan: drawing sheet with plan + compass + title block of 4 checks
sv=f'<rect x="70" y="20" width="940" height="950" fill="#fff" stroke-width="2"/><rect x="86" y="36" width="908" height="918" stroke="{L}" stroke-width="1.2"/>'
sv+=apt_plan(220,120,560,470)+compass(880,150,70)
pts=[(500,86),(330,420),(860,240),(470,330)]
for k,(px,py) in enumerate(pts): sv+=f'<circle cx="{px}" cy="{py}" r="24" fill="{G}" stroke="#fff" stroke-width="4"/>'
sv+=title_block(86,620,908,334,4)
mk=''.join(f'<div class="abs mk" style="left:{px-24}px;top:{py+300-24}px">{k+1}</div>' for k,(px,py) in enumerate(pts))
C=[('المساحة: إجمالية ولا داخلية؟','TOTAL VS INTERNAL AREA','البلكونة محسوبة؟ اسأل'),
   ('مقاسات الغرف بالمتر','ROOM SIZES','مو بس عدد الغرف، شوف الطول والعرض'),
   ('الاتجاه والشبابيك','ORIENTATION','وين الشمال؟ وكم شباك في الصالة؟'),
   ('الممرات والأبواب','CIRCULATION','ممر طويل = مساحة تدفع حقها وما تستخدمها')]
rows=''.join(f'<div class="abs tr a" style="top:{920+i*83.5}px"><b>{i+1}</b><p>{a}</p><span>{d}</span><i>{e}</i></div>' for i,(a,e,d) in enumerate(C))
page('b1.html','''
.k{right:90px;top:200px}.h{right:90px;top:232px;text-align:right;font:800 50px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:300px}.mk{width:48px;text-align:center;font:500 24px/48px MS;color:#fff}
.tr{left:100px;right:100px;height:83px;display:flex;align-items:center;gap:20px;direction:rtl}
.tr b{flex:none;width:44px;height:44px;border:2px solid #B99A5B;border-radius:50%;font:500 21px/40px MS;text-align:center;color:#B99A5B}
.tr p{font:800 27px TJ,MS;white-space:nowrap}.tr span{font:500 20px TJ,MS;color:#666;flex:1}.tr i{font:500 10px MS;letter-spacing:2px;color:#B99A5B;font-style:normal;white-space:nowrap}
.foot{bottom:20px}.src{bottom:8px}
''',f'''<div class="abs k"><span class="kick">READ THE FLOOR PLAN</span></div>
<div class="abs h a">المخطط يقول <span>أكثر من الصور</span></div>
<div class="abs sv">{_svg(1080,1040,sv)}</div>{mk}
{rows}
<div class="src">General guidance · Livana Real Estate · Drawing is an impression</div>''',corners=False)

# ===== STORIES
page('s1.html',SC+'''
.sv{left:0;top:260px}.h{left:0;right:0;top:1330px;text-align:center;font:800 100px/1.2 TJ,MS;color:#B99A5B}
.d{left:130px;right:130px;top:1470px;text-align:center;font:700 42px/1.6 TJ,MS}.en{left:0;right:0;top:1600px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,1040,DEFS+balcony_view(90,20,900,1000))}</div>
<div class="abs h a">صباح الخير</div><div class="abs d a">بداية أسبوع جديد، وقهوة على البلكونة</div><div class="abs en">Good morning, Abu Dhabi · Sunday</div>''',story=True)

# S2 word of the day: TITLE DEED on a scroll with seal
page('s2.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.sv{left:0;top:380px}.w{left:0;right:0;top:560px;text-align:center;font:300 70px/1.1 MS;letter-spacing:8px}.ph{left:0;right:0;top:660px;text-align:center;font:500 30px CG;font-style:italic;color:#999}
.wa{left:0;right:0;top:740px;text-align:center;font:800 76px TJ,MS;color:#B99A5B}
.m{left:220px;right:220px;top:880px;text-align:center;font:500 36px/1.6 TJ,MS}
.ex{left:150px;right:150px;top:1460px;text-align:center;font:500 30px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,1060,scroll(140,20,800,880)+seal(800,800,90,'REGISTERED · ABU DHABI · '))}</div>
<div class="abs w">TITLE DEED</div><div class="abs ph">/ˈtaɪ.təl diːd/</div>
<div class="abs wa a">سند الملكية</div>
<div class="abs m a">الوثيقة الرسمية اللي تثبت إن العقار باسمك بعد تسجيله</div>
<div class="abs ex a">مثال: قبل الإقامة الذهبية، يُطلب إثبات ملكية العقار وقيمته</div>''',story=True)

# S3 teaser for 12:30 post: big residence card with 10 + text
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 84px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:640px}.ten{left:0;right:0;top:1300px;text-align:center;font:300 200px/1 MS;color:#B99A5B}
.t{left:0;right:0;top:1520px;text-align:center;font:700 40px TJ,MS}
.cta{left:0;right:0;top:1610px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">الإقامة الذهبية<br><span>عن طريق العقار</span></div>
<div class="abs sv">{_svg(1080,620,residence_card(200,120,680,420,-4)+star4(150,90,20)+star4(960,560,16))}</div>
<div class="abs ten">10</div><div class="abs t a">سنوات، وشروطها في 4 كروت</div>
<div class="abs cta"><span class="pill a">شوف آخر بوست</span></div>''',story=True)

# S4 did-you-know: off-plan counts (passport + frame tower)
page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.q{left:0;right:0;top:350px;text-align:center;font:800 76px/1.3 TJ,MS}.q span{color:#B99A5B}
.sv{left:0;top:620px}
.n{left:0;right:0;top:1300px;text-align:center;font:300 150px/1 MS;letter-spacing:-3px}.u{left:0;right:0;top:1460px;text-align:center;font:500 18px MS;letter-spacing:8px;color:#B99A5B}
.d{left:140px;right:140px;top:1520px;text-align:center;font:500 34px/1.55 TJ,MS;color:#444}
.s{left:0;right:0;top:1740px;text-align:center;font:400 15px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW · هل تعلم</span></div>
<div class="abs q a">العقار على الخريطة<br><span>يأهلك للإقامة الذهبية</span></div>
<div class="abs sv">{_svg(1080,640,DEFS+sun(640,240,220)+frame_tower(560,600,200,520,5)+crane(760,600,520,260)+passport(250,170,300,420,-10))}</div>
<div class="abs n">2,000,000</div><div class="abs u">AED PAID · OFF-PLAN</div>
<div class="abs d a">إذا مدفوع للمطوّر المعتمد {N("2,000,000")} درهم على الأقل</div>
<div class="abs s">Source: ADDED Abu Dhabi, Golden Visa for real estate investors</div>''',story=True)

# S5 checklist inside a tall open passport (two pages)
items=[('إثبات الملكية','عقد شراء مسجّل أو شهادة قيمة الوحدة'),('على الخريطة','عقد المطوّر المعتمد + إثبات الدفعات'),('عليه تمويل','شهادة قيمة + شهادة بحث إن العقار غير محجوز'),('القيمة','مجموع قيمة العقار مليونين درهم وأكثر')]
li=''.join(f'<div class="abs it a" style="top:{720+i*215}px"><b></b><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(items))
sv=f'<rect x="90" y="20" width="900" height="1230" rx="26" fill="#FDFBF6" stroke-width="2.6"/><rect x="110" y="40" width="860" height="1190" rx="18" stroke="{L}" stroke-width="1.2"/>'
sv+=f'<circle cx="290" cy="300" r="120" stroke-dasharray="4 6"/><circle cx="290" cy="300" r="100"/><text x="290" y="292" text-anchor="middle" font-family="MS" font-size="34" font-weight="300" fill="{G}" stroke="none">CHECK</text><text x="290" y="326" text-anchor="middle" font-family="MS" font-size="14" letter-spacing="4" fill="#999" stroke="none">BEFORE YOU APPLY</text>'
page('s5.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sv{left:0;top:380px}
.h{right:130px;top:460px;width:400px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.it{left:150px;right:150px;display:flex;gap:26px;direction:rtl;align-items:flex-start;border-top:1px solid #E6DAC0;padding-top:28px}
.it>div{flex:1}.it b{flex:none;width:52px;height:52px;border:2.5px solid #B99A5B;border-radius:8px;margin-top:4px}
.it p{font:800 38px/1.25 TJ,MS}.it span{display:block;font:500 28px/1.45 TJ,MS;color:#555;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · قائمة</span></div>
<div class="abs sv">{_svg(1080,1270,sv)}</div>
<div class="abs h a">أوراق <span>الإقامة الذهبية</span></div>
{li}''',story=True)

# S6 teaser 19:30: floor plan under a big magnifier
page('s6.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 80px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:620px}.t{left:0;right:0;top:1520px;text-align:center;font:700 40px TJ,MS}
.cta{left:0;right:0;top:1610px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">قبل الزيارة<br><span>اقرأ المخطط</span></div>
<div class="abs sv">{_svg(1080,860,apt_plan(170,80,620,560)+magnifier(720,560,170))}</div>
<div class="abs t a">4 أشياء يقولها لك المخطط</div>
<div class="abs cta"><span class="pill a">شوف آخر بوست</span></div>''',story=True)
