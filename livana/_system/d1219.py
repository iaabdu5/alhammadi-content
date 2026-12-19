from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
GEN='General guidance, not legal advice · Livana Real Estate · Drawings are impressions'

# ===== A1 cover: centred headline, giant pale "5", lease desk drawing
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}
.h{left:0;right:0;top:258px;text-align:center;font:800 78px/1.28 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:470px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
.big{left:0;right:0;top:520px;text-align:center;font:300 300px/1 MS;color:#F1E8D6;letter-spacing:-6px}
.sv{left:0;top:560px}
.ln{left:340px;right:340px;top:1268px;text-align:center;font:500 14px MS;letter-spacing:5px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">RENTING IN ABU DHABI</span></div>
<div class="abs h a">قبل لا توقّع عقد الإيجار<br><span>شيّك على هالـ {N('5')}</span></div>
<div class="abs en">Five things to read in your lease</div>
<div class="abs sv">{lease_scene(1080,700)}</div>
<div class="src">{GEN}</div>''')

# ===== A2 five rows: big thin number left, text right, alternating faint fill, small icon column
R=[('العقد مسجّل في توثيق','TAWTHEEQ','تسجيل العقد يحمي حقك وتحتاجه في معاملات كثيرة'),
   ('الإيجار وطريقة الدفع','RENT & CHEQUES','المبلغ وعدد الشيكات وتواريخها، كلها مكتوبة'),
   ('مبلغ التأمين','SECURITY DEPOSIT','كم؟ متى يرجع؟ وشو اللي ممكن ينخصم منه؟'),
   ('الصيانة على مين؟','MAINTENANCE','الصيانة الكبيرة والصغيرة، مين يتحملها بالضبط'),
   ('التجديد والإخلاء','RENEWAL & NOTICE','مدة الإشعار قبل نهاية العقد وشروط التجديد')]
rows=''
for i,(a,e,d) in enumerate(R):
    t=330+i*172
    rows+=f'<div class="abs row" style="top:{t}px;background:{"#FBF7EE" if i%2==0 else "#fff"}"><b>{i+1:02d}</b><div class="tx a"><p>{a}</p><span>{d}</span></div><i>{e}</i></div>'
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 54px/1.2 TJ,MS}.h span{color:#B99A5B}
.row{left:90px;right:90px;height:160px;border-top:1px solid #E6DAC0}
.row b{position:absolute;left:28px;top:30px;font:300 84px/1 MS;color:#B99A5B;letter-spacing:-2px}
.row i{position:absolute;left:32px;bottom:20px;font:500 11px MS;letter-spacing:3px;color:#999;font-style:normal}
.tx{position:absolute;right:30px;top:26px;width:640px;text-align:right}.tx p{font:800 38px/1.25 TJ,MS}.tx span{display:block;font:500 26px/1.45 TJ,MS;color:#555;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">THE 5 CHECKS</span></div>
<div class="abs h a">اقرأ العقد <span>بند بند</span></div>
{rows}
<div class="src">{GEN}</div>''')

# ===== A3 move-in day: drawing of room inside camera viewfinder top, 3 tips in a row of columns, pill CTA
T=[('صوّر كل غرفة','PHOTOS & VIDEO','بتاريخ يوم الاستلام'),('سجّل العدادات','METER READINGS','الكهرباء والماء'),('جرّب كل شي','TEST EVERYTHING','المكيفات، السخانات، الحنفيات')]
sv=DEFS+sun(540,300,300)+living_room(130,90,820,430)+viewfinder(80,40,920,540)
cols=''.join(f'<div class="abs c a" style="left:{90+(2-i)*300}px"><b>{i+1}</b><p>{a}</p><i>{e}</i><span>{d}</span></div>' for i,(a,e,d) in enumerate(T))
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.25 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:385px;font:500 28px CG;font-style:italic;color:#888}
.sv{left:0;top:420px}
.c{top:1010px;width:300px;text-align:center;padding:0 16px;border-left:1px solid #E6DAC0}
.c b{display:block;font:300 40px MS;color:#B99A5B}.c p{font:800 31px/1.2 TJ,MS;margin-top:4px}.c i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin:6px 0}.c span{font:500 23px/1.4 TJ,MS;color:#555}
.cta{left:0;right:0;top:1218px;text-align:center}
''',f'''<div class="abs k"><span class="kick">MOVE-IN DAY</span></div>
<div class="abs h a">يوم الاستلام<br><span>احمِ مبلغ التأمين</span></div>
<div class="abs en">Record the condition on day one</div>
<div class="abs sv">{_svg(1080,600,sv)}</div>
{cols}
<div class="abs cta"><span class="pill a">تدوّر بيت للإيجار في أبوظبي؟ راسلنا</span></div>
<div class="src">{GEN}</div>''')

# ===== B1 (19:30 single) what photos don't show: framed room with 4 numbered markers + 2x2 numbered notes
sv=DEFS+sun(540,620,330)
sv+=f'<rect x="150" y="360" width="780" height="500" fill="#fff" stroke-width="2.5"/><rect x="168" y="378" width="744" height="464" stroke="{L}" stroke-width="1.2"/>'
sv+=living_room(200,400,680,410)
pts=[(800,440),(330,520),(250,760),(560,690)]
for k,(px,py) in enumerate(pts):
    sv+=f'<circle cx="{px}" cy="{py}" r="24" fill="{G}" stroke="#fff" stroke-width="4"/>'
nums=''.join(f'<div class="abs mk" style="left:{px-24}px;top:{py-24}px">{k+1}</div>' for k,(px,py) in enumerate(pts))
C=[('المكيف','AC','شغّله: كم يبرد؟ وصوته عالي؟'),('الشمس','SUN DIRECTION','الغرف تطل على وين؟ وكم تدخل شمس؟'),('الإزعاج','NOISE','شارع؟ مدرسة؟ تعال وقت الزحمة'),('ضغط الماء','WATER PRESSURE','افتح الدش والحنفيات مع بعض')]
cl=''.join(f'<div class="abs cl a" style="right:{90+(i%2)*460}px;top:{920+(i//2)*170}px"><b>{i+1}</b><div><p>{a}</p><i>{e}</i><span>{d}</span></div></div>' for i,(a,e,d) in enumerate(C))
page('b1.html','''
.k{left:0;right:0;top:200px;text-align:center}.h{left:0;right:0;top:238px;text-align:center;font:800 56px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}.mk{width:48px;text-align:center;font:500 24px/48px MS;color:#fff}
.cl{width:440px;display:flex;gap:18px;direction:rtl;align-items:flex-start}.cl b{flex:none;width:48px;height:48px;border:2px solid #B99A5B;border-radius:50%;font:500 22px/44px MS;text-align:center;color:#B99A5B}
.cl p{font:800 32px/1.2 TJ,MS}.cl i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin:4px 0}.cl span{font:500 23px/1.4 TJ,MS;color:#555}
''',f'''<div class="abs sv">{_svg(1080,1350,sv)}</div>{nums}
<div class="abs k"><span class="kick">AT THE VIEWING</span></div>
<div class="abs h a">الصور ما تقول <span>كل شي</span></div>
{cl}
<div class="src">General guidance · Livana Real Estate · Drawing is an impression</div>''')

# ===== STORIES
# S1 good morning: arched window with curtains and skyline
page('s1.html',SC+'''
.sv{left:0;top:250px}.h{left:0;right:0;top:1360px;text-align:center;font:800 100px/1.2 TJ,MS;color:#B99A5B}
.d{left:130px;right:130px;top:1500px;text-align:center;font:700 42px/1.6 TJ,MS}.en{left:0;right:0;top:1640px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,1080,DEFS+window_view(220,60,640,900))}</div>
<div class="abs h a">صباح الخير</div><div class="abs d a">سبت هادي وبيت يريّحك</div><div class="abs en">Good morning, Abu Dhabi</div>''',story=True)

# S2 word of the day on a cheque
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sv{left:0;top:470px}.w{left:200px;top:560px;font:300 64px/1.1 MS;letter-spacing:6px}.ph{left:200px;top:720px;font:500 28px CG;font-style:italic;color:#999}
.wa{left:0;right:0;top:1000px;text-align:center;font:800 72px TJ,MS;color:#B99A5B}
.m{left:120px;right:120px;top:1150px;text-align:center;font:500 40px/1.6 TJ,MS}
.ex{left:150px;right:150px;top:1420px;text-align:center;font:500 31px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,420,cheque(130,20,820,380))}</div>
<div class="abs w">SECURITY<br>DEPOSIT</div>
<div class="abs wa a">مبلغ التأمين</div>
<div class="abs m a">مبلغ تدفعه للمالك مع العقد، ويرجع لك عند الإخلاء إذا ما في أضرار أو مبالغ مستحقة</div>
<div class="abs ex a">نصيحة: اطلب إيصال، وصوّر الشقة يوم الاستلام</div>''',story=True)

# S3 teaser of post 1 (12:30)
page('s3.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 84px/1.25 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:640px}.n{left:0;right:0;top:1400px;text-align:center;font:300 64px MS;letter-spacing:10px}.n b{font-weight:300;color:#B99A5B}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · RENTING</span></div><div class="abs h a">بتوقّع عقد إيجار؟<br><span>{N('5')} بنود لا تفوتك</span></div>
<div class="abs sv">{lease_scene(1080,720)}</div>
<div class="abs n">01 <b>—</b> 05</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">التفاصيل في البوست الجديد</span></div>''',story=True)

# S4 did you know: 233,000 active leases, building with doors grid
sv=DEFS+sun(540,380,380)+midrise(340,700,400,440,3)
page('s4.html',SC+'''
.k{right:90px;top:290px}.h{right:90px;top:335px;text-align:right;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:420px}
.n{left:0;right:0;top:1150px;text-align:center;font:300 170px/1 MS;letter-spacing:-4px;background:#fff}
.u{left:0;right:0;top:1350px;text-align:center;font:800 46px TJ,MS}
.f{left:110px;right:110px;top:1450px;text-align:center;font:500 34px/1.6 TJ,MS;color:#555}.f b{color:#B99A5B}
.s{left:100px;right:100px;top:1680px;text-align:center;font:500 21px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div><div class="abs h a">كم عقد إيجار سكني<br><span>نشط في أبوظبي؟</span></div>
<div class="abs sv">{_svg(1080,720,sv)}</div>
<div class="abs n">233,000</div>
<div class="abs u a">عقد إيجار سكني نشط</div>
<div class="abs f a">بقيمة <b>{N('9.3')} مليار درهم</b> في النصف الأول من {N('2026')}</div>
<div class="abs s">Source: ADREC, Abu Dhabi Real Estate Market Report H1 2026</div>''',story=True)

# S5 checklist inside a moving box
K=['صوّر كل غرفة بالتاريخ','سجّل قراءة العدادات','جرّب المكيفات والسخانات','افتح الحنفيات وشيّك التصريف','احفظ نسخة العقد المسجّل']
page('s5.html',SC+'''
.k{left:0;right:0;top:265px;text-align:center}.h{left:0;right:0;top:305px;text-align:center;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:560px}.ls{left:180px;right:250px;top:830px}
.i{display:flex;direction:rtl;align-items:center;gap:24px;height:128px;border-bottom:1px solid #E6DAC0;font:700 35px TJ,MS}.i:last-child{border:0}
.i b{width:46px;height:46px;border:2.5px solid #B99A5B;border-radius:8px;flex:none}
.s{left:100px;right:100px;top:1680px;text-align:center;font:500 21px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">MOVE-IN CHECKLIST</span></div><div class="abs h a">استلمت المفتاح؟<br><span>سوّ هذي أول يوم</span></div>
<div class="abs sv">{_svg(1080,1120,DEFS+sun(540,560,520)+moving_box(140,230,700,780))}</div>
<div class="abs ls">{''.join(f'<div class="i"><b></b>{t}</div>' for t in K)}</div>
<div class="abs s">General guidance · Livana Real Estate</div>''',story=True)

# S6 teaser of post 2 (19:30) viewfinder over a room
page('s6.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 80px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:620px}.q{left:0;right:0;top:1380px;text-align:center;font:300 150px/1 MS;color:#B99A5B}
.cta{left:0;right:0;top:1620px;text-align:center}
''',f'''<div class="abs k"><span class="kick">TONIGHT · AT THE VIEWING</span></div><div class="abs h a">الصور حلوة<br><span>بس شو ما تبيّنه؟</span></div>
<div class="abs sv">{_svg(1080,700,DEFS+sun(540,350,330)+living_room(150,110,780,460)+viewfinder(90,50,900,600))}</div>
<div class="abs q">4</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">شوف بوست الليلة</span></div>''',story=True)
