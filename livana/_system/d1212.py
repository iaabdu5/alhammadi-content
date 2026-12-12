from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Abu Dhabi Real Estate Centre (ADREC) via Abu Dhabi Media Office · Gulf News, 7 Nov 2026 · Data: Jan–Sep 2026'
TOT=171.26
V=[('بيع','SALES',119.33,'23,749'),('رهن عقاري','MORTGAGES',45.92,'14,390'),('مساطحة وإيجار طويل','MUSATAHA & LONG LEASE',5.57,'268'),('هبات','GIFTS',0.44,'76')]
JL=[v[2]/TOT*0.9 for v in V]; JL[3]=max(JL[3],0.012)

# ---------- A1 cover: jar with layers + giant thin total ----------
lg=''.join(f'<div class="lg"><span class="sw" style="background:{c}"></span><p class="a">{a}</p><i>{N(f"{v:g}")}</i></div>' for (a,e,v,n),c in zip(V,['#E9DCBF','#F4ECDB','#FBF7EE','#fff']))
page('a1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 60px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:410px;font:500 30px CG;font-style:italic;color:#888}
.jr{left:70px;top:500px}
.big{right:90px;top:540px;text-align:right;font:300 150px/1 MS;letter-spacing:-3px}
.bl2{right:94px;top:705px;font:500 15px MS;letter-spacing:5px;color:#B99A5B}
.lgs{right:90px;top:790px;width:470px}
.lg{display:flex;flex-direction:row-reverse;align-items:center;gap:16px;height:70px;border-bottom:1px solid #EFE6D3}
.sw{width:26px;height:26px;border:2px solid #B99A5B;flex:none}
.lg p{font:700 27px TJ,MS}.lg i{margin-right:auto;font:300 30px MS;font-style:normal}
.q{right:90px;top:1110px;font:800 34px TJ,MS;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">MARKET INTELLIGENCE · 9M 2026</span></div>
<div class="abs h a">{N("171")} مليار درهم تصرفات عقارية<br><span>بس كم منها بيع فعلي؟</span></div>
<div class="abs en">What's really inside Abu Dhabi's AED 171bn?</div>
<div class="abs jr">{_svg(460,720,jar(20,700,420,640,JL))}</div>
<div class="abs big">171.26</div><div class="abs bl2">AED BILLION · JAN–SEP 2026</div>
<div class="abs lgs">{lg}</div>
<div class="abs q a">اسحب يسار ←</div>
<div class="src">{SRC}</div>''')

# ---------- A2 treemap: block areas proportional to value ----------
W,H=900,560; sw=W*V[0][2]/TOT; rw=W-sw; r=[v[2] for v in V[1:]]; rs=sum(r)
h1=H*r[0]/rs; h2=H*r[1]/rs; h3=H-h1-h2
tm=f'''<div class="tb t0" style="left:0;top:0;width:{sw-8}px;height:{H}px"><b>119.33</b><em>AED BN · 69.7%</em><p class="a">بيع</p><i>SALES · 23,749 DEALS</i></div>
<div class="tb t1" style="left:{sw}px;top:0;width:{rw}px;height:{h1-8}px"><b class="s">45.92</b><em>AED BN · 26.8%</em><p class="a">رهن عقاري</p><i>MORTGAGES · 14,390</i></div>
<div class="tb t2" style="left:{sw}px;top:{h1}px;width:{rw}px;height:{h2+h3}px"><span class="t2t">5.57 + 0.44 ↓</span></div>'''
page('a2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.tm{left:90px;top:430px;width:900px;height:560px}
.tb{position:absolute;border:2px solid #B99A5B;padding:26px 28px;text-align:right}
.t0{background:#F6EEDC}.t1{background:#FBF7EE}.t2{background:#fff;border-style:dashed}
.tb b{display:block;font:300 108px/1 MS;letter-spacing:-2px;direction:ltr;text-align:right}.tb b.s{font-size:62px}
.tb em{display:block;font:500 14px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:10px;direction:ltr}
.tb p{font:800 40px TJ,MS;margin-top:18px}.t1 p{font-size:28px;margin-top:8px}
.tb i{display:block;font:500 13px MS;letter-spacing:3px;color:#777;font-style:normal;margin-top:6px;direction:ltr}
.t2t{position:absolute;right:18px;top:50%;transform:translateY(-50%);font:500 18px MS;color:#B99A5B;direction:ltr}.t0 i{position:absolute;left:28px;bottom:26px}
.sm{left:90px;right:90px;top:1030px}
.sr{display:flex;flex-direction:row-reverse;align-items:center;gap:18px;height:78px;border-bottom:1px solid #EFE6D3}
.sr .d{width:16px;height:16px;border:2px solid #B99A5B;border-radius:50%;flex:none}
.sr p{font:700 28px TJ,MS}.sr i{font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.sr b{margin-right:auto;font:300 36px MS}.sr s{text-decoration:none;font:500 14px MS;color:#999;letter-spacing:2px;margin-left:14px}
''',f'''<div class="abs k"><span class="kick">INSIDE THE 171.26</span></div>
<div class="abs h a">وين راحت <span>{N("171")} مليار؟</span></div>
<div class="abs en">Value by transaction type, Jan–Sep 2026</div>
<div class="abs tm">{tm}</div>
<div class="abs sm">
<div class="sr"><span class="d"></span><p class="a">مساطحة وإيجار طويل</p><i>MUSATAHA & LONG LEASE</i><b>5.57 <s>AED BN · 268 DEALS</s></b></div>
<div class="sr"><span class="d"></span><p class="a">هبات</p><i>GIFTS</i><b>0.44 <s>AED BN · 76 DEALS</s></b></div>
<div class="sr" style="border:0"><span class="d" style="background:#B99A5B"></span><p class="a">المجموع: {N("38,483")} صفقة</p><i>TOTAL DEALS</i><b>171.26 <s>AED BN</s></b></div>
</div>
<div class="src">{SRC}</div>''')

# ---------- A3 top 5 areas as proportional towers ----------
A=[('الريم','REEM',29.86),('الحديريات','HUDAYRIYAT',28.62),('السعديات','SAADIYAT',18.69),('ياس','YAS',13.4),('مدينة زايد','ZAYED CITY',5.36)]
gap=900/5; bt=1080-30
lab=''
for i,(a,e,v) in enumerate(A):
    cx=90+gap*(i+0.5); top=460+590-(620-120)*v/29.86
    lab+=f'<div class="v" style="left:{cx-90}px;top:{top-70}px"><b>{v:g}</b></div><div class="nm" style="left:{cx-90}px;top:{460+590+18}px"><p class="a">{a}</p><i>{e}</i></div>'
page('a3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.un{left:90px;top:220px;font:500 14px MS;letter-spacing:4px;color:#B99A5B}
.tw{left:90px;top:460px}
.v,.nm{position:absolute;width:180px;text-align:center}
.v b{font:300 50px/1 MS}
.nm p{font:700 25px TJ,MS}.nm i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.nt{right:90px;left:90px;top:1180px;text-align:right;font:600 25px/1.6 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">TOP 5 AREAS · VALUE</span></div>
<div class="abs un">AED BILLION</div>
<div class="abs h a">أعلى <span>{N("5")} مناطق</span> بقيمة التصرفات</div>
<div class="abs en">Where the money went, Jan–Sep 2026</div>
<div class="abs tw">{_svg(900,620,area_towers(900,620,[v for a,e,v in A],100))}</div>
{lab}
<div class="abs nt a">الأرقام بالمليار درهم وتشمل كل أنواع التصرفات في المنطقة، مو المبيعات بس.</div>
<div class="src">{SRC} · Illustrative drawing</div>''')

# ---------- A4 growth rows: value vs count + reading tip + CTA ----------
G3=[('البيع','SALES','+105%','+49.2%'),('الرهن العقاري','MORTGAGES','+30.2%','+13.2%'),('الإجمالي','ALL TRANSACTIONS','+76.1%','+32.8%')]
rows=''.join(f'<div class="gr"><div class="c1">{v}</div><div class="c2">{n}</div><div class="nm2 a">{a}<i>{e}</i></div></div>' for a,e,v,n in G3)
page('a4.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.hd{left:90px;right:90px;top:420px;display:flex;direction:ltr;font:500 14px MS;letter-spacing:4px;color:#B99A5B}
.hd span{width:250px}.hd span:last-child{margin-left:auto;text-align:right;width:auto}
.gs{left:90px;right:90px;top:450px}
.gr{display:flex;direction:ltr;align-items:center;height:140px;border-bottom:1px solid #E6DAC0}
.c1{width:250px;font:300 70px MS;color:#111}.c2{width:250px;font:300 70px MS;color:#C9AE77}
.nm2{margin-left:auto;text-align:right;font:800 34px TJ}.nm2 i{display:block;font:500 13px MS;letter-spacing:3px;color:#999;font-style:normal;direction:ltr;text-align:right}
.tip{left:90px;right:90px;top:930px;border:1.5px solid #D9C7A0;padding:34px 36px 28px;text-align:right}
.tip b{position:absolute;top:-14px;right:36px;background:#fff;padding:0 14px;font:600 15px MS;letter-spacing:4px;color:#B99A5B}
.tip p{font:600 28px/1.65 TJ,MS;color:#333}
.cta{right:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">VS JAN–SEP 2025</span></div>
<div class="abs h a">النمو: <span>القيمة</span> ولا العدد؟</div>
<div class="abs en">Value grew faster than the number of deals</div>
<div class="abs hd"><span>VALUE</span><span>DEALS</span><span></span></div>
<div class="abs gs">{rows}</div>
<div class="abs tip"><b>READING TIP</b><p class="a">الإجمالي يشمل الرهن والمساطحة والهبات. لما تقارن السوق بين سنتين، قارن <span class="gold">المبيعات بالمبيعات</span>، والقيمة بالقيمة.</p></div>
<div class="abs cta"><span class="pill a" style="font-size:26px;padding:10px 26px">كل سبت نقرأ لك السوق · تابعنا</span></div>
<div class="src">{SRC} · General information, not investment advice</div>''')

# ---------- B1 (19:30 single): compare two projects scorecard A vs B ----------
C=[('سمعة المطور وسجل التسليم','DEVELOPER TRACK RECORD'),('الموقع والخدمات القريبة','LOCATION & AMENITIES'),('موعد التسليم المتوقع','HANDOVER DATE'),('خطة الدفع','PAYMENT PLAN'),('رسوم الخدمة المتوقعة','SERVICE CHARGES')]
cr=''.join(f'<div class="cr"><span class="ck"></span><span class="ck"></span><div class="ct a"><b>{a}</b><i>{e}</i></div><span class="no">0{i+1}</span></div>' for i,(a,e) in enumerate(C))
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 60px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:410px;font:500 28px CG;font-style:italic;color:#888}
.ab{left:60px;top:170px}
.tl{left:90px;right:90px;top:490px}
.th{display:flex;direction:ltr;align-items:center;height:60px;font:600 16px MS;letter-spacing:4px;color:#B99A5B}
.th span{width:110px;text-align:center}
.cr{display:flex;direction:ltr;align-items:center;height:108px;border-top:1px solid #E6DAC0}
.cr:nth-child(odd){background:#FBF8F1}
.ck{width:110px;display:flex;justify-content:center}.ck:after{content:"";width:34px;height:34px;border:2.5px solid #B99A5B;border-radius:50%}
.ct{margin-left:auto;text-align:right}.ct b{display:block;font:700 31px TJ,MS}.ct i{font:500 13px MS;letter-spacing:3px;color:#999;font-style:normal}
.no{width:90px;text-align:center;font:300 40px MS;color:#C9AE77}
.ft{left:90px;right:90px;top:1110px;display:flex;justify-content:space-between;align-items:center}
.ft p{font:600 24px TJ,MS;color:#666;text-align:right;width:470px}.ft .pill{white-space:nowrap}
''',f'''<div class="abs k"><span class="kick">SAVE THIS · COMPARE</span></div>
<div class="abs h a">محتار بين<br><span>مشروعين؟</span></div>
<div class="abs en">5 points to compare, side by side</div>
<div class="abs ab">{_svg(440,300,midrise(60,280,120,190,3)+tower(250,280,90,240,1)+'<circle cx="120" cy="40" r="28" fill="#fff"/><circle cx="295" cy="20" r="28" fill="#B99A5B"/>'+'<path d="M20 280 L420 280"/>')}</div>
<div class="abs" style="left:166px;top:190px;font:600 30px MS;color:#B99A5B">A</div><div class="abs" style="left:344px;top:170px;font:600 30px MS;color:#fff">B</div>
<div class="abs tl"><div class="th"><span>A</span><span>B</span><span style="margin-left:auto;width:auto"></span></div>{cr}</div>
<div class="abs ft"><span class="pill a" style="font-size:24px">احفظ البوست وعبّه وانت تقارن</span><p class="a">والمشروع اللي ياخذ علامات أكثر، اطلب عنه تفاصيل أكثر.</p></div>
<div class="src">General guidance · Illustrative drawing</div>''')

# ================= STORIES =================
# S1 good morning: polaroid with Sheikh Zayed Bridge drawing
page('s1.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.h{left:90px;right:90px;top:335px;text-align:center;font:800 80px/1.3 TJ}.h span{color:#B99A5B}
.pl{left:0;top:560px}
.in{left:190px;top:640px;width:700px;height:640px;overflow:hidden;transform:rotate(-3deg)}
.in svg{position:absolute;left:-190px;top:60px}
.cp{left:0;right:0;top:1330px;text-align:center;font:500 44px CG;font-style:italic;color:#777;transform:rotate(-3deg)}
.t{left:120px;right:120px;top:1560px;text-align:center;font:600 36px/1.5 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · SATURDAY</span></div>
<div class="abs h a">صباح السبت<br><span>من أبوظبي</span></div>
<div class="abs pl">{_svg(1080,1000,polaroid(150,40,780,880,-3,200))}</div>
<div class="abs in">{bridge_scene(1080,620)}</div>
<div class="abs cp">Sheikh Zayed Bridge</div>
<div class="abs t a">بداية أسبوع جديد… وش خطتك العقارية؟</div>''',story=True)

# S2 word of the day: MUSATAHA on a pegged land plot with a ghost building
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.w{left:0;right:0;top:350px;text-align:center;font:300 104px/1 MS;letter-spacing:10px;padding-left:10px}
.ph{left:0;right:0;top:475px;text-align:center;font:500 30px CG;font-style:italic;color:#999}
.ar{left:0;right:0;top:540px;text-align:center;font:800 84px TJ;color:#B99A5B}
.pg{left:80px;top:760px}
.df{left:120px;right:120px;top:1290px;text-align:right;font:600 36px/1.6 TJ,MS}
.ex{left:120px;right:120px;top:1500px;border-right:4px solid #B99A5B;padding:6px 26px 6px 0;text-align:right;font:500 28px/1.6 TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs w">MUSATAHA</div>
<div class="abs ph">/ moo·sa·ta·ha /  · right to build</div>
<div class="abs ar a">مساطحة</div>
<div class="abs pg">{_svg(920,520,plot_pegs(40,120,840,340))}</div>
<div class="abs df a">حق إنك تبني على أرض مملوكة لغيرك وتنتفع بالمبنى لمدة محددة في العقد، وبعدها ترجع الأرض لمالكها حسب الاتفاق.</div>
<div class="abs ex a">في أبوظبي: تصرفات المساطحة والإيجار الطويل وصلت {N("5.57")} مليار درهم من يناير لسبتمبر {N("2026")}.<br><span style="font:400 18px MS;color:#aaa">Source: ADREC via Abu Dhabi Media Office, 7 Nov 2026</span></div>''',story=True)

# S3 teaser post 1 (12:30): jar + giant number
page('s3.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.h{left:90px;right:90px;top:340px;text-align:center;font:800 78px/1.3 TJ}.h span{color:#B99A5B}
.jr{left:310px;top:620px}
.big{left:0;right:0;top:1360px;text-align:center;font:300 170px/1 MS;letter-spacing:-3px}
.bl2{left:0;right:0;top:1545px;text-align:center;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
.c{left:0;right:0;top:1620px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · 12:30</span></div>
<div class="abs h a">{N("171")} مليار درهم<br><span>كم منها بيع فعلي؟</span></div>
<div class="abs jr">{_svg(460,720,jar(20,700,420,640,JL))}</div>
<div class="abs big">171.26</div><div class="abs bl2">AED BILLION · JAN–SEP 2026</div>
<div class="abs c"><span class="pill a" style="font-size:32px;padding:12px 34px">الجواب في البوست الجديد</span></div>''',story=True)

# S4 did you know: non-resident FDI 17.22 vs 8.2 as coin stacks
cs=coins(330,1180,22,120)+coins(760,1180,10,120)
page('s4.html',SC+'''
.k{right:90px;top:300px}
.hh{right:90px;top:345px;font:800 64px TJ,MS}
.t{right:90px;left:90px;top:460px;text-align:right;font:700 42px/1.5 TJ,MS}.t span{color:#B99A5B}
.cs{left:0;top:0}
.v{position:absolute;width:300px;text-align:center}
.v b{display:block;font:300 96px/1 MS}.v i{display:block;font:500 15px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:10px}
.v p{font:700 30px TJ,MS;margin-top:8px}
.x{left:0;right:0;top:1420px;text-align:center;font:300 40px MS;color:#C9AE77}
.n2{left:120px;right:120px;top:1500px;text-align:center;font:600 34px/1.5 TJ,MS;color:#444}
.s{left:0;right:0;top:1660px;text-align:center;font:400 18px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs hh a">تدري؟</div>
<div class="abs t a">استثمار الأفراد <span>غير المقيمين</span> في عقار أبوظبي خلال أول {N("9")} أشهر من {N("2026")} صار أكثر من <span>ضعف</span> سنة {N("2025")} كاملة</div>
<div class="abs cs">{_svg(1080,1300,cs)}</div>
<div class="v" style="left:180px;top:620px"><b>17.22</b><i>AED BN · 9M 2026</i></div>
<div class="v" style="left:610px;top:810px"><b>8.2</b><i>AED BN · FULL 2025</i></div>
<div class="abs n2 a">ومستثمرين من {N("121")} جنسية</div>
<div class="abs s">Source: ADREC via Abu Dhabi Media Office · Gulf News, 7 Nov 2026</div>''',story=True)

# S5 checklist on four sticky notes
Q=[('الفترة؟','Which months?'),('إجمالي ولا مبيعات؟','Total or sales?'),('قيمة ولا عدد؟','Value or count?'),('المصدر رسمي؟','Official source?')]
pos=[(110,640,-4),(570,620,3),(120,1060,2),(560,1080,-3)]
st=''.join(sticky(x,y,400,360,r) for x,y,r in pos)
tx=''.join(f'<div class="nt" style="left:{x}px;top:{y+80}px;transform:rotate({r}deg)"><b>0{i+1}</b><p class="a">{a}</p><i>{e}</i></div>' for i,((x,y,r),(a,e)) in enumerate(zip(pos,Q)))
page('s5.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:345px;text-align:center;font:800 64px/1.35 TJ}.h span{color:#B99A5B}
.nt{position:absolute;width:400px;text-align:center}
.nt b{display:block;font:300 54px/1 MS;color:#B99A5B}
.nt p{font:800 38px/1.3 TJ,MS;margin-top:22px}.nt i{display:block;font:500 26px CG;font-style:italic;color:#888;margin-top:8px}
.ft{left:0;right:0;top:1530px;text-align:center;font:600 32px TJ;color:#666}
''',f'''<div class="abs k"><span class="kick">CHECKLIST</span></div>
<div class="abs h a">قبل ما تصدّق أي<br><span>رقم عن السوق</span></div>
<div class="abs">{_svg(1080,1500,st)}</div>
{tx}
<div class="abs ft a">اسأل نفسك هالـ{N("4")} أسئلة</div>''',story=True)

# S6 teaser post 2 (19:30): A or B
page('s6.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 84px/1.3 TJ}.h span{color:#B99A5B}
.dr{left:0;top:640px}
.o{left:0;right:0;top:960px;text-align:center}
.o span{display:inline-block;width:130px;height:130px;line-height:130px;border-radius:50%;background:#B99A5B;color:#fff;font:700 40px TJ}
.la{position:absolute;font:300 140px/1 MS;color:#B99A5B}
.c{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · 19:30</span></div>
<div class="abs h a">محتار بين<br><span>مشروعين؟</span></div>
<div class="abs dr">{_svg(1080,800,midrise(110,760,260,520,4)+tower(740,760,200,620,1)+'<path d="M60 760 L1020 760"/>'+water(790,1080,2))}</div>
<div class="la" style="left:200px;top:720px">A</div><div class="la" style="left:800px;top:640px">B</div>
<div class="abs o"><span class="a">ولا</span></div>
<div class="abs c"><span class="pill a" style="font-size:32px;padding:12px 34px">{N("5")} نقاط تقارن فيها، الحين</span></div>''',story=True)
