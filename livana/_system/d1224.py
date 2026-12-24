from v4 import *
from art import _svg
from art import *
N=lambda s:f'<span dir="ltr" style="white-space:nowrap;unicode-bidi:isolate">{s}</span>'
SC='.logo{top:80px}.tag{top:150px}.foot{bottom:90px}.cnr.tr{top:80px}.cnr.bl{bottom:80px}'
S1='Source: UAE Central Bank Rulebook, Regulations Regarding Mortgage Loans (Circular 31/2013, amended 2020) · banks may apply stricter limits · general guidance'
KC='.k{left:0;right:0;top:300px;text-align:center}.h{left:0;right:0;top:345px;text-align:center;font:800 82px/1.28 TJ,MS}.h span{color:#B99A5B}.cta{left:0;right:0;top:1620px;text-align:center}'

# A1 cover: big split house (80% hatched bank / 20% solid you) left, headline + legend right
page('a1.html','''
.k{right:90px;top:215px}.h{right:90px;top:250px;text-align:right;font:800 74px/1.22 TJ,MS}.h span{color:#B99A5B}
.en{right:90px;top:445px;font:500 28px CG;font-style:italic;color:#888}
.sv{left:0;top:0}
.p1{left:150px;top:1080px;font:300 96px/1 MS;color:#111;letter-spacing:-2px}.p2{left:640px;top:1080px;font:300 96px/1 MS;color:#B99A5B;letter-spacing:-2px}
.lg{top:1190px;font:700 25px TJ,MS;width:420px}.lg i{display:block;font:500 12px MS;letter-spacing:4px;color:#999;font-style:normal;margin-top:4px}
.nt{right:90px;top:560px;width:300px;text-align:right;font:500 25px/1.55 TJ,MS;color:#555}
''',f'''<div class="abs k"><span class="kick">MORTGAGE RULES · UAE</span></div>
<div class="abs h a">كم يموّل لك<br><span>البنك؟</span></div>
<div class="abs en">How much of your home can the bank finance?</div>
<div class="abs sv">{_svg(1080,1350,loan_house(130,1020,640,330,0.8,250))}</div>
<div class="abs nt a">لأول بيت تسكن فيه، بقيمة {N('5')} ملايين درهم أو أقل، للمقيمين</div>
<div class="abs p1">80<small style="font-size:48px">%</small></div><div class="abs p2">20<small style="font-size:48px">%</small></div>
<div class="abs lg a" style="left:150px;text-align:left;direction:rtl;width:420px"><span style="display:inline-block;width:22px;height:22px;background:repeating-linear-gradient(45deg,#D9C7A0 0 4px,#fff 4px 9px);border:1px solid #D9C7A0;vertical-align:middle;margin-left:10px"></span>تمويل البنك (حد أقصى)<i dir="ltr" style="text-align:left">MAX BANK FINANCE</i></div>
<div class="abs lg a" style="left:640px"><span style="display:inline-block;width:22px;height:22px;background:#B99A5B;vertical-align:middle;margin-left:10px"></span>دفعتك الأولى<i dir="ltr" style="text-align:left">YOUR DOWN PAYMENT</i></div>
<div class="src">{S1}</div>''')

# A2 grouped vertical bars: 4 categories x (nationals solid / expats hatched)
C=[('أول بيت','حتى 5 ملايين',85,80),('أول بيت','فوق 5 ملايين',75,70),('بيت ثاني','أو استثمار',65,60),('على الخارطة','للجميع',50,50)]
base,sc,bw=1060,6.2,80
bars='<defs><pattern id="hx" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0 V14" stroke="#D9C7A0" stroke-width="5"/></pattern></defs>'
lab=''
for i,(t,sub,n,e) in enumerate(C):
    gx=880-i*235  # RTL: first category on the right
    hn,he=n*sc,e*sc
    bars+=f'<rect x="{gx-bw-6}" y="{base-hn}" width="{bw}" height="{hn}" fill="{G}" stroke="none"/>'
    bars+=f'<rect x="{gx+6}" y="{base-he}" width="{bw}" height="{he}" fill="url(#hx)" stroke="{G}" stroke-width="2"/>'
    lab+=f'<div class="abs v" style="left:{gx-bw-26}px;top:{base-hn-58}px">{n}<small>%</small></div>'
    lab+=f'<div class="abs v" style="left:{gx-14}px;top:{base-he-58}px;color:#B99A5B">{e}<small>%</small></div>'
    lab+=f'<div class="abs cl a" style="left:{gx-112}px;top:{base+22}px"><b>{t}</b><span>{N(sub) if "5" in sub else sub}</span></div>'
bars+=f'<path d="M110 {base} H990" stroke="#111" stroke-width="1.6"/>'
page('a2.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:0;top:0}
.v{width:120px;text-align:center;font:300 44px/1 MS;color:#111}.v small{font-size:22px}
.cl{width:224px;text-align:center}.cl b{display:block;font:800 27px TJ,MS}.cl span{display:block;font:500 21px TJ,MS;color:#777;margin-top:4px}
.lg{left:90px;top:236px;font:700 24px TJ,MS;line-height:1.9}.lg em{display:inline-block;width:22px;height:22px;vertical-align:middle;margin-left:10px}
.nt{left:90px;right:90px;top:1210px;text-align:center;font:500 23px TJ,MS;color:#666}
''',f'''<div class="abs k"><span class="kick">MAX LOAN-TO-VALUE</span></div>
<div class="abs h a">أقصى نسبة تمويل<br><span>حسب حالتك</span></div>
<div class="abs lg a"><div><em style="background:#B99A5B"></em>مواطن <span style="font:500 13px MS;letter-spacing:3px;color:#999">UAE NATIONAL</span></div><div><em style="background:repeating-linear-gradient(45deg,#D9C7A0 0 4px,#fff 4px 9px);border:1.5px solid #B99A5B"></em>مقيم <span style="font:500 13px MS;letter-spacing:3px;color:#999">EXPATRIATE</span></div></div>
<div class="abs sv">{_svg(1080,1350,bars)}</div>{lab}
<div class="abs nt a">الباقي من قيمة العقار تدفعه أنت كدفعة أولى، والبنك ممكن يطلب نسبة أعلى</div>
<div class="src">{S1}</div>''')

# A3 hourglass left + two rule rows right + bordered worked example + pill
page('a3.html','''
.k{right:90px;top:205px}.h{right:90px;top:240px;text-align:right;font:800 56px/1.2 TJ,MS}.h span{color:#B99A5B}
.sv{left:60px;top:330px}
.hn{left:110px;top:870px;width:330px;text-align:center;font:300 84px/1 MS}.hn small{display:block;font:500 13px MS;letter-spacing:5px;color:#B99A5B;margin-top:8px}
.rw{left:480px;right:90px;text-align:right;border-top:1.5px solid #E6DAC0;padding-top:22px}
.rw b{position:absolute;left:0;top:18px;font:300 64px/1 MS;color:#B99A5B}.rw b small{font-size:30px}
.rw p{font:800 31px/1.25 TJ,MS}.rw .ds{display:block;font:500 22px/1.45 TJ,MS;color:#666;margin-top:6px;padding-left:150px}
.ex{left:90px;right:90px;top:1000px;border:1.5px solid #B99A5B;border-radius:12px;padding:22px 30px;text-align:right}
.ex i{font:500 13px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}.ex p{font:700 26px/1.55 TJ,MS;margin-top:6px}.ex p em{font-style:normal;color:#B99A5B}
.cta{left:0;right:0;top:1190px;text-align:center}
''',f'''<div class="abs k"><span class="kick">3 MORE RULES</span></div>
<div class="abs h a">قواعد ثانية<br><span>لازم تعرفها</span></div>
<div class="abs sv">{_svg(380,520,hourglass(190,20,470,250))}</div>
<div class="abs hn">25<small>YEARS · MAX TENOR</small></div>
<div class="abs rw a" style="top:390px"><b>25</b><p>أقصى مدة للقرض العقاري</p><span class="ds">{N('25')} سنة، وعمرك عند آخر قسط يحدده البنك حسب سياسته</span></div>
<div class="abs rw a" style="top:580px"><b>50<small>%</small></b><p>أقساط كل ديونك</p><span class="ds">ما تتعدى {N('50%')} من راتبك ودخلك الثابت</span></div>
<div class="abs rw a" style="top:770px"><b>7×</b><p>أقصى مبلغ للقرض</p><span class="ds">{N('7')} أضعاف دخلك السنوي للمقيم، و{N('8')} أضعاف للمواطن</span></div>
<div class="abs ex a"><i>EXAMPLE · مثال توضيحي</i><p>أول بيت لمقيم بقيمة {N('2,000,000')} درهم: أقصى تمويل <em>{N('1,600,000')}</em> والدفعة الأولى <em>{N('400,000')}</em> درهم على الأقل، غير الرسوم</p></div>
<div class="abs cta"><span class="pill a">تبي تعرف ميزانيتك قبل لا تدوّر؟ راسلنا</span></div>
<div class="src">{S1}</div>''')

# B1 (19:30 single): newspaper front page recap
H=[('7 DEC','المركز – أبوظبي العالمي','مدن تكشف مخطط المجتمع الجديد: أكثر من 14,000 منزل','14,000+'),
   ('7 DEC','جزيرة الماريه','مبادلة والدار: توسعة باستثمارات تتجاوز 60 مليار درهم','AED 60BN+'),
   ('11 DEC','جوجنهايم أبوظبي','المتحف فتح أبوابه للجمهور في المنطقة الثقافية بالسعديات','SAADIYAT'),
   ('15 DEC','إكوينوكس ريزيدنسز','نفدت الوحدات بمبيعات مليار درهم خلال ساعات','AED 1BN'),
   ('17 DEC','تقسيم الأراضي','إطار موحّد لتقسيم الأراضي السكنية عبر منصة تم','TAMM'),
   ('21 DEC','باب القصر، الريم','بدء إنشاء 3 أبراج سكنية على الواجهة البحرية','Q4 2031')]
import re
def num(s): return re.sub(r'[0-9][0-9,]*',lambda m:N(m.group(0)),s)
cells=''
for i,(d,t,x,big) in enumerate(H):
    col=i%3; row=i//3
    left=90+(2-col)*306
    cells+=f'''<div class="abs ce a" style="left:{left}px;top:{560+row*330}px"><i>{d}</i><b>{t}</b><p>{num(x)}</p><em dir="ltr">{big}</em></div>'''
page('b1.html','''
.mh{left:90px;right:90px;top:200px;text-align:center;border-top:3px solid #111;border-bottom:1px solid #111;padding:16px 0 12px}
.mh b{font:600 58px/1 CG;letter-spacing:10px}.mh div{display:flex;justify-content:space-between;font:500 13px MS;letter-spacing:4px;color:#777;margin-top:10px}
.h{left:90px;right:90px;top:345px;text-align:center;font:800 62px/1.2 TJ,MS}.h span{color:#B99A5B}
.en{left:0;right:0;top:432px;text-align:center;font:500 26px CG;font-style:italic;color:#888}
.rl{left:90px;right:90px;top:505px;height:1px;background:#111}
.ce{width:288px;height:300px;text-align:right;padding:0 6px}
.ce i{font:600 14px MS;letter-spacing:4px;color:#B99A5B;font-style:normal}
.ce b{display:block;font:800 27px/1.25 TJ,MS;margin-top:10px}.ce p{font:500 22px/1.45 TJ,MS;color:#555;margin-top:10px}
.ce em{position:absolute;bottom:22px;right:6px;font:300 30px MS;color:#111;font-style:normal;letter-spacing:1px}
.vr{width:1px;background:#D9C7A0;top:560px;height:630px}.hr{left:90px;right:90px;top:875px;height:1px;background:#D9C7A0}
.nt{left:90px;right:90px;top:1205px;text-align:center;font:400 16px MS;color:#999}
''',f'''<div class="abs mh"><b>LIVANA TIMES</b><div><span>ABU DHABI</span><span>DECEMBER 2026</span><span>MONTH IN REVIEW</span></div></div>
<div class="abs h a">ديسمبر في <span>عقارات أبوظبي</span></div>
<div class="abs en">Six Abu Dhabi real estate headlines from December</div>
<div class="abs rl"></div>
<div class="abs vr" style="left:390px"></div><div class="abs vr" style="left:696px"></div><div class="abs hr"></div>
{cells}
<div class="abs nt a">Sources: Gulf News, The National, Khaleej Times, WAM, Abu Dhabi Media Office, Masdarak</div>''',foot=True)

# ---------- STORIES ----------
sky=DEFS+sun(760,260,230)+falcon(420,250,1.25)+birds(760,120,3,0.9)+aldarhq(140,720,70)+tower(260,720,64,300)+tower(340,720,50,230,1)+etihad(560,720,0.8)+tower(850,720,58,270)+'<path d="M60 720 H1020"/>'+water(750,1080,3,18)
page('s1.html',SC+'''
.sv{left:0;top:330px}.t{left:0;right:0;top:1180px;text-align:center;font:800 100px/1.25 TJ,MS}.t span{color:#B99A5B}
.en{left:0;right:0;top:1440px;text-align:center;font:500 40px CG;font-style:italic;color:#888}
.d{left:150px;right:150px;top:1530px;text-align:center;font:500 36px/1.55 TJ,MS;color:#555}
''',f'''<div class="abs sv">{_svg(1080,840,sky)}</div>
<div class="abs t a">صباح الخير<br><span>يا أبوظبي</span></div>
<div class="abs en">Good morning, Thursday</div>
<div class="abs d a">آخر يوم دوام في الأسبوع، حلّق فيه وخلّصه بنشاط</div>''',story=True)

page('s2.html',SC+'''
.k{left:0;right:0;top:300px;text-align:center}
.sv{left:0;top:420px}
.cw{left:250px;top:770px;font:600 40px MS;letter-spacing:5px;color:#111}
.cn{left:250px;top:828px;font:500 22px MS;letter-spacing:6px;color:#B99A5B}
.w{left:0;right:0;top:1130px;text-align:center;font:600 66px MS;letter-spacing:8px}
.ph{left:0;right:0;top:1225px;text-align:center;font:500 26px MS;letter-spacing:6px;color:#B99A5B}
.ar{left:0;right:0;top:1285px;text-align:center;font:800 70px TJ,MS}
.d{left:140px;right:140px;top:1410px;text-align:center;font:500 35px/1.6 TJ,MS;color:#444}
''',f'''<div class="abs k"><span class="kick">WORD OF THE DAY · كلمة اليوم</span></div>
<div class="abs sv">{_svg(1080,560,bank_card(180,40,720,450))}</div>
<div class="abs cw">LOAN-TO-VALUE</div><div class="abs cn">LTV · 80 / 20</div>
<div class="abs w">LTV</div>
<div class="abs ph">/ LOAN · TO · VALUE /</div>
<div class="abs ar a">نسبة التمويل إلى القيمة</div>
<div class="abs d a">كم بالمية من قيمة العقار يموّله البنك. مثلاً {N('80%')} تمويل يعني تدفع أنت {N('20%')} دفعة أولى</div>''',story=True)

page('s3.html',SC+KC+'''
.sv{left:0;top:600px}.n{left:0;right:0;top:1330px;text-align:center;font:300 180px/1 MS;color:#111;letter-spacing:-4px}.n span{color:#B99A5B}
.u{left:0;right:0;top:1530px;text-align:center;font:500 20px MS;letter-spacing:8px}
''',f'''<div class="abs k"><span class="kick">NEW POST · بوست جديد</span></div>
<div class="abs h a">كم يموّل لك<br><span>البنك؟</span></div>
<div class="abs sv">{_svg(1080,700,loan_house(270,660,540,280,0.8,220,'lh2'))}</div>
<div class="abs n">80<span>/</span>20</div><div class="abs u">UAE MORTGAGE LIMITS</div>
<div class="abs cta"><span class="pill a">اسحب وشوف البوست</span></div>''',story=True)

page('s4.html',SC+KC+'''
.h{font-size:72px}
.sv{left:0;top:600px}
.n{left:0;right:0;top:1290px;text-align:center;font:300 170px/1 MS;color:#111}.n small{font-size:40px;letter-spacing:6px;color:#B99A5B;margin-left:16px}
.d{left:150px;right:150px;top:1480px;text-align:center;font:500 34px/1.55 TJ,MS;color:#555}
.s{left:0;right:0;top:1680px;text-align:center;font:400 20px MS;color:#aaa}
''',f'''<div class="abs k"><span class="kick">DID YOU KNOW · تعرف؟</span></div>
<div class="abs h a">أطول قرض عقاري<br><span>في الإمارات</span></div>
<div class="abs sv">{_svg(1080,640,hourglass(540,40,560,320))}</div>
<div class="abs n">25<small>YEARS</small></div>
<div class="abs d a">{N('25')} سنة هي أقصى مدة للقرض العقاري حسب أنظمة المصرف المركزي. مدة أطول = قسط أقل وفوائد أكثر</div>
<div class="abs s">Source: UAE Central Bank Rulebook, mortgage regulations</div>''',story=True)

CL=['الهوية الإماراتية وجواز السفر','شهادة راتب حديثة','كشوف حساب بنكي لآخر أشهر','تقرير الاتحاد للمعلومات الائتمانية','قائمة بأقساطك والتزاماتك الحالية']
rows=''.join(f'<div class="abs cr a" style="top:{830+i*92}px"><em></em>{t}</div>' for i,t in enumerate(CL))
page('s5.html',SC+KC+'''
.h{font-size:70px}
.sv{left:0;top:640px}
.bar{left:180px;right:180px;top:690px;height:56px;border-bottom:1.5px solid #E6DAC0;display:flex;justify-content:space-between;align-items:center;padding:0 20px;font:500 16px MS;letter-spacing:4px;color:#999}
.bar span:first-child{color:#B99A5B}
.cr{right:220px;left:220px;height:80px;font:700 34px/80px TJ,MS;text-align:right;border-bottom:1px dashed #E6DAC0}
.cr em{position:absolute;left:10px;top:22px;width:36px;height:36px;border:2.5px solid #B99A5B;border-radius:6px}
.s{left:0;right:0;top:1640px;text-align:center;font:400 24px TJ,MS;color:#999}
''',f'''<div class="abs k"><span class="kick">CHECKLIST · قائمة</span></div>
<div class="abs h a">قبل ما تطلب<br><span>موافقة التمويل</span></div>
<div class="abs sv">{_svg(1080,960,laptop(150,20,780,820))}</div>
<div class="abs bar"><span>PRE-APPROVAL</span><span>● ● ●</span></div>
{rows}
<div class="abs s a">إرشادات عامة · المتطلبات تختلف من بنك لبنك</div>''',story=True)

page('s6.html',SC+KC+'''
.sv{left:0;top:620px}.t{left:0;right:0;top:1350px;text-align:center;font:700 46px/1.5 TJ,MS}.t b{font:300 64px MS;color:#B99A5B}
''',f'''<div class="abs k"><span class="kick">NOW · بوست الحين</span></div>
<div class="abs h a">ديسمبر<br><span>في سطور</span></div>
<div class="abs sv">{_svg(1080,680,newspaper(250,40,560,580,-4)+newspaper(300,70,500,520,5))}</div>
<div class="abs t a"><b>6</b> أخبار عقارية من أبوظبي<br>هذا الشهر</div>
<div class="abs cta"><span class="pill a">شوف البوست</span></div>''',story=True)
