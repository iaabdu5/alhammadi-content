from v4 import *
from art import _svg
from art import *
import math
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
SRC='Sources: Etihad Rail via The National · Gulf Business, 6–7 Dec 2026 · Drawings are impressions'
HEAD='''.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.3 TJ,MS}.h span.g{color:#B99A5B}
.en{right:90px;top:400px;font:500 28px CG;font-style:italic;color:#888}'''
# A1 cover: train across dunes
sc=DEFS+sun(800,175,172)+f'<circle cx="800" cy="170" r="62" fill="#fff"/>'+dunes(1080,400,(250,200,90))+hsr_train(210,440,690,96)+palm(90,470,150,1)+palm(990,470,130,-1)+f'<path d="M0 478 H1080" stroke="{L}"/>'
page('a1.html','''
.k{left:0;right:0;top:215px;text-align:center}.h{left:0;right:0;top:250px;text-align:center;font:800 84px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:495px;display:flex;justify-content:center;align-items:baseline;gap:26px}.n b{font:300 230px/0.95 MS;letter-spacing:-8px}.n i{font:500 40px MS;letter-spacing:10px;color:#B99A5B;font-style:normal}
.sv{left:0;top:725px}
''',f'''<div class="abs k"><span class="kick">WEEKEND · LIFESTYLE</span></div>
<div class="abs h a">من أبوظبي لليوا<br><span>بالقطار</span></div>
<div class="abs n"><b>80</b><i>MINUTES</i></div>
<div class="abs sv">{_svg(1080,510,sc)}</div><div class="src">{SRC}</div>''')
# A2 departures board
R=[('مدينة زايد','MADINAT ZAYED','55','دقيقة تقريباً من أبوظبي'),('ليوا','LIWA','80','دقيقة تقريباً من أبوظبي'),('كل يوم','DAILY TRAINS','8','4 ذهاب و4 رجعة'),('مهرجان ليوا','FESTIVAL ENDS','03.01','آخر يوم، وبدأ 11 ديسمبر')]
page('a2.html',HEAD+'''
.bd{left:90px;right:90px;top:490px;border:3px solid #B99A5B;border-radius:22px;overflow:hidden}
.bh{background:#B99A5B;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:20px 34px;font:600 22px MS;letter-spacing:6px}.bh p{font:700 28px TJ;letter-spacing:0}
.r{display:flex;direction:rtl;align-items:center;justify-content:space-between;padding:0 34px;height:136px;border-bottom:1px solid #E6DAC0}.r:last-child{border:0}.r:nth-child(odd){background:#FDFBF6}
.r p{font:800 38px TJ,MS}.r i{font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}
.r div:last-child{text-align:left;direction:ltr;display:flex;align-items:center;gap:22px}.r b{font:300 84px/1 MS;letter-spacing:-2px}.r span{font:500 26px TJ,MS;color:#666;direction:rtl}
.leg{left:430px;width:14px;height:34px;background:#D9C7A0;top:456px}
.n{left:90px;right:90px;top:1145px;text-align:right;font:500 27px/1.5 TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">DEPARTURES</span></div>
<div class="abs h a">لوحة المغادرة<br><span class="g">من محطة مدينة محمد بن زايد</span></div>
<div class="abs en">From Mohamed Bin Zayed City station</div>
<div class="abs bd"><div class="bh"><span>ABU DHABI</span><p class="a">أبوظبي</p></div>{''.join(f'<div class="r"><div><p>{a}</p><i>{e}</i></div><div><b>{n}</b><span>{d}</span></div></div>' for a,e,n,d in R)}</div>
<div class="abs n a">المواعيد وأسعار التذاكر: من القنوات الرسمية لقطارات الاتحاد قبل لا تطلع</div>
<div class="src">{SRC}</div>''')
# A3 rings round the station
ox,oy=20,855
sv=DEFS+sun(ox+60,oy,300)
for r,f in ((440,'#fff'),(300,'#FDFAF3'),(165,'#FBF1DC')): sv+=f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="{f}" stroke="{G}" stroke-width="2.6" stroke-dasharray="{"0" if r==165 else "4 10"}"/>'
sv+=f'<g transform="translate({ox+78},{oy}) scale(.8)"><rect x="-52" y="-76" width="104" height="122" rx="22" fill="#fff" stroke-width="5"/><rect x="-34" y="-54" width="68" height="46" rx="6" fill="#F3E7CC"/><circle cx="-26" cy="20" r="8"/><circle cx="26" cy="20" r="8"/><path d="M-34 50 L-56 84 M34 50 L56 84 M-44 68 H44"/></g>'
Z=[('تمشي لها','WALKING DISTANCE','أسهل للدوام والسفر، بس اسأل عن الصوت والمواقف',165,-50),('دقايق بالسيارة','A SHORT DRIVE','هدوء أكثر، وتأكد إن عند المحطة مواقف كافية',300,0),('أبعد شوي','FURTHER OUT','شوف باص المحطة: وين يوقف؟ وكل كم دقيقة؟',440,42)]
lb=''
for (a,e,d,r,g),ty in zip(Z,(515,790,1015)):
    x,y=ox+r*math.cos(math.radians(g)),oy+r*math.sin(math.radians(g))
    ly=ty+36
    sv+=f'<path d="M{x} {y} L{490} {ly} H520" stroke="{G}"/><circle cx="{x}" cy="{y}" r="13" fill="{G}"/>'
    lb+=f'<div class="abs z a" style="top:{ty}px"><p>{a}</p><i>{e}</i><span>{d}</span></div>'
page('a3.html',HEAD+'''
.sv{left:0;top:0}.z{right:90px;width:450px;text-align:right}.z p{font:800 42px TJ,MS}.z i{display:block;font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin:6px 0 10px}.z span{font:500 29px/1.5 TJ,MS;color:#444}
.cta{right:90px;top:1215px}
''',f'''<div class="abs sv">{_svg(1080,1350,sv)}</div>
<div class="abs k"><span class="kick">HOME & STATION</span></div>
<div class="abs h a">بيت قريب من المحطة؟<br><span class="g">القرب درجات</span></div>
<div class="abs en">How close is close enough?</div>{lb}
<div class="src">General guidance · Livana Real Estate</div>''')
# B1 hopscotch
hs,pt,top=hopscotch(255,1195,134,(1,2,1,1))
T=[('جرّب المشوار بنفسك','WALK IT','من باب البيت لها، والطريق آمن للعيال؟'),('زورها العصر','VISIT AT PEAK','تشوف المواقف والضجة على حقيقتها'),('شو فيها؟','FACILITIES','ظل، ألعاب، ممشى، ملاعب، وإنارة بالليل'),('كم تبعد الوحدة عنها؟','POSITION','كل ما قربت، الإطلالة أحلى والصوت أعلى')]
num=''.join(f'<div class="abs num" style="left:{x-60:.0f}px;top:{y-50:.0f}px">{n}</div>' for (x,y),n in zip((pt[0],pt[1],pt[2],pt[3],pt[4]),('1','2','3','4','5')))
T.append(('منو يهتم فيها؟','UPKEEP','البلدية ولا رسوم الخدمات؟ اسأل أول'))
page('b1.html',HEAD+'''
.sv{left:0;top:0}.num{width:120px;text-align:center;font:300 84px/100px MS}.hm{left:155px;width:200px;top:%dpx;text-align:center;font:800 40px TJ;color:#B99A5B}
.q{right:90px;width:500px;text-align:right;display:flex;direction:rtl;gap:22px}.q b{font:300 54px/1 MS;color:#B99A5B;width:44px;flex:none;text-align:center}.q p{font:800 33px/1.2 TJ,MS}.q i{font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}.q span{display:block;font:500 25px/1.45 TJ,MS;color:#555;margin-top:2px}
'''%(top[1]-28),f'''<div class="abs sv">{_svg(1080,1350,DEFS+sun(255,720,240)+hs)}</div>{num}<div class="abs hm a">البيت</div>
<div class="abs k"><span class="kick">A PARK NEXT DOOR</span></div>
<div class="abs h a">حديقة جنب البيت؟<br><span class="g">{N('5')} خطوات قبل لا تختار</span></div>
<div class="abs en">Five hops before you choose the home</div>
{''.join(f'<div class="abs q" style="top:{470+i*154}px"><b>{i+1}</b><div class="a"><p>{a}</p><i>{e}</i><span>{d}</span></div></div>' for i,(a,e,d) in enumerate(T))}
<div class="src">General guidance · Livana Real Estate</div>''')
# ===== STORIES
page('s1.html',SC+'''
.sv{left:0;top:230px}.h{left:0;right:0;top:1370px;text-align:center;font:800 92px/1.2 TJ,MS}
.h2{left:0;right:0;top:1500px;text-align:center;font:700 42px TJ,MS;color:#B99A5B}.en{left:0;right:0;top:1575px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
''',f'''<div class="abs sv">{_svg(1080,1100,DEFS+sun(560,420,430)+balloon(560,330,225)+balloon(215,520,88)+balloon(900,250,62)+dunes(1080,1060,(250,190,100))+palm(120,1070,150,1)+palm(985,1070,120,-1))}</div>
<div class="abs h a">صباح الخير</div><div class="abs h2 a">خميس خفيف، والويكند على الباب</div><div class="abs en">Good morning, Abu Dhabi</div>''',story=True)
page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}.w{left:0;right:0;top:390px;text-align:center;font:300 104px/1 MS;letter-spacing:10px}
.wa{left:0;right:0;top:530px;text-align:center;font:800 64px TJ,MS;color:#B99A5B}.sv{left:0;top:680px}
.m{left:120px;right:120px;top:1360px;text-align:center;font:500 40px/1.6 TJ,MS}.ex{left:150px;right:150px;top:1535px;text-align:center;font:500 31px/1.6 TJ,MS;color:#777;border-top:1px solid #E6DAC0;padding-top:26px}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs w">WALKABILITY</div><div class="abs wa a">سهولة المشي</div>
<div class="abs sv">{_svg(1080,620,DEFS+sun(540,200,198)+midrise(70,330,190,230,4)+shop(330,330,1)+tree(600,330,150,58)+mosque(850,330,.62)+crosswalk(170,390,740,200,7)+person(470,520,1.5)+person(560,535,1.0))}</div>
<div class="abs m a">كم مشوار يومي تقدر تسويه مشي من باب بيتك: بقالة، مسجد، حديقة، مدرسة</div>
<div class="abs ex a">جرّبها قبل لا توقّع: امش المنطقة ربع ساعة</div>''',story=True)
page('s3.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 88px/1.25 TJ,MS}.h span{color:#B99A5B}
.n{left:0;right:0;top:590px;text-align:center;font:300 300px/1 MS;letter-spacing:-10px}.u{left:0;right:0;top:895px;text-align:center;font:500 38px MS;letter-spacing:14px;color:#B99A5B}
.sv{left:0;top:960px}.cta{left:0;right:0;top:1665px;text-align:center}
''',f'''<div class="abs k"><span class="kick">ABU DHABI → LIWA</span></div><div class="abs h a">وين الويكند؟<br><span>ليوا بالقطار</span></div>
<div class="abs n">80</div><div class="abs u">MINUTES</div>
<div class="abs sv">{_svg(1080,670,DEFS+sun(540,190,188)+dunes(1080,250,(120,100,40))+rail_persp(540,250,660,16,560))}</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">التفاصيل في البوست الجديد</span></div>''',story=True)
page('s4.html',SC+'''
.k{right:90px;top:290px}.h{right:90px;top:335px;text-align:right;font:800 70px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:590px}.n{width:260px;text-align:center;top:835px}.n b{display:block;font:300 250px/1 MS}.l{width:340px;text-align:center;top:1182px;font:800 36px TJ,MS}
.f{left:90px;right:90px;top:1370px;display:flex;direction:rtl;justify-content:space-between;text-align:center}.f b{display:block;font:300 64px/1.1 MS}.f p{font:700 30px TJ,MS;color:#555}
.s{left:100px;right:100px;top:1600px;text-align:center;font:500 21px MS;color:#999}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW? · هل تعرف؟</span></div><div class="abs h a">{N('12')} حديقة يديدة<br><span>في منطقتين بأبوظبي</span></div>
<div class="abs sv">{_svg(1080,720,DEFS+sun(540,330,330)+swing_set(110,40,860,630,((.3,.8),(.7,.8))))}</div>
<div class="abs n" style="left:238px">{'<b>5</b>'}</div><div class="abs n" style="left:582px"><b>7</b></div>
<div class="abs l a" style="left:198px">مدينة شخبوط</div><div class="abs l a" style="left:542px">مدينة الرياض</div>
<div class="abs f"><div><b dir="ltr">135,000+</b><p>متر مربع مساحتها</p></div><div><b>3,129</b><p>شجرة محلية</p></div></div>
<div class="abs s">Source: Department of Municipalities and Transport<br>via Gulf News and Emarat Al Youm, 16 Nov 2026</div>''',story=True)
K=['زور المنطقة الصبح والمغرب','جرّب طريق الدوام وقت الزحمة','امش لأقرب بقالة ومسجد','دوّر على مواقف للضيوف','اسأل واحد من الجيران','جرّب شبكة تلفونك داخل الوحدة']
page('s5.html',SC+'''
.k{left:0;right:0;top:265px;text-align:center}.h{left:0;right:0;top:305px;text-align:center;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:500px}.ls{left:190px;right:190px;top:690px}
.i{display:flex;direction:rtl;align-items:center;gap:28px;height:134px;border-bottom:1px solid #E6DAC0;font:700 38px TJ,MS}.i:last-child{border:0}.i b{width:48px;height:48px;border:2.5px solid #B99A5B;border-radius:10px;flex:none;background:#fff}
''',f'''<div class="abs k"><span class="kick">WEEKEND CHECKLIST</span></div><div class="abs h a">عجبتك منطقة؟<br><span>جرّبها هالويكند قبل لا تسكن</span></div>
<div class="abs sv">{_svg(1080,1220,notice_board(140,160,800,864))}</div>
<div class="abs ls">{''.join(f'<div class="i"><b></b>{t}</div>' for t in K)}</div>''',story=True)
hs,pt,top=hopscotch(540,1060,178,(1,2,1,1))
page('s6.html',SC+'''
.k{left:0;right:0;top:290px;text-align:center}.h{left:0;right:0;top:335px;text-align:center;font:800 78px/1.3 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:520px}.num{width:160px;text-align:center;font:300 120px/140px MS}.hm{left:390px;width:300px;text-align:center;font:800 58px TJ;color:#B99A5B}
.cta{left:0;right:0;top:1655px;text-align:center}
''',f'''<div class="abs k"><span class="kick">A PARK NEXT DOOR</span></div><div class="abs h a">حديقة جنب البيت؟<br><span>نط معانا {N('5')} خطوات</span></div>
<div class="abs sv">{_svg(1080,1110,DEFS+sun(540,600,420)+tree(150,1060,330,110)+tree(935,1060,270,92)+hs+'<path d="M30 1064 H1050" stroke-width="3"/>')}</div>
{''.join(f'<div class="abs num" style="left:{x-80:.0f}px;top:{520+y-70:.0f}px">{i+1}</div>' for i,(x,y) in enumerate(pt))}<div class="abs hm a" style="top:{520+top[1]-38:.0f}px">البيت</div>
<div class="abs cta"><span class="pill a" style="font-size:32px;padding:14px 34px">الخطوات في البوست الجديد</span></div>''',story=True)
