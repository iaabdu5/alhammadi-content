from v4 import *
from art import _svg
from art import *
import math
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Sources: Modon via WAM / Emirates 24|7 · Gulf News, 15–16 Dec 2026 · Drawings are impressions'
HEAD='''.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}'''
# A1 tower cover
bg=DEFS+sun(260,330,230)+tower(440,900,66,210,1)+tower(512,900,44,150,0)+tower31(175,900,210,740)+f'<path d="M30 900 H560"/><path d="M130 160 V900 M118 160 H142 M118 900 H142" stroke="{L}"/>'
page('a1.html','''
.t{left:40px;top:330px}
.k{right:90px;top:215px}.h{right:90px;top:260px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.b{right:84px;top:600px;font:300 250px/0.9 MS;letter-spacing:-6px}
.u{right:90px;top:850px;font:500 34px MS;letter-spacing:12px;color:#B99A5B;margin-right:-12px}
.d{right:90px;top:915px;font:500 34px TJ,MS;color:#444}
.so{right:90px;top:1030px;border:3px solid #B99A5B;outline:1px solid #D9C7A0;outline-offset:7px;color:#B99A5B;font:600 42px MS;letter-spacing:9px;padding:18px 26px 18px 34px;transform:rotate(-4deg)}
.f{left:60px;top:440px;font:500 22px MS;color:#B99A5B;writing-mode:vertical-rl;transform:rotate(180deg);letter-spacing:5px;height:780px;text-align:center}
''',f'''<div class="abs t">{_svg(580,960,bg)}</div><div class="abs f">31 STOREYS</div>
<div class="abs k"><span class="kick">NEWS · MODON</span></div>
<div class="abs h a">مُدن تبيع كل وحدات<br><span>إكوينوكس ريزيدنسز أبوظبي</span></div>
<div class="abs b">1</div><div class="abs u">BILLION AED</div>
<div class="abs d a">مبيعات في ساعات قليلة من الإطلاق</div>
<div class="abs so">SOLD OUT</div><div class="src">{SRC}</div>''')
# A2 225 windows
page('a2.html',HEAD+'''
.gd{left:90px;top:455px}
.r{right:90px;width:250px;text-align:right}.r b{display:block;font:300 92px/1 MS}.r p{font:700 28px/1.4 TJ,MS;margin-top:10px}.r i{font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.n{left:90px;right:90px;top:1080px;background:#FBF7EE;border-right:6px solid #B99A5B;padding:20px 28px;font:700 28px/1.45 TJ,MS;direction:rtl}
''',f'''<div class="abs k"><span class="kick">THE TOWER IN NUMBERS</span></div>
<div class="abs h a">كل مربع هني وحدة<br><span class="g">وكلها انباعت</span></div>
<div class="abs en">Every square is one residence</div>
<div class="abs gd">{_svg(590,590,window_grid(2,2))}</div>
<div class="abs r" style="top:455px"><b>225</b><p class="a">وحدة سكنية</p><i>RESIDENCES</i></div>
<div class="abs r" style="top:655px"><b>31</b><p class="a">طابق</p><i>STOREYS</i></div>
<div class="abs r" style="top:855px"><b>4</b><p class="a">طوابق مرافق للسكان</p><i>AMENITY FLOORS</i></div>
<div class="abs n">أول مشروع سكني ينطلق في {N('AlMarkaz ADGM')}، وجنبه أول فندق {N('Equinox')} في الإمارات</div>
<div class="src">{SRC}</div>''')
# A3 orbit distance map
ox,oy=150,1120
sv=DEFS+sun(ox+40,oy-60,170)
P=[(250,24),(470,44),(700,52)]
for r,a in P:
    e=72 if r<700 else 66; q=math.radians(e)
    sv+=f'<path d="M{ox+r} {oy} A{r} {r} 0 0 0 {ox+r*math.cos(q)} {oy-r*math.sin(q)}" stroke="{L}" stroke-width="2.4" stroke-dasharray="3 11"/>'
    x,y=ox+r*math.cos(math.radians(a)),oy-r*math.sin(math.radians(a)); sv+=f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{L}"/><circle cx="{x}" cy="{y}" r="13" fill="{G}"/>'
sv+=tower31(95,oy,90,330)+f'<path d="M60 {oy} H1020"/>'
D=[('خطوات','محطة المركز','AlMarkaz Station, Etihad Rail','STEPS AWAY'),('25','مطار زايد الدولي، بالسيارة','Zayed International Airport','MIN BY CAR'),('30','مركز دبي المالي، بالقطار','DIFC, by rail','MIN BY RAIL')]
lb=''
for (r,a),(n,t,e,u) in zip(P,D):
    x,y=ox+r*math.cos(math.radians(a)),oy-r*math.sin(math.radians(a))
    f='font:800 52px TJ' if n=='خطوات' else 'font:300 84px MS'
    lb+=f'<div class="abs l" style="left:{x+42:.0f}px;top:{y-62:.0f}px"><div><b style="{f}">{n}</b><i>{u}</i></div><p class="a">{t}</p></div>'
page('a3.html',HEAD+'''
.sv{left:0;top:0}.l{background:#fff;padding:0 14px}.l div{display:flex;align-items:baseline;gap:14px}.l b{line-height:1!important}.l i{font:500 15px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}.l p{font:700 29px TJ,MS;margin-top:10px;white-space:nowrap;text-align:left}
.n{left:90px;right:90px;top:1155px;text-align:right;font:500 25px/1.5 TJ,MS;color:#777}
''',f'''<div class="abs sv">{_svg(1080,1350,sv)}</div>
<div class="abs k"><span class="kick">WHERE IT SITS</span></div>
<div class="abs h a">ليش الكل مهتم؟<br><span class="g">الموقع جزء من الجواب</span></div>
<div class="abs en">Location, measured in minutes</div>{lb}
<div class="abs n a">محطة القطار ضمن مخطط المشروع، وتأكد من مواعيد التشغيل الرسمية</div>
<div class="src">{SRC}</div>''')
# A4 three doors
T=[('المراحل الياية','NEXT RELEASES','سجّل اهتمامك بدري، وجهّز أوراقك ودفعة الحجز'),('إعادة البيع','RESALE','اسأل: متى يسمح المطوّر بإعادة البيع؟ وكم الرسوم؟'),('مشروع ثاني','ANOTHER PROJECT','قارن الموقع والسعر وخطة الدفع، ولا تستعجل')]
dr='';tx=''
for i,(a,e,d) in enumerate(T):
    x=760-i*310; dr+=door_open(x,30,200,370)
    tx+=f'<div class="abs c a" style="left:{x-40}px"><em>{i+1}</em><p>{a}</p><i>{e}</i><span>{d}</span></div>'
page('a4.html',HEAD+'''
.dr{left:0;top:470px}
.c{top:930px;width:280px;text-align:center}.c em{display:none}.c p{font:800 32px TJ,MS}.c i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin:8px 0 14px}.c span{font:500 25px/1.5 TJ,MS;color:#555}
.cta{left:0;right:0;top:1170px;text-align:center}
''',f'''<div class="abs k"><span class="kick">MISSED THE LAUNCH?</span></div>
<div class="abs h a">راحت عليك؟<br><span class="g">جدامك {N('3')} أبواب</span></div>
<div class="abs en">Three doors are still open</div>
<div class="abs dr">{_svg(1080,430,dr)}</div>{tx}
<div class="abs cta"><span class="pill a" style="font-size:27px;padding:13px 32px">تبي نبلغك بالإطلاق الياي؟ راسلنا</span></div>
<div class="src">General guidance · Livana Real Estate · Resale terms differ by developer and contract</div>''')
# B1 which floor
Z=[('الأدوار العالية','HIGH FLOORS','إطلالة أوسع وضجة شارع أقل','بس: انتظار اللفت، والسعر غالباً أعلى'),('الأدوار المتوسطة','MIDDLE FLOORS','توازن بين السعر والإطلالة','بس: شوف المبنى اللي جدامك'),('الأدوار المنخفضة','LOW FLOORS','طلعة ونزلة أسرع، وأسهل للعيال والكبار','بس: اسأل عن الضجة والخصوصية')]
tv=tower31(90,800,230,760,30,lit=((20,30),(0,10)))+f'<path d="M30 800 H400"/>'
for k in range(3): yy=800-760*(k*2+1)/6; tv+=f'<path d="M345 {yy} H418" stroke="{L}" stroke-dasharray="4 7"/><circle cx="424" cy="{yy}" r="8" fill="{G}"/>'
page('b1.html',HEAD+'''
.sv{left:50px;top:440px}
.z{right:90px;width:480px;text-align:right}.z p{font:800 38px TJ,MS}.z i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:6px 0 10px}.z span{display:block;font:500 28px/1.5 TJ,MS}.z span.q{color:#999}
''',f'''<div class="abs k"><span class="kick">WHICH FLOOR?</span></div>
<div class="abs h a">فوق ولا تحت؟<br><span class="g">أي دور يناسبك</span></div>
<div class="abs en">High, middle or low: what each floor gives you</div>
<div class="abs sv">{_svg(460,820,tv)}</div>
{''.join(f'<div class="abs z a" style="top:{440+800-760*(5-2*i)/6-84:.0f}px"><p>{a}</p><i>{e}</i><span>{g}</span><span class="q">{b}</span></div>' for i,(a,e,g,b) in enumerate(Z))}
<div class="src">General guidance · Every building is different, visit before you decide</div>''')
# ===== STORIES
page('s1.html',SC+'''
.sv{left:0;top:330px}
.h{left:0;right:0;top:1330px;text-align:center;font:800 92px/1.2 TJ,MS}
.h2{left:0;right:0;top:1460px;text-align:center;font:700 42px TJ,MS;color:#B99A5B}.en{left:0;right:0;top:1535px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,960,DEFS+sun(540,430,330)+f'<ellipse cx="550" cy="806" rx="450" ry="46" fill="#fff" stroke-width="3"/><ellipse cx="550" cy="812" rx="476" ry="60" stroke="{L}"/>'+dallah(400,815,1.55)+finjan(720,815,1.35)+finjan(890,805,1.1))}</div>
<div class="abs h a">صباح الخير</div><div class="abs h2 a">فنجان قهوة، ويوم حلو في أبوظبي</div><div class="abs en">Good morning, Abu Dhabi</div>''',story=True)
page('s2.html',SC+'''
.k{left:0;right:0;top:280px;text-align:center}.sv{left:0;top:340px}
.w{left:130px;width:760px;top:655px;text-align:center;font:300 118px/1 MS;letter-spacing:12px}
.wa{left:130px;width:760px;top:800px;text-align:center;font:800 56px TJ,MS;color:#B99A5B}
.m{left:110px;right:110px;top:1330px;text-align:center;font:500 38px/1.6 TJ,MS}
.ex{left:150px;right:150px;top:1510px;text-align:center;font:500 30px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,960,lens(510,410,390,290))}</div><div class="abs w">RESALE</div><div class="abs wa a">إعادة البيع</div>
<div class="abs m a">لما المالك يبيع وحدته لمشتري ثاني، بدل ما تشتريها من المطوّر مباشرة</div>
<div class="abs ex a">قبل التسليم؟ غالباً تحتاج موافقة المطوّر ({N('NOC')})</div>''',story=True)
page('s3.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:340px;text-align:center;font:800 76px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:600px}.so{left:290px;width:500px;top:1245px;text-align:center;background:#fff;border:4px solid #B99A5B;color:#B99A5B;font:600 60px MS;letter-spacing:10px;padding:20px 0;transform:rotate(-5deg)}
.d{left:0;right:0;top:1430px;text-align:center;font:700 40px TJ,MS}.cta{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">AED 1 BILLION</span></div><div class="abs h a">مشروع كامل انباع<br><span>في ساعات قليلة</span></div>
<div class="abs sv">{_svg(1080,740,clock(540,360,330,sweep=95))}</div><div class="abs so">SOLD OUT</div>
<div class="abs d a">شو هو؟ ووين؟</div><div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">التفاصيل في البوست الجديد</span></div>''',story=True)
page('s4.html',SC+'''
.k{right:90px;top:290px}.h{right:90px;top:335px;text-align:right;font:800 66px/1.35 TJ,MS}.h span{color:#B99A5B}
.n{left:80px;top:590px;font:300 340px/0.9 MS;letter-spacing:-10px}.u{left:215px;top:810px;font:500 34px MS;letter-spacing:8px;color:#B99A5B}
.d{right:90px;top:640px;width:480px;text-align:right;font:500 38px/1.6 TJ,MS}
.sc{left:0;top:960px}.s{left:100px;right:100px;top:1640px;text-align:center;font:500 20px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div><div class="abs h a">تمشي في الصيف<br><span>والممشى مبرّد</span></div>
<div class="abs n">1</div><div class="abs u">KM</div>
<div class="abs d a">من الممرات المبرّدة ضمن مخطط {N('AlMarkaz ADGM')} في أبوظبي، مع ممر أخضر مرتفع بطول {N('1.5')} كم</div>
<div class="abs sc">{walkway_scene(1080,640)}</div><div class="abs s">Source: Gulf News, 16 Dec 2026 · Drawing is an impression</div>''',story=True)
K=['نسخة الهوية أو الجواز','مبلغ الحجز جاهز','سقف ميزانيتك مكتوب','وحدتين بديلتين غير اختيارك الأول','خطة الدفع قريتها للآخر','رقم حساب الضمان للمشروع']
page('s5.html',SC+'''
.k{left:0;right:0;top:270px;text-align:center}.h{left:0;right:0;top:310px;text-align:center;font:800 64px/1.35 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:510px}.ls{left:170px;right:170px;top:745px}
.i{display:flex;direction:rtl;align-items:center;gap:30px;height:133px;border-bottom:1px solid #E6DAC0;font:700 38px TJ,MS}.i:last-child{border:0}.i b{width:50px;height:50px;border:2.5px solid #B99A5B;border-radius:50%;flex:none}
''',f'''<div class="abs k"><span class="kick">LAUNCH DAY KIT</span></div><div class="abs h a">شنطة يوم الإطلاق<br><span>شو تحط فيها؟</span></div>
<div class="abs sv">{_svg(1080,1120,briefcase(110,160,860,930))}</div>
<div class="abs ls">{''.join(f'<div class="i"><b></b>{t}</div>' for t in K)}</div>''',story=True)
page('s6.html',SC+'''
.sv{left:0;top:280px}.in{left:360px;width:360px;top:800px;text-align:center}
.in p{font:800 92px/1.35 TJ}.in p.g{color:#B99A5B}.in i{font:500 34px CG;font-style:italic;color:#888}
.h{left:0;right:0;top:1400px;text-align:center;font:800 60px TJ,MS}.cta{left:0;right:0;top:1540px;text-align:center}
''',f'''<div class="abs sv">{_svg(1080,1120,lift(540,10))}</div>
<div class="abs in a"><p>فوق</p><i>or</i><p class="g">تحت؟</p></div>
<div class="abs h a">أي دور يناسبك؟</div><div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">الجواب في البوست الجديد</span></div>''',story=True)
