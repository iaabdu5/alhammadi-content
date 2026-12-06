from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
GEN='General guidance only · not financial or legal advice · Livana Real Estate'

# ---------- P1: blueprint cover: building elevation left with dimension lines, headline right ----------
art1=_svg(470,900,building_elev(70,800,330,5,118)+dim_line(30,800,30,140)+dim_line(70,860,400,860))
page('p1.html','''
.bd{left:70px;top:250px}
.k{right:90px;top:300px}
.h{right:90px;top:345px;width:520px;text-align:right;font:800 62px/1.35 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:640px;font:500 30px CG;font-style:italic;color:#888}
.l1{right:90px;top:715px;width:500px}
.n{right:90px;top:760px;font:300 190px/1 MS;color:#111}
.nl{right:90px;top:960px;font:500 20px MS;letter-spacing:7px;color:#B99A5B}
.nt{right:90px;top:1010px;width:500px;text-align:right;font:500 30px/1.5 TJ,MS;color:#555}
.sw{right:90px;top:1150px;font:500 18px MS;letter-spacing:5px;color:#B99A5B}
.dl{left:118px;top:1112px;font:500 14px MS;letter-spacing:4px;color:#B99A5B}
''',f'''<div class="abs bd">{art1}</div>
<div class="abs k"><span class="kick">INCOME PROPERTY GUIDE</span></div>
<div class="abs h a">تفكر تشتري<br>بناية كاملة؟<br><span>افحص هذي أول</span></div>
<div class="abs en">Buying a whole building? Check these first</div>
<div class="abs hl l1"></div>
<div class="abs n">05</div>
<div class="abs nl">CHECKS · BEFORE YOU SIGN</div>
<div class="abs nt a">من السند إلى العائد الصافي</div>
<div class="abs sw">SWIPE ←</div>
<div class="src">{GEN}</div>''')

# ---------- P2: the building as a checklist: 5 floor bands inside a building outline ----------
CH=[('سند الملكية والمخططات','تأكد من المالك، ومن إن البناية مطابقة للمخطط المعتمد وما عليها رهن','Title deed & approved plans'),
    ('كشف الإيجارات','اطلب قائمة المستأجرين، وتأكد إن العقود مسجلة في توثيق ومتى تنتهي','Rent roll & registered leases'),
    ('الفحص الفني','فحص مستقل للهيكل، التكييف، الكهرباء، المصاعد والتسربات','Independent technical inspection'),
    ('المصاريف السنوية','صيانة، تأمين، حارس وخدمات المبنى، كلها تنقص من دخلك','Annual running costs'),
    ('التقييم والتمويل','خذ تقييم معتمد قبل الدفع، وتمويل البنايات يختلف عن تمويل الشقق','Valuation & financing')]
rows=''
for i,(t,s,e) in enumerate(CH):
    rows+=f'''<div class="fl"><div class="nm">{N('0'+str(i+1))}<small>FLOOR · {e.upper() if False else ['DEED','LEASES','INSPECT','COSTS','VALUE'][i]}</small></div>
<div class="tx a"><b>{t}</b><p>{s}</p><i>{e}</i></div></div>'''
roof=_svg(900,70,'<path d="M22 66 L878 66"/>'+''.join(f'<rect x="{x}" y="18" width="56" height="42" rx="8"/>' for x in (60,140))+'<path d="M770 66 L770 14 L830 14 L830 66"/>')
page('p2.html','''
.k{right:90px;top:190px}
.h{right:90px;top:228px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.rf{left:90px;top:318px}
.bx{left:110px;right:110px;top:384px;border:2px solid #B99A5B;border-top:none}
.fl{display:flex;justify-content:space-between;align-items:center;height:156px;padding:0 30px;border-top:1.5px solid #E6DAC0}
.fl:first-child{border-top:2px solid #B99A5B}
.fl:nth-child(even){background:#FCFAF5}
.nm{font:300 64px/1 MS;width:200px}.nm small{display:block;font:600 12px MS;letter-spacing:4px;color:#B99A5B;margin-top:8px}
.tx{width:600px;text-align:right}
.tx b{font:800 32px TJ,MS}
.tx p{font:500 21px/1.45 TJ,MS;color:#555;margin-top:4px}
.tx i{display:block;direction:ltr;text-align:right;font:500 19px CG;font-style:italic;color:#999}
.gr{left:90px;right:90px;top:1176px;height:2px;background:#B99A5B}
''',f'''<div class="abs k"><span class="kick">5 FLOORS · 5 CHECKS</span></div>
<div class="abs h a">افحص البناية <span>طابق طابق</span></div>
<div class="abs rf">{roof}</div>
<div class="abs bx">{rows}</div>
<div class="abs gr"></div>
<div class="src">{GEN}</div>''')

# ---------- P3: gross vs net yield as two big fractions + tip bar + CTA ----------
def frac(top,word,en,num,den,res,filled):
    return f'''<div class="abs wd" style="top:{top}px">{word}<small>{en}</small></div>
<div class="abs fr a" style="top:{top-20}px"><div class="nu">{num}</div><div class="ln"></div><div class="de">{den}</div></div>
<div class="abs rs a{' on' if filled else ''}" style="top:{top+170}px">= {res}</div>'''
page('p3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 60px/1.3 TJ,MS}.h span{color:#B99A5B}
.wd{left:90px;font:300 78px/1 MS;letter-spacing:2px}.wd small{display:block;font:600 15px MS;letter-spacing:5px;color:#B99A5B;margin-top:10px}
.fr{right:90px;width:500px;text-align:center}
.nu,.de{font:700 34px/1.5 TJ,MS}
.de{color:#555}
.ln{height:3px;background:#111;margin:10px 0}
.rs{right:90px;width:500px;text-align:center;font:800 34px TJ,MS;color:#B99A5B;border:2px solid #B99A5B;padding:10px 0;border-radius:40px}
.rs.on{background:#B99A5B;color:#fff}
.mid{left:90px;right:90px;top:700px}
.tip{left:90px;right:90px;top:1050px;border-right:6px solid #B99A5B;background:#FBF7EE;padding:22px 30px;text-align:right;font:700 30px/1.5 TJ,MS}
.tip i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#888;font-weight:500}
.cta{right:90px;top:1200px}
''',f'''<div class="abs k"><span class="kick">GROSS vs NET YIELD</span></div>
<div class="abs h a">العائد الحقيقي <span>هو الصافي</span></div>
{frac(400,'GROSS','العائد الإجمالي','الإيجار السنوي','سعر البناية','العائد الإجمالي',False)}
<div class="abs hl mid"></div>
{frac(760,'NET','العائد الصافي','الإيجار السنوي − المصاريف','سعر البناية','العائد الصافي',True)}
<div class="abs tip a">قارن العروض على العائد الصافي، مو الإجمالي<i>Compare deals on net yield, not gross</i></div>
<div class="abs cta a"><span class="pill" style="font-size:28px;padding:10px 30px">راسلنا ونحسبها معك</span></div>
<div class="src">{GEN}</div>''')

# ---------- B1 (backup): vacancy questions, three rows with key-tag numbers + small building ----------
Q=[('كم وحدة فاضية الحين؟','وكم صار لها فاضية','Current vacancies'),('متى تنتهي العقود؟','لو أغلبها تنتهي بنفس الشهر، انتبه','Lease expiry dates'),('في إيجارات متأخرة؟','اطلب كشف التحصيل لآخر سنة','Rent arrears')]
qr=''.join(f'''<div class="abs qn" style="top:{430+i*230}px">{N(str(i+1))}</div><div class="abs qt a" style="top:{430+i*230}px"><b>{t}</b><p>{s}</p><i>{e}</i></div>''' for i,(t,s,e) in enumerate(Q))
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 60px TJ,MS}.h span{color:#B99A5B}
.qn{left:300px;width:110px;height:110px;border:2px solid #B99A5B;border-radius:50%;text-align:center;font:300 58px/106px MS}
.qt{right:90px;width:540px;text-align:right}.qt b{font:800 38px TJ,MS}.qt p{font:500 26px/1.5 TJ,MS;color:#555}.qt i{display:block;direction:ltr;text-align:right;font:500 21px CG;font-style:italic;color:#999}
.bd{left:60px;top:420px}
''',f'''<div class="abs k"><span class="kick">3 QUESTIONS · VACANCY</span></div>
<div class="abs h a">قبل تشتري بناية، <span>اسأل</span></div>
<div class="abs bd">{_svg(240,700,building_elev(20,690,190,5,100,True))}</div>{qr}
<div class="src">{GEN}</div>''')

# ---------- S1: good morning Al Ain inside a DIAMOND frame ----------
dia=_svg(1080,1920,'<polygon points="540,520 1000,980 540,1440 80,980" stroke="#D9C7A0" stroke-width="1.5"/><polygon points="540,550 970,980 540,1410 110,980"/>')
page('s1.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.dg{left:0;top:0}
.t{left:0;right:0;top:1500px;text-align:center;font:600 40px/1.5 TJ,MS}
.en{left:0;right:0;top:1570px;text-align:center;font:500 30px CG;font-style:italic;color:#888}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · SUNDAY</span></div>
<div class="abs h a">صباح الخير<br><span>من العين</span></div>
<div class="abs dg">{dia}</div>
<div class="abs" style="left:110px;top:550px;width:860px;height:860px;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);overflow:hidden;display:flex;align-items:center;justify-content:center"><div style="transform:scale(0.92);margin-top:80px">{alain_oasis_scene(1080,560)}</div></div>
<div class="abs t a">بداية أسبوع جديد، يومكم سعيد</div>
<div class="abs en">A fresh week begins, from the Garden City</div>''',story=True)

# ---------- S2: word of the day RENT ROLL on a paper scroll ----------
page('s2.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 74px TJ,MS}.h span{color:#B99A5B}
.sc{left:120px;top:560px}
.w{left:0;right:0;top:700px;text-align:center;font:800 76px TJ,MS}
.we{left:0;right:0;top:820px;text-align:center;font:300 56px MS;letter-spacing:8px;color:#B99A5B}
.ph{left:0;right:0;top:900px;text-align:center;font:500 26px CG;font-style:italic;color:#999}
.m{left:220px;right:220px;top:980px;text-align:center;font:500 34px/1.6 TJ,MS}
.ex{left:120px;right:120px;top:1420px;border:1.5px dashed #D9C7A0;padding:26px 34px;text-align:right;font:500 30px/1.6 TJ,MS;color:#555}
.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs h a">كلمة <span>اليوم</span></div>
<div class="abs sc">{_svg(840,800,scroll(10,10,820,760))}</div>
<div class="abs w a">كشف الإيجارات</div>
<div class="abs we">RENT ROLL</div>
<div class="abs ph">/ rent · rohl /</div>
<div class="abs m a">قائمة بكل وحدات البناية:<br>المستأجر، قيمة الإيجار،<br>وتاريخ انتهاء كل عقد</div>
<div class="abs ex a"><b>مثال:</b> قبل تشتري بناية، اطلب كشف الإيجارات وطابقه مع العقود المسجلة.</div>''',story=True)

# ---------- S4: did you know: Al Ain UNESCO 2011 ----------
sites=[('جبل حفيت','Hafit'),('هيلي','Hili'),('بدع بنت سعود','Bidaa Bint Saud'),('الواحات','The Oases')]
sl=''.join(f'<div class="r"><span class="d"></span><b class="a">{a}</b><i>{e}</i></div>' for a,e in sites)
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 70px/1.3 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:600px;text-align:center;font:300 250px/1 MS;letter-spacing:4px}
.nl{left:0;right:0;top:860px;text-align:center;font:500 20px MS;letter-spacing:8px;color:#B99A5B}
.t{right:120px;left:120px;top:930px;text-align:center;font:700 38px/1.55 TJ,MS}
.ls{left:180px;right:180px;top:1070px}
.r{display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid #E6DAC0;padding:16px 4px;flex-direction:row-reverse}
.r b{font:700 32px TJ,MS}.r i{font:500 24px CG;font-style:italic;color:#999}
.d{display:none}
.sc{left:0;top:1360px}
.src2{left:0;right:0;top:1770px;text-align:center;font:400 16px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">هل تعرف؟</div>
<div class="abs n">2011</div>
<div class="abs nl">UNESCO WORLD HERITAGE</div>
<div class="abs t a">مواقع العين الثقافية أول موقع إماراتي<br>في قائمة التراث العالمي لليونسكو</div>
<div class="abs ls">{sl}</div>
<div class="abs sc">{_svg(1080,400,building_elev(-999,0,0,0) if False else '', None)}</div>
<div class="abs sc" style="top:1390px;opacity:.9">{alain_oasis_scene(1080,400)}</div>
<div class="abs src2">Source: UNESCO World Heritage List · Cultural Sites of Al Ain</div>''',story=True)

# ---------- S5: building viewing checklist as an ELEVATOR PANEL ----------
EL=[('R','السطح وخزانات المياه','Roof & water tanks'),('C','الممرات وأنظمة السلامة','Corridors & fire safety'),('L','المصاعد وسجل صيانتها','Lifts & service log'),('M','غرف الكهرباء والتكييف','Electrical & AC rooms'),('B','المواقف والتسربات','Parking & leaks'),('G','المدخل والمحلات','Entrance & shops')]
er=''.join(f'<div class="er"><div class="bt{" on" if i==0 else ""}">{k}</div><div class="et a"><b>{t}</b><i>{e}</i></div></div>' for i,(k,t,e) in enumerate(EL))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 72px/1.3 TJ,MS}.h span{color:#B99A5B}
.pn{left:140px;right:140px;top:600px;border:2px solid #B99A5B;border-radius:28px;padding:40px 50px;outline:1.5px solid #E6DAC0;outline-offset:10px}
.scr{margin:0 auto 26px;width:200px;border:1.5px solid #D9C7A0;border-radius:8px;text-align:center;font:300 34px/60px MS;letter-spacing:6px;color:#B99A5B}
.er{display:flex;align-items:center;justify-content:space-between;padding:16px 0;border-top:1px solid #F0E8D8}
.bt{width:86px;height:86px;border-radius:50%;border:2px solid #B99A5B;text-align:center;font:300 40px/82px MS;flex:none}
.bt.on{background:#B99A5B;color:#fff}
.et{text-align:right}.et b{font:700 32px TJ,MS}.et i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#999}
.nt{left:0;right:0;top:1640px;text-align:center;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">VIEWING CHECKLIST</span></div>
<div class="abs h a">معاينة بناية؟<br><span>من السطح للأرضي</span></div>
<div class="abs pn"><div class="scr">R → G</div>{er}</div>
<div class="abs nt">BUILDING VIEWING · 6 STOPS</div>''',story=True)

# ---------- S6: teaser, big building elevation + giant 05 ----------
page('s6.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.bd{left:80px;top:560px}
.n{right:90px;top:760px;font:300 260px/1 MS}
.nl{right:96px;top:1030px;font:500 20px MS;letter-spacing:7px;color:#B99A5B}
.t{right:90px;top:1110px;width:480px;text-align:right;font:700 42px/1.5 TJ,MS}
.cta{right:90px;top:1330px}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">تشتري بناية؟<br><span>لا تستعجل</span></div>
<div class="abs bd">{_svg(460,1100,building_elev(40,1060,360,7,130)+dim_line(20,1060,20,120))}</div>
<div class="abs n">05</div>
<div class="abs nl">CHECKS</div>
<div class="abs t a">خمس فحوصات قبل<br>ما توقّع، بالمنشور</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">المنشور نزل الحين</span></div>''',story=True)
