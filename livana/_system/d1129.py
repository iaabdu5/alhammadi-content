from v4 import *
from art import _svg
GEN='General guidance, not legal or financial advice · Livana'
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'

DOCS=[('سند الملكية','تأكد إن الاسم فيه يطابق هوية البائع','Title deed'),
      ('شهادة عدم ممانعة من المطوّر','تثبت إن رسوم الخدمات مسددة وتسمح بالنقل','Developer NOC'),
      ('خطاب المديونية أو براءة الذمة','لو الشقة مرهونة للبنك، لازم تتسكّر قبل النقل','Bank liability / clearance letter'),
      ('عقد الإيجار الحالي','لو فيها مستأجر، اعرف متى ينتهي عقده','Current tenancy contract'),
      ('هوية البائع أو وكالة رسمية','إذا اللي يبيع وكيل، تأكد من الوكالة','Seller ID / power of attorney')]

# ---------- C1: document stack cover + giant thin 5 ----------
page('c1.html','''
.k{right:90px;top:215px}
.h{right:90px;top:258px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.n{left:84px;top:200px;font:300 290px/1 MS;color:#111}
.nl{left:96px;top:500px;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
.dc{left:230px;top:560px}
.line{left:90px;right:90px;top:1100px}
.sub{right:90px;top:1125px;text-align:right;font:500 30px/1.5 TJ,MS;color:#444}
.en{right:90px;top:1180px;font:500 27px CG;font-style:italic;color:#888}
''',f'''<div class="abs k"><span class="kick">BUYING A READY HOME</span></div>
<div class="abs h a"><span>شقة جاهزة؟</span><br>اطلب هالأوراق<br>قبل ما توقّع</div>
<div class="abs n">5</div><div class="abs nl">DOCUMENTS</div>
<div class="abs dc">{doc_stack(620,520)}</div>
<div class="abs hl line"></div>
<div class="abs sub a">دليل سريع لشراء شقة جاهزة (إعادة بيع) في أبوظبي</div>
<div class="abs en">Five papers to see before you sign</div>
<div class="src">{GEN}</div>''')

# ---------- C2: filing-cabinet folder rows ----------
rows=''
for i,(t,d,e) in enumerate(DOCS):
    top=380+i*165
    rows+=f'''<div class="abs fd" style="top:{top}px"><div class="tb">0{i+1}</div><div class="tx a"><b>{t}</b>{d}</div><div class="en">{e}</div></div>'''
page('c2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:238px;text-align:right;font:800 60px/1.25 TJ,MS}.h span{color:#B99A5B}
.fd{left:90px;right:90px;height:140px;border:1.5px solid #E6DAC0;border-radius:0 0 6px 6px;background:#fff}
.fd:nth-child(odd){background:#FCFAF5}
.tb{position:absolute;right:-1.5px;top:-36px;width:110px;height:36px;border:1.5px solid #B99A5B;border-bottom:none;border-radius:8px 8px 0 0;background:#B99A5B;color:#fff;font:500 20px/36px MS;text-align:center;letter-spacing:2px}
.tx{position:absolute;right:34px;top:22px;width:640px;text-align:right;font:500 26px/1.45 TJ,MS;color:#555}
.tx b{display:block;font:800 33px TJ,MS;color:#111;margin-bottom:4px}
.en{position:absolute;left:30px;bottom:24px;width:220px;font:500 22px/1.2 CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">THE CHECKLIST</span></div>
<div class="abs h a">الأوراق <span>الخمس</span></div>
{rows}
<div class="src">{GEN}</div>''')

# ---------- C3: beach drawing band + 4-step flow + CTA ----------
steps=[('العرض','Offer'),('الأوراق','Documents'),('نقل الملكية','Transfer'),('المفاتيح','Keys')]
st=''
for i,(a,e) in enumerate(steps):
    x=90+i*250   # visual order right-to-left
    xr=1080-90-160-i*250
    fill='background:#B99A5B;color:#fff' if i==3 else ''
    st+=f'<div class="abs sp" style="left:{xr}px"><div class="cc" style="{fill}">{i+1}</div><b class="a">{a}</b><i>{e}</i></div>'
page('c3.html','''
.band{left:0;top:170px}
.k{right:90px;top:720px}
.h{right:90px;top:760px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.rail{left:170px;right:170px;top:1010px;height:1.5px;background:#D9C7A0}
.sp{top:970px;width:160px;text-align:center}
.cc{width:80px;height:80px;margin:0 auto;border:1.5px solid #B99A5B;border-radius:50%;background:#fff;font:300 38px/78px MS;color:#B99A5B}
.sp b{display:block;margin-top:14px;font:700 28px TJ,MS}
.sp i{display:block;font:500 20px CG;font-style:italic;color:#999}
.cta{right:90px;top:1170px}
''',f'''<div class="abs band">{saadiyat_beach_scene(1080,540)}</div>
<div class="abs k"><span class="kick">FROM OFFER TO KEYS</span></div>
<div class="abs h a">نمشي معك كل خطوة<br><span>من العرض لين المفاتيح</span></div>
<div class="abs rail"></div>{st}
<div class="abs cta a"><span class="pill" style="font-size:28px;padding:10px 28px">راسلنا الحين</span></div>
<div class="src">{GEN}</div>''')

# ---------- B1 (backup): 3 questions for the seller ----------
qs=[('ليش تبيع الشقة؟','Why are you selling?'),('متى تقدر تسلّم المفاتيح؟','When can you hand over?'),('هل فيه مستأجر أو رهن؟','Any tenant or mortgage?')]
qq=''.join(f'<div class="abs q" style="top:{430+i*230}px"><div class="qm">؟</div><div class="qt a">{a}<i>{e}</i></div></div>' for i,(a,e) in enumerate(qs))
page('b1.html','''
.k{right:90px;top:215px}
.h{right:90px;top:255px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.q{left:90px;right:90px;height:190px;border-bottom:1px solid #EFE6D3}
.qm{position:absolute;left:10px;top:-20px;font:300 170px/1 TJ;color:#B99A5B}
.qt{position:absolute;right:0;top:40px;text-align:right;font:800 46px TJ,MS}
.qt i{display:block;font:500 26px CG;font-style:italic;color:#999;direction:ltr;text-align:right;margin-top:10px}
''',f'''<div class="abs k"><span class="kick">ASK THE SELLER</span></div>
<div class="abs h a"><span>{N("3")} أسئلة</span> قبل<br>أي شقة جاهزة</div>{qq}
<div class="src">{GEN}</div>''')

# ---------- S1: good morning Saadiyat in an oval ----------
page('s1.html',SC+'''
.ov{left:120px;top:330px;width:840px;height:960px;border-radius:50%;border:1.5px solid #B99A5B;overflow:hidden;display:flex;align-items:center;justify-content:center}
.ov2{left:100px;top:310px;width:880px;height:1000px;border-radius:50%;border:1px solid #E6DAC0}
.ov svg{width:1150px;height:598px;margin-top:60px}
.h{left:0;right:0;top:1400px;text-align:center;font:800 78px TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:1520px;text-align:center;font:500 34px CG;font-style:italic;color:#888}
.t{left:0;right:0;top:1580px;text-align:center;font:500 32px TJ,MS;color:#555}
''',f'''<div class="abs ov2"></div><div class="abs ov">{saadiyat_beach_scene(1080,560)}</div>
<div class="abs h a">صباح الخير من <span>السعديات</span></div>
<div class="abs en">Good morning, Saadiyat</div>
<div class="abs t a">بحر، هدوء، وبيوت على الشاطئ</div>''',story=True)

# ---------- S2: word of the day NOC on an envelope ----------
page('s2.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;font:800 70px TJ,MS}
.ev{left:80px;top:470px}
.w{left:0;right:0;top:590px;text-align:center;font:300 150px/1 MS;letter-spacing:26px;padding-left:26px}
.ph{left:0;right:0;top:770px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.mn{left:150px;right:150px;top:1230px;text-align:center;font:500 38px/1.55 TJ,MS;color:#333}
.ex{left:110px;right:110px;top:1480px;border-right:4px solid #B99A5B;background:#FAF6EE;padding:30px 36px;text-align:right;font:500 34px/1.6 TJ,MS;color:#444}
.ex b{display:block;font:600 16px MS;letter-spacing:4px;color:#B99A5B;margin-bottom:10px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs h a">كلمة اليوم</div>
<div class="abs ev">{_svg(920,700,envelope(80,200,760,460),'0 -20 920 700')}</div>
<div class="abs w">NOC</div>
<div class="abs ph">/ NO OBJECTION CERTIFICATE /</div>
<div class="abs mn a">شهادة عدم ممانعة: ورقة من المطوّر تأكد إن رسوم الخدمات مسددة وتسمح بنقل الملكية</div>
<div class="abs ex a"><b>TIP</b>اطلبها بدري قبل موعد نقل الملكية، لا تخليها لآخر يوم</div>''',story=True)

# ---------- S3: did you know +76.1% with rising line ----------
page('s3.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 70px/1.3 TJ,MS}.h span{color:#B99A5B}
.ar{left:90px;top:560px}
.n{left:0;right:0;top:1060px;text-align:center;font:300 220px/1 MS;letter-spacing:-4px}
.n2{left:0;right:0;top:1300px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.t{left:120px;right:120px;top:1380px;text-align:center;font:500 38px/1.55 TJ,MS;color:#333}
.s{left:0;right:0;top:1640px;text-align:center;font:400 18px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">سوق أبوظبي<br><span>في {N("9")} أشهر</span></div>
<div class="abs ar">{_svg(900,460,'<path d="M40 420 L860 420" stroke="#D9C7A0" stroke-width="1.5"/>'+''.join(f'<path d="M{80+k*160} 420 L{80+k*160} 404" stroke="#D9C7A0"/>' for k in range(6))+arrow_up(80,380,840,60))}</div>
<div class="abs n">+76.1%</div>
<div class="abs n2">AED 171.26 BILLION · 9M 2026</div>
<div class="abs t a">قيمة التصرفات العقارية في أبوظبي بلغت {N("171.26")} مليار درهم خلال أول {N("9")} أشهر من {N("2026")}</div>
<div class="abs s">Source: Abu Dhabi Real Estate Centre via WAM · Abu Dhabi Media Office (Nov 2026)</div>''',story=True)

# ---------- S4: snagging checklist inside an arched door ----------
items=['المكيّف يبرّد زين؟','ضغط الماي والماي الحار؟','آثار رطوبة في السقف أو الجدران؟','الأبواب والدرايش تسكّر زين؟','الأفياش والإضاءة تشتغل؟','صوّر قراءة العدادات يوم الاستلام']
li=''.join(f'<div class="it"><i></i><span>{x}</span></div>' for x in items)
page('s4.html',SC+'''
.k{right:90px;top:280px}
.h{right:90px;top:322px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.dr{left:150px;top:560px;width:780px;height:1150px;border:1.5px solid #B99A5B;border-radius:390px 390px 0 0}
.dr2{left:170px;top:580px;width:740px;height:1130px;border:1px solid #E6DAC0;border-radius:370px 370px 0 0}
.kn{left:200px;top:1180px;width:18px;height:18px;border:1.5px solid #B99A5B;border-radius:50%}
.ls{left:250px;right:230px;top:820px;direction:rtl}
.it{display:flex;align-items:center;gap:22px;padding:22px 0;border-bottom:1px solid #EFE6D3;font:600 33px TJ,MS}
.it i{flex:none;width:34px;height:34px;border:1.5px solid #B99A5B;border-radius:50%}
.g{left:0;right:0;top:1740px;text-align:center;font:400 18px MS;color:#aaa}
.cap{left:0;right:0;top:700px;text-align:center;font:500 20px MS;letter-spacing:6px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · READY HOME</span></div>
<div class="abs h a">قبل ما تستلم شقة جاهزة<br><span>افحص هذي</span></div>
<div class="abs dr"></div><div class="abs dr2"></div><div class="abs kn"></div>
<div class="abs cap">HANDOVER CHECK</div>
<div class="abs ls a">{li}</div>
<div class="abs g">{GEN}</div>''',story=True)

# ---------- S5: teaser for 19:30 post, fanned documents ----------
from art import doc
fan=_svg(900,620,doc(90,170,250,330,48,7,False,-14)+doc(560,170,250,330,48,7,False,14)+doc(315,110,270,360,52,8,True,0))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 76px/1.25 TJ,MS}.h span{color:#B99A5B}
.fn{left:90px;top:640px}
.n{left:0;right:0;top:1270px;text-align:center;font:300 150px/1 MS}
.n2{left:0;right:0;top:1430px;text-align:center;font:500 20px MS;letter-spacing:6px;color:#B99A5B}
.go{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · READY HOMES</span></div>
<div class="abs h a">ناوي تشتري جاهز؟<br><span>لا توقّع قبل هالأوراق</span></div>
<div class="abs fn">{fan}</div>
<div class="abs n">05</div><div class="abs n2">DOCUMENTS TO ASK FOR</div>
<div class="abs go a"><span class="pill" style="font-size:30px;padding:12px 30px">شوف البوست الجديد ←</span></div>''',story=True)
