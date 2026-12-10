from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: The National · Forbes Middle East, 8 Dec 2026 · Illustrative drawing'

# ---------- A1: cover. giant thin $400M + 10-segment fill bar (4 of 10 filled) + fund_scene band ----------
segs=''.join(f'<i class="{"on" if k<4 else ""}"></i>' for k in range(10))
page('a1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 60px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:410px;font:500 30px CG;font-style:italic;color:#888}
.n{left:84px;top:490px;font:300 165px/1 MS;color:#111;letter-spacing:-3px}
.nl{left:92px;top:690px;font:500 18px MS;letter-spacing:5px;color:#B99A5B}
.aed{right:90px;top:505px;text-align:right}.aed b{display:block;font:300 48px/1 MS}.aed i{display:block;font:500 15px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:10px}
.aed p{font:700 24px TJ,MS;margin-top:8px}
.bar{left:90px;right:90px;top:750px;height:44px;display:flex;gap:8px}
.bar i{flex:1;border:2px solid #B99A5B;border-radius:4px}.bar i.on{background:#B99A5B}
.blb{left:90px;right:90px;top:806px;display:flex;justify-content:space-between;font:500 16px MS;letter-spacing:3px;color:#888}
.blb b{color:#B99A5B;font-weight:600}
.sc{left:0;top:850px}
''',f'''<div class="abs k"><span class="kick">NEWS · ALDAR CAPITAL</span></div>
<div class="abs h a">الدار كابيتال تجمع <span>{N("400")} مليون دولار</span><br>لأول صندوق عقاري لها</div>
<div class="abs en">Aldar Capital secures $400m for its first real estate fund</div>
<div class="abs n">$400M</div>
<div class="abs nl">ANCHOR COMMITMENTS</div>
<div class="abs aed"><b>AED 1.47BN</b><i>≈ IN DIRHAMS</i><p class="a">التزامات المستثمرين الرئيسيين</p></div>
<div class="abs bar">{segs}</div>
<div class="abs blb"><span><b>40%</b> SECURED</span><span>FUND SIZE <b>$1BN</b> · AED 3.67BN</span></div>
<div class="abs sc">{fund_scene(1080,440)}</div>
<div class="src">{SRC}</div>''')

# ---------- A2: two arched asset cards side by side + combined value ----------
def card(x,svg,ar,en,loc):
    return f'''<div class="cd" style="left:{x}px"><div class="arch">{svg}</div><p class="a">{ar}</p><i>{en}</i><s class="a">{loc}</s></div>'''
page('a2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.cd{position:absolute;top:410px;width:430px;text-align:center}
.arch{width:430px;height:400px;border:2px solid #B99A5B;border-radius:215px 215px 8px 8px;overflow:hidden;position:relative;box-shadow:0 0 0 10px #fff,0 0 0 11.5px #D9C7A0}
.arch svg{position:absolute;left:-45px;top:40px}
.cd p{font:800 34px TJ,MS;margin-top:26px}
.cd i{display:block;font:500 14px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px}
.cd s{display:block;text-decoration:none;font:500 23px/1.4 TJ,MS;color:#555;margin-top:8px}
.tot{left:90px;right:90px;top:1010px;border-top:1px solid #E6DAC0;padding-top:24px;display:flex;justify-content:space-between;align-items:center}
.tot b{font:300 92px/1 MS}.tot em{font:500 15px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;display:block;margin-top:8px}
.tot p{font:700 27px/1.45 TJ,MS;text-align:right;width:470px}
.tot p span{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">THE FIRST TWO ASSETS</span></div>
<div class="abs h a">أول <span>عقارين</span> في الصندوق</div>
<div class="abs en">Two properties to be acquired from Aldar</div>
{card(560,office_scene(520,360),"6 فلك","6 FALAK · OFFICES","مبنى مكاتب في مدينة دبي للإنترنت")}
{card(90,village_scene(520,360),"ياس ريزيدنشال فيلج","YAS RESIDENTIAL VILLAGE","سكن للشركات في جزيرة ياس، أبوظبي")}
<div class="abs tot"><div><b>$219M</b><em>COMBINED · AED 804.2M</em></div><p class="a">القيمة الإجمالية للعقارين، <span>باتفاق مبدئي</span> على الشراء وبانتظار الإتمام</p></div>
<div class="src">{SRC}</div>''')

# ---------- A3: what it means: three rows with a big thin gold glyph + pill CTA ----------
R=[('01','منصة استثمارية مشتركة بين الدار ومبادلة كابيتال','الهدف: ربط المستثمرين المؤسسيين حول العالم بفرص العقار في الإمارات والخليج.','A JV OF ALDAR & MUBADALA CAPITAL'),
   ('02','البداية بأصول مؤجّرة تدر دخل','مكاتب وسكن للشركات، وحسب The National المبنيين شبه ممتلئين بالمستأجرين.','INCOME-PRODUCING ASSETS FIRST'),
   ('03','وأنت كمشتري فرد؟','هذا الصندوق موجّه للمستثمرين المؤسسيين. الأفراد يستثمرون عادةً بشراء وحدة مباشرة، وهذا موضوع منشورنا الليلة.','FOR INSTITUTIONAL INVESTORS')]
rows=''.join(f'<div class="r"><b>{n}</b><div class="a"><p>{t}</p><s>{d}</s><i>{e}</i></div></div>' for n,t,d,e in R)
page('a3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.rs{position:absolute;left:90px;right:90px;top:420px}
.r{position:relative;min-height:200px;border-top:1px solid #E6DAC0;padding:28px 0 22px}
.r b{position:absolute;left:0;top:26px;font:300 96px/1 MS;color:#D9C7A0}
.r .a{margin-left:210px;text-align:right}
.r p{font:800 31px/1.35 TJ,MS}
.r s{display:block;text-decoration:none;font:500 25px/1.5 TJ,MS;color:#444;margin-top:8px}
.r i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:10px;direction:ltr;text-align:right}
.cta{right:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">WHAT IT MEANS</span></div>
<div class="abs h a">شو يعني <span>هالخبر؟</span></div>
<div class="abs en">Reading the news in three points</div>
<div class="rs">{rows}</div>
<div class="abs cta"><span class="pill">تابعنا لأخبار سوق أبوظبي</span></div>
<div class="src">{SRC}</div>''')

# ---------- B1 (19:30 single): direct ownership vs fund, two-column table with icon headers ----------
T=[('الملكية','سند ملكية باسمك','حصة في الصندوق'),('الإدارة','أنت تدير وتؤجّر','مدير محترف يدير'),('القرار','قرارك بالكامل','قرار مدير الصندوق'),
   ('التنويع','عقار واحد غالبًا','عدة عقارات'),('الخروج','تبيع وقت ما تبي','حسب شروط الصندوق')]
rows=''.join(f'<div class="r{" z" if i%2 else ""}"><span class="c1 a">{c}</span><span class="c2 a">{d}</span><span class="c3 a">{f}</span></div>' for i,(c,d,f) in enumerate(T))
keyi=_svg(160,160,'<circle cx="56" cy="80" r="34" fill="#fff"/><circle cx="56" cy="80" r="14" stroke="#D9C7A0"/><path d="M90 80 L146 80 M128 80 L128 102 M142 80 L142 96"/>')
pie=_svg(160,160,'<circle cx="80" cy="80" r="60" fill="#fff"/><path d="M80 80 L80 20 M80 80 L132 110 M80 80 L28 110"/><path d="M80 20 A60 60 0 0 1 132 110 L80 80 Z" fill="#F3E7CC"/>')
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:410px;font:500 30px CG;font-style:italic;color:#888}
.hd{position:absolute;top:470px;width:300px;text-align:center}
.hd p{font:800 30px TJ,MS;margin-top:4px}.hd i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.tb{position:absolute;left:90px;right:90px;top:700px;border-top:2px solid #B99A5B}
.r{display:flex;height:76px;align-items:center;border-bottom:1px solid #EFE6D3}
.r.z{background:#FBF7EE}
.c1{width:220px;font:700 25px TJ,MS;color:#B99A5B;order:3;text-align:right;padding-right:20px}
.c2{width:340px;font:500 26px TJ,MS;order:2;text-align:center}
.c3{width:340px;font:500 26px TJ,MS;order:1;text-align:center;color:#444}
.vl{position:absolute;left:430px;top:470px;width:1px;height:610px;background:#E6DAC0}
.nt{right:90px;top:1110px;font:500 21px TJ,MS;color:#888;text-align:right}
''',f'''<div class="abs k"><span class="kick">GUIDE · DIRECT vs FUND</span></div>
<div class="abs h a">تشتري عقار مباشرة<br>ولا تستثمر <span>عبر صندوق؟</span></div>
<div class="abs en">Owning a unit vs holding a fund share</div>
<div class="hd" style="left:430px">{keyi}<p class="a">تملّك مباشر</p><i>DIRECT OWNERSHIP</i></div>
<div class="hd" style="left:110px">{pie}<p class="a">صندوق عقاري</p><i>REAL ESTATE FUND</i></div>
<div class="tb">{rows}</div>
<div class="abs nt a">معلومات عامة للتوعية وليست نصيحة استثمارية. شروط كل صندوق تختلف.</div>
<div class="src">General guide · Livana Real Estate</div>''')

# ================= STORIES 1080x1920 =================
# S1 good morning: Grand Mosque inside a HEXAGON frame
page('s1.html',SC+'''
.hx{left:90px;top:300px;width:900px;height:900px;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%);background:#B99A5B}
.hx2{position:absolute;left:3px;top:3px;right:3px;bottom:3px;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%);background:#fff;overflow:hidden}
.hx2 svg{position:absolute;left:-90px;top:200px;transform:scale(1.15);transform-origin:50% 60%}
.t{left:0;right:0;top:1290px;text-align:center;font:800 92px TJ}
.t2{left:0;right:0;top:1420px;text-align:center;font:500 34px CG;font-style:italic;color:#888}
.d{left:0;right:0;top:1500px;text-align:center;font:500 34px/1.5 TJ;color:#444}
''',f'''<div class="abs hx"><div class="hx2">{mosque_scene(1080,520)}</div></div>
<div class="abs t a">صباح الخير</div>
<div class="abs t2">Good morning, Abu Dhabi · Thursday</div>
<div class="abs d a">خميس هادي.. وآخر الأسبوع<br>فرصة تراجع خطتك العقارية</div>''',story=True)

# S2 word of the day: ANCHOR INVESTOR with a drawn anchor
page('s2.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}
.an{left:240px;top:360px}
.w{left:0;right:0;top:1000px;text-align:center;font:300 84px MS;letter-spacing:6px}
.ph{left:0;right:0;top:1110px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.ar{left:0;right:0;top:1180px;text-align:center;font:800 64px TJ}
.m{left:140px;right:140px;top:1300px;text-align:center;font:500 36px/1.6 TJ,MS;color:#333;border-top:1px solid #E6DAC0;padding-top:40px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs an">{_svg(600,600,anchor(300,320,1.25))}</div>
<div class="abs w">ANCHOR INVESTOR</div>
<div class="abs ph">/ˈAN-KƏR/ · NOUN</div>
<div class="abs ar a">المستثمر الرئيسي</div>
<div class="abs m a">أول مستثمر كبير يلتزم بمبلغ في صندوق أو مشروع قبل غيره، ووجوده يعطي ثقة لباقي المستثمرين.</div>''',story=True)

# S3 teaser post 1 (12:30): segmented bar 40% + $400M + fund_scene
segs=''.join(f'<i class="{"on" if k<4 else ""}"></i>' for k in range(10))
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 70px/1.35 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:600px;text-align:center;font:300 230px/1 MS;letter-spacing:-4px}
.bar{left:120px;right:120px;top:880px;height:60px;display:flex;gap:10px}
.bar i{flex:1;border:2px solid #B99A5B;border-radius:5px}.bar i.on{background:#B99A5B}
.blb{left:120px;right:120px;top:960px;display:flex;justify-content:space-between;font:500 22px MS;letter-spacing:3px;color:#888}.blb b{color:#B99A5B}
.sc{left:0;top:1060px}
.c{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · NEWS</span></div>
<div class="abs h a">أول صندوق عقاري<br>لـ <span>الدار كابيتال</span></div>
<div class="abs n">$400M</div>
<div class="abs bar">{segs}</div>
<div class="abs blb"><span><b>40%</b> OF</span><span><b>$1BN</b> TARGET</span></div>
<div class="abs sc">{fund_scene(1080,440)}</div>
<div class="abs c"><span class="pill" style="font-size:30px;padding:12px 34px">التفاصيل في منشورنا الجديد</span></div>''',story=True)

# S4 did you know: dirham peg, two coins
page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.q{left:0;right:0;top:350px;text-align:center;font:800 72px TJ}
.cn{left:90px;top:470px}
.c1,.c2{position:absolute;top:620px;width:340px;text-align:center;font:300 64px MS}
.c1{left:150px}.c2{left:590px}
.c1 i,.c2 i{display:block;font:500 20px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:8px}
.eq{left:0;right:0;top:640px;text-align:center;font:300 70px MS;color:#B99A5B}
.y{left:0;right:0;top:960px;text-align:center;font:300 180px/1 MS}
.yl{left:0;right:0;top:1150px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.m{left:130px;right:130px;top:1240px;text-align:center;font:500 38px/1.6 TJ,MS;color:#333;border-top:1px solid #E6DAC0;padding-top:40px}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs q a">هل تعلم؟</div>
<div class="abs cn">{_svg(900,420,coin_face(230,240,190)+coin_face(670,240,190))}</div>
<div class="c1">1<i>USD</i></div><div class="abs eq">=</div><div class="c2">3.6725<i>AED</i></div>
<div class="abs y">1997</div>
<div class="abs yl">PEGGED SINCE</div>
<div class="abs m a">الدرهم مربوط بالدولار بسعر ثابت {N("3.6725")} من سنة {N("1997")}، عشان كذا أرقام الصفقات بالدولار تتحوّل للدرهم بسهولة.</div>''',story=True)

# S5 checklist on a BOOKMARK ribbon: questions before any fund
Q=['مين الجهة اللي مرخّصة الصندوق؟','كم الرسوم السنوية ورسوم الأداء؟','كم مدة حبس المبلغ قبل ما تقدر تسحب؟','شو نوع العقارات وكم نسبة تأجيرها؟','شو شروط الخروج والتوزيعات؟']
li=''.join(f'<div class="li"><span class="bx"></span><p class="a">{q}</p></div>' for q in Q)
page('s5.html',SC+'''
.bm{left:160px;top:240px}
.k{left:0;right:0;top:320px;text-align:center}
.h{left:200px;right:200px;top:370px;text-align:center;font:800 58px/1.35 TJ}.h span{color:#B99A5B}
.ls{position:absolute;left:230px;right:230px;top:580px}
.li{display:flex;flex-direction:row-reverse;align-items:center;gap:22px;height:150px;border-bottom:1px solid #EFE6D3}
.bx{width:40px;height:40px;border:2.5px solid #B99A5B;border-radius:50%;flex:none}
.li p{font:600 33px/1.4 TJ,MS;text-align:right}
.nt{left:200px;right:200px;top:1400px;text-align:center;font:500 24px TJ;color:#999}
''',f'''<div class="abs bm">{_svg(760,1400,bookmark(1,1,758,1360,140))}</div>
<div class="abs k"><span class="kick">CHECKLIST</span></div>
<div class="abs h a">قبل ما تدخل<br>أي <span>صندوق عقاري</span> اسأل:</div>
<div class="ls">{li}</div>
<div class="abs nt a">أسئلة عامة للتوعية</div>''',story=True)

# S6 teaser post 2 (19:30): split key vs pie, big "؟"
page('s6.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:360px;text-align:center;font:800 78px/1.35 TJ}.h span{color:#B99A5B}
.l{position:absolute;top:720px;width:540px;text-align:center}
.l p{font:800 44px TJ;margin-top:10px}.l i{display:block;font:500 18px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:6px}
.vl{left:539px;top:720px;width:2px;height:520px;background:#E6DAC0}
.or{left:480px;top:900px;width:120px;height:120px;border-radius:50%;background:#B99A5B;color:#fff;font:800 40px/120px TJ;text-align:center}
.c{left:0;right:0;top:1400px;text-align:center}
.t{left:0;right:0;top:1500px;text-align:center;font:500 32px TJ;color:#666}
''',f'''<div class="abs k"><span class="kick">TONIGHT · 7:30 PM</span></div>
<div class="abs h a">تملّك مباشر<br>ولا <span>صندوق؟</span></div>
<div class="l" style="left:540px">{_svg(300,300,'<circle cx="100" cy="150" r="64" fill="#fff"/><circle cx="100" cy="150" r="26" stroke="#D9C7A0"/><path d="M164 150 L272 150 M236 150 L236 192 M262 150 L262 182"/>')}<p class="a">تملّك مباشر</p><i>DIRECT</i></div>
<div class="l" style="left:0">{_svg(300,300,'<circle cx="150" cy="150" r="112" fill="#fff"/><path d="M150 150 L150 38 M150 150 L247 206 M150 150 L53 206"/><path d="M150 38 A112 112 0 0 1 247 206 L150 150 Z" fill="#F3E7CC"/>')}<p class="a">صندوق عقاري</p><i>FUND</i></div>
<div class="abs vl"></div><div class="abs or a">ولا</div>
<div class="abs c"><span class="pill" style="font-size:30px;padding:12px 34px">المقارنة الليلة الساعة {N("7:30")}</span></div>
<div class="abs t a">خمس فروقات لازم تعرفها</div>''',story=True)
