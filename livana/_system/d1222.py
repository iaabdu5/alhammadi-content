from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Aldar Estates announcement, 8 Dec 2026 (Sky News Arabia, Gulf News, Gulf Business) · Drawing is an impression'
S3='General guidance, not legal advice · Livana Real Estate'
KC='.k{left:0;right:0;top:300px;text-align:center}.h{left:0;right:0;top:345px;text-align:center;font:800 82px/1.28 TJ,MS}.h span{color:#B99A5B}.cta{left:0;right:0;top:1620px;text-align:center}'

# A1 cover: robot scene band at bottom, headline right, giant thin 330 left
page('a1.html','''
.k{right:90px;top:215px}.h{right:90px;top:250px;text-align:right;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:445px;text-align:right;font:500 29px CG;font-style:italic;color:#888;width:600px}
.big{left:84px;top:520px;font:300 220px/1 MS;color:#B99A5B;letter-spacing:-8px}
.u{left:92px;top:745px}.u b{font:500 18px MS;letter-spacing:8px}.u span{font:700 30px TJ;color:#555;margin-left:16px}
.p{right:90px;top:560px;width:430px;text-align:right;font:500 30px/1.5 TJ,MS;color:#444}
.sv{left:0;top:800px}
''',f'''<div class="abs k"><span class="kick">ALDAR ESTATES · NEWS</span></div>
<div class="abs h a">صيانة مجتمعك<br><span>صار فيها روبوتات</span></div>
<div class="abs en">Aldar Estates is rolling out the region's largest service-robot fleet</div>
<div class="abs big">330</div><div class="abs u"><b>ROBOTS</b><span class="a">روبوت</span></div>
<div class="abs p a">في {N('35')} من أصول الدار ومجتمعات تديرها في أبوظبي: سكني، تجاري، مدارس ووجهات تسوق</div>
<div class="abs sv">{_svg(1080,500,robot_scene(1080,500))}</div>
<div class="src">{S1}</div>''')

# A2 battery bar 208 / 122 + 2x4 task chips
bw,bx,by,bh=820,110,120,170
f=bw*208/330
sv=(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="26" fill="#fff" stroke-width="3"/><rect x="{bx+bw}" y="{by+50}" width="26" height="70" rx="8" fill="#fff" stroke-width="3"/>'
    f'<rect x="{bx+14}" y="{by+14}" width="{f-20}" height="{bh-28}" rx="16" fill="{G}" stroke="none"/>'
    f'<rect x="{bx+f+6}" y="{by+14}" width="{bw-f-20}" height="{bh-28}" rx="16" stroke="{L}" stroke-dasharray="12 10"/>')
T=[('تنظيف الأرضيات','FLOOR CLEANING'),('تنظيف الواجهات','FAÇADES'),('توصيل الطلبات','DELIVERIES'),('دوريات أمن','SECURITY PATROLS'),('كنس المواقف','CAR PARKS'),('الفحص','INSPECTION'),('استقبال الزوار','CONCIERGE'),('الكنس الخارجي','OUTDOOR SWEEPING')]
ch=''.join(f'<div class="abs c a" style="left:{110+(1-i%2)*440}px;top:{820+(i//2)*96}px"><em></em><div><p>{a}</p><i>{e}</i></div></div>' for i,(a,e) in enumerate(T))
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:330px}
.n1{left:110px;top:395px;font:300 96px/1 MS;letter-spacing:-3px}.l1{left:110px;top:500px;font:700 26px TJ,MS}.l1 i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:6px}
.n2{right:120px;top:395px;font:300 96px/1 MS;letter-spacing:-3px;color:#B99A5B;text-align:right}.l2{right:120px;top:500px;font:700 26px TJ,MS;text-align:right}.l2 i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:6px}
.inbar{left:140px;top:478px;font:600 18px MS;letter-spacing:5px;color:#fff}
.h2{right:90px;top:730px;font:800 38px TJ,MS}
.c{width:420px;display:flex;gap:18px;align-items:center;border-bottom:1px solid #E6DAC0;height:84px}.c em{flex:none;width:16px;height:16px;border-radius:50%;background:#B99A5B}.c p{font:700 28px/1.2 TJ,MS}.c i{font:500 11px MS;letter-spacing:3px;color:#999;font-style:normal}
''',f'''<div class="abs k"><span class="kick">THE ROLLOUT</span></div>
<div class="abs h a">وين وصلوا؟</div>
<div class="abs sv">{_svg(1080,330,sv)}</div>
<div class="abs inbar">RUNNING NOW</div>
<div class="abs n1" style="top:600px">208</div><div class="abs l1 a" style="top:705px">تشتغل الحين<i>ALREADY OPERATING</i></div>
<div class="abs n2" style="top:600px">122</div><div class="abs l2 a" style="top:705px">الربع الأول {N('2027')}<i>Q1 2027</i></div>
<div class="abs h2 a" style="top:800px;display:none"></div>
{ch}
<div class="src">{S1}</div>''')

# A3 five questions about building management, toolbox drawing top-left, big gold numbers right
Q=[('مين يدير المبنى؟','شركة إدارة مرافق، ولا المالك نفسه؟'),('رسوم الخدمات كم، وشو تغطي؟','اطلب التفاصيل لكل قدم مربع وآخر فواتير'),('فيه جمعية ملاك؟','وهل تقدر تشوف ميزانيتها السنوية؟'),('طلب الصيانة كيف يمشي؟','تطبيق، رقم، وكم ياخذ وقت للرد'),('فيه صندوق احتياطي؟','للإصلاحات الكبيرة مثل المصاعد والواجهات')]
qs=''.join(f'<div class="abs q a" style="top:{560+i*112}px"><b>{"0"+str(i+1)}</b><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(Q))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.22 TJ,MS}.h span{color:#B99A5B}
.sv{left:70px;top:170px}svg{overflow:visible}
.q{left:90px;right:90px;display:flex;gap:28px;align-items:center;border-bottom:1px solid #E6DAC0;height:108px}.q b{flex:none;width:96px;font:300 62px/1 MS;color:#B99A5B;text-align:center;direction:ltr}
.q p{font:800 32px/1.25 TJ,MS}.q span{font:500 24px/1.35 TJ,MS;color:#666}
.cta{left:0;right:0;top:1150px;text-align:center}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU BUY</span></div>
<div class="abs h a">5 أسئلة<br><span>عن إدارة المبنى</span><br>قبل لا توقّع</div>
<div class="abs sv">{_svg(400,330,toolbox(40,150,300,170)+wrench(70,100,250,-12))}</div>
{qs}
<div class="abs cta"><span class="pill a">تبي نساعدك تقارن المجتمعات؟ راسلنا</span></div>
<div class="src">{S3}</div>''')

# B1 (19:30 single) getting the deposit back: moving box band + 5 steps with dashed rail
B=[('صوّر الشقة','فيديو لكل غرفة يوم الاستلام ويوم التسليم'),('ارجع لعقدك','مدة الإشعار وشروط الإخلاء مكتوبة فيه'),('صلّح ونظّف','الأضرار البسيطة قبل لا يعاين المالك'),('سكّر الفواتير','الكهرباء والماء والإنترنت، واحتفظ بإثبات السداد'),('سلّم بمحضر','المفاتيح مع ورقة استلام موقّعة من المالك أو الوسيط')]
st=''.join(f'<div class="abs s a" style="top:{600+i*112}px"><b>{i+1}</b><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(B))
page('b1.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.22 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:400px;font:500 27px CG;font-style:italic;color:#888}
.sv{left:40px;top:180px}
.rail{right:131px;top:630px;width:0;height:450px;border-right:2px dashed #D9C7A0}
.s{left:90px;right:100px;display:flex;gap:30px;align-items:center;height:110px}.s b{flex:none;width:64px;height:64px;border-radius:50%;border:2.5px solid #B99A5B;background:#fff;font:400 30px/59px MS;color:#B99A5B;text-align:center}
.s p{font:800 32px/1.25 TJ,MS}.s span{font:500 24px/1.35 TJ,MS;color:#666}
.nt{left:90px;right:90px;top:1190px;text-align:center;font:500 21px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">RENTING · MOVING OUT</span></div>
<div class="abs h a">طالع من الشقة؟<br><span>رجّع تأمينك كامل</span></div>
<div class="abs en">5 steps to get your security deposit back</div>
<div class="abs sv">{_svg(440,440,moving_box(60,200,240,180)+key_ring(370,140,0.8))}</div>
<div class="abs rail"></div>{st}
<div class="abs nt a">التأمين يرجع حسب عقدك وحالة الشقة · إرشادات عامة</div>''',foot=True)

# ---------- STORIES ----------
page('s1.html',SC+'''
.sv{left:0;top:330px}.t{left:0;right:0;top:1130px;text-align:center;font:800 96px TJ,MS}.t span{color:#B99A5B}
.en{left:0;right:0;top:1270px;text-align:center;font:500 40px CG;font-style:italic;color:#888}
.d{left:150px;right:150px;top:1380px;text-align:center;font:500 36px/1.55 TJ,MS;color:#555}
''',f'''<div class="abs sv">{_svg(1080,800,horizon_sunrise(1080,800))}</div>
<div class="abs t a">صباح الخير<br><span>من أبوظبي</span></div>
<div class="abs en" style="top:1390px">Good morning, Abu Dhabi</div>
<div class="abs d a" style="top:1480px">يوم جديد، وفرصة جديدة تقرب فيها من بيتك</div>''',story=True)

page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sv{left:0;top:420px}
.w{left:250px;width:580px;top:942px;text-align:center;font:600 30px/1.3 MS;letter-spacing:5px;color:#fff}
.ph{left:0;right:0;top:1165px;text-align:center;font:500 26px MS;letter-spacing:6px;color:#B99A5B}
.ar{left:0;right:0;top:1220px;text-align:center;font:800 76px TJ,MS}
.d{left:140px;right:140px;top:1350px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,700,DEFS+sun(540,380,330)+toolbox(240,400,600,290)+wrench(760,330,250,-30))}</div>
<div class="abs w" style="top:955px;color:#111">FACILITIES<br>MANAGEMENT</div>
<div class="abs ph">/ FM /</div>
<div class="abs ar a">إدارة المرافق</div>
<div class="abs d a">الشركة اللي تهتم بتشغيل المبنى بعد التسليم: النظافة، الأمن، المصاعد، المكيفات والصيانة اليومية</div>''',story=True)

page('s3.html',SC+KC+'''
.sv{left:0;top:640px}svg{overflow:visible}.n{left:0;right:0;top:1250px;text-align:center;font:300 240px/1 MS;color:#B99A5B;letter-spacing:-8px}
.u{left:0;right:0;top:1495px;text-align:center;font:500 20px MS;letter-spacing:8px}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">مجتمعات أبوظبي<br><span>صار فيها روبوتات</span></div>
<div class="abs sv">{_svg(1080,600,DEFS+sun(540,280,300)+robot(540,560,2.0)+robot_arm(540+148,560-252,2.0,1,'brush')+robot_arm(540-148,560-252,2.0,-1,'box')+'<path d="M80 560 H1000"/>')}</div>
<div class="abs n">330</div><div class="abs u">SERVICE ROBOTS · ALDAR ESTATES</div>
<div class="abs cta"><span class="pill a">شوف البوست</span></div>''',story=True)

# s4 maintenance ticket checklist (ticket card with perforated header)
I=[('صوّر المشكلة','صورة وفيديو قصير'),('اكتب الوقت','متى بدأت بالضبط'),('خذ رقم الطلب','لا تكتفي بمكالمة'),('تابع بالرقم','لو تأخر الرد'),('شيّك مين يدفع','المالك ولا المستأجر حسب العقد')]
li=''.join(f'<div class="abs it a" style="top:{830+i*140}px"><b></b><div><p>{a}</p><span>{d}</span></div></div>' for i,(a,d) in enumerate(I))
page('s4.html',SC+KC+'''
.h{font-size:72px}
.card{left:150px;right:150px;top:600px;height:1080px;border:2.5px solid #B99A5B;border-radius:22px;background:#fff}
.hd{left:150px;right:150px;top:600px;height:170px;border-radius:20px 20px 0 0;background:#FBF5E6;border:2.5px solid #B99A5B;border-bottom:2px dashed #B99A5B}
.hd p{position:absolute;right:40px;top:38px;font:800 44px TJ,MS}.hd i{position:absolute;left:40px;top:52px;font:500 22px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}
.it{left:200px;right:200px;display:flex;gap:28px;align-items:center;border-bottom:1px solid #E6DAC0;height:128px}.it b{flex:none;width:50px;height:50px;border:2.5px solid #B99A5B;border-radius:10px}
.it p{font:800 38px/1.25 TJ,MS}.it span{font:500 28px TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · قائمة</span></div>
<div class="abs h a">قبل لا تتصل<br><span>بالصيانة</span></div>
<div class="abs card"></div><div class="abs hd"><p class="a">طلب صيانة</p><i>TICKET #</i></div>
{li}''',story=True)

# s5 myth vs fact with X / tick circles and a small building
page('s5.html',SC+KC+'''
.h{font-size:70px}
.bx{left:130px;right:130px;border-radius:18px;padding:50px 56px 50px 56px}
.m{top:640px;border:2px dashed #D9C7A0}.f{top:1060px;border:2.5px solid #B99A5B;background:#FBF5E6}
.bx em{position:absolute;left:-30px;top:-30px}.bx i{display:block;font:500 18px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-bottom:14px}
.bx p{font:800 46px/1.4 TJ,MS}.m p{color:#999;text-decoration:line-through;text-decoration-color:#D9C7A0}.f span{display:block;font:500 32px/1.5 TJ,MS;color:#555;margin-top:12px}
.s{left:0;right:0;top:1560px;text-align:center;font:400 22px TJ,MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">MYTH VS FACT</span></div>
<div class="abs h a">رسوم الخدمات<br><span>على مين؟</span></div>
<div class="abs bx m a"><em>{_svg(64,64,'<circle cx="32" cy="32" r="28" fill="#fff" stroke-width="2.5"/><path d="M21 21 L43 43 M43 21 L21 43" stroke-width="3"/>')}</em><i>MYTH · خرافة</i><p>المستأجر يدفع رسوم الخدمات للمبنى</p></div>
<div class="abs bx f a"><em>{_svg(64,64,'<circle cx="32" cy="32" r="28" fill="#B99A5B" stroke="none"/><path d="M19 33 L28 42 L46 23" stroke="#fff" stroke-width="4"/>')}</em><i>FACT · حقيقة</i><p>عادةً يدفعها المالك</p><span>والمستأجر يدفع الإيجار وفواتيره، إلا إذا العقد قال غير كذا</span></div>
<div class="abs s a">إرشادات عامة · اقرأ عقدك دائماً</div>''',story=True)

page('s6.html',SC+KC+'''
.sv{left:0;top:600px}.t{left:0;right:0;top:1440px;text-align:center;font:700 42px/1.5 TJ,MS}
''',f'''<div class="abs k"><span class="kick">TONIGHT · بوست الليلة</span></div>
<div class="abs h a">طالع من الشقة؟<br><span>لا تخسر التأمين</span></div>
<div class="abs sv">{_svg(1080,800,DEFS+sun(540,380,360)+moving_box(250,400,520,340)+key_ring(780,250,1.3)+'<path d="M80 742 H1000"/>')}</div>
<div class="abs t a">5 خطوات قبل لا تسلّم المفاتيح</div>
<div class="abs cta"><span class="pill a">شوف البوست الجديد</span></div>''',story=True)
