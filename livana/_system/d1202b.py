from v4 import *
FLAG='<div class="flag"><i class="r"></i><span><i class="g"></i><i class="w"></i><i class="k"></i></span></div>'
BASE='''
.flag{display:flex;width:120px;height:20px;border:1px solid #E6DAC0}
.flag .r{width:30px;background:#C8102E}
.flag span{flex:1;display:flex;flex-direction:column}
.flag span i{flex:1}.flag .g{background:#00843D}.flag .w{background:#fff}.flag .k{background:#111}
.arch{position:absolute;overflow:hidden;border-radius:999px 999px 0 0}
.arch img{width:100%;height:100%;object-fit:cover;display:block}
.archline{position:absolute;border:1.2px solid #B99A5B;border-radius:999px 999px 0 0}
.archline2{position:absolute;border:1px solid #E6DAC0;border-radius:999px 999px 0 0}
.c{left:0;right:0;text-align:center}
.foot{display:none}
'''
GRAD='<defs><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E3CC94"/><stop offset=".5" stop-color="#BE9F5F"/><stop offset="1" stop-color="#8F7036"/></linearGradient></defs>'
def big55(w,h,size,y,stroke=16):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{GRAD}<text x="{w/2}" y="{y}" text-anchor="middle" font-family="MS" font-weight="300" font-size="{size}" letter-spacing="-{size*0.04}" fill="url(#gg)" stroke="#fff" stroke-width="{stroke}" paint-order="stroke" stroke-linejoin="round">55</text></svg>'
def arch(l,t,w,h,img,pos='center',gap=16):
    return (f'<div class="archline2" style="left:{l-gap*2}px;top:{t-gap*2}px;width:{w+gap*4}px;height:{h+gap*2}px"></div>'
            f'<div class="archline" style="left:{l-gap}px;top:{t-gap}px;width:{w+gap*2}px;height:{h+gap}px"></div>'
            f'<div class="arch" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px"><img src="nd/{img}.jpg" style="object-position:{pos}"></div>')

# ---------- SLIDE 1: hero arch + cut-out 55 ----------
page('m1.html',BASE+'''
.k{top:120px}.k .kick{letter-spacing:7px}
.n{left:0;top:560px;width:1080px;height:420px}
.yr{left:330px;right:330px;top:984px;display:flex;justify-content:space-between;font:500 20px MS;letter-spacing:7px;color:#999}
.fl{left:480px;top:985px}
.h{top:1030px;font:800 92px/1.15 TJ,MS}
.s{top:1148px;font:500 36px TJ,MS;color:#B99A5B}
.cnr.tr{top:40px;right:40px}.cnr.bl{left:40px;bottom:40px}
.logo{left:50%;transform:translateX(-50%);top:40px;height:54px}.tag{display:none}
''',f'''
<div class="abs c k"><span class="kick">EID AL ETIHAD · 2 DECEMBER</span></div>
{arch(220,190,640,720,'mosque_reflection','50% 60%')}
<div class="abs n">{big55(1080,420,470,390,16)}</div>
<div class="abs yr"><span>1971</span><span>2026</span></div>
<div class="abs fl">{FLAG}</div>
<div class="abs c h a">عيد الاتحاد</div>
<div class="abs c s a">كل عام والإمارات بخير</div>''')

# ---------- SLIDE 2: triptych of arches ----------
page('m2.html',BASE+'''
.k{top:205px}
.h{top:245px;font:800 72px/1.2 TJ,MS}
.h span{color:#B99A5B}
.cap{position:absolute;top:1100px;width:260px;text-align:center;font:500 26px TJ,MS;color:#333;direction:rtl}
.cap i{display:block;font:500 19px CG;font-style:italic;color:#999;direction:ltr;margin-top:4px}
.q{top:1185px;font:500 30px TJ,MS;color:#666}
''',f'''
<div class="abs c k"><span class="kick">55 YEARS · ONE UNION</span></div>
<div class="abs c h a">اتحادٌ بنى <span>وطناً</span></div>
{arch(110,470,260,560,'flag_palm','62% 40%',12)}
{arch(410,420,260,610,'mosque_purple','50% 40%',12)}
{arch(710,470,260,560,'corniche_night','40% 50%',12)}
<div class="cap" style="left:110px">العَلَم<i>The flag</i></div>
<div class="cap" style="left:410px">الإرث<i>The heritage</i></div>
<div class="cap" style="left:710px">المستقبل<i>The future</i></div>
<div class="abs c q a">من {N if False else ''}<span dir="ltr">1971</span> إلى اليوم، بيتنا واحد</div>''')

# ---------- SLIDE 3: flag strip + signature ----------
page('m3.html',BASE+'''
.strip{left:0;top:0;width:400px;height:1350px;overflow:hidden}
.strip img{width:100%;height:100%;object-fit:cover;object-position:18% 50%}
.vline{left:430px;top:200px;width:1px;height:950px;background:#E6DAC0}
.logo{left:auto;right:90px;top:90px}.tag{left:auto;right:90px;top:160px}
.cnr.tr{right:40px;top:40px}.cnr.bl{display:none}
.t{right:90px;top:330px;width:520px;text-align:right}
.t .kick{display:block;margin-bottom:26px}
.t h1{font:800 76px/1.25 TJ,MS;direction:rtl}
.t h1 span{color:#B99A5B}
.t p{font:500 32px/1.6 TJ,MS;color:#555;direction:rtl;margin-top:34px}
.t .en{font:500 26px CG;font-style:italic;color:#999;margin-top:20px;direction:ltr}
.sig{right:90px;top:1010px;width:520px;text-align:right;border-top:1.2px solid #B99A5B;padding-top:26px}
.sig b{display:block;font:700 30px TJ,MS;direction:rtl}
.sig i{display:block;font:500 16px MS;font-style:normal;letter-spacing:4px;color:#B99A5B;margin-top:10px}
.ct{right:90px;top:1180px;font:500 18px MS;color:#666;letter-spacing:1px}
''',f'''
<div class="abs strip"><img src="nd/flag_closeup.jpg"></div>
<div class="abs vline"></div>
<div class="abs t"><span class="kick">HAPPY EID AL ETIHAD</span>
<h1 class="a">كل عام<br>والإمارات <span>بخير</span></h1>
<p class="a">نحتفل بـ<span dir="ltr">55</span> عاماً من الاتحاد، ونفخر نكون جزءاً من قصة أبوظبي وبيوتها.</p>
<div class="en">Proud to be part of Abu Dhabi's story.</div></div>
<div class="abs sig"><b class="a">فريق ليفانا للعقارات</b><i>LIVANA REAL ESTATE</i></div>
<div class="abs ct">livana_realestate · +971 50 647 5663</div>''')

# ---------- STORY ----------
page('m4.html',BASE+'''
body{height:1920px}
.k{top:230px}
.n{left:0;top:880px;width:1080px;height:520px}
.fl{left:480px;top:1425px}
.h{top:1470px;font:800 100px/1.15 TJ,MS}
.s{top:1600px;font:500 42px TJ,MS;color:#B99A5B}
.en{top:1675px;font:500 28px CG;font-style:italic;color:#999}
.logo{left:50%;transform:translateX(-50%);top:70px;height:60px}.tag{display:none}
.cnr.tr{top:60px;right:60px}.cnr.bl{left:60px;bottom:60px}
''',f'''
<div class="abs c k"><span class="kick">1971 — 2026</span></div>
{arch(170,300,740,1000,'mosque_arches','50% 45%',18)}
<div class="abs n">{big55(1080,520,560,470,18)}</div>
<div class="abs fl">{FLAG}</div>
<div class="abs c h a">عيد الاتحاد</div>
<div class="abs c s a">كل عام والإمارات بخير</div>
<div class="abs c en">Happy Eid Al Etihad</div>''',story=True)
