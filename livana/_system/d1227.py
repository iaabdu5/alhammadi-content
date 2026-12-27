from v4 import *
from art import _svg
from art import *
import re
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Abu Dhabi Housing Authority (ADHA) · Abu Dhabi Media Office, 2 Feb 2026 · iskan.abudhabi project page'
S2='General guidance · Livana Real Estate'
H='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}.en{right:90px;font:500 26px CG;font-style:italic;color:#888}'
def icon(kind):
    if kind=='mosque': b=small_mosque(14,104,0.42)
    elif kind=='school': b='<path d="M20 104 V50 H100 V104"/><path d="M10 50 L60 22 L110 50"/><path d="M60 22 V2 M60 4 h22 v12 h-22"/><rect x="48" y="72" width="24" height="32"/><rect x="28" y="62" width="12" height="12"/><rect x="80" y="62" width="12" height="12"/>'
    elif kind=='kids': b='<rect x="14" y="64" width="40" height="40"/><rect x="62" y="64" width="40" height="40"/><rect x="38" y="22" width="40" height="40" fill="#F6EEDB"/><path d="M26 92 l8 -18 l8 18 M74 76 h14 M74 92 h14 M52 32 v20 M52 32 h10 q8 0 0 10 q10 0 0 10 h-10" stroke-width="1.8"/>'
    elif kind=='majlis': b=f'<g transform="translate(70,108) scale(0.36)"><path d="M-52 -236 Q-120 -262 -196 -226 Q-150 -214 -118 -188 Q-92 -166 -78 -150" stroke-width="6"/><path d="M-96 0 Q-142 -112 -62 -186 Q-40 -212 -48 -250 H48 Q40 -212 62 -186 Q142 -112 96 0 Z" stroke-width="6"/><path d="M-48 -250 Q0 -300 48 -250" stroke-width="6"/></g>'
    elif kind=='retail': b=shop(18,104,0.52)
    else: b='<rect x="24" y="28" width="46" height="76"/><rect x="32" y="38" width="30" height="20" fill="#F6EEDB"/><path d="M70 50 h14 q8 0 8 8 v30 q0 8 8 8 q8 0 8 -8 v-46 l-12 -12" /><path d="M14 104 H82"/>'
    return _svg(130,112,b)

# ---------- POST 1 (12:30) Sunday new project: Al Aamerah, Al Ain ----------
# a1: headline right, panoramic framed drawing (double frame + label cut in border), big thin 2,350 bottom-left, meta right
page('a1.html',H+'''
.h{top:250px;font-size:72px}
.pf{left:90px;top:470px;width:900px;height:500px;border:1.5px solid #B99A5B;padding:12px}
.pf div{width:100%;height:100%;border:1px solid #E6DAC0;overflow:hidden}
.pl{left:0;right:0;top:458px;text-align:center}.pl span{background:#fff;padding:0 18px;font:600 15px MS;letter-spacing:7px;color:#B99A5B}
.big{left:90px;top:1010px}.big b{display:block;font:300 150px/1 MS;letter-spacing:-4px}.big i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:10px}
.mt{right:90px;top:1030px;width:430px;text-align:right;border-right:3px solid #B99A5B;padding-right:22px}.mt b{display:block;font:800 30px/1.35 TJ,MS}.mt span{display:block;font:500 23px/1.5 TJ,MS;color:#666;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">NEW PROJECT · AL AIN</span></div>
<div class="abs h a">مشروع العامرة<br><span>في العين</span></div>
<div class="abs en" style="top:420px">Al Aamerah housing project, Al Ain</div>
<div class="abs pf"><div>{aamerah_scene(874,474).replace('width="874" height="474" viewBox="0 0 874 474"','width="874" height="474" viewBox="0 0 1080 560" preserveAspectRatio="xMidYMax meet"')}</div></div>
<div class="abs pl"><span>AL AAMERAH · AL AIN</span></div>
<div class="abs big"><b dir="ltr">2,350</b><i>RESIDENTIAL UNITS · PHASE 1</i></div>
<div class="abs mt a"><b>مشروع سكني للمواطنين</b><span>تطوير إمكان العقارية بإشراف هيئة أبوظبي للإسكان</span></div>
<div class="src">{S1}</div>''')

# a2: circular masterplan left + amenity icon grid right (3x2) + area
am=[('mosque','4','مساجد','MOSQUES'),('school','3','مدارس','SCHOOLS'),('kids','2','مراكز تعليم مبكر','EARLY LEARNING'),('majlis','2','مجلس','MAJLIS'),('retail','10','محلات تجارية','RETAIL'),('fuel','1','محطة وقود','FUEL STATION')]
cells=''.join(f'<div class="abs cl a" style="left:{90+(i%3)*305}px;top:{830+(i//3)*230}px"><div class="ic">{icon(k)}</div><b dir="ltr">{n}</b><span>{ar}</span><i>{en}</i></div>' for i,(k,n,ar,en) in enumerate(am))
page('a2.html',H+'''
.h{font-size:58px}
.mp{left:70px;top:190px}
.ar{right:90px;top:470px;text-align:right}.ar b{display:block;font:300 120px/1 MS;letter-spacing:-3px}.ar b small{font-size:44px;color:#B99A5B;letter-spacing:0}.ar span{display:block;font:700 26px TJ,MS;margin-top:8px}.ar i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:6px}
.cl{width:290px;height:210px;text-align:center;border-top:1.5px solid #E6DAC0;padding-top:12px}
.ic{height:112px}.cl b{display:inline-block;font:300 50px/1 MS;color:#B99A5B;vertical-align:middle}.cl span{display:inline-block;font:700 24px TJ,MS;margin-right:10px;vertical-align:middle}.cl i{display:block;font:500 11px MS;letter-spacing:3px;color:#999;font-style:normal;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">PHASE 1 · WHAT'S INSIDE</span></div>
<div class="abs h a">مجتمع متكامل<br><span>بخدماته</span></div>
<div class="abs mp">{_svg(560,600,masterplan(270,330,230))}</div>
<div class="abs ar a"><b dir="ltr">5.94<small> km²</small></b><span>مساحة المرحلة الأولى</span><i>PHASE 1 AREA</i></div>
{cells}
<div class="src">{S1}</div>''')

# a3: two-column comparison phase 1 vs whole project, gold divider, rows; eligibility box; pill
rows=[('عدد الوحدات','UNITS','2,350','6,080'),('القيمة (درهم)','VALUE · AED','8 BILLION','~22 BILLION'),('الإنجاز المتوقع','COMPLETION','Q4 2028','Q2 2029'),('المطور','DEVELOPER','IMKAN','IMKAN + ALDAR')]
tr=''.join(f'<div class="abs rw" style="top:{560+i*120}px"><div class="c1" dir="ltr">{b}</div><div class="c2" dir="ltr">{a}</div><div class="lb a"><b>{ar}</b><i>{en}</i></div></div>' for i,(ar,en,a,b) in enumerate(rows))
page('a3.html',H+'''
.h{font-size:58px}
.th{top:470px;left:90px;right:90px;height:60px}
.th div{position:absolute;top:0;width:250px;text-align:center;font:800 26px TJ;padding:10px 0;border-radius:4px}
.t1{left:0;border:1.5px solid #B99A5B;color:#B99A5B}.t2{left:270px;background:#B99A5B;color:#fff}
.rw{left:90px;right:90px;height:120px;border-top:1.5px solid #E6DAC0}
.rw .c1,.rw .c2{position:absolute;top:34px;width:250px;text-align:center;font:300 34px MS;letter-spacing:-1px;white-space:nowrap}
.rw .c1{left:0;color:#888}.rw .c2{left:270px}
.rw .lb{position:absolute;right:0;top:24px;text-align:right}.lb b{display:block;font:800 28px TJ}.lb i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.el{left:90px;right:90px;top:1060px;text-align:right;font:500 25px/1.6 TJ,MS;color:#444;background:#FAF6EE;padding:20px 26px;border-right:4px solid #B99A5B}
.cta{left:0;right:0;top:1195px;text-align:center}
''',f'''<div class="abs k"><span class="kick">PHASE 1 VS FULL PROJECT</span></div>
<div class="abs h a">المرحلة الأولى<br><span>والمشروع كامل</span></div>
<div class="abs th a"><div class="t1">المشروع كامل</div><div class="t2">المرحلة الأولى</div></div>
{tr}
<div class="abs el a">المشروع للمواطنين المستحقين عن طريق خدمة <b>إبداء الاهتمام</b> من هيئة أبوظبي للإسكان</div>
<div class="abs cta a"><span class="pill">عندك سؤال عن السكن في العين؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# ---------- POST 2 (19:30) single: extending your villa, 5 checks ----------
chk=[('تأكد إن التوسعة مسموحة','حسب مخطط الأرض وشروط المجتمع أو المطور','IS IT ALLOWED?'),('رخصة البناء أول','من البلدية قبل أي شغل، مو بعده','PERMIT FIRST'),('استشاري ومقاول مرخصين','يرسمون ويقدمون المخططات ويشرفون','LICENSED TEAM'),('الارتدادات ونسبة البناء','المسافة عن حدود الأرض والمساحة المسموحة','SETBACKS & COVERAGE'),('عقد مكتوب','التكلفة، المدة، والضمان كلها بالتفصيل','WRITTEN CONTRACT')]
rows=''.join(f'<div class="abs cr a" style="top:{640+i*110}px"><em dir="ltr">0{i+1}</em><b>{a}</b><span>{b}</span><i dir="ltr">{e}</i></div>' for i,(a,b,e) in enumerate(chk))
page('b1.html',H+'''
.h{top:250px;font-size:62px}
.sv{left:40px;top:240px}
.dl{left:370px;top:560px;width:220px;text-align:center;font:500 12px MS;letter-spacing:3px;color:#B99A5B}
.cr{left:90px;right:90px;height:110px;text-align:right;padding-right:96px;border-top:1.5px solid #E6DAC0;padding-top:16px}
.cr em{position:absolute;right:0;top:14px;font:300 46px/1 MS;color:#B99A5B;font-style:normal}
.cr b{display:block;font:800 29px TJ,MS}.cr span{display:block;font:500 22px/1.4 TJ,MS;color:#666;margin-top:3px}
.cr i{position:absolute;left:0;top:26px;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.nt{left:90px;right:90px;top:1200px;text-align:center;font:500 20px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">VILLA EXTENSION · 5 CHECKS</span></div>
<div class="abs h a">ناوي توسّع<br><span>فيلتك؟</span></div>
<div class="abs en" style="top:420px;font-size:22px">Planning an extension?</div>
<div class="abs sv">{_svg(560,360,villa_extension(30,290,480,190))}</div>
<div class="abs dl">NEW WING</div>
{rows}
<div class="abs nt a">إرشادات عامة، والشروط تختلف حسب المنطقة والمخطط · General guidance</div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
# s1 good morning: Jebel Hafeet road, full-width drawing on top, title in a thin gold horizontal frame below
page('s1.html',SC+'''
.sv{left:0;top:300px}
.bx{left:150px;right:150px;top:1120px;border-top:1.5px solid #B99A5B;border-bottom:1.5px solid #B99A5B;padding:40px 0;text-align:center}
.bx b{display:block;font:800 92px/1.15 TJ,MS}.bx b span{color:#B99A5B}.bx i{display:block;font:500 30px CG;font-style:italic;color:#888;margin-top:18px}
.lb{left:0;right:0;top:1060px;text-align:center;font:500 14px MS;letter-spacing:8px;color:#B99A5B}
.dy{left:0;right:0;top:1530px;text-align:center;font:700 34px TJ,MS;color:#555}
''',f'''<div class="abs sv">{hafeet_road_scene(1080,720)}</div>
<div class="abs lb">JEBEL HAFEET · AL AIN</div>
<div class="abs bx a"><b>صباح الخير<br><span>من العين</span></b><i>Good morning · Happy Sunday</i></div>
<div class="abs dy a">بداية أسبوع حلوة للجميع 🤍</div>''',story=True)

# s2 word of the day SETBACK on a plot top-view with dashed buildable zone
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}
.wd{left:0;right:0;top:370px;text-align:center}.wd b{display:block;font:300 92px MS;letter-spacing:10px}.wd span{display:block;font:800 72px TJ;color:#B99A5B;margin-top:4px}.wd i{display:block;font:500 28px CG;font-style:italic;color:#999;margin-top:6px}
.lg{left:260px;top:1265px;font:500 13px MS;letter-spacing:3px;color:#B99A5B}
.df{left:110px;right:110px;top:1340px;text-align:right;font:500 36px/1.6 TJ,MS;border-right:4px solid #B99A5B;padding-right:28px}
.ex{left:110px;right:110px;top:1560px;text-align:right;font:500 27px/1.6 TJ,MS;color:#555;border:1.5px solid #E6DAC0;padding:20px 26px}.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs wd"><b>SETBACK</b><span>الارتداد</span><i>/ˈset-bak/ · noun</i></div>
<div class="abs sv">{_svg(1080,1920,plot_setback(260,720,560,420,70))}</div>
<div class="abs lg">- - - BUILDABLE ZONE</div>
<div class="abs df a">المسافة اللي لازم تتركها بين المبنى وحدود الأرض، وما يصير تبني فيها</div>
<div class="abs ex a"><b>مثال:</b> قبل أي توسعة، شوف الارتدادات المسموحة في مخطط أرضك</div>''',story=True)

# s3 teaser post 1: big map pin with villa inside the head + 2,350
page('s3.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.bg{left:0;right:0;top:1330px;text-align:center}.bg b{display:block;font:300 150px/1 MS;letter-spacing:-4px}.bg i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · NEW PROJECT</span></div>
<div class="abs h a">مشروع سكني جديد<br><span>في العين</span></div>
<div class="abs sv">{_svg(1080,1920,hafeet_ridge(1080,1250,0.8).replace('stroke="'+L+'"','stroke="'+L+'"')+map_pin(540,1240,170,dot=False)+emirati_villa(450,960,180,90)+'<path d="M140 1250 H940"/>')}</div>
<div class="abs bg"><b dir="ltr">2,350</b><i>HOMES · PHASE 1 · AL AAMERAH</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: proportional split bar phase 1 vs rest of project + 6,080
w1=round(760*2350/6080)
page('s4.html',SC+'''
.k{left:0;right:0;top:320px;text-align:center}
.q{left:0;right:0;top:370px;text-align:center;font:800 64px TJ;color:#B99A5B}
.bg{left:0;right:0;top:560px;text-align:center}.bg b{display:block;font:300 200px/1 MS;letter-spacing:-6px}.bg span{display:block;font:800 44px/1.35 TJ;margin-top:16px}.bg i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:12px}
.bar{left:160px;top:1080px;width:760px;height:110px;border:2px solid #B99A5B;display:flex;direction:ltr}
.bar .p1{width:'''+str(w1)+'''px;background:#B99A5B}.bar .p2{flex:1;background:repeating-linear-gradient(135deg,#fff 0 14px,#F1E8D6 14px 16px)}
.bl{top:1215px;font:700 28px/1.4 TJ,MS;text-align:center}.bl i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.tx{left:110px;right:110px;top:1450px;text-align:center;font:500 32px/1.6 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs q a">تدري؟</div>
<div class="abs bg a"><b dir="ltr">6,080</b><span>وحدة سكنية في مشروع العامرة كامل</span><i>FULL PROJECT · ~AED 22 BILLION</i></div>
<div class="abs bar"><div class="p1"></div><div class="p2"></div></div>
<div class="abs bl a" style="left:160px;width:{w1}px">{N('2,350')}<br>المرحلة الأولى<i>PHASE 1</i></div>
<div class="abs bl a" style="left:{160+w1}px;width:{760-w1}px">باقي المشروع<i>LATER PHASES</i></div>
<div class="abs tx a">والإنجاز المتوقع للمشروع كامل في الربع الثاني من {N('2029')}، حسب هيئة أبوظبي للإسكان</div>''',story=True)

# s5 checklist inside a house outline
items=['شوف مخطط النموذج والمساحات','موقع البيت: قريب من المسجد والمدرسة؟','موعد الإنجاز المتوقع','خطة التمويل والدفعات','فحص البيت قبل الاستلام']
rows=''.join(f'<div class="abs ck a" style="top:{900+i*125}px"><s></s>{t}</div>' for i,t in enumerate(items))
page('s5.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.ck{left:250px;right:250px;text-align:right;font:700 30px/1.3 TJ,MS;padding-right:60px}
.ck s{position:absolute;right:0;top:-2px;width:40px;height:40px;border:2px solid #B99A5B;border-radius:6px}
.ft{left:0;right:0;top:1640px;text-align:center;font:500 28px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST</span></div>
<div class="abs h a">قبل ما تختار<br><span>بيتك الجديد</span></div>
<div class="abs sv">{_svg(1080,1920,house_frame(210,840,660,700,190))}</div>
{rows}
<div class="abs ft a">احفظها وشاركها مع أهلك 🤍</div>''',story=True)

# s6 teaser post 2: villa with dashed extension + big thin 5
page('s6.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.n5{left:0;right:0;top:1180px;text-align:center;font:300 240px/1 MS;color:#B99A5B}
.tx{left:0;right:0;top:1440px;text-align:center;font:700 36px/1.5 TJ,MS}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · TIPS</span></div>
<div class="abs h a">ناوي توسّع فيلتك؟<br><span>اقرأ هذا أول</span></div>
<div class="abs sv">{_svg(1080,1920,villa_extension(150,1080,780,300))}</div>
<div class="abs n5">5</div>
<div class="abs tx a">{N('5')} أشياء تتأكد منها قبل التوسعة</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
