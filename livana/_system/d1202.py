from v4 import *
from art import _svg

def panorama(w=1080,h=340):
    b=h-60
    body=DEFS+sun(w*0.5,b-130,min(150,b-150))
    body+=mosque(170,b,0.56)
    body+=qasr_watan(530,b,0.46)
    body+=etihad(785,b,0.6)
    body+=louvre(935,b,120)
    body+=palm(30,b,80,1)+palm(1062,b,70,-1)+palm(300,b,64,1)+palm(758,b,58,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+22,w,3,12)
    return _svg(w,h,body)

FLAG='<div class="flag"><i class="r"></i><span><i class="g"></i><i class="w"></i><i class="k"></i></span></div>'
FCSS='''
.flag{display:flex;width:132px;height:22px;border:1px solid #E6DAC0}
.flag .r{width:34px;background:#C8102E}
.flag span{flex:1;display:flex;flex-direction:column}
.flag span i{flex:1}.flag .g{background:#00843D}.flag .w{background:#fff}.flag .k{background:#111}
.gg{background:linear-gradient(180deg,#D7BE86 0%,#B99A5B 55%,#9A7B3E 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
'''

# ---------- POST ----------
page('n1.html',FCSS+'''
.k{left:0;right:0;top:205px;text-align:center}
.n{left:0;right:0;top:215px;text-align:center;font:300 560px/1 MS;letter-spacing:-24px}
.yr{left:0;right:0;top:252px;text-align:center}
.yr span{display:inline-block;width:690px;display:inline-flex;justify-content:space-between;font:500 20px MS;letter-spacing:6px;color:#999}
.fl{left:474px;top:772px}
.h{left:0;right:0;top:812px;text-align:center;font:800 92px/1.15 TJ,MS}
.s{left:0;right:0;top:925px;text-align:center;font:500 40px TJ,MS;color:#B99A5B}
.art{left:0;top:990px;width:1080px;height:300px}
.en{left:0;right:0;top:1294px;text-align:center;font:500 22px CG;font-style:italic;color:#999}
.foot{display:none}
''',f'''
<div class="abs k"><span class="kick">EID AL ETIHAD · 2 DECEMBER 2026</span></div>
<div class="abs n gg">55</div>
<div class="abs yr" style="top:700px"><span><b style="font-weight:500">1971</b><b style="font-weight:500">2026</b></span></div>
<div class="abs fl">{FLAG}</div>
<div class="abs h a">عيد الاتحاد</div>
<div class="abs s a">كل عام والإمارات بخير</div>
<div class="abs art">{panorama(1080,300)}</div>
<div class="abs en">55 years of one union · Happy Eid Al Etihad from Livana</div>''')

# ---------- STORY ----------
page('n2.html',FCSS+'''
.arch{left:150px;top:300px;width:780px;height:1060px;border:1.5px solid #B99A5B;border-radius:390px 390px 0 0}
.arch2{left:132px;top:282px;width:816px;height:1096px;border:1px solid #E6DAC0;border-radius:408px 408px 0 0}
.k{left:0;right:0;top:420px;text-align:center}
.n{left:0;right:0;top:470px;text-align:center;font:300 500px/1 MS;letter-spacing:-20px}
.fl{left:474px;top:1010px}
.art{left:150px;top:1104px;width:780px;height:246px;overflow:hidden}
.base{left:110px;right:110px;top:1360px;height:1.5px;background:#B99A5B}
.h{left:0;right:0;top:1420px;text-align:center;font:800 96px/1.15 TJ,MS}
.s{left:0;right:0;top:1540px;text-align:center;font:500 42px TJ,MS;color:#B99A5B}
.en{left:0;right:0;top:1615px;text-align:center;font:500 26px CG;font-style:italic;color:#999}
.foot{bottom:90px}.cnr.bl{bottom:70px}
''',f'''
<div class="abs arch2"></div><div class="abs arch"></div>
<div class="abs k"><span class="kick">1971 — 2026</span></div>
<div class="abs n gg">55</div>
<div class="abs fl">{FLAG}</div>
<div class="abs art">{panorama(1080,340).replace('width="1080" height="340"','width="780" height="246"')}</div>
<div class="abs base"></div>
<div class="abs h a">عيد الاتحاد</div>
<div class="abs s a">كل عام والإمارات بخير</div>
<div class="abs en">Happy Eid Al Etihad</div>''',story=True)
