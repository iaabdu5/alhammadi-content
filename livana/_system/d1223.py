from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Masdarak & Construction Week Online, 21 Dec 2026 · project details: Gulf News, 5 Oct 2026 · Drawing is an impression'
S3='General guidance, not legal advice · Livana Real Estate'
KC='.k{left:0;right:0;top:300px;text-align:center}.h{left:0;right:0;top:345px;text-align:center;font:800 82px/1.28 TJ,MS}.h span{color:#B99A5B}.cta{left:0;right:0;top:1620px;text-align:center}'

# A1 cover: centred headline, beach resort scene, 2031 in a thin bordered "plaque" bottom-left
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}.h{left:0;right:0;top:252px;text-align:center;font:800 68px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:432px;text-align:center;font:500 29px CG;font-style:italic;color:#888}
.sv{left:0;top:500px}
.pl{left:90px;top:1080px;border:1.5px solid #B99A5B;padding:16px 26px;display:flex;gap:22px;align-items:center;background:#fff}
.pl b{font:300 64px/1 MS;color:#B99A5B;letter-spacing:-1px}.pl div{font:700 24px/1.3 TJ,MS;text-align:right}.pl i{display:block;font:500 12px MS;letter-spacing:4px;color:#999;font-style:normal}
.r{right:90px;top:1090px;text-align:right;font:500 27px/1.5 TJ,MS;color:#444;width:470px}
''',f'''<div class="abs k"><span class="kick">DEVELOPERS · AL REEM ISLAND</span></div>
<div class="abs h a">باب القصر في جزيرة الريم<br><span>بدأ البناء</span></div>
<div class="abs en">Burtville starts construction on Bab Al Qasr Beach Resort Residence 77</div>
<div class="abs sv">{_svg(1080,560,beach_resort_scene(1080,560))}</div>
<div class="abs pl"><b>2031</b><div class="a">التسليم المتوقع<i>HANDOVER · Q4</i></div></div>
<div class="abs r a">برتفيل للتطوير العقاري بدأت إنشاء {N('3')} أبراج سكنية على الواجهة البحرية</div>
<div class="src">{S1}</div>''')

# A2 two concentric-ring numbers (92 / 73) + 3 fact columns
def ring(cx,cy,r,v):
    import math
    a=2*math.pi*v; x=cx+r*math.sin(a); y=cy-r*math.cos(a); lg=1 if v>0.5 else 0
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="#EFE6D2" stroke-width="18"/>'
            f'<path d="M{cx} {cy-r} A{r} {r} 0 {lg} 1 {x} {y}" stroke="{G}" stroke-width="18" stroke-linecap="round"/>')
F=[('1–5','غرف نوم','BEDROOMS'),('650 m','مسار مشي وجري','WALKING TRACK'),('13','محل تجاري','RETAIL UNITS')]
fc=''.join(f'<div class="abs fc" style="left:{90+(2-i)*310}px"><b>{N(a)}</b><p class="a">{t}</p><i>{e}</i></div>' for i,(a,t,e) in enumerate(F))
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 58px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:360px}
.n{width:440px;text-align:center;top:520px;font:300 100px/1 MS;letter-spacing:-3px}.n small{font-size:48px;color:#B99A5B}
.lb{width:440px;text-align:center;top:770px;font:800 32px TJ,MS}.lb i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.fc{top:900px;width:280px;text-align:center;border-top:2px solid #B99A5B;padding-top:28px}.fc b{font:300 56px/1 MS;color:#111}.fc p{font:700 28px TJ,MS;margin-top:16px}.fc i{font:500 12px MS;letter-spacing:3px;color:#999;font-style:normal}
.nt{left:90px;right:90px;top:1150px;text-align:center;font:500 24px TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">THE PROJECT</span></div>
<div class="abs h a">شو فيه <span>المشروع؟</span></div>
<div class="abs sv">{_svg(1080,360,ring(320,170,140,0.92)+ring(760,170,140,0.73))}</div>
<div class="abs n" style="left:100px">92<small>%</small></div><div class="abs lb a" style="left:100px">إطلالة مباشرة على البحر<i>DIRECT SEA VIEWS</i></div>
<div class="abs n" style="left:540px">73<small>%</small></div><div class="abs lb a" style="left:540px">من الأرض مساحات خضراء<i>LANDSCAPED LAND</i></div>
{fc}
<div class="abs nt a">شقق مفروشة بالتملك الحر، نادي شاطئ، مسبح إنفينيتي، ملاعب بادل ومساحات عمل · التسليم الربع الرابع {N('2031')}</div>
<div class="src">Source: Gulf News & ME Construction News (launch, Oct 2026), Masdarak 21 Dec 2026 · figures as published by the developer</div>''')

# A3 tower rising on the left (4 floor bands) with dashed leaders to 4 rows on the right
T=[('حساب الضمان','دفعاتك تروح لحساب ضمان المشروع، مو لحساب شخصي'),('تسجيل المشروع','تأكد إن المشروع مسجّل لدى مركز أبوظبي العقاري'),('تقارير الإنجاز','اطلب نسبة الإنجاز وتحديثات البناء بشكل دوري'),('بند التسليم','موعد التسليم وشو يصير لو تأخر، مكتوب في العقد')]
tw=''
x0,y0,fh=110,1130,150
for i in range(4):
    y=y0-i*fh
    fill='#B99A5B' if i==0 else '#fff'
    tw+=f'<rect x="{x0}" y="{y-fh}" width="190" height="{fh}" fill="{fill if i==0 else "#fff"}" stroke-width="2.4"/>'
    for k in range(1,4): tw+=f'<path d="M{x0+k*47.5} {y-fh+18} V{y-18}" stroke="{"#fff" if i==0 else L}" stroke-width="1.4"/>'
    tw+=f'<path d="M{x0+200} {y-fh/2} H460" stroke="{L}" stroke-dasharray="6 8" stroke-width="1.6"/><circle cx="460" cy="{y-fh/2}" r="6" fill="{G}" stroke="none"/>'
tw+=crane(330,y0-4*fh+10,170,120)+f'<path d="M60 {y0} H420" stroke-width="2.4"/>'
rows=''.join(f'<div class="abs rw a" style="top:{y0-i*fh-fh+12}px"><b>{N("0"+str(i+1))}</b><p>{a}</p><span>{d}</span></div>' for i,(a,d) in enumerate(T))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 54px/1.22 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.rw{left:490px;right:90px;height:130px;text-align:right}.rw b{position:absolute;left:0;top:4px;font:300 30px MS;color:#B99A5B}
.rw p{font:800 32px/1.2 TJ,MS}.rw span{display:block;font:500 23px/1.4 TJ,MS;color:#666;margin-top:6px}
.cta{left:0;right:0;top:1170px;text-align:center}
''',f'''<div class="abs k"><span class="kick">OFF-PLAN BUYER</span></div>
<div class="abs h a">المشروع بدأ يُبنى؟<br><span>تابع 4 أشياء</span></div>
<div class="abs sv">{_svg(1080,1350,tw)}</div>
{rows}
<div class="abs cta"><span class="pill a">عندك سؤال عن مشروع على الخارطة؟ راسلنا</span></div>
<div class="src">{S3}</div>''')

# B1 (19:30 single) furnished apartment: furnished scene band + 2x2 tick cards
B=[('قائمة الأثاث','اطلب قائمة مفصّلة بكل قطعة وتكون ملحقة بالعقد'),('المواصفات','الماركات والخامات مكتوبة، مو بس صور'),('الضمان','كم مدة ضمان الأثاث والأجهزة، ومين يصلّح'),('الخدمات والرسوم','خدمات الفندق اختيارية ولا عليها رسوم ثابتة؟')]
cd=''.join(f'<div class="abs cd a" style="left:{90+(1-i%2)*460}px;top:{690+(i//2)*250}px"><em>{_svg(48,48,tick_circle(24,24,20,"tick",True))}</em><p>{a}</p><span>{d}</span></div>' for i,(a,d) in enumerate(B))
page('b1.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.22 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:400px;font:500 27px CG;font-style:italic;color:#888}
.sv{left:90px;top:250px}svg{overflow:visible}
.cd{width:440px;height:225px;border:1.5px solid #D9C7A0;border-radius:14px;padding:30px 32px}.cd em{position:absolute;left:28px;top:28px}
.cd p{font:800 32px/1.2 TJ,MS}.cd span{display:block;font:500 24px/1.45 TJ,MS;color:#666;margin-top:12px}
.nt{left:90px;right:90px;top:1205px;text-align:center;font:500 20px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">BUYING FURNISHED</span></div>
<div class="abs h a">شقة مفروشة؟<br><span>تأكد من 4 أشياء</span></div>
<div class="abs en">4 checks before you buy a furnished home</div>
<div class="abs sv">{_svg(520,330,furnished_scene(900,520),'0 0 900 520')}</div>
{cd}
<div class="abs nt a">إرشادات عامة · اقرأ عقد البيع بالتفصيل</div>''')

# ---------- STORIES ----------
page('s1.html',SC+'''
.sv{left:0;top:300px}.t{left:0;right:0;top:1130px;text-align:center;font:800 96px/1.25 TJ,MS}.t span{color:#B99A5B}
.en{left:0;right:0;top:1390px;text-align:center;font:500 40px CG;font-style:italic;color:#888}
.d{left:150px;right:150px;top:1480px;text-align:center;font:500 36px/1.55 TJ,MS;color:#555}
''',f'''<div class="abs sv">{_svg(1080,800,porthole_sea(540,410,370))}</div>
<div class="abs t a">صباح الخير<br><span>يا أبوظبي</span></div>
<div class="abs en">Good morning from the water</div>
<div class="abs d a">نص الأسبوع، خل يومك هادي مثل البحر</div>''',story=True)

page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sv{left:0;top:390px}
.w{left:0;right:0;top:1120px;text-align:center;font:600 64px MS;letter-spacing:6px}
.ph{left:0;right:0;top:1215px;text-align:center;font:500 26px MS;letter-spacing:6px;color:#B99A5B}
.ar{left:0;right:0;top:1275px;text-align:center;font:800 76px TJ,MS}
.d{left:140px;right:140px;top:1400px;text-align:center;font:500 36px/1.6 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,700,DEFS+sun(540,330,300)+soil_mound(540,640,560,90)+shovel(560,600,480,14)+'<path d="M120 640 H960"/>')}</div>
<div class="abs w">GROUNDBREAKING</div>
<div class="abs ph">/ ˈɡraʊndˌbreɪkɪŋ /</div>
<div class="abs ar a">بدء الإنشاء</div>
<div class="abs d a">اللحظة اللي يبدأ فيها البناء فعلياً في موقع المشروع، وتبدأ معها مرحلة متابعة نسب الإنجاز</div>''',story=True)

page('s3.html',SC+KC+'''
.sv{left:0;top:640px}.n{left:0;right:0;top:1260px;text-align:center;font:300 200px/1 MS;color:#B99A5B;letter-spacing:-4px}
.u{left:0;right:0;top:1480px;text-align:center;font:500 20px MS;letter-spacing:8px}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">جزيرة الريم<br><span>{N('3')} أبراج على البحر</span></div>
<div class="abs sv">{_svg(1080,620,DEFS+sun(780,180,170)+resort_tower(300,560,140,420,1)+resort_tower(470,560,150,500,-1)+resort_tower(650,560,140,360,1)+crane(880,560,440,160)+palm(230,560,170,1)+'<path d="M80 560 H1000"/>'+water(590,1080,2,18))}</div>
<div class="abs n">Q4 2031</div><div class="abs u">BAB AL QASR · RESIDENCE 77</div>
<div class="abs cta"><span class="pill a">شوف البوست</span></div>''',story=True)

# s4 did-you-know 92 of 100 windows lit
page('s4.html',SC+KC+'''
.h{font-size:70px}
.sv{left:0;top:620px}
.n{left:0;right:0;top:1320px;text-align:center;font:300 150px/1 MS;color:#111}.n span{color:#B99A5B}
.d{left:150px;right:150px;top:1490px;text-align:center;font:500 34px/1.55 TJ,MS;color:#555}
.s{left:0;right:0;top:1660px;text-align:center;font:400 20px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW · تعرف؟</span></div>
<div class="abs h a">من كل {N('100')} شقة<br><span>{N('92')} تطالع البحر</span></div>
<div class="abs sv">{_svg(1080,640,window_grid(290,40,10,10,40,14,0.92)+water(600,1080,2,18))}</div>
<div class="abs n">92<span>%</span></div>
<div class="abs d a">نسبة الوحدات بإطلالة مباشرة على البحر في باب القصر ريزيدنس {N('77')}، جزيرة الريم</div>
<div class="abs s">Source: developer figures via Gulf News, Oct 2026</div>''',story=True)

# s5 myth vs fact: construction started = handover soon
page('s5.html',SC+KC+'''
.h{font-size:70px}
.sv{left:0;top:560px}
.bx{left:130px;right:130px;border-radius:18px;padding:46px 56px}
.m{top:900px;border:2px dashed #D9C7A0}.f{top:1190px;border:2.5px solid #B99A5B;background:#FBF5E6}
.bx i{display:block;font:500 18px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-bottom:12px}
.bx p{font:800 44px/1.4 TJ,MS}.m p{color:#999;text-decoration:line-through;text-decoration-color:#D9C7A0}.f>span{display:block;font:500 31px/1.5 TJ,MS;color:#555;margin-top:12px}
.s{left:0;right:0;top:1700px;text-align:center;font:400 22px TJ,MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">MYTH VS FACT</span></div>
<div class="abs h a">بدأ البناء<br><span>يعني التسليم قريب؟</span></div>
<div class="abs sv">{_svg(1080,320,hard_hat(540,300,300))}</div>
<div class="abs bx m a"><i>MYTH · خرافة</i><p>أول ما يبدأ البناء، التسليم بعد سنة</p></div>
<div class="abs bx f a"><i>FACT · حقيقة</i><p>البناء ياخذ سنوات</p><span>مثلاً باب القصر بدأ في {N('2026')} والتسليم المتوقع الربع الرابع {N('2031')}. شيّك الموعد في عقدك</span></div>
<div class="abs s a">إرشادات عامة · Source: Gulf News, Masdarak</div>''',story=True)

page('s6.html',SC+KC+'''
.sv{left:90px;top:640px}.t{left:0;right:0;top:1300px;text-align:center;font:700 44px/1.5 TJ,MS}
''',f'''<div class="abs k"><span class="kick">TONIGHT · بوست الليلة</span></div>
<div class="abs h a">ناوي تشتري<br><span>شقة مفروشة؟</span></div>
<div class="abs sv">{_svg(900,520,furnished_scene(900,520))}</div>
<div class="abs t a">{N('4')} أشياء لازم تكون مكتوبة<br>قبل لا توقّع</div>
<div class="abs cta"><span class="pill a">شوف البوست الليلة</span></div>''',story=True)
