from v4 import *
from art import _svg
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Source: Abu Dhabi Law No. 3 of 2015 as amended by Law No. 2 of 2025 · DMT Decision No. 24 of 2025 (Abu Dhabi Media Office) · General guidance, not legal advice'

# ---------- P1: quiz cover, true/false toggles + escrow scene band ----------
page('p1.html','''
.k{right:90px;top:210px}
.h{right:90px;top:250px;text-align:right;font:800 104px/1.15 TJ,MS}.h span{color:#B99A5B}
.sub{right:90px;top:500px;text-align:right;font:600 40px/1.4 TJ,MS;color:#333}
.en{right:90px;top:620px;font:500 28px CG;font-style:italic;color:#888}
.tg{left:84px;top:230px}
.tl{left:84px;top:470px;width:300px;display:flex;justify-content:space-between;font:500 16px MS;letter-spacing:4px;color:#B99A5B;padding:0 14px}
.band{left:0;right:0;top:700px;height:520px;display:flex;justify-content:center;align-items:flex-end}
.l1{left:90px;right:90px;top:700px}.l2{left:90px;right:90px;top:1210px}
.n3{left:90px;top:1232px;font:500 18px MS;letter-spacing:5px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">FRIDAY QUIZ · OFF-PLAN</span></div>
<div class="abs h a">صح <span>ولا</span><br>خطأ؟</div>
<div class="abs sub a">فلوسك في الأوف بلان<br>وين تروح بالضبط؟</div>
<div class="abs en">Where does your off-plan money go?</div>
<div class="abs tg">{_svg(320,230,tick_circle(85,110,80,'tick')+tick_circle(235,110,80,'cross',True))}</div>
<div class="abs tl"><span>TRUE</span><span>FALSE</span></div>
<div class="abs hl l1"></div>
<div class="abs band">{escrow_scene(1080,520)}</div>
<div class="abs hl l2"></div>
<div class="abs n3">3 QUESTIONS · SWIPE</div>''')

QS=[('01','تقدر تحوّل دفعات الأوف بلان على أي حساب يعطيك إياه المطوّر',False,
     'كل مشروع على الخارطة له <b>حساب ضمان خاص فيه</b> في بنك معتمد، ودفعات المشترين لازم تنزل فيه',
     'اطلب تفاصيل حساب الضمان للمشروع، وحوّل عليه بس',
     'Every off-plan project has its own escrow account at an approved bank'),
    ('02','المطوّر يقدر يسحب من حساب الضمان من أول يوم بناء',False,
     'ما ينصرف شي قبل ما يخلص <b>'+N('20%')+' على الأقل</b> من أعمال البناء، إلا بضمان بنكي يوافق عليه مركز أبوظبي العقاري',
     'كذا فلوسك تمشي مع تقدّم البناء',
     'No withdrawal before 20% of construction, unless backed by an approved bank guarantee'),
    ('03','فلوس حساب الضمان مخصصة للبناء، مو لسعر الأرض أو عمولة الوسيط',True,
     'القانون يمنع استخدام أموال حساب الضمان في <b>دفع ثمن الأرض</b> أو <b>عمولات الوساطة</b>',
     '',
     'Escrow funds cannot be used to pay for the land or broker commissions')]

CSSQ='''
.k{right:90px;top:200px}
.big{left:70px;top:170px;font:300 230px/1 MS;color:#111}
.card{left:90px;right:90px;top:440px;border:1.5px solid #E6DAC0;padding:60px 56px 50px;text-align:right}
.card .q{font:800 50px/1.45 TJ,MS}
.card .lb{direction:ltr;position:absolute;top:-20px;right:44px;background:#fff;padding:0 16px;font:600 18px MS;letter-spacing:6px;color:#B99A5B}
.bt{display:flex;gap:22px;justify-content:flex-start;margin-top:40px;direction:rtl}
.bt span{width:200px;height:72px;border:1.5px solid #B99A5B;border-radius:36px;font:700 32px/70px TJ;text-align:center;color:#B99A5B}
.bt span.on{background:#B99A5B;color:#fff}
.ex{right:90px;width:900px;text-align:right;font:500 34px/1.6 TJ,MS;color:#333}
.ex b{color:#B99A5B;font-weight:800}
.tp{right:90px;width:560px;text-align:right;font:600 30px TJ,MS;color:#111;padding-right:26px;border-right:4px solid #B99A5B}
.en{right:90px;text-align:right;font:500 26px CG;font-style:italic;color:#888}
.src{font-size:11px;right:66px;bottom:24px}
'''
for i,(n,q,ans,ex,tip,en) in enumerate(QS):
    bt=f'<div class="bt"><span class="{"on" if ans else ""}">صح</span><span class="{"" if ans else "on"}">خطأ</span></div>'
    if i==0:
        art_=f'<div class="abs" style="left:90px;top:1010px">{_svg(300,240,vault(150,120,240,200))}</div>'
    elif i==1:
        art_=f'''<div class="abs" style="left:90px;top:1000px">{_svg(320,260,frame_tower(60,250,150,230,2)+crane(250,250,250,150)+'<path d="M20 250 L310 250"/>')}</div>'''
    else:
        art_=''
    extra=''
    if i==2:
        extra=f'''<div class="abs hl" style="left:90px;right:90px;top:1060px"></div>
<div class="abs a" style="right:90px;top:1090px;text-align:right;font:700 40px TJ,MS">تفكر في مشروع على الخارطة؟</div>
<div class="abs a" style="right:90px;top:1155px;text-align:right;font:500 28px TJ,MS;color:#666">نوضح لك العقد وجدول الدفعات قبل ما توقّع</div>
<div class="abs" style="left:90px;top:1100px">{_svg(130,130,tick_circle(65,65,58,'tick',True))}</div>'''
    page(f'p{i+2}.html',CSSQ,f'''<div class="abs k"><span class="kick">QUESTION {n}</span></div>
<div class="abs big">{n}</div>
<div class="abs card a"><span class="lb">TRUE OR FALSE?</span><div class="q">{q}</div>{bt}</div>
<div class="abs ex a" style="top:{830 if i<2 else 830}px">{ex}</div>
{f'<div class="abs tp a" style="top:1010px">{tip}</div>' if tip else ''}
<div class="abs en" style="top:{1080 if tip else 990}px;width:560px">{en}</div>
{art_}{extra}
<div class="src">{SRC}</div>''')

# ---------- B1 (backup): tape measure + 3 questions before an off-plan booking ----------
BQ=[('هل المشروع مسجّل؟ وين حساب الضمان؟','Is the project registered? Which escrow account?'),
    ('متى موعد التسليم المكتوب في العقد؟','What handover date is written in the contract?'),
    ('كيف جدول الدفعات؟ الحجز، أثناء البناء، والتسليم','How is the payment plan split?')]
rows=''.join(f'''<div class="abs r a" style="top:{560+i*230}px"><b>{N("0"+str(i+1))}</b><div>{t}<i>{e}</i></div></div>
<div class="abs dl" style="top:{600+i*230}px"></div>''' for i,(t,e) in enumerate(BQ))
page('b1.html','''
.k{right:90px;top:205px}
.h{right:90px;top:245px;text-align:right;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.tm{left:90px;top:440px}
.r{right:90px;width:720px;display:flex;gap:26px;align-items:flex-start;text-align:right}
.r b{font:300 64px/1 MS;color:#B99A5B;order:2}
.r div{font:700 36px/1.45 TJ,MS;order:1;flex:1}
.r i{display:block;font:500 24px CG;font-style:italic;color:#999;direction:ltr;text-align:right;margin-top:6px}
.dl{left:180px;width:120px;border-top:2px dotted #D9C7A0}
.nt{right:90px;top:1200px;font:500 24px TJ,MS;color:#888}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU BOOK</span></div>
<div class="abs h a">قبل ما تدفع الحجز<br><span>{N("3")} أسئلة</span> تقيس فيها المشروع</div>
<div class="abs tm">{_svg(200,960,tape_measure(55,170,700,90))}</div>
{rows}
<div class="abs nt a">إرشاد عام وليس استشارة قانونية · Livana</div>''')

# ---------- S1: Jumu'ah Mubarak inside an ogee mosque arch ----------
page('s1.html',SC+'''
.ar{left:0;top:0}
.ms{left:240px;top:880px}
.h{left:0;right:0;top:1250px;text-align:center;font:800 96px TJ,MS;color:#B99A5B}
.en{left:0;right:0;top:1380px;text-align:center;font:500 36px CG;font-style:italic;color:#888}
.d{left:150px;right:150px;top:1460px;text-align:center;font:500 36px/1.6 TJ,MS;color:#333}
''',f'''<div class="abs ar">{_svg(1080,1920,ogee_arch(190,1190,700,900,28)+star8(540,470,46)+star8(400,580,22)+star8(680,580,22)+crescent(540,660,40)+star4(470,720,12)+star4(620,740,9))}</div>
<div class="abs ms">{_svg(600,300,mosque(300,280,0.95)+'<path d="M40 280 L560 280"/>')}</div>
<div class="abs h a">جمعة مباركة</div>
<div class="abs en">Jumu'ah Mubarak</div>
<div class="abs d a">اللهم اجعلها جمعة خير وبركة<br>علينا وعليكم</div>''',story=True)

# ---------- S2: word of the day ESCROW on a vault ----------
page('s2.html',SC+'''
.k{right:90px;top:300px}
.hh{right:90px;top:345px;font:800 70px TJ,MS}
.vt{left:290px;top:520px}
.w{left:0;right:0;top:960px;text-align:center;font:300 120px/1 MS;letter-spacing:16px;padding-left:16px}
.ph{left:0;right:0;top:1105px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.arw{left:0;right:0;top:1160px;text-align:center;font:800 54px TJ,MS;color:#B99A5B}
.mn{left:120px;right:120px;top:1270px;text-align:center;font:500 36px/1.6 TJ,MS;color:#333}
.ex{left:110px;right:110px;top:1480px;border-right:4px solid #B99A5B;background:#FAF6EE;padding:28px 36px;text-align:right;font:500 30px/1.6 TJ,MS;color:#444}
.ex b{display:block;font:600 16px MS;letter-spacing:4px;color:#B99A5B;margin-bottom:8px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs hh a">كلمة اليوم</div>
<div class="abs vt">{_svg(500,400,vault(250,190,420,330))}</div>
<div class="abs w">ESCROW</div>
<div class="abs ph">/ ES-KROH /</div>
<div class="abs arw a">حساب الضمان</div>
<div class="abs mn a">حساب بنكي خاص بالمشروع تنزل فيه دفعات المشترين، وما ينصرف للمطوّر إلا حسب الضوابط</div>
<div class="abs ex a"><b>IN ABU DHABI</b>كل مشروع على الخارطة لازم يكون له حساب ضمان في بنك معتمد</div>''',story=True)

# ---------- S4: Saadiyat area spotlight, film strip with 3 frames ----------
fs,boxes=film_strip(110,470,420,1220,3)
inner=''
caps=[('متحف اللوفر أبوظبي','Louvre Abu Dhabi'),('جوجنهايم أبوظبي','Guggenheim Abu Dhabi'),('شواطئ السعديات','Saadiyat beaches')]
scenes=[louvre_dome(1080,600),guggenheim_scene(1080,560),saadiyat_beach_scene(1080,560)]
for (bx,by,bw,bh),sc in zip(boxes,scenes):
    inner+=f'<div class="abs fr" style="left:{bx+2}px;top:{by+2}px;width:{bw-4}px;height:{bh-4}px">{sc}</div>'
lst=''.join(f'<div class="abs it a" style="top:{boxes[i][1]+boxes[i][3]/2-50}px"><i></i><div>{a}<small>{e}</small></div></div>' for i,(a,e) in enumerate(caps))
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 74px/1.25 TJ,MS}.h span{color:#B99A5B}
.fr{overflow:hidden;display:flex;align-items:flex-end;justify-content:center}
.fr svg{height:112%;width:auto;flex:none}
.it{right:90px;width:420px;display:flex;gap:18px;align-items:flex-start;text-align:right}
.it i{flex:none;width:16px;height:16px;border-radius:50%;background:#B99A5B;margin-top:16px;order:2}
.it div{font:700 36px/1.4 TJ,MS;order:1;flex:1}
.it small{display:block;font:500 24px CG;font-style:italic;color:#999;direction:ltr;text-align:right}
.nt{right:90px;top:1600px;width:420px;text-align:right;font:500 26px/1.5 TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">AREA SPOTLIGHT</span></div>
<div class="abs h a">جزيرة <span>السعديات</span></div>
<div class="abs">{_svg(1080,1920,fs)}</div>{inner}{lst}
<div class="abs nt a">ثقافة وشاطئ في جزيرة وحدة<br>Culture & beach on one island</div>''',story=True)

# ---------- S5: show-apartment checklist inside a house outline ----------
CL=['اطلب المخطط مع المساحات','شيّك قائمة التشطيبات والمواد','تأكد من موعد التسليم في العقد','اسأل عن رسوم الخدمات المتوقعة','شوف موقع الشقة على المخطط العام']
rows=''.join(f'<div class="ci a"><i></i>{t}</div>' for t in CL)
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.hs{left:0;top:0}
.box{left:170px;width:740px;top:900px}
.ci{display:flex;align-items:center;gap:22px;padding:26px 10px;border-bottom:1px solid #EFE6D3;font:600 32px TJ,MS}
.ci i{flex:none;width:34px;height:34px;border:1.5px solid #B99A5B;border-radius:50%}
.rl{left:0;right:0;top:760px;text-align:center;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">SHOW APARTMENT VISIT</span></div>
<div class="abs h a">زيارة الشقة النموذجية؟<br><span>شيّك هالخمس</span></div>
<div class="abs hs">{_svg(1080,1920,house_frame(130,850,820,720,230))}</div>
<div class="abs rl">CHECKLIST</div>
<div class="abs box">{rows}</div>''',story=True)

# ---------- S6: teaser, giant tick & cross ----------
page('s6.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 84px/1.25 TJ,MS}.h span{color:#B99A5B}
.tc{left:90px;top:640px}
.lb{left:90px;top:1150px;width:900px;display:flex;justify-content:space-around;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.n{left:0;right:0;top:1260px;text-align:center;font:300 150px/1 MS}
.t{left:0;right:0;top:1440px;text-align:center;font:600 38px/1.5 TJ,MS}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">صح <span>ولا</span> خطأ؟</div>
<div class="abs tc">{_svg(900,480,tick_circle(225,240,200,'tick')+tick_circle(675,240,200,'cross',True))}</div>
<div class="abs lb"><span>TRUE</span><span>FALSE</span></div>
<div class="abs n">03</div>
<div class="abs t a">أسئلة عن فلوس الأوف بلان<br>جاوب قبل ما تقلب السلايد</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">المنشور نزل الحين</span></div>''',story=True)
