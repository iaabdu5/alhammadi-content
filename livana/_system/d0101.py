from v4 import *
from art import _svg
from art import *
import math
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: ADREC, Abu Dhabi Real Estate Market Report H1 2026 (18 Aug 2026) · General guidance, not financial advice'
HD='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}'

# ---------- POST A (12:30): rent or buy in 2027 — 4 numbers ----------
# a1: centred headline, fork-in-the-road drawing (rent path to apartment / buy path to villa) filling the lower half
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}
.h{left:0;right:0;top:255px;text-align:center;font:800 76px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:600px}
.lb{top:540px;text-align:center;font:800 34px TJ,MS}.lb i{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:6px}
.s{left:190px;right:190px;top:1150px;text-align:center;font:500 28px TJ,MS;color:#555;background:#fff;padding:14px 0}
.s i{display:block;font:500 24px CG;font-style:italic;color:#999;margin-top:4px}
''',f'''<div class="abs k"><span class="kick">RENT OR BUY · 2027</span></div>
<div class="abs h a">تستأجر ولا تشتري<br><span>في {N("2027")}؟</span></div>
<div class="abs sv">{_svg(1080,620,rent_buy_scene(1080,620))}</div>
<div class="abs lb a" style="left:110px;width:200px">إيجار<i>RENT</i></div>
<div class="abs lb a" style="right:110px;width:200px">شراء<i>BUY</i></div>
<div class="abs s a">{N("4")} أرقام من تقرير مركز أبوظبي العقاري، اسحب ←<i dir="ltr">4 numbers to read before you decide</i></div>
<div class="src">{S1}</div>''')

# a2: paired horizontal bars — rent (new leases) vs resale prices, apartments & villas
def pair(y,ar,en,rv,sv):
    sc=30  # px per %
    return f'''<div class="abs grp" style="top:{y}px"><div class="gt a"><b>{ar}</b><i>{en}</i></div>
<div class="abs row" style="top:96px"><div class="lab a">إيجار جديد</div><div class="bar" style="width:{rv*sc}px;background:#fff;border:2px solid #B99A5B"></div><div class="v" dir="ltr">+{rv}%</div></div>
<div class="abs row" style="top:176px"><div class="lab a">إعادة بيع</div><div class="bar" style="width:{sv*sc}px;background:#B99A5B"></div><div class="v" dir="ltr">+{sv}%</div></div></div>'''
page('a2.html',HD+'''
.grp{left:90px;right:90px;height:260px}
.gt{position:absolute;right:0;top:0;text-align:right}.gt b{font:800 40px TJ,MS}.gt i{font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-right:16px}
.row{right:0;left:0;height:56px;display:flex;flex-direction:row-reverse;align-items:center;gap:22px}
.lab{width:190px;text-align:right;font:500 27px TJ,MS;color:#555}
.bar{height:46px}
.v{font:300 56px MS;letter-spacing:-1px}
.sep{left:90px;right:90px;top:790px}
.lg{right:90px;top:1120px;display:flex;flex-direction:row-reverse;gap:40px;font:500 24px TJ,MS;color:#555;align-items:center}
.lg span{display:inline-block;width:34px;height:20px;vertical-align:middle;margin-left:12px}
.nt{right:90px;top:1180px;width:900px;text-align:right;font:500 22px/1.5 TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">H1 2026 · PRICES MOVED BOTH WAYS</span></div>
<div class="abs h a">الإيجار والبيع<br><span>الاثنين ارتفعوا</span></div>
{pair(470,'الشقق','APARTMENTS',17,20)}
<div class="abs hl sep"></div>
{pair(830,'الفلل','VILLAS',9,12)}
<div class="abs lg a"><div><span style="border:2px solid #B99A5B"></span>أسعار عقود الإيجار الجديدة</div><div><span style="background:#B99A5B"></span>أسعار إعادة البيع (سنوي)</div></div>
<div class="abs nt a">حسب تقرير مركز أبوظبي العقاري للنصف الأول من {N("2026")}</div>
<div class="src">{S1}</div>''')

# a3: big 69% with a 10x10 dot grid on the left, two stacked facts on the right
page('a3.html',HD+'''
.sv{left:0;top:0}
.big{left:90px;top:910px;width:440px;text-align:center;font:300 130px/1 MS;letter-spacing:-4px}
.big small{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;margin-top:12px}
.gl{left:90px;top:1100px;width:440px;text-align:center;font:500 25px/1.45 TJ,MS;color:#444}
.f{right:90px;width:410px;text-align:right;border-top:3px solid #B99A5B;padding-top:22px}
.f em{display:block;font:300 88px/1 MS;font-style:normal;letter-spacing:-2px}
.f b{display:block;font:800 30px/1.35 TJ,MS;margin-top:14px}
.f i{display:block;font:500 12px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:10px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">THE MARKET IN NUMBERS</span></div>
<div class="abs h a">سوق فيه مستأجرين<br><span>ومشترين بقوة</span></div>
<div class="abs sv">{_svg(1080,1350,dot_grid(112,470,69,10,10,44,14))}</div>
<div class="abs big" dir="ltr">69%<small>OF OCCUPIED HOMES ARE RENTED</small></div>
<div class="abs gl a">من الوحدات المسكونة في منطقة أبوظبي مستأجرة</div>
<div class="abs f a" style="top:450px"><em dir="ltr">70.4<small style="font-size:30px;letter-spacing:2px"> BN</small></em><b>درهم مبيعات سكنية في النصف الأول من {N("2026")}</b><i>VS AED 25.3BN IN H1 2025</i></div>
<div class="abs f a" style="top:820px"><em dir="ltr">61%</em><b>من مشتريات العقارات الجاهزة تمت كاش</b><i>READY-MARKET PURCHASES IN CASH</i></div>
<div class="src">{S1}</div>''')

# a4: 4 questions as rows with icon on the left and dotted leader, note + pill
qs=[('كم سنة ناوي تقعد؟','إذا مدة طويلة في نفس المنطقة، الشراء يستاهل الحساب','HOW LONG WILL YOU STAY?'),
    ('الدفعة الأولى والرسوم جاهزة؟','احسب المقدّم ورسوم التسجيل والوسيط قبل','DOWN PAYMENT + FEES READY?'),
    ('قارن الرقمين','الإيجار السنوي مقابل القسط الشهري × '+N('12'),'RENT VS 12 INSTALMENTS'),
    ('عقدك يتجدد قريب؟','من اليوم التجديد السكني يمشي على مؤشر الإيجارات','RENEWING? CHECK THE INDEX')]
icons=[lambda x,y:calendar_leaf(x-46,y-50,92,100,2),
       lambda x,y:coins(x,y+30,4,40),
       lambda x,y:mini_house(x-30,y+36,0.55)+mini_key(x+30,y+36,0.5),
       lambda x,y:f'<circle cx="{x}" cy="{y+10}" r="44" fill="#fff"/><text x="{x}" y="{y+24}" text-anchor="middle" font-family="MS" font-weight="300" font-size="40" fill="#B99A5B" stroke="none">%</text>']
svg=''
rows=''
for i,(t,d,e) in enumerate(qs):
    y=470+i*165
    svg+=icons[i](160,y+40)
    svg+=f'<path d="M240 {y+50} H330" stroke="{L}" stroke-dasharray="2 8" stroke-width="2"/>'
    rows+=f'<div class="abs q a" style="top:{y}px"><b>{t}</b><p>{d}</p><i>{e}</i></div>'
page('a4.html',HD+'''
.sv{left:0;top:0}
.q{right:90px;width:620px;text-align:right}
.q b{display:block;font:800 36px TJ,MS}.q p{font:500 24px/1.45 TJ,MS;color:#555;margin-top:6px}
.q i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.cta{right:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU DECIDE</span></div>
<div class="abs h a">قبل ما تقرّر<br><span>جاوب على هالـ {N("4")}</span></div>
<div class="abs sv">{_svg(1080,1350,svg)}</div>
{rows}
<div class="abs cta a"><span class="pill">محتار؟ راسلنا ونحسبها معك</span></div>
<div class="src">{S1} · Rental Index: ADREC & ADGM RA, from 1 Jan 2027</div>''')

# ---------- POST B (19:30): apartment or villa? single ----------
qb=[('تبي صيانة أقل؟','LESS MAINTENANCE',0),('تحتاج حديقة ومساحة للعيال؟','GARDEN & SPACE',1),
    ('تبي نادي ومسبح جاهزين؟','READY AMENITIES',0),('تبي خصوصية ومجال للتوسعة؟','PRIVACY & ROOM TO GROW',1)]
rows=''.join(f'''<div class="abs r" style="top:{700+i*118}px"><div class="abs rq a"><b>{t}</b><i>{e}</i></div>
<div class="abs ch a" style="left:90px" data-on="{1 if s==0 else 0}">شقة</div><div class="abs ch a" style="left:250px" data-on="{1 if s==1 else 0}">فيلا</div></div>''' for i,(t,e,s) in enumerate(qb))
page('b1.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 66px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:160px}
.vs{left:500px;top:470px;width:80px;height:80px;border-radius:50%;border:1.5px solid #B99A5B;background:#fff;font:300 28px/77px MS;text-align:center;letter-spacing:2px;color:#B99A5B}
.r{left:90px;right:90px;height:100px;border-top:1px solid #E6DAC0}
.rq{right:0;top:20px;text-align:right}.rq b{font:800 32px TJ,MS}.rq i{display:block;font:500 11px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.ch{top:26px;width:140px;height:52px;border:1.5px solid #E6DAC0;border-radius:26px;text-align:center;font:700 26px/49px TJ,MS;color:#bbb}
.ch[data-on="1"]{background:#B99A5B;border-color:#B99A5B;color:#fff}
.nt{right:90px;top:1190px;text-align:right;font:500 22px TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">APARTMENT OR VILLA?</span></div>
<div class="abs h a">شقة ولا فيلا؟<br><span>جاوب وتعرف</span></div>
<div class="abs sv">{_svg(1080,460,apt_villa_split(1080,460))}</div>
<div class="abs vs" dir="ltr">VS</div>
{rows}
<div class="abs nt a">إرشادات عامة، وكل عائلة وأولوياتها · قولنا في التعليقات: شقة ولا فيلا؟</div>''')

# ---------- STORIES ----------
# s1 Jumu'ah: prayer mat with mihrab + crescent + sparkles
page('s1.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 92px/1.15 TJ,MS;color:#B99A5B}
.h small{display:block;font:700 40px TJ,MS;color:#111;margin-top:14px}
.d{left:120px;right:120px;top:1540px;text-align:center;font:500 36px/1.7 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">JUMU'AH MUBARAK</span></div>
<div class="abs h a">جمعة مباركة<small>أول جمعة في {N("2027")}</small></div>
<div class="abs sv">{_svg(1080,1920,prayer_mat(300,660,480,780)+crescent(880,720,60)+star4(160,800,22)+star4(210,1240,14)+star4(900,1100,16)+star4(940,1360,10))}</div>
<div class="abs d a">اللهم اجعلها سنة خير وبركة، واملأ بيوتنا طمأنينة ورزقاً 🤍</div>''',story=True)

# s2 word of the day: RENTAL YIELD on coins+house with loop arrow, example box
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.w{left:0;right:0;top:385px;text-align:center;font:300 104px/1.05 MS;letter-spacing:-1px}
.ph{left:0;right:0;top:620px;text-align:center;font:500 28px CG;font-style:italic;color:#999}
.ar{left:0;right:0;top:1250px;text-align:center;font:800 66px TJ,MS;color:#B99A5B}
.m{right:120px;left:120px;top:1365px;text-align:center;font:500 33px/1.6 TJ,MS;color:#444}
.ex{left:150px;right:150px;top:1560px;border:1.5px solid #E6DAC0;padding:26px 20px;text-align:center;font:500 30px TJ,MS;color:#333}
.ex b{color:#B99A5B}.ex i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-bottom:10px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs w">RENTAL<br>YIELD</div>
<div class="abs ph">/ˈrɛn.təl jiːld/ · noun</div>
<div class="abs sv">{_svg(1080,1920,yield_art(540,1040,0.9))}</div>
<div class="abs ar a">العائد الإيجاري</div>
<div class="abs m a">الإيجار السنوي مقسوم على سعر العقار، ويبيّن كم يرجع لك العقار كل سنة كنسبة من سعره.</div>
<div class="abs ex"><i>EXAMPLE · ILLUSTRATIVE</i><span dir="ltr" style="font-family:MS;font-weight:300;font-size:38px">80,000 ÷ 1,000,000 = <b>8%</b></span></div>''',story=True)

# s3 teaser post A: fork road + RENT / BUY labels
page('s3.html',SC+'''.sv{left:0;top:800px}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.lb{top:700px;width:260px;text-align:center;font:300 64px MS;letter-spacing:6px}
.cta{left:0;right:0;top:1680px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · RENT OR BUY</span></div>
<div class="abs h a">أي طريق<br><span>تختار في {N("2027")}؟</span></div>
<div class="abs sv">{_svg(1080,900,rent_buy_scene(1080,900))}</div>
<div class="abs lb" style="left:80px">RENT</div><div class="abs lb" style="right:80px">BUY</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: 69 of 100 homes rented — big dot grid
page('s4.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1330px;text-align:center;font:300 150px/1 MS;letter-spacing:-4px}
.n small{font:300 60px MS;color:#999}
.t{left:120px;right:120px;top:1510px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
.e{left:0;right:0;top:1660px;text-align:center;font:500 24px CG;font-style:italic;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs h a">من كل {N("100")} بيت مسكون<br><span>{N("69")} مستأجرة</span></div>
<div class="abs sv">{_svg(1080,1920,dot_grid(315,680,69,10,10,50,16))}</div>
<div class="abs n" dir="ltr">69<small> / 100</small></div>
<div class="abs t a">في منطقة أبوظبي، حسب تقرير مركز أبوظبي العقاري للنصف الأول {N("2026")}</div>
<div class="abs e">69% of occupied units are rented · ADREC H1 2026</div>''',story=True)

# s5 checklist: from renting to owning — stepping stones path
ss,pts=stepping_stones(820,700,300,1500,5,46)
it=[('اعرف ميزانيتك بالضبط','SET YOUR BUDGET'),('جهّز الدفعة الأولى والرسوم','DOWN PAYMENT + FEES'),('خذ موافقة مبدئية من البنك','MORTGAGE PRE-APPROVAL'),('حدد المنطقة ونوع العقار','AREA + PROPERTY TYPE'),('شيّك متى ينتهي عقد إيجارك','CHECK YOUR LEASE END DATE')]
rows=''
for i,((a,e),(px,py)) in enumerate(zip(it,pts)):
    if px>540: rows+=f'<div class="abs ir a" style="right:{1080-px+70:.0f}px;top:{py-40:.0f}px;text-align:right"><b>{a}</b><i style="text-align:right">{e}</i></div>'
    else: rows+=f'<div class="abs ir a" style="left:{px+70:.0f}px;top:{py-40:.0f}px;text-align:left"><b>{a}</b><i style="text-align:left">{e}</i></div>'
page('s5.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.ir{width:420px}
.ir b{display:block;font:800 34px/1.3 TJ,MS}.ir i{display:block;font:500 12px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:8px;direction:ltr}
.ft{left:0;right:0;top:1660px;text-align:center;font:500 26px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · RENTER TO OWNER</span></div>
<div class="abs h a">من مستأجر لمالك<br><span>{N("5")} خطوات</span></div>
<div class="abs sv">{_svg(1080,1920,ss)}</div>
{rows}
<div class="abs ft a">إرشادات عامة · احفظها 🤍</div>''',story=True)

# s6 teaser post B: apartment vs villa split + VS
page('s6.html',SC+'''.sv{left:0;top:760px}
.k{left:0;right:0;top:330px;text-align:center}.h{left:0;right:0;top:380px;text-align:center;font:800 84px/1.25 TJ,MS}.h span{color:#B99A5B}
.vs{left:480px;top:980px;width:120px;height:120px;border-radius:50%;border:1.5px solid #B99A5B;background:#fff;font:300 40px/116px MS;text-align:center;color:#B99A5B}
.lb{top:1330px;width:420px;text-align:center;font:800 44px TJ,MS}.lb i{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:6px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · APARTMENT OR VILLA</span></div>
<div class="abs h a">أنت من فريق<br><span>الشقة ولا الفيلا؟</span></div>
<div class="abs sv">{_svg(1080,560,apt_villa_split(1080,560))}</div>
<div class="abs vs" dir="ltr">VS</div>
<div class="abs lb a" style="left:60px">شقة<i>APARTMENT</i></div><div class="abs lb a" style="right:60px">فيلا<i>VILLA</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
