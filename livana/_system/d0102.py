from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SA='Source: Savills Middle East, Abu Dhabi residential Q3 2026 (14 Oct 2026) · Khaleej Times, 28 Dec 2026 · Gulf News'
HD='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}'
ST='.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 76px/1.25 TJ,MS}.h span{color:#B99A5B}.sv{left:0;top:0}'

# ---------- POST A (12:30): Abu Dhabi market 2027 outlook ----------
# a1: headline right + big thin "2027" left, telescope-on-terrace looking at skyline across the bottom
page('a1.html','''
.k{right:90px;top:215px}
.h{right:90px;top:255px;text-align:right;font:800 74px/1.22 TJ,MS}.h span{color:#B99A5B}
.yr{left:84px;top:238px;font:300 150px/1 MS;letter-spacing:-5px;color:#111}
.yr i{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin:10px 0 0 8px}
.sv{left:0;top:600px}
.s{right:90px;top:500px;text-align:right;font:500 27px TJ,MS;color:#555}
.s i{display:block;font:500 23px CG;font-style:italic;color:#999;margin-top:4px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">MARKET OUTLOOK</span></div>
<div class="abs h a">سوق أبوظبي<br><span>نمو أهدأ،<br>وخيارات أكثر</span></div>
<div class="abs yr" dir="ltr">2027<i>WHAT TO EXPECT</i></div>
<div class="abs s a" style="top:560px">قراءة سافيلز + أرقام الربع الثالث {N("2026")}، اسحب ←<i>Savills' read on the year ahead</i></div>
<div class="abs sv">{_svg(1080,640,outlook_scene(1080,640),'0 -20 1080 640')}</div>
<div class="src">{SA}</div>''')

# a2: price per square metre, two rows each with an isometric 1 m² tile at the left
def prow(y,ar,en,v,pc):
    return f'''<div class="abs pr" style="top:{y}px"><div class="abs pt a"><b>{ar}</b><i>{en}</i></div>
<div class="abs pv" dir="ltr">{v}<small>AED / m²</small></div>
<div class="abs pc a"><span dir="ltr">+{pc}%</span> سنوياً</div></div>'''
page('a2.html',HD+'''
.pr{left:90px;right:90px;height:330px}
.pt{right:0;top:0;text-align:right}.pt b{display:block;font:800 40px TJ,MS}.pt i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.pv{right:0;top:96px;font:300 118px/1 MS;letter-spacing:-3px}
.pv small{font:500 16px MS;letter-spacing:3px;color:#B99A5B;margin-left:14px;vertical-align:middle}
.pc{right:0;top:236px;background:#B99A5B;color:#fff;font:700 28px TJ,MS;padding:6px 20px;border-radius:4px}
.pc span{font:500 28px MS}
.sep{left:90px;right:90px;top:800px}
.nt{right:90px;top:1170px;width:900px;text-align:right;font:500 22px/1.5 TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">PRICE PER SQUARE METRE · Q3 2026</span></div>
<div class="abs h a">سعر المتر المربع<br><span>وين وصل؟</span></div>
<div class="abs sv" style="left:0;top:0">{_svg(1080,1350,sqm_tile(255,610,230,'1 m','1 m')+sqm_tile(255,990,230,'1 m','1 m'))}</div>
{prow(450,'الشقق','APARTMENTS','22,700',9)}
<div class="abs hl sep"></div>
{prow(840,'الفلل والتاون هاوس','VILLAS & TOWNHOUSES','18,200',8)}
<div class="abs nt a">متوسط سعر المتر المربع في أبوظبي حسب سافيلز، والتغيّر مقارنة بنفس الربع من {N("2025")}</div>
<div class="src">{SA}</div>''')

# a3: donut 81% off-plan left + three stacked facts right
def fact(y,v,ar,en):
    return f'<div class="abs f a" style="top:{y}px"><em dir="ltr">{v}</em><b>{ar}</b><i>{en}</i></div>'
page('a3.html',HD+'''
.dn{left:85px;top:600px;width:470px;text-align:center}
.dn em{display:block;font:300 104px/1 MS;font-style:normal;letter-spacing:-3px}
.dn i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:10px}
.dl{left:85px;top:1040px;width:470px;text-align:center;font:500 26px/1.45 TJ,MS;color:#444}
.f{right:90px;width:400px;text-align:right;border-right:3px solid #B99A5B;padding-right:24px}
.f em{display:block;font:300 74px/1 MS;font-style:normal;letter-spacing:-2px}
.f b{display:block;font:800 27px/1.35 TJ,MS;margin-top:10px}
.f i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:8px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">THE MARKET IN Q3 2026</span></div>
<div class="abs h a">شكل السوق<br><span>في الربع الثالث</span></div>
<div class="abs sv" style="left:0;top:0">{_svg(1080,1350,donut_split(320,700,190,81,50))}</div>
<div class="abs dn" style="top:645px"><em dir="ltr">81%</em><i>OFF-PLAN</i></div>
<div class="abs dl a">من صفقات البيع السكنية<br>كانت على الخارطة</div>
{fact(450,'582','صفقة فوق '+N('10')+' مليون درهم','+104% YEAR ON YEAR')}
{fact(700,'50,500','عقد إيجار في الربع الثالث','+29% VS Q2 2026')}
{fact(950,'68%','من نشاط الإيجار تجديدات','RENEWALS SHARE OF RENTALS')}
<div class="src">{SA}</div>''')

# a4: quote card on top + 3 "what it means" rows + pill
tips=[('قارن سعر المتر','مع بيوت مشابهة قريبة قبل ما تفاوض','COMPARE PRICE PER M² NEARBY'),
      ('تسليمات جديدة','جزيرة الجبيل، سعديات لاقونز والريم بتزيد عروض إعادة البيع','MORE RESALE SUPPLY AS HANDOVERS LAND'),
      ('الإيجار يرتفع بهدوء','والتجديد السكني من {0} يناير يمشي على مؤشر الإيجارات'.format(N('1')),'RENTS: MODERATE RISE, INDEX RULES')]
rows=''.join(f'''<div class="abs tr a" style="top:{730+i*140}px"><div class="abs tn" dir="ltr">0{i+1}</div><b>{t}</b><p>{d}</p><i>{e}</i></div>''' for i,(t,d,e) in enumerate(tips))
page('a4.html',HD+'''
.qc{left:90px;right:90px;top:430px;height:250px;border:1.5px solid #E6DAC0;background:#FDFBF6}
.qm{left:40px;top:-30px;font:300 150px/1 MS;color:#B99A5B;background:#fff;padding:0 14px;height:90px;overflow:hidden}
.qt{right:44px;left:150px;top:44px;text-align:right;font:700 33px/1.5 TJ,MS}
.qa{right:44px;top:178px;font:500 14px MS;letter-spacing:2.5px;color:#B99A5B}
.tr{right:90px;left:90px;height:120px;text-align:right;padding-right:110px;border-top:1px solid #EEE3CC;padding-top:16px}
.tn{right:0;top:12px;font:300 56px MS;color:#B99A5B}
.tr b{display:block;font:800 31px TJ,MS}.tr p{font:500 23px/1.4 TJ,MS;color:#555;margin-top:4px}
.tr i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:4px;direction:ltr;text-align:right}
.cta{right:90px;top:1170px}
''',f'''<div class="abs k"><span class="kick">WHAT IT MEANS FOR YOU</span></div>
<div class="abs h a">شو يعني لك<br><span>هالكلام؟</span></div>
<div class="abs qc"><div class="abs qm" dir="ltr">“</div><div class="abs qt a">أتوقع أن يهدأ نمو الأسعار في {N("2027")} ويتفاوت أكثر حسب الموقع</div><div class="abs qa" dir="ltr">JON TAGG · SAVILLS MIDDLE EAST</div></div>
{rows}
<div class="abs cta a"><span class="pill">تبي تقارن عقارين؟ راسلنا</span></div>
<div class="src">Khaleej Times, 28 Dec 2026 (Savills) · Rental Index: ADREC & ADGM RA · General guidance, not financial advice</div>''')

# ---------- POST B (19:30): price per sq ft — work it out yourself (single) ----------
page('b1.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 64px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.cv{left:90px;top:840px;width:380px;text-align:center;font:300 40px MS;color:#111}
.cv b{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;margin-bottom:10px}
.st{right:90px;width:470px;text-align:right}
.st u{text-decoration:none;display:inline-block;width:46px;height:46px;border-radius:50%;border:1.5px solid #B99A5B;font:400 22px/43px MS;text-align:center;color:#B99A5B;margin-left:14px;vertical-align:middle}
.st b{font:800 31px TJ,MS;vertical-align:middle}
.st p{font:500 23px/1.45 TJ,MS;color:#555;margin:8px 60px 0 0}
.ex{left:90px;right:90px;top:1020px;border-top:1.5px solid #B99A5B;border-bottom:1px solid #E6DAC0;padding:22px 0;text-align:center}
.ex i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-bottom:8px}
.ex span{font:300 42px MS;letter-spacing:-1px}.ex span b{font-weight:500;color:#B99A5B}
.nt{right:90px;top:1200px;text-align:right;font:500 22px TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">PRICE PER SQ FT · HOW TO</span></div>
<div class="abs h a">سعر القدم المربع<br><span>احسبه بنفسك</span></div>
<div class="abs sv">{_svg(1080,1350,sqm_tile(280,600,250,'1 m','1 m'))}</div>
<div class="abs cv"><b>CONVERSION</b><span dir="ltr">1 m² = 10.764 sq ft</span></div>
<div class="abs st a" style="top:450px"><u>1</u><b>السعر ÷ المساحة</b><p>بنفس الوحدة: القدم أو المتر</p></div>
<div class="abs st a" style="top:610px"><u>2</u><b>قارن نفس النوع</b><p>شقة مع شقة، جاهز مع جاهز، بنفس المنطقة</p></div>
<div class="abs st a" style="top:790px"><u>3</u><b>انتبه للمساحة</b><p>اسأل: المساحة تشمل البلكونة ولا لا؟</p></div>
<div class="abs ex"><i>EXAMPLE · ILLUSTRATIVE NUMBERS</i><span dir="ltr">1,500,000 ÷ 1,000 sq ft = <b>1,500</b> AED / sq ft</span></div>
<div class="abs nt a">إرشادات عامة · احفظ البوست وجربها على أي إعلان 🤍</div>''')

# ---------- STORIES ----------
# s1 good morning: dallah + finjans on a majlis tray table inside a big thin circle, sun behind
page('s1.html',SC+ST+'''
.d{left:0;right:0;top:1560px;text-align:center;font:500 38px TJ,MS;color:#444}
.e{left:0;right:0;top:1630px;text-align:center;font:500 26px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · SATURDAY</span></div>
<div class="abs h a">صباح الخير<br><span>أول سبت في {N("2027")}</span></div>
<div class="abs sv">{_svg(1080,1920,DEFS+'<circle cx="540" cy="1100" r="360" stroke="#D9C7A0" stroke-width="1.4"/><circle cx="540" cy="1100" r="376" stroke="#EFE3C8" stroke-width="1"/>'+sun(680,930,170)+dallah(470,1230,1.05)+finjan(660,1230,1)+finjan(770,1230,0.85)+coffee_table(560,1240,560))}</div>
<div class="abs d a">قهوتك جاهزة؟ يومك سعيد ☕</div>
<div class="abs e">Have a calm start to the weekend</div>''',story=True)

# s2 word of the day: RESALE on a hanging sign
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}
.w{left:0;right:0;top:720px;text-align:center;font:300 118px/1 MS;letter-spacing:6px}
.ph{left:0;right:0;top:860px;text-align:center;font:500 28px CG;font-style:italic;color:#999}
.ar{left:0;right:0;top:940px;text-align:center;font:800 62px TJ,MS;color:#B99A5B}
.m{right:130px;left:130px;top:1250px;text-align:center;font:500 34px/1.65 TJ,MS;color:#444}
.x{left:150px;right:150px;top:1480px;border-top:1px solid #E6DAC0;padding-top:24px;text-align:center;font:500 28px/1.6 TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs sv">{_svg(1080,1920,hanging_sign(160,470,760,600,160))}</div>
<div class="abs w">RESALE</div>
<div class="abs ph">/ˈriː.seɪl/ · noun</div>
<div class="abs ar a">إعادة البيع</div>
<div class="abs m a">بيع عقار سبق شراؤه من مالك لمالك جديد، بدل الشراء مباشرة من المطوّر.</div>
<div class="abs x a">مع كل تسليم مشروع جديد، تزيد عادة عروض إعادة البيع في المنطقة</div>''',story=True)

# s3 teaser post A (12:30): telescope scene + "2027"
page('s3.html',SC+ST+'''
.yr{left:0;right:0;top:620px;text-align:center;font:300 190px/1 MS;letter-spacing:-6px}
.cta{left:0;right:0;top:1700px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · MARKET OUTLOOK</span></div>
<div class="abs h a">سوق أبوظبي<br><span>وين رايح؟</span></div>
<div class="abs yr" dir="ltr">2027</div>
<div class="abs sv" style="top:900px">{_svg(1080,700,outlook_scene(1080,700))}</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: 582 deals above AED 10 million — diamond
page('s4.html',SC+ST+'''
.n{left:0;right:0;top:1190px;text-align:center;font:300 190px/1 MS;letter-spacing:-5px}
.t{left:120px;right:120px;top:1410px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
.t b{color:#B99A5B}
.e{left:0;right:0;top:1660px;text-align:center;font:500 24px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">صفقات الفخامة<br><span>تضاعفت</span></div>
<div class="abs sv">{_svg(1080,1920,diamond(540,860,220))}</div>
<div class="abs n" dir="ltr">582</div>
<div class="abs t a">صفقة سكنية فوق {N("10")} مليون درهم<br>في الربع الثالث من {N("2026")}<br><b>{N("+104%")}</b> مقارنة بنفس الفترة من {N("2025")}</div>
<div class="abs e">Savills Middle East · Q3 2026</div>''',story=True)

# s5 checklist on a bookmark ribbon: comparing two homes
it=[('سعر المتر أو القدم','PRICE PER M² / SQ FT'),('رسوم الخدمات السنوية','SERVICE CHARGES'),('موعد التسليم لو على الخارطة','HANDOVER DATE (OFF-PLAN)'),('الطابق والإطلالة','FLOOR & VIEW'),('المدارس والمواصلات القريبة','SCHOOLS & TRANSPORT')]
rows=''.join(f'''<div class="abs ci a" style="top:{720+i*150}px"><span class="bx"></span><b>{a}</b><i>{e}</i></div>''' for i,(a,e) in enumerate(it))
page('s5.html',SC+ST+'''
.ci{right:230px;left:230px;text-align:right;padding-right:70px}
.bx{position:absolute;right:0;top:4px;width:40px;height:40px;border:2px solid #B99A5B;border-radius:6px}
.ci b{display:block;font:800 34px/1.3 TJ,MS}.ci i{display:block;font:500 12px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.ft{left:0;right:0;top:1660px;text-align:center;font:500 26px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · COMPARE TWO HOMES</span></div>
<div class="abs h a">تقارن بين بيتين؟<br><span>شيّك على {N("5")}</span></div>
<div class="abs sv">{_svg(1080,1920,bookmark(190,620,700,920,110))}</div>
{rows}
<div class="abs ft a">إرشادات عامة · احفظها 🤍</div>''',story=True)

# s6 teaser post B (19:30): big 1 m² tile + conversion
page('s6.html',SC+ST+'''
.cv{left:0;right:0;top:1430px;text-align:center;font:300 70px MS;letter-spacing:-1px}
.cv i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:16px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · PRICE PER SQ FT</span></div>
<div class="abs h a">الإعلان يقول السعر<br><span>وأنت احسب القدم</span></div>
<div class="abs sv">{_svg(1080,1920,sqm_tile(540,1000,330,'1 m','1 m'))}</div>
<div class="abs cv" dir="ltr">1 m² = 10.764 sq ft<i>ONE SQUARE METRE IN SQUARE FEET</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
