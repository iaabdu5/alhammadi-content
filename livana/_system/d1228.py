from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Abu Dhabi Media Office / Department of Municipalities and Transport, 25 Dec 2026 · Gulf News · Drawing is an impression'
S2='Source: TradeArabia, 16 Dec 2026 · Gulf Daily News, 17 Dec 2026 · Masdarak · Drawing is an impression'
H='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}.en{right:90px;font:500 26px CG;font-style:italic;color:#888}'

# ---------- POST A (12:30) Monday "Discover": Saadiyat Cultural District cooled walkway ----------
# a1: centred headline, full-width canopy drawing, museum name strip with gold dots, big thin 3.5 km bottom-left + note right
page('a1.html','''
.k{left:0;right:0;top:205px;text-align:center}
.h{left:0;right:0;top:245px;text-align:center;font:800 66px/1.22 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:420px;text-align:center;font:500 26px CG;font-style:italic;color:#888}
.sv{left:0;top:470px}
.ms{left:90px;right:90px;top:1085px;display:flex;justify-content:space-between;align-items:center;direction:rtl}
.ms div{text-align:center}.ms b{display:block;font:800 26px TJ,MS}.ms i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.ms s{width:10px;height:10px;border-radius:50%;background:#B99A5B}
.hr{left:90px;right:90px;top:1060px}
.bg{left:90px;top:1170px}.bg b{font:300 86px/1 MS;letter-spacing:-2px}.bg b small{font-size:34px;color:#B99A5B;letter-spacing:0}
.bn{right:90px;top:1180px;width:520px;text-align:right;font:500 22px/1.5 TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">DISCOVER WITH LIVANA · SAADIYAT</span></div>
<div class="abs h a">ممر مبرّد<br><span>بين متاحف السعديات</span></div>
<div class="abs en">A cooled walkway in the Saadiyat Cultural District</div>
<div class="abs sv">{cooled_walk_scene(1080,580)}</div>
<div class="abs hl hr"></div>
<div class="abs ms a"><div><b>اللوفر أبوظبي</b><i>LOUVRE ABU DHABI</i></div><s></s><div><b>تيم لاب فينومينا</b><i>TEAMLAB PHENOMENA</i></div><s></s><div><b>جوجنهايم أبوظبي</b><i>GUGGENHEIM ABU DHABI</i></div></div>
<div class="abs bg"><b dir="ltr">3.5<small> km</small></b></div>
<div class="abs bn a">طول المسار تقريباً بعد اكتمال كل المراحل، والممر المفتوح الحين هو المرحلة الأولى</div>
<div class="src">{S1}</div>''')

# a2: illustrative route map (solid open phase, dashed later phases) + 3 number columns with thin gold top rule
cols=[('260','هيكل مخصص','CUSTOM STRUCTURES'),('800+','شجرة وشجيرة','TREES & SHRUBS'),('8,200+','متر مربع مزروع','SQ M PLANTED')]
cc=''.join(f'<div class="abs cl a" style="right:{90+i*310}px"><b dir="ltr">{n}</b><span>{a}</span><i>{e}</i></div>' for i,(n,a,e) in enumerate(cols))
page('a2.html',H+'''
.h{font-size:58px}
.mp{left:90px;top:400px}
.nl{font:700 20px TJ,MS;text-align:center;width:200px}.nl i{display:block;font:500 10px MS;letter-spacing:2px;color:#B99A5B;font-style:normal}
.lg{left:90px;top:900px;font:500 13px MS;letter-spacing:3px;color:#888;direction:ltr}.lg b{display:inline-block;width:46px;height:3px;background:#B99A5B;vertical-align:middle;margin-right:10px}.lg u{display:inline-block;width:46px;border-top:3px dashed #B99A5B;vertical-align:middle;margin:0 10px 0 34px;text-decoration:none}
.cl{top:980px;width:280px;border-top:2px solid #B99A5B;padding-top:20px;text-align:right}
.cl b{display:block;font:300 62px/1 MS;letter-spacing:-2px;white-space:nowrap}.cl span{display:block;font:800 25px TJ,MS;margin-top:12px}.cl i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:6px}
.nt{left:90px;right:90px;top:1215px;text-align:right;font:500 20px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">THE ROUTE · BY THE NUMBERS</span></div>
<div class="abs h a">ظل وخضرة<br><span>على طول الطريق</span></div>
<div class="abs mp">{_svg(900,500,route_map(900,500))}</div>
<div class="abs nl a" style="left:120px;top:850px">اللوفر<i>LOUVRE</i></div>
<div class="abs nl a" style="left:420px;top:510px">تيم لاب<i>TEAMLAB</i></div>
<div class="abs nl a" style="left:690px;top:790px">جوجنهايم<i>GUGGENHEIM</i></div>
<div class="abs lg"><b></b>PHASE 1 · OPEN<u></u>LATER PHASES · ~3.5 KM IN TOTAL</div>
{cc}
<div class="abs nt a">الخريطة توضيحية · Illustrative map, not to scale</div>
<div class="src">{S1}</div>''')

# a3: big canopy cross-section (sun rays reflected, mist below) left + 3 numbered "how it works" rows right + pill
hw=[('طبقة عاكسة للحرارة','تقلل امتصاص الحرارة في المظلات','REFLECTIVE COATING'),('رذاذ ماء عالي الضغط','يشتغل حسب الحرارة والرطوبة وسرعة الرياح واتجاهها','SMART MISTING'),('إضاءة ذكية','للمشي المريح في المساء','SMART LIGHTING')]
rw=''.join(f'<div class="abs rw a" style="top:{470+i*185}px"><em dir="ltr">{i+1}</em><b>{a}</b><span>{b}</span><i>{e}</i></div>' for i,(a,b,e) in enumerate(hw))
page('a3.html',H+'''
.h{font-size:58px}
.sv{left:30px;top:380px}
.rw{right:90px;width:500px;text-align:right;padding-right:86px}
.rw em{position:absolute;right:0;top:0;width:62px;height:62px;border-radius:50%;border:2px solid #B99A5B;text-align:center;font:300 34px/58px MS;color:#B99A5B;font-style:normal}
.rw b{display:block;font:800 30px TJ,MS}.rw span{display:block;font:500 22px/1.45 TJ,MS;color:#666;margin-top:6px}.rw i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:8px}
.bx{left:90px;right:90px;top:1040px;text-align:right;font:500 24px/1.6 TJ,MS;color:#444;border:1.5px solid #E6DAC0;padding:18px 26px}.bx b{color:#B99A5B}
.cta{left:0;right:0;top:1195px;text-align:center}
''',f'''<div class="abs k"><span class="kick">HOW IT KEEPS YOU COOL</span></div>
<div class="abs h a">كيف يبرّد<br><span>الممر؟</span></div>
<div class="abs sv">{_svg(460,640,reflect_canopy(230,300,400))}</div>
{rw}
<div class="abs bx a"><b>ليش يهمك؟</b> وانت تختار بيتك، الأماكن اللي تقدر تمشي فيها براحة طول السنة تفرق في جودة الحياة اليومية</div>
<div class="abs cta a"><span class="pill">تفكر تسكن في السعديات؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# ---------- POST B (19:30) carousel: Royal Development, 3 projects on Al Reem, contracts AED 1bn+ ----------
page('b1.html',H+'''
.h{top:250px;font-size:64px}
.bg{left:90px;top:450px}.bg i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal}.bg b{display:block;font:300 120px/1 MS;letter-spacing:-3px;margin-top:8px}.bg b small{font-size:44px;color:#B99A5B;letter-spacing:0}
.sb{right:90px;top:470px;width:470px;text-align:right;font:500 25px/1.55 TJ,MS;color:#555}
.sv{left:0;top:640px;transform:scale(0.88);transform-origin:50% 0}
.st{left:90px;right:90px;top:1150px;display:flex;justify-content:space-between;direction:rtl;border-top:1.5px solid #E6DAC0;padding-top:18px}
.st div{text-align:right}.st b{display:block;font:300 48px/1 MS;letter-spacing:-1px}.st span{display:block;font:700 22px TJ,MS;margin-top:6px}
''',f'''<div class="abs k"><span class="kick">AL REEM ISLAND · CONSTRUCTION</span></div>
<div class="abs h a">عقود بناء<br><span>3 مشاريع في الريم</span></div>
<div class="abs bg"><i>CONTRACTS WORTH</i><b dir="ltr"><small>AED </small>1BN+</b></div>
<div class="abs sb a">رويال للتطوير القابضة أرست عقود البناء الرئيسية لثلاثة مشاريع سكنية بعلامات فندقية في جزيرة الريم</div>
<div class="abs sv">{reem_trio_scene(1080,560)}</div>
<div class="abs st a"><div><b dir="ltr">1,364</b><span>وحدة سكنية</span></div><div><b dir="ltr">3</b><span>مشاريع</span></div><div><b dir="ltr">2</b><span>مقاولين من أبوظبي</span></div></div>
<div class="src">{S2}</div>''')

pr=[('راديسون ريزيدنسز الريم','RADISSON RESIDENCES AL REEM ISLAND',925,'3 أبراج: استوديو إلى 3 غرف + تاون هاوس','أبوظبي لاند للمقاولات العامة'),('روتانا ريزيدنسز الجنوبي','ROTANA RESIDENCES SOUTH',242,'استوديو إلى 3 غرف + بنتهاوس دوبلكس','أبوظبي لاند للمقاولات العامة'),('روتانا ريزيدنسز الشمالي','ROTANA RESIDENCES NORTH',197,'1 إلى 3 غرف + بنتهاوس دوبلكس 4 غرف','الديار للمقاولات العامة')]
bars=''
for i,(a,e,n,t,c) in enumerate(pr):
    w=round(880*n/925)
    bars+=f'''<div class="abs pr a" style="top:{450+i*215}px"><b>{a}</b><i>{e}</i>
<div class="br"><div style="width:{w}px"></div></div><em dir="ltr">{n:,}</em><span>{t}</span><u>المقاول: {c}</u></div>'''
page('b2.html',H+'''
.h{font-size:56px}
.pr{left:100px;right:100px;height:200px;text-align:right}
.pr b{display:block;font:800 28px TJ,MS}.pr i{display:block;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px;direction:ltr;text-align:right}
.br{position:relative;margin-top:14px;height:30px;direction:rtl}.br div{height:30px;background:#B99A5B;border-radius:0 0 0 0}
.pr em{position:absolute;left:0;top:0;font:300 52px/1 MS;font-style:normal}
.pr span{display:block;font:500 21px TJ,MS;color:#555;margin-top:12px}.pr u{display:block;text-decoration:none;font:500 19px TJ,MS;color:#999;margin-top:4px}
.nt{left:90px;right:90px;top:1080px;text-align:right;font:500 23px/1.6 TJ,MS;color:#444;background:#FAF6EE;padding:16px 24px;border-right:4px solid #B99A5B}
.cta{left:0;right:0;top:1196px;text-align:center}
''',f'''<div class="abs k"><span class="kick">UNITS PER PROJECT</span></div>
<div class="abs h a">المشاريع الثلاثة<br><span>بالأرقام</span></div>
{bars}
<div class="abs nt a">مشروعي روتانا انباعوا بالكامل بعد الإطلاق بفترة قصيرة. ترسية عقد البناء الرئيسي خطوة مهمة يتابعها مشتري الخارطة</div>
<div class="abs cta a"><span class="pill">تبي تعرف أكثر عن الريم؟ راسلنا</span></div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
# s1 good morning: bench under a tree + misting canopy, big soft sun, title centred below a gold rule pair
page('s1.html',SC+'''
.sv{left:0;top:330px}
.t{left:0;right:0;top:1180px;text-align:center}.t b{display:block;font:800 100px/1.15 TJ,MS}.t b span{color:#B99A5B}.t i{display:block;font:500 32px CG;font-style:italic;color:#888;margin-top:16px}
.rl{left:340px;right:340px;top:1150px;height:1.5px;background:#B99A5B}
.dy{left:0;right:0;top:1520px;text-align:center;font:700 34px TJ,MS;color:#555}
''',f'''<div class="abs sv">{_svg(1080,800,DEFS+sun(560,300,260)+f'<circle cx="560" cy="300" r="90" fill="#fff"/>'+mist_canopy(300,700,300,380,True,2)+tree(820,700,240,90)+bench(440,700,240)+birds(700,170))}</div>
<div class="abs rl"></div>
<div class="abs t a"><b>صباح الخير<br><span>يا أبوظبي</span></b><i>Good morning · Happy Monday</i></div>
<div class="abs dy a">مشية الصبح ونفس جديد للأسبوع 🤍</div>''',story=True)

# s2 word of the day WALKABILITY with footprints climbing diagonally
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}
.wd{right:110px;top:380px;text-align:right}.wd b{display:block;font:300 78px MS;letter-spacing:6px}.wd span{display:block;font:800 74px TJ;color:#B99A5B;margin-top:6px}.wd i{display:block;font:500 28px CG;font-style:italic;color:#999;margin-top:6px}
.df{left:110px;right:110px;top:1250px;text-align:right;font:500 36px/1.6 TJ,MS;border-right:4px solid #B99A5B;padding-right:28px}
.ex{left:110px;right:110px;top:1500px;text-align:right;font:500 27px/1.6 TJ,MS;color:#555;background:#FAF6EE;padding:20px 26px}.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs wd"><b>WALKABILITY</b><span>قابلية المشي</span><i>/ˌwɔː-kə-ˈbɪl-ə-ti/ · noun</i></div>
<div class="abs sv">{_svg(1080,1920,footprints(180,1150,560,700,8)+mist_canopy(820,1170,260,330,True,5)+tree(680,1170,140,52)+'<path d="M120 1170 H960"/>')}</div>
<div class="abs df a">سهولة إنك توصل لاحتياجاتك اليومية مشي: ظل، أرصفة آمنة، وخدمات قريبة</div>
<div class="abs ex a"><b>مثال:</b> المجتمعات اللي فيها ممرات مظللة وخدمات قريبة تكون أسهل للحياة اليومية</div>''',story=True)

# s3 teaser post A (12:30): giant single canopy with mist + 3 museum dots
page('s3.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1390px;text-align:center}.n b{display:block;font:300 130px/1 MS;letter-spacing:-3px}.n b small{font-size:50px;color:#B99A5B;letter-spacing:0}.n i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1640px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · SAADIYAT</span></div>
<div class="abs h a">3 متاحف<br><span>وممر واحد مبرّد</span></div>
<div class="abs sv">{_svg(1080,1920,mist_canopy(540,1300,640,620,True,7)+person(400,1300,1.1)+person(690,1300,1)+'<path d="M120 1300 H960" stroke-width="2.6"/>')}</div>
<div class="abs n"><b dir="ltr">3.5<small> km</small></b><i>FULL ROUTE · ALL PHASES</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: giant 800+ above a planted strip of small trees (10 trees = illustration)
trees=''.join(tree(130+k*92,1260,110+(k%3)*26,34+(k%2)*8) for k in range(10))
page('s4.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}
.q{left:0;right:0;top:370px;text-align:center;font:800 64px TJ;color:#B99A5B}
.bg{left:0;right:0;top:560px;text-align:center}.bg b{display:block;font:300 230px/1 MS;letter-spacing:-6px}.bg span{display:block;font:800 44px/1.35 TJ;margin-top:16px}.bg i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:12px}
.tx{left:110px;right:110px;top:1360px;text-align:center;font:500 32px/1.6 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs q a">تدري؟</div>
<div class="abs bg a"><b dir="ltr">800+</b><span>شجرة وشجيرة على الممر المبرّد</span><i>TREES & SHRUBS · SAADIYAT CULTURAL DISTRICT</i></div>
<div class="abs sv">{_svg(1080,1920,trees+'<path d="M90 1260 H990" stroke-width="2.4"/><path d="M130 1280 H950" stroke="#D9C7A0"/>')}</div>
<div class="abs tx a">أنواع محلية تتحمل الجفاف، على مساحة تتجاوز {N('8,200 m²')}، حسب دائرة البلديات والنقل</div>''',story=True)

# s5 checklist on a dashed walking route (dots on a vertical dashed line), framed in a tall rounded card
items=['ظل وأشجار على الطريق','المسجد والمدرسة والبقالة قريبة مشي؟','أرصفة وممرات مشاة آمنة','إضاءة كافية في الليل','زر الحي في أوقات مختلفة']
rows=''.join(f'<div class="abs ck a" style="top:{830+i*150}px"><s></s>{t}</div>' for i,t in enumerate(items))
page('s5.html',SC+'''
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 70px/1.25 TJ,MS}.h span{color:#B99A5B}
.cd{left:140px;right:140px;top:740px;height:820px;border:1.5px solid #B99A5B;border-radius:40px}
.ln{right:236px;top:800px;height:680px;border-right:3px dashed #D9C7A0}
.ck{left:200px;right:210px;text-align:right;font:700 31px/1.3 TJ,MS;padding-right:60px}
.ck s{position:absolute;right:10px;top:4px;width:30px;height:30px;border:3px solid #B99A5B;border-radius:50%;background:#fff}
.ft{left:0;right:0;top:1640px;text-align:center;font:500 28px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST</span></div>
<div class="abs h a">تمشّى في الحي<br><span>قبل ما تشتري</span></div>
<div class="abs cd"></div><div class="abs ln"></div>
{rows}
<div class="abs ft a">إرشادات عامة · احفظها لزيارتك الجاية 🤍</div>''',story=True)

# s6 teaser post B (19:30): Al Reem towers drawing + 1,364
page('s6.html',SC+'''.sv{left:0;top:760px}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:1380px;text-align:center}.n b{display:block;font:300 180px/1 MS;letter-spacing:-5px}.n i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.cta{left:0;right:0;top:1660px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · AL REEM</span></div>
<div class="abs h a">3 مشاريع في الريم<br><span>رست عقود البناء</span></div>
<div class="abs sv">{reem_trio_scene(1080,600)}</div>
<div class="abs n"><b dir="ltr">1,364</b><i>HOMES · 3 PROJECTS · AL REEM</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
