from v4 import *
from art import _svg, _cone
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Abu Dhabi Media Office · The National · Gulf News · Khaleej Times, 8 Dec 2026 · Illustrative drawing'

# ---------- A1: cover. gallery picture frame on a nail with the Guggenheim drawing inside + wall label ----------
page('a1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:415px;font:500 30px CG;font-style:italic;color:#888}
.fr{left:0;top:470px}
.in{left:172px;top:612px;width:736px;height:408px;overflow:hidden}
.in svg{position:absolute;left:-90px;top:-60px}
.lb{left:330px;top:1092px;width:420px;border-left:4px solid #B99A5B;padding:10px 0 10px 22px}
.lb b{display:block;font:600 17px MS;letter-spacing:4px}
.lb i{display:block;font:500 20px CG;font-style:italic;color:#888;margin-top:4px}
.lb s{display:block;text-decoration:none;font:500 14px MS;letter-spacing:3px;color:#B99A5B;margin-top:6px}
.dt{left:90px;top:220px;font:300 70px/1 MS;letter-spacing:-1px}
.dl{left:94px;top:300px;font:500 14px MS;letter-spacing:4px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">NEWS · SAADIYAT ISLAND</span></div>
<div class="abs dt">11.12</div><div class="abs dl">OPENS TODAY</div>
<div class="abs h a">جوجنهايم أبوظبي<br><span>يفتح أبوابه للجمهور اليوم</span></div>
<div class="abs en">Guggenheim Abu Dhabi opens to the public today</div>
<div class="abs fr">{_svg(1080,640,spotlight(540,0,560,200)+picture_frame(150,120,780,452))}</div>
<div class="abs in">{guggenheim_scene(920,520)}</div>
<div class="abs lb"><b>GUGGENHEIM ABU DHABI</b><i>Frank Gehry, architect</i><s>SAADIYAT CULTURAL DISTRICT</s></div>
<div class="src">{SRC}</div>''')

# ---------- A2: three cones as "bars" with the key numbers above the rims ----------
page('a2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.cb{left:90px;top:540px}
.v{position:absolute;width:300px;text-align:center}
.v b{display:block;font:300 92px/1 MS}
.v i{display:block;font:500 14px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.v p{font:700 26px TJ,MS;margin-top:6px}
.ar{left:90px;right:90px;top:1150px;border-top:1px solid #E6DAC0;padding-top:26px;display:flex;justify-content:space-between;align-items:center}
.ar b{font:300 64px/1 MS}.ar em{display:block;font:500 14px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.ar p{font:700 28px/1.45 TJ,MS;text-align:right;width:520px}
''',f'''<div class="abs k"><span class="kick">BY THE NUMBERS</span></div>
<div class="abs h a">المتحف <span>بالأرقام</span></div>
<div class="abs en">Inside Frank Gehry's museum</div>
<div class="v" style="left:90px;top:410px"><b>28</b><i>GALLERIES</i><p class="a">قاعة عرض داخلية</p></div>
<div class="v" style="left:390px;top:410px"><b>10</b><i>CONES</i><p class="a">مخروط معماري ضخم</p></div>
<div class="v" style="left:690px;top:410px"><b>70</b><i>AED · TICKET</i><p class="a">درهم الدخول العام</p></div>
<div class="abs cb">{cone_bars(900,600,(0.62,0.7,0.62))}</div>
<div class="abs ar"><div><b>500+</b><em>ARTISTS · 80+ COUNTRIES</em></div><p class="a">أعمال لأكثر من {N("500")} فنان من أكثر من {N("80")} دولة، من الستينات لليوم</p></div>
<div class="src">{SRC}</div>''')

# ---------- A3: visit guide: hours rows + free-entry chips + district list + CTA ----------
H=[('الإثنين – الخميس','MON – THU','10:00 – 18:30'),('الجمعة – الأحد','FRI – SUN','10:00 – 22:00')]
hr=''.join(f'<div class="hr"><span class="t">{t}</span><span class="d a">{a}<i>{e}</i></span></div>' for a,e,t in H)
F=['تحت 18 سنة','60 سنة وفوق','أصحاب الهمم']
ch=''.join(f'<span class="ch a">{f}</span>' for f in F)
page('a3.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:330px;font:500 28px CG;font-style:italic;color:#888}
.hs{left:90px;right:90px;top:420px}
.hr{display:flex;justify-content:space-between;align-items:center;height:120px;border-bottom:1px solid #E6DAC0}
.hr .t{font:300 58px MS;direction:ltr}
.hr .d{font:700 32px TJ;text-align:right}.hr .d i{display:block;font:500 14px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;direction:ltr;text-align:right}
.note{right:90px;top:675px;font:500 22px TJ,MS;color:#888}
.fe{right:90px;left:90px;top:740px;text-align:right}
.fe p{font:800 32px TJ,MS}.fe p span{color:#B99A5B}
.chs{display:flex;flex-direction:row-reverse;gap:16px;margin-top:20px}
.ch{border:2px solid #B99A5B;border-radius:40px;padding:10px 28px;font:700 26px TJ}
.ds{left:90px;right:90px;top:930px;border:1.5px solid #D9C7A0;padding:34px 36px 26px;text-align:right}
.ds b{position:absolute;top:-14px;right:36px;background:#fff;padding:0 14px;font:600 15px MS;letter-spacing:4px;color:#B99A5B}
.ds p{font:600 28px/1.7 TJ,MS;color:#333}
.cta{left:90px;top:1150px}
''',f'''<div class="abs k"><span class="kick">PLAN YOUR VISIT</span></div>
<div class="abs h a">قبل ما <span>تزوره</span></div>
<div class="abs en">Hours, tickets and free entry</div>
<div class="abs hs">{hr}</div>
<div class="abs note a">آخر دخول قبل الإغلاق بساعة</div>
<div class="abs fe a"><p>الدخول العام {N("70")} درهم، و<span>مجاني</span> لـ:</p><div class="chs">{ch}</div></div>
<div class="abs ds a"><b>SAADIYAT CULTURAL DISTRICT</b><p>ينضم إلى اللوفر أبوظبي، متحف زايد الوطني، متحف التاريخ الطبيعي أبوظبي، وتيم لاب فينومينا أبوظبي</p></div>
<div class="abs cta"><span class="pill">احفظ البوست لزيارتك</span></div>
<div class="src">{SRC}</div>''')

# ---------- B1 (19:30 single): a gallery wall of four hanging frames = four checks ----------
C=[('01','زورها وقت الذروة','ويكند ومساء: الزحمة، المواقف، والأصوات.','VISIT AT PEAK HOURS'),
   ('02','اسأل عن رسوم الخدمات','وش تشمل، وكم زادت آخر سنتين.','SERVICE CHARGES'),
   ('03','الإيجار القصير مسموح؟','تأكد من قواعد المبنى وتصاريح بيوت العطلات قبل ما تحسبها دخل.','SHORT-STAY RULES'),
   ('04','وش بينبني حواليك؟','الإطلالة اليوم ممكن تتغير، شوف المخطط والمشاريع الجاية.','FUTURE DEVELOPMENT')]
pos=[(560,430),(90,430),(560,820),(90,820)]
fr=''.join(picture_frame(x,y,430,330,nail=True,drop=46) for x,y in pos)
tx=''.join(f'<div class="cf a" style="left:{x+46}px;top:{y+40}px"><b>{n}</b><p>{t}</p><s>{d}</s><i>{e}</i></div>' for (x,y),(n,t,d,e) in zip(pos,C))
page('b1.html','''
.k{right:90px;top:200px}
.h{right:90px;top:236px;text-align:right;font:800 54px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:315px;font:500 26px CG;font-style:italic;color:#888}
.wall{left:0;top:0}
.cf{position:absolute;width:336px;text-align:right}
.cf b{position:absolute;left:4px;top:-4px;font:300 54px/1 MS;color:#D9C7A0}
.cf p{font:800 29px/1.3 TJ,MS;padding-left:92px;min-height:78px;display:flex;align-items:center;justify-content:flex-end}
.cf s{display:block;text-decoration:none;font:500 23px/1.5 TJ,MS;color:#555;margin-top:10px}
.cf i{position:absolute;left:4px;top:222px;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;direction:ltr}
.nt{left:90px;top:1192px;font:500 20px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">BUYING NEAR A LANDMARK</span></div>
<div class="abs h a">ناوي تشتري جنب <span>معلم سياحي؟</span></div>
<div class="abs en">Four checks before you buy next to an attraction</div>
<div class="abs wall">{_svg(1080,1350,fr)}</div>
{tx}
<div class="abs nt a">إرشاد عام وليس استشارة · Livana</div>''')

# ================= STORIES =================
# S1 Jumu'ah: arched mashrabiya lattice window + crescent above + dua
page('s1.html',SC+'''
.w{left:0;top:0}
.h{left:0;right:0;top:1290px;text-align:center;font:800 100px TJ,MS;color:#B99A5B}
.en{left:0;right:0;top:1425px;text-align:center;font:500 36px CG;font-style:italic;color:#888}
.d{left:130px;right:130px;top:1505px;text-align:center;font:500 38px/1.6 TJ,MS;color:#333}
''',f'''<div class="abs w">{_svg(1080,1920,mashrabiya(270,470,540,700,90)+crescent(540,330,52)+star4(630,300,14)+star4(450,360,10)+star4(700,380,8))}</div>
<div class="abs h a">جمعة مباركة</div>
<div class="abs en">Jumu'ah Mubarak</div>
<div class="abs d a">اللهم اجعل هذه الجمعة نورًا لقلوبنا<br>وبركةً في أيامنا</div>''',story=True)

# S2 word of the day AMENITIES on a museum wall label under a spotlight
page('s2.html',SC+'''
.k{right:90px;top:300px}
.hh{right:90px;top:345px;font:800 70px TJ,MS}
.sp{left:0;top:470px}
.lbl{left:150px;right:150px;top:760px;height:520px;border:2px solid #B99A5B;background:#fff;padding:60px 60px 0 80px}
.lbl:before{content:"";position:absolute;left:36px;top:60px;bottom:60px;width:5px;background:#B99A5B}
.w{font:300 96px/1 MS;letter-spacing:8px}
.ph{font:500 22px MS;letter-spacing:6px;color:#B99A5B;margin-top:22px}
.ar{font:800 60px TJ;color:#111;margin-top:40px;text-align:right}
.mn{font:500 32px/1.6 TJ,MS;color:#444;text-align:right;margin-top:10px}
.ex{left:150px;right:150px;top:1350px;background:#FAF6EE;padding:28px 36px;text-align:right;font:500 30px/1.6 TJ,MS;color:#444}
.ex b{display:block;font:600 16px MS;letter-spacing:4px;color:#B99A5B;margin-bottom:8px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs hh a">كلمة اليوم</div>
<div class="abs sp">{_svg(1080,320,spotlight(540,0,700,300))}</div>
<div class="abs lbl"><div class="w">AMENITIES</div><div class="ph">/ə-ˈme-nə-tēz/ · NOUN</div><div class="ar a">المرافق</div><div class="mn a">كل اللي يخدم السكان حول العقار: مسابح، حدائق، مدارس، متاحف، ممشى، ومحلات.</div></div>
<div class="abs ex a"><b>EXAMPLE</b>قرب المرافق الثقافية مثل متاحف السعديات من نقاط قوة المنطقة.</div>''',story=True)

# S3 teaser post 1 (12:30): small framed drawing + big "OPEN" + pill
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 84px/1.3 TJ,MS}.h span{color:#B99A5B}
.fr{left:0;top:640px}
.in{left:212px;top:782px;width:656px;height:478px;overflow:hidden}
.in svg{position:absolute;left:-100px;top:-30px}
.op{left:0;right:0;top:1330px;text-align:center;font:300 120px/1 MS;letter-spacing:22px;padding-left:22px}
.ol{left:0;right:0;top:1470px;text-align:center;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
.c{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · 11 DEC</span></div>
<div class="abs h a">جوجنهايم أبوظبي<br><span>يفتح اليوم</span></div>
<div class="abs fr">{_svg(1080,700,picture_frame(190,120,700,522))}</div>
<div class="abs in">{guggenheim_scene(860,540)}</div>
<div class="abs op">OPEN</div>
<div class="abs ol">SAADIYAT CULTURAL DISTRICT</div>
<div class="abs c"><span class="pill" style="font-size:32px;padding:12px 34px">كل التفاصيل في البوست الجديد</span></div>''',story=True)

# S4 did you know: giant 5 + museum row on a shelf line + list
M=[('اللوفر أبوظبي','LOUVRE ABU DHABI'),('متحف زايد الوطني','ZAYED NATIONAL MUSEUM'),('متحف التاريخ الطبيعي','NATURAL HISTORY MUSEUM'),('تيم لاب فينومينا','TEAMLAB PHENOMENA'),('جوجنهايم أبوظبي','GUGGENHEIM ABU DHABI')]
ml=''.join(f'<div class="m"><span class="dt{" on" if i==4 else ""}"></span><p class="a">{a}</p><i>{e}</i></div>' for i,(a,e) in enumerate(M))
page('s4.html',SC+'''
.k{right:90px;top:300px}
.hh{right:90px;top:345px;font:800 64px TJ,MS}
.n{left:80px;top:250px;font:300 300px/1 MS;color:#B99A5B}
.t{right:90px;left:400px;top:460px;text-align:right;font:700 40px/1.5 TJ,MS}
.r{left:40px;top:700px}
.ms{left:120px;right:120px;top:1060px}
.m{display:flex;flex-direction:row-reverse;align-items:center;gap:24px;height:104px;border-bottom:1px solid #EFE6D3}
.dt{width:22px;height:22px;border:2.5px solid #B99A5B;border-radius:50%;flex:none}.dt.on{background:#B99A5B}
.m p{font:700 36px TJ,MS}.m i{margin-right:auto;font:500 14px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.s{left:0;right:0;top:1640px;text-align:center;font:400 18px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs hh a">تدري؟</div>
<div class="abs n">5</div>
<div class="abs t a">متاحف عالمية صارت في منطقة السعديات الثقافية، وآخرها جوجنهايم</div>
<div class="abs r">{museum_row(1000,300)}</div>
<div class="abs ms">{ml}</div>
<div class="abs s">Source: The National · Khaleej Times · Gulf News · Illustrative drawing</div>''',story=True)

# S5 checklist on an artist easel canvas
Q=['الزحمة والمواقف','الهدوء والإضاءة بالليل','المدارس والسوبرماركت','المشي للشاطئ والممشى']
li=''.join(f'<div class="li"><span class="bx"></span><p class="a">{q}</p></div>' for q in Q)
page('s5.html',SC+'''
.e{left:0;top:330px}
.k{left:0;right:0;top:470px;text-align:center}
.h{left:200px;right:200px;top:510px;text-align:center;font:800 52px/1.35 TJ}.h span{color:#B99A5B}
.ls{position:absolute;left:220px;right:220px;top:690px}
.li{display:flex;flex-direction:row-reverse;align-items:center;gap:20px;height:104px;border-bottom:1px solid #EFE6D3}
.bx{width:36px;height:36px;border:2.5px solid #B99A5B;border-radius:6px;flex:none}
.li p{font:600 32px TJ,MS;text-align:right}
.nt{left:0;right:0;top:1640px;text-align:center;font:500 26px TJ;color:#999}
''',f'''<div class="abs e">{_svg(1080,1300,easel(540,1290,1250,700,700))}</div>
<div class="abs k"><span class="kick">WEEKEND CHECKLIST</span></div>
<div class="abs h a">رايح تشوف منطقة<br>في <span>الويكند؟</span> شيّك على:</div>
<div class="ls">{li}</div>
<div class="abs nt a">زور مرتين: نهار وليل</div>''',story=True)

# S6 teaser post 2 (19:30): four small hanging frames with numbers
sm=''.join(picture_frame(x,y,330,250) for x,y in [(560,820),(190,820),(560,1230),(190,1230)])
nums=''.join(f'<div class="nm" style="left:{x}px;top:{y}px">{n}</div>' for x,y,n in [(560,895,'01'),(190,895,'02'),(560,1305,'03'),(190,1305,'04')])
page('s6.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:90px;right:90px;top:350px;text-align:center;font:800 76px/1.35 TJ}.h span{color:#B99A5B}
.wl{left:0;top:0}
.nm{position:absolute;width:330px;text-align:center;font:300 86px/1 MS;color:#B99A5B}
.c{left:0;right:0;top:1580px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · NOW</span></div>
<div class="abs h a">تشتري جنب<br><span>معلم سياحي؟</span></div>
<div class="abs wl">{_svg(1080,1920,sm)}</div>
{nums}
<div class="abs c"><span class="pill a" style="font-size:32px;padding:12px 34px">{N("4")} أشياء تفحصها قبل الشراء</span></div>''',story=True)
