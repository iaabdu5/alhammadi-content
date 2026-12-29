from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='General guidance, not financial advice · Livana Real Estate · Drawing is an illustration'
S2='Source: Abu Dhabi Media Office, 16 Oct 2026 (ADCDA × ADREC "My Home is Safe") · General guidance'
H='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}'

# ---------- POST A (12:30): your 2027 home plan ----------
# a1: giant thin "2027" top-left, headline right, winding road with 5 milestones to a house, subline strip
page('a1.html','''
.k{right:90px;top:205px}
.h{right:90px;top:245px;text-align:right;font:800 64px/1.22 TJ,MS}.h span{color:#B99A5B}
.yr{left:84px;top:200px;font:300 150px/1 MS;letter-spacing:-4px;color:#111}.yr small{display:block;font:500 13px MS;letter-spacing:6px;color:#B99A5B;margin-top:8px}
.sv{left:40px;top:470px}
.hr{left:90px;right:90px;top:1140px}
.sb{right:90px;top:1165px;text-align:right;font:700 30px TJ,MS}.sb i{display:block;font:500 24px CG;font-style:italic;color:#888;margin-top:4px}
''',f'''<div class="abs k"><span class="kick">NEW YEAR · NEW HOME</span></div>
<div class="abs h a">بيتك في 2027؟<br><span>ابدأ خطتك من الحين</span></div>
<div class="abs yr" dir="ltr">2027<small>YOUR HOME PLAN</small></div>
<div class="abs sv">{_svg(1000,660,road_plan(1000,660))}</div>
<div class="abs hl hr"></div>
<div class="abs sb a">5 خطوات من الفكرة للمفتاح ←<i>Five steps from idea to keys · swipe</i></div>
<div class="src">{S1}</div>''')

# a2: vertical gold rail with 5 stations; big thin "01–05" left column, Arabic title + line right, alternate cream rows
st=[('احسب التكلفة كاملة','السعر + رسوم التسجيل والوساطة + التأثيث والصيانة','TOTAL COST, NOT JUST PRICE'),
    ('موافقة مبدئية من البنك','قبل ما تدور، اعرف كم يموّل لك البنك فعلاً','MORTGAGE PRE-APPROVAL'),
    ('حدد منطقتين أو ثلاث','وزرها في أوقات مختلفة: الصبح، الزحمة، والليل','SHORTLIST THE AREAS'),
    ('جاهز ولا على الخارطة؟','قرّر حسب متى تبي تسكن وكيف تبي تدفع','READY VS OFF-PLAN'),
    ('تحقق قبل ما توقّع','وسيط مرخص، عقد واضح، وحساب ضمان للمشاريع على الخارطة','VERIFY EVERYTHING')]
rw=''.join(f'''<div class="abs rw{' cr' if i%2 else ''}" style="top:{420+i*158}px"><em dir="ltr">0{i+1}</em><s></s><div class="a"><b>{a}</b><span>{b}</span><i>{e}</i></div></div>''' for i,(a,b,e) in enumerate(st))
page('a2.html',H+'''
.rl{left:250px;top:430px;height:770px;width:2px;background:#E6DAC0}
.rw{left:90px;right:90px;height:142px;display:flex;align-items:center}
.rw.cr{background:#FBF7EE}
.rw em{width:140px;font:300 64px MS;letter-spacing:-1px;font-style:normal;color:#111;text-align:center}
.rw s{position:absolute;left:150px;width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #B99A5B}
.rw:last-child s{background:#B99A5B}
.rw div{position:absolute;right:30px;left:220px;text-align:right}
.rw b{display:block;font:800 31px TJ,MS}.rw span{display:block;font:500 22px/1.45 TJ,MS;color:#666;margin-top:4px}.rw i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">THE PLAN · 5 STEPS</span></div>
<div class="abs h a">خطوة بخطوة<br><span>لين المفتاح</span></div>
<div class="abs rl"></div>
{rw}
<div class="src">{S1}</div>''')

# a3: tear-off calendar leaf "01 JAN" left + three tick rows "this week" right + pill CTA
tk=[('اكتب ميزانيتك الكاملة','WRITE THE FULL BUDGET'),('اطلب كشف حساب وراتب','GATHER YOUR DOCUMENTS'),('اختر منطقتين للزيارة','PICK TWO AREAS TO VISIT')]
tr=''.join(f'<div class="abs tk a" style="top:{540+i*150}px"><s>✓</s><b>{a}</b><i>{e}</i></div>' for i,(a,e) in enumerate(tk))
page('a3.html',H+'''
.h{font-size:62px}
.sv{left:70px;top:470px}
.cd{left:110px;top:540px;width:340px;text-align:center}.cd i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal}
.cd b{display:block;font:300 170px/1 MS;letter-spacing:-4px;margin-top:70px}.cd span{display:block;font:500 22px MS;letter-spacing:8px;color:#555;margin-top:6px}
.tk{right:90px;width:500px;text-align:right;padding-right:70px}
.tk s{position:absolute;right:0;top:0;width:46px;height:46px;border:2px solid #B99A5B;border-radius:50%;text-decoration:none;color:#B99A5B;font:600 24px/44px MS;text-align:center}
.tk b{display:block;font:800 30px TJ,MS}.tk i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.bx{left:90px;right:90px;top:1000px;text-align:right;font:500 25px/1.6 TJ,MS;color:#555;border-top:1px solid #E6DAC0;padding-top:26px}
.cta{right:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">START THIS WEEK</span></div>
<div class="abs h a">3 أشياء<br><span>قبل أول يناير</span></div>
<div class="abs sv">{_svg(420,460,calendar_leaf(30,40,360,400,2))}</div>
<div class="abs cd"><i>JANUARY</i><b dir="ltr">01</b><span>2027</span></div>
{tr}
<div class="abs bx a">البداية الصح توفر عليك وقت وفلوس. ولو تبي أحد يرتب معك الخطة ويطلع لك الخيارات المناسبة لميزانيتك، فريق ليفانا جاهز.</div>
<div class="abs cta a"><span class="pill" style="font-size:26px;padding:10px 28px">راسلنا ونرتبها معك</span></div>
<div class="src">{S1}</div>''')

# ---------- POST B (19:30): is your new home safe? ----------
# b1: headline centred, big cut-away house drawing with detectors / extinguisher / exit arrow, initiative line
page('b1.html','''
.k{left:0;right:0;top:205px;text-align:center}
.h{left:0;right:0;top:245px;text-align:center;font:800 64px/1.22 TJ,MS}.h span{color:#B99A5B}
.sv{left:40px;top:420px}
.lb{font:500 12px MS;letter-spacing:3px;color:#B99A5B;position:absolute}
.hr{left:90px;right:90px;top:1110px}
.ln{left:90px;right:90px;top:1135px;text-align:center;font:500 25px/1.55 TJ,MS;color:#555}.ln b{color:#111}
''',f'''<div class="abs k"><span class="kick">HOME SAFETY · NEW HOMES</span></div>
<div class="abs h a">قبل ما تسكن بيتك الجديد<br><span>تأكد إنه آمن</span></div>
<div class="abs sv">{_svg(1000,660,safe_house(1000,660))}</div>
<div class="lb" style="left:300px;top:632px">SMOKE DETECTOR</div>
<div class="lb" style="left:508px;top:1034px">EXTINGUISHER</div>
<div class="lb" style="left:330px;top:820px">EXIT ROUTE</div>
<div class="abs hl hr"></div>
<div class="abs ln a">الدفاع المدني ومركز أبوظبي العقاري أطلقوا مبادرة <b>{N('My Home is Safe')}</b> لتدريب الأسر على سلامة البيت عند استلام بيوتها الجديدة</div>
<div class="src">{S2}</div>''')

# b2: 2x3 bordered tiles, each with a small gold icon drawn in SVG, Arabic title + EN label; tile 6 filled gold
def ic(k):
    if k==0: return _svg(90,70,smoke_detector(45,26,36,False))
    if k==1: return _svg(90,90,extinguisher(40,88,86))
    if k==2: return _svg(90,80,f'<rect x="10" y="20" width="70" height="52" rx="10" fill="#fff" stroke-width="2.4"/><path d="M32 20 v-10 h26 v10" stroke-width="2.4"/>'+plus(45,46,13,6,G,0,'none'))
    if k==3: return _svg(90,80,'<rect x="20" y="6" width="44" height="70" stroke-width="2.4"/><circle cx="55" cy="42" r="3.5" fill="#B99A5B" stroke="none"/><path d="M4 70 C20 50 30 60 40 46" stroke-dasharray="5 5" stroke-width="2.2"/><path d="M86 40 h-16 m6 -6 l-6 6 l6 6" stroke-width="2.4"/>')
    if k==4: return _svg(90,80,'<rect x="10" y="40" width="70" height="34" rx="4" fill="#fff" stroke-width="2.4"/><circle cx="32" cy="34" r="8" stroke-width="2.2"/><circle cx="58" cy="34" r="8" stroke-width="2.2"/><path d="M45 6 l-10 16 h12 l-8 14" stroke-width="2.4"/>')
    return _svg(90,80,'<path d="M45 8 L74 20 V40 C74 58 60 70 45 76 C30 70 16 58 16 40 V20 Z" fill="#fff" stroke="#fff" stroke-width="2.4"/><path d="M32 42 l9 9 l18 -18" stroke="#B99A5B" stroke-width="3.4"/>')
tl=[('كاشف دخان شغّال','جرّبه كل شهر وبدّل البطارية','SMOKE DETECTOR'),('طفاية حريق','وتعرف كيف تستخدمها صح','FIRE EXTINGUISHER'),('شنطة إسعافات أولية','في مكان يعرفه الكل','FIRST AID KIT'),
    ('خطة إخلاء للبيت','طريق طلعة واضح، والكل يعرفه','EVACUATION PLAN'),('المطبخ والكهرباء','لا تحمّل الأفياش ولا تترك الطبخ','KITCHEN & ELECTRICAL'),('سلامة الأطفال','أغطية للأفياش وأدوية بعيد عنهم','CHILD SAFETY')]
cells=''.join(f'''<div class="abs tl a{' fl' if i==5 else ''}" style="right:{90+(i%3)*305}px;top:{400+(i//3)*350}px"><div class="ic">{ic(i)}</div><b>{a}</b><span>{b}</span><i>{e}</i></div>''' for i,(a,b,e) in enumerate(tl))
page('b2.html',H+'''
.h{font-size:58px}
.tl{width:285px;height:330px;border:1.5px solid #D9C7A0;border-radius:6px;text-align:center;padding:26px 18px}
.tl .ic{height:96px;display:flex;align-items:center;justify-content:center}
.tl b{display:block;font:800 26px TJ,MS;margin-top:14px}.tl span{display:block;font:500 20px/1.45 TJ,MS;color:#666;margin-top:8px}.tl i{display:block;font:500 10px MS;letter-spacing:2.5px;color:#B99A5B;font-style:normal;margin-top:10px}
.tl.fl{background:#B99A5B;border-color:#B99A5B}.tl.fl b,.tl.fl span,.tl.fl i{color:#fff}
.nt{left:90px;right:90px;top:1125px;text-align:right;font:500 21px/1.5 TJ,MS;color:#888}
.cta{left:90px;top:1185px}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · 6 ESSENTIALS</span></div>
<div class="abs h a">بيت آمن<br><span>في 6 نقاط</span></div>
{cells}
<div class="abs nt a">مأخوذة من مواضيع التدريب في المبادرة · إرشادات عامة</div>
<div class="abs cta a"><span class="pill" style="font-size:24px">احفظ البوست وشاركه أهلك</span></div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
# s1 good morning: fireworks over the skyline, last Tuesday of 2026
page('s1.html',SC+'''.sv{left:0;top:330px}
.t{left:0;right:0;top:1280px;text-align:center}.t b{display:block;font:800 92px/1.2 TJ}.t b span{color:#B99A5B}.t i{display:block;font:500 32px CG;font-style:italic;color:#888;margin-top:10px}
.dy{left:0;right:0;top:1580px;text-align:center;font:500 34px TJ,MS;color:#555}
''',f'''<div class="abs sv">{new_year_scene(1080,900)}</div>
<div class="abs t a"><b>صباح الخير<br><span>آخر ثلاثاء في 2026</span></b><i>Good morning · Happy Tuesday</i></div>
<div class="abs dy a">خلّص سنتك قوي، والجاية أحلى 🤍</div>''',story=True)

# s2 word of the day DOWN PAYMENT: coin jar filling, word top-left aligned, meaning in a gold-bar box
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:110px;top:320px}
.wd{left:110px;top:370px;text-align:left}.wd b{display:block;font:300 76px/1.1 MS;letter-spacing:5px}.wd span{display:block;font:800 74px TJ;color:#B99A5B;margin-top:10px;direction:rtl;text-align:left}.wd i{display:block;font:500 28px CG;font-style:italic;color:#999;margin-top:6px}
.df{left:110px;right:110px;top:1350px;text-align:right;font:500 36px/1.6 TJ,MS;border-right:4px solid #B99A5B;padding-right:28px}
.ex{left:110px;right:110px;top:1600px;text-align:right;font:500 27px/1.6 TJ,MS;color:#555;background:#FAF6EE;padding:20px 26px}.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs wd"><b>DOWN<br>PAYMENT</b><span>الدفعة الأولى</span><i>/ˈdaʊn ˌpeɪ-mənt/ · noun</i></div>
<div class="abs sv">{_svg(1080,1920,coin_jar(700,1260,380,460,.55)+'<path d="M420 1262 H980" stroke-width="2.4"/>')}</div>
<div class="abs df a">المبلغ اللي تدفعه من جيبك وقت الشراء، والباقي يموّله البنك</div>
<div class="abs ex a"><b>مثال:</b> جهّز الدفعة الأولى ورسوم الشراء مع بعض قبل ما تبدأ تدوّر</div>''',story=True)

# s3 teaser post A (12:30): road with milestones + giant 2027
page('s3.html',SC+'''.sv{left:40px;top:640px}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1380px;text-align:center}.n b{display:block;font:300 190px/1 MS;letter-spacing:-5px}.n i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · 5 STEPS</span></div>
<div class="abs h a">ناوي تشتري بيت<br><span>السنة الجاية؟</span></div>
<div class="abs sv">{_svg(1000,660,road_plan(1000,660))}</div>
<div class="abs n"><b dir="ltr">2027</b><i>YOUR HOME PLAN</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 myth vs fact: two stacked cards, crossed circle vs tick circle, coins between
page('s4.html',SC+'''
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 76px TJ}.h span{color:#B99A5B}
.cd{left:120px;right:120px;border:1.5px solid #D9C7A0;border-radius:8px;padding:70px 50px 50px;text-align:right}
.cd .tb{position:absolute;right:50px;top:-24px;background:#fff;padding:0 16px;font:500 15px MS;letter-spacing:5px;color:#B99A5B}
.cd b{display:block;font:800 44px/1.4 TJ,MS}.cd span{display:block;font:500 30px/1.6 TJ,MS;color:#555;margin-top:14px}
.cd.f{background:#FBF7EE;border-color:#B99A5B}
.mk{position:absolute;left:40px;top:-40px;width:80px;height:80px;border-radius:50%;border:2px solid #B99A5B;background:#fff;font:400 44px/76px MS;text-align:center;color:#B99A5B}
.cd.f .mk{background:#B99A5B;color:#fff}
.vs{left:0;right:0;top:1070px;text-align:center;font:300 40px MS;letter-spacing:8px;color:#D9C7A0}
.nt{left:0;right:0;top:1660px;text-align:center;font:500 26px TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">MYTH VS FACT</span></div>
<div class="abs h a">صح <span>ولا</span> خطأ؟</div>
<div class="abs cd a" style="top:640px"><div class="tb">MYTH</div><div class="mk">×</div><b>لازم تكون عندك قيمة البيت كاملة كاش</b><span>عشان كذا ناس كثير يأجلون الفكرة سنين</span></div>
<div class="abs vs">— —</div>
<div class="abs cd f a" style="top:1180px"><div class="tb" style="background:#FBF7EE">FACT</div><div class="mk">✓</div><b>تدفع الدفعة الأولى والرسوم</b><span>والباقي ممكن يموّله البنك حسب دخلك وأنظمة المصرف المركزي</span></div>
<div class="abs nt a">إرشادات عامة · General guidance</div>''',story=True)

# s5 checklist: five pinned sticky notes staggered left/right with pushpins - year-end home paperwork
notes=[('عقد الإيجار أو توثيق','متى ينتهي؟ جدّد بدري'),('نسخة من سند الملكية','محفوظة وسهل توصل لها'),('إيصالات رسوم الخدمات','مدفوعة وكلها عندك'),('تأمين البيت','تاريخ التجديد'),('فواتير الماء والكهرباء','الحساب باسمك وما عليه متأخرات')]
nt=''.join(f'''<div class="abs sn a" style="{'right:150px' if i%2==0 else 'left:150px'};top:{720+i*190}px;transform:rotate({(-1.6 if i%2 else 1.4)}deg)"><b>{a}</b><span>{b}</span></div>''' for i,(a,b) in enumerate(notes))
pins=''.join(pushpin(630 if i%2==0 else 450,720+i*190-6,0.8) for i in range(5))
page('s5.html',SC+'''
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.sn{width:600px;height:160px;background:#FBF5E6;border:1px solid #E6DAC0;box-shadow:0 6px 0 #F1E7D2;padding:30px 40px;text-align:right}
.sn b{display:block;font:800 34px TJ,MS}.sn span{display:block;font:500 26px TJ,MS;color:#777;margin-top:8px}
.sv{left:0;top:0}
.ft{left:0;right:0;top:1700px;text-align:center;font:500 28px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · YEAR END</span></div>
<div class="abs h a">قبل ما تخلص السنة<br><span>رتّب أوراق بيتك</span></div>
{nt}
<div class="abs sv">{_svg(1080,1920,pins)}</div>
<div class="abs ft a">إرشادات عامة · احفظها 🤍</div>''',story=True)

# s6 teaser post B (19:30): giant smoke detector from below + headline + pill
page('s6.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1380px;text-align:center}.n b{display:block;font:300 200px/1 MS;letter-spacing:-5px}.n i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · HOME SAFETY</span></div>
<div class="abs h a">بيتك الجديد<br><span>آمن فعلاً؟</span></div>
<div class="abs sv">{_svg(1080,1920,smoke_detector(540,900,300,True))}</div>
<div class="abs n"><b dir="ltr">6</b><i>ESSENTIALS FOR EVERY HOME</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
