from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Sources: Modon (Reem Island page), The National, Abu Dhabi Media Office · General guidance'
HEAD='''.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}'''

# ---------- A1 cover: panoramic Reem drawing in a rounded-top window + title under ----------
page('a1.html','''
.k{left:0;right:0;top:205px;text-align:center}
.pan{left:60px;top:250px;width:960px;height:560px;border:1.5px solid #B99A5B;border-radius:480px 480px 0 0;overflow:hidden;outline:1px solid #E6DAC0;outline-offset:10px}
.pan svg{margin-left:-60px}
.h{left:0;right:0;top:850px;text-align:center;font:800 76px/1.2 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:960px;text-align:center;font:300 34px MS;letter-spacing:16px;color:#111}
.d{left:0;right:0;top:1030px;text-align:center;font:500 26px/1.5 TJ,MS;color:#666}
.q{left:0;right:0;top:1150px;text-align:center;font:800 28px TJ,MS;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">DISCOVER WITH LIVANA · اكتشف مع ليفانا</span></div>
<div class="abs pan">{reem_scene(1080,560)}</div>
<div class="abs h a">جزيرة <span>الريم</span></div>
<div class="abs en">AL REEM ISLAND</div>
<div class="abs d a">جزيرة متكاملة على بعد دقائق من وسط أبوظبي</div>
<div class="abs q a">اسحب وتعرّف عليها ←</div>
<div class="src">{SRC}</div>''')

# ---------- A2 transit-line map of districts & landmarks ----------
ST=[('شمس أبوظبي','SHAMS ABU DHABI','أبراج سكنية وشمس بوتيك للتسوّق اليومي'),
    ('مارينا سكوير وتموح','MARINA SQUARE · TAMOUH','من أوائل المشاريع على الجزيرة، على الواجهة البحرية'),
    ('نجمة أبوظبي','NAJMAT ABU DHABI','أبراج ومدارس، منها حرم مدرسة جيمس العالمية'),
    ('حديقة الريم المركزية','REEM CENTRAL PARK','مساحات خضراء وممشى وسط الجزيرة'),
    ('ريم مول','REEM MALL','أكثر من 400 علامة تجارية و85 مطعم ومقهى')]
rows=''.join(f'<div class="st a" style="top:{520+i*150}px"><p>{a}</p><span>{d}</span><i>{e}</i></div>' for i,(a,e,d) in enumerate(ST))
page('a2.html',HEAD+'''
.ln{right:90px;top:0}
.st{position:absolute;right:230px;left:90px;height:130px;text-align:right;transform:translateY(-30px)}
.st p{font:800 34px TJ,MS}.st span{display:block;font:500 24px/1.4 TJ,MS;color:#555;margin-top:4px}
.st i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.nt{left:90px;top:1200px;font:500 18px TJ,MS;color:#999;direction:rtl}
''',f'''<div class="abs k"><span class="kick">WHAT'S ON THE ISLAND</span></div>
<div class="abs h a">شو تلقى في الريم؟<br><span>أحياء ومعالم</span></div>
<div class="abs en">Districts & landmarks at a glance</div>
<div class="abs ln">{_svg(140,1200,line_map(70,520,600,5,(0,4)))}</div>
{rows}
<div class="abs nt">ترتيب توضيحي، مو خريطة</div>
<div class="src">{SRC}</div>''')

# ---------- A3 big numbers left + life rows right ----------
LF=[('مدارس وجامعة','EDUCATION','جامعة السوربون أبوظبي ومدرسة ريبتون على الجزيرة نفسها'),
    ('صحة','HEALTHCARE','مستشفى الريم ومركز برجيل على الجزيرة'),
    ('جسور','CONNECTIONS','جسور تربط الجزيرة بجزيرة أبوظبي والمارية والسعديات'),
    ('تملّك حر','FREEHOLD','منطقة استثمارية: غير المواطنين يقدرون يتملكون')]
lr=''.join(f'<div class="r a"><p>{a}</p><span>{d}</span><i>{e}</i></div>' for a,e,d in LF)
page('a3.html',HEAD+'''
.col{left:90px;top:500px;width:330px}
.col div{border-top:1px solid #E6DAC0;padding:26px 0 30px}
.col b{display:block;font:300 120px/1 MS;letter-spacing:-3px}.col b sup{font-size:50px;color:#B99A5B;vertical-align:top}
.col p{font:700 26px TJ,MS;direction:rtl;text-align:left;margin-top:6px}.col i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.vr{left:470px;top:500px;width:1px;height:640px;background:#E6DAC0}
.rs{right:90px;top:500px;width:470px}
.r{text-align:right;padding:0 0 26px;margin-bottom:26px;border-bottom:1px dotted #CDB98E}
.r p{font:800 30px TJ,MS}.r span{display:block;font:500 22px/1.45 TJ,MS;color:#555;margin-top:4px}
.r i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">LIFE ON REEM</span></div>
<div class="abs h a">الحياة اليومية<br><span>كل شي قريب</span></div>
<div class="abs en">Everyday life on the island</div>
<div class="abs col"><div><b>400<sup>+</sup></b><p class="a">علامة تجارية في ريم مول</p><i>BRANDS · REEM MALL</i></div><div><b>85<sup>+</sup></b><p class="a">مطعم ومقهى</p><i>RESTAURANTS & CAFÉS</i></div></div>
<div class="abs vr"></div>
<div class="abs rs">{lr}</div>
<div class="src">{SRC}</div>''')

# ---------- A4 suits you if / check before + CTA ----------
OK=['تبي شقة في قلب المدينة وقريب من الدوام','تحب الواجهة البحرية والمشي','عندك عيال وتبي مدارس قريبة','مستثمر وتبي منطقة تملّك حر']
CK=['الطريق وقت الذروة من وإلى الدوام','رسوم الخدمات السنوية للمبنى','عدد المواقف المخصّصة لك','اتجاه الإطلالة والمشاريع اللي جنبك']
li=lambda L,m:''.join(f'<li><b>{m}</b><span>{t}</span></li>' for t in L)
page('a4.html',HEAD+'''
.box{top:510px;width:430px;height:520px;border:1.5px solid #B99A5B;padding:70px 34px 20px}
.box.r1{right:90px}.box.l1{left:90px;border-color:#D9C7A0}
.box h3{position:absolute;top:-24px;right:30px;background:#fff;padding:0 16px;font:800 34px TJ,MS}
.box em{position:absolute;top:24px;right:46px;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.box ul{list-style:none;direction:rtl}
.box li{display:flex;gap:16px;align-items:flex-start;margin-bottom:30px;font:500 25px/1.45 TJ,MS}
.box li b{flex:none;width:38px;height:38px;border-radius:50%;border:1.5px solid #B99A5B;color:#B99A5B;font:600 24px/35px MS;text-align:center}
.l1 li b{border-radius:4px}
.cta{left:0;right:0;top:1110px;text-align:center}
''',f'''<div class="abs k"><span class="kick">IS REEM FOR YOU?</span></div>
<div class="abs h a">الريم تناسبك؟<br><span>وقبل لا تشتري</span></div>
<div class="abs en">Who it suits · What to check</div>
<div class="abs box r1 a"><h3>تناسبك إذا</h3><em>SUITS YOU IF</em><ul>{li(OK,'+')}</ul></div>
<div class="abs box l1 a"><h3>تأكد من</h3><em>CHECK FIRST</em><ul>{li(CK,'!')}</ul></div>
<div class="abs cta"><span class="pill a">تدور بيت في الريم؟ راسلنا</span></div>
<div class="src">{SRC}</div>''')

# ---------- B1 (19:30 single): living on an island, 4 checks with road-sign diamonds ----------
IT=[('جرّب الطريق وقت الذروة','PEAK-HOUR ROUTE','روح من الوحدة لدوامك الساعة 7:30 الصبح وشوف الجسر والزحمة بنفسك'),
    ('المواقف في العقد','PARKING','كم موقف مخصّص لك؟ ووين مواقف الضيوف؟ خلها مكتوبة'),
    ('الإطلالة اللي بتدوم','THE VIEW','بحر ولا مدينة؟ واسأل عن الأراضي الفاضية اللي قدامك'),
    ('مشي لاحتياجاتك','WALKABILITY','السوبرماركت والمدرسة والعيادة: كم دقيقة مشي من الباب؟')]
rw=''.join(f'<div class="r"><div class="dm">{_svg(130,130,road_diamond(65,65,58))}<b>{i+1}</b></div><div class="tx a"><p>{a}</p><span>{d}</span><i>{e}</i></div></div>' for i,(a,e,d) in enumerate(IT))
page('b1.html',HEAD+'''
.rs{left:90px;right:90px;top:470px}
.r{display:flex;align-items:center;gap:30px;height:150px;flex-direction:row-reverse}
.dm{position:relative;width:130px;height:130px;flex:none}.dm b{position:absolute;inset:0;text-align:center;font:300 48px/130px MS}
.tx{flex:1;text-align:right}.tx p{font:800 32px TJ,MS}.tx span{display:block;font:500 23px/1.45 TJ,MS;color:#555;margin-top:4px}
.tx i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px;direction:ltr;text-align:right}
.br{left:0;top:1080px}
''',f'''<div class="abs k"><span class="kick">LIVING ON AN ISLAND</span></div>
<div class="abs h a">ساكن على جزيرة؟<br><span>4 أشياء جرّبها قبل</span></div>
<div class="abs en">4 checks before you buy on an island</div>
<div class="abs rs">{rw}</div>
<div class="abs br">{island_bridge(1080,200)}</div>
<div class="src">General guidance · Livana Real Estate</div>''')

# ================= STORIES =================
# S1 good morning in a postage stamp
page('s1.html',SC+'''
.st{left:0;top:330px}
.dr{left:150px;top:400px;width:780px;height:820px;overflow:hidden}
.dr svg{margin-left:-150px}
.pr{left:170px;top:1150px;font:600 20px MS;letter-spacing:4px;color:#B99A5B}
.val{right:180px;top:1150px;font:300 40px MS;color:#B99A5B}
.h{left:0;right:0;top:1340px;text-align:center;font:800 84px/1.2 TJ,MS}
.h2{left:0;right:0;top:1450px;text-align:center;font:700 44px TJ,MS;color:#B99A5B}
.en{left:0;right:0;top:1530px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs st">{_svg(1080,960,stamp(120,10,840,900,12))}</div>
<div class="abs dr">{_svg(1080,820,'<g transform="translate(0,130)">'+reem_scene(1080,560).split('>',1)[1].rsplit('</svg>',1)[0]+'</g>')}</div>
<div class="abs pr">AL REEM ISLAND · ABU DHABI</div><div class="abs val">14.12</div>
<div class="abs h a">صباح الخير</div>
<div class="abs h2 a">من جزيرة الريم</div>
<div class="abs en">Good morning from Al Reem Island</div>''',story=True)

# S2 word of the day on a street sign
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sg{left:0;top:420px}
.w{left:0;right:0;top:500px;text-align:center;font:500 54px MS;letter-spacing:6px}
.wa{left:0;right:0;top:600px;text-align:center;font:800 70px TJ,MS;color:#B99A5B}
.m{left:120px;right:120px;top:1230px;text-align:center;font:500 36px/1.6 TJ,MS}
.ex{left:150px;right:150px;top:1480px;text-align:center;font:500 28px/1.5 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sg">{_svg(1080,760,street_sign(130,20,820,300,420))}</div>
<div class="abs w">INVESTMENT ZONE</div>
<div class="abs wa a">منطقة استثمارية</div>
<div class="abs m a">مناطق محدّدة في أبوظبي يقدر فيها غير المواطنين يتملّكون العقار تملّك حر</div>
<div class="abs ex a">مثال: جزيرة الريم والسعديات وجزيرة ياس من المناطق الاستثمارية</div>''',story=True)

# S3 teaser post 1: line map
page('s3.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.ln{left:0;top:600px}
.lb{position:absolute;left:540px;font:700 34px TJ,MS;direction:rtl;text-align:left;width:400px}
.lb i{display:block;font:500 13px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;direction:ltr}
.cta{left:0;right:0;top:1560px;text-align:center}
''',f'''<div class="abs k"><span class="kick">DISCOVER WITH LIVANA</span></div>
<div class="abs h a">اكتشف معنا<br><span>جزيرة الريم</span></div>
<div class="abs ln">{_svg(1080,860,line_map(480,40,760,5,(0,4)))}</div>
{''.join(f'<div class="lb" style="top:{600+40+i*190-30}px;left:{560}px">{a}<i>{e}</i></div>' for i,(a,e,d) in enumerate(ST))}
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">البوست الجديد على الصفحة الحين</span></div>''',story=True)

# S4 did-you-know: podium top 3 areas 9M 2026
page('s4.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.h{left:0;right:0;top:350px;text-align:center;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.pd{left:0;top:700px}
.v{position:absolute;width:280px;text-align:center}
.v b{display:block;font:300 66px/1 MS}.v em{font:500 14px MS;letter-spacing:4px;color:#999;font-style:normal}
.v p{font:800 32px TJ,MS;margin-top:14px}
.rk{position:absolute;width:280px;text-align:center;font:300 90px MS;color:#B99A5B}
.s{left:120px;right:120px;top:1560px;text-align:center;font:500 24px/1.5 TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div>
<div class="abs h a">الريم في المركز الأول<br><span>بقيمة الصفقات في 9 شهور</span></div>
<div class="abs pd">{_svg(1080,800,winners_podium(120,780,280,(360,270,200)))}</div>
<div class="v a" style="left:400px;top:880px"><b>29.86</b><em>BILLION AED</em><p>جزيرة الريم</p></div>
<div class="v a" style="left:120px;top:970px"><b>28.62</b><em>BILLION AED</em><p>الحديريات</p></div>
<div class="v a" style="left:680px;top:1040px"><b>18.69</b><em>BILLION AED</em><p>السعديات</p></div>
<div class="rk" style="left:400px;top:1310px">1</div><div class="rk" style="left:120px;top:1340px">2</div><div class="rk" style="left:680px;top:1350px">3</div>
<div class="abs s a">أعلى المناطق بقيمة التصرفات العقارية، أول 9 شهور من 2026<br><span dir="ltr">Source: ADREC via Abu Dhabi Media Office, 7 Nov 2026</span></div>''',story=True)

# S5 checklist on index card with binder clip
CL=['زر الوحدة في وقت الذروة','افتح الدريشة واسمع الصوت','اسأل عن رسوم الخدمات','شيك المواقف والمخزن','اسأل عن المشاريع الجاية جنبك','جرّب ضغط المويه والتكييف']
page('s5.html',SC+'''
.cd{left:130px;top:420px;width:820px;height:1200px;background:#FBF7EE;border:1.5px solid #D9C7A0;transform:rotate(1.2deg);
 background-image:repeating-linear-gradient(#FBF7EE 0 119px,#E6DAC0 119px 120px);background-position:0 230px}
.cl{left:0;top:330px}
.h{left:180px;right:180px;top:500px;text-align:center;font:800 58px/1.3 TJ,MS}.h span{color:#B99A5B}
.it{position:absolute;right:200px;left:200px;font:500 36px TJ,MS;direction:rtl;display:flex;gap:24px;align-items:center}
.it b{width:46px;height:46px;border:2px solid #B99A5B;border-radius:6px;flex:none}
''',f'''<div class="abs cd"></div>
<div class="abs cl">{_svg(1080,140,binder_clip(540,130,190))}</div>
<div class="abs h a">شقة على جزيرة؟<br><span>شيك ليست المعاينة</span></div>
{''.join(f'<div class="it" style="top:{800+i*125}px"><b></b><span>{t}</span></div>' for i,t in enumerate(CL))}''',story=True)

# S6 teaser post 2: big diamond + bridge
page('s6.html',SC+'''
.dm{left:0;top:380px}
.n{left:0;right:0;top:600px;text-align:center;font:300 230px/1 MS}
.ni{left:0;right:0;top:830px;text-align:center;font:500 16px MS;letter-spacing:6px;color:#B99A5B}
.h{left:0;right:0;top:1040px;text-align:center;font:800 74px/1.3 TJ,MS}.h span{color:#B99A5B}
.br{left:0;top:1300px}
.cta{left:0;right:0;top:1580px;text-align:center}
''',f'''<div class="abs dm">{_svg(1080,620,road_diamond(540,310,280))}</div>
<div class="abs n">4</div><div class="abs ni">ISLAND CHECKS</div>
<div class="abs h a">ساكن على جزيرة؟<br><span>4 أشياء جرّبها قبل</span></div>
<div class="abs br">{island_bridge(1080,240)}</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">البوست نزل الحين</span></div>''',story=True)
