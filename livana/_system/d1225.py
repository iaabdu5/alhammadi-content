from v4 import *
from art import _svg
from art import *
import re
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
def num(s): return re.sub(r'[0-9][0-9,]*\+?',lambda m:N(m.group(0)),s)
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
KC='.k{left:0;right:0;top:300px;text-align:center}.h{left:0;right:0;top:345px;text-align:center;font:800 82px/1.28 TJ,MS}.h span{color:#B99A5B}.cta{left:0;right:0;top:1620px;text-align:center}'
S1='Source: Abu Dhabi Media Office / Abu Dhabi Housing Authority, 22 Dec 2026 · Gulf News'
S2='Source: Abu Dhabi Media Office, 24 Dec 2026 · Khaleej Times'

# A1 cover: three adjacent plots top view, areas above each, big thin total
W=900; X0=90; AR=(900,720,720)
lab=''; cx=X0
for i,a in enumerate(AR):
    pw=W*a/sum(AR)
    who=['الأب','الابن الأول','الابن الثاني'][i]
    lab+=f'<div class="abs pl" style="left:{cx}px;width:{pw}px;top:{670 if i else 660}px"><b {"class=g" if i==0 else ""}>{a}<small> m²</small></b><span class="a">{who}</span></div>'
    cx+=pw
page('a1.html','''
.k{right:90px;top:215px}.h{right:90px;top:250px;text-align:right;font:800 78px/1.2 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:452px;font:500 28px CG;font-style:italic;color:#888}
.tt{left:90px;top:225px;font:300 104px/1 MS;letter-spacing:-3px}.tt small{font-size:40px;letter-spacing:0}
.tl{left:96px;top:340px;font:500 13px MS;letter-spacing:5px;color:#B99A5B}
.sv{left:0;top:0}
.pl{text-align:center}.pl b{display:block;font:300 52px/1 MS}.pl b small{font-size:22px}.pl b.g{color:#B99A5B;font-size:60px}.pl span{display:block;font:700 22px TJ;color:#777;margin-top:6px}
.nt{left:90px;right:90px;top:1110px;text-align:right;font:500 27px/1.6 TJ,MS;color:#444;border-top:1.5px solid #E6DAC0;padding-top:20px}.nt b{color:#111}
''',f'''<div class="abs k"><span class="kick">FAMILY LAND GRANT · NEW</span></div>
<div class="abs h a">أرض للأب<br><span>وجنبه عياله</span></div>
<div class="abs en">Three adjacent plots for one family</div>
<div class="abs tt">2,340<small> m²</small></div><div class="abs tl">TOTAL · 3 PLOTS SIDE BY SIDE</div>
{lab}
<div class="abs sv">{_svg(1080,1350,family_plots(X0,790,W,220))}</div>
<div class="abs nt a"><b>منحة الأرض السكنية العائلية</b> من هيئة أبوظبي للإسكان: {N('3')} قطع سكنية متجاورة، وكل واحد يبني بيته المستقل</div>
<div class="src">{S1}</div>''')

# A2 eligibility: family-tree diagram (father node + two son rings with age) + condition rows
tree='<path d="M540 520 V600 M300 600 H780 M300 600 V650 M780 600 V650" stroke-width="2"/>'
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.fa{left:430px;top:320px;width:220px;height:200px;border:2px solid #B99A5B;border-radius:110px 110px 14px 14px;background:#F6EEDB;text-align:center;padding-top:56px}
.fa b{display:block;font:800 40px TJ}.fa i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.sn{width:250px;height:250px;border-radius:50%;border:2px solid #B99A5B;text-align:center;padding-top:42px;background:#fff}
.sn:after{content:"";position:absolute;inset:10px;border-radius:50%;border:1px solid #D9C7A0}
.sn b{display:block;font:300 92px/1 MS}.sn b small{font-size:44px;color:#B99A5B}.sn span{display:block;font:700 24px TJ;margin-top:6px}.sn i{display:block;font:500 12px MS;letter-spacing:3px;color:#999;font-style:normal;margin-top:4px}
.rw{left:90px;right:90px;text-align:right;border-top:1.5px solid #E6DAC0;padding:20px 0 0 0;font:700 28px/1.45 TJ,MS}
.rw em{font-style:normal;display:inline-block;width:40px;height:40px;border-radius:50%;background:#B99A5B;color:#fff;font:600 20px/40px MS;text-align:center;margin-left:16px;vertical-align:top}
.rw .ds{display:block;font:500 22px/1.5 TJ,MS;color:#777;margin-right:56px}
''',f'''<div class="abs k"><span class="kick">WHO CAN APPLY</span></div>
<div class="abs h a">مين يقدر<br><span>يقدّم؟</span></div>
<div class="abs sv">{_svg(1080,1350,tree)}</div>
<div class="abs fa a"><b>الأب</b><i>FATHER</i></div>
<div class="abs sn a" style="left:655px;top:650px"><b dir="ltr">15<small>+</small></b><span>الابن الأول</span><i>FIRST SON</i></div>
<div class="abs sn a" style="left:175px;top:650px"><b dir="ltr">10<small>+</small></b><span>الابن الثاني</span><i>SECOND SON</i></div>
<div class="abs rw a" style="top:950px"><em>1</em>المرحلة الأولى للآباء اللي عندهم ولدين على الأقل<span class="ds">عمر الأول {N('15')} سنة فما فوق، والثاني {N('10')} سنوات فما فوق</span></div>
<div class="abs rw a" style="top:1070px"><em>2</em>ابن وبنت؟ ممكن يُقبل الطلب<span class="ds">إذا البنت تنطبق عليها شروط منحة الأرض السكنية</span></div>
<div class="abs rw a" style="top:1190px;border-bottom:0"><em>3</em>الهيئة ممكن تراجع شرط عمر الابن الثاني</div>
<div class="src">{S1}</div>''')

# A3 timeline (RTL, 3 years on a rail) + ownership notes + pill
steps=[('ديسمبر 2026','الإعلان عن الخدمة','ANNOUNCED'),('2027','موعد التفعيل وإجراءات التقديم','APPLICATIONS'),('2028','بداية توزيع الأراضي في المشاريع','DISTRIBUTION')]
tl=''
for i,(y,t,e) in enumerate(steps):
    x=810-i*315
    tl+=f'<div class="abs st a" style="left:{x-130}px"><div class="dot {"f" if i==2 else ""}"></div><b>{num(y)}</b><p>{t}</p><i>{e}</i></div>'
notes=[('أرض الأب تُسجَّل منحة باسمه','وهو اللي يحدد أي قطعة لأي واحد من عياله'),('العيال لهم حق انتفاع','لين يتزوجون أو يوصلون لسن الاستحقاق، وبعدها تطلع لهم سندات الملكية'),('للسكن فقط','وكل واحد يقدر يطلب قرض بناء مسكن إذا انطبقت عليه الشروط')]
nr=''.join(f'<div class="abs nr a" style="top:{755+i*130}px"><em>0{i+1}</em><b>{a}</b><span>{num(b)}</span></div>' for i,(a,b) in enumerate(notes))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.rail{left:150px;right:150px;top:452px;height:2px;background:#D9C7A0}
.st{top:430px;width:260px;text-align:center}.st .dot{width:46px;height:46px;border-radius:50%;border:2px solid #B99A5B;background:#fff;margin:0 auto 18px}.st .dot.f{background:#B99A5B}
.st b{display:block;font:300 44px/1.1 MS}.st p{font:700 24px/1.4 TJ,MS;margin-top:8px}.st i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px}
.sub{right:90px;top:690px;font:500 13px MS;letter-spacing:5px;color:#B99A5B}
.nr{left:90px;right:90px;text-align:right;padding-right:96px;border-top:1.5px solid #E6DAC0;padding-top:20px}
.nr em{position:absolute;right:0;top:16px;font:300 52px/1 MS;color:#B99A5B;font-style:normal}
.nr b{display:block;font:800 30px TJ,MS}.nr span{display:block;font:500 23px/1.5 TJ,MS;color:#666;margin-top:4px}
.ft{left:90px;right:90px;top:1150px;text-align:center;font:500 21px TJ,MS;color:#888}
.cta{left:0;right:0;top:1200px;text-align:center}
''',f'''<div class="abs k"><span class="kick">TIMELINE & OWNERSHIP</span></div>
<div class="abs h a">متى؟<br><span>وكيف تكون الملكية؟</span></div>
<div class="abs rail"></div>{tl}
<div class="abs sub">HOW OWNERSHIP WORKS</div>{nr}
<div class="abs ft a">التوزيع حسب جاهزية الأراضي · التفاصيل الرسمية تُعلن عبر قنوات هيئة أبوظبي للإسكان</div>
<div class="abs cta"><span class="pill a">شارك البوست مع أهلك</span></div>
<div class="src">{S1}</div>''')

# B1 (19:30 single): org chart of the new Urban Planning Council + 3 duties
mem=''.join(f'<circle cx="{300+i*96}" cy="785" r="30" fill="#fff" stroke-width="2"/><circle cx="{300+i*96}" cy="785" r="9" fill="#D9C7A0" stroke="none"/>' for i in range(6))
org=f'<path d="M540 525 V590 M540 680 V715 M300 715 H780" stroke-width="2"/>'+''.join(f'<path d="M{300+i*96} 715 V755" stroke-width="2"/>' for i in range(6))+mem
duties=[('المخطط العمراني','يعتمد استراتيجية التخطيط وأولوياته والمخطط العمراني الاستراتيجي للإمارة','MASTER PLAN'),('الأراضي','يعتمد معايير وضوابط استخدام الأراضي وتخصيصها وإعادة تخصيصها','LAND USE'),('المتابعة','يشرف على التنفيذ ويتابع أداء قطاع التخطيط العمراني','PERFORMANCE')]
dc=''.join(f'<div class="abs du a" style="left:{90+(2-i)*306}px"><i>{e}</i><b>{t}</b><p>{d}</p></div>' for i,(t,d,e) in enumerate(duties))
page('b1.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.ch{left:220px;top:415px;width:640px;height:110px;background:#B99A5B;color:#fff;border-radius:12px;text-align:center;padding-top:16px}
.ch i{display:block;font:500 12px MS;letter-spacing:4px;font-style:normal;opacity:.85}.ch b{display:block;font:800 27px TJ;white-space:nowrap;margin-top:4px}.ch span{display:block;font:500 19px TJ}
.sg{left:340px;top:590px;width:400px;height:90px;border:2px solid #B99A5B;border-radius:12px;background:#fff;text-align:center;padding-top:12px}
.sg i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}.sg b{display:block;font:800 26px TJ;margin-top:4px}
.mb{left:0;right:0;top:830px;text-align:center;font:700 24px TJ,MS;color:#555}
.du{top:900px;width:286px;border-top:3px solid #B99A5B;padding-top:16px;text-align:right}
.du i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;text-align:left;direction:ltr}.du b{display:block;font:800 30px TJ;margin-top:8px}.du p{font:500 21px/1.5 TJ,MS;color:#666;margin-top:6px}
.nt{left:90px;right:90px;top:1185px;text-align:center;font:700 25px/1.5 TJ,MS;color:#111}.nt span{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">ABU DHABI URBAN PLANNING COUNCIL</span></div>
<div class="abs h a">مجلس جديد يرسم<br><span>مستقبل أبوظبي العمراني</span></div>
<div class="abs sv">{_svg(1080,1350,org)}</div>
<div class="abs ch a"><i>CHAIRMAN</i><b>سمو الشيخ خالد بن محمد بن زايد آل نهيان</b><span>ولي عهد أبوظبي، رئيس المجلس التنفيذي</span></div>
<div class="abs sg a"><i>SECRETARY GENERAL</i><b>معالي محمد علي الشرفاء</b></div>
<div class="abs mb a">إضافة إلى {N("6")} أعضاء · تأسس بمرسوم أميري من رئيس الدولة بصفته حاكم أبوظبي</div>
{dc}
<div class="abs nt a">يعني الجهة اللي تعتمد <span>شكل المناطق واستخدام الأراضي</span> في الإمارة</div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
page('s1.html',SC+'''
.sv{left:0;top:330px}.t{left:0;right:0;top:1180px;text-align:center;font:800 96px/1.2 TJ;color:#B99A5B}
.e{left:0;right:0;top:1320px;text-align:center;font:500 17px MS;letter-spacing:8px;color:#999}
.d{left:130px;right:130px;top:1400px;text-align:center;font:500 38px/1.7 TJ}
''',f'''<div class="abs sv">{_svg(1080,820,mabkhara(540,800,1.5)+crescent(810,170,60)+star4(260,200,18)+star4(330,320,10)+star4(880,380,12)+star4(190,470,9))}</div>
<div class="abs t a">جمعة مباركة</div><div class="abs e">JUMU'AH MUBARAK</div>
<div class="abs d a">اللهم اجمع شمل أهلنا<br>وبارك لنا في بيوتنا وجمعتنا</div>''',story=True)

page('s2.html',SC+'''
.k{left:90px;top:290px}.w{left:90px;right:90px;top:340px;text-align:right;font:800 104px/1.2 TJ}
.en{left:90px;top:360px;font:300 54px MS;letter-spacing:2px}.ph{left:92px;top:430px;font:500 22px MS;letter-spacing:3px;color:#B99A5B}
.bar{left:90px;right:90px;top:500px;height:2px;background:#B99A5B}
.df{left:90px;right:90px;top:540px;text-align:right;font:700 42px/1.55 TJ,MS}
.sv{left:0;top:780px}
.ex{left:90px;right:90px;top:1400px;border:1.5px solid #D9C7A0;border-radius:12px;padding:26px 32px;text-align:right;font:500 30px/1.6 TJ,MS;color:#444}.ex i{display:block;font:500 14px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;text-align:left;margin-bottom:6px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs w a">حق الانتفاع</div>
<div class="abs en">Usufruct</div><div class="abs ph">/ˈjuːzjʊfrʌkt/</div>
<div class="abs bar"></div>
<div class="abs df a">حقك تستخدم العقار وتستفيد منه، بدون ما تكون مالكه</div>
<div class="abs sv">{_svg(1080,600,fruit_tree(540,520,1.05))}</div>
<div class="abs ex a"><i>EXAMPLE</i>في منحة الأرض العائلية، العيال لهم حق انتفاع بأراضيهم لين يتزوجون أو يوصلون لسن الاستحقاق، وبعدها تطلع سندات الملكية</div>''',story=True)

page('s3.html',SC+KC+'''
.sv{left:0;top:760px}.n{left:0;right:0;top:640px;text-align:center;font:300 70px MS;letter-spacing:2px}.n span{color:#B99A5B}
.t{left:0;right:0;top:1250px;text-align:center;font:700 44px/1.5 TJ,MS}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">أرض للأب<br><span>وجنبه عياله</span></div>
<div class="abs n"><span>900</span> · 720 · 720</div>
<div class="abs sv">{_svg(1080,400,family_plots(120,40,840,220))}</div>
<div class="abs t a">منحة جديدة من هيئة أبوظبي للإسكان<br>مين يقدر يقدّم ومتى؟</div>
<div class="abs cta"><span class="pill a">شوف البوست الحين</span></div>''',story=True)

page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}.q{left:0;right:0;top:350px;text-align:center;font:800 60px TJ}
.y{left:0;right:0;top:450px;text-align:center;font:300 230px/1 MS;letter-spacing:-6px;color:#B99A5B}
.yl{left:0;right:0;top:700px;text-align:center;font:800 64px TJ}
.sv{left:0;top:830px}
.d{left:120px;right:120px;top:1290px;text-align:center;font:500 36px/1.65 TJ,MS}
.s{left:0;right:0;top:1640px;text-align:center;font:400 22px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs q a">تدري إن</div>
<div class="abs y">2026</div>
<div class="abs yl a">عام الأسرة في الإمارات؟</div>
<div class="abs sv">{_svg(1080,420,family_houses(190,380,1))}</div>
<div class="abs d a">ومنحة الأرض العائلية الجديدة في أبوظبي جت دعماً لعام الأسرة: الأب وعياله في بيوت متجاورة</div>
<div class="abs s">Source: Abu Dhabi Housing Authority via The National, 22 Dec 2026</div>''',story=True)

items=['تأكد إن استخدام الأرض سكني في خريطة الموقع','راجع اشتراطات البناء والارتدادات المسموحة','لا تبدأ أي شغل قبل رخصة البناء','تأكد من توصيل الخدمات: كهرباء وماي','اختار مكتب استشاري ومقاول معتمدين']
rows=''.join(f'<div class="abs it a" style="top:{720+i*150}px"><em></em><b>0{i+1}</b>{t}</div>' for i,t in enumerate(items))
page('s5.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 76px/1.25 TJ}.h span{color:#B99A5B}
.sv{left:0;top:620px}
.it{left:200px;right:200px;text-align:right;font:700 33px/1.4 TJ,MS;padding-right:120px;min-height:110px}
.it em{position:absolute;right:0;top:4px;width:40px;height:40px;border:2px solid #B99A5B;border-radius:6px;background:#fff}
.it b{position:absolute;right:56px;top:2px;font:300 30px MS;color:#B99A5B}
.s{left:0;right:0;top:1560px;text-align:center;font:400 24px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · قائمة</span></div>
<div class="abs h a">قبل ما تبني<br><span>على أرضك</span></div>
<div class="abs sv">{_svg(1080,920,blueprint(160,40,760,840))}</div>
{rows}
<div class="abs s a">إرشادات عامة · راجع الجهات المختصة لأرضك</div>''',story=True)

page('s6.html',SC+KC+'''
.sv{left:0;top:610px}.t{left:0;right:0;top:1330px;text-align:center;font:700 46px/1.5 TJ,MS}.t b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">NOW · بوست الحين</span></div>
<div class="abs h a">مين يرسم<br><span>شكل أبوظبي؟</span></div>
<div class="abs sv">{_svg(1080,680,street_grid(170,250,740,330)+dividers(560,60,460,20))}</div>
<div class="abs t a"><b>مجلس أبوظبي للتخطيط العمراني</b><br>مجلس جديد، وهذي مهامه</div>
<div class="abs cta"><span class="pill a">شوف البوست</span></div>''',story=True)
