from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
GEN='General guidance only · definitions vary by developer · Livana Real Estate'

# ---------- P1: floor-plan cover, plan drawing left with m2/ft2 dimension labels, big conversion right ----------
page('p1.html','''
.k{right:90px;top:220px}
.h{right:90px;top:262px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:452px;font:500 30px CG;font-style:italic;color:#888}
.pl{left:60px;top:540px}
.dw{left:150px;top:520px;width:420px;text-align:center;font:500 16px MS;letter-spacing:5px;color:#B99A5B}
.dh{left:40px;top:770px;font:500 16px MS;letter-spacing:5px;color:#B99A5B;transform:rotate(-90deg);transform-origin:left top}
.n1{right:90px;top:610px;font:300 104px/1 MS}
.eq{right:90px;top:740px;font:300 50px MS;color:#B99A5B}
.n2{right:90px;top:810px;font:300 96px/1 MS}
.l1{right:90px;top:960px;width:360px}
.t{right:90px;top:990px;width:380px;text-align:right;font:600 30px/1.55 TJ,MS;color:#555}
.sw{right:90px;top:1170px;font:500 18px MS;letter-spacing:5px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">BUYER GUIDE · SIZE</span></div>
<div class="abs h a">اقرأ المساحة <span>صح</span><br>قبل ما تشتري</div>
<div class="abs en">Read the size right before you buy</div>
<div class="abs pl">{_svg(470,640,DEFS+sun(250,320,230)+apt_plan(80,60,360,560))}</div>
<div class="abs n1">1 m²</div>
<div class="abs eq">=</div>
<div class="abs n2">10.764 ft²</div>
<div class="abs hl l1"></div>
<div class="abs t a">بيعية ولا صافية؟ البلكونة داخلة؟ وكم سعر القدم؟</div>
<div class="abs sw">SWIPE ←</div>
<div class="src">{GEN}</div>''')

# ---------- P2: four floor TILES (2x2) with a dimension tick on each corner ----------
TL=[('01','حوّل الوحدة','المتر المربع = 10.764 قدم مربع. قارن الأرقام بنفس الوحدة دايماً','m² ↔ ft²'),
    ('02','بيعية ولا صافية؟','المساحة المعلنة ممكن تكون بيعية تشمل الجدران، والصافية الداخلية أصغر. اسأل المطوّر','Saleable vs internal'),
    ('03','البلكونة والتراس','تأكد إذا الرقم شامل البلكونة أو التراس، وكم مساحتها لحالها','Balcony included?'),
    ('04','سعر القدم','السعر ÷ المساحة، وقارنه مع نفس النوع وبنفس المنطقة','Price per sq ft')]
tiles=''.join(f'''<div class="ti"><span class="c1"></span><span class="c2"></span><div class="no">{n}</div><b class="a">{t}</b><p class="a">{s}</p><i>{e}</i></div>''' for n,t,s,e in TL)
page('p2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:238px;text-align:right;font:800 60px TJ,MS}.h span{color:#B99A5B}
.gd{left:110px;right:110px;top:380px;display:grid;grid-template-columns:1fr 1fr;gap:28px;direction:rtl}
.ti{position:relative;height:370px;border:1.5px solid #D9C7A0;padding:34px 34px 0;text-align:right}
.ti:nth-child(1),.ti:nth-child(4){background:#FCFAF5}
.c1,.c2{position:absolute;width:26px;height:26px;border-color:#B99A5B;border-style:solid}
.c1{top:-8px;right:-8px;border-width:2.5px 2.5px 0 0}.c2{bottom:-8px;left:-8px;border-width:0 0 2.5px 2.5px}
.no{font:300 58px/1 MS;color:#B99A5B;direction:ltr;text-align:right}
.ti b{display:block;font:800 34px TJ,MS;margin-top:18px}
.ti p{font:500 25px/1.55 TJ,MS;color:#555;margin-top:10px}
.ti i{position:absolute;left:30px;bottom:24px;font:500 21px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">4 THINGS TO CHECK</span></div>
<div class="abs h a">قبل ما تقارن <span>المساحات</span></div>
<div class="abs gd">{tiles}</div>
<div class="src">{GEN}</div>''')

# ---------- P3: worked example as a big DIVISION (price over area), two results, tip, CTA ----------
page('p3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:238px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.dv{left:90px;right:90px;top:360px;display:flex;justify-content:space-between;direction:rtl}
.col{width:430px;border:1.5px solid #D9C7A0;padding:30px 30px 34px;text-align:center;position:relative}
.col.on{border:2px solid #B99A5B;background:#FCFAF5}
.tb{position:absolute;top:-16px;right:30px;background:#fff;padding:0 12px;font:700 22px TJ,MS;color:#B99A5B}
.col.on .tb{background:#B99A5B;color:#fff;padding:2px 14px}
.nu{font:300 58px MS;direction:ltr}
.bar{height:3px;background:#111;margin:12px 30px}
.de{font:300 58px MS;direction:ltr}
.ul{font:500 16px MS;letter-spacing:4px;color:#B99A5B;margin-top:6px}
.rs{margin-top:26px;font:300 76px/1 MS;direction:ltr}
.rl{font:600 24px TJ,MS;color:#555;margin-top:10px}
.nt{right:90px;left:90px;top:900px;text-align:right;font:600 30px/1.6 TJ,MS}
.nt span{color:#B99A5B}
.tip{left:90px;right:90px;top:1030px;border-right:4px solid #B99A5B;background:#FCFAF5;padding:22px 30px;text-align:right;font:500 26px/1.55 TJ,MS;color:#444}
.cta{right:90px;top:1178px}
''',f'''<div class="abs k"><span class="kick">EXAMPLE · NUMBERS FOR ILLUSTRATION</span></div>
<div class="abs h a">نفس الشقة، <span>سعرين للقدم</span></div>
<div class="abs dv">
<div class="col"><div class="tb">المساحة المعلنة</div><div class="nu">1,000,000</div><div class="bar"></div><div class="de">800</div><div class="ul">AED ÷ SQ FT (WITH BALCONY)</div><div class="rs">1,250</div><div class="rl">درهم للقدم</div></div>
<div class="col on"><div class="tb">الداخلية بدون البلكونة</div><div class="nu">1,000,000</div><div class="bar"></div><div class="de">700</div><div class="ul">AED ÷ SQ FT (INTERNAL)</div><div class="rs">1,429</div><div class="rl">درهم للقدم</div></div>
</div>
<div class="abs nt a">بلكونة {N('100')} قدم ترفع سعر القدم الداخلي <span>حوالي {N('14%')}</span></div>
<div class="abs tip a"><b>نصيحة:</b> لما تقارن مشروعين، قارن نفس نوع المساحة. واطلب المخطط مع المساحات بالتفصيل من المطوّر.</div>
<div class="abs cta a"><span class="pill" style="font-size:28px;padding:10px 28px">تبي نحسبها لك؟ راسلنا</span></div>
<div class="src">{GEN}</div>''')

# ---------- B1 (backup): plan left + 3 numbered questions ----------
QS=[('وين الأعمدة والجدران الثابتة؟','تحدد إذا تقدر تغيّر التوزيع لاحقاً'),('اتجاه الشقة وإطلالتها؟','الشمس والإطلالة تأثر على الراحة والسعر'),('المخازن والمطبخ؟','مطبخ مفتوح ولا مغلق، وفيه مخزن ولا لا')]
q=''.join(f'<div class="q"><div class="cn">{N(i+1)}</div><div class="a"><b>{t}</b><p>{s}</p></div></div>' for i,(t,s) in enumerate(QS))
page('b1.html','''
.k{right:90px;top:210px}
.h{right:90px;top:250px;text-align:right;font:800 60px/1.3 TJ,MS}.h span{color:#B99A5B}
.pl{left:70px;top:500px}
.qs{right:90px;top:520px;width:480px}
.q{display:flex;flex-direction:row-reverse;gap:22px;margin-bottom:46px;text-align:right}
.cn{flex:none;width:70px;height:70px;border:2px solid #B99A5B;border-radius:50%;text-align:center;font:300 36px/66px MS}
.q b{font:800 30px TJ,MS}.q p{font:500 23px/1.5 TJ,MS;color:#555;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">FLOOR PLAN · 3 QUESTIONS</span></div>
<div class="abs h a">قبل تحجز، <span>اقرأ المخطط</span></div>
<div class="abs pl">{_svg(420,620,apt_plan(60,60,330,520))}</div>
<div class="abs qs">{q}</div>
<div class="src">{GEN}</div>''')

# ---------- S1: good morning, mangroves drawing in a tilted POLAROID ----------
page('s1.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.po{left:120px;top:660px;width:840px;height:700px;border:1.5px solid #D9C7A0;background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.08);transform:rotate(-3deg);padding:34px 34px 0}
.po .im{height:480px;border:1px solid #EFE6D3;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;background:#FFFDF8}
.po .cp{text-align:center;font:500 34px CG;font-style:italic;color:#888;margin-top:44px}
.tp{left:470px;top:636px;width:150px;height:46px;background:rgba(217,199,160,.55);transform:rotate(4deg)}
.t{left:0;right:0;top:1470px;text-align:center;font:600 42px/1.5 TJ,MS}
.en{left:0;right:0;top:1542px;text-align:center;font:500 30px CG;font-style:italic;color:#888}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · MONDAY</span></div>
<div class="abs h a">صباح الخير<br><span>من أبوظبي</span></div>
<div class="abs po"><div class="im">{mangrove_scene(1000,560).replace('width="1000" height="560"','width="772" height="432"')}</div><div class="cp">Mangroves · Abu Dhabi</div></div>
<div class="abs tp"></div>
<div class="abs t a">أسبوع جديد، بداية هادية وموفقة</div>
<div class="abs en">A calm start to a new week</div>''',story=True)

# ---------- S2: word of the day SALEABLE AREA on a MEASURING TAPE ----------
tk=''.join(f'<path d="M{300+i*18} 150 L{300+i*18} {150+(26 if i%5==0 else 14)}" stroke-width="{1.8 if i%5==0 else 1.2}"/>' for i in range(30))
tape=_svg(900,300,f'<circle cx="170" cy="150" r="130" fill="#fff" stroke-width="2.6"/><circle cx="170" cy="150" r="92" stroke="#D9C7A0" stroke-width="1.5"/><circle cx="170" cy="150" r="22"/><rect x="290" y="120" width="560" height="90" fill="#fff"/>'+tk+'<path d="M850 112 L866 112 L866 218 L850 218"/>')
page('s2.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 74px TJ,MS}.h span{color:#B99A5B}
.tp{left:90px;top:560px}
.w{left:0;right:0;top:940px;text-align:center;font:800 80px TJ,MS}
.we{left:0;right:0;top:1060px;text-align:center;font:300 54px MS;letter-spacing:8px;color:#B99A5B}
.ph{left:0;right:0;top:1140px;text-align:center;font:500 26px CG;font-style:italic;color:#999}
.m{left:180px;right:180px;top:1220px;text-align:center;font:500 34px/1.6 TJ,MS}
.ex{left:120px;right:120px;top:1500px;border:1.5px dashed #D9C7A0;padding:26px 34px;text-align:right;font:500 30px/1.6 TJ,MS;color:#555}
.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs h a">كلمة <span>اليوم</span></div>
<div class="abs tp">{tape}</div>
<div class="abs w a">المساحة البيعية</div>
<div class="abs we">SALEABLE AREA</div>
<div class="abs ph">/ sei · luh · bl · air · ee · uh /</div>
<div class="abs m a">المساحة اللي ينحسب عليها السعر،<br>وغالباً تشمل الجدران والبلكونة<br>حسب تعريف المطوّر</div>
<div class="abs ex a"><b>مثال:</b> اسأل دايماً: الرقم بالعقد بيعي ولا داخلي صافي؟</div>''',story=True)

# ---------- S4: did you know 1 m = 3.28 ft: a square with a 3.28 x 3.28 foot grid ----------
s=600; u=s/3.2808
grid=''.join(f'<path d="M{100+i*u} 40 L{100+i*u} {40+s}" stroke="#D9C7A0" stroke-width="1.4"/><path d="M100 {40+i*u} L{100+s} {40+i*u}" stroke="#D9C7A0" stroke-width="1.4"/>' for i in range(1,4))
sq=_svg(800,760,f'<rect x="100" y="40" width="{s}" height="{s}" stroke-width="3" fill="#FCFAF5"/>'+grid+f'<rect x="100" y="40" width="{u}" height="{u}" fill="#F3E7CC" stroke-width="2"/><path d="M100 {s+80} L{100+s} {s+80} M100 {s+68} L100 {s+92} M{100+s} {s+68} L{100+s} {s+92}" stroke-width="1.5"/>')
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 72px TJ,MS}.h span{color:#B99A5B}
.sq{left:140px;top:500px}
.fl{left:240px;top:540px;font:500 20px MS;color:#B99A5B}
.ml{left:0;right:0;top:1180px;text-align:center;font:500 20px MS;letter-spacing:6px;color:#B99A5B}
.n{left:0;right:0;top:1260px;text-align:center;font:300 130px/1 MS}
.t{left:120px;right:120px;top:1430px;text-align:center;font:700 38px/1.55 TJ,MS}
.src2{left:0;right:0;top:1700px;text-align:center;font:400 16px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">هل <span>تعرف؟</span></div>
<div class="abs sq">{sq}</div>
<div class="abs fl">1 ft²</div>
<div class="abs ml">1 METRE = 3.28 FEET</div>
<div class="abs n">1 m² ≈ 10.76 ft²</div>
<div class="abs t a">المتر المربع فيه تقريباً {N('10.76')} قدم مربع<br>لا تقارن رقم بالمتر مع رقم بالقدم</div>
<div class="abs src2">1 ft = 0.3048 m (international definition)</div>''',story=True)

# ---------- S5: floor-plan checklist on a BLUEPRINT SHEET with an architect title block ----------
CK=[('اتجاه الشقة والإطلالة','Orientation & view'),('مكان الأعمدة','Column positions'),('عمق البلكونة','Balcony depth'),('المطبخ: مفتوح أو مغلق','Kitchen layout'),('المخازن والخزائن','Storage')]
ck=''.join(f'<div class="c"><span class="bx">{"✓" if i<1 else ""}</span><div class="a"><b>{t}</b><i>{e}</i></div></div>' for i,(t,e) in enumerate(CK))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 72px/1.3 TJ,MS}.h span{color:#B99A5B}
.sh{left:110px;right:110px;top:600px;height:1080px;border:2px solid #B99A5B;outline:1px solid #D9C7A0;outline-offset:12px;padding:40px 50px;background-image:linear-gradient(#F6F0E2 1px,transparent 1px),linear-gradient(90deg,#F6F0E2 1px,transparent 1px);background-size:40px 40px}
.c{display:flex;flex-direction:row-reverse;align-items:center;gap:26px;background:#fff;border:1px solid #EFE6D3;padding:18px 26px;margin-bottom:22px;text-align:right}
.bx{flex:none;width:52px;height:52px;border:2px solid #B99A5B;text-align:center;font:700 34px/48px MS;color:#fff}
.c:first-child .bx{background:#B99A5B}
.c b{font:700 32px TJ,MS}.c i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#999}
.tb{position:absolute;left:50px;bottom:40px;width:380px;border:1.5px solid #B99A5B;background:#fff;font:500 14px MS;letter-spacing:3px;color:#B99A5B}
.tb div{padding:10px 14px;border-top:1px solid #D9C7A0}.tb div:first-child{border:none;color:#111;font-weight:600}
''',f'''<div class="abs k"><span class="kick">FLOOR PLAN CHECKLIST</span></div>
<div class="abs h a">شفت المخطط؟<br><span>دقّق في هذي</span></div>
<div class="abs sh">{ck}<div class="tb"><div>LIVANA · PLAN REVIEW</div><div>SHEET 01 / 01</div><div>1 BEDROOM · SCALE N.T.S.</div></div></div>''',story=True)

# ---------- S6: teaser, big apartment plan with a question ----------
page('s6.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.pl{left:160px;top:640px}
.q{left:0;right:0;top:1440px;text-align:center;font:700 44px/1.5 TJ,MS}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">الرقم المعلن<br><span>شامل البلكونة؟</span></div>
<div class="abs pl">{_svg(760,760,DEFS+sun(380,380,330)+apt_plan(110,90,560,620))}</div>
<div class="abs q a">سعرين للقدم لنفس الشقة، بالمنشور</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">المنشور نزل الحين</span></div>''',story=True)
