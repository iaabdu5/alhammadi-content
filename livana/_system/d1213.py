from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
ILL='Illustrative example only · General guidance, not financial advice'
ESC='Source: Abu Dhabi Law No. 3 of 2015 as amended by Law No. 2 of 2025 · DMT Administrative Decision No. 24 of 2025'

# ---------- P1 cover: giant 10 / 50 / 40 + split bar + construction -> handover drawing ----------
page('p1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:425px;font:500 30px CG;font-style:italic;color:#888}
.nums{left:90px;right:90px;top:520px;display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:flex-end}
.nums div{text-align:center;width:300px}
.nums b{display:block;font:300 170px/1 MS;letter-spacing:-4px}.nums b sup{font-size:60px;color:#B99A5B;vertical-align:top;margin-left:4px}
.nums p{font:700 28px TJ,MS;margin-top:8px}.nums i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.bar{left:90px;top:840px}
.dr{left:0;top:900px}
.q{right:90px;top:1210px;font:800 32px TJ,MS;color:#B99A5B}
.il{left:90px;top:1218px;font:500 20px TJ,MS;color:#999;direction:rtl}
''',f'''<div class="abs k"><span class="kick">INVESTMENT INTELLIGENCE · OFF-PLAN</span></div>
<div class="abs h a">خطة الدفع في الأوف بلان<br><span>اقراها قبل لا توقّع</span></div>
<div class="abs en">How an off-plan payment plan really works</div>
<div class="abs nums"><div><b>10<sup>%</sup></b><p class="a">عند الحجز</p><i>BOOKING</i></div><div><b>50<sup>%</sup></b><p class="a">خلال البناء</p><i>CONSTRUCTION</i></div><div><b>40<sup>%</sup></b><p class="a">عند التسليم</p><i>HANDOVER</i></div></div>
<div class="abs bar">{_svg(900,40,split_bar(0,6,900,26,(0.1,0.5,0.4)))}</div>
<div class="abs dr">{_svg(1080,300,frame_tower(250,280,150,260,5)+crane(150,280,250,200)+'<path d="M470 170 L610 170 M590 155 L610 170 L590 185" stroke-width="2.5"/>'+tower(700,280,120,260,1)+tower(840,280,90,200)+keys_art(110).replace('<svg','<g transform="translate(940,150)"><svg',1).replace('</svg>','</svg></g>',1)+'<path d="M80 280 L1000 280"/>')}</div>
<div class="abs q a">اسحب ←</div>
<div class="abs il">مثال توضيحي · النسب تختلف من مشروع لمشروع</div>
<div class="src">{ILL}</div>''')

# ---------- P2 staircase: AED 2,000,000 illustrative ----------
S=[('عند الحجز','BOOKING','10%','200,000','دفعة الحجز وتوقيع عقد البيع',130),
   ('خلال البناء','DURING CONSTRUCTION','50%','1,000,000','أقساط مربوطة بمواعيد أو بنسب إنجاز',260),
   ('عند التسليم','ON HANDOVER','40%','800,000','نقد أو تمويل بنكي وقت استلام المفتاح',390)]
st=''
for i,(a,e,p,v,d,hh) in enumerate(S):
    x=90+i*310
    st+=f'<div class="sp" style="left:{x}px;top:{1130-hh-200}px"><i>{p}</i><b>{v}</b><em>AED</em></div>'
    st+=f'<div class="sl a" style="left:{x}px;top:{1130-hh+20}px"><p>{a}</p><span>{d}</span><s>{e}</s></div>'
page('p2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}
.stp{left:90px;top:0}
.sp{position:absolute;width:290px;text-align:center}
.sp i{display:block;font:500 16px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}
.sp b{display:block;font:300 60px/1.1 MS;letter-spacing:-1px;margin-top:6px}.sp em{font:500 14px MS;letter-spacing:4px;color:#999;font-style:normal}
.sl{position:absolute;width:300px;padding:0 24px;text-align:right}
.sl p{font:800 30px TJ,MS}.sl span{display:block;font:500 21px/1.45 TJ,MS;color:#555;margin-top:6px}
.sl s{display:block;text-decoration:none;font:500 11px MS;letter-spacing:2px;color:#B99A5B;margin-top:8px;direction:ltr;text-align:right}
.tot{left:90px;right:90px;top:1150px;display:flex;flex-direction:row-reverse;align-items:center;gap:20px;border-top:1px solid #E6DAC0;padding-top:22px}
.tot p{font:700 28px TJ,MS}.tot b{margin-right:auto;font:300 44px MS}
''',f'''<div class="abs k"><span class="kick">EXAMPLE · AED 2,000,000 UNIT</span></div>
<div class="abs h a">مثال: شقة بـ {N("2,000,000")} درهم<br><span>كيف تتوزع الدفعات؟</span></div>
<div class="abs en">Illustrative 10 / 50 / 40 plan</div>
<div class="abs stp">{_svg(1080,1140,steps(0,1130,930,[130,260,390]))}</div>
{st}
<div class="abs tot"><p class="a">المجموع (بدون الرسوم والتسجيل)</p><b>2,000,000 AED</b></div>
<div class="src">{ILL}</div>''')

# ---------- P3 three plan types: icon circles + rows ----------
T=[('مرتبطة بالبناء','CONSTRUCTION-LINKED','تدفع كل ما يوصل المشروع نسبة إنجاز معيّنة. دفعتك تمشي مع تقدّم البناء.',
    _svg(170,170,frame_tower(55,140,60,110,6)+crane(40,140,110,90))),
   ('على تواريخ','TIME-LINKED','أقساط في تواريخ ثابتة (كل 3 أو 6 شهور مثلاً) بغض النظر عن سرعة البناء.',
    _svg(170,170,calendar_leaf(40,30,90,100,2))),
   ('بعد التسليم','POST-HANDOVER','جزء من المبلغ تكمّله بعد ما تستلم المفتاح، على فترة متفق عليها مع المطوّر.',
    keys_art(120))]
rows=''.join(f'<div class="r"><div class="ic">{svg}</div><div class="tx a"><p>{a}</p><span>{d}</span><i>{e}</i></div></div>' for a,e,d,svg in T)
page('p3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}
.rs{left:90px;right:90px;top:480px}
.r{display:flex;align-items:center;gap:40px;height:220px;border-bottom:1px dotted #CDB98E}
.ic{width:180px;height:180px;border:1.5px solid #B99A5B;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;outline:1px solid #E6DAC0;outline-offset:8px}
.tx{flex:1;text-align:right}.tx p{font:800 36px TJ,MS}.tx span{display:block;font:500 25px/1.5 TJ,MS;color:#555;margin-top:6px}
.tx i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:8px;direction:ltr;text-align:right}
.nt{right:90px;top:1170px;font:700 24px TJ,MS;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">3 TYPES OF PAYMENT PLAN</span></div>
<div class="abs h a">مو كل الخطط نفس الشي<br><span>{N("3")} أنواع لازم تفرّق بينها</span></div>
<div class="abs en">Construction-linked, time-linked, post-handover</div>
<div class="abs rs">{rows}</div>
<div class="abs nt a">بعض المشاريع تجمع أكثر من نوع في نفس الخطة.</div>
<div class="src">General guidance, not financial advice</div>''')

# ---------- P4 five questions + escrow box + CTA ----------
Q=['كل دفعة مربوطة بتاريخ ولا بنسبة إنجاز؟','دفعة التسليم كم؟ وجاهز لها نقد أو تمويل؟','في رسوم تسجيل أو خدمات فوق السعر؟',
   'شو يصير لو تأخرت عن دفعة؟ اقرأ البند في العقد','الحوالة رايحة لحساب الضمان الخاص بالمشروع؟']
qs=''.join(f'<div class="q"><span class="t">{N(f"0{i+1}")}</span><p class="a">{q}</p></div>' for i,q in enumerate(Q))
page('p4.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.qs{left:90px;right:90px;top:420px}
.q{display:flex;flex-direction:row-reverse;align-items:center;gap:22px;height:96px;border-bottom:1px solid #EFE6D3}
.q .t{width:62px;height:44px;background:#B99A5B;color:#fff;font:500 20px/44px MS;text-align:center;flex:none;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,14px 50%)}
.q p{font:700 30px TJ,MS;text-align:right}
.bx{left:90px;right:90px;top:935px;border:1.5px solid #B99A5B;padding:34px 36px 26px;text-align:right}
.bx .lb{position:absolute;right:30px;top:-16px;background:#fff;padding:0 14px;font:500 14px MS;letter-spacing:4px;color:#B99A5B}
.bx p{font:700 27px/1.55 TJ,MS}.bx p span{color:#B99A5B}
.c{right:90px;top:1155px}
''',f'''<div class="abs k"><span class="kick">5 QUESTIONS BEFORE YOU SIGN</span></div>
<div class="abs h a">قبل ما توقّع<br><span>اسأل هالـ {N("5")} أسئلة</span></div>
<div class="abs qs">{qs}</div>
<div class="abs bx a"><span class="lb">ESCROW · ABU DHABI</span><p>في أبوظبي، دفعات الأوف بلان تروح لـ<span>حساب ضمان خاص بالمشروع</span> في بنك معتمد، والمطوّر ما يسحب منه قبل إنجاز {N("20%")} من البناء إلا بضمان بنكي معتمد.</p></div>
<div class="abs c"><span class="pill a">عندك خطة دفع؟ راسلنا نقراها معك</span></div>
<div class="src">{ESC}</div>''')

# ---------- Q1 (19:30 single): which way does your balcony face? ----------
D=[('N','شمال','NORTH','شمس مباشرة أقل وظل أكثر. مريح في الصيف.'),
   ('E','شرق','EAST','شمس الصبح، ويبرد المكان من العصر.'),
   ('W','غرب','WEST','شمس العصر قوية في الصيف، بس منظر الغروب.'),
   ('S','جنوب','SOUTH','شمس أطول خلال اليوم، تحلى في الشتا.')]
tiles=''.join(f'<div class="tl"><span class="lt">{l}</span><p class="a">{a}</p><i>{e}</i><span class="d a">{d}</span></div>' for l,a,e,d in D)
page('q1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:410px;font:500 28px CG;font-style:italic;color:#888}
.dr{left:60px;top:250px}
.ew{position:absolute;font:500 16px MS;letter-spacing:4px;color:#B99A5B}
.gr{left:90px;right:90px;top:640px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.tl{position:relative;border:1.5px solid #E6DAC0;padding:24px 28px 22px;text-align:right;height:200px}
.tl:nth-child(1),.tl:nth-child(4){background:#FBF7EE}
.lt{position:absolute;left:24px;top:22px;width:58px;height:58px;border:1.5px solid #B99A5B;border-radius:50%;text-align:center;font:300 30px/56px MS;color:#B99A5B}
.tl p{font:800 34px TJ,MS}.tl i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;direction:ltr;text-align:right;margin-top:2px}
.tl .d{display:block;font:500 23px/1.45 TJ,MS;color:#555;margin-top:10px}
.tip{left:90px;right:90px;top:1090px;background:#B99A5B;color:#fff;padding:18px 28px;text-align:right;font:700 26px/1.5 TJ,MS}
''',f'''<div class="abs k"><span class="kick">LIFESTYLE · ORIENTATION</span></div>
<div class="abs h a">وين تطالع<br><span>بلكونتك؟</span></div>
<div class="abs en">Orientation changes how a home feels</div>
<div class="abs dr">{_svg(500,370,sun_path(250,340,190))}</div>
<div class="ew" style="left:76px;top:600px">E · شرق</div><div class="ew" style="left:470px;top:600px">W · غرب</div>
<div class="abs gr">{tiles}</div>
<div class="abs tip a">نصيحة: زور الوحدة وقت العصر، واطلب مخطط الموقع عشان تعرف اتجاه الواجهة.</div>
<div class="src">General guidance · Sun exposure also depends on floor, shading and neighbouring buildings</div>''')

# ================= STORIES =================
# S1 good morning: shuttered window with Qasr Al Watan
page('s1.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.h{left:90px;right:90px;top:335px;text-align:center;font:800 80px/1.3 TJ}.h span{color:#B99A5B}
.wn{left:0;top:620px}
.in{left:290px;top:700px;width:500px;height:640px;overflow:hidden}
.in svg{position:absolute;left:-290px;top:150px}
.cp{left:0;right:0;top:1440px;text-align:center;font:500 42px CG;font-style:italic;color:#777}
.t{left:120px;right:120px;top:1560px;text-align:center;font:600 36px/1.5 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · SUNDAY</span></div>
<div class="abs h a">صباح الأحد<br><span>من أبوظبي</span></div>
<div class="abs wn">{_svg(1080,820,shutters(290,80,500,640))}</div>
<div class="abs in">{qasr_scene(1080,520)}</div>
<div class="abs cp">Qasr Al Watan</div>
<div class="abs t a">قهوتك جاهزة؟ اليوم نتكلم عن خطط الدفع ☕</div>''',story=True)

# S2 word of the day: POST-HANDOVER PLAN on a spiral notebook card
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.cd{left:0;top:420px}
.w{left:150px;right:150px;top:600px;text-align:center;font:300 64px/1.2 MS;letter-spacing:4px}
.ph{left:0;right:0;top:770px;text-align:center;font:500 30px CG;font-style:italic;color:#999}
.ar{left:150px;right:150px;top:850px;text-align:center;font:800 64px TJ;color:#B99A5B}
.m{left:170px;right:170px;top:990px;text-align:center;font:500 34px/1.7 TJ,MS;color:#333}
.ex{left:170px;right:170px;top:1290px;text-align:center;font:500 27px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:24px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs cd">{_svg(1080,1100,spiral_card(110,40,860,1020,14))}</div>
<div class="abs w">POST-HANDOVER<br>PLAN</div>
<div class="abs ph">noun · real estate</div>
<div class="abs ar a">خطة ما بعد التسليم</div>
<div class="abs m a">خطة دفع تخليك تستلم الوحدة قبل لا تكمّل كل المبلغ، والباقي تدفعه على أقساط بعد التسليم حسب العقد.</div>
<div class="abs ex a">مثال: تدفع جزء قبل التسليم، والباقي على أقساط بعده.<br>كل مشروع له نسبه الخاصة.</div>''',story=True)

# S3 teaser post 1 (12:30): vertical split column 10/50/40
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 80px/1.3 TJ}.h span{color:#B99A5B}
.col{left:300px;top:640px;width:200px;height:820px}
.sg{position:absolute;left:0;width:200px;border:2px solid #B99A5B}
.lb{position:absolute;left:560px;font:300 110px/1 MS}.lb i{display:block;font:500 15px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:6px}
.c{left:0;right:0;top:1580px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · NOW</span></div>
<div class="abs h a"><span style="font:300 92px MS;color:#111" dir="ltr">10 · 50 · 40</span><br><span>شو يعني؟</span></div>
<div class="abs col"><div class="sg" style="top:0;height:74px;background:#B99A5B"></div><div class="sg" style="top:90px;height:402px;background:#E9DCBF"></div><div class="sg" style="top:508px;height:312px;background:#fff"></div></div>
<div class="lb" style="top:640px">10%<i>BOOKING</i></div>
<div class="lb" style="top:860px">50%<i>CONSTRUCTION</i></div>
<div class="lb" style="top:1240px">40%<i>HANDOVER</i></div>
<div class="abs c"><span class="pill a" style="font-size:32px;padding:12px 34px">خطة الدفع بالتفصيل، البوست نزل</span></div>''',story=True)

# S4 did-you-know: 20% escrow rule with tower under construction + dashed 20% line
page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:110px;right:110px;top:350px;text-align:center;font:800 64px/1.35 TJ}.h span{color:#B99A5B}
.dr{left:0;top:600px}
.big{left:600px;top:1050px;font:300 200px/1 MS;letter-spacing:-4px}
.bl{left:610px;top:1260px;font:500 15px MS;letter-spacing:4px;color:#B99A5B}
.m{left:110px;right:110px;top:1420px;text-align:center;font:500 32px/1.65 TJ,MS;color:#333}
.s{left:110px;right:110px;top:1660px;text-align:center;font:400 17px/1.5 MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">فلوسك في الأوف بلان<br><span>محمية بحساب ضمان</span></div>
<div class="abs dr">{_svg(1080,780,frame_tower(200,760,260,700,3)+crane(110,760,560,330)+'<path d="M120 620 L560 620" stroke-dasharray="10 10" stroke-width="2.5"/><path d="M60 760 L1020 760"/>')}</div>
<div class="abs big">20%</div><div class="abs bl">CONSTRUCTION FIRST</div>
<div class="abs m a">في أبوظبي، المطوّر ما يسحب من حساب ضمان المشروع قبل إنجاز {N("20%")} من البناء، إلا بضمان بنكي معتمد.</div>
<div class="abs s">Abu Dhabi Law No. 3 of 2015 (amended by Law No. 2 of 2025) · DMT Decision No. 24 of 2025</div>''',story=True)

# S5 checklist on a tablet: mortgage pre-approval paperwork
C=['الهوية الإماراتية والجواز','شهادة راتب حديثة','كشف حساب بنكي لآخر الشهور','آخر قسايم الراتب','لو صاحب عمل: الرخصة التجارية']
cl=''.join(f'<div class="ci"><span class="bx"></span><p class="a">{c}</p></div>' for c in C)
page('s5.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.h{left:90px;right:90px;top:335px;text-align:center;font:800 70px/1.3 TJ}.h span{color:#B99A5B}
.tb{left:0;top:600px}
.ls{left:250px;right:250px;top:760px}
.hd{text-align:right;font:500 15px MS;letter-spacing:4px;color:#B99A5B;border-bottom:1px solid #E6DAC0;padding-bottom:14px;margin-bottom:6px;direction:ltr;text-align:left}
.ci{display:flex;flex-direction:row-reverse;align-items:center;gap:22px;height:118px;border-bottom:1px solid #F0E7D4}
.ci .bx{width:36px;height:36px;border:2px solid #B99A5B;border-radius:8px;flex:none}
.ci p{font:700 32px TJ,MS;text-align:right}
.n{left:250px;right:250px;top:1440px;text-align:center;font:500 24px/1.5 TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · MORTGAGE PRE-APPROVAL</span></div>
<div class="abs h a">ناوي تموّل دفعة التسليم؟<br><span>جهّز هذي من الحين</span></div>
<div class="abs tb">{_svg(1080,1060,tablet(200,20,680,1000))}</div>
<div class="abs ls"><div class="hd">TO PREPARE</div>{cl}</div>
<div class="abs n a">المتطلبات تختلف من بنك لبنك، تأكد من بنكك.</div>''',story=True)

# S6 teaser post 2 (19:30): sun path + question
page('s6.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 84px/1.3 TJ}.h span{color:#B99A5B}
.dr{left:40px;top:640px}
.ew{position:absolute;font:500 20px MS;letter-spacing:5px;color:#B99A5B}
.o{left:0;right:0;top:1360px;text-align:center;font:300 54px MS;letter-spacing:30px;color:#111}
.c{left:0;right:0;top:1580px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · NOW</span></div>
<div class="abs h a">وين تطالع<br><span>بلكونتك؟</span></div>
<div class="abs dr">{_svg(1000,640,sun_path(500,600,380))}</div>
<div class="ew" style="left:60px;top:1260px">EAST</div><div class="ew" style="left:930px;top:1260px">WEST</div>
<div class="abs o">N E S W</div>
<div class="abs c"><span class="pill a" style="font-size:32px;padding:12px 34px">الاتجاه يفرق، شوف البوست</span></div>''',story=True)
