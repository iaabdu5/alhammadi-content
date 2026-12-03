from v4 import *
from art import _svg
GEN='General guidance, not legal or financial advice · Livana'
N=lambda s:f'<span dir="ltr">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'

CHECKS=[('المدرسة والدوام','جرّب المشوار وقت الزحمة الصبح، مو بالليل','School & commute at rush hour'),
        ('غرفة الخادمة والمخزن','شيّك المساحة والتهوية وموقع الحمام','Maid\'s room & storage'),
        ('المواقف','كم موقف مخصص للشقة؟ وهل فيه مواقف للضيوف؟','Allocated parking'),
        ('رسوم الخدمات','اطلب آخر فاتورة سنوية من البائع أو المطوّر','Annual service charges'),
        ('الاتجاه والإطلالة','وين تطلع الشمس؟ الغرف الغربية أحر بالصيف','Orientation & view'),
        ('مرافق المجمع','حديقة أطفال، مسبح، جيم، وأمن على مدار الساعة','Community amenities')]

# ---------- P1: polaroid cover with tape + giant thin 6 ----------
page('p1.html','''
.k{right:90px;top:205px}
.h{right:90px;top:248px;text-align:right;font:800 64px/1.3 TJ,MS}.h span{color:#B99A5B}
.pol{left:150px;top:560px;width:780px;height:640px;background:#fff;border:1.5px solid #E6DAC0;box-shadow:0 18px 40px rgba(120,95,40,.12);transform:rotate(-3deg);padding:34px 34px 0}
.ph{width:712px;height:470px;border:1.5px solid #B99A5B;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;background:#FFFDF8}
.ph svg{width:760px;height:395px}
.cap{margin-top:30px;text-align:center;font:500 30px CG;font-style:italic;color:#888}
.tape{width:150px;height:40px;background:rgba(217,199,160,.45);position:absolute;top:-18px}
.n{left:84px;top:200px;font:300 300px/1 MS}
.nl{left:96px;top:508px;font:500 18px MS;letter-spacing:6px;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">FAMILY HOME GUIDE</span></div>
<div class="abs h a">تنتقل مع العيلة؟<br><span>شيّك هالأشياء</span><br>قبل ما تشتري</div>
<div class="abs n">6</div><div class="abs nl">CHECKS</div>
<div class="abs pol"><div class="tape" style="left:60px;transform:rotate(-8deg)"></div><div class="tape" style="right:60px;transform:rotate(7deg)"></div>
<div class="ph">{raha_marina_scene(1080,560)}</div><div class="cap">Choosing a 3-bedroom home</div></div>
<div class="src">{GEN}</div>''')

# ---------- P2: winding route map with 6 stops ----------
stops=''
pts=[(820,420),(300,560),(820,700),(300,840),(820,980),(300,1120)]
path='M820 420 C 1000 480, 300 470, 300 560 S 820 620, 820 700 S 300 760, 300 840 S 820 900, 820 980 S 300 1040, 300 1120'
svg=_svg(1080,1350,f'<path d="{path}" stroke="#D9C7A0" stroke-width="2" stroke-dasharray="2 12"/>')
for i,((x,y),(t,d,e)) in enumerate(zip(pts,CHECKS)):
    fill='background:#B99A5B;color:#fff' if i==5 else ''
    if x>500:  # stop on right, text to its left
        txt=f'<div class="abs tx a" style="right:{1080-x+70}px;top:{y-48}px;text-align:right"><b>{t}</b>{d}<i style="text-align:right">{e}</i></div>'
    else:
        txt=f'<div class="abs tx a" style="left:{x+70}px;top:{y-48}px;text-align:right;width:560px"><b>{t}</b>{d}<i style="text-align:right">{e}</i></div>'
    stops+=f'<div class="abs st" style="left:{x-38}px;top:{y-38}px;{fill}">{i+1}</div>'+txt
page('p2.html','''
.k{right:90px;top:200px}
.h{right:90px;top:240px;text-align:right;font:800 58px/1.25 TJ,MS}.h span{color:#B99A5B}
.rt{left:0;top:0}
.st{width:76px;height:76px;border:1.5px solid #B99A5B;border-radius:50%;background:#fff;font:300 36px/74px MS;color:#B99A5B;text-align:center}
.tx{width:600px;font:500 24px/1.45 TJ,MS;color:#555}
.tx b{display:block;font:800 31px TJ,MS;color:#111;margin-bottom:2px}
.tx i{display:block;font:500 21px CG;font-style:italic;color:#999;direction:ltr;margin-top:2px}
''',f'''<div class="abs rt">{svg}</div>
<div class="abs k"><span class="kick">THE ROUTE TO YOUR HOME</span></div>
<div class="abs h a"><span>{N("6")} محطات</span> قبل التوقيع</div>
{stops}
<div class="src">{GEN}</div>''')

# ---------- P3: big compass + orientation tip + CTA ----------
page('p3.html','''
.cp{left:40px;top:300px}
.k{right:90px;top:250px}
.h{right:90px;top:292px;width:470px;text-align:right;font:800 56px/1.3 TJ,MS}.h span{color:#B99A5B}
.t{right:90px;top:560px;width:470px;text-align:right;font:500 29px/1.6 TJ,MS;color:#444}
.en{right:90px;top:820px;width:470px;text-align:right;font:500 26px/1.3 CG;font-style:italic;color:#888}
.ln{left:90px;right:90px;top:960px}
.c2{right:90px;top:1000px;text-align:right;font:700 40px/1.4 TJ,MS}
.c3{right:90px;top:1062px;text-align:right;font:500 27px TJ,MS;color:#666}
.cta{right:90px;top:1130px}
.N{left:250px;top:268px;font:600 22px MS;color:#B99A5B;letter-spacing:2px}
''',f'''<div class="abs cp">{_svg(500,520,compass(250,250,215))}</div>
<div class="abs N">N</div>
<div class="abs k"><span class="kick">BONUS TIP</span></div>
<div class="abs h a">اسأل عن <span>اتجاه</span><br>الشقة</div>
<div class="abs t a">الصالة والغرف اللي تطالع شمال أو شرق تكون أبرد بالصيف، وفاتورة التكييف تفرق معك على طول السنة</div>
<div class="abs en">North or east facing rooms stay cooler in summer</div>
<div class="abs hl ln"></div>
<div class="abs c2 a">تدوّر بيت للعيلة في أبوظبي؟</div>
<div class="abs c3 a">نرتب لك المعاينات ونمشي معك خطوة بخطوة</div>
<div class="abs cta a"><span class="pill" style="font-size:28px;padding:10px 28px">راسلنا الحين</span></div>
<div class="src">{GEN}</div>''')

# ---------- B1 (backup): rent or buy, balance scale ----------
qs=['ناوي تستقر في أبوظبي أكثر من 5 سنوات؟','عندك الدفعة الأولى والرسوم جاهزة؟','دوامك ومدارس العيال ثابتة في نفس المنطقة؟','تبي حرية تعدّل وتجدد في البيت؟']
qq=''.join(f'<div class="q a"><i>{N("0"+str(i+1))}</i>{q}</div>' for i,q in enumerate(qs))
page('b1.html','''
.k{right:90px;top:205px}
.h{right:90px;top:245px;text-align:right;font:800 62px/1.3 TJ,MS}.h span{color:#B99A5B}
.bl{left:110px;top:380px}
.lb1{left:150px;top:640px;width:180px;text-align:center;font:700 30px TJ,MS}
.lb2{left:590px;top:612px;width:180px;text-align:center;font:700 30px TJ,MS}
.lb1 i,.lb2 i{display:block;font:500 20px CG;font-style:italic;color:#999}
.qs{left:90px;right:90px;top:820px}
.q{display:flex;align-items:center;gap:20px;padding:20px 0;border-bottom:1px solid #EFE6D3;font:600 30px TJ,MS}
.q i{font:300 34px MS;color:#B99A5B;font-style:normal;width:56px}
.nt{right:90px;top:1200px;text-align:right;font:500 26px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">RENT OR BUY?</span></div>
<div class="abs h a">إيجار ولا شراء؟<br><span>اسأل نفسك أول</span></div>
<div class="abs bl">{_svg(700,420,balance(350,60,440,330))}</div>
<div class="abs lb1 a">شراء<i>Buy</i></div><div class="abs lb2 a">إيجار<i>Rent</i></div>
<div class="abs qs">{qq}</div>
<div class="abs nt a">أغلب إجاباتك "نعم"؟ يمكن الشراء أنسب لك. نساعدك تحسبها صح</div>
<div class="src">{GEN}</div>''')

# ---------- S1: good morning Al Raha in a ship porthole with bolts ----------
import math
bolts=''.join(f'<circle cx="{450+400*math.cos(math.radians(a)):.0f}" cy="{450+400*math.sin(math.radians(a)):.0f}" r="9" fill="#fff"/>' for a in range(0,360,30))
page('s1.html',SC+'''
.ring{left:90px;top:300px}
.ph{left:175px;top:385px;width:730px;height:730px;border-radius:50%;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;background:#FFFDF8}
.ph svg{width:1180px;height:612px;margin-bottom:40px}
.h{left:0;right:0;top:1290px;text-align:center;font:800 78px TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:1410px;text-align:center;font:500 34px CG;font-style:italic;color:#888}
.t{left:0;right:0;top:1480px;text-align:center;font:500 32px TJ,MS;color:#555}
''',f'''<div class="abs ph">{raha_marina_scene(1080,560)}</div>
<div class="abs ring">{_svg(900,900,f'<circle cx="450" cy="450" r="440"/><circle cx="450" cy="450" r="368"/><circle cx="450" cy="450" r="360" stroke="#D9C7A0" stroke-width="1.2"/>'+bolts)}</div>
<div class="abs h a">صباح الخير من <span>شاطئ الراحة</span></div>
<div class="abs en">Good morning, Al Raha Beach</div>
<div class="abs t a">مارينا، ممشى على البحر، وبيوت للعائلات</div>''',story=True)

# ---------- S2: word of the day FREEHOLD on a postage stamp ----------
page('s2.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;font:800 70px TJ,MS}
.sp{left:140px;top:500px;transform:rotate(3deg)}
.w{left:150px;width:780px;top:710px;text-align:center;font:300 96px/1 MS;letter-spacing:10px;padding-left:10px;transform:rotate(3deg)}
.ph{left:0;right:0;top:850px;text-align:center;font:500 22px MS;letter-spacing:6px;color:#B99A5B;transform:rotate(3deg)}
.ar{left:0;right:0;top:600px;text-align:center;font:800 46px TJ,MS;color:#B99A5B;transform:rotate(3deg)}
.pm{left:760px;top:400px}
.mn{left:130px;right:130px;top:1150px;text-align:center;font:500 38px/1.55 TJ,MS;color:#333}
.ex{left:110px;right:110px;top:1420px;border-right:4px solid #B99A5B;background:#FAF6EE;padding:30px 36px;text-align:right;font:500 32px/1.6 TJ,MS;color:#444}
.ex b{display:block;font:600 16px MS;letter-spacing:4px;color:#B99A5B;margin-bottom:10px;direction:ltr;text-align:right}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs h a">كلمة اليوم</div>
<div class="abs sp">{_svg(800,520,stamp_frame(20,20,760,480,14))}</div>
<div class="abs ar a">التملّك الحر</div>
<div class="abs w">FREEHOLD</div>
<div class="abs ph">/ FULL OWNERSHIP /</div>
<div class="abs pm">{_svg(260,260,'<circle cx="130" cy="130" r="110" stroke-dasharray="4 8"/><circle cx="130" cy="130" r="84" stroke="#D9C7A0" stroke-width="1.3"/><path d="M40 110 q22 -16 45 0 t45 0 t45 0 t45 0 M40 150 q22 -16 45 0 t45 0 t45 0 t45 0" stroke="#D9C7A0" stroke-width="1.4"/>')}</div>
<div class="abs mn a">تملك العقار والأرض اللي عليها باسمك وبدون مدة، وتقدر تبيعه أو تأجره أو تورّثه</div>
<div class="abs ex a"><b>IN ABU DHABI</b>غير المواطنين يقدرون يتملكون تملك حر في مناطق الاستثمار مثل جزيرة ياس والسعديات والريم وشاطئ الراحة</div>''',story=True)

# ---------- S3: myth vs fact, two linked cards ----------
page('s3.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 70px/1.3 TJ,MS}.h span{color:#B99A5B}
.c{left:110px;right:110px;border:1.5px solid #E6DAC0;padding:56px 50px 46px;text-align:right}
.c .tg{position:absolute;top:-22px;right:40px;background:#fff;padding:0 16px;font:600 20px MS;letter-spacing:6px}
.c1{top:600px;background:#FCFAF5}.c1 .tg{color:#999;background:#FCFAF5}
.c1 p{font:700 44px/1.45 TJ,MS;color:#999;text-decoration:line-through;text-decoration-color:#B99A5B;text-decoration-thickness:3px}
.c2{top:1050px;border-color:#B99A5B}.c2 .tg{color:#B99A5B}
.c2 p{font:700 40px/1.5 TJ,MS;color:#111}
.c2 small{display:block;margin-top:16px;font:500 28px/1.5 TJ,MS;color:#666}
.ar{left:470px;top:860px}
.x{left:150px;top:640px}
.s{left:0;right:0;top:1680px;text-align:center;font:400 18px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">MYTH VS FACT</span></div>
<div class="abs h a">خرافة <span>ولا</span> حقيقة؟</div>
<div class="abs c c1"><span class="tg">MYTH</span><p class="a">العقار على الخارطة ما ينفع تاخذ عليه تمويل من البنك</p></div>
<div class="abs ar">{_svg(140,180,'<path d="M70 10 Q20 90 70 170" stroke-dasharray="3 10"/><path d="M52 150 L70 172 L90 152"/>')}</div>
<div class="abs c c2"><span class="tg">FACT</span><p class="a">من سبتمبر {N("2026")} صار فيه إطار من مركز أبوظبي العقاري يسمح بتمويل العقار وهو قيد الإنشاء</p><small class="a">وأول رهن عقاري على الخارطة تم بين الدار وبنك أبوظبي التجاري. الأهلية تختلف من بنك لبنك</small></div>
<div class="abs s">Source: WAM · Khaleej Times (Sep 2026)</div>''',story=True)

# ---------- S4: day vs night viewing checklist ----------
day=['الزحمة وقت المدارس','الشمس داخل الغرف','ضغط الماي','صوت الشغل والإنشاءات']
night=['الإزعاج والجيران','المواقف المسائية','إضاءة الممرات والأمن','تغطية الإنترنت']
col=lambda L:''.join(f'<div class="it a"><i></i>{x}</div>' for x in L)
page('s4.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 66px/1.3 TJ,MS}.h span{color:#B99A5B}
.sub{right:90px;top:540px;font:500 30px TJ,MS;color:#666}
.cl{top:660px;width:430px;height:780px;border:1.5px solid #E6DAC0;padding:220px 30px 0}
.cl.d{right:90px}.cl.n{left:90px;background:#FAF7F0}
.ic{position:absolute;left:0;right:0;top:40px;text-align:center}
.lb{position:absolute;left:0;right:0;top:160px;text-align:center;font:800 36px TJ,MS}
.lb i{font:500 22px CG;font-style:italic;color:#999;margin-right:10px}
.it{display:flex;align-items:center;gap:18px;padding:24px 0;border-bottom:1px solid #EFE6D3;font:600 29px TJ,MS}
.it i{flex:none;width:30px;height:30px;border:1.5px solid #B99A5B}
''',f'''<div class="abs k"><span class="kick">VIEW IT TWICE</span></div>
<div class="abs h a">عاين الشقة <span>مرتين</span></div>
<div class="abs sub a">مرة بالنهار ومرة بالليل، وشيّك:</div>
<div class="abs cl d"><div class="ic">{_svg(120,120,moon_sun(60,60,54,'sun'))}</div><div class="lb a">النهار <i>Day</i></div>{col(day)}</div>
<div class="abs cl n"><div class="ic">{_svg(120,120,moon_sun(52,64,54,'moon'))}</div><div class="lb a">الليل <i>Night</i></div>{col(night)}</div>''',story=True)

# ---------- S5: teaser of post 1 (route + 6) ----------
P5=[(760,60),(140,180),(760,300),(140,420),(760,540),(140,660)]
tsvg=_svg(900,760,'<path d="M'+' L'.join(f'{x} {y}' for x,y in P5)+'" stroke="#B99A5B" stroke-width="2" stroke-dasharray="2 12"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="{"#B99A5B" if i==5 else "#fff"}"/>' for i,(x,y) in enumerate(P5)))
tnum=''.join(f'<div class="abs tn" style="left:{90+x-34}px;top:{620+y-34}px;{"color:#fff" if i==5 else ""}">{i+1}</div>' for i,(x,y) in enumerate(P5))
page('s5.html',SC+'''
.k{right:90px;top:300px}
.h{right:90px;top:345px;text-align:right;font:800 72px/1.3 TJ,MS}.h span{color:#B99A5B}
.rt{left:90px;top:620px}
.n{left:0;right:0;top:1380px;text-align:center;font:300 150px/1 MS}
.t{left:0;right:0;top:1560px;text-align:center;font:600 36px TJ,MS}
.cta{left:0;right:0;top:1650px;text-align:center}
.tn{width:68px;height:68px;font:300 32px/68px MS;color:#B99A5B;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST</span></div>
<div class="abs h a">بيت للعيلة؟<br><span>{N("6")} محطات</span> قبل التوقيع</div>
<div class="abs rt">{tsvg}</div>{tnum}
<div class="abs n">06</div>
<div class="abs t a">الدليل كامل في منشورنا الجديد</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:10px 30px">شوفه الحين</span></div>''',story=True)
