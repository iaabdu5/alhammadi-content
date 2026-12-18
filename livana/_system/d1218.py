from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Urban Planning and Permits Centre, DMT, via WAM (Emirates 24|7, Gulf Today) · 17 Dec 2026 · Drawings are impressions'
HEAD='''.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}'''

# ===== A1 cover: plot split from above, dimension lines
sv=DEFS+sun(540,300,300)+plot_split(150,140,780,420)+dim_line(150,70,930,70)+dim_line(150,640,540,640)+dim_line(540,640,930,640)
page('a1.html','''
.k{right:90px;top:205px}.h{right:90px;top:245px;text-align:right;font:800 74px/1.28 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:445px;font:500 30px CG;font-style:italic;color:#888}
.d{left:90px;top:210px;text-align:left}.d b{display:block;font:300 92px/1 MS;letter-spacing:-2px}.d i{font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal}
.sv{left:0;top:520px}
.t{width:390px;text-align:center;font:300 46px MS;background:#fff;padding:0 10px}.t small{font-size:24px;color:#B99A5B}
''',f'''<div class="abs d"><b>17.12</b><i>NEW FRAMEWORK</i></div>
<div class="abs k"><span class="kick">LAND · ABU DHABI</span></div>
<div class="abs h a">أرض مشتركة؟<br><span>صار لها قواعد تقسيم موحّدة</span></div>
<div class="abs en">Unified rules for subdividing land</div>
<div class="abs sv">{_svg(1080,820,sv)}</div>
<div class="abs t" style="left:345px;top:{520+44}px">{N('1,080')} <small>m²</small></div>
<div class="abs t" style="left:150px;top:{520+660}px;width:390px">{N('540')} <small>m²</small></div>
<div class="abs t" style="left:540px;top:{520+660}px;width:390px">{N('540')} <small>m²</small></div>
<div class="src">{SRC}</div>''')

# ===== A2 two-column spec table
C=[('مدينة أبوظبي','وحضر العين','ABU DHABI CITY · URBAN AL AIN',('1,080','540','15'),0.5),('الظفرة','وريف العين','AL DHAFRA · RURAL AL AIN',('1,800','900','20'),0.62)]
ROWS=[('الأرض الأصلية','ORIGINAL PLOT','m²'),('كل قطعة بعد التقسيم','EACH NEW PLOT','m²'),('واجهة كل قطعة','FRONTAGE','m')]
def icon(sc):
    w=300*sc
    return _svg(320,150,plot_split(160-w/2,20,w,90,houses=False,street=False,cars=False))
cols=''
for i,(a,b,e,v,sc) in enumerate(C):
    cols+=f'<div class="col" style="left:{90+i*460}px"><div class="ic">{icon(sc)}</div><p class="a">{a}<br><span>{b}</span></p><i>{e}</i>'
    cols+=''.join(f'<div class="v"><b>{n}</b><small>{u}</small></div>' for n,(_,_,u) in zip(v,ROWS))+'</div>'
lab=''.join(f'<div class="abs lb a" style="top:{745+j*170}px"><p>{a}</p><i>{e}</i></div>' for j,(a,e,_) in enumerate(ROWS))
page('a2.html',HEAD+'''
.col{position:absolute;top:470px;width:440px;text-align:center}.ic{height:150px}
.col p{font:800 38px/1.2 TJ,MS;margin-top:4px}.col p span{color:#B99A5B;font-weight:700;font-size:30px}.col i{display:block;font:500 12px MS;letter-spacing:3px;color:#999;font-style:normal;margin:8px 0 0}
.v{height:170px;display:flex;align-items:center;justify-content:center;gap:10px}.v b{font:300 96px/1 MS;letter-spacing:-3px}.v small{font:500 28px MS;color:#B99A5B}
.col:first-of-type .v{}
.hr{left:90px;right:90px;height:1px;background:#E6DAC0}
.vr{left:540px;top:470px;width:1px;height:720px;background:#E6DAC0}
.lb{display:none}
.cap{left:90px;right:90px;top:1238px;text-align:center;font:500 25px TJ,MS;color:#666}
.rl{left:540px;width:0}
''',f'''<div class="abs k"><span class="kick">MINIMUM SIZES</span></div>
<div class="abs h a">الحد الأدنى للمساحات<br><span class="g">حسب المنطقة</span></div>
<div class="abs en">Phase one: residential land and public housing</div>
<div class="abs vr"></div>{''.join(f'<div class="abs hr" style="top:{730+j*170}px"></div>' for j in range(3))}
{cols}
{''.join(f'<div class="abs rt a" style="left:0;right:0;top:{738+j*170}px;text-align:center"><span style="background:#fff;padding:0 16px;font:700 22px TJ,MS;color:#B99A5B">{a}</span></div>' for j,(a,e,_) in enumerate(ROWS))}
<div class="abs cap a">الأرقام من الإطار الموحّد لتقسيم الأراضي: المرحلة الأولى</div>
<div class="src">{SRC}</div>''')

# ===== A3 every new plot needs: 4 rows along a vertical ruler with the split plot drawn big on the left
R=[('مدخل مستقل','OWN ENTRANCE','بوابة خاصة لكل قطعة'),('مواقف حسب المعايير','PARKING','مواقف تطابق المعايير المعتمدة'),('توصيلات خاصة','OWN UTILITIES','ربط مستقل بشبكات البنية التحتية'),('تصلح لبناء مستقل','INDEPENDENT BUILD','تُبنى وتُستخدم لحالها')]
sv=DEFS+sun(250,820,300)+f'<g transform="translate(40,420) rotate(-90 230 230)">{plot_split(20,60,440,330,street=False)}</g>'
page('a3.html',HEAD+'''
.sv{left:0;top:0}
.r{right:90px;width:520px;display:flex;direction:rtl;gap:24px;align-items:flex-start}
.r b{flex:none;width:70px;height:70px;border-radius:50%;border:2.5px solid #B99A5B;font:300 34px/66px MS;text-align:center;color:#B99A5B}
.r p{font:800 36px/1.2 TJ,MS}.r i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:6px 0}.r span{font:500 27px/1.45 TJ,MS;color:#555}
.line{left:1000px;top:520px;width:1px;height:600px;background:#E6DAC0}
.note{left:90px;right:90px;top:1170px;border:1.5px solid #E6DAC0;border-right:6px solid #B99A5B;padding:20px 28px;text-align:right;font:500 26px/1.5 TJ,MS;color:#444}
''',f'''<div class="abs sv">{_svg(1080,1350,sv)}</div>
<div class="abs k"><span class="kick">EACH NEW PLOT NEEDS</span></div>
<div class="abs h a">كل قطعة جديدة<br><span class="g">لازم يكون لها</span></div>
<div class="abs en">Four conditions per plot</div>
{''.join(f'<div class="abs r" style="top:{490+i*165}px"><b>{i+1}</b><div class="a"><p>{a}</p><i>{e}</i><span>{d}</span></div></div>' for i,(a,e,d) in enumerate(R))}
<div class="abs note a">الرسوم وتكاليف توصيل أو نقل الخدمات على صاحب الطلب</div>
<div class="src">{SRC}</div>''')

# ===== A4 how to apply: horizontal route right-to-left + not included box + CTA
S=[('موافقة كل الملاك','ALL OWNERS AGREE'),('طلب عبر تم','APPLY ON TAMM'),('مراجعة التخطيط','DMT PLANNING'),('اعتماد وتسجيل','ADREC REGISTERS')]
xs=[870,630,390,150]
sv=f'<path d="M150 0 L870 0" stroke-width="3"/>'+''.join(f'<circle cx="{x}" cy="0" r="46" fill="{G if i==3 else "#fff"}" stroke-width="3"/>' for i,x in enumerate(xs))
page('a4.html',HEAD+'''
.sv{left:0;top:500px}.st{width:240px;text-align:center}.st p{font:800 29px/1.25 TJ,MS}.st i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px}
.nm{width:92px;text-align:center;font:300 40px/92px MS}
.bx{left:90px;right:90px;top:830px;border:2px solid #B99A5B;border-radius:18px;padding:44px 40px 30px}
.bx .t{position:absolute;right:40px;top:-22px;background:#fff;padding:0 16px;font:800 30px TJ,MS;color:#B99A5B}
.bx ul{list-style:none;direction:rtl;display:grid;grid-template-columns:1fr 1fr;gap:14px 30px}.bx li{font:500 26px/1.4 TJ,MS;color:#444}.bx li:before{content:"—";color:#B99A5B;margin-left:10px}
.cta{right:90px;top:1200px}
''',f'''<div class="abs k"><span class="kick">HOW IT WORKS</span></div>
<div class="abs h a">من الطلب<br><span class="g">إلى التسجيل</span></div>
<div class="abs en">Apply online, approval by the Abu Dhabi Real Estate Centre</div>
<div class="abs sv">{_svg(1080,120,sv,vb="0 -60 1080 120")}</div>
{''.join(f'<div class="abs nm" style="left:{x-46}px;top:{514}px;color:{"#fff" if i==3 else "#B99A5B"}">{i+1}</div><div class="abs st a" style="left:{x-120}px;top:640px"><p>{a}</p><i>{e}</i></div>' for i,((a,e),x) in enumerate(zip(S,xs)))}
<div class="abs bx"><div class="t a">ما يشمل</div><ul>
<li>مناطق التطوير والاستثمار</li><li>أراضي المرافق العامة</li><li>العزب والاستراحات</li><li>مناطق إعادة التخطيط</li><li style="grid-column:1/3">تقسيم الوحدات داخل المباني (الشقق)</li></ul></div>
<div class="abs cta"><span class="pill a">عندك سؤال عن أرضك أو بيتك؟ راسلنا</span></div>
<div class="src">{SRC}</div>''')

# ===== B1 (19:30 single) villa: plot area vs built-up area
Q=[('شو داخل في المساحة المبنية؟','WHAT IS COUNTED','الملحق؟ الكراج المغطى؟ الطابق الثاني؟'),('كم باقي للحوش؟','OPEN SPACE','الحديقة، المواقف، ومكان للتوسعة'),('الرقم من وين؟','CHECK THE SOURCE','قارن الإعلان مع المخطط المعتمد وسند الملكية')]
page('b1.html',HEAD+'''
.sv{left:0;top:0}.lb{font:500 13px MS;letter-spacing:4px;color:#B99A5B}.lb b{display:block;font:800 30px TJ,MS;color:#111;letter-spacing:0}
.q{right:90px;width:470px;text-align:right;direction:rtl}.q p{font:800 32px/1.25 TJ,MS}.q i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:6px 0}.q span{font:500 25px/1.45 TJ,MS;color:#555}
.q:before{content:"";display:block;width:60px;height:3px;background:#B99A5B;margin-bottom:16px;margin-right:0}
''',f'''<div class="abs sv">{_svg(1080,1350,DEFS+sun(270,800,280)+villa_plan(80,500,400,640)+dim_line(80,1180,480,1180))}</div>
<div class="abs lb" style="left:90px;top:440px">PLOT AREA<b class="a" style="text-align:left;direction:rtl">مساحة الأرض</b></div>
<div class="abs lb" style="left:150px;top:690px;background:#fff;padding:6px 12px;border:1px solid #E6DAC0">BUA<b class="a">المساحة المبنية</b></div>
<div class="abs k"><span class="kick">VILLA BASICS</span></div>
<div class="abs h a">مساحة الأرض<br><span class="g">مو نفس المساحة المبنية</span></div>
<div class="abs en">Plot area vs built-up area</div>
{''.join(f'<div class="abs q" style="top:{500+i*215}px"><p>{a}</p><i>{e}</i><span>{d}</span></div>' for i,(a,e,d) in enumerate(Q))}
<div class="src">General guidance · Livana Real Estate · Drawing is an impression</div>''')

# ===== STORIES
# S1 Jumu'ah: book stand + prayer beads + crescent and stars
sv=DEFS+sun(540,560,470)+rehal(540,980,1.5)+misbaha(845,930,70,29,7)+crescent(250,250,70)+star4(390,170,18)+star4(770,250,14)+star4(880,140,22)+star4(170,420,12)
page('s1.html',SC+'''
.sv{left:0;top:260px}.h{left:0;right:0;top:1330px;text-align:center;font:800 104px/1.2 TJ,MS;color:#B99A5B}
.d{left:130px;right:130px;top:1480px;text-align:center;font:700 44px/1.6 TJ,MS}.en{left:0;right:0;top:1660px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,1060,sv)}</div>
<div class="abs h a">جمعة مباركة</div><div class="abs d a">اللهم اجعل بيوتنا عامرة بذكرك<br>ومليانة خير وبركة</div><div class="abs en">Jumu'ah Mubarak</div>''',story=True)

# S2 word of the day FRONTAGE
sv=DEFS+sun(540,260,250)+plot_split(240,80,600,360,split=False,cars=True)+dim_line(240,555,840,555)
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}.w{left:0;right:0;top:390px;text-align:center;font:300 110px/1 MS;letter-spacing:12px}
.wa{left:0;right:0;top:530px;text-align:center;font:800 64px TJ,MS;color:#B99A5B}.sv{left:0;top:660px}
.ar{left:0;right:0;top:1180px;text-align:center}.ar span{background:#fff;padding:0 18px;font:300 44px MS}
.m{left:120px;right:120px;top:1330px;text-align:center;font:500 40px/1.6 TJ,MS}.ex{left:150px;right:150px;top:1520px;text-align:center;font:500 31px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs w">FRONTAGE</div><div class="abs wa a">واجهة الأرض</div>
<div class="abs sv">{_svg(1080,640,sv)}</div><div class="abs ar"><span>15 m ?</span></div>
<div class="abs m a">طول ضلع الأرض اللي يطل على الشارع، ومنه يكون المدخل</div>
<div class="abs ex a">في قواعد التقسيم الجديدة: {N('15')} متر على الأقل لكل قطعة في مدينة أبوظبي</div>''',story=True)

# S3 teaser of post 1 (12:30)
sv=DEFS+sun(540,330,330)+plot_split(170,120,740,430)
page('s3.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 84px/1.25 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:580px}.n{top:1300px;width:540px;text-align:center;font:300 150px/1 MS;letter-spacing:-4px}.n small{font-size:40px;color:#B99A5B;letter-spacing:0}
.cta{left:0;right:0;top:1640px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW · LAND SUBDIVISION</span></div><div class="abs h a">أرض العائلة<br><span>تنقسم لقطعتين؟</span></div>
<div class="abs sv">{_svg(1080,700,sv)}</div>
<div class="abs n" style="left:0">540<small>m²</small></div><div class="abs n" style="left:540px">540<small>m²</small></div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">التفاصيل في البوست الجديد</span></div>''',story=True)

# S4 did you know: TAMM tablet
page('s4.html',SC+'''
.k{right:90px;top:290px}.h{right:90px;top:335px;text-align:right;font:800 72px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:600px}.scr{left:330px;width:420px;top:800px;text-align:center}.scr b{display:block;font:300 120px/1 MS;letter-spacing:8px}.scr p{font:800 46px TJ,MS;color:#B99A5B;margin-top:10px}.scr i{display:block;font:500 16px MS;letter-spacing:5px;color:#999;font-style:normal;margin-top:30px}
.f{left:110px;right:110px;top:1400px;text-align:center;font:500 36px/1.6 TJ,MS}.f b{color:#B99A5B}
.s{left:100px;right:100px;top:1640px;text-align:center;font:500 21px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div><div class="abs h a">طلب تقسيم الأرض<br><span>صار أونلاين</span></div>
<div class="abs sv">{_svg(1080,720,DEFS+sun(540,340,360)+tablet(300,40,480,620))}</div>
<div class="abs scr"><b>TAMM</b><p class="a">منصة تم</p><i>APPLY ONLINE</i></div>
<div class="abs f a">والاعتماد والتسجيل النهائي<br>عن طريق <b>مركز أبوظبي العقاري</b></div>
<div class="abs s">Source: DMT via WAM, 17 Dec 2026</div>''',story=True)

# S5 checklist on a large sealed document
K=['إثبات الملكية أو التخصيص','موافقة كل الملاك','الأرض بدون نزاع أو حجز','الحصص مطابقة لمخطط القطعة','جهّز الرسوم وتكاليف التوصيلات']
page('s5.html',SC+'''
.k{left:0;right:0;top:265px;text-align:center}.h{left:0;right:0;top:305px;text-align:center;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:520px}.ls{left:200px;right:200px;top:720px}
.i{display:flex;direction:rtl;align-items:center;gap:26px;height:150px;border-bottom:1px solid #E6DAC0;font:700 37px TJ,MS}.i:last-child{border:0}
.i b{width:54px;height:54px;border:2.5px solid #B99A5B;border-radius:50%;flex:none;font:300 26px/50px MS;text-align:center;color:#B99A5B}
.s{left:100px;right:100px;top:1700px;text-align:center;font:500 21px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU APPLY</span></div><div class="abs h a">ناوي تقسم أرض العائلة؟<br><span>جهّز هذي أول</span></div>
<div class="abs sv">{_svg(1080,1150,doc(150,60,780,1060,110,0,True,0))}</div>
<div class="abs ls">{''.join(f'<div class="i"><b>{i+1}</b>{t}</div>' for i,t in enumerate(K))}</div>
<div class="abs s">Source: DMT via WAM, 17 Dec 2026 · General guidance</div>''',story=True)

# S6 teaser of post 2 (19:30)
page('s6.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 78px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:560px}.vs{left:0;right:0;top:1440px;text-align:center;font:300 70px MS;letter-spacing:6px}.vs b{color:#B99A5B;font-weight:300}
.cta{left:0;right:0;top:1640px;text-align:center}
''',f'''<div class="abs k"><span class="kick">VILLA BASICS</span></div><div class="abs h a">تشتري فيلا؟<br><span>فرّق بين الرقمين</span></div>
<div class="abs sv">{_svg(1080,860,DEFS+sun(540,420,420)+villa_plan(260,40,560,800))}</div>
<div class="abs vs">PLOT <b>vs</b> BUA</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">شوف البوست الجديد</span></div>''',story=True)
