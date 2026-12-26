from v4 import *
from art import _svg
from art import *
import re
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
def num(s): return re.sub(r'[0-9][0-9,.]*\+?%?',lambda m:N(m.group(0)),s)
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: Abu Dhabi Real Estate Centre (ADREC) · Abu Dhabi Media Office: Q1, H1 and 9M 2026 transaction reports'
S2='Source: Abu Dhabi Real Estate Centre (ADREC), 8 Oct 2026 · H1 2026 figures'
H='.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 60px/1.2 TJ,MS}.h span{color:#B99A5B}.en{right:90px;font:500 26px CG;font-style:italic;color:#888}'

# ---------- POST 1 (12:30) market intelligence: 2026 in three checkpoints ----------
# a1 cover: pale giant spaced 2026 at left edge (vertical), big thin 171.26 right, corniche band bottom
page('a1.html',H+'''
.vy{left:40px;top:180px;writing-mode:vertical-rl;transform:rotate(180deg);font:300 170px/1 MS;letter-spacing:14px;color:#F1E8D6}
.h{top:250px;font-size:74px}
.big{right:90px;top:520px;text-align:right}.big b{display:block;font:300 168px/1 MS;letter-spacing:-5px}.big i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:14px}
.gr{right:90px;top:760px;display:flex;gap:16px;align-items:center;direction:rtl}.gr b{font:300 54px MS;color:#B99A5B}.gr span{font:700 26px/1.3 TJ,MS;color:#555;text-align:right}
.sv{left:0;top:860px}
''',f'''<div class="abs vy">2026</div>
<div class="abs k"><span class="kick">MARKET INTELLIGENCE · 9M 2026</span></div>
<div class="abs h a">سوق أبوظبي العقاري<br><span>في 2026 بالأرقام</span></div>
<div class="abs en" style="top:440px">Abu Dhabi real estate, 2026 so far</div>
<div class="abs big"><b dir="ltr">171.26</b><i>BILLION AED · JAN–SEP 2026</i></div>
<div class="abs gr"><b dir="ltr">+76.1%</b><span>قيمة التصرفات العقارية في أول 9 شهور<br>مقارنة بنفس الفترة من 2025</span></div>
<div class="abs sv">{corniche_scene(1080,440)}</div>
<div class="src">{S1}</div>''')

# a2 staircase: cumulative checkpoints Q1 / H1 / 9M
st,pos=staircase(150,1010,780,(66*2.4,117*2.4,171.26*2.4),40)
lab=''
for (bx,bw,top),(v,lb,ar,g) in zip(pos,[('66','Q1 · JAN–MAR','الربع الأول','+160.7%'),('117','H1 · JAN–JUN','النصف الأول','+112%'),('171.26','9M · JAN–SEP','أول 9 شهور','+76.1%')]):
    lab+=f'<div class="abs sl" style="left:{bx-20}px;width:{bw+40}px;top:{top-150}px"><b>{v}</b><i>BILLION AED</i><em>{g}</em></div>'
    lab+=f'<div class="abs sb a" style="left:{bx}px;width:{bw}px;top:1020px"><b>{ar}</b><i>{lb}</i></div>'
page('a2.html',H+'''
.sv{left:0;top:0}
.sl{text-align:center}.sl b{display:block;font:300 62px/1 MS;letter-spacing:-1px}.sl i{display:block;font:500 11px MS;letter-spacing:3px;color:#999;font-style:normal;margin-top:6px}.sl em{display:inline-block;font:600 20px MS;color:#fff;background:#B99A5B;padding:3px 12px;border-radius:3px;font-style:normal;margin-top:10px}
.sb{text-align:center}.sb b{display:block;font:800 26px TJ}.sb i{display:block;font:500 12px MS;letter-spacing:3px;color:#B99A5B;font-style:normal;margin-top:4px}
.qn{left:90px;right:90px;top:1130px;border-top:1.5px solid #E6DAC0;padding-top:18px;text-align:right;font:500 24px/1.6 TJ,MS;color:#555}.qn b{color:#111}
''',f'''<div class="abs k"><span class="kick">THREE CHECKPOINTS</span></div>
<div class="abs h a">الأرقام تكبر<br><span>ربع بعد ربع</span></div>
<div class="abs sv">{_svg(1080,1350,st)}</div>
{lab}
<div class="abs qn a">يعني تقريباً <b>{N('66')}</b> مليار في الربع الأول، و<b>{N('51')}</b> في الثاني، و<b>{N('54')}</b> في الثالث (حسبة ليفانا من الأرقام التراكمية). النسبة = النمو مقارنة بنفس الفترة من {N('2025')}</div>
<div class="src">{S1}</div>''')

# a3 three questions along a vertical gold spine + pill
qs=[('الطلب في المنطقة من مين؟','ساكنين ولا مستثمرين؟ هذا يأثر على الإيجار وإعادة البيع','WHO IS BUYING HERE?'),('متى التسليم وكم باقي من الدفعات؟','خاصة في مشاريع على الخارطة','HANDOVER & PAYMENTS'),('كم العائد الصافي بعد رسوم الخدمات؟','مو بس الإيجار الإجمالي','NET YIELD, NOT GROSS')]
rows=''.join(f'<div class="abs qr a" style="top:{470+i*215}px"><em>{i+1}</em><b>{a}</b><span>{b}</span><i>{e}</i></div>' for i,(a,b,e) in enumerate(qs))
page('a3.html',H+'''
.spine{right:143px;top:480px;width:2px;height:440px;background:#D9C7A0}
.qr{left:90px;right:90px;text-align:right;padding-right:120px;min-height:150px}
.qr em{position:absolute;right:20px;top:0;width:68px;height:68px;border-radius:50%;border:2px solid #B99A5B;background:#fff;font:300 36px/64px MS;color:#B99A5B;text-align:center;font-style:normal}
.qr b{display:block;font:800 34px/1.3 TJ,MS}.qr span{display:block;font:500 25px/1.5 TJ,MS;color:#666;margin-top:6px}.qr i{display:block;font:500 12px MS;letter-spacing:4px;color:#B99A5B;font-style:normal;margin-top:8px}
.nt{left:90px;right:90px;top:1110px;text-align:center;font:500 20px TJ,MS;color:#999}
.cta{left:0;right:0;top:1160px;text-align:center}
''',f'''<div class="abs k"><span class="kick">BEFORE YOU BUY IN 2027</span></div>
<div class="abs h a">السوق نشيط..<br><span>بس اسأل هالأسئلة</span></div>
<div class="abs spine"></div>{rows}
<div class="abs nt a">معلومات عامة، مو نصيحة استثمارية</div>
<div class="abs cta a"><span class="pill">راسلنا لأي سؤال عن منطقة أو مشروع</span></div>
<div class="src">{S1}</div>''')

# ---------- POST 2 (19:30) choosing a broker: badge cover + 5 checks ----------
page('b1.html',H+'''
.h{top:250px;font-size:66px}
.sv{left:0;top:0}
.bt{left:130px;top:720px;width:340px;text-align:center;font:600 15px MS;letter-spacing:5px;color:#B99A5B}
.fx{right:90px;width:470px;text-align:right;border-top:1.5px solid #E6DAC0;padding-top:16px}
.fx b{display:block;font:300 70px/1 MS}.fx b small{font-size:30px;color:#B99A5B}.fx span{display:block;font:700 24px/1.45 TJ,MS;margin-top:8px}.fx i{display:block;font:500 12px MS;letter-spacing:3px;color:#999;font-style:normal;margin-top:4px}
''',f'''<div class="abs k"><span class="kick">CHOOSING A BROKER</span></div>
<div class="abs h a">قبل ما تتعامل<br><span>مع وسيط عقاري</span></div>
<div class="abs en" style="top:420px">Know who you are dealing with</div>
<div class="abs sv">{_svg(1080,1350,id_badge(150,610,300,450,-6))}</div>
<div class="abs bt" style="transform:rotate(-6deg)">LICENSED</div>
<div class="abs fx a" style="top:520px"><b dir="ltr">3,302</b><span>وسيط مرخص في أبوظبي</span><i>LICENSED BROKERS · H1 2026</i></div>
<div class="abs fx a" style="top:735px"><b dir="ltr">+34<small>%</small></b><span>{N('2,040')} رخصة جديدة لمهنيي العقار في النصف الأول</span><i>NEW PROFESSIONAL LICENCES</i></div>
<div class="abs fx a" style="top:950px"><b dir="ltr">2026</b><span>دورة إلزامية جديدة لترخيص الوسطاء من مركز أبوظبي العقاري، والشهادة تتجدد كل سنة</span><i>NEW MANDATORY BROKER COURSE · OCT</i></div>
<div class="src">{S2}</div>''')

chk=[('الوسيط مرخص','اطلب بطاقة الوسيط ورقم ترخيصه وتأكد منه','LICENSED BROKER'),('الشركة مرخصة','مكتب وساطة مسجل، مو تعامل شخصي','LICENSED BROKERAGE'),('اتفاقية وساطة مكتوبة','قبل المعاينات أو عرض عقارك','WRITTEN AGREEMENT'),('العمولة واضحة','كم، ومين يدفعها، ومتى، كله كتابة','COMMISSION IN WRITING'),('الدفع للقنوات الرسمية','دفعات الخارطة لحساب الضمان للمشروع، مو لحساب شخصي','OFFICIAL PAYMENT CHANNELS')]
rows=''.join(f'<div class="abs cr a" style="top:{400+i*150}px"><s></s><b>{a}</b><span>{b}</span><i>{e}</i></div>' for i,(a,b,e) in enumerate(chk))
page('b2.html',H+'''
.h{font-size:56px}
.sv{left:40px;top:150px}
.cr{left:90px;right:90px;text-align:right;padding-right:80px;border-top:1.5px solid #E6DAC0;padding-top:20px;height:150px}
.cr s{position:absolute;right:0;top:24px;width:46px;height:46px;border:2px solid #B99A5B;border-radius:6px}
.cr s:after{content:"";position:absolute;left:13px;top:4px;width:12px;height:24px;border:solid #B99A5B;border-width:0 3px 3px 0;transform:rotate(45deg)}
.cr b{display:block;font:800 32px TJ,MS}.cr span{display:block;font:500 23px/1.45 TJ,MS;color:#666;margin-top:4px}
.cr i{position:absolute;left:0;top:30px;font:500 11px MS;letter-spacing:3px;color:#B99A5B;font-style:normal}
.nt{left:90px;right:90px;top:1170px;text-align:center;font:500 20px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">5 CHECKS</span></div>
<div class="abs h a">5 أشياء<br><span>تتأكد منها</span></div>
<div class="abs sv">{_svg(300,260,magnifier(140,120,80))}</div>
{rows}
<div class="abs nt a">إرشادات عامة · General guidance</div>
<div class="src">{S2}</div>''')

# ---------- STORIES ----------
# s1 good morning: Corniche inside a perforated postage stamp
page('s1.html',SC+'''.sv{left:0;top:0}
.ttl{left:0;right:0;top:1250px;text-align:center;font:800 84px/1.2 TJ,MS}.ttl span{color:#B99A5B}
.en{left:0;right:0;top:1470px;text-align:center;font:500 32px CG;font-style:italic;color:#888}
.pm{left:690px;top:340px;width:180px;height:180px;border-radius:50%;border:2px solid #B99A5B;text-align:center;padding-top:52px;transform:rotate(12deg);background:#fff}
.pm b{display:block;font:600 16px MS;letter-spacing:4px;color:#B99A5B}.pm i{display:block;font:300 30px MS;font-style:normal;margin-top:6px}
.lb{left:0;right:0;top:1060px;text-align:center;font:500 14px MS;letter-spacing:8px;color:#B99A5B}
''',f'''<div class="abs sv">{_svg(1080,1920,stamp_frame(140,300,800,820,14))}</div>
<div class="abs" style="left:168px;top:420px">{corniche_scene(744,600).replace('width="744" height="600" viewBox="0 0 744 600"','width="744" height="600" viewBox="0 0 1080 600"')}</div>
<div class="abs pm"><b>ABU DHABI</b><i>26.12</i></div>
<div class="abs lb">THE CORNICHE</div>
<div class="abs ttl a">صباح الخير<br><span>من الكورنيش</span></div>
<div class="abs en">Good morning, Abu Dhabi · Happy Saturday</div>''',story=True)

# s2 word of the day COMMISSION on a price tag
page('s2.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:330px;text-align:center}
.wd{left:330px;top:765px;width:560px;text-align:center;transform:rotate(-8deg)}.wd b{display:block;font:300 64px MS;letter-spacing:4px;padding-left:40px}.wd span{display:block;font:800 60px TJ;color:#B99A5B;margin-top:6px}
.ph{left:0;right:0;top:420px;text-align:center;font:500 30px CG;font-style:italic;color:#999}
.df{left:110px;right:110px;top:1170px;text-align:right;font:500 36px/1.6 TJ,MS;border-right:4px solid #B99A5B;padding-right:28px}
.ex{left:110px;right:110px;top:1460px;text-align:right;font:500 28px/1.6 TJ,MS;color:#555;border:1.5px solid #E6DAC0;padding:22px 28px}.ex b{color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY</span></div>
<div class="abs ph">/kə-ˈmi-shən/ · noun</div>
<div class="abs sv">{_svg(1080,1920,price_tag(250,640,640,320,-8))}</div>
<div class="abs wd"><b>COMMISSION</b><span>العمولة</span></div>
<div class="abs df a">المبلغ اللي ياخذه الوسيط مقابل إتمام الصفقة، ويُتفق عليه كتابياً في اتفاقية الوساطة</div>
<div class="abs ex a"><b>مثال:</b> قبل المعاينة، اتفق مع الوسيط على نسبة العمولة ومين يدفعها</div>''',story=True)

# s3 teaser post 1: staircase + 171.26
st,pos=staircase(200,1300,680,(66*3.4,117*3.4,171.26*3.4),36)
page('s3.html',SC+KC if False else SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 80px/1.25 TJ,MS}.h span{color:#B99A5B}
.bg{left:0;right:0;top:1340px;text-align:center}.bg b{display:block;font:300 120px/1 MS;letter-spacing:-3px}.bg i{display:block;font:500 15px MS;letter-spacing:6px;color:#B99A5B;font-style:normal;margin-top:12px}
.sl{text-align:center;font:300 40px MS}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · MARKET</span></div>
<div class="abs h a">سوق أبوظبي في 2026<br><span>بالأرقام</span></div>
<div class="abs sv">{_svg(1080,1920,st)}</div>
''' + ''.join(f'<div class="abs sl" style="left:{bx}px;width:{bw}px;top:{top-56}px">{v}</div>' for (bx,bw,top),v in zip(pos,['66','117','171.26'])) + f'''
<div class="abs bg"><b dir="ltr">AED 171.26 BN</b><i>JAN–SEP 2026 · +76.1%</i></div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)

# s4 did you know: ID badge + 3,302
page('s4.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}
.q{left:0;right:0;top:370px;text-align:center;font:800 64px TJ;color:#B99A5B}
.bg{left:540px;top:900px;width:460px;text-align:center}.bg b{display:block;font:300 150px/1 MS;letter-spacing:-4px}.bg span{display:block;font:800 40px/1.35 TJ;margin-top:14px}.bg i{display:block;font:500 14px MS;letter-spacing:5px;color:#B99A5B;font-style:normal;margin-top:12px}
.bt{left:110px;top:760px;width:340px;text-align:center;font:600 15px MS;letter-spacing:5px;color:#B99A5B;transform:rotate(4deg)}
.tx{left:110px;right:110px;top:1500px;text-align:center;font:500 32px/1.6 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW?</span></div>
<div class="abs q a">تدري؟</div>
<div class="abs sv">{_svg(1080,1920,id_badge(110,650,340,520,4))}</div>
<div class="abs bt">BROKER</div>
<div class="abs bg a"><b dir="ltr">3,302</b><span>وسيط عقاري<br>مرخص في أبوظبي</span><i>H1 2026 · ADREC</i></div>
<div class="abs tx a">ومن {N('2026')} فيه دورة ترخيص إلزامية جديدة للوسطاء، والشهادة تتجدد كل سنة</div>''',story=True)

# s5 checklist inside a shield
items=['بطاقة الوسيط ورقم الترخيص','اتفاقية وساطة مكتوبة','العمولة ومين يدفعها','الدفع لحساب رسمي فقط']
rows=''.join(f'<div class="abs ck a" style="top:{830+i*130}px"><s></s>{t}</div>' for i,t in enumerate(items))
page('s5.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 72px/1.25 TJ,MS}.h span{color:#B99A5B}
.ck{left:300px;right:300px;text-align:right;font:700 31px/1.3 TJ,MS;padding-right:58px}
.ck s{position:absolute;right:0;top:0;width:40px;height:40px;border:2px solid #B99A5B;border-radius:50%}
.ft{left:0;right:0;top:1560px;text-align:center;font:500 28px TJ,MS;color:#777}
''',f'''<div class="abs k"><span class="kick">CHECKLIST</span></div>
<div class="abs h a">قبل ما توقّع<br><span>مع أي وسيط</span></div>
<div class="abs sv">{_svg(1080,1920,shield(540,640,620,820))}</div>
{rows}
<div class="abs ft a">احفظها وارجع لها قبل أي صفقة 🤍</div>''',story=True)

# s6 teaser post 2: magnifier over badge
page('s6.html',SC+'''.sv{left:0;top:0}
.k{left:0;right:0;top:320px;text-align:center}.h{left:0;right:0;top:370px;text-align:center;font:800 78px/1.25 TJ,MS}.h span{color:#B99A5B}
.n5{left:120px;top:1130px;font:300 220px/1 MS;color:#B99A5B}
.tx{left:0;right:0;top:1450px;text-align:center;font:700 36px/1.5 TJ,MS}
.cta{left:0;right:0;top:1600px;text-align:center}
''',f'''<div class="abs k"><span class="kick">NEW POST · TIPS</span></div>
<div class="abs h a">تتعامل مع وسيط؟<br><span>تأكد من هذي أول</span></div>
<div class="abs sv">{_svg(1080,1920,id_badge(380,800,320,480,6,False)+magnifier(640,1060,150))}</div>
<div class="abs n5">5</div>
<div class="abs tx a">{N('5')} أشياء تتأكد منها قبل ما توقع</div>
<div class="abs cta a"><span class="pill" style="font-size:30px;padding:12px 30px">البوست نزل، شوفه الحين</span></div>''',story=True)
