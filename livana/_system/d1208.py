from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Mubadala & Aldar announcement, 7 Dec 2026 · The National · Gulf News'

# ---------- A1: cover. vertical spaced AL MARYAH at left, headline right, expansion drawing with legend, giant 60+ ----------
page('a1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:420px;font:500 30px CG;font-style:italic;color:#888}
.vt{left:70px;top:1040px;font:500 22px MS;letter-spacing:16px;color:#B99A5B;transform:rotate(-90deg);transform-origin:left top;white-space:nowrap}
.sc{left:40px;top:470px}
.lg{left:150px;top:1010px;display:flex;gap:36px;font:500 15px MS;letter-spacing:3px;color:#777}
.lg span:before{content:"";display:inline-block;width:40px;height:0;border-top:2px solid #B99A5B;vertical-align:middle;margin-right:10px}
.lg span.d:before{border-top:2px dashed #B99A5B}
.n{left:150px;top:1060px;font:300 150px/1 MS;color:#111}
.nl{left:470px;top:1090px;font:500 18px MS;letter-spacing:5px;color:#B99A5B;line-height:1.7}
.st{right:90px;top:1085px;text-align:right}
.st b{display:block;font:300 64px/1 MS}
.st i{display:block;font:500 16px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
''',f'''<div class="abs k"><span class="kick">NEWS · AL MARYAH ISLAND</span></div>
<div class="abs h a">توسعة جزيرة <span>المارية</span><br>تبدأ في {N('2027')}</div>
<div class="abs en">Al Maryah Island expansion to begin in 2027</div>
<div class="abs vt">AL MARYAH</div>
<div class="abs sc">{expansion_scene(1000,520)}</div>
<div class="abs lg"><span>EXISTING</span><span class="d">PLANNED</span></div>
<div class="abs n">60+</div>
<div class="abs nl">BILLION AED<br>INVESTMENT</div>
<div class="abs st"><b>2027</b><i>WORKS START</i></div>
<div class="src">{SRC}</div>''')

# ---------- A2: phase-one numbers in a HONEYCOMB of six hexagons ----------
HX=[('770,000+','م² مساحة طوابق إجمالية','SQ M GFA'),('460,000+','م² مكاتب فئة A','SQ M OFFICES'),('1,100+','منزل على الواجهة البحرية','WATERFRONT HOMES'),
    ('3','فنادق','HOTELS'),('19,000','م² تجزئة ومطاعم','SQ M RETAIL'),('12,000+','ساكن عند الاكتمال','RESIDENTS')]
R=150; import math
pos=[(290,0),(560,0),(830,0),(155,236),(425,236),(695,236)]
def hexp(cx,cy,r):
    return ' '.join(f'{cx+r*math.cos(math.radians(a)):.1f},{cy+r*math.sin(math.radians(a)):.1f}' for a in range(-90,270,60))
svg=''.join(f'<polygon points="{hexp(cx,cy+R+10,R)}" fill="{"#FCFAF5" if i in (0,4) else "#fff"}" stroke-width="{2.6 if i==0 else 1.6}" stroke="{"#B99A5B" if i in (0,4) else "#D9C7A0"}"/>' for i,(cx,cy) in enumerate(pos))
lab=''.join(f'<div class="hx" style="left:{cx-130}px;top:{cy+R+10-80}px"><b>{n}</b><p class="a">{t}</p><i>{e}</i></div>' for (cx,cy),(n,t,e) in zip(pos,HX))
page('a2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.hc{left:60px;top:430px;width:990px;height:600px}
.hx{position:absolute;width:260px;text-align:center}
.hx b{display:block;font:300 50px/1 MS;color:#111;direction:ltr}
.hx p{font:700 24px/1.35 TJ,MS;margin-top:12px}
.hx i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:8px}
.nt{left:90px;right:90px;top:1095px;border-right:4px solid #B99A5B;background:#FCFAF5;padding:22px 30px;text-align:right;font:500 27px/1.55 TJ,MS;color:#444}
.nt b{color:#111}
''',f'''<div class="abs k"><span class="kick">PHASE ONE · IN NUMBERS</span></div>
<div class="abs h a">المرحلة <span>الأولى</span> بالأرقام</div>
<div class="abs en">What phase one includes</div>
<div class="abs hc"><svg width="990" height="600" viewBox="0 0 990 600" xmlns="http://www.w3.org/2000/svg" fill="none">{svg}</svg>{lab}</div>
<div class="abs nt a"><b>مساحة المكاتب الجديدة تضاعف</b> المساحة الحالية في الجزيرة، بطوابق مرنة تصل إلى {N('3,000')} م²</div>
<div class="src">{SRC}</div>''')

# ---------- A3: timeline rail (3 milestones) + what to ask if you buy nearby + CTA ----------
TM=[('DEC 2025','إعلان الشراكة','Mubadala × Aldar JV'),('2027','بدء أعمال المرحلة الأولى','Phase one works begin'),('H1 2028','افتتاح One Maryah Place','+98,000 sq m offices')]
tm=''.join(f'<div class="m{" on" if i==1 else ""}"><div class="dt">{d}</div><div class="dot"></div><b class="a">{t}</b><i>{e}</i></div>' for i,(d,t,e) in enumerate(TM))
QS=[('موعد التسليم','قارن تسليم وحدتك مع مراحل الإنشاء حولها'),('الإطلالة','هل في قطعة أرض قدامك بتنبني؟ اطلب المخطط العام'),('الطرق والجسور','كيف بتكون الحركة والمواقف خلال فترة البناء؟')]
qs=''.join(f'<div class="q"><span class="n">{N(f"0{i+1}")}</span><div class="a"><b>{t}</b><p>{s}</p></div></div>' for i,(t,s) in enumerate(QS))
page('a3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 56px TJ,MS}.h span{color:#B99A5B}
.tl{left:90px;right:90px;top:360px;height:250px;display:flex;justify-content:space-between;position:relative}
.tl:before{content:"";position:absolute;left:60px;right:60px;top:72px;height:2px;background:#D9C7A0}
.m{width:280px;text-align:center;position:relative}
.dt{font:500 20px MS;letter-spacing:4px;color:#B99A5B;height:46px}
.dot{width:30px;height:30px;border:2px solid #B99A5B;border-radius:50%;background:#fff;margin:0 auto}
.m.on .dot{background:#B99A5B;box-shadow:0 0 0 8px #F3E7CC}
.m b{display:block;font:800 27px/1.35 TJ,MS;margin-top:22px}
.m i{display:block;font:500 21px CG;font-style:italic;color:#999;margin-top:6px}
.sb{right:90px;top:660px;text-align:right;font:800 36px TJ,MS}.sb span{color:#B99A5B}
.qs{left:90px;right:90px;top:730px}
.q{display:flex;flex-direction:row-reverse;align-items:flex-start;gap:26px;padding:20px 0;border-top:1px solid #E6DAC0;text-align:right}
.q .n{flex:none;font:300 46px/1 MS;color:#B99A5B;width:70px}
.q b{font:800 29px TJ,MS}.q p{font:500 24px/1.5 TJ,MS;color:#555;margin-top:4px}
.cta{right:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">TIMELINE · WHAT TO ASK</span></div>
<div class="abs h a">الجدول الزمني، <span>وش تسأل؟</span></div>
<div class="abs tl">{tm}</div>
<div class="abs sb a">تفكر تشتري <span>قريب من المارية؟</span></div>
<div class="abs qs">{qs}</div>
<div class="abs cta a"><span class="pill" style="font-size:28px;padding:10px 28px">عندك سؤال عن المنطقة؟ راسلنا</span></div>
<div class="src">{SRC} · general guidance</div>''')

# ---------- B1 (backup): three tall cards across + crane drawing band at bottom ----------
BC=[('01','الإطلالة','هل في أرض فاضية قدامك؟ اطلب المخطط العام للمنطقة','View'),('02','الإزعاج','كم مدة البناء حولك؟ وفي أي ساعات؟','Noise & hours'),('03','الوصول','الطرق والمواقف خلال فترة الإنشاء','Access')]
bc=''.join(f'<div class="cd"><div class="no">{n}</div><b class="a">{t}</b><p class="a">{s}</p><i>{e}</i></div>' for n,t,s,e in BC)
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.cs{left:90px;right:90px;top:440px;display:flex;gap:26px;direction:rtl}
.cd{flex:1;height:420px;border:1.5px solid #D9C7A0;border-top:5px solid #B99A5B;padding:30px 26px;text-align:right;position:relative}
.cd:nth-child(2){background:#FCFAF5}
.no{font:300 60px/1 MS;color:#B99A5B;direction:ltr;text-align:right}
.cd b{display:block;font:800 34px TJ,MS;margin-top:20px}
.cd p{font:500 24px/1.55 TJ,MS;color:#555;margin-top:10px}
.cd i{position:absolute;left:24px;bottom:20px;font:500 21px CG;font-style:italic;color:#999}
.dr{left:40px;top:900px}
''',f'''<div class="abs k"><span class="kick">BUYING NEAR A BUILD ZONE</span></div>
<div class="abs h a">شقتك جنب منطقة<br><span>قيد التطوير؟</span></div>
<div class="abs cs">{bc}</div>
<div class="abs dr">{construction_scene(1000,400)}</div>
<div class="src">General guidance only · Livana Real Estate</div>''')

# ---------- S1: good morning, Louvre dome inside a CAPSULE (stadium) frame ----------
page('s1.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.cp{left:170px;top:640px;width:740px;height:900px;border:2px solid #B99A5B;border-radius:370px;outline:1px solid #D9C7A0;outline-offset:14px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:#FFFDF8}
.t{left:0;right:0;top:1610px;text-align:center;font:600 42px/1.5 TJ,MS}
.en{left:0;right:0;top:1680px;text-align:center;font:500 30px CG;font-style:italic;color:#888}
''',f'''<div class="abs k"><span class="kick">GOOD MORNING · TUESDAY</span></div>
<div class="abs h a">صباح الخير<br><span>من السعديات</span></div>
<div class="abs cp">{louvre_dome(1080,600).replace('width="1080" height="600" viewBox="0 0 1080 600"','width="1200" height="720" viewBox="180 160 720 432"')}</div>
<div class="abs t a">يوم موفق وصباح مليان خير</div>
<div class="abs en">Louvre Abu Dhabi · Saadiyat</div>''',story=True)

# ---------- S3: word of the day GFA with isometric floor slabs ----------
page('s3.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 74px TJ,MS}.h span{color:#B99A5B}
.sl{left:240px;top:470px}
.ab{left:0;right:0;top:1050px;text-align:center;font:300 120px/1 MS;letter-spacing:20px;color:#B99A5B}
.w{left:0;right:0;top:1190px;text-align:center;font:800 64px TJ,MS}
.we{left:0;right:0;top:1290px;text-align:center;font:500 30px MS;letter-spacing:7px;color:#555}
.m{left:150px;right:150px;top:1370px;text-align:center;font:500 34px/1.6 TJ,MS}
.ex{left:120px;right:120px;top:1580px;border-top:2px solid #B99A5B;border-bottom:1px solid #D9C7A0;padding:22px 10px;text-align:right;font:500 29px/1.6 TJ,MS;color:#555}
.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs h a">كلمة <span>اليوم</span></div>
<div class="abs sl">{slab_stack(600,560)}</div>
<div class="abs ab">GFA</div>
<div class="abs w a">إجمالي مساحة الطوابق</div>
<div class="abs we">GROSS FLOOR AREA</div>
<div class="abs m a">مجموع مساحات كل الطوابق في المبنى أو المشروع، مقاسة من الجدران الخارجية</div>
<div class="abs ex a"><b>مثال:</b> المرحلة الأولى من توسعة المارية أكثر من {N('770,000')} م² GFA</div>''',story=True)

# ---------- S4: did you know 99% occupancy, tower with fill level ----------
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 72px TJ,MS}.h span{color:#B99A5B}
.tw{left:110px;top:520px}
.n{right:90px;top:720px;font:300 190px/1 MS}
.nl{right:96px;top:930px;font:500 20px MS;letter-spacing:6px;color:#B99A5B}
.t{right:90px;top:1010px;width:480px;text-align:right;font:700 38px/1.55 TJ,MS}
.t2{right:90px;top:1260px;width:480px;text-align:right;font:500 30px/1.55 TJ,MS;color:#555}
.src2{left:0;right:0;top:1720px;text-align:center;font:400 16px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">هل <span>تعرف؟</span></div>
<div class="abs tw">{_svg(420,1100,DEFS+sun(210,500,200)+fill_tower(110,60,200,940,0.99)+f'<path d="M20 1000 L400 1000"/>')}</div>
<div class="abs n">99%</div>
<div class="abs nl">OCCUPANCY</div>
<div class="abs t a">نسبة إشغال أبراج المكاتب الأربعة الحالية في سوق أبوظبي العالمي</div>
<div class="abs t2 a">ولهذا التوسعة الجديدة تضيف أكثر من {N('460,000')} م² مكاتب</div>
<div class="abs src2">The National · Gulf News · 7 Dec 2026</div>''',story=True)

# ---------- S5: checklist on a BOARDING PASS (home to office) ----------
CK=[('وقت المشوار وقت الذروة','Peak-hour commute'),('المواقف في البناية والمكتب','Parking'),('الإطلالة: أراضي بتنبني قدامك؟','Future plots'),('رسوم الخدمات','Service charges'),('إيجارات وحدات مشابهة','Rental comparables')]
ck=''.join(f'<div class="c"><span class="bx">{"✓" if i==0 else ""}</span><div class="a"><b>{t}</b><i>{e}</i></div></div>' for i,(t,e) in enumerate(CK))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 70px/1.3 TJ,MS}.h span{color:#B99A5B}
.bp{left:100px;right:100px;top:600px;height:1100px;border:2px solid #B99A5B;border-radius:34px;background:#fff}
.hd{height:200px;padding:36px 50px;display:flex;justify-content:space-between;align-items:center;border-bottom:2px dashed #D9C7A0;position:relative}
.hd:before,.hd:after{content:"";position:absolute;bottom:-22px;width:42px;height:42px;border-radius:50%;background:#fff;border:2px solid #B99A5B}
.hd:before{left:-23px;clip-path:inset(0 0 0 50%)}.hd:after{right:-23px;clip-path:inset(0 50% 0 0)}
.ap b{display:block;font:300 70px/1 MS}.ap i{display:block;font:500 15px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.ar{font:300 50px MS;color:#B99A5B}
.ls{padding:30px 50px}
.c{display:flex;flex-direction:row-reverse;align-items:center;gap:24px;padding:22px 0;border-bottom:1px solid #EFE6D3;text-align:right}
.bx{flex:none;width:48px;height:48px;border:2px solid #B99A5B;border-radius:50%;text-align:center;font:700 30px/44px MS;color:#fff}
.c:first-child .bx{background:#B99A5B}
.c b{font:700 31px TJ,MS}.c i{display:block;direction:ltr;text-align:right;font:500 22px CG;font-style:italic;color:#999}
.bc{position:absolute;left:50px;right:50px;bottom:34px;height:46px;background:repeating-linear-gradient(90deg,#111 0 3px,#fff 3px 7px,#111 7px 8px,#fff 8px 13px,#111 13px 17px,#fff 17px 20px)}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · NEAR A BUSINESS HUB</span></div>
<div class="abs h a">شقة قريبة<br><span>من شغلك؟ تأكد من</span></div>
<div class="abs bp"><div class="hd"><div class="ap"><b>HOME</b><i>YOUR APARTMENT</i></div><div class="ar">→</div><div class="ap" style="text-align:right"><b>WORK</b><i>BUSINESS DISTRICT</i></div></div><div class="ls">{ck}</div><div class="bc"></div></div>''',story=True)

# ---------- S6: teaser, expansion drawing + giant 60+ ----------
page('s6.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:620px;text-align:center;font:300 260px/1 MS}
.nl{left:0;right:0;top:890px;text-align:center;font:500 24px MS;letter-spacing:10px;color:#B99A5B}
.sc{left:40px;top:960px}
.q{left:0;right:0;top:1520px;text-align:center;font:700 42px/1.5 TJ,MS}
.cta{left:0;right:0;top:1640px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">المارية<br><span>بتكبر</span></div>
<div class="abs n">60+</div>
<div class="abs nl">BILLION AED · AL MARYAH</div>
<div class="abs sc">{expansion_scene(1000,520)}</div>
<div class="abs q a">وش فيها المرحلة الأولى؟ التفاصيل بالمنشور</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">المنشور نزل الحين</span></div>''',story=True)
