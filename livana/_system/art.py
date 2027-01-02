# Gold line-art illustrations of Abu Dhabi (hand-drawn look), all SVG, no photos.
G='#B99A5B'; L='#D9C7A0'
def _svg(w,h,body,vb=None):
    vb=vb or f'0 0 {w} {h}'
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="{G}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

def water(y,w,n=4,gap=14):
    s=''
    for i in range(n):
        yy=y+i*gap; x0=40+i*30; x1=w-40-i*50
        d=f'M{x0} {yy}'
        x=x0
        while x<x1:
            d+=f' q12 -5 24 0 t24 0'; x+=48
        s+=f'<path d="{d}" stroke="{L}" stroke-width="1.6"/>'
    return s

def palm(x,y,h=120,s=1):
    t=f'<path d="M{x} {y} q{6*s} {-h*0.5} {2*s} {-h}" />'
    cx,cy=x+2*s,y-h
    for dx,dy in [(-46,10),(-34,-14),(0,-30),(34,-14),(48,12),(-20,26),(22,26)]:
        t+=f'<path d="M{cx} {cy} q{dx*0.5} {dy*0.6-14} {dx} {dy}" />'
    return t

def etihad(x,y,s=1):
    # five curved towers
    out=''
    for i,(hh,ww) in enumerate([(330,40),(300,38),(280,36),(250,34),(230,34)]):
        bx=x+i*46*s; h=hh*s; w=ww*s
        out+=f'<path d="M{bx} {y} L{bx} {y-h*0.75} Q{bx+2} {y-h} {bx+w*0.55} {y-h} Q{bx+w} {y-h*0.95} {bx+w} {y-h*0.6} L{bx+w} {y}"/>'
        for k in range(1,9):
            yy=y-k*h/10
            if yy>y-h*0.72: out+=f'<path d="M{bx+5} {yy} L{bx+w-5} {yy}" stroke="{L}" stroke-width="1.2"/>'
    return out

def aldarhq(x,y,r=90):
    out=f'<circle cx="{x}" cy="{y-r-20}" r="{r}"/>'
    out+=f'<path d="M{x-14} {y} L{x-10} {y-22} L{x+10} {y-22} L{x+14} {y}"/>'
    for k in range(-3,4):
        out+=f'<path d="M{x+k*r*0.28} {y-20-r+((r*r-(k*r*0.28)**2)**0.5)} L{x+k*r*0.28} {y-20-r-((r*r-(k*r*0.28)**2)**0.5)}" stroke="{L}" stroke-width="1.2"/>'
    return out

def louvre(x,y,w=420):
    h=w*0.16
    out=f'<path d="M{x} {y} Q{x+w/2} {y-h*1.6} {x+w} {y}"/>'
    out+=f'<path d="M{x+20} {y} Q{x+w/2} {y-h*1.25} {x+w-20} {y}" stroke="{L}" stroke-width="1.4"/>'
    for k in range(1,12):
        xx=x+k*w/12
        out+=f'<path d="M{xx} {y-2} L{xx+(xx-x-w/2)*0.08} {y-h*0.9*(1-((xx-x-w/2)/(w/2))**2)}" stroke="{L}" stroke-width="1.1"/>'
    out+=f'<path d="M{x+w*0.18} {y} L{x+w*0.18} {y+22} M{x+w*0.82} {y} L{x+w*0.82} {y+22} M{x+w*0.5} {y} L{x+w*0.5} {y+22}"/>'
    return out

def mosque(x,y,s=1):
    out=''
    def dome(cx,b,r):
        return f'<path d="M{cx-r} {b} Q{cx-r} {b-r*1.5} {cx} {b-r*1.9} Q{cx+r} {b-r*1.5} {cx+r} {b}"/><path d="M{cx} {b-r*1.9} L{cx} {b-r*2.3}"/><circle cx="{cx}" cy="{b-r*2.4}" r="{3*s}"/>'
    out+=f'<path d="M{x-200*s} {y} L{x+200*s} {y} M{x-160*s} {y} L{x-160*s} {y-70*s} L{x+160*s} {y-70*s} L{x+160*s} {y}"/>'
    for k in range(-3,4):
        out+=f'<path d="M{x+k*40*s-12*s} {y} L{x+k*40*s-12*s} {y-38*s} Q{x+k*40*s} {y-56*s} {x+k*40*s+12*s} {y-38*s} L{x+k*40*s+12*s} {y}" stroke="{L}" stroke-width="1.3"/>'
    out+=dome(x,y-70*s,60*s)+dome(x-110*s,y-70*s,26*s)+dome(x+110*s,y-70*s,26*s)
    for mx in (x-200*s,x+200*s):
        out+=f'<path d="M{mx-8*s} {y} L{mx-8*s} {y-200*s} L{mx+8*s} {y-200*s} L{mx+8*s} {y}"/><path d="M{mx-12*s} {y-120*s} L{mx+12*s} {y-120*s} M{mx-11*s} {y-170*s} L{mx+11*s} {y-170*s}"/><path d="M{mx-8*s} {y-200*s} Q{mx} {y-226*s} {mx+8*s} {y-200*s}"/>'
    return out

def tower(x,y,w,h,style=0):
    out=f'<path d="M{x} {y} L{x} {y-h} L{x+w} {y-h-(14 if style==1 else 0)} L{x+w} {y}"/>'
    step=18
    for k in range(1,int(h/step)):
        out+=f'<path d="M{x+4} {y-k*step} L{x+w-4} {y-k*step}" stroke="{L}" stroke-width="1"/>'
    return out

def villa(x,y,s=1):
    out=f'<path d="M{x} {y} L{x} {y-90*s} L{x+180*s} {y-90*s} L{x+180*s} {y} M{x+180*s} {y-60*s} L{x+300*s} {y-60*s} L{x+300*s} {y}"/>'
    out+=f'<path d="M{x-14*s} {y-90*s} L{x+194*s} {y-90*s} M{x+170*s} {y-60*s} L{x+314*s} {y-60*s}"/>'
    for i in range(3):
        out+=f'<rect x="{x+18*s+i*55*s}" y="{y-70*s}" width="36*{s}" height="40" stroke="{L}"/>'.replace(f'36*{s}',str(36*s))
    out+=f'<rect x="{x+205*s}" y="{y-44*s}" width="{70*s}" height="{44*s}" stroke="{L}"/>'
    return out

def sun(cx,cy,r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sg)" stroke="none"/>'

DEFS='<defs><radialGradient id="sg"><stop offset="0" stop-color="#F3E7CC"/><stop offset="1" stop-color="#F3E7CC" stop-opacity="0"/></radialGradient></defs>'

def skyline(w=1080,h=520):
    b=h-110
    body=DEFS+sun(w*0.62,b-260,230)
    body+=etihad(90,b,1)+aldarhq(470,b,82)+tower(600,b,70,300)+tower(690,b,56,240,1)+tower(760,b,48,190)+louvre(800,b,250)
    body+=palm(60,b,120,1)+palm(1030,b,130,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+26,w)
    return _svg(w,h,body)

def louvre_scene(w=1080,h=480):
    b=h-120
    body=DEFS+sun(w*0.5,b-120,260)+louvre(210,b,660)+palm(140,b,140,1)+palm(940,b,150,-1)+f'<path d="M20 {b+22} L{w-20} {b+22}"/>'+water(b+48,w)
    return _svg(w,h,body)

def mosque_scene(w=1080,h=520):
    b=h-110
    body=DEFS+sun(w*0.5,b-180,250)+mosque(w/2,b,1.15)+palm(80,b,130,1)+palm(1000,b,130,-1)+f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+26,w)
    return _svg(w,h,body)

def villa_scene(w=1080,h=440):
    b=h-90
    body=DEFS+sun(w*0.3,b-170,200)+villa(330,b,1.3)+palm(250,b,170,1)+palm(860,b,150,-1)+f'<path d="M40 {b} L{w-40} {b}"/>'+f'<path d="M120 {b+30} L{w-120} {b+30}" stroke="{L}" stroke-width="1.4"/>'
    return _svg(w,h,body)

def contract_art(w=420,h=420):
    body=DEFS+sun(210,210,200)
    body+='<path d="M110 70 L270 70 L320 120 L320 350 L110 350 Z"/><path d="M270 70 L270 120 L320 120"/>'
    for k in range(5): body+=f'<path d="M140 {150+k*30} L{290 if k%2==0 else 250} {150+k*30}" stroke="{L}" stroke-width="1.6"/>'
    body+='<path d="M150 315 q20 -26 38 0 t36 -6 t30 4"/>'
    body+='<path d="M330 150 L350 130 L270 230 L250 250 L245 240 L235 245 L255 225 Z"/>'
    body+='<circle cx="290" cy="300" r="26"/><path d="M290 286 L290 300 L300 306"/>'
    return _svg(w,h,body)

def towers_scene(w=1080,h=520):
    b=h-110
    body=DEFS+sun(w*0.4,b-230,240)
    xs=[(120,60,260),(200,80,340,1),(300,56,230),(370,70,400),(460,90,300,1),(570,60,360),(650,76,270),(745,58,330,1),(820,66,240),(905,54,200)]
    for t in xs: body+=tower(t[0],b,t[1],t[2],t[3] if len(t)>3 else 0)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+26,w)
    return _svg(w,h,body)

# ---- added 22 Nov 2026 ----
def pavilion(x,y,w,h,peaks=3):
    # gallery pavilion with saw-tooth (studio) roof
    out=f'<path d="M{x} {y} L{x} {y-h}'
    pw=w/peaks
    for i in range(peaks):
        out+=f' L{x+i*pw+pw*0.7} {y-h-26} L{x+i*pw+pw*0.7} {y-h} L{x+(i+1)*pw} {y-h}'
    out+=f' L{x+w} {y}"/>'
    for i in range(int(w/46)):
        out+=f'<rect x="{x+14+i*46}" y="{y-h*0.62}" width="26" height="{h*0.45}" stroke="{L}" stroke-width="1.3"/>'
    return out

def screen(x,y,w=150,h=84):
    # rooftop cinema screen on legs + little rows of seats
    out=f'<rect x="{x}" y="{y-h-30}" width="{w}" height="{h}"/><path d="M{x+16} {y-30} L{x+16} {y} M{x+w-16} {y-30} L{x+w-16} {y}"/>'
    out+=f'<path d="M{x+30} {y-h-4} q{w*0.2} -24 {w*0.4} 0" stroke="{L}" stroke-width="1.3"/><circle cx="{x+w*0.72}" cy="{y-h-8}" r="9" stroke="{L}" stroke-width="1.3"/>'
    return out

def bridge(x0,x1,y):
    out=f'<path d="M{x0} {y} Q{(x0+x1)/2} {y-40} {x1} {y}"/><path d="M{x0} {y-26} Q{(x0+x1)/2} {y-66} {x1} {y-26}" stroke="{L}" stroke-width="1.4"/>'
    for k in range(1,8):
        xx=x0+k*(x1-x0)/8; t=k/8; yy=y-160*t*(1-t)
        out+=f'<path d="M{xx} {yy} L{xx} {yy-26}" stroke="{L}" stroke-width="1.1"/>'
    return out

def creative_scene(w=1080,h=520):
    # NOMA-style creative district: studio pavilions, rooftop cinema, bridge, palms, Louvre dome far right
    b=h-100
    body=DEFS+sun(w*0.74,b-230,230)
    body+=pavilion(90,b,260,120,4)+pavilion(380,b,200,170,3)
    body+=f'<path d="M380 {b-170} L580 {b-170}"/>'+screen(405,b-170,150,80)
    body+=bridge(600,800,b-60)+f'<path d="M600 {b-60} L600 {b} M800 {b-60} L800 {b}"/>'
    body+=louvre(820,b,220)
    body+=palm(60,b,130,1)+palm(1040,b,120,-1)
    for xx in (330,355): body+=f'<circle cx="{xx}" cy="{b-26}" r="16" stroke="{L}" stroke-width="1.4"/><path d="M{xx} {b-10} L{xx} {b}"/>'
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+26,w,3)
    return _svg(w,h,body)

def crane(x,y,h=360,jib=300):
    out=f'<path d="M{x} {y} L{x} {y-h} M{x+22} {y} L{x+22} {y-h}"/>'
    for k in range(int(h/30)):
        yy=y-k*30; out+=f'<path d="M{x} {yy} L{x+22} {yy-30}" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<path d="M{x-90} {y-h} L{x+jib} {y-h} M{x-90} {y-h+16} L{x+jib} {y-h+16} M{x+11} {y-h-50} L{x-90} {y-h} M{x+11} {y-h-50} L{x+jib} {y-h}"/>'
    out+=f'<rect x="{x-96}" y="{y-h+16}" width="40" height="30"/>'
    hx=x+jib*0.7; out+=f'<path d="M{hx} {y-h+16} L{hx} {y-h+150}"/><path d="M{hx-10} {y-h+150} L{hx+10} {y-h+150} L{hx} {y-h+165} Z"/>'
    return out

def frame_tower(x,y,w,h,floors_done):
    # building under construction: finished floors with windows, upper floors open frame
    out=''; fh=h/12
    for k in range(12):
        yy=y-(k+1)*fh
        if k<floors_done:
            out+=f'<rect x="{x}" y="{yy}" width="{w}" height="{fh}"/>'
            for i in range(int(w/30)): out+=f'<path d="M{x+10+i*30} {yy+fh*0.3} L{x+10+i*30} {yy+fh*0.75}" stroke="{L}" stroke-width="1.2"/>'
        else:
            out+=f'<path d="M{x} {yy} L{x+w} {yy}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<path d="M{x} {y} L{x} {y-h} M{x+w} {y} L{x+w} {y-h} M{x+w/2} {y-floors_done*fh} L{x+w/2} {y-h}" />'
    return out

def construction_scene(w=1080,h=520):
    b=h-90
    body=DEFS+sun(w*0.3,b-250,220)
    body+=frame_tower(380,b,180,360,7)+frame_tower(620,b,140,280,9)+crane(300,b,400,420)
    body+=tower(830,b,60,200)+tower(900,b,50,150)+palm(120,b,130,1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/><path d="M80 {b+28} L{w-80} {b+28}" stroke="{L}" stroke-width="1.4"/>'
    return _svg(w,h,body)

def louvre_dome(w=1080,h=600):
    # close-up of the Louvre dome lattice with light rays, over water
    b=h-130; cx=w/2; R=430
    body=DEFS+sun(cx,b-40,300)
    body+=f'<path d="M{cx-R} {b} Q{cx} {b-R*0.62} {cx+R} {b}"/><path d="M{cx-R+30} {b+6} Q{cx} {b-R*0.5} {cx+R-30} {b+6}" stroke="{L}" stroke-width="1.4"/>'
    for k in range(-6,7):
        xx=cx+k*R/7; t=(xx-cx)/R; top=b-R*0.31*(1-t*t)*2*0.99
        body+=f'<path d="M{xx} {top} L{xx+k*6} {b}" stroke="{L}" stroke-width="1"/>'
    for k in range(1,9):
        yy=b-8-k*13
        body+=f'<path d="M{cx-20-k*14} {yy+80} L{cx-60-k*24} {b-6}" stroke="{L}" stroke-width="0.9"/><path d="M{cx+20+k*14} {yy+80} L{cx+60+k*24} {b-6}" stroke="{L}" stroke-width="0.9"/>'
    for px in (cx-R*0.62,cx,cx+R*0.62):
        body+=f'<path d="M{px} {b-R*0.31*(1-((px-cx)/R)**2)*2+4} L{px} {b+40}"/>'
    body+=f'<path d="M30 {b+40} L{w-30} {b+40}"/>'+water(b+66,w,3)
    return _svg(w,h,body)

def keys_art(s=200):
    body=f'<circle cx="{s*0.32}" cy="{s*0.32}" r="{s*0.2}"/><circle cx="{s*0.32}" cy="{s*0.32}" r="{s*0.07}" stroke="{L}"/>'
    body+=f'<path d="M{s*0.46} {s*0.46} L{s*0.88} {s*0.88} M{s*0.72} {s*0.72} L{s*0.8} {s*0.64} M{s*0.82} {s*0.82} L{s*0.9} {s*0.74}"/>'
    return _svg(s,s,body)

# ---- added 23 Nov 2026 ----
def galleria(x,y,w=380):
    # low mall with long wave roof + glass bays
    out=f'<path d="M{x} {y} L{x} {y-60} Q{x+w*0.25} {y-110} {x+w*0.5} {y-70} T{x+w} {y-80} L{x+w} {y}"/>'
    out+=f'<path d="M{x+10} {y-58} Q{x+w*0.25} {y-98} {x+w*0.5} {y-62} T{x+w-10} {y-70}" stroke="{L}" stroke-width="1.3"/>'
    for i in range(1,int(w/38)): out+=f'<path d="M{x+i*38} {y} L{x+i*38} {y-40}" stroke="{L}" stroke-width="1.1"/>'
    return out

def sowwah(x,y,w=58,h=300):
    # ADGM-style tower with angled crown
    out=f'<path d="M{x} {y} L{x} {y-h} L{x+w*0.5} {y-h-34} L{x+w} {y-h} L{x+w} {y}"/>'
    for k in range(1,int(h/22)): out+=f'<path d="M{x+5} {y-k*22} L{x+w-5} {y-k*22}" stroke="{L}" stroke-width="1"/>'
    out+=f'<path d="M{x+w*0.5} {y-h-34} L{x+w*0.5} {y}" stroke="{L}" stroke-width="1"/>'
    return out

def dhow(x,y,s=1):
    out=f'<path d="M{x} {y} Q{x+60*s} {y+22*s} {x+140*s} {y-8*s} L{x+150*s} {y-14*s}"/><path d="M{x} {y} L{x-10*s} {y-12*s}"/>'
    out+=f'<path d="M{x+70*s} {y+4*s} L{x+70*s} {y-110*s}"/><path d="M{x+70*s} {y-110*s} Q{x+20*s} {y-60*s} {x+20*s} {y-6*s} L{x+130*s} {y-6*s} Q{x+120*s} {y-60*s} {x+70*s} {y-110*s}" stroke="{L}" stroke-width="1.4"/>'
    return out

def maryah_scene(w=1080,h=560):
    # Al Maryah Island: financial-district towers, wave-roof mall, bridge, promenade, dhow on the water
    b=h-140
    body=DEFS+sun(w*0.28,b-260,230)
    body+=sowwah(330,b,62,290)+sowwah(405,b,62,330)+sowwah(480,b,62,310)+sowwah(555,b,62,270)
    body+=tower(650,b,74,220)+tower(735,b,52,170,1)
    body+=galleria(120,b,520)
    body+=bridge(790,1040,b-10)+f'<path d="M790 {b-10} L790 {b} M1040 {b-10} L1040 {b}"/>'
    body+=palm(80,b,110,1)+palm(700,b,100,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+28,w,3)+dhow(620,b+70,0.9)
    return _svg(w,h,body)

def island_map(w=460,h=520):
    # stylised map: Al Maryah between the city and Al Reem, joined by bridges
    body=DEFS+sun(w*0.5,h*0.5,220)
    body+=f'<path d="M30 40 L30 {h-30}" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<path d="M10 60 Q60 160 40 260 T60 {h-40}"/>'  # city coastline
    body+=f'<path d="M190 70 Q250 50 270 120 Q285 220 260 330 Q240 440 200 470 Q160 430 165 320 Q170 200 190 70 Z" fill="#FAF6EE"/>'  # maryah
    body+=f'<path d="M370 30 Q440 80 430 220 Q420 380 450 500 L{w} 500 L{w} 30 Z" stroke="{L}" stroke-width="1.6"/>'  # reem
    for yy in (150,300,420): body+=f'<path d="M48 {yy} L172 {yy}"/><path d="M48 {yy+8} L172 {yy+8}" stroke="{L}" stroke-width="1.1"/>'
    for yy in (180,360): body+=f'<path d="M272 {yy} L418 {yy}"/><path d="M272 {yy+8} L418 {yy+8}" stroke="{L}" stroke-width="1.1"/>'
    body+=f'<circle cx="222" cy="230" r="9" fill="{G}" stroke="none"/><circle cx="222" cy="230" r="20"/>'
    return _svg(w,h,body)

def plan_art(w=420,h=420):
    # architectural floor plan (blueprint line drawing)
    body=DEFS+sun(w/2,h/2,200)
    body+=f'<rect x="50" y="60" width="320" height="300" stroke-width="3"/>'
    body+=f'<path d="M50 200 L180 200 M180 60 L180 150 M180 190 L180 360 M180 260 L370 260 M290 260 L290 360"/>'
    body+=f'<path d="M180 150 A40 40 0 0 1 220 190" stroke="{L}" stroke-width="1.4"/><path d="M110 200 A36 36 0 0 0 74 236" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<rect x="70" y="80" width="80" height="50" stroke="{L}" stroke-width="1.4"/><rect x="220" y="90" width="120" height="70" rx="6" stroke="{L}" stroke-width="1.4"/><circle cx="330" cy="320" r="18" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<path d="M50 390 L370 390 M50 382 L50 398 M370 382 L370 398" stroke="{L}" stroke-width="1.4"/>'
    return _svg(w,h,body)

# ---- added 24 Nov 2026 ----
def coins(x,y,n=5,r=46):
    # stack of coins seen in perspective
    out=''
    for i in range(n):
        yy=y-i*16
        out+=f'<ellipse cx="{x}" cy="{yy}" rx="{r}" ry="{r*0.32}" fill="#fff"/>'
        out+=f'<path d="M{x-r} {yy} L{x-r} {yy+12} M{x+r} {yy} L{x+r} {yy+12}" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<ellipse cx="{x}" cy="{y-(n-1)*16}" rx="{r*0.6}" ry="{r*0.18}" stroke="{L}" stroke-width="1.2"/>'
    return out

def calculator(x,y,w=200,h=280):
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff"/>'
    out+=f'<rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h*0.2}" rx="6" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<path d="M{x+w-40} {y+18+h*0.1-8} L{x+w-40} {y+18+h*0.1+8} M{x+w-48} {y+18+h*0.1} L{x+w-32} {y+18+h*0.1}" stroke="{G}"/>'
    bw=(w-36-30)/4; top=y+h*0.2+36
    for r_ in range(4):
        for c in range(4):
            bx=x+18+c*(bw+10); by=top+r_*(bw*0.78+10)
            out+=f'<rect x="{bx}" y="{by}" width="{bw}" height="{bw*0.78}" rx="5" stroke="{L if c<3 else G}" stroke-width="1.3"/>'
    return out

def calc_scene(w=1080,h=520):
    b=h-110
    body=DEFS+sun(w*0.5,b-170,220)
    body+=villa(150,b,0.9)+tower(780,b,70,240)+tower(860,b,50,180,1)
    body+=calculator(w/2-120,b-330,240,330)
    body+=coins(330,b-14,6,52)+coins(690,b-14,4,44)
    body+=palm(80,b,110,1)+palm(1000,b,100,-1)
    body+=f'<path d="M30 {b} L{w-30} {b}"/>'+water(b+26,w,2)
    return _svg(w,h,body)

def magnifier(cx,cy,r=110):
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r-14}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<path d="M{cx-r*0.45} {cy-r*0.55} Q{cx-r*0.62} {cy-r*0.2} {cx-r*0.55} {cy+r*0.05}" stroke="{L}" stroke-width="2.4"/>'
    a=cx+r*0.71; b_=cy+r*0.71
    out+=f'<path d="M{a} {b_} L{a+r*0.75} {b_+r*0.75}" stroke-width="10"/><path d="M{a} {b_} L{a+r*0.75} {b_+r*0.75}" stroke="#fff" stroke-width="4"/>'
    return out

def flag(x,y,h=120):
    return f'<path d="M{x} {y} L{x} {y-h}"/><path d="M{x} {y-h} Q{x+30} {y-h-14} {x+60} {y-h} T{x+120} {y-h} L{x+120} {y-h+56} Q{x+90} {y-h+42} {x+60} {y-h+56} T{x} {y-h+56}" fill="#FAF6EE"/>'

def inspect_scene(w=1080,h=560):
    # magnifier over a listing card with warning flags
    b=h-80
    body=DEFS+sun(w*0.5,h*0.45,240)
    body+=f'<rect x="250" y="70" width="460" height="380" rx="14" fill="#fff"/>'
    body+=f'<rect x="280" y="100" width="400" height="190" rx="6" stroke="{L}" stroke-width="1.4"/>'+villa(380,280,0.7).replace(f'stroke="{G}"',f'stroke="{L}"')
    for k,ww in enumerate((300,240,330)): body+=f'<path d="M280 {320+k*34} L{280+ww} {320+k*34}" stroke="{L}" stroke-width="5"/>'
    body+=magnifier(700,300,120)
    body+=flag(150,b,150)+flag(900,b-30,130)
    body+=f'<path d="M40 {b} L{w-40} {b}"/>'
    return _svg(w,h,body)

def gridshell(x,y,w=420,h=110):
    # Yas hotel style: two blocks wrapped by a flowing diamond-grid canopy
    out=f'<rect x="{x+30}" y="{y-h+20}" width="{w*0.38}" height="{h-20}"/><rect x="{x+w*0.55}" y="{y-h+20}" width="{w*0.38}" height="{h-20}"/>'
    out+=f'<path d="M{x} {y-h+30} Q{x+w*0.25} {y-h-40} {x+w*0.5} {y-h+6} Q{x+w*0.75} {y-h-46} {x+w} {y-h+24}"/>'
    for i in range(0,int(w),26):
        out+=f'<path d="M{x+i} {y-h+20} L{x+i+26} {y-h-14}" stroke="{L}" stroke-width="1"/><path d="M{x+i+26} {y-h+20} L{x+i} {y-h-14}" stroke="{L}" stroke-width="1"/>'
    out+=f'<path d="M{x+w*0.46} {y-h+20} L{x+w*0.5} {y} M{x+w*0.54} {y-h+20} L{x+w*0.5} {y}" stroke="{L}" stroke-width="1.2"/>'
    return out

def theme_roof(x,y,w=360):
    # low flowing theme-park roof (generic, unbranded)
    return f'<path d="M{x} {y} Q{x+w*0.18} {y-34} {x+w*0.5} {y-70} Q{x+w*0.82} {y-34} {x+w} {y}"/><path d="M{x+w*0.12} {y-6} Q{x+w*0.5} {y-56} {x+w*0.88} {y-6}" stroke="{L}" stroke-width="1.3"/>'

def track(x0,x1,y):
    d=f'M{x0} {y} C{x0+120} {y+40} {x0+220} {y-30} {x0+360} {y+10} S{x1-100} {y+40} {x1} {y}'
    return f'<path d="{d}" stroke="{L}" stroke-width="5"/><path d="{d}" stroke="#fff" stroke-width="1.5" stroke-dasharray="10 10"/>'

def yas_scene(w=1080,h=520):
    b=h-130
    body=DEFS+sun(w*0.72,b-200,220)
    body+=gridshell(420,b,460,120)+theme_roof(40,b,330)
    body+=tower(900,b,60,200)+tower(970,b,46,150,1)
    body+=track(40,w-40,b+34)
    body+=palm(380,b,120,1)+palm(895,b,96,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+64,w,2)+dhow(150,b+100,0.7)
    return _svg(w,h,body)

# ---- added 25 Nov 2026 ----
def gauge(cx,cy,r=300,val=0.0,labels=('0%','5%')):
    # semicircle meter, needle at val (0..1, left->right)
    import math
    out=f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}"/>'
    out+=f'<path d="M{cx-r+34} {cy} A{r-34} {r-34} 0 0 1 {cx+r-34} {cy}" stroke="{L}" stroke-width="1.3"/>'
    for k in range(21):
        a=math.pi*(1-k/20); l=26 if k%5==0 else 12
        x1=cx+(r-4)*math.cos(a); y1=cy-(r-4)*math.sin(a); x2=cx+(r-4-l)*math.cos(a); y2=cy-(r-4-l)*math.sin(a)
        out+=f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke-width="{2 if k%5==0 else 1.2}"/>'
    a=math.pi*(1-val)
    out+=f'<path d="M{cx} {cy} L{cx+(r-70)*math.cos(a):.1f} {cy-(r-70)*math.sin(a):.1f}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="16" fill="#fff" stroke-width="3"/>'
    return out

def qasr_watan(x,y,s=1):
    # Qasr Al Watan style: wide palace, big central dome, side domes, arcade
    def dome(cx,b,r,h):
        return f'<path d="M{cx-r} {b} Q{cx-r} {b-h*0.9} {cx} {b-h} Q{cx+r} {b-h*0.9} {cx+r} {b}"/><path d="M{cx} {b-h} L{cx} {b-h-18*s}"/>'
    w=440*s
    out=f'<path d="M{x-w} {y} L{x+w} {y} M{x-w+20*s} {y} L{x-w+20*s} {y-90*s} L{x+w-20*s} {y-90*s} L{x+w-20*s} {y}"/>'
    out+=f'<path d="M{x-w+10*s} {y-90*s} L{x+w-10*s} {y-90*s}"/>'
    for k in range(-9,10):
        xx=x+k*44*s
        out+=f'<path d="M{xx-14*s} {y} L{xx-14*s} {y-46*s} Q{xx} {y-66*s} {xx+14*s} {y-46*s} L{xx+14*s} {y}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<rect x="{x-120*s}" y="{y-150*s}" width="{240*s}" height="{60*s}"/>'
    out+=dome(x,y-150*s,110*s,170*s)+f'<path d="M{x-80*s} {y-150*s} Q{x} {y-290*s} {x+80*s} {y-150*s}" stroke="{L}" stroke-width="1.3"/>'
    for sx in (-1,1):
        out+=dome(x+sx*230*s,y-90*s,44*s,70*s)+dome(x+sx*350*s,y-90*s,30*s,48*s)
    return out

def qasr_scene(w=1080,h=520):
    b=h-110
    body=DEFS+sun(w*0.5,b-210,250)+qasr_watan(w/2,b,1.05)+palm(40,b,110,1)+palm(1040,b,110,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+f'<path d="M140 {b+28} L{w-140} {b+28}" stroke="{L}" stroke-width="1.4"/>'+f'<path d="M260 {b+52} L{w-260} {b+52}" stroke="{L}" stroke-width="1.2"/>'
    return _svg(w,h,body)

def supply_scene(w=1080,h=640,vals=((2027,14.6),(2028,24.2))):
    # two towers whose heights are proportional to the values
    b=h-80; mx=max(v for _,v in vals); out=DEFS+sun(w*0.5,b-260,260)
    xs=[w*0.30,w*0.62]
    for (yr,v),x in zip(vals,xs):
        hh=(h-230)*v/mx; tw=170
        out+=f'<rect x="{x-tw/2}" y="{b-hh}" width="{tw}" height="{hh}" fill="#fff"/>'
        for k in range(1,int(hh/26)):
            out+=f'<path d="M{x-tw/2+10} {b-k*26} L{x+tw/2-10} {b-k*26}" stroke="{L}" stroke-width="1"/>'
        out+=f'<path d="M{x} {b-hh} L{x} {b-hh-30}"/>'
    out+=crane(w*0.83,b,h-200,180) if 'crane' in globals() else ''
    out+=palm(70,b,110,1)+f'<path d="M30 {b} L{w-30} {b}"/>'
    return _svg(w,h,out)

def seal(cx,cy,r=150,text='TAWTHEEQ · REGISTERED · ABU DHABI · '):
    import math
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}"/><circle cx="{cx}" cy="{cy}" r="{r-14}" stroke="{L}" stroke-width="1.2"/><circle cx="{cx}" cy="{cy}" r="{r-62}"/>'
    for k in range(48):
        a=2*math.pi*k/48; out+=f'<path d="M{cx+(r+6)*math.cos(a):.1f} {cy+(r+6)*math.sin(a):.1f} L{cx+(r+14)*math.cos(a):.1f} {cy+(r+14)*math.sin(a):.1f}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<defs><path id="sp{cx}" d="M{cx-r+38} {cy} A{r-38} {r-38} 0 1 1 {cx+r-38} {cy} A{r-38} {r-38} 0 1 1 {cx-r+38} {cy}"/></defs>'
    out+=f'<text font-family="MS" font-size="19" font-weight="500" letter-spacing="5" fill="{G}" stroke="none"><textPath href="#sp{cx}">{text}{text}</textPath></text>'
    out+=f'<path d="M{cx-34} {cy+2} L{cx-8} {cy+28} L{cx+40} {cy-26}" stroke-width="6"/>'
    return out

def shop(x,y,s=1):
    return f'<path d="M{x} {y} L{x} {y-90*s} L{x+160*s} {y-90*s} L{x+160*s} {y}"/><path d="M{x-10*s} {y-90*s} L{x+170*s} {y-90*s} L{x+160*s} {y-120*s} L{x} {y-120*s} Z"/>'+''.join(f'<path d="M{x+i*32*s} {y-90*s} q{16*s} {22*s} {32*s} 0" stroke="{L}" stroke-width="1.4"/>' for i in range(5))+f'<rect x="{x+20*s}" y="{y-60*s}" width="{60*s}" height="{60*s}" stroke="{L}"/><rect x="{x+100*s}" y="{y-60*s}" width="{40*s}" height="{40*s}" stroke="{L}"/>'

def factory(x,y,s=1):
    return f'<path d="M{x} {y} L{x} {y-60*s} L{x+50*s} {y-90*s} L{x+50*s} {y-60*s} L{x+100*s} {y-90*s} L{x+100*s} {y-60*s} L{x+150*s} {y-90*s} L{x+150*s} {y} Z"/><path d="M{x+120*s} {y-90*s} L{x+120*s} {y-150*s} L{x+140*s} {y-150*s} L{x+140*s} {y-80*s}"/><path d="M{x+130*s} {y-165*s} q12 -12 0 -24 q-12 -12 0 -24" stroke="{L}" stroke-width="1.4"/>'+''.join(f'<rect x="{x+15*s+i*45*s}" y="{y-40*s}" width="{25*s}" height="{20*s}" stroke="{L}"/>' for i in range(3))

def handover_scene(w=1080,h=540):
    # finished tower + villa, big key with tag, crane leaving
    b=h-90
    body=DEFS+sun(w*0.55,b-220,240)
    body+=tower(160,b,90,330)+tower(260,b,64,240,1)+villa(600,b,0.95)
    body+=crane(930,b,300,150).replace(f'stroke="{G}"',f'stroke="{L}"') if 'crane' in globals() else ''
    kx,ky=430,b-200
    body+=f'<circle cx="{kx}" cy="{ky}" r="52" fill="#fff" stroke-width="4"/><circle cx="{kx}" cy="{ky}" r="20" stroke-width="3"/>'
    body+=f'<path d="M{kx+52} {ky} L{kx+190} {ky} M{kx+150} {ky} L{kx+150} {ky+30} M{kx+180} {ky} L{kx+180} {ky+24}" stroke-width="7"/>'
    body+=palm(60,b,110,1)+f'<path d="M30 {b} L{w-30} {b}"/>'+water(b+26,w,2)
    return _svg(w,h,body)

# ---- added 26 Nov 2026 ----
def _cone(bx,by,wb,tx,ty,wt,fill='#fff'):
    # truncated funnel cone (wide top) with elliptical rim, Gehry-style
    out=f'<path d="M{bx-wb/2} {by} L{tx-wt/2} {ty} A{wt/2} {wt*0.16} 0 0 1 {tx+wt/2} {ty} L{bx+wb/2} {by} Z" fill="{fill}"/>'
    out+=f'<ellipse cx="{tx}" cy="{ty}" rx="{wt/2}" ry="{wt*0.16}" fill="{fill}"/>'
    for f in (0.33,0.66):
        out+=f'<path d="M{bx-wb/2+wb*f} {by} L{tx-wt/2+wt*f} {ty+wt*0.15}" stroke="{L}" stroke-width="1.1"/>'
    return out

def guggenheim(x,y,s=1):
    # Guggenheim Abu Dhabi impression: stacked gallery boxes + tilted cones of varying heights
    S=lambda v:v*s
    out=''
    boxes=[(-330,90,200,0),(-150,120,180,0),(10,80,220,0),(-240,60,150,90),(-60,70,170,120),(120,55,140,80),(210,95,160,0)]
    for dx,hh,ww,up in boxes:
        bx=x+S(dx); by=y-S(up)
        out+=f'<rect x="{bx}" y="{by-S(hh)}" width="{S(ww)}" height="{S(hh)}" fill="#fff"/>'
        for k in range(1,int(ww/36)): out+=f'<path d="M{bx+S(k*36)} {by-S(hh)+S(8)} L{bx+S(k*36)} {by-S(8)}" stroke="{L}" stroke-width="1"/>'
    cones=[(-250,150,60,-280,330,110),(-40,200,70,-10,420,150),(170,170,60,210,350,120),(330,90,46,360,250,90),(-380,60,40,-410,200,70)]
    for dx,up,wb,tdx,tup,wt in cones:
        out+=_cone(x+S(dx),y-S(up),S(wb),x+S(tdx),y-S(tup),S(wt))
    out+=f'<path d="M{x-S(440)} {y} L{x+S(440)} {y}"/>'
    return out

def guggenheim_scene(w=1080,h=560):
    b=h-110
    body=DEFS+sun(w*0.62,b-300,250)+guggenheim(w/2,b,1.0)+palm(50,b,110,1)+palm(1030,b,100,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+26,w,3)
    return _svg(w,h,body)

def district_map(w=900,h=620,pins=()):
    # stylised Saadiyat Cultural District: coastline, lagoon, road, pins (x,y,label) drawn by caller
    body=DEFS+sun(w*0.5,h*0.5,300)
    body+=f'<path d="M20 {h*0.72} Q{w*0.25} {h*0.62} {w*0.45} {h*0.70} T{w*0.8} {h*0.66} T{w-20} {h*0.74}"/>'
    body+=water(h*0.80,w,3)
    body+=f'<path d="M{w*0.08} {h*0.12} Q{w*0.5} {h*0.02} {w*0.92} {h*0.18}" stroke="{L}" stroke-width="10" opacity="0.35"/>'
    body+=f'<path d="M{w*0.08} {h*0.12} Q{w*0.5} {h*0.02} {w*0.92} {h*0.18}" stroke-dasharray="14 12" stroke-width="1.4"/>'
    body+=f'<path d="M{w*0.30} {h*0.55} Q{w*0.36} {h*0.48} {w*0.44} {h*0.55} Q{w*0.38} {h*0.60} {w*0.30} {h*0.55} Z" stroke="{L}" stroke-width="1.4"/>'
    for px,py,big in pins:
        r=13 if big else 8
        body+=f'<circle cx="{px}" cy="{py}" r="{r}" fill="{G if big else "#fff"}" stroke="{G}" stroke-width="2.5"/>'
        if big: body+=f'<circle cx="{px}" cy="{py}" r="{r+14}" stroke="{G}" stroke-width="1.4"/>'
    return _svg(w,h,body)

def keytag(cx,cy,w=320,h=560,text1='',text2=''):
    # hotel key tag: rounded-top tag with hole, ring and key
    x0=cx-w/2; y0=cy-h/2
    out=f'<path d="M{x0} {y0+w/2} A{w/2} {w/2} 0 0 1 {x0+w} {y0+w/2} L{x0+w} {y0+h-30} Q{x0+w} {y0+h} {x0+w-30} {y0+h} L{x0+30} {y0+h} Q{x0} {y0+h} {x0} {y0+h-30} Z" fill="#fff" stroke-width="2.5"/>'
    out+=f'<path d="M{x0+16} {y0+w/2} A{w/2-16} {w/2-16} 0 0 1 {x0+w-16} {y0+w/2} L{x0+w-16} {y0+h-40} Q{x0+w-16} {y0+h-16} {x0+w-40} {y0+h-16} L{x0+40} {y0+h-16} Q{x0+16} {y0+h-16} {x0+16} {y0+h-40} Z" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<circle cx="{cx}" cy="{y0+70}" r="22" stroke-width="2.5"/>'
    out+=f'<circle cx="{cx}" cy="{y0-40}" r="58" stroke-width="3"/>'
    kx,ky=cx+40,y0-90
    out+=f'<circle cx="{kx}" cy="{ky}" r="26" fill="#fff" stroke-width="3.5"/><circle cx="{kx}" cy="{ky}" r="9" stroke-width="2.5"/><path d="M{kx+26} {ky} L{kx+130} {ky} M{kx+100} {ky} L{kx+100} {ky+22} M{kx+122} {ky} L{kx+122} {ky+16}" stroke-width="5"/>'
    return out

def door_hanger(cx,cy,w=420,h=900):
    x0=cx-w/2; y0=cy-h/2; r=78
    out=f'<path d="M{x0} {y0+40} Q{x0} {y0} {x0+40} {y0} L{x0+w-40} {y0} Q{x0+w} {y0} {x0+w} {y0+40} L{x0+w} {y0+h-30} Q{x0+w} {y0+h} {x0+w-30} {y0+h} L{x0+30} {y0+h} Q{x0} {y0+h} {x0} {y0+h-30} Z" fill="#fff" stroke-width="2.5"/>'
    out+=f'<circle cx="{cx}" cy="{y0+130}" r="{r}" stroke-width="2.5"/><path d="M{cx+r*0.7} {y0+130-r*0.7} L{x0+w-10} {y0+20}" stroke-width="2.5"/>'
    out+=f'<path d="M{x0+22} {y0+250} L{x0+w-22} {y0+250}" stroke="{L}" stroke-width="1.3"/>'
    return out

def ticket(x,y,w=820,h=420,stub=220):
    # museum ticket with perforated stub and notches
    r=34
    out=f'<path d="M{x} {y} L{x+w-stub} {y} A{r} {r} 0 0 0 {x+w-stub+0.1} {y} L{x+w} {y} L{x+w} {y+h/2-r} A{r} {r} 0 0 0 {x+w} {y+h/2+r} L{x+w} {y+h} L{x} {y+h} L{x} {y+h/2+r} A{r} {r} 0 0 0 {x} {y+h/2-r} Z" fill="#fff" stroke-width="2.5"/>'
    out+=f'<path d="M{x+w-stub} {y+10} L{x+w-stub} {y+h-10}" stroke-dasharray="6 10" stroke-width="2"/>'
    out+=f'<rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" stroke="{L}" stroke-width="1.2"/>'
    return out

def height_scale(x,y,h=900,maxv=88,marks=(0,22,44,66,88)):
    # vertical ruler with ticks; value v sits at y - h*v/maxv
    out=f'<path d="M{x} {y} L{x} {y-h}" stroke-width="2.5"/>'
    for v in range(0,maxv+1,2):
        yy=y-h*v/maxv; l=34 if v in marks else (18 if v%10==0 else 9)
        out+=f'<path d="M{x} {yy:.1f} L{x+l} {yy:.1f}" stroke-width="{2 if v in marks else 1.1}"/>'
    return out

# ---- added 27 Nov 2026 ----
def flag_wave(x,y,w=420,h=260,pole=700):
    # UAE flag on a pole in line art: vertical band at the hoist + 3 horizontal wavy bands
    out=f'<path d="M{x} {y} L{x} {y-pole}" stroke-width="4"/><circle cx="{x}" cy="{y-pole-10}" r="10" fill="#fff" stroke-width="3"/>'
    top=y-pole+10
    def wave(yy,amp=18): return f'M{x} {yy} C{x+w*0.3} {yy-amp} {x+w*0.55} {yy+amp} {x+w} {yy-amp*0.4}'
    out+=f'<path d="{wave(top)} L{x+w} {top+h-amp_fix(h)} C{x+w*0.55} {top+h+18} {x+w*0.3} {top+h-18} {x} {top+h} Z" fill="#fff" stroke-width="2.5"/>'
    for k in (1,2):
        out+=f'<path d="{wave(top+h*k/3)}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<path d="M{x+w*0.26} {top-6} C{x+w*0.27} {top+h*0.4} {x+w*0.25} {top+h*0.7} {x+w*0.26} {top+h+6}" stroke-width="2"/>'
    out+=f'<path d="M{x-40} {y} L{x+40} {y} M{x-26} {y-14} L{x+26} {y-14}" stroke-width="3"/>'
    return out
def amp_fix(h): return 7

def calendar_leaf(x,y,w=300,h=320,rings=2):
    # tear-off calendar page with binder rings; text overlaid in HTML
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke-width="2.5"/>'
    out+=f'<path d="M{x} {y+h*0.28} L{x+w} {y+h*0.28}" stroke-width="2"/>'
    out+=f'<rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h*0.28-12}" rx="16" fill="#F6EEDC" stroke="none"/>'
    for i in range(rings):
        rx=x+w*(i+1)/(rings+1)
        out+=f'<rect x="{rx-9}" y="{y-26}" width="18" height="48" rx="9" fill="#fff" stroke-width="2.5"/>'
    out+=f'<path d="M{x+14} {y+h-1} L{x+w-14} {y+h-1}" stroke="{L}" stroke-dasharray="4 7" stroke-width="1.5"/>'
    return out

def lantern(cx,top,s=1,chain=200):
    # Ramadan/Friday fanous: chain, cap, glass body with arches, base
    out=f'<path d="M{cx} {top} L{cx} {top+chain*s}" stroke-dasharray="3 7" stroke-width="2"/>'
    y=top+chain*s
    out+=f'<circle cx="{cx}" cy="{y+14*s}" r="{14*s}" stroke-width="2.5"/>'
    y+=28*s
    out+=f'<path d="M{cx-30*s} {y+50*s} Q{cx} {y-30*s} {cx+30*s} {y+50*s} Z" fill="#fff" stroke-width="2.5"/>'
    y+=50*s
    out+=f'<path d="M{cx-80*s} {y} L{cx+80*s} {y} L{cx+64*s} {y+24*s} L{cx-64*s} {y+24*s} Z" fill="#fff" stroke-width="2.5"/>'
    y+=24*s; bh=230*s
    out+=f'<path d="M{cx-64*s} {y} L{cx-90*s} {y+bh*0.45} L{cx-64*s} {y+bh} L{cx+64*s} {y+bh} L{cx+90*s} {y+bh*0.45} L{cx+64*s} {y} Z" fill="#fff" stroke-width="2.5"/>'
    for dx in (-36,0,36):
        out+=f'<path d="M{cx+dx*s-14*s} {y+bh-26*s} L{cx+dx*s-14*s} {y+bh*0.42} Q{cx+dx*s} {y+bh*0.26} {cx+dx*s+14*s} {y+bh*0.42} L{cx+dx*s+14*s} {y+bh-26*s}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<path d="M{cx-90*s} {y+bh*0.45} L{cx+90*s} {y+bh*0.45}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<ellipse cx="{cx}" cy="{y+bh*0.62}" rx="{10*s}" ry="{18*s}" fill="#F3E7CC" stroke-width="1.6"/>'
    y+=bh
    out+=f'<path d="M{cx-64*s} {y} L{cx-40*s} {y+30*s} L{cx+40*s} {y+30*s} L{cx+64*s} {y}" fill="#fff" stroke-width="2.5"/><path d="M{cx} {y+30*s} L{cx} {y+56*s}" stroke-width="2.5"/><circle cx="{cx}" cy="{y+62*s}" r="{6*s}" stroke-width="2"/>'
    return out

def crescent(cx,cy,r=70):
    return f'<path d="M{cx+r*0.2} {cy-r} A{r} {r} 0 1 0 {cx+r*0.2} {cy+r} A{r*0.78} {r*0.78} 0 1 1 {cx+r*0.2} {cy-r} Z" fill="#fff" stroke-width="2.5"/>'

def star4(cx,cy,r=16):
    return f'<path d="M{cx} {cy-r} Q{cx+r*0.18} {cy-r*0.18} {cx+r} {cy} Q{cx+r*0.18} {cy+r*0.18} {cx} {cy+r} Q{cx-r*0.18} {cy+r*0.18} {cx-r} {cy} Q{cx-r*0.18} {cy-r*0.18} {cx} {cy-r} Z" stroke-width="1.8"/>'

def signpost(x,y,h=820,boards=((-1,0),(1,1),(-1,2),(1,3)),bw=300,bh=86):
    # wooden-sign style post with arrow boards; boards=(dir,-1 left/+1 right, row); labels via HTML
    out=f'<path d="M{x-14} {y} L{x-14} {y-h} L{x+14} {y-h} L{x+14} {y}" fill="#fff" stroke-width="2.5"/><path d="M{x-14} {y-h} L{x} {y-h-22} L{x+14} {y-h}" stroke-width="2.5"/>'
    for d,row in boards:
        by=y-h+60+row*(bh+44)
        if d>0: pts=f'{x+6},{by} {x+bw},{by} {x+bw+40},{by+bh/2} {x+bw},{by+bh} {x+6},{by+bh}'
        else: pts=f'{x-6},{by} {x-bw},{by} {x-bw-40},{by+bh/2} {x-bw},{by+bh} {x-6},{by+bh}'
        out+=f'<polygon points="{pts}" fill="#fff" stroke-width="2.5"/>'
    out+=f'<path d="M{x-120} {y} Q{x} {y-24} {x+120} {y}" stroke="{L}" stroke-width="1.6"/>'
    return out

def pushpin(cx,cy,s=1):
    return f'<circle cx="{cx}" cy="{cy}" r="{20*s}" fill="#F6EEDC" stroke-width="2.5"/><circle cx="{cx-6*s}" cy="{cy-6*s}" r="{5*s}" stroke="{L}" stroke-width="1.5"/><path d="M{cx} {cy+20*s} L{cx} {cy+44*s}" stroke-width="2.5"/>'

# ---- added 28 Nov 2026 ----
def tree(x,y,h=110,r=46):
    # rounded park tree: trunk + cloud crown
    out=f'<path d="M{x} {y} L{x} {y-h*0.55} M{x} {y-h*0.42} L{x-14} {y-h*0.6} M{x} {y-h*0.48} L{x+16} {y-h*0.66}"/>'
    cy=y-h*0.55-r*0.7
    out+=f'<path d="M{x-r} {cy+r*0.3} q{-r*0.2} {-r*0.9} {r*0.55} {-r*0.95} q{r*0.4} {-r*0.55} {r*0.9} {-r*0.1} q{r*0.75} {r*0.05} {r*0.55} {r*0.95} q{-r*0.2} {r*0.5} {-r*0.9} {r*0.4} q{-r*0.5} {r*0.15} {-r*1.1} {-r*0.3}z"/>'
    return out

def midrise(x,y,w,h,cols=4):
    # residential block with balconies grid
    out=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}"/><path d="M{x-8} {y-h} L{x+w+8} {y-h}"/>'
    rows=int(h/34)
    for r in range(1,rows):
        yy=y-h+r*34
        out+=f'<path d="M{x} {yy} L{x+w} {yy}" stroke="{L}" stroke-width="1.1"/>'
        for c in range(cols):
            cx=x+8+c*(w-16)/cols
            out+=f'<rect x="{cx+4}" y="{yy-24}" width="{(w-16)/cols-8}" height="16" stroke="{L}" stroke-width="1"/>'
    return out

def pergola(x,y,w=360,h=120):
    # leaf canopy pergola on slim columns (park shade structure)
    out=''
    for i in range(5):
        cx=x+20+i*(w-40)/4
        out+=f'<path d="M{cx} {y} L{cx} {y-h+24}"/>'
    out+=f'<path d="M{x-20} {y-h+20} Q{x+w*0.25} {y-h-30} {x+w*0.5} {y-h+10} Q{x+w*0.75} {y-h-34} {x+w+20} {y-h+18}"/>'
    for i in range(0,int(w)+40,30):
        xx=x-20+i
        out+=f'<path d="M{xx} {y-h+14} q8 -14 18 -4 q-6 12 -18 4z" stroke="{L}" stroke-width="1.2"/>'
    return out

def canopy_scene(w=1080,h=520):
    # waterfront apartments behind a park with a leaf canopy, Yas-style low skyline
    b=h-120
    body=DEFS+sun(w*0.26,b-250,210)
    body+=midrise(560,b,150,300,4)+midrise(730,b,130,240,3)+midrise(880,b,120,190,3)
    body+=pergola(120,b,360,130)
    body+=tree(70,b,120,40)+tree(520,b,140,48)+tree(1010,b,110,36)
    body+=f'<path d="M20 {b} L{w-20} {b}"/><path d="M60 {b+22} L{w-60} {b+22}" stroke="{L}" stroke-width="1.4"/>'
    body+=water(b+52,w,2)+dhow(860,b+100,0.6)
    return _svg(w,h,body)

def globe(cx,cy,r=150):
    # line-art globe with meridians/parallels and a pin
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
    for k in (0.35,0.7):
        out+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*k}" ry="{r}" stroke="{L}" stroke-width="1.3"/>'
    for k in (-0.6,-0.25,0.25,0.6):
        yy=cy+k*r; hw=(r*r-(k*r)**2)**0.5
        out+=f'<path d="M{cx-hw} {yy} L{cx+hw} {yy}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<path d="M{cx} {cy-r} L{cx} {cy+r}" stroke="{L}" stroke-width="1.3"/><path d="M{cx-r} {cy} L{cx+r} {cy}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<path d="M{cx-r-30} {cy+r+30} L{cx+r+30} {cy+r+30}"/><path d="M{cx} {cy+r} L{cx} {cy+r+30}"/>'
    return out

def speech_bubble(x,y,w,h,tail='left'):
    t=f'M{x+60} {y+h} l-10 46 l52 -46' if tail=='left' else f'M{x+w-110} {y+h} l58 46 l-6 -46'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#fff"/><path d="{t}" fill="#fff"/><path d="M{x+18} {y+h-1.5} L{x+w-18} {y+h-1.5}" stroke="#fff" stroke-width="3"/>'+f'<path d="{t}"/>'

# ---- added 29 Nov 2026 ----
def umbrella(x,y,h=150,r=80):
    # beach parasol with scalloped canopy
    out=f'<path d="M{x} {y} L{x} {y-h}"/>'
    out+=f'<path d="M{x-r} {y-h+28} Q{x} {y-h-50} {x+r} {y-h+28}"/>'
    d=f'M{x-r} {y-h+28}'
    for i in range(4): d+=f' q{r/4} 14 {r/2} 0'
    out+=f'<path d="{d}"/><path d="M{x} {y-h-11} L{x} {y-h+28} M{x} {y-h-11} Q{x-r*0.45} {y-h-4} {x-r*0.5} {y-h+28} M{x} {y-h-11} Q{x+r*0.45} {y-h-4} {x+r*0.5} {y-h+28}" stroke="{L}" stroke-width="1.3"/>'
    return out

def lounger(x,y,s=1):
    return f'<path d="M{x} {y} L{x+8*s} {y-20*s} L{x+90*s} {y-20*s} L{x+124*s} {y-58*s} M{x+86*s} {y-20*s} L{x+96*s} {y} M{x+18*s} {y-20*s} L{x+12*s} {y}"/>'

def grass(x,y,s=1):
    return f'<path d="M{x} {y} q{-6*s} {-24*s} {-18*s} {-34*s} M{x} {y} q{2*s} {-30*s} {-2*s} {-46*s} M{x} {y} q{8*s} {-22*s} {20*s} {-30*s}" stroke="{L}" stroke-width="1.4"/>'

def saadiyat_beach_scene(w=1080,h=560):
    # Saadiyat beach: low-rise beachfront residences + dunes + parasols + calm sea
    b=h-200
    body=DEFS+sun(w*0.72,b-170,200)
    body+=midrise(110,b,160,170,4)+midrise(290,b,120,130,3)+villa(470,b,0.9)
    body+=palm(80,b,130,1)+palm(450,b,120,-1)+palm(700,b,150,1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'
    body+=f'<path d="M20 {b+40} Q{w*0.3} {b+20} {w*0.55} {b+44} T{w-20} {b+36}" stroke="{L}" stroke-width="1.5"/>'
    body+=grass(60,b+34)+grass(130,b+30,0.8)+grass(980,b+36,0.9)
    body+=umbrella(640,b+80,130,70)+lounger(670,b+80,0.8)+umbrella(860,b+86,120,62)+lounger(880,b+86,0.7)
    body+=water(b+110,w,4,16)
    return _svg(w,h,body)

def doc(x,y,w=220,h=290,fold=46,lines=5,seal=False,rot=0):
    # paper document with folded corner, text lines, optional round seal
    cx,cy=x+w/2,y+h/2
    out=f'<g transform="rotate({rot} {cx} {cy})"><path d="M{x} {y} L{x+w-fold} {y} L{x+w} {y+fold} L{x+w} {y+h} L{x} {y+h} Z" fill="#fff"/><path d="M{x+w-fold} {y} L{x+w-fold} {y+fold} L{x+w} {y+fold}"/>'
    for k in range(lines):
        yy=y+fold+20+k*28
        if yy>y+h-30: break
        out+=f'<path d="M{x+26} {yy} L{x+w-(60 if k%2 else 30)} {yy}" stroke="{L}" stroke-width="1.5"/>'
    if seal:
        out+=f'<circle cx="{x+w-56}" cy="{y+h-56}" r="30"/><circle cx="{x+w-56}" cy="{y+h-56}" r="20" stroke="{L}" stroke-width="1.2"/><path d="M{x+w-66} {y+h-56} l7 8 l13 -16"/>'
    return out+'</g>'

def doc_stack(w=620,h=520):
    body=DEFS
    body+=doc(70,110,230,300,46,6,False,-12)+doc(330,90,230,300,46,6,False,10)+doc(190,70,250,330,50,7,True,0)
    body+=f'<path d="M60 {h-60} L{w-60} {h-60}" stroke="{L}" stroke-width="1.4"/>'
    return _svg(w,h,body)

def envelope(x,y,w=760,h=480):
    # open envelope with a letter sliding out
    out=f'<rect x="{x+60}" y="{y-150}" width="{w-120}" height="{h}" fill="#fff"/>'
    for k in range(4): out+=f'<path d="M{x+110} {y-90+k*34} L{x+w-(150 if k%2 else 110)} {y-90+k*34}" stroke="{L}" stroke-width="1.5"/>'
    out+=f'<path d="M{x} {y} L{x} {y+h} L{x+w} {y+h} L{x+w} {y} L{x+w/2} {y+h*0.55} Z" fill="#fff"/>'
    out+=f'<path d="M{x} {y+h} L{x+w*0.4} {y+h*0.45} M{x+w} {y+h} L{x+w*0.6} {y+h*0.45}" stroke="{L}" stroke-width="1.5"/>'
    out+=f'<path d="M{x} {y} L{x+w/2} {y-h*0.42} L{x+w} {y}" stroke="{L}" stroke-width="1.5"/>'
    return out

def arrow_up(x0,y0,x1,y1):
    # rising zig-zag trend line with arrow head
    mx=(x0+x1)/2
    d=f'M{x0} {y0} L{x0+(x1-x0)*0.3} {y0-(y0-y1)*0.35} L{x0+(x1-x0)*0.48} {y0-(y0-y1)*0.22} L{x0+(x1-x0)*0.75} {y0-(y0-y1)*0.7} L{x1} {y1}'
    return f'<path d="{d}" stroke-width="3"/><path d="M{x1-34} {y1+4} L{x1} {y1} L{x1-6} {y1+34}" stroke-width="3"/>'

# ---- added 3 Dec 2026 ----
def yacht(x,y,s=1):
    # small motor yacht, side view
    out=f'<path d="M{x} {y} L{x+170*s} {y} Q{x+200*s} {y-6*s} {x+214*s} {y-26*s} L{x+10*s} {y-26*s} Z" fill="#fff"/>'
    out+=f'<path d="M{x+40*s} {y-26*s} L{x+56*s} {y-50*s} L{x+150*s} {y-50*s} L{x+170*s} {y-26*s}"/>'
    out+=f'<path d="M{x+66*s} {y-40*s} L{x+96*s} {y-40*s} M{x+108*s} {y-40*s} L{x+140*s} {y-40*s}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<path d="M{x+92*s} {y-50*s} L{x+92*s} {y-74*s} L{x+118*s} {y-50*s}" stroke="{L}" stroke-width="1.3"/>'
    return out

def lamp(x,y,h=120):
    # promenade street lamp
    return f'<path d="M{x} {y} L{x} {y-h} q0 -16 18 -16 L{x+30} {y-h-16}"/><path d="M{x+22} {y-h-16} l8 12 l8 -12" stroke="{L}" stroke-width="1.4"/><path d="M{x-10} {y} L{x+10} {y}"/>'

def curve_block(x,y,w,h,floors=6):
    # low-rise waterfront block with a curved roof (Al Raha Beach / Al Bandar feel)
    out=f'<path d="M{x} {y} L{x} {y-h} Q{x+w/2} {y-h-40} {x+w} {y-h} L{x+w} {y}" fill="#fff"/>'
    for k in range(1,floors):
        yy=y-k*h/floors
        out+=f'<path d="M{x} {yy} L{x+w} {yy}" stroke="{L}" stroke-width="1.1"/>'
    for k in range(1,int(w/40)):
        out+=f'<path d="M{x+k*40} {y} L{x+k*40} {y-h+6}" stroke="{L}" stroke-width="1"/>'
    return out

def pontoon(x0,x1,y,n=5):
    out=f'<path d="M{x0} {y} L{x1} {y}"/>'
    for i in range(n+1):
        xx=x0+i*(x1-x0)/n
        out+=f'<path d="M{xx} {y} L{xx} {y+22}" stroke="{L}" stroke-width="1.4"/>'
    return out

def raha_marina_scene(w=1080,h=560):
    # Al Raha Beach marina: curved low-rise waterfront blocks, promenade lamps, pontoon, yachts
    b=h-210
    body=DEFS+sun(w*0.22,b-230,190)
    body+=curve_block(300,b,220,230,7)+curve_block(540,b,180,190,6)+curve_block(740,b,240,260,8)
    body+=tower(140,b,70,300)+palm(90,b,120,1)+palm(1010,b,130,-1)
    for xx in (330,560,780,960): body+=lamp(xx,b+40,90)
    body+=f'<path d="M20 {b} L{w-20} {b}"/><path d="M20 {b+40} L{w-20} {b+40}"/>'
    body+=pontoon(180,760,b+100,8)
    body+=yacht(220,b+150,0.9)+yacht(520,b+156,0.75)+dhow(820,b+150,0.7)
    body+=water(b+170,w,3,14)
    return _svg(w,h,body)

def compass(cx,cy,r=220):
    # compass rose: double ring, ticks, N/E/S/W star
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}"/><circle cx="{cx}" cy="{cy}" r="{r-18}" stroke="{L}" stroke-width="1.3"/>'
    import math
    for i in range(72):
        a=math.radians(i*5); l=16 if i%18==0 else (10 if i%2==0 else 5)
        out+=f'<path d="M{cx+(r-18)*math.sin(a):.1f} {cy-(r-18)*math.cos(a):.1f} L{cx+(r-18-l)*math.sin(a):.1f} {cy-(r-18-l)*math.cos(a):.1f}" stroke="{L}" stroke-width="1.2"/>'
    k=r*0.72; m=r*0.13
    for ang in (0,90,180,270):
        a=math.radians(ang); p=math.radians(ang+90)
        tx,ty=cx+k*math.sin(a),cy-k*math.cos(a)
        lx,ly=cx+m*math.sin(p),cy-m*math.cos(p); rx,ry=cx-m*math.sin(p),cy+m*math.cos(p)
        fill=G if ang==0 else '#fff'
        out+=f'<path d="M{lx:.1f} {ly:.1f} L{tx:.1f} {ty:.1f} L{rx:.1f} {ry:.1f} Z" fill="{fill}"/>'
    k2=r*0.45; m2=r*0.08
    for ang in (45,135,225,315):
        a=math.radians(ang); p=math.radians(ang+90)
        tx,ty=cx+k2*math.sin(a),cy-k2*math.cos(a)
        lx,ly=cx+m2*math.sin(p),cy-m2*math.cos(p); rx,ry=cx-m2*math.sin(p),cy+m2*math.cos(p)
        out+=f'<path d="M{lx:.1f} {ly:.1f} L{tx:.1f} {ty:.1f} L{rx:.1f} {ry:.1f} Z" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<circle cx="{cx}" cy="{cy}" r="10" fill="#fff"/>'
    return out

def balance(cx,top,w=520,h=420):
    # balance scale: post, beam, two hanging pans (left slightly lower)
    out=f'<path d="M{cx} {top} L{cx} {top+h}"/><path d="M{cx-90} {top+h} L{cx+90} {top+h}"/><path d="M{cx-50} {top+h} Q{cx} {top+h-40} {cx+50} {top+h}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<circle cx="{cx}" cy="{top}" r="12"/><path d="M{cx-w/2} {top+24} L{cx+w/2} {top-4}"/>'
    for px,py in ((cx-w/2,top+24),(cx+w/2,top-4)):
        out+=f'<path d="M{px} {py} L{px-70} {py+150} M{px} {py} L{px+70} {py+150}" stroke="{L}" stroke-width="1.4"/><path d="M{px-90} {py+150} Q{px} {py+200} {px+90} {py+150} Z" fill="#fff"/>'
    return out

def stamp_frame(x,y,w,h,r=12):
    # postage stamp: perforated edge made of half-circle bites
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>'
    nx=int(w/(2.6*r)); ny=int(h/(2.6*r))
    for i in range(nx+1):
        xx=x+i*w/nx
        out+=f'<circle cx="{xx}" cy="{y}" r="{r*0.6}" fill="#fff" stroke="#fff"/><circle cx="{xx}" cy="{y+h}" r="{r*0.6}" fill="#fff" stroke="#fff"/>'
    for j in range(ny+1):
        yy=y+j*h/ny
        out+=f'<circle cx="{x}" cy="{yy}" r="{r*0.6}" fill="#fff" stroke="#fff"/><circle cx="{x+w}" cy="{yy}" r="{r*0.6}" fill="#fff" stroke="#fff"/>'
    out+=f'<rect x="{x+28}" y="{y+28}" width="{w-56}" height="{h-56}" stroke="{L}" stroke-width="1.4"/>'
    return out

def moon_sun(cx,cy,r=60,kind='sun'):
    if kind=='sun':
        import math
        out=f'<circle cx="{cx}" cy="{cy}" r="{r*0.5}"/>'
        for i in range(8):
            a=math.radians(i*45)
            out+=f'<path d="M{cx+r*0.68*math.cos(a):.1f} {cy+r*0.68*math.sin(a):.1f} L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}"/>'
        return out
    return f'<path d="M{cx+r*0.3} {cy-r*0.8} A{r*0.8} {r*0.8} 0 1 0 {cx+r*0.6} {cy+r*0.5} A{r*0.65} {r*0.65} 0 1 1 {cx+r*0.3} {cy-r*0.8} Z"/>'+star4(cx+r*0.9,cy-r*0.7,10)

# ---- added 4 Dec 2026 ----
def star8(cx,cy,r=40,fill='#fff'):
    # Islamic 8-point star (two overlapping squares) with inner circle
    import math
    pts=lambda off:' '.join(f'{cx+r*math.cos(math.radians(a+off)):.1f},{cy+r*math.sin(math.radians(a+off)):.1f}' for a in (0,90,180,270))
    return f'<polygon points="{pts(0)}" fill="{fill}"/><polygon points="{pts(45)}" fill="{fill}"/><circle cx="{cx}" cy="{cy}" r="{r*0.38}" stroke="{L}" stroke-width="1.4"/>'

def ogee_arch(x,y,w,h,inner=26):
    # pointed (ogee-tipped) mosque arch frame: outer + inner line, x,y = bottom-left
    def p(o):
        x0,x1=x+o,x+w-o; top=y-h+o*1.2; sh=y-h+w*0.55
        return f'M{x0} {y} L{x0} {sh} Q{x0} {top+w*0.12} {(x0+x1)/2-14} {top+18} Q{(x0+x1)/2} {top+6} {(x0+x1)/2} {top-16} Q{(x0+x1)/2} {top+6} {(x0+x1)/2+14} {top+18} Q{x1} {top+w*0.12} {x1} {sh} L{x1} {y}'
    return f'<path d="{p(0)}" fill="#fff"/><path d="{p(inner)}" stroke="{L}" stroke-width="1.5"/>'

def vault(cx,cy,w=360,h=320):
    # bank safe / escrow vault: box, door with dial + spoke handle, hinges, feet
    import math
    x,y=cx-w/2,cy-h/2
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/><rect x="{x+22}" y="{y+22}" width="{w-44}" height="{h-44}" rx="8" stroke="{L}" stroke-width="1.5"/>'
    out+=f'<path d="M{x+30} {y+h} l0 18 l40 0 l0 -18 M{x+w-70} {y+h} l0 18 l40 0 l0 -18"/>'
    out+=f'<rect x="{x+12}" y="{y+60}" width="14" height="40" rx="4" fill="#fff"/><rect x="{x+12}" y="{y+h-100}" width="14" height="40" rx="4" fill="#fff"/>'
    r=min(w,h)*0.28; dx=cx+w*0.06
    out+=f'<circle cx="{dx}" cy="{cy}" r="{r}"/><circle cx="{dx}" cy="{cy}" r="{r*0.72}" stroke="{L}" stroke-width="1.4"/>'
    for i in range(24):
        a=math.radians(i*15); l=10 if i%6==0 else 5
        out+=f'<path d="M{dx+r*0.72*math.cos(a):.1f} {cy+r*0.72*math.sin(a):.1f} L{dx+(r*0.72-l)*math.cos(a):.1f} {cy+(r*0.72-l)*math.sin(a):.1f}" stroke="{L}" stroke-width="1.2"/>'
    for i in range(3):
        a=math.radians(i*120-90)
        out+=f'<path d="M{dx} {cy} L{dx+r*1.25*math.cos(a):.1f} {cy+r*1.25*math.sin(a):.1f}" stroke-width="3"/><circle cx="{dx+r*1.25*math.cos(a):.1f}" cy="{cy+r*1.25*math.sin(a):.1f}" r="9" fill="#fff"/>'
    out+=f'<circle cx="{dx}" cy="{cy}" r="16" fill="{G}"/>'
    return out

def escrow_scene(w=1080,h=560):
    # protected off-plan money: vault + coin stacks on the left, dotted flow to a tower under construction with crane
    b=h-90
    body=sun(w*0.86,b-330,120)
    body+=vault(300,b-170,330,300)+coins(90,b,4,40)+coins(520,b,3,36)
    body+=f'<path d="M480 {b-250} C 600 {b-360}, 700 {b-360}, 770 {b-300}" stroke-dasharray="3 11"/><path d="M752 {b-316} L772 {b-298} L746 {b-290}"/>'
    body+=frame_tower(720,b,170,330,4)+crane(900,b,420,240)
    body+=f'<path d="M30 {b} L{w-30} {b}"/>'
    body+=palm(640,b,110,1)
    return _svg(w,h,body)

def tick_circle(cx,cy,r=60,kind='tick',filled=False):
    f=G if filled else '#fff'; s='#fff' if filled else G
    mark=(f'<path d="M{cx-r*0.4} {cy+r*0.02} L{cx-r*0.1} {cy+r*0.32} L{cx+r*0.45} {cy-r*0.3}" stroke="{s}" stroke-width="5"/>' if kind=='tick'
          else f'<path d="M{cx-r*0.32} {cy-r*0.32} L{cx+r*0.32} {cy+r*0.32} M{cx+r*0.32} {cy-r*0.32} L{cx-r*0.32} {cy+r*0.32}" stroke="{s}" stroke-width="5"/>')
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'+mark

def tape_measure(x,y,h=900,w=90,marks=4):
    # vertical measuring tape strip with cm ticks and a case at the top
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>'
    n=int(h/12)
    for i in range(1,n):
        l=w*0.5 if i%10==0 else (w*0.32 if i%5==0 else w*0.18)
        out+=f'<path d="M{x} {y+i*12} L{x+l} {y+i*12}" stroke="{L if i%5 else G}" stroke-width="1.3"/>'
    out+=f'<rect x="{x-40}" y="{y-150}" width="{w+80}" height="150" rx="40" fill="#fff"/><circle cx="{x+w/2}" cy="{y-75}" r="38" stroke="{L}" stroke-width="1.5"/><circle cx="{x+w/2}" cy="{y-75}" r="8" fill="{G}"/>'
    return out

def house_frame(x,y,w,h,roof=200):
    # house outline: gable roof + walls (frame for a checklist), x,y = top-left of walls
    return f'<path d="M{x-24} {y+10} L{x+w/2} {y-roof} L{x+w+24} {y+10}" stroke-width="2.5"/><path d="M{x} {y} L{x} {y+h} L{x+w} {y+h} L{x+w} {y}" fill="#fff"/><path d="M{x+w*0.74} {y-roof*0.52} L{x+w*0.74} {y-roof*0.86} L{x+w*0.84} {y-roof*0.86} L{x+w*0.84} {y-roof*0.36}"/>'

def film_strip(x,y,w,h,n=3,hole=18):
    # vertical film strip with sprocket holes and n frames; returns (svg, frame boxes)
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff"/>'
    k=int(h/(hole*2.2))
    for i in range(k):
        yy=y+14+i*h/k
        out+=f'<rect x="{x+16}" y="{yy}" width="{hole}" height="{hole*0.8}" rx="3" stroke="{L}" stroke-width="1.4"/><rect x="{x+w-16-hole}" y="{yy}" width="{hole}" height="{hole*0.8}" rx="3" stroke="{L}" stroke-width="1.4"/>'
    boxes=[]; fh=(h-30-(n-1)*20)/n
    for i in range(n):
        bx,by,bw=x+60,y+15+i*(fh+20),w-120
        out+=f'<rect x="{bx}" y="{by}" width="{bw}" height="{fh}" stroke="{L}" stroke-width="1.5"/>'
        boxes.append((bx,by,bw,fh))
    return out,boxes

# ---- added 5 Dec 2026 ----
def podium(x,y,w=200,h=230):
    # lectern with slanted top, front panel line, microphone on gooseneck
    out=f'<path d="M{x} {y} L{x+w*0.1} {y-h} L{x+w*0.9} {y-h} L{x+w} {y} Z" fill="#fff"/>'
    out+=f'<path d="M{x-10} {y-h} L{x+w+10} {y-h} L{x+w-6} {y-h-26} L{x+6} {y-h-26} Z" fill="#fff"/>'
    out+=f'<path d="M{x+w*0.22} {y-h*0.7} L{x+w*0.78} {y-h*0.7}" stroke="{L}" stroke-width="1.4"/><circle cx="{x+w/2}" cy="{y-h*0.45}" r="{w*0.12}" stroke="{L}" stroke-width="1.4"/>'
    mx=x+w*0.5
    out+=f'<path d="M{mx} {y-h-26} q-6 -50 30 -70"/><rect x="{mx+24}" y="{y-h-118}" width="16" height="30" rx="8" fill="{G}" stroke="none" transform="rotate(30 {mx+32} {y-h-103})"/>'
    return out

def seats(x,y,cols=8,rows=3,gap=58):
    # rows of audience chairs (seen from behind), back row smaller
    out=''
    for r in range(rows):
        s=1-r*0.16; yy=y-r*50; g=gap*s; off=x+r*g*0.5
        for c in range(cols-r):
            cx=off+c*g
            out+=f'<path d="M{cx} {yy} L{cx} {yy-34*s} Q{cx+g*0.35} {yy-46*s} {cx+g*0.7} {yy-34*s} L{cx+g*0.7} {yy}" stroke="{L if r else G}" stroke-width="{1.4 if r else 2}"/>'
    return out

def stage_scene(w=1080,h=560):
    # conference stage: big screen with skyline line + rising chart, podium, audience rows in front
    b=h-40
    body=DEFS+sun(w*0.5,b-330,260)
    sx,sy,sw,sh=250,40,580,300
    body+=f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="#fff"/><rect x="{sx+16}" y="{sy+16}" width="{sw-32}" height="{sh-32}" stroke="{L}" stroke-width="1.3"/>'
    bl=sy+sh-40
    body+=f'<path d="M{sx+50} {bl} L{sx+50} {bl-90} L{sx+90} {bl-90} L{sx+90} {bl} M{sx+110} {bl} L{sx+110} {bl-150} L{sx+150} {bl-160} L{sx+150} {bl} M{sx+170} {bl} L{sx+170} {bl-60} L{sx+220} {bl-60} L{sx+220} {bl}" stroke="{L}" stroke-width="1.5"/>'
    body+=f'<path d="M{sx+260} {bl-30} L{sx+330} {bl-80} L{sx+390} {bl-60} L{sx+460} {bl-150} L{sx+520} {bl-200}" stroke-width="2.5"/><path d="M{sx+500} {bl-200} L{sx+522} {bl-202} L{sx+516} {bl-180}" stroke-width="2.5"/>'
    body+=f'<path d="M{sx+sw/2-50} {sy+sh} L{sx+sw/2-70} {b-150} M{sx+sw/2+50} {sy+sh} L{sx+sw/2+70} {b-150}" stroke="{L}" stroke-width="1.3"/>'
    body+=f'<path d="M60 {b-150} L{w-60} {b-150}"/><path d="M90 {b-130} L{w-90} {b-130}" stroke="{L}" stroke-width="1.3"/>'
    body+=podium(780,b-150,150,170)
    body+=f'<circle cx="170" cy="{b-200}" r="6" fill="{G}" stroke="none"/><path d="M170 {b-150} L170 {b-200} M140 {b-150} L170 {b-200} L200 {b-150}" stroke="{L}" stroke-width="1.4"/>'
    body+=seats(150,b,13,3,62)
    return _svg(w,h,body)

def badge(cx,top,w=320,h=440,strap=260):
    # event lanyard pass: strap V to a clip, card with hole, photo box and text lines (overlay text in HTML)
    x=cx-w/2; y=top+strap
    out=f'<path d="M{cx-150} {top} L{cx-14} {y-30} M{cx+150} {top} L{cx+14} {y-30}" stroke-width="7" stroke="{L}"/>'
    out+=f'<rect x="{cx-24}" y="{y-40}" width="48" height="34" rx="6" fill="#fff"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke-width="2.5"/><rect x="{cx-36}" y="{y+22}" width="72" height="14" rx="7" stroke="{L}" stroke-width="1.5"/>'
    out+=f'<path d="M{x} {y+h-80} L{x+w} {y+h-80}" stroke="{L}" stroke-width="1.4"/><rect x="{x}" y="{y+h-80}" width="{w}" height="80" rx="0" fill="{G}" stroke="none"/><path d="M{x} {y+h-80} L{x} {y+h-22} Q{x} {y+h} {x+22} {y+h} L{x+w-22} {y+h} Q{x+w} {y+h} {x+w} {y+h-22} L{x+w} {y+h-80}" fill="{G}" stroke="none"/>'
    return out

def corniche_scene(w=1080,h=560):
    # Abu Dhabi Corniche: promenade with lamps & palms, beach with umbrellas, towers behind, big flagpole, sea
    b=h-200
    body=DEFS+sun(w*0.8,b-250,200)
    for t in [(380,64,300),(450,54,350,1),(512,70,260),(600,60,390),(668,66,320,1),(744,58,280),(810,70,340)]:
        body+=tower(t[0],b,t[1],t[2],t[3] if len(t)>3 else 0)
    body+=f'<path d="M150 {b} L150 {b-420}" stroke-width="3"/><path d="M150 {b-420} q40 14 80 0 t80 0 l0 90 q-40 14 -80 0 t-80 0" stroke="{L}" stroke-width="1.6"/><path d="M178 {b-415} L178 {b-325}" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<path d="M20 {b} L{w-20} {b}"/><path d="M20 {b+36} L{w-20} {b+36}" stroke="{L}" stroke-width="1.4"/>'
    for xx in (260,880,1000): body+=palm(xx,b,120,1 if xx<500 else -1)
    for xx in (330,560,780): body+=lamp(xx,b,80)
    body+=f'<path d="M20 {b+70} Q300 {b+60} 540 {b+76} T{w-20} {b+70}" stroke="{L}" stroke-width="1.5"/>'
    body+=umbrella(420,b+150,90,50)+umbrella(640,b+146,80,44)+lounger(470,b+150,0.7)
    body+=water(b+165,w,2,14)
    return _svg(w,h,body)

def townhouse_row(x,y,n=4,uw=150,h=210):
    # attached townhouses sharing walls: alternating flat/pitched roofs, doors, windows, small front gardens
    out=''
    for i in range(n):
        ux=x+i*uw; pitched=i%2==0
        top=y-h if pitched else y-h+30
        if pitched: out+=f'<path d="M{ux} {top+40} L{ux+uw/2} {top} L{ux+uw} {top+40}"/>'
        else: out+=f'<path d="M{ux-4} {top} L{ux+uw+4} {top}"/>'
        out+=f'<path d="M{ux} {top+(40 if pitched else 0)} L{ux} {y} M{ux+uw} {top+(40 if pitched else 0)} L{ux+uw} {y}"/>'
        out+=f'<rect x="{ux+uw*0.18}" y="{y-h*0.62}" width="{uw*0.26}" height="{h*0.18}" stroke="{L}" stroke-width="1.4"/><rect x="{ux+uw*0.56}" y="{y-h*0.62}" width="{uw*0.26}" height="{h*0.18}" stroke="{L}" stroke-width="1.4"/>'
        out+=f'<path d="M{ux+uw*0.38} {y} L{ux+uw*0.38} {y-h*0.32} L{ux+uw*0.62} {y-h*0.32} L{ux+uw*0.62} {y}"/>'
        out+=f'<path d="M{ux+8} {y+24} q10 -18 20 0 q10 -18 20 0" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<path d="M{x-30} {y} L{x+n*uw+30} {y}"/>'
    return out

# ---------- added 6 Dec 2026 ----------
def fort(x,y,s=1):
    # Al Ain mud-brick fort impression: round crenellated tower + walls + gate
    w=300*s; h=120*s; tr=56*s; th=190*s
    out=f'<path d="M{x} {y} L{x} {y-h} L{x+w} {y-h} L{x+w} {y}"/>'
    for i in range(int(w/(24*s))):  # crenellations on wall
        xx=x+i*24*s; out+=f'<path d="M{xx} {y-h} L{xx} {y-h-12*s} L{xx+12*s} {y-h-12*s} L{xx+12*s} {y-h}"/>'
    gx=x+w*0.62
    out+=f'<path d="M{gx} {y} L{gx} {y-60*s} Q{gx+26*s} {y-84*s} {gx+52*s} {y-60*s} L{gx+52*s} {y}"/>'
    cx=x+tr*0.2
    out+=f'<path d="M{cx-tr} {y} L{cx-tr+8*s} {y-th} L{cx+tr-8*s} {y-th} L{cx+tr} {y}"/>'
    for i in range(5):
        xx=cx-tr+8*s+i*22*s; out+=f'<path d="M{xx} {y-th} L{xx} {y-th-14*s} L{xx+11*s} {y-th-14*s} L{xx+11*s} {y-th}"/>'
    for k in (0.35,0.62): out+=f'<path d="M{cx-tr+6*s} {y-th*k} L{cx+tr-6*s} {y-th*k}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<rect x="{cx-7*s}" y="{y-th*0.85}" width="{14*s}" height="{22*s}"/>'
    for xx in (x+w*0.25,x+w*0.88): out+=f'<rect x="{xx}" y="{y-h*0.7}" width="{12*s}" height="{20*s}"/>'
    return out

def falaj(x0,x1,y):
    return f'<path d="M{x0} {y} L{x1} {y}"/><path d="M{x0} {y+14} L{x1} {y+14}"/>'+''.join(f'<path d="M{x} {y+7} q10 -5 20 0" stroke="{L}" stroke-width="1.3"/>' for x in range(int(x0)+20,int(x1)-20,60))

def alain_oasis_scene(w=1080,h=560):
    # Jebel Hafeet ridge behind, fort, date-palm oasis, falaj water channel
    b=h-120
    body=DEFS+sun(w*0.78,b-300,170)
    body+=f'<path d="M0 {b-110} L120 {b-170} L260 {b-200} L380 {b-290} L470 {b-330} L560 {b-300} L700 {b-250} L840 {b-200} L980 {b-150} L{w} {b-120}"/>'
    body+=f'<path d="M300 {b-240} L380 {b-270} M520 {b-300} L600 {b-280} M760 {b-215} L830 {b-205}" stroke="{L}" stroke-width="1.4"/>'
    body+=fort(400,b,1)
    for x,hh,s in ((90,170,1),(170,140,-1),(250,190,1),(330,120,-1),(780,180,1),(860,150,-1),(940,200,1),(1010,130,-1)):
        body+=palm(x,b,hh,s)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+falaj(120,w-120,b+34)
    return _svg(w,h,body)

def building_elev(x,y,w=420,floors=5,fh=110,tanks=True):
    # whole residential building elevation: ground floor shops/entrance, floors with windows, roof tanks
    top=y-floors*fh-70
    out=f'<rect x="{x}" y="{top}" width="{w}" height="{y-top}"/><path d="M{x-14} {top} L{x+w+14} {top}"/>'
    out+=f'<path d="M{x} {y-70} L{x+w} {y-70}"/>'
    out+=f'<path d="M{x+w/2-34} {y} L{x+w/2-34} {y-56} L{x+w/2+34} {y-56} L{x+w/2+34} {y}"/>'
    for i in range(floors):
        fy=y-70-(i+1)*fh
        if i<floors-1: out+=f'<path d="M{x} {fy} L{x+w} {fy}" stroke="{L}" stroke-width="1.4"/>'
        n=4
        for j in range(n):
            wx=x+30+j*(w-60)/n+8; ww=(w-60)/n-16
            out+=f'<rect x="{wx}" y="{fy+28}" width="{ww}" height="{fh-52}"/><path d="M{wx} {fy+fh-18} L{wx+ww} {fy+fh-18}" stroke="{L}" stroke-width="1.4"/>'
    if tanks:
        for tx in (x+40,x+110):
            out+=f'<rect x="{tx}" y="{top-46}" width="52" height="40" rx="8"/><path d="M{tx+8} {top} L{tx+8} {top-6} M{tx+44} {top} L{tx+44} {top-6}"/>'
        out+=f'<path d="M{x+w-90} {top} L{x+w-90} {top-50} L{x+w-40} {top-50} L{x+w-40} {top}"/>'
    return out

def dim_line(x0,y0,x1,y1,tick=12):
    # architect dimension line with end ticks (horizontal or vertical)
    if y0==y1: t=f'M{x0} {y0-tick} L{x0} {y0+tick} M{x1} {y1-tick} L{x1} {y1+tick}'
    else: t=f'M{x0-tick} {y0} L{x0+tick} {y0} M{x1-tick} {y1} L{x1+tick} {y1}'
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{L}" stroke-width="1.5"/><path d="{t}"/>'

def scroll(x,y,w=760,h=560,r=34):
    # paper scroll with rolled top and bottom ends
    out=f'<path d="M{x+r} {y+r} L{x+r} {y+h-r} M{x+w-r} {y+r} L{x+w-r} {y+h-r}"/>'
    for yy in (y,y+h-2*r):
        out+=f'<rect x="{x}" y="{yy}" width="{w}" height="{2*r}" rx="{r}" fill="#fff"/><ellipse cx="{x+r}" cy="{yy+r}" rx="{r*0.45}" ry="{r*0.8}"/><ellipse cx="{x+w-r}" cy="{yy+r}" rx="{r*0.45}" ry="{r*0.8}"/>'
    return out

# ---- added 7 Dec 2026 ----
def apt_plan(x,y,w,h,balc=True,dims=True):
    # one-bedroom apartment floor plan: bedroom, living, kitchen, bath, hatched balcony strip + dimension lines
    bh=h*0.18 if balc else 0
    ih=h-bh
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{ih}" stroke-width="3.2" fill="#fff"/>'
    bx=x+w*0.45
    o+=f'<path d="M{bx} {y} L{bx} {y+ih*0.42} M{bx} {y+ih*0.6} L{bx} {y+ih}"/>'
    o+=f'<path d="M{x} {y+ih*0.4} L{x+w*0.2} {y+ih*0.4} M{x+w*0.3} {y+ih*0.4} L{bx} {y+ih*0.4}"/>'
    o+=f'<path d="M{x+w*0.2} {y+ih*0.4} A{w*0.1} {w*0.1} 0 0 1 {x+w*0.3} {y+ih*0.4+w*0.1}" stroke="{L}" stroke-width="1.4"/>'
    o+=f'<path d="M{bx} {y+ih*0.42} A{ih*0.18} {ih*0.18} 0 0 0 {bx-ih*0.18} {y+ih*0.6}" stroke="{L}" stroke-width="1.4"/>'
    # bed
    o+=f'<rect x="{x+w*0.06}" y="{y+ih*0.52}" width="{w*0.3}" height="{ih*0.38}" rx="6" stroke="{L}" stroke-width="1.5"/><rect x="{x+w*0.08}" y="{y+ih*0.55}" width="{w*0.11}" height="{ih*0.07}" rx="4" stroke="{L}" stroke-width="1.4"/><rect x="{x+w*0.23}" y="{y+ih*0.55}" width="{w*0.11}" height="{ih*0.07}" rx="4" stroke="{L}" stroke-width="1.4"/>'
    # bath: tub + basin
    o+=f'<rect x="{x+w*0.04}" y="{y+ih*0.05}" width="{w*0.24}" height="{ih*0.12}" rx="14" stroke="{L}" stroke-width="1.4"/><circle cx="{x+w*0.36}" cy="{y+ih*0.25}" r="{w*0.03}" stroke="{L}" stroke-width="1.4"/>'
    # kitchen counter L
    o+=f'<path d="M{x+w*0.95} {y+ih*0.05} L{x+w*0.62} {y+ih*0.05} L{x+w*0.62} {y+ih*0.12} L{x+w*0.88} {y+ih*0.12} L{x+w*0.88} {y+ih*0.35} L{x+w*0.95} {y+ih*0.35}" stroke="{L}" stroke-width="1.5"/>'
    o+=''.join(f'<circle cx="{x+w*(0.68+i*0.07)}" cy="{y+ih*0.085}" r="{w*0.015}" stroke="{L}" stroke-width="1.2"/>' for i in range(2))
    # sofa + table
    o+=f'<path d="M{x+w*0.56} {y+ih*0.86} L{x+w*0.56} {y+ih*0.62} L{x+w*0.62} {y+ih*0.62} L{x+w*0.62} {y+ih*0.8} L{x+w*0.86} {y+ih*0.8} L{x+w*0.86} {y+ih*0.86} Z" stroke="{L}" stroke-width="1.5"/><rect x="{x+w*0.68}" y="{y+ih*0.6}" width="{w*0.12}" height="{ih*0.12}" rx="4" stroke="{L}" stroke-width="1.3"/>'
    if balc:
        by=y+ih
        o+=f'<rect x="{x+w*0.1}" y="{by}" width="{w*0.8}" height="{bh-6}" stroke-dasharray="10 7"/>'
        o+=f'<clipPath id="bc"><rect x="{x+w*0.1}" y="{by}" width="{w*0.8}" height="{bh-6}"/></clipPath><g clip-path="url(#bc)" stroke="{L}" stroke-width="1.2">'+''.join(f'<path d="M{x+w*0.1+i*26} {by+bh} L{x+w*0.1+i*26+bh} {by}"/>' for i in range(-6,int(w*0.8/26)+2))+'</g>'
        o+=f'<path d="M{x+w*0.52} {by} L{x+w*0.82} {by}" stroke="#fff" stroke-width="5"/><path d="M{x+w*0.52} {by-4} L{x+w*0.82} {by-4} M{x+w*0.52} {by+4} L{x+w*0.82} {by+4}" stroke-width="1.4"/>'
    if dims:
        o+=f'<path d="M{x} {y-34} L{x+w} {y-34} M{x} {y-46} L{x} {y-22} M{x+w} {y-46} L{x+w} {y-22}" stroke-width="1.4"/>'
        o+=f'<path d="M{x-34} {y} L{x-34} {y+ih} M{x-46} {y} L{x-22} {y} M{x-46} {y+ih} L{x-22} {y+ih}" stroke-width="1.4"/>'
        o+=f'<path d="M{x} {y-34} l14 -6 M{x} {y-34} l14 6 M{x+w} {y-34} l-14 -6 M{x+w} {y-34} l-14 6 M{x-34} {y} l-6 14 M{x-34} {y} l6 14 M{x-34} {y+ih} l-6 -14 M{x-34} {y+ih} l6 -14" stroke-width="1.4"/>'
    return o

def mangrove_scene(w=1080,h=520):
    # Saadiyat / Jubail mangroves: wooden boardwalk over water, mangrove shrubs with arching roots, heron, low sun
    b=h-170
    o=DEFS+sun(w*0.3,b-110,220)+f'<circle cx="{w*0.3}" cy="{b-110}" r="54" stroke="{L}" stroke-width="1.5"/>'
    for i,(cx,s) in enumerate([(120,1),(300,.8),(760,1.1),(950,.9),(560,.7)]):
        r=70*s
        o+=f'<path d="M{cx-r} {b-30*s} Q{cx-r*.9} {b-r*1.5} {cx-r*.2} {b-r*1.4} Q{cx+r*.2} {b-r*1.9} {cx+r*.7} {b-r*1.3} Q{cx+r*1.2} {b-r*1.1} {cx+r} {b-30*s} Z" fill="#fff"/>'
        o+=''.join(f'<path d="M{cx+k*r*0.35} {b-30*s} Q{cx+k*r*0.5} {b-6} {cx+k*r*0.75} {b+18}" stroke="{L}" stroke-width="1.5"/>' for k in (-2,-1,0,1,2))
    # boardwalk with railing, perspective toward right
    o+=f'<path d="M0 {b+70} L{w} {b+30} M0 {b+100} L{w} {b+52}" stroke-width="2.4"/>'
    for i in range(0,w+1,60):
        y1=b+70-40*i/w; y2=b+100-48*i/w
        o+=f'<path d="M{i} {y1} L{i} {y1-46} M{i} {y2} L{i} {y2+40}" stroke-width="1.6"/>'
    o+=f'<path d="M0 {b+24} L{w} {b-16}" stroke-width="1.8"/>'
    # heron
    hx,hy=w*0.66,b-6
    o+=f'<path d="M{hx} {hy} L{hx+6} {hy-60} Q{hx+30} {hy-80} {hx+20} {hy-104} Q{hx+12} {hy-120} {hx+30} {hy-124} L{hx+58} {hy-118} M{hx+6} {hy-60} Q{hx-30} {hy-50} {hx-46} {hy-70} M{hx+4} {hy} L{hx+14} {hy+26} M{hx+10} {hy-30} L{hx+22} {hy+26}"/>'
    o+=water(b+150,w)
    return _svg(w,h,o)

# ---- added 8 Dec 2026 ----
def ghost_tower(x,y,w,h,top=0):
    # future tower: dashed outline + faint floor lines (planned / not yet built)
    d='M{0} {1} L{0} {2} L{3} {2} L{3} {1}'.format(x,y,y-h,x+w)
    if top==1: d='M{0} {1} L{0} {2} L{4} {5} L{3} {2} L{3} {1}'.format(x,y,y-h,x+w,x+w/2,y-h-40)
    if top==2: d='M{0} {1} L{0} {2} Q{4} {5} {3} {2} L{3} {1}'.format(x,y,y-h,x+w,x+w/2,y-h-50)
    out=f'<path d="{d}" stroke-dasharray="9 7" stroke-width="2"/>'
    for k in range(1,int(h/34)):
        out+=f'<path d="M{x+8} {y-k*34} L{x+w-8} {y-k*34}" stroke="{L}" stroke-width="1" stroke-dasharray="3 6"/>'
    return out

def expansion_scene(w=1080,h=560):
    # Al Maryah expansion: existing towers (solid) on the left, planned towers (dashed) + cranes on the right, waterfront homes, promenade
    b=h-130
    body=DEFS+sun(w*0.72,b-300,220)
    body+=sowwah(90,b,58,280)+sowwah(160,b,58,320)+sowwah(230,b,58,300)+tower(305,b,70,230)
    body+=f'<path d="M400 {b} L400 {b-330}" stroke="{L}" stroke-width="1.4" stroke-dasharray="2 8"/>'
    body+=ghost_tower(440,b,70,300,2)+ghost_tower(530,b,62,360,1)+ghost_tower(612,b,74,260)+ghost_tower(706,b,60,320,2)
    body+=crane(800,b,330,200)
    for i in range(5):
        xx=850+i*42; body+=f'<path d="M{xx} {b} L{xx} {b-60} L{xx+18} {b-78} L{xx+36} {b-60} L{xx+36} {b}" stroke-dasharray="6 6"/>'
    body+=palm(395,b,90,1)+palm(1040,b,96,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/><path d="M20 {b+14} L{w-20} {b+14}" stroke="{L}" stroke-width="1.2"/>'
    body+=water(b+42,w,3)+dhow(520,b+86,0.8)
    return _svg(w,h,body)

def slab_stack(w=600,h=560,n=5):
    # isometric stack of floor slabs (for gross floor area)
    body=DEFS+sun(w/2,h/2,240)
    cx=w/2; sw=230; sd=110; t=16; gap=74; base=h-90
    for i in range(n):
        y=base-i*gap
        top=f'M{cx} {y-sd} L{cx+sw} {y} L{cx} {y+sd} L{cx-sw} {y} Z'
        fill='#F3E7CC' if i==n-1 else '#fff'
        body+=f'<path d="M{cx-sw} {y} L{cx-sw} {y+t} L{cx} {y+sd+t} L{cx+sw} {y+t} L{cx+sw} {y}" fill="#fff"/>'
        body+=f'<path d="{top}" fill="{fill}"/>'
        if i<n-1:
            for px in (-0.55,0.55):
                body+=f'<path d="M{cx+px*sw} {y-gap+t+2} L{cx+px*sw} {y-4}" stroke="{L}" stroke-width="1.4"/>'
    return _svg(w,h,body)

def fill_tower(x,y,w,h,pct):
    # office tower outline with a fill level (occupancy)
    fh=h*pct
    out=f'<rect x="{x}" y="{y+h-fh}" width="{w}" height="{fh}" fill="#F3E7CC" stroke="none"/>'
    out+=f'<path d="M{x} {y+h} L{x} {y+30} L{x+w*0.5} {y} L{x+w} {y+30} L{x+w} {y+h}" stroke-width="2.6"/>'
    for k in range(1,int(h/46)):
        out+=f'<path d="M{x+10} {y+h-k*46} L{x+w-10} {y+h-k*46}" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<path d="M{x-30} {y+h-fh} L{x+w+30} {y+h-fh}" stroke-width="1.6" stroke-dasharray="6 5"/>'
    return out

# ---- added 9 Dec 2026 ----
def hsr_train(x,y,w=620,h=90):
    # high-speed train side view: long aerodynamic nose on the right, windows, bogies, rail
    n=w*0.22
    out=f'<path d="M{x} {y} L{x} {y-h+18} Q{x} {y-h} {x+18} {y-h} L{x+w-n} {y-h} Q{x+w-n*0.25} {y-h} {x+w} {y-12} Q{x+w+4} {y} {x+w-14} {y} Z" fill="#fff" stroke-width="2.4"/>'
    out+=f'<path d="M{x+w-n} {y-h+8} Q{x+w-n*0.45} {y-h+10} {x+w-n*0.18} {y-h*0.55} L{x+w-n} {y-h*0.55} Z" fill="#F3E7CC"/>'
    k=x+30
    while k<x+w-n-50:
        out+=f'<rect x="{k}" y="{y-h+20}" width="34" height="24" rx="5"/>'; k+=48
    out+=f'<path d="M{x+6} {y-22} L{x+w-30} {y-22}" stroke="{L}" stroke-width="1.6"/>'
    for c in range(1,int((w-n)/160)+1):
        out+=f'<path d="M{x+c*160} {y-h} L{x+c*160} {y-4}" stroke="{L}" stroke-width="1.2"/>'
    for bx in (x+50,x+w*0.48,x+w-n-40):
        out+=f'<circle cx="{bx-16}" cy="{y+8}" r="9"/><circle cx="{bx+16}" cy="{y+8}" r="9"/>'
    out+=f'<path d="M{x-60} {y+18} L{x+w+80} {y+18}" stroke-width="2.4"/><path d="M{x-60} {y+26} L{x+w+80} {y+26}" stroke="{L}" stroke-width="1.2"/>'
    for t in range(int(x-50),int(x+w+80),36):
        out+=f'<path d="M{t} {y+26} L{t+12} {y+36}" stroke="{L}" stroke-width="1.2"/>'
    for j,(sx,ln) in enumerate(((x-40,60),(x-80,90),(x-50,50))):
        out+=f'<path d="M{sx-ln} {y-h*0.25-j*22} L{sx} {y-h*0.25-j*22}" stroke="{L}" stroke-width="1.6"/>'
    return out

def boat(x,y,s=1):
    # small yacht moored, bow to the right
    return (f'<path d="M{x} {y} L{x+70*s} {y} L{x+86*s} {y-14*s} L{x-6*s} {y-14*s} Z" fill="#fff"/>'
            f'<path d="M{x+14*s} {y-14*s} L{x+20*s} {y-30*s} L{x+56*s} {y-30*s} L{x+64*s} {y-14*s}"/>'
            f'<path d="M{x+36*s} {y-30*s} L{x+36*s} {y-74*s}" stroke-width="1.4"/>')

def marina(x,y,w=500,n=5):
    # pontoon with finger berths and moored yachts
    out=f'<path d="M{x} {y} L{x+w} {y}" stroke-width="2.6"/>'
    gap=w/n
    for i in range(n+1):
        px=x+i*gap; out+=f'<path d="M{px} {y} L{px} {y+70}" stroke-width="1.8"/>'
    for i in range(n):
        if i%3!=2: out+=boat(x+i*gap+10,y+56,gap/110)
    return out

def green_spine(x0,x1,y,legs=5,lh=106):
    # elevated landscaped deck on columns with small trees on top
    out=f'<path d="M{x0} {y} L{x1} {y}" stroke-width="2.6"/><path d="M{x0} {y+14} L{x1} {y+14}"/>'
    sp=(x1-x0)/(legs-1)
    for i in range(legs):
        cx=x0+i*sp; out+=f'<path d="M{cx} {y+14} L{cx} {y+14+lh}" stroke-width="1.8"/><path d="M{cx-12} {y+14+lh} L{cx+12} {y+14+lh}"/>'
    t=x0+30
    while t<x1-20:
        out+=f'<path d="M{t} {y} L{t} {y-26}" stroke-width="1.4"/><circle cx="{t}" cy="{y-40}" r="18" fill="#fff"/>'; t+=64
    return out

def almarkaz_scene(w=1080,h=600):
    # impression of a new city-centre business district: twin office towers, mid-rise homes, elevated green spine, marina, rail
    b=h-150
    body=DEFS+sun(w*0.3,b-300,210)
    body+=tower(470,b,96,390,0)+tower(580,b,96,350,1)
    body+=f'<path d="M566 {b-250} L580 {b-250}" stroke-width="2"/><path d="M566 {b-180} L580 {b-180}" stroke-width="2"/>'
    body+=midrise(110,b,150,170,4)+midrise(280,b,130,220,3)+midrise(720,b,140,200,4)+midrise(880,b,120,150,3)
    body+=green_spine(90,1000,b-60,6,46)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'
    body+=marina(140,b+20,520,5)
    body+=water(b+104,w,3)
    return _svg(w,h,body)

def station_sign(x,y,w=760,h=230):
    # hanging platform sign on two rods
    out=f'<path d="M{x+w*0.2} {y-120} L{x+w*0.2} {y}" stroke-width="2"/><path d="M{x+w*0.8} {y-120} L{x+w*0.8} {y}" stroke-width="2"/>'
    out+=f'<path d="M{x+w*0.1} {y-120} L{x+w*0.9} {y-120}" stroke-width="3"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" stroke-width="3"/><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="10" stroke="{L}" stroke-width="1.4"/>'
    return out

def folded_map(x,y,w=840,h=1060,panels=3):
    # tri-fold paper map: alternating panel shading, faint roads in the background
    pw=w/panels; out=''
    for i in range(panels):
        px=x+i*pw; sk=14 if i%2 else 0
        out+=f'<path d="M{px} {y+sk} L{px+pw} {y+(14-sk)} L{px+pw} {y+h+(14-sk)} L{px} {y+h+sk} Z" fill="{"#FCFAF5" if i%2 else "#fff"}" stroke-width="2"/>'
    out+=f'<path d="M{x+40} {y+h-120} C{x+260} {y+h-300} {x+520} {y+h-60} {x+w-40} {y+h-260}" stroke="{L}" stroke-width="1.4" stroke-dasharray="4 8"/>'
    return out

# ---- added 10 Dec 2026 ----
def office6(x,y,w=300,floors=6,fh=46):
    # six-storey Grade A office block: glass curtain wall grid, entrance canopy, roof plant
    h=floors*fh
    out=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#fff"/>'
    out+=f'<path d="M{x-12} {y-h} L{x+w+12} {y-h}"/>'
    out+=f'<rect x="{x+w*0.3}" y="{y-h-26}" width="{w*0.4}" height="26" stroke="{L}" stroke-width="1.4"/>'
    for k in range(1,floors): out+=f'<path d="M{x} {y-k*fh} L{x+w} {y-k*fh}" stroke="{L}" stroke-width="1.2"/>'
    n=int(w/34)
    for i in range(1,n): out+=f'<path d="M{x+i*w/n} {y-h+4} L{x+i*w/n} {y-fh}" stroke="{L}" stroke-width="0.9"/>'
    out+=f'<path d="M{x+w*0.35} {y} L{x+w*0.35} {y-fh+8} L{x+w*0.65} {y-fh+8} L{x+w*0.65} {y} M{x+w*0.25} {y-fh+8} L{x+w*0.75} {y-fh+8}"/>'
    return out

def accom_block(x,y,w=150,floors=3,fh=40):
    h=floors*fh
    out=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#fff"/>'
    out+=f'<path d="M{x-8} {y-h} L{x+w+8} {y-h}"/>'
    for k in range(floors):
        for i in range(4):
            out+=f'<rect x="{x+12+i*(w-24)/4+4}" y="{y-h+10+k*fh}" width="{(w-24)/4-8}" height="{fh-20}" stroke="{L}" stroke-width="1.1"/>'
    return out

def village_scene(w=520,h=360):
    # corporate accommodation village: low-rise blocks around a courtyard with palms + shade sail
    b=h-40
    body=accom_block(30,b-40,150,3)+accom_block(340,b-40,150,3)+accom_block(150,b,210,2)
    body+=palm(230,b-90,70,0.7)+palm(300,b-96,80,0.7)
    body+=f'<path d="M190 {b-150} L330 {b-170} L300 {b-130} Z" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<path d="M10 {b} L{w-10} {b}"/>'
    return _svg(w,h,body)

def office_scene(w=520,h=360):
    b=h-40
    body=DEFS+sun(w*0.75,b-250,90)+office6(110,b,300,6,44)+tree(70,b,90,32)+tree(460,b,80,28)
    body+=f'<path d="M10 {b} L{w-10} {b}"/>'
    return _svg(w,h,body)

def fund_scene(w=1080,h=520):
    # portfolio: a central fund ring linked by dotted lines to an office block and an accommodation village (+ future asset ghosts)
    b=h-70
    body=DEFS+sun(w/2,150,170)
    body+=office6(70,b,260,6,40)
    body+=accom_block(760,b,130,3,40)+accom_block(890,b,130,2,40)+palm(735,b,90,0.8)
    cx,cy=w/2,b-170
    body+=f'<circle cx="{cx}" cy="{cy}" r="96" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="80" stroke="{L}" stroke-width="1.4"/>'
    body+=f'<path d="M340 {b-200} Q{cx-150} {cy-40} {cx-96} {cy}" stroke-dasharray="3 9"/><path d="M{cx+96} {cy} Q{cx+170} {cy-30} 760 {b-140}" stroke-dasharray="3 9"/>'
    for gx in (cx-250,cx+190): body+=ghost_tower(gx,b,60,150)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'
    return _svg(w,h,body)

def anchor(cx,cy,s=1):
    out=f'<circle cx="{cx}" cy="{cy-150*s}" r="{26*s}" fill="#fff"/>'
    out+=f'<path d="M{cx} {cy-124*s} L{cx} {cy+150*s}"/><path d="M{cx-80*s} {cy-80*s} L{cx+80*s} {cy-80*s}"/>'
    out+=f'<path d="M{cx-150*s} {cy+30*s} Q{cx-140*s} {cy+150*s} {cx} {cy+150*s} Q{cx+140*s} {cy+150*s} {cx+150*s} {cy+30*s}"/>'
    out+=f'<path d="M{cx-150*s} {cy+30*s} L{cx-176*s} {cy+60*s} M{cx-150*s} {cy+30*s} L{cx-118*s} {cy+50*s} M{cx+150*s} {cy+30*s} L{cx+176*s} {cy+60*s} M{cx+150*s} {cy+30*s} L{cx+118*s} {cy+50*s}"/>'
    out+=f'<path d="M{cx} {cy-176*s} Q{cx+120*s} {cy-260*s} {cx+60*s} {cy-330*s}" stroke="{L}" stroke-width="1.6" stroke-dasharray="10 6"/>'
    return out

def bookmark(x,y,w=760,h=1180,notch=120):
    # ribbon bookmark with a V notch at the bottom
    return f'<path d="M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x+w/2} {y+h-notch} L{x} {y+h} Z" fill="#fff"/><path d="M{x+18} {y+18} L{x+w-18} {y+18} L{x+w-18} {y+h-34} L{x+w/2} {y+h-notch-26} L{x+18} {y+h-34} Z" stroke="{L}" stroke-width="1.4"/>'

def coin_face(cx,cy,r=120,label=''):
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r-14}" stroke="{L}" stroke-width="1.4"/>'
    for k in range(36):
        import math
        a=k*math.pi/18; out+=f'<path d="M{cx+(r-4)*math.cos(a):.1f} {cy+(r-4)*math.sin(a):.1f} L{cx+(r-10)*math.cos(a):.1f} {cy+(r-10)*math.sin(a):.1f}" stroke="{L}" stroke-width="1"/>'
    return out

# ---- added 11 Dec 2026 ----
def picture_frame(x,y,w,h,nail=True,inner=22,drop=150):
    # gallery picture frame hanging from a nail on a wire; put the drawing inside via HTML/clip
    out=''
    if nail:
        nx=x+w/2; ny=y-drop
        out+=f'<circle cx="{nx}" cy="{ny}" r="7" fill="{G}"/><path d="M{x+w*0.18} {y+8} L{nx} {ny} L{x+w*0.82} {y+8}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="3"/>'
    out+=f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<rect x="{x+inner}" y="{y+inner}" width="{w-2*inner}" height="{h-2*inner}" stroke-width="1.6"/>'
    for cx,cy in ((x,y),(x+w,y),(x,y+h),(x+w,y+h)):
        out+=f'<path d="M{cx} {cy} L{x+inner if cx==x else x+w-inner} {y+inner if cy==y else y+h-inner}" stroke="{L}" stroke-width="1.2"/>'
    return out

def spotlight(cx,top,w,h):
    # gallery ceiling spotlight with a soft light cone
    out=f'<path d="M{cx-w/2} {top+h} L{cx-18} {top+40} L{cx+18} {top+40} L{cx+w/2} {top+h} Z" fill="#F7EFDC" stroke="none" opacity="0.7"/>'
    out+=f'<path d="M{cx} {top} L{cx} {top+18}"/><rect x="{cx-22}" y="{top+18}" width="44" height="26" rx="6" fill="#fff"/>'
    return out

def cone_bars(w=900,h=640,vals=(1,1,1)):
    # three Gehry cones whose heights follow vals (relative); labels as HTML above the rims
    m=max(vals); n=len(vals); gap=w/n; b=h-40; out=''
    for i,v in enumerate(vals):
        cx=gap*(i+0.5); top=b-(h-150)*v/m
        out+=_cone(cx,b,gap*0.24,cx+(i-1)*14,top,gap*0.52)
    out+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+22,w,2)
    return _svg(w,h,out)

def easel(x,y,h=900,cw=520,ch=420):
    # artist easel with a blank canvas (text overlaid in HTML); x=centre, y=floor
    out=f'<path d="M{x-200} {y} L{x-30} {y-h} M{x+200} {y} L{x+30} {y-h} M{x} {y-h+40} L{x} {y-60}" stroke-width="3"/>'
    ty=y-h+90
    out+=f'<rect x="{x-cw/2}" y="{ty}" width="{cw}" height="{ch}" fill="#fff" stroke-width="2.5"/>'
    out+=f'<rect x="{x-cw/2-20}" y="{ty+ch}" width="{cw+40}" height="16" fill="#fff"/>'
    out+=f'<path d="M{x-150} {y-260} L{x+150} {y-260}" stroke="{L}"/>'
    return out

def mashrabiya(x,y,w,h,cell=90):
    # arched lattice window with 8-point star tiles; arch top = semicircle of width w
    import math
    r=w/2; out=f'<defs><clipPath id="mclip"><path d="M{x} {y+h} L{x} {y+r} A{r} {r} 0 0 1 {x+w} {y+r} L{x+w} {y+h} Z"/></clipPath></defs>'
    t=''
    cols=int(w/cell)+2; rows=int(h/cell)+2
    for i in range(cols):
        for j in range(rows):
            t+=star8(x+i*cell+cell/2-cell*((w/cell)%1)/2, y+j*cell+cell/2, cell*0.36)
            t+=f'<path d="M{x+i*cell-cell*((w/cell)%1)/2} {y+j*cell} l{cell} {cell} M{x+(i+1)*cell-cell*((w/cell)%1)/2} {y+j*cell} l{-cell} {cell}" stroke="{L}" stroke-width="0.9"/>'
    out+=f'<g clip-path="url(#mclip)" opacity="0.9">{t}</g>'
    out+=f'<path d="M{x} {y+h} L{x} {y+r} A{r} {r} 0 0 1 {x+w} {y+r} L{x+w} {y+h} Z" stroke-width="3"/>'
    out+=f'<path d="M{x-24} {y+h+2} L{x-24} {y+r} A{r+24} {r+24} 0 0 1 {x+w+24} {y+r} L{x+w+24} {y+h+2}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<path d="M{x-50} {y+h+2} L{x+w+50} {y+h+2}" stroke-width="3"/>'
    return out

def museum_row(w=1000,h=300):
    # five small cultural-district landmarks in a row (impressions): Louvre dome, Zayed museum wings, natural-history block, teamLab box, Guggenheim cones
    b=h-30; out=f'<path d="M10 {b} L{w-10} {b}"/>'
    s=w/5
    out+=louvre(s*0.08,b,s*0.84)
    # Zayed National Museum impression: five tall feather-like wings
    zx=s*1.5
    for k in range(5):
        out+=f'<path d="M{zx-60+k*30} {b} Q{zx-70+k*30} {b-120-k*14} {zx-30+k*30} {b-170-k*14}" />'
    out+=f'<rect x="{zx-80}" y="{b-40}" width="160" height="40" fill="#fff"/>'
    # Natural History Museum impression: stacked rock-like strata
    nx=s*2.5
    out+=f'<path d="M{nx-80} {b} L{nx-70} {b-60} L{nx-30} {b-100} L{nx+40} {b-90} L{nx+80} {b-50} L{nx+84} {b} Z" fill="#fff"/><path d="M{nx-74} {b-40} L{nx+82} {b-30} M{nx-50} {b-80} L{nx+60} {b-70}" stroke="{L}" stroke-width="1.3"/>'
    # teamLab impression: clean box with light dots
    tx=s*3.5
    out+=f'<rect x="{tx-75}" y="{b-110}" width="150" height="110" fill="#fff"/>'
    for i in range(5):
        for j in range(3): out+=f'<circle cx="{tx-56+i*28}" cy="{b-86+j*30}" r="3" fill="{L}" stroke="none"/>'
    # Guggenheim impression
    gx=s*4.5
    out+=f'<rect x="{gx-80}" y="{b-60}" width="90" height="60" fill="#fff"/><rect x="{gx}" y="{b-80}" width="80" height="80" fill="#fff"/>'
    out+=_cone(gx-30,b-60,26,gx-44,b-170,60)+_cone(gx+40,b-80,22,gx+52,b-200,54)
    return _svg(w,h,out)

# ---------- added 12 Dec 2026 ----------
def jar(x,y,w=420,h=560,layers=(),neck=70):
    # glass jar seen from the front; layers = list of fractions of the body height from the bottom (stacked, bottom first)
    # filled bands alternate gold tints. x,y = bottom-left of the body
    bh=h-neck; r=34
    out=''
    acc=0; fills=['#E9DCBF','#F4ECDB','#FBF7EE','#FFFFFF']
    for i,f in enumerate(layers):
        y0=y-acc*bh; y1=y-(acc+f)*bh
        out+=f'<rect x="{x+6}" y="{y1}" width="{w-12}" height="{y0-y1}" fill="{fills[i%4]}" stroke="none"/>'
        out+=f'<path d="M{x+6} {y1} q{(w-12)/4} -8 {(w-12)/2} 0 t{(w-12)/2} 0" stroke="{G}" stroke-width="1.6"/>'
        acc+=f
    out+=f'<path d="M{x+w*0.16} {y-bh} L{x+w*0.16} {y-h+14} M{x+w*0.84} {y-bh} L{x+w*0.84} {y-h+14}"/>'
    out+=f'<path d="M{x} {y-bh+r} Q{x} {y-bh} {x+w*0.16} {y-bh} M{x+w} {y-bh+r} Q{x+w} {y-bh} {x+w*0.84} {y-bh}"/>'
    out+=f'<path d="M{x} {y-bh+r} L{x} {y-r} Q{x} {y} {x+r} {y} L{x+w-r} {y} Q{x+w} {y} {x+w} {y-r} L{x+w} {y-bh+r}" stroke-width="3"/>'
    out+=f'<rect x="{x+w*0.12}" y="{y-h-14}" width="{w*0.76}" height="30" rx="6" fill="#fff" stroke-width="2.5"/>'
    for k in range(1,6): out+=f'<path d="M{x+w*0.12+k*w*0.76/6} {y-h-10} L{x+w*0.12+k*w*0.76/6} {y-h+12}" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<path d="M{x+26} {y-bh+60} L{x+26} {y-60}" stroke="#fff" stroke-width="8" opacity="0.8"/>'
    return out

def zayed_bridge(x0,x1,y,arch=150,n=3):
    # Sheikh Zayed Bridge impression: deck + wave-like arches crossing over it
    w=x1-x0; out=f'<path d="M{x0} {y} L{x1} {y}" stroke-width="3"/><path d="M{x0} {y+12} L{x1} {y+12}" stroke="{L}" stroke-width="1.4"/>'
    seg=w/n
    for i in range(n):
        a=x0+i*seg; b=a+seg; m=(a+b)/2; hh=arch*(1 if i==n//2 else 0.72)
        out+=f'<path d="M{a} {y+30} C{a+seg*0.2} {y-hh*1.3} {b-seg*0.2} {y-hh*1.3} {b} {y+30}" stroke-width="2.6"/>'
        out+=f'<path d="M{a+16} {y+30} C{a+seg*0.25} {y-hh*1.05} {b-seg*0.25} {y-hh*1.05} {b-16} {y+30}" stroke="{L}" stroke-width="1.6"/>'
        for k in range(1,6):
            px=a+k*seg/6; t=k/6; py=y+30-(1-(2*t-1)**2)*hh*0.98
            out+=f'<path d="M{px} {py} L{px} {y}" stroke="{L}" stroke-width="1"/>'
    for k in range(n+1):
        px=x0+k*seg; out+=f'<path d="M{px-10} {y+12} L{px-6} {y+80} L{px+6} {y+80} L{px+10} {y+12}"/>'
    return out

def bridge_scene(w=1080,h=520):
    y=h*0.62
    out=sun(w*0.78,y-230,46)
    out+=tower(w*0.06,y-4,40,150)+tower(w*0.11,y-4,34,110,1)+tower(w*0.86,y-4,40,170)+tower(w*0.92,y-4,32,120,1)
    out+=zayed_bridge(w*0.14,w*0.86,y,150,3)
    out+=water(y+90,w,4)
    out+=dhow(w*0.2,y+150,0.7) if 'dhow' in globals() else ''
    return _svg(w,h,out)

def polaroid(x,y,w=760,h=860,rot=-3,cap=170):
    # instant photo: white card with a square-ish window, wide bottom margin for the caption (text as HTML)
    m=36
    out=f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" fill="#F3ECDD" stroke="none"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="2.5"/><rect x="{x+m}" y="{y+m}" width="{w-2*m}" height="{h-m-cap}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<rect x="{x+w/2-70}" y="{y-26}" width="140" height="46" fill="#F1E6CC" stroke="none" opacity="0.9" transform="rotate(4 {x+w/2} {y})"/></g>'
    return out

def plot_pegs(x,y,w=760,h=420,ghost=True):
    # land plot in perspective with corner survey pegs + rope, and a dashed "ghost" building = right to build (musataha)
    sk=120
    p=[(x+sk,y),(x+w,y),(x+w-sk,y+h),(x,y+h)]
    d='M'+' L'.join(f'{a} {b}' for a,b in p)+' Z'
    out=f'<path d="{d}" fill="#FBF7EE" stroke="{L}" stroke-width="1.6"/>'
    for a,b in p:
        out+=f'<path d="M{a} {b} L{a} {b-56}" stroke-width="4"/><path d="M{a-8} {b-56} L{a+8} {b-56}" stroke-width="2"/><path d="M{a} {b-44} l16 6 l-16 6" fill="{G}" stroke="none"/>'
    q=p+[p[0]]
    for (a,b),(c,e) in zip(q,q[1:]): out+=f'<path d="M{a} {b-34} L{c} {e-34}" stroke="{G}" stroke-width="1.4" stroke-dasharray="2 8"/>'
    if ghost:
        bx=x+w*0.33; bw=w*0.34; by=y+h*0.72
        out+=f'<path d="M{bx} {by} L{bx} {by-300} L{bx+bw} {by-300} L{bx+bw} {by}" stroke-dasharray="10 9" stroke-width="2"/>'
        out+=f'<path d="M{bx+bw} {by-300} L{bx+bw+70} {by-340} L{bx+bw+70} {by-40} L{bx+bw} {by}" stroke-dasharray="10 9" stroke="{L}" stroke-width="1.6"/><path d="M{bx} {by-300} L{bx+70} {by-340} L{bx+bw+70} {by-340}" stroke-dasharray="10 9" stroke="{L}" stroke-width="1.6"/>'
        for k in range(1,6): out+=f'<path d="M{bx+10} {by-k*50} L{bx+bw-10} {by-k*50}" stroke="{L}" stroke-width="1" stroke-dasharray="4 8"/>'
    return out

def sticky(x,y,w=360,h=330,rot=0,fill='#FBF5E6'):
    # sticky note with a curled bottom-right corner and a strip of tape
    out=f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><path d="M{x} {y} L{x+w} {y} L{x+w} {y+h-46} Q{x+w-14} {y+h-10} {x+w-56} {y+h} L{x} {y+h} Z" fill="{fill}" stroke-width="2"/>'
    out+=f'<path d="M{x+w} {y+h-46} Q{x+w-40} {y+h-40} {x+w-56} {y+h}" fill="#EADFC4" stroke-width="1.6"/>'
    out+=f'<rect x="{x+w/2-50}" y="{y-16}" width="100" height="32" fill="#EFE3C6" stroke="none" opacity="0.85"/></g>'
    return out

def area_towers(w=900,h=560,vals=(1,1,1,1,1),tw=96):
    # one landmark-ish tower per area, heights proportional to vals; labels as HTML (number above each top)
    m=max(vals); n=len(vals); gap=w/n; b=h-30; out=''
    for i,v in enumerate(vals):
        cx=gap*(i+0.5); th=(h-120)*v/m; x=cx-tw/2; top=b-th
        st=i%3
        if st==0:
            out+=f'<path d="M{x} {b} L{x} {top+30} Q{x} {top} {cx} {top} Q{x+tw} {top} {x+tw} {top+30} L{x+tw} {b}" fill="#fff"/>'
        elif st==1:
            out+=f'<path d="M{x} {b} L{x+10} {top} L{x+tw-10} {top+22} L{x+tw} {b}" fill="#fff"/>'
        else:
            out+=f'<rect x="{x}" y="{top}" width="{tw}" height="{th}" fill="#fff"/><path d="M{cx} {top} L{cx} {top-26}"/>'
        k=1
        while top+k*26<b-8:
            out+=f'<path d="M{x+12} {top+k*26+14} L{x+tw-12} {top+k*26+14}" stroke="{L}" stroke-width="1"/>'; k+=1
    out+=f'<path d="M0 {b} L{w} {b}" stroke-width="2.5"/>'
    return out

# ---- added 13 Dec 2026 ----
def shutters(x,y,w,h,louvres=14):
    # window with two open louvered shutters on the sides + sill (good-morning frame); inner opening x..x+w
    sw=w*0.28; out=''
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+24}" stroke="{L}" stroke-width="1.4"/>'
    for sx,d in ((x-12-sw-14,1),(x+w+12+14,-1)):
        out+=f'<rect x="{sx}" y="{y-6}" width="{sw}" height="{h+12}" fill="#fff"/><rect x="{sx+14}" y="{y+8}" width="{sw-28}" height="{h-16}" stroke="{L}" stroke-width="1.3"/>'
        for i in range(louvres):
            yy=y+20+i*(h-40)/louvres
            out+=f'<path d="M{sx+16} {yy} L{sx+sw-16} {yy+10}" stroke="{L}" stroke-width="1.3"/>'
        hx=sx+sw if d==1 else sx
        out+=f'<circle cx="{hx}" cy="{y+60}" r="5" fill="{G}"/><circle cx="{hx}" cy="{y+h-60}" r="5" fill="{G}"/>'
    out+=f'<path d="M{x-40} {y+h+12} L{x+w+40} {y+h+12} L{x+w+28} {y+h+34} L{x-28} {y+h+34} Z" fill="#fff"/>'
    for i in range(5):
        px=x+w*0.15+i*w*0.17
        out+=f'<path d="M{px} {y+h+12} q-8 -26 -2 -44 M{px} {y+h+12} q10 -22 18 -30 M{px} {y+h+12} q-18 -14 -26 -16" stroke="{L}" stroke-width="1.4"/>'
    return out

def sun_path(cx,cy,r,dots=5,build=True):
    # half-circle sun path over a ground line, sun dots along it (first/last small), compass E (left) / W (right)
    import math
    out=f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}" stroke-dasharray="2 12" stroke-width="3"/>'
    out+=f'<path d="M{cx-r-80} {cy} L{cx+r+80} {cy}"/>'
    for i in range(dots):
        a=math.pi*(1-(i+0.5)/dots); x=cx+r*math.cos(a); y=cy-r*math.sin(a)
        rr=16+ (14 if i==dots//2 else 6)
        out+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="#fff"/>'
        for k in range(8):
            b=k*math.pi/4
            out+=f'<path d="M{x+(rr+6)*math.cos(b):.1f} {y+(rr+6)*math.sin(b):.1f} L{x+(rr+14)*math.cos(b):.1f} {y+(rr+14)*math.sin(b):.1f}" stroke="{L}" stroke-width="1.5"/>'
    if build:
        bw=r*0.42; bh=r*0.62; bx=cx-bw/2
        out+=balcony_tower(bx,cy,bw,6,bh/6)
    return out

def balcony_tower(x,y,w,floors=6,fh=60):
    # mid-rise with projecting balconies + railings alternating left/right, shade fins
    out=f'<rect x="{x}" y="{y-floors*fh}" width="{w}" height="{floors*fh}" fill="#fff"/>'
    out+=f'<path d="M{x-10} {y-floors*fh} L{x+w+10} {y-floors*fh}"/>'
    for f in range(floors):
        yy=y-(f+1)*fh
        out+=f'<path d="M{x} {yy} L{x+w} {yy}" stroke="{L}" stroke-width="1.2"/>'
        side=f%2
        bx=x-22 if side==0 else x+w*0.55
        bw=w*0.45+22
        out+=f'<rect x="{bx}" y="{yy+fh*0.55}" width="{bw}" height="{fh*0.45}" fill="#fff"/>'
        for k in range(1,int(bw/14)):
            out+=f'<path d="M{bx+k*14} {yy+fh*0.6} L{bx+k*14} {yy+fh}" stroke="{L}" stroke-width="1"/>'
        wx=x+w*0.6 if side==0 else x+w*0.08
        out+=f'<rect x="{wx}" y="{yy+fh*0.18}" width="{w*0.3}" height="{fh*0.36}" stroke="{L}" stroke-width="1.3"/>'
    return out

def split_bar(x,y,w,h,parts,fills=('#B99A5B','#E9DCBF','#fff')):
    # stacked horizontal bar (RTL reading: first part on the right); parts are fractions
    out=''; cur=x+w
    for p,fl in zip(parts,fills):
        pw=w*p
        out+=f'<rect x="{cur-pw}" y="{y}" width="{pw-6}" height="{h}" fill="{fl}"/>'
        cur-=pw
    return out

def spiral_card(x,y,w,h,n=12):
    # notebook card with spiral binding along the top
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/>'
    for i in range(n):
        cx=x+50+i*(w-100)/(n-1)
        out+=f'<circle cx="{cx}" cy="{y+28}" r="7" fill="#fff" stroke="{L}"/><path d="M{cx} {y+28} q-4 -34 10 -46 q14 -6 12 12" />'
    for j in range(1,8):
        yy=y+90+j*(h-140)/8
        out+=f'<path d="M{x+40} {yy} L{x+w-40} {yy}" stroke="#F0E7D4" stroke-width="1.2"/>'
    return out

def tablet(x,y,w,h):
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#fff"/><rect x="{x+28}" y="{y+60}" width="{w-56}" height="{h-120}" rx="10" stroke="{L}" stroke-width="1.5"/>'
    out+=f'<circle cx="{x+w/2}" cy="{y+32}" r="6"/><path d="M{x+w/2-60} {y+h-30} L{x+w/2+60} {y+h-30}" stroke-width="4"/>'
    return out

def steps(x,y,w,hs):
    # rising staircase blocks (left->right heights hs), returns outline
    n=len(hs); sw=w/n; out=''
    for i,hh in enumerate(hs):
        fl=['#fff','#F6EEDC','#E9DCBF'][i%3]
        out+=f'<rect x="{x+i*sw}" y="{y-hh}" width="{sw-10}" height="{hh}" fill="{fl}"/>'
    return out

# ---- 14 Dec 2026: Al Reem Island set ----
def sky_tower(x,y,w,h,lean=1):
    # tall tower with a sloped crown (Sun & Sky Towers impression)
    c=h*0.12
    out=f'<path d="M{x} {y} L{x} {y-h+(c if lean<0 else 0)} L{x+w} {y-h+(0 if lean<0 else c)} L{x+w} {y}" fill="#fff"/>'
    for k in range(1,int((h-c)/16)):
        out+=f'<path d="M{x+4} {y-k*16} L{x+w-4} {y-k*16}" stroke="{L}" stroke-width="1"/>'
    out+=f'<path d="M{x+w*0.5} {y} L{x+w*0.5} {y-h+c}" stroke="{L}" stroke-width="1"/>'
    return out

def gate_towers(x,y,s=1):
    # three slim towers joined near the top by a sky-bridge (Gate Towers impression)
    out=''; tw=52*s; gap=34*s; h=300*s
    for i in range(3):
        bx=x+i*(tw+gap)
        out+=f'<path d="M{bx} {y} L{bx} {y-h} L{bx+tw} {y-h} L{bx+tw} {y}" fill="#fff"/>'
        for k in range(1,int(h/15)): out+=f'<path d="M{bx+4} {y-k*15} L{bx+tw-4} {y-k*15}" stroke="{L}" stroke-width="1"/>'
    by=y-h+40*s; bw=3*tw+2*gap
    out+=f'<path d="M{x-10*s} {by} L{x+bw+10*s} {by} L{x+bw+10*s} {by-34*s} Q{x+bw/2} {by-64*s} {x-10*s} {by-34*s} Z" fill="#fff"/>'
    for k in range(1,6): out+=f'<path d="M{x-10*s+k*(bw+20*s)/6} {by} L{x-10*s+k*(bw+20*s)/6} {by-30*s}" stroke="{L}" stroke-width="1"/>'
    return out

def mall_roof(x,y,w=320,h=70):
    out=f'<path d="M{x} {y} L{x} {y-h*0.55} Q{x+w*0.25} {y-h*1.15} {x+w*0.5} {y-h*0.7} Q{x+w*0.75} {y-h*0.25} {x+w} {y-h*0.8} L{x+w} {y}" fill="#fff"/>'
    for k in range(1,8): out+=f'<path d="M{x+k*w/8} {y} L{x+k*w/8} {y-h*0.35}" stroke="{L}" stroke-width="1.2"/>'
    return out

def reem_scene(w=1080,h=560):
    b=DEFS+sun(w*0.78,h*0.32,170)+f'<circle cx="{w*0.78}" cy="{h*0.32}" r="44"/>'
    gy=h-120
    b+=tower(60,gy,70,210)+tower(140,gy,58,160,1)
    b+=gate_towers(230,gy,0.95)
    b+=sky_tower(520,gy,74,390)+sky_tower(610,gy,66,300,-1)
    b+=tower(700,gy,60,190)+mall_roof(770,gy,250,80)
    for tx in (90,190,470,560,660,820,930): b+=tree(tx,gy+40,80,30)
    b+=f'<path d="M30 {gy+40} L{w-30} {gy+40}"/>'
    b+=water(gy+62,w,3,16)+dhow(860,gy+70,0.7)
    return _svg(w,h,b)

def stamp(x,y,w,h,r=10):
    # postage-stamp frame with scalloped (perforated) edge
    d=f'M{x} {y}'
    n=int(w/(2*r)); step=w/n
    for i in range(n): d+=f' a{step/2} {step/2} 0 0 0 {step} 0'
    m=int(h/(2*r)); vs=h/m
    for i in range(m): d+=f' a{vs/2} {vs/2} 0 0 0 0 {vs}'
    for i in range(n): d+=f' a{step/2} {step/2} 0 0 0 {-step} 0'
    for i in range(m): d+=f' a{vs/2} {vs/2} 0 0 0 0 {-vs}'
    return f'<path d="{d}Z" fill="#fff" stroke-width="2"/><rect x="{x+28}" y="{y+28}" width="{w-56}" height="{h-56}" stroke="{L}" stroke-width="1.4"/>'

def street_sign(x,y,w,h,post=420):
    out=f'<path d="M{x+w*0.18} {y+h} L{x+w*0.18} {y+h+post} M{x+w*0.82} {y+h} L{x+w*0.82} {y+h+post}" stroke-width="5"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" stroke-width="3"/><rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="10" stroke="{L}" stroke-width="1.6"/>'
    for cx in (x+36,x+w-36): out+=f'<circle cx="{cx}" cy="{y+36}" r="5" fill="{G}" stroke="none"/><circle cx="{cx}" cy="{y+h-36}" r="5" fill="{G}" stroke="none"/>'
    return out

def line_map(x,y,h,n,filled=(0,)):
    # vertical transit-style line with n stations (circles), returns svg body
    out=f'<path d="M{x} {y} L{x} {y+h}" stroke-width="8" stroke="{L}"/>'
    for i in range(n):
        cy=y+i*h/(n-1)
        out+=f'<circle cx="{x}" cy="{cy}" r="22" fill="{G if i in filled else "#fff"}" stroke-width="5"/>'
    return out

def winners_podium(x,y,bw=240,hs=(300,220,160)):
    # three-step podium, centre highest; order 2-1-3
    out=''
    for (bx,hh) in ((x,hs[1]),(x+bw,hs[0]),(x+2*bw,hs[2])):
        out+=f'<rect x="{bx}" y="{y-hh}" width="{bw}" height="{hh}" fill="#fff" stroke-width="2.5"/><rect x="{bx+12}" y="{y-hh+12}" width="{bw-24}" height="{hh-24}" stroke="{L}" stroke-width="1.2"/>'
    return out

def binder_clip(cx,y,w=150):
    return f'<path d="M{cx-w/2} {y} L{cx-w/2+14} {y-44} L{cx+w/2-14} {y-44} L{cx+w/2} {y} Z" fill="{G}" stroke="none"/><path d="M{cx-w/2+26} {y-44} Q{cx-w/2+16} {y-110} {cx} {y-106} Q{cx+w/2-16} {y-110} {cx+w/2-26} {y-44}" stroke-width="5"/>'

def road_diamond(cx,cy,r=60):
    return f'<path d="M{cx} {cy-r} L{cx+r} {cy} L{cx} {cy+r} L{cx-r} {cy} Z" fill="#fff" stroke-width="3"/><path d="M{cx} {cy-r+12} L{cx+r-12} {cy} L{cx} {cy+r-12} L{cx-r+12} {cy} Z" stroke="{L}" stroke-width="1.4"/>'

def island_bridge(w=1080,h=300):
    # long low girder bridge from shore to island towers
    gy=h-90
    b=f'<path d="M40 {gy} L300 {gy}"/>'+tree(100,gy,70,26)+tree(200,gy,60,22)
    b+=f'<path d="M300 {gy-30} L760 {gy-30} M300 {gy-14} L760 {gy-14}"/>'
    for k in range(9):
        px=320+k*52; b+=f'<path d="M{px} {gy-14} L{px} {gy+40}" stroke-width="3"/>'
        b+=f'<path d="M{px} {gy-30} L{px+26} {gy-14} L{px+52} {gy-30}" stroke="{L}" stroke-width="1.2"/>' if k<8 else ''
    b+=f'<path d="M760 {gy} L{w-40} {gy}"/>'+tower(790,gy,50,150)+sky_tower(850,gy,56,220)+tower(920,gy,46,120,1)+tree(990,gy,60,22)
    b+=water(gy+30,w,3,14)
    return _svg(w,h,b)

# ---------- Added 15 Dec 2026 ----------
def flap(x,y,w,h,ch='',fs=None,light=False):
    # one split-flap board tile with a character (thin Montserrat)
    fs=fs or h*0.74; c=L if light else G
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#FDFBF6" stroke="{c}"/>'
    out+=f'<text x="{x+w/2}" y="{y+h/2+fs*0.355}" font-family="MS" font-weight="300" font-size="{fs}" text-anchor="middle" fill="{"#B7B0A0" if light else "#111"}" stroke="none">{ch}</text>'
    out+=f'<path d="M{x} {y+h/2} L{x+w} {y+h/2}" stroke="#fff" stroke-width="5"/><path d="M{x} {y+h/2} L{x+w} {y+h/2}" stroke="{c}" stroke-width="1.2"/>'
    for px in (() if light else (x-5,x+w-5)): out+=f'<rect x="{px}" y="{y+h/2-13}" width="10" height="26" rx="3" fill="#fff" stroke="{c}" stroke-width="1.4"/>'
    return out

def flap_row(x,y,text,w,h,gap=16,light=False):
    out=''
    for ch in text:
        ww=w*0.5 if ch=='.' else w
        out+=flap(x,y,ww,h,ch,light=light); x+=ww+gap
    return out

def bank_facade(x,y,w=420,h=260,cols=6):
    # classical bank front: steps, columns, pediment; x=centre, y=ground
    l=x-w/2; out=''
    for k in range(3): out+=f'<rect x="{l-30+k*12}" y="{y-14*(k+1)}" width="{w+60-k*24}" height="14" fill="#fff"/>'
    b=y-42; t=b-h*0.52
    out+=f'<rect x="{l}" y="{t-26}" width="{w}" height="26" fill="#fff"/>'
    g=(w-40)/(cols-1)
    for i in range(cols):
        cx=l+20+i*g
        out+=f'<rect x="{cx-11}" y="{t+8}" width="22" height="{b-t-16}" fill="#fff"/><path d="M{cx-4} {t+12} L{cx-4} {b-12} M{cx+4} {t+12} L{cx+4} {b-12}" stroke="{L}" stroke-width="1.1"/><path d="M{cx-16} {t+8} h32 M{cx-16} {b-8} h32"/>'
    out+=f'<path d="M{l-18} {t-26} L{x} {t-26-h*0.3} L{l+w+18} {t-26} Z" fill="#fff"/><circle cx="{x}" cy="{t-26-h*0.12}" r="15" stroke="{L}"/>'
    return out

def bank_scene(w=1080,h=420):
    b=h-60
    body=DEFS+sun(w*0.5,b-190,210)
    for a in ((90,60,190,0),(165,52,250,1),(236,44,170,0),(800,46,200,0),(862,60,270,1),(940,52,180,0)): body+=tower(a[0],b,a[1],a[2],a[3])
    body+=bank_facade(w/2,b,400,280)+palm(50,b,110,1)+palm(1030,b,110,-1)
    body+=f'<path d="M20 {b} L{w-20} {b}"/>'+water(b+22,w,2)
    return _svg(w,h,body)

def padlock(cx,cy,s=1):
    return f'<g transform="translate({cx},{cy}) scale({s})"><path d="M-26 -8 V-34 A26 26 0 0 1 26 -34 V-8"/><rect x="-40" y="-8" width="80" height="62" rx="10" fill="#fff"/><circle cx="0" cy="18" r="7"/><path d="M0 25 V38"/></g>'

def abacus(x,y,w,h,rows=((2,7),(4,5),(6,3))):
    # counting frame; rows = beads (gold left, outline right)
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke-width="3"/><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="6" stroke="{L}" stroke-width="1.3"/>'
    n=len(rows); bw=(w-60)/11.5
    for i,(a,c) in enumerate(rows):
        yy=y+14+(h-28)*(i+0.5)/n
        out+=f'<path d="M{x+14} {yy} L{x+w-14} {yy}" stroke="{L}"/>'
        for k in range(a): out+=f'<ellipse cx="{x+30+bw*(k+0.5)}" cy="{yy}" rx="{bw*0.44}" ry="{min(26,h/n*0.32)}" fill="#E9DCBF"/>'
        for k in range(c): out+=f'<ellipse cx="{x+w-30-bw*(k+0.5)}" cy="{yy}" rx="{bw*0.44}" ry="{min(26,h/n*0.32)}" fill="#fff"/>'
    return out

def queue_ticket(x,y,w,h):
    # small torn-off queue number slip (zig-zag bottom)
    n=8; s=w/n; d=f'M{x} {y} H{x+w} V{y+h}'
    for k in range(n): d+=f' l{-s/2} 10 l{-s/2} -10'
    return f'<path d="{d} Z" fill="#FDFBF6"/><path d="M{x+10} {y+16} H{x+w-10}" stroke="{L}" stroke-width="1.4" stroke-dasharray="4 5"/>'

def price_tag(x,y,w,h,side='right',notch=70,fill='#fff'):
    # landscape price tag, pointed end with a hole + string on the given side
    if side=='right':
        d=f'M{x+14} {y} H{x+w-notch} L{x+w} {y+h/2} L{x+w-notch} {y+h} H{x+14} Q{x} {y+h} {x} {y+h-14} V{y+14} Q{x} {y} {x+14} {y} Z'; hx=x+w-38; q=1
    else:
        d=f'M{x+w-14} {y} H{x+notch} L{x} {y+h/2} L{x+notch} {y+h} H{x+w-14} Q{x+w} {y+h} {x+w} {y+h-14} V{y+14} Q{x+w} {y} {x+w-14} {y} Z'; hx=x+38; q=-1
    return f'<path d="{d}" fill="{fill}"/><circle cx="{hx}" cy="{y+h/2}" r="11" fill="#fff"/><path d="M{hx} {y+h/2} q{40*q} -50 {70*q} -14 t{46*q} -22" stroke="{L}" stroke-width="2.2"/>'

def big_tag(cx,y,w,h,cut=110):
    # portrait swing tag hanging from a string
    l=cx-w/2; r=cx+w/2
    d=f'M{l+cut} {y} H{r-cut} L{r} {y+cut} V{y+h-20} Q{r} {y+h} {r-20} {y+h} H{l+20} Q{l} {y+h} {l} {y+h-20} V{y+cut} Z'
    i=f'M{l+cut+8} {y+18} H{r-cut-8} L{r-18} {y+cut+8} V{y+h-18} H{l+18} V{y+cut+8} Z'
    return f'<path d="M{cx} {y+62} C{cx-120} {y-60} {cx+130} {y-90} {cx+10} {y-190}" stroke="{L}" stroke-width="3"/><path d="{d}" fill="#fff" stroke-width="3"/><path d="{i}" stroke="{L}" stroke-width="1.4"/><circle cx="{cx}" cy="{y+62}" r="20" fill="#fff"/>'

def plane_window(cx,cy,w=640,h=860):
    # cabin window surround: nested rounded frames (scene goes inside via HTML, radius ~ w*0.42)
    out=''
    for k,(c,s) in enumerate(((L,1.4),(G,3),(L,1.4))):
        g=(90,44,16)[k]; ww=w+2*g; hh=h+2*g
        out+=f'<rect x="{cx-ww/2}" y="{cy-hh/2}" width="{ww}" height="{hh}" rx="{w*0.42+g}" stroke="{c}" stroke-width="{s}"/>'
    return out

def wing(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 170 L330 60 L372 0 L392 4 L372 74 L60 230 L0 250 Z" fill="#fff" stroke-width="2.4"/><path d="M30 200 L360 72 M120 160 L132 194 M220 122 L230 148" stroke="{L}" stroke-width="1.5"/></g>'

def thermometer(cx,y,h=760,r=70,marks=5,fill=0.5,zone=None):
    # rising-temperature gauge; tube top=y, marks evenly spaced; fill 0..1 from lowest mark
    w=r*0.95; b=y+h; t0=y+50; t1=b-40
    out=f'<path d="M{cx-w/2} {b+6} V{y+w/2} A{w/2} {w/2} 0 0 1 {cx+w/2} {y+w/2} V{b+6}" fill="#fff" stroke-width="3"/><circle cx="{cx}" cy="{b+r*0.8}" r="{r}" fill="#fff" stroke-width="3"/>'
    ty=t1-(t1-t0)*fill
    if zone: out+=f'<rect x="{cx-w/2+5}" y="{t1-(t1-t0)*zone[1]}" width="{w-10}" height="{(t1-t0)*(zone[1]-zone[0])}" fill="#EFE3C8" stroke-dasharray="5 6"/>'
    out+=f'<rect x="{cx-13}" y="{ty}" width="26" height="{b+r*0.8-ty}" rx="13" fill="{G}" stroke="none"/><circle cx="{cx}" cy="{b+r*0.8}" r="{r-18}" fill="{G}" stroke="none"/>'
    for k in range(marks):
        yy=t1-(t1-t0)*k/(marks-1); out+=f'<path d="M{cx+w/2+14} {yy} h46"/>'
    return out

# ---- added 16 Dec 2026 ----
def tower31(x,y,w,h,floors=31,lit=()):
    # slim residential tower (impression), exactly `floors` storeys; y=ground
    fh=h/floors; out=f'<path d="M{x} {y} V{y-h+fh*3} Q{x} {y-h} {x+fh*3} {y-h} H{x+w} V{y} Z" fill="#fff" stroke-width="2.8"/>'
    for a,b in lit:
        c=fh*3 if b>=floors else 0; t=y-b*fh+2
        out+=f'<path d="M{x+3} {y-a*fh} V{t+c} Q{x+3} {t} {x+3+c} {t} H{x+w-3} V{y-a*fh} Z" fill="#EFE3C8" stroke="none"/>'
    for k in range(1,floors):
        yy=y-k*fh; i=0 if k<floors-2 else 8
        out+=f'<path d="M{x+8+i} {yy} H{x+w-8}" stroke="{L}" stroke-width="1.4"/><path d="M{x+w} {yy} h{w*0.09}" stroke-width="1.6"/>'
    for c in (0.3,0.62): out+=f'<path d="M{x+w*c} {y-h+8} V{y-6}" stroke="{L}" stroke-width="1.2"/>'
    return out+f'<path d="M{x+w*0.8} {y-h} v-40"/>'

def window_grid(x,y,n=15,m=15,c=30,g=9,fill=1.0):
    out=''
    for i in range(n*m):
        r,k=divmod(i,n); f=G if i<n*m*fill else '#fff'
        out+=f'<rect x="{x+k*(c+g)}" y="{y+r*(c+g)}" width="{c}" height="{c}" rx="3" fill="{f}" stroke-width="1.4"/>'
    return out

def clock(cx,cy,r,h=2,m=50,sweep=90):
    import math
    P=lambda a,q:(cx+q*math.sin(math.radians(a)),cy-q*math.cos(math.radians(a)))
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r-20}" stroke="{L}"/>'
    a=P(sweep,r-34); s=P(0,r-34)
    out+=f'<path d="M{cx} {cy} L{s[0]} {s[1]} A{r-34} {r-34} 0 {int(sweep>180)} 1 {a[0]} {a[1]} Z" fill="#EFE3C8" stroke="none"/>'
    for k in range(60):
        p=P(k*6,r-34); q=P(k*6,r-(62 if k%5==0 else 44)); out+=f'<path d="M{p[0]} {p[1]} L{q[0]} {q[1]}" stroke="{G if k%5==0 else L}" stroke-width="{3.5 if k%5==0 else 1.4}"/>'
    p=P(sweep,r*0.5); q=P(0,r*0.72)
    return out+f'<path d="M{cx} {cy} L{p[0]} {p[1]}" stroke-width="10"/><path d="M{cx} {cy} L{q[0]} {q[1]}" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="14" fill="{G}"/>'

def door_open(x,y,w,h,lead=0.3):
    # doorway with the leaf ajar to the left, light spilling on the floor
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F6EEDB" stroke-width="3"/><rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+14}" stroke="{L}"/>'
      f'<path d="M{x} {y} L{x+w*(1-lead)} {y+h*0.06} V{y+h*1.06} L{x} {y+h} Z" fill="#fff" stroke-width="2.6"/>'
      f'<path d="M{x+w*0.12} {y+h*0.1} L{x+w*(0.86-lead)} {y+h*0.14} V{y+h*0.48} L{x+w*0.12} {y+h*0.45} Z M{x+w*0.12} {y+h*0.55} L{x+w*(0.86-lead)} {y+h*0.58} V{y+h*0.95} L{x+w*0.12} {y+h*0.91} Z" stroke="{L}"/>'
      f'<circle cx="{x+w*(0.93-lead)}" cy="{y+h*0.55}" r="6" fill="{G}"/>')

def dallah(x,y,s=1):
    # Arabic coffee pot, x=centre y=base, spout to the left
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-52 -236 Q-120 -262 -196 -226 Q-150 -214 -118 -188 Q-92 -166 -78 -150" fill="#fff" stroke-width="2.6"/>'
      f'<path d="M-96 0 Q-142 -112 -62 -186 Q-40 -212 -48 -250 H48 Q40 -212 62 -186 Q142 -112 96 0 Z" fill="#fff" stroke-width="2.8"/>'
      f'<path d="M54 -236 Q176 -250 168 -150 Q160 -70 112 -60" stroke-width="7"/><path d="M-58 -250 H58 M-50 -262 H50" /><path d="M-50 -262 Q-34 -330 0 -346 Q34 -330 50 -262" fill="#F6EEDB"/><path d="M0 -346 V-372"/><circle cx="0" cy="-382" r="10" fill="#fff"/>'
      f'<path d="M-106 -14 H106 M-60 -186 H60" stroke="{L}"/>'+''.join(f'<path d="M{k*34} -120 l17 24 l-17 24 l-17 -24 Z" stroke="{L}" fill="#FDFBF6"/>' for k in (-2,-1,0,1,2))+'</g>')

def finjan(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-50 -78 Q-46 -8 -22 0 H22 Q46 -8 50 -78 Z" fill="#fff" stroke-width="2.6"/><ellipse cx="0" cy="-78" rx="50" ry="12" fill="#EFE3C8"/><path d="M-44 -46 q11 14 22 0 t22 0 t22 0 t22 0" stroke="{L}"/>'
      f'<path d="M-14 -108 q-16 -26 0 -50 t0 -50 M16 -108 q-16 -26 0 -50 t0 -50" stroke="{L}"/></g>')

def lens(cx,cy,r,hl=300):
    import math
    k=math.sqrt(.5); a=cx+r*k; b=cy+r*k
    return (f'<path d="M{a+12} {b+12} L{a+50} {b+50}" stroke-width="12"/><path d="M{a+50} {b+50} L{a+hl*k} {b+hl*k}" stroke="{G}" stroke-width="48"/><path d="M{a+54} {b+54} L{a+hl*k-4} {b+hl*k-4}" stroke="#F3E7CC" stroke-width="38"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FDFBF6" stroke-width="10"/><circle cx="{cx}" cy="{cy}" r="{r-22}" stroke="{L}"/><path d="M{cx-r*0.72} {cy-r*0.4} A{r*0.82} {r*0.82} 0 0 1 {cx-r*0.3} {cy-r*0.76}" stroke="{L}" stroke-width="5"/>')

def person(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-104" r="13" fill="#fff"/><path d="M-18 0 L-20 -76 Q-18 -88 0 -88 Q18 -88 20 -76 L18 0 Z" fill="#fff"/></g>'

def walkway_scene(w=1080,h=620):
    # shaded, cooled promenade: arched canopy in one-point rhythm, trees, people, towers behind
    b=h-70; body=DEFS+sun(w*0.72,170,180)
    for a in ((110,70,330,0),(196,60,270,1),(800,66,300,0),(880,74,380,1)): body+=tower(a[0],b,a[1],a[2],a[3])
    x=60
    while x<w-100:
        body+=f'<path d="M{x} {b} V{b-170} Q{x+96} {b-292} {x+192} {b-170} V{b}" fill="#fff" fill-opacity="0.86" stroke-width="2.6"/><path d="M{x+16} {b} V{b-164} Q{x+96} {b-268} {x+176} {b-164} V{b}" stroke="{L}"/>'
        for k in (64,96,128): body+=f'<path d="M{x+k} {b-206} q8 12 0 24 t0 24" stroke="{L}" stroke-width="2"/>'
        x+=192
    for p in ((150,.9),(190,.72),(440,.9),(730,.86),(768,.86),(930,.75)): body+=person(p[0],b,p[1])
    body+=tree(348,b,70,30)+tree(590,b,70,30)
    return _svg(w,h,body+f'<path d="M20 {b} H{w-20}" stroke-width="2.8"/><path d="M60 {b+18} H{w-60}" stroke="{L}"/>')

def briefcase(x,y,w,h):
    return (f'<path d="M{x+w*0.34} {y} V{y-58} Q{x+w*0.34} {y-96} {x+w*0.34+38} {y-96} H{x+w*0.66-38} Q{x+w*0.66} {y-96} {x+w*0.66} {y-58} V{y}" stroke-width="12"/>'
      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="#fff" stroke-width="4"/><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" rx="30" stroke="{L}" stroke-dasharray="10 9"/>'
      +''.join(f'<rect x="{x+w*q-34}" y="{y-16}" width="68" height="52" rx="8" fill="#EFE3C8"/><circle cx="{x+w*q}" cy="{y+10}" r="7" fill="#fff"/>' for q in (0.2,0.8)))

def lift(cx,y,w=620,h=760,ang=38):
    # classic elevator: half-dial floor indicator above half-open doors
    import math
    l=cx-w/2; r=w*0.36; dy=y+r+30; t=dy+50
    out=f'<path d="M{cx-r} {dy} A{r} {r} 0 0 1 {cx+r} {dy} Z" fill="#FDFBF6" stroke-width="3.4"/>'
    for k in range(9):
        a=math.radians(180-k*22.5); out+=f'<path d="M{cx+r*.84*math.cos(a)} {dy-r*.84*math.sin(a)} L{cx+r*.94*math.cos(a)} {dy-r*.94*math.sin(a)}"/>'
    a=math.radians(ang); out+=f'<path d="M{cx} {dy} L{cx+r*.74*math.cos(a)} {dy-r*.74*math.sin(a)}" stroke-width="6"/><circle cx="{cx}" cy="{dy}" r="14" fill="{G}"/>'
    out+=f'<rect x="{l}" y="{t}" width="{w}" height="{h}" stroke-width="4" fill="#fff"/><rect x="{l+22}" y="{t+22}" width="{w-44}" height="{h-22}" fill="#FBF5E6"/>'
    dw=w*0.2
    for x in (l+22,l+w-22-dw): out+=f'<rect x="{x}" y="{t+22}" width="{dw}" height="{h-22}" fill="#fff"/><path d="M{x+dw/2} {t+60} V{t+h-40}" stroke="{L}"/>'
    bx=l+w+50
    return out+f'<rect x="{bx}" y="{t+h*0.42}" width="56" height="130" rx="28" fill="#fff"/><path d="M{bx+16} {t+h*.42+50} l12 -18 l12 18 Z M{bx+16} {t+h*.42+82} l12 18 l12 -18 Z" fill="{G}"/><path d="M{l-70} {t+h} H{l+w+150}" stroke-width="3"/>'

# ---- added 17 Dec 2026 ----
def dunes(w=1080,b=420,hs=(150,110,70)):
    # layered sand dunes with crest shadow lines; b = ground y
    H=hs; out=''
    for i,(x0,pk,x1,h) in enumerate(((-40,w*.30,w*.72,H[0]),(w*.36,w*.76,w+60,H[1]),(-60,w*.46,w+40,H[2]))):
        out+=f'<path d="M{x0} {b} Q{(x0+pk)/2} {b-h*.35} {pk} {b-h} Q{pk+(x1-pk)*.35} {b-h*.35} {x1} {b} Z" fill="{("#fff","#FDFAF3","#FBF5E6")[i]}" stroke-width="2.4"/>'
        out+=f'<path d="M{pk} {b-h} Q{pk-40} {b-h*.55} {pk+30} {b-h*.3} T{pk+10} {b}" stroke="{L}" stroke-width="2"/>'
        for k in range(1,4): out+=f'<path d="M{x0+(pk-x0)*(.35+.1*k)} {b-8-k*6} q60 -14 {110-k*18} -{10+k*4}" stroke="{L}" stroke-width="1.4"/>'
    return out

def balloon(cx,cy,r=150):
    out=f'<path d="M{cx-r*.34} {cy+r*1.28} C{cx-r*.6} {cy+r*.85} {cx-r} {cy+r*.6} {cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} C{cx+r} {cy+r*.6} {cx+r*.6} {cy+r*.85} {cx+r*.34} {cy+r*1.28} Z" fill="#fff" stroke-width="3.4"/>'
    for k,f in ((.62,'#F3E7CC'),(.22,'#fff')):
        out+=f'<path d="M{cx} {cy-r} C{cx-r*k*1.5} {cy-r*.7} {cx-r*k*1.4} {cy+r*.6} {cx-r*k*.34} {cy+r*1.28} H{cx+r*k*.34} C{cx+r*k*1.4} {cy+r*.6} {cx+r*k*1.5} {cy-r*.7} {cx} {cy-r} Z" fill="{f}"/>'
    y=cy+r*1.28
    return out+f'<path d="M{cx-r*.32} {y} L{cx-r*.2} {y+r*.4} M{cx+r*.32} {y} L{cx+r*.2} {y+r*.4}"/><path d="M{cx-r*.24} {y+r*.4} H{cx+r*.24} L{cx+r*.18} {y+r*.72} H{cx-r*.18} Z" fill="#EFE3C8" stroke-width="3"/>'

def rail_persp(cx,top,bot,w0=24,w1=620,n=13):
    # railway track running to a vanishing point
    out=''
    for k in range(n):
        t=(k/(n-1))**2.2; y=top+(bot-top)*t; w=(w0+(w1-w0)*t)*1.28
        out+=f'<path d="M{cx-w/2:.1f} {y:.1f} H{cx+w/2:.1f}" stroke="{L}" stroke-width="{2+16*t:.1f}" stroke-linecap="butt"/>'
    for s in (-1,1): out+=f'<path d="M{cx+s*w0/2} {top} L{cx+s*(w1/2-12)} {bot} H{cx+s*(w1/2+12)} Z" fill="{G}"/>'
    return out

def swing_set(x,y,w=860,h=620,seats=((.3,.84),(.7,.84))):
    out=f'<path d="M{x+50} {y} L{x-30} {y+h} M{x+50} {y} L{x+130} {y+h} M{x+w-50} {y} L{x+w-130} {y+h} M{x+w-50} {y} L{x+w+30} {y+h}" stroke-width="9"/><path d="M{x+10} {y} H{x+w-10}" stroke-width="14"/>'
    for px,py in seats:
        cx=x+w*px; yy=y+h*py
        out+=f'<path d="M{cx-95} {y} V{yy} M{cx+95} {y} V{yy}" stroke-width="3" stroke-dasharray="9 6"/><rect x="{cx-112}" y="{yy}" width="224" height="24" rx="10" fill="#EFE3C8" stroke-width="3"/>'
    return out+f'<path d="M{x-90} {y+h} H{x+w+90}" stroke-width="3"/>'

def hopscotch(x,y,c=150,rows=(1,2,1,2),g=0):
    # returns svg + cell centres, bottom row first
    out='';pts=[]
    for i,n in enumerate(rows):
        yy=y-(i+1)*c
        for k in range(n):
            xx=x-n*c/2+k*c
            out+=f'<rect x="{xx}" y="{yy}" width="{c}" height="{c}" fill="{"#FBF5E6" if n==1 else "#fff"}" stroke-width="4"/><rect x="{xx+8}" y="{yy+7}" width="{c-16}" height="{c-14}" stroke="{L}" stroke-dasharray="14 7"/>'
            pts.append((xx+c/2,yy+c/2))
    t=y-len(rows)*c
    out+=f'<path d="M{x-c} {t} A{c} {c*.8} 0 0 1 {x+c} {t} Z" fill="#fff" stroke-width="4"/>'
    return out,pts,(x,t-c*.36)

def notice_board(x,y,w,h):
    return (f'<path d="M{x+90} {y} V{y+h+130} M{x+w-90} {y} V{y+h+130}" stroke-width="16" stroke="{L}"/>'
      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke-width="5"/><rect x="{x+20}" y="{y+20}" width="{w-40}" height="{h-40}" fill="#FDFBF6" stroke="{L}"/>'
      f'<path d="M{x-50} {y} L{x+w/2} {y-120} L{x+w+50} {y} Z" fill="#F3E7CC" stroke-width="5"/><path d="M{x+60} {y-16} L{x+w/2} {y-96} L{x+w-60} {y-16} Z" stroke="#fff"/>'
      f'<path d="M{x-90} {y+h+130} H{x+w+90}" stroke-width="3"/>'+''.join(grass(gx,y+h+130,1.5) for gx in (x-40,x+w*.3,x+w*.66,x+w+30)))

def crosswalk(x,y,w,h,n=6):
    # zebra crossing in light perspective
    out=''
    for k in range(n):
        a,b=k/n,(k+.55)/n; i=w*.2
        out+=f'<path d="M{x+i+(w-2*i)*a} {y} H{x+i+(w-2*i)*b} L{x+w*b} {y+h} H{x+w*a} Z" fill="#EFE3C8" stroke="{L}"/>'
    return f'<path d="M{x-60} {y} H{x+w+60} M{x-60} {y+h} H{x+w+60}" stroke-width="3"/>'+out

# ---- added 18 Dec 2026 ----
def plot_split(x,y,w,h,split=True,houses=True,street=True,cars=True):
    # TOP VIEW of a residential plot split into two independent plots: dashed split line, villa footprints,
    # separate gate on the street side, a parking bay and a utility meter box per plot. Street along the bottom.
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBF7EE" stroke-width="3"/>'
    halves=[(x,w/2),(x+w/2,w/2)] if split else [(x,w)]
    if split: out+=f'<path d="M{x+w/2} {y-30} L{x+w/2} {y+h+30}" stroke-width="3" stroke-dasharray="14 10"/>'
    for i,(hx,hw) in enumerate(halves):
        if houses:
            fx,fy,fw,fh=hx+hw*0.18,y+h*0.12,hw*0.64,h*0.48
            out+=f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#fff" stroke-width="2.5"/>'
            for k in range(1,6): out+=f'<path d="M{fx+k*fw/6} {fy+8} L{fx+k*fw/6-18} {fy+fh-8}" stroke="{L}" stroke-width="1.2"/>'
            out+=f'<rect x="{fx+fw*0.55}" y="{fy+fh*0.12}" width="{fw*0.36}" height="{fh*0.36}" fill="#F3E7CC" stroke="{L}" stroke-width="1.4"/>'
        gx=hx+hw*0.28
        out+=f'<path d="M{gx} {y+h} L{gx+hw*0.16} {y+h}" stroke="#fff" stroke-width="6"/><path d="M{gx} {y+h-14} L{gx} {y+h+14} M{gx+hw*0.16} {y+h-14} L{gx+hw*0.16} {y+h+14}" stroke-width="3"/><path d="M{gx} {y+h} A{hw*0.16} {hw*0.16} 0 0 1 {gx+hw*0.16*0.7} {y+h-hw*0.16*0.7}" stroke="{L}" stroke-width="1.5" stroke-dasharray="4 5"/>'
        if cars:
            px,py,pw,ph=hx+hw*0.56,y+h*0.68,hw*0.3,h*0.26
            out+=f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" stroke="{L}" stroke-width="1.6" stroke-dasharray="6 6"/><rect x="{px+pw*0.2}" y="{py+ph*0.12}" width="{pw*0.6}" height="{ph*0.76}" rx="{pw*0.14}" fill="#fff" stroke-width="2"/><path d="M{px+pw*0.26} {py+ph*0.34} L{px+pw*0.74} {py+ph*0.34}" stroke="{L}" stroke-width="1.4"/>'
        mx=hx+hw*0.08
        out+=f'<rect x="{mx}" y="{y+h-56}" width="26" height="36" fill="{G}" stroke="none"/><path d="M{mx+13} {y+h-20} L{mx+13} {y+h+46}" stroke="{G}" stroke-width="1.6" stroke-dasharray="3 5"/>'
    if street:
        out+=f'<path d="M{x-60} {y+h+46} L{x+w+60} {y+h+46}" stroke-width="2"/><path d="M{x-60} {y+h+120} L{x+w+60} {y+h+120}" stroke-width="2"/>'
        k=x-40
        while k<x+w+40: out+=f'<path d="M{k} {y+h+83} L{k+34} {y+h+83}" stroke="{L}" stroke-width="3"/>'; k+=70
    return out

def dim_line(x0,y0,x1,y1,tick=14):
    # architectural dimension line with end ticks (label as HTML)
    import math
    a=math.atan2(y1-y0,x1-x0); nx,ny=-math.sin(a)*tick,math.cos(a)*tick
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke-width="2"/><path d="M{x0-nx} {y0-ny} L{x0+nx} {y0+ny} M{x1-nx} {y1-ny} L{x1+nx} {y1+ny}" stroke-width="2"/><circle cx="{x0}" cy="{y0}" r="4" fill="{G}"/><circle cx="{x1}" cy="{y1}" r="4" fill="{G}"/>'

def rehal(cx,y,s=1):
    # folding wooden book stand (X shape) holding an open book with blank ruled pages; y = floor line
    out=f'<path d="M{cx-150*s} {y} L{cx+110*s} {y-250*s} M{cx+150*s} {y} L{cx-110*s} {y-250*s}" stroke-width="{7*s}" />'
    out+=f'<path d="M{cx-150*s} {y} L{cx+110*s} {y-250*s} M{cx+150*s} {y} L{cx-110*s} {y-250*s}" stroke="#fff" stroke-width="{3*s}"/>'
    for d in (-1,1):
        out+=f'<path d="M{cx} {y-150*s} Q{cx+d*90*s} {y-210*s} {cx+d*200*s} {y-190*s} L{cx+d*190*s} {y-330*s} Q{cx+d*90*s} {y-350*s} {cx} {y-295*s} Z" fill="#fff" stroke-width="{2.5*s}"/>'
        for k in range(1,7):
            t=k/7.5
            out+=f'<path d="M{cx+d*22*s} {y-295*s+t*140*s} Q{cx+d*95*s} {y-335*s+t*140*s} {cx+d*176*s} {y-318*s+t*130*s}" stroke="{L}" stroke-width="1.3"/>'
    out+=f'<path d="M{cx} {y-295*s} L{cx} {y-150*s}" stroke-width="{2.5*s}"/>'
    out+=f'<path d="M{cx-190*s} {y} L{cx+190*s} {y}" stroke="{L}" stroke-width="2"/>'
    return out

def misbaha(cx,cy,r=90,n=33,bead=8):
    # prayer beads loop with a tassel at the bottom
    import math
    out=''
    for i in range(n):
        a=math.pi/2+ (i+0.5)*(2*math.pi-0.5)/n +0.25
        out+=f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*0.8*math.sin(a):.1f}" r="{bead}" fill="#fff" stroke-width="1.8"/>'
    ty=cy+r*0.8
    out+=f'<path d="M{cx} {ty} L{cx} {ty+40}" stroke-width="2"/><rect x="{cx-10}" y="{ty+40}" width="20" height="16" fill="{G}" stroke="none"/>'
    for dx in (-12,-6,0,6,12): out+=f'<path d="M{cx} {ty+56} L{cx+dx} {ty+110}" stroke-width="1.5"/>'
    return out

def villa_plan(x,y,w,h):
    # villa on its plot, top view: plot boundary, garden, pool, hatched built footprint (BUA) with a second-floor outline
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBF7EE" stroke-width="3"/>'
    fx,fy,fw,fh=x+w*0.14,y+h*0.1,w*0.58,h*0.52
    out+=f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#fff" stroke-width="3"/>'
    k=fx-fh
    while k<fx+fw:
        a0=max(k,fx); b0=fy+(a0-k); a1=min(k+fh,fx+fw); b1=fy+(a1-k)
        if a1>a0: out+=f'<path d="M{a0} {b0} L{a1} {b1}" stroke="{L}" stroke-width="1.2"/>'
        k+=26
    out+=f'<rect x="{fx+fw*0.08}" y="{fy+fh*0.1}" width="{fw*0.6}" height="{fh*0.6}" stroke-width="2" stroke-dasharray="10 8"/>'
    out+=f'<rect x="{x+w*0.12}" y="{y+h*0.72}" width="{w*0.34}" height="{h*0.16}" rx="16" fill="#F3E7CC" stroke-width="2"/>'
    out+=f'<path d="M{x+w*0.16} {y+h*0.8} q16 -8 32 0 t32 0 t32 0" stroke="#fff" stroke-width="2"/>'
    for tx,ty in ((x+w*0.84,y+h*0.2),(x+w*0.86,y+h*0.5),(x+w*0.62,y+h*0.82),(x+w*0.84,y+h*0.82)):
        out+=f'<circle cx="{tx}" cy="{ty}" r="{w*0.05}" stroke="{L}" stroke-width="1.8"/><circle cx="{tx}" cy="{ty}" r="{w*0.018}" fill="{L}" stroke="none"/>'
    return out

# ---- added 19 Dec 2026 ----
def pen(x,y,l=360,rot=-35):
    # fountain pen, x,y = nib tip
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x} {y} L{x+34} {y-12} L{x+34} {y+12} Z" fill="#fff"/><path d="M{x} {y} L{x+22} {y}" stroke="{L}"/>'
      f'<rect x="{x+34}" y="{y-16}" width="{l*0.62}" height="32" rx="6" fill="#fff"/><rect x="{x+34+l*0.62}" y="{y-19}" width="{l*0.38}" height="38" rx="10" fill="#F6EEDB"/>'
      f'<path d="M{x+34+l*0.62+20} {y-19} L{x+34+l*0.62+20} {y-34} L{x+34+l*0.95} {y-34}" stroke-width="3"/><path d="M{x+34+l*0.6} {y-16} V{y+16}" stroke-width="4"/></g>')

def key_ring(cx,cy,s=1):
    # ring with two keys hanging
    k=lambda a:(f'<g transform="rotate({a} {cx} {cy})"><circle cx="{cx}" cy="{cy+70*s}" r="{22*s}" fill="#fff"/><circle cx="{cx}" cy="{cy+70*s}" r="{8*s}"/>'
      f'<path d="M{cx} {cy+92*s} V{cy+190*s} M{cx} {cy+160*s} h{16*s} M{cx} {cy+178*s} h{22*s}" stroke-width="{4*s}"/></g>')
    return f'<circle cx="{cx}" cy="{cy}" r="{40*s}" stroke-width="3"/>'+k(-22)+k(18)

def lease_scene(w=1080,h=720):
    # lease contract on a desk with pen, keys and a small plant
    b=DEFS+sun(w*0.5,h*0.42,h*0.48)
    b+=f'<path d="M60 {h-70} L{w-60} {h-70}" stroke="{L}" stroke-width="1.5"/>'
    b+=doc(w*0.5-210,h*0.08,420,h*0.78,70,14,True,-4)
    b+=f'<text x="{w*0.5-150}" y="{h*0.08+50}" font-family="MS" font-size="22" letter-spacing="6" fill="{G}" stroke="none" transform="rotate(-4 {w*0.5} {h*0.47})">LEASE</text>'
    b+=pen(w*0.5+90,h*0.66,330,-28)
    b+=key_ring(w*0.2,h*0.42,1.1)
    # plant pot right
    px=w*0.82; py=h-70
    b+=f'<path d="M{px-50} {py-110} L{px+50} {py-110} L{px+38} {py} L{px-38} {py} Z" fill="#fff"/>'
    for dx,dy in [(-60,-90),(-30,-150),(0,-180),(34,-150),(64,-96)]:
        b+=f'<path d="M{px} {py-110} q{dx*0.2} {dy*0.6} {dx} {dy} q{-dx*0.5} {dy*-0.1} {-dx} {-dy}" fill="#FDFBF6"/>'
    return _svg(w,h,b)

def cheque(x,y,w=820,h=360):
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke-width="2.5"/><rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="8" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<path d="M{x+w-260} {y+70} H{x+w-50}" stroke="{L}" stroke-width="1.5"/><path d="M{x+50} {y+h-80} H{x+w*0.5}" stroke="{L}" stroke-width="1.5"/><path d="M{x+w-300} {y+h-80} q30 -40 60 -6 t60 -10 t60 4 t60 -8" stroke-width="2"/>'
    out+=f'<rect x="{x+w-250}" y="{y+h-190}" width="200" height="60" rx="6" stroke="{L}"/>'
    out+=''.join(f'<path d="M{x+50+k*22} {y+h-40} v-14" stroke="{L}" stroke-width="1.4"/>' for k in range(14))
    return out

def moving_box(x,y,w=760,h=560):
    # open cardboard box, x,y = top-left of front face
    d=w*0.22
    out=f'<path d="M{x} {y} L{x+d} {y-d*0.55} L{x+w+d} {y-d*0.55} L{x+w} {y} Z" fill="#FDFBF6" stroke="{L}"/>'
    out+=f'<path d="M{x} {y} L{x-60} {y-150} L{x+w*0.48} {y-150} L{x+w*0.5} {y}" fill="#fff"/><path d="M{x+w} {y} L{x+w+70} {y-150} L{x+w*0.52} {y-150} L{x+w*0.5} {y}" fill="#fff"/>'
    out+=f'<path d="M{x+w} {y} L{x+w+d} {y-d*0.55} L{x+w+d} {y+h-d*0.55} L{x+w} {y+h} Z" fill="#F6EEDB"/>'
    out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="2.6"/><path d="M{x+w*0.5-50} {y} V{y+70} H{x+w*0.5+50} V{y}" stroke="{L}"/>'
    out+=f'<path d="M{x+w-120} {y+h-90} l20 -34 l20 34 M{x+w-100} {y+h-124} v60 M{x+w-60} {y+h-90} l20 -34 l20 34 M{x+w-40} {y+h-124} v60" stroke="{L}" stroke-width="2"/>'
    return out

def window_view(x,y,w=640,h=820):
    # arched window with curtains, skyline outside, sill with cup and plant
    r=w/2
    out=f'<path d="M{x} {y+h} V{y+r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h} Z" fill="#FDFBF6" stroke-width="3"/>'
    out+=f'<clipPath id="wv"><path d="M{x+14} {y+h-14} V{y+r} A{r-14} {r-14} 0 0 1 {x+w-14} {y+r} V{y+h-14} Z"/></clipPath><g clip-path="url(#wv)">'
    out+=sun(x+w*0.64,y+h*0.42,140)+f'<circle cx="{x+w*0.64}" cy="{y+h*0.42}" r="44" stroke="{L}"/>'
    hs=[(0.08,0.36,60),(0.2,0.5,70),(0.33,0.3,50),(0.46,0.42,80),(0.6,0.26,56),(0.74,0.48,70),(0.88,0.34,64)]
    for fx,fh,bw in hs:
        bx=x+w*fx; bh=h*fh
        out+=f'<rect x="{bx}" y="{y+h*0.8-bh}" width="{bw}" height="{bh}" fill="#fff" stroke="{L}" stroke-width="1.6"/>'
        out+=''.join(f'<path d="M{bx+10} {y+h*0.8-bh+20+k*26} h{bw-20}" stroke="{L}" stroke-width="1"/>' for k in range(int(bh/26)-1))
    out+=water(y+h*0.84,x+w,3,14).replace('M40',f'M{x+20}')
    out+='</g>'
    out+=f'<path d="M{x+w/2} {y+14} V{y+h}" stroke-width="3"/><path d="M{x} {y+r+80} H{x+w}" stroke-width="2"/>'
    # curtains
    out+=f'<path d="M{x-40} {y+60} Q{x+60} {y+h*0.45} {x+30} {y+h+10} L{x-40} {y+h+10} Z" fill="#fff" stroke-width="2.2"/><path d="M{x+w+40} {y+60} Q{x+w-60} {y+h*0.45} {x+w-30} {y+h+10} L{x+w+40} {y+h+10} Z" fill="#fff" stroke-width="2.2"/>'
    out+=f'<path d="M{x-80} {y+56} H{x+w+80}" stroke-width="5"/>'
    out+=f'<rect x="{x-70}" y="{y+h+10}" width="{w+140}" height="26" fill="#fff"/>'
    return out

def living_room(x,y,w=860,h=560):
    # simple room: back wall window, sofa, lamp, rug, AC unit
    out=f'<path d="M{x} {y+h} L{x+w} {y+h}" stroke="{L}" stroke-width="1.6"/>'
    out+=f'<rect x="{x+w*0.1}" y="{y+40}" width="{w*0.36}" height="{h*0.48}" fill="#FDFBF6"/><path d="M{x+w*0.28} {y+40} V{y+40+h*0.48} M{x+w*0.1} {y+40+h*0.24} H{x+w*0.46}" stroke="{L}"/>'
    out+=f'<rect x="{x+w*0.58}" y="{y+30}" width="{w*0.3}" height="70" rx="12" fill="#fff"/><path d="M{x+w*0.6} {y+80} H{x+w*0.86}" stroke="{L}"/>'
    sx=x+w*0.18; sy=y+h-40
    out+=f'<rect x="{sx}" y="{sy-170}" width="{w*0.56}" height="110" rx="26" fill="#fff"/><rect x="{sx-30}" y="{sy-110}" width="{w*0.56+60}" height="90" rx="22" fill="#fff"/>'
    out+=f'<path d="M{sx+w*0.28} {sy-110} V{sy-20}" stroke="{L}"/><path d="M{sx} {sy-20} v20 M{sx+w*0.56} {sy-20} v20" stroke-width="3"/>'
    out+=f'<ellipse cx="{x+w*0.46}" cy="{y+h+6}" rx="{w*0.42}" ry="16" stroke="{L}"/>'
    lx=x+w*0.92
    out+=f'<path d="M{lx} {y+h} V{y+h*0.38} M{lx-30} {y+h} H{lx+30}" stroke-width="2.4"/><path d="M{lx-46} {y+h*0.38} L{lx-28} {y+h*0.22} L{lx+28} {y+h*0.22} L{lx+46} {y+h*0.38} Z" fill="#FDFBF6"/>'
    return out

def viewfinder(x,y,w,h,c=70):
    p=lambda a,b,dx,dy:f'<path d="M{a} {b+dy*c} V{b} H{a+dx*c}" stroke-width="5"/>'
    return p(x,y,1,1)+p(x+w,y,-1,1)+p(x,y+h,1,-1)+p(x+w,y+h,-1,-1)+f'<circle cx="{x+w/2}" cy="{y+h/2}" r="18" stroke="{L}"/><path d="M{x+w/2-34} {y+h/2} h68 M{x+w/2} {y+h/2-34} v68" stroke="{L}"/><circle cx="{x+44}" cy="{y+44}" r="9" fill="{G}" stroke="none"/>'

# ---- added 20 Dec 2026 ----
def passport(x,y,w=420,h=580,rot=0,fill='#fff'):
    # closed passport booklet: spine, emblem (circle + simple falcon wings), title lines, chip mark
    cx=x+w/2
    out=f'<g transform="rotate({rot} {cx} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke-width="2.6"/>'
    out+=f'<path d="M{x+26} {y+8} V{y+h-8}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<path d="M{cx-w*0.24} {y+h*0.16} H{cx+w*0.24}" stroke="{L}" stroke-width="2"/><path d="M{cx-w*0.16} {y+h*0.21} H{cx+w*0.16}" stroke="{L}" stroke-width="1.4"/>'
    ey=y+h*0.46; r=w*0.2
    out+=f'<circle cx="{cx}" cy="{ey}" r="{r}"/><circle cx="{cx}" cy="{ey}" r="{r-10}" stroke="{L}" stroke-width="1.2"/>'
    out+=f'<path d="M{cx} {ey-r*0.45} q-8 10 0 22 q8 -12 0 -22 M{cx} {ey-r*0.2} C{cx-r*0.3} {ey-r*0.4} {cx-r*0.7} {ey-r*0.2} {cx-r*0.66} {ey+r*0.15} C{cx-r*0.4} {ey} {cx-r*0.2} {ey+r*0.05} {cx} {ey+r*0.1} C{cx+r*0.2} {ey+r*0.05} {cx+r*0.4} {ey} {cx+r*0.66} {ey+r*0.15} C{cx+r*0.7} {ey-r*0.2} {cx+r*0.3} {ey-r*0.4} {cx} {ey-r*0.2} M{cx} {ey+r*0.1} L{cx-r*0.18} {ey+r*0.5} H{cx+r*0.18} Z" stroke-width="1.8"/>'
    out+=f'<path d="M{cx-w*0.22} {y+h*0.76} H{cx+w*0.22}" stroke="{L}" stroke-width="2"/>'
    out+=f'<rect x="{cx-30}" y="{y+h*0.84}" width="60" height="40" rx="6"/><path d="M{cx-30} {y+h*0.84+20} H{cx+30} M{cx} {y+h*0.84} V{y+h*0.84+40}" stroke="{L}" stroke-width="1.2"/></g>'
    return out

def residence_card(x,y,w=560,h=350,rot=0):
    # ID-style residence card: photo box, chip, text lines, gold band
    out=f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#fff" stroke-width="2.6"/>'
    out+=f'<rect x="{x}" y="{y+h*0.14}" width="{w}" height="{h*0.1}" fill="#F3EAD6" stroke="none"/>'
    out+=f'<rect x="{x+w*0.06}" y="{y+h*0.34}" width="{w*0.24}" height="{h*0.5}" rx="10" stroke="{L}"/><circle cx="{x+w*0.18}" cy="{y+h*0.52}" r="{w*0.05}" stroke="{L}"/><path d="M{x+w*0.09} {y+h*0.82} q{w*0.09} {-h*0.16} {w*0.18} 0" stroke="{L}"/>'
    out+=f'<rect x="{x+w*0.78}" y="{y+h*0.36}" width="{w*0.13}" height="{h*0.18}" rx="8"/><path d="M{x+w*0.78} {y+h*0.45} h{w*0.13} M{x+w*0.845} {y+h*0.36} v{h*0.18}" stroke="{L}" stroke-width="1.2"/>'
    for k,ww in enumerate((0.36,0.28,0.32,0.2)):
        out+=f'<path d="M{x+w*0.36} {y+h*(0.62+k*0.08)} h{w*ww}" stroke="{L}" stroke-width="2"/>'
    out+='</g>'
    return out

def family(x,y,s=1):
    # three simple line figures: adult, adult, child (y = ground)
    def fig(fx,hh):
        r=hh*0.13
        return f'<circle cx="{fx}" cy="{y-hh+r}" r="{r}"/><path d="M{fx-hh*0.17} {y} V{y-hh*0.5} Q{fx-hh*0.17} {y-hh*0.72} {fx} {y-hh*0.72} Q{fx+hh*0.17} {y-hh*0.72} {fx+hh*0.17} {y-hh*0.5} V{y}"/>'
    return fig(x,180*s)+fig(x+90*s,165*s)+fig(x+170*s,110*s)

def balcony_view(x,y,w=900,h=1000):
    # balcony at sunrise: railing in front, coffee cup + small plant on ledge, skyline and sea behind, awning top
    out=sun(x+w*0.35,y+h*0.42,200)+f'<circle cx="{x+w*0.35}" cy="{y+h*0.42}" r="62" stroke="{L}"/>'
    gb=y+h*0.62
    for fx,fh,bw in [(0.02,0.18,70),(0.12,0.28,60),(0.52,0.36,80),(0.64,0.24,60),(0.74,0.44,70),(0.86,0.3,74)]:
        bx=x+w*fx; bh=h*fh
        out+=f'<rect x="{bx}" y="{gb-bh}" width="{bw}" height="{bh}" fill="#fff" stroke="{L}" stroke-width="1.6"/>'+''.join(f'<path d="M{bx+10} {gb-bh+20+k*24} h{bw-20}" stroke="{L}" stroke-width="1"/>' for k in range(int(bh/24)-1))
    out+=etihad(x+w*0.25,gb,0.7)
    out+=f'<path d="M{x} {gb} H{x+w}"/>'+''.join(f'<path d="M{x+30+i*20} {gb+22+i*16} q12 -5 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" stroke="{L}" stroke-width="1.5"/>' for i in range(3))
    # awning
    out+=f'<path d="M{x-40} {y+30} H{x+w+40}" stroke-width="4"/>'+''.join(f'<path d="M{x-40+i*(w+80)/10} {y+30} q{(w+80)/20} 50 {(w+80)/10} 0" fill="#fff"/>' for i in range(10))
    # railing
    ry=y+h*0.74
    out+=f'<rect x="{x-40}" y="{ry}" width="{w+80}" height="24" fill="#fff" stroke-width="2.6"/>'
    out+=''.join(f'<path d="M{x-20+i*48} {ry+24} V{y+h}" stroke-width="2"/>' for i in range(int((w+40)/48)+1))
    out+=f'<path d="M{x-40} {y+h} H{x+w+40}" stroke-width="3"/>'
    # cup + saucer on rail
    cx=x+w*0.72
    out+=f'<path d="M{cx-36} {ry} L{cx-30} {ry-60} H{cx+30} L{cx+36} {ry} Z" fill="#fff"/><path d="M{cx+32} {ry-46} q30 4 2 30" /><path d="M{cx-56} {ry} H{cx+56}" stroke-width="3"/>'
    out+=''.join(f'<path d="M{cx-12+k*14} {ry-74} q-8 -14 0 -26 q8 -12 0 -24" stroke="{L}" stroke-width="1.5"/>' for k in range(3))
    # plant pot
    px=x+w*0.2
    out+=f'<path d="M{px-34} {ry} L{px-26} {ry-56} H{px+26} L{px+34} {ry} Z" fill="#fff"/>'+''.join(f'<path d="M{px} {ry-56} q{dx*0.4} -40 {dx} -{dy}"/>' for dx,dy in [(-40,70),(-14,96),(14,100),(40,74),(0,60)])
    return out

def title_block(x,y,w,h,rows=4):
    # architectural drawing sheet title block (grid)
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="2.4"/>'
    out+=''.join(f'<path d="M{x} {y+h*k/rows} H{x+w}" stroke="{L}" stroke-width="1.3"/>' for k in range(1,rows))
    return out

def equity_column(x,y,w,h,frac_top=0.6):
    # tall column split: top part hatched (mortgage), bottom solid gold (own capital)
    th=h*frac_top
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="2.6"/>'
    out+=f'<clipPath id="eqc"><rect x="{x}" y="{y}" width="{w}" height="{th}"/></clipPath><g clip-path="url(#eqc)" stroke="{L}" stroke-width="1.4">'+''.join(f'<path d="M{x+i*26} {y+th} L{x+i*26+th} {y}"/>' for i in range(-int(th/26)-2,int(w/26)+2))+'</g>'
    out+=f'<rect x="{x}" y="{y+th}" width="{w}" height="{h-th}" fill="{G}" stroke="{G}"/>'
    return out

# ---- added 21 Dec 2026 ----
def ecg(x0,x1,y,beats=1,s=1,sw=3):
    # heartbeat line from x0 to x1 with n beats
    seg=(x1-x0)/beats; d=f'M{x0} {y}'
    for i in range(beats):
        m=x0+seg*(i+.5)-70*s
        d+=f' L{m} {y} q{14*s} {-26*s} {28*s} 0 l{16*s} 0 l{10*s} {18*s} l{18*s} {-130*s} l{20*s} {180*s} l{16*s} {-68*s} l{12*s} 0 q{18*s} {-34*s} {36*s} 0'
    return f'<path d="{d} L{x1} {y}" stroke-width="{sw}"/>'
def plus(cx,cy,a,t,fill='none',sw=2,st=G):
    # medical cross: half-length a, half-thickness t
    return f'<path d="M{cx-t} {cy-a} H{cx+t} V{cy-t} H{cx+a} V{cy+t} H{cx+t} V{cy+a} H{cx-t} V{cy+t} H{cx-a} V{cy-t} H{cx-t} Z" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
def ambulance(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -16 V-88 H120 V-16 Z M120 -70 H154 L178 -42 V-16 H120" fill="#fff"/><path d="M130 -60 H150 L166 -42 H130 Z" stroke="{L}"/><path d="M0 -30 H178" stroke="{L}"/>{plus(58,-58,18,6,G,1)}<rect x="96" y="-98" width="22" height="10" fill="{G}"/><circle cx="38" cy="-14" r="15" fill="#fff"/><circle cx="142" cy="-14" r="15" fill="#fff"/><circle cx="38" cy="-14" r="5"/><circle cx="142" cy="-14" r="5"/></g>'
def hospital(x,y,s=1):
    # wide podium with drop-off canopy + 2 stepped ward blocks + cross sign (impression)
    o=f'<path d="M0 0 V-90 H640 V0" fill="#fff"/><rect x="60" y="-300" width="230" height="210" fill="#fff"/><rect x="290" y="-390" width="250" height="300" fill="#fff"/><path d="M48 -300 H302 M278 -390 H552 M-14 -90 H654"/>'
    for r in range(4):
        for c in range(5): o+=f'<rect x="{80+c*42}" y="{-280+r*48}" width="26" height="28" stroke="{L}" stroke-width="1.5"/>'
    for r in range(4):
        for c in range(5): o+=f'<rect x="{312+c*44}" y="{-262+r*42}" width="28" height="24" stroke="{L}" stroke-width="1.5"/>'
    o+=plus(415,-328,42,14,G,1)
    for c in range(14):
        if not 5<=c<=8: o+=f'<path d="M{24+c*46} -70 V-20" stroke="{L}"/>'
    o+=f'<path d="M210 -64 H430 L446 -52 H194 Z" fill="#fff"/><path d="M212 -52 V0 M428 -52 V0"/><rect x="280" y="-46" width="80" height="46" stroke="{L}"/><path d="M320 -46 V0" stroke="{L}"/><path d="M552 -390 v-26 M530 -416 h44" stroke="{L}"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'
def hospital_scene(w=1080,h=520):
    b=h-60
    o=DEFS+sun(w*.62,b-210,205)+gridshell(-60,b,300,90)+hospital(230,b,.98)+ambulance(890,b,.85)+palm(880,b,150,-1)+palm(200,b,120,1)+tree(1010,b,120,40)
    return _svg(w,h,o+f'<path d="M0 {b} H{w}"/><path d="M60 {b+24} H{w-60}" stroke="{L}" stroke-dasharray="26 18"/>')
def bicycle(x,y,r=190,wb=500):
    # side view; wheels centred (x,y) and (x+wb,y); ticks for spokes so numbers fit inside
    import math
    o=''
    for cx in (x,x+wb):
        o+=f'<circle cx="{cx}" cy="{y}" r="{r}" stroke-width="5"/><circle cx="{cx}" cy="{y}" r="{r-14}" stroke="{L}"/>'
        for k in range(36):
            a=k*math.pi/18; o+=f'<path d="M{cx+(r-14)*math.cos(a):.1f} {y+(r-14)*math.sin(a):.1f} L{cx+(r-36)*math.cos(a):.1f} {y+(r-36)*math.sin(a):.1f}" stroke="{L}" stroke-width="1.4"/>'
    t=y-r
    o+=f'<path d="M{x+60} {t-20} L{x+wb/2-10} {t+190} L{x+wb-90} {t-60} L{x+150} {t-60} L{x+wb/2-10} {t+190} M{x+150} {t-60} L{x+136} {t-110} M{x+wb-90} {t-60} L{x+wb-54} {t+40}" stroke-width="0"/>'
    bb=(x+wb/2,y+20); st=(x+wb/2-70,t-50); hd=(x+wb-118,t-60)
    o+=f'<path d="M{bb[0]} {bb[1]} L{st[0]} {st[1]} L{hd[0]} {hd[1]} Z" stroke-width="5"/><path d="M{st[0]} {st[1]} L{x+r*.52} {y-r*.86} M{bb[0]} {bb[1]} L{x+r+2} {y+6} M{hd[0]} {hd[1]} L{x+wb-r*.5} {y-r*.87}" stroke-width="5"/>'
    o+=f'<path d="M{st[0]} {st[1]} l-14 -46 M{st[0]-58} {st[1]-50} q50 -14 92 4" stroke-width="6"/><path d="M{hd[0]} {hd[1]} l-14 -44 l52 -8 q34 4 26 34 q-8 18 -30 14" stroke-width="5"/>'
    o+=f'<circle cx="{bb[0]}" cy="{bb[1]}" r="26" fill="#fff" stroke-width="4"/><path d="M{bb[0]} {bb[1]} l22 44 m-16 6 h34" stroke-width="4"/>'
    return o
def surfer(x,y,s=1,rot=-14):
    # crouched surfer on a board (figure as solid gold strokes)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-120 0 Q0 26 130 -14 Q20 -6 -120 0 Z" fill="#fff" stroke-width="3"/><path d="M-44 4 L-30 -44 L8 -52 M52 0 L36 -40 L6 -54" stroke-width="13"/><path d="M6 -54 L22 -108" stroke-width="18"/><path d="M20 -102 L74 -86 M18 -100 L-42 -112" stroke-width="9"/><circle cx="34" cy="-136" r="15" fill="{G}"/></g>'
def big_wave(w=1080,h=640):
    o=''
    P=lambda k:f'M{-30+k*6} {h-20-k*4} C{190+k*14} {h-50-k*2} {300+k*16} {470+k*6} {340+k*15} {330+k*9} C{380+k*12} {170+k*13} {540+k*4} {70+k*17} {680-k*6} {120+k*14} C{800-k*16} {165+k*10} {820-k*22} {290+k*2} {730-k*12} {330-k*2}'
    o+=f'<path d="{P(0)} C745 270 690 226 620 250 C520 288 530 450 650 520 C780 590 930 590 {w+30} 570 V{h+10} H-30 Z" fill="#FDFAF3" stroke-width="3.4"/>'
    for k in range(1,6): o+=f'<path d="{P(k*1.6)}" stroke="{L}" stroke-width="1.8"/>'
    for (x,y,r) in ((760,356,8),(786,322,5),(812,350,4),(744,392,5),(800,286,6),(780,392,3)): o+=f'<circle cx="{x}" cy="{y}" r="{r}"/>'
    for k in range(3): o+=f'<path d="M{620+k*50} {h-70+k*22} q90 26 190 8 t{200-k*30} 4" stroke="{L}"/>'
    return o
def susp_bridge(x0,x1,y,hh=170):
    a=x0+(x1-x0)*.27; b=x0+(x1-x0)*.73; o=f'<path d="M{x0} {y} H{x1}" stroke-width="3"/><path d="M{x0} {y+9} H{x1}" stroke="{L}"/>'
    for p in (a,b): o+=f'<path d="M{p-7} {y+46} L{p-4} {y-hh} H{p+4} L{p+7} {y+46}" fill="#fff"/>'
    o+=f'<path d="M{x0} {y} Q{(x0+a)/2} {y-hh*.3} {a} {y-hh} Q{(a+b)/2} {y+hh*.82} {b} {y-hh} Q{(x1+b)/2} {y-hh*.3} {x1} {y}"/>'
    n=13
    for i in range(1,n):
        t=i/n; yy=(1-t)**2*(y-hh)+2*t*(1-t)*(y+hh*.82)+t*t*(y-hh); xx=a+(b-a)*t; o+=f'<path d="M{xx:.1f} {yy:.1f} V{y}" stroke="{L}" stroke-width="1.3"/>'
    return o
def surfboard(cx,y,w,h,fill='#fff',stripe=True):
    a=w/2; o=f'<path d="M{cx} {y} C{cx+a*.9} {y+h*.16} {cx+a} {y+h*.38} {cx+a} {y+h*.58} C{cx+a} {y+h*.8} {cx+a*.6} {y+h*.95} {cx+a*.34} {y+h} Q{cx} {y+h*.975} {cx-a*.34} {y+h} C{cx-a*.6} {y+h*.95} {cx-a} {y+h*.8} {cx-a} {y+h*.58} C{cx-a} {y+h*.38} {cx-a*.9} {y+h*.16} {cx} {y} Z" fill="{fill}" stroke-width="2.6"/>'
    if stripe: o+=f'<path d="M{cx} {y+18} V{y+h*.2} M{cx} {y+h*.8} V{y+h*.95}" stroke="{L}"/>'
    return o
def snow_globe(cx,cy,r=360):
    # glass globe on a base with the skyline + palms inside
    b=cy+r*.55; hw=(r*r-(b-cy)**2)**.5
    o=DEFS+f'<clipPath id="sgc"><circle cx="{cx}" cy="{cy}" r="{r-8}"/></clipPath><g clip-path="url(#sgc)">'+sun(cx+r*.35,cy-r*.1,r*.6)+etihad(cx-r*.25,b,1.25)+tower(cx-r*.62,b,60,230)+tower(cx-r*.44,b,50,310,1)+tower(cx+r*.5,b,56,250)+palm(cx-r*.7,b,120)+palm(cx+r*.74,b,130,-1)
    o+=f'<path d="M{cx-r} {b} Q{cx} {b-26} {cx+r} {b} V{cy+r} H{cx-r} Z" fill="#FBF5E6"/><path d="M{cx-r*.6} {b+50} q80 -20 170 0 t170 0 t150 0" stroke="{L}"/></g>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="4"/><path d="M{cx-r*.8} {cy-r*.28} Q{cx-r*.66} {cy-r*.68} {cx-r*.3} {cy-r*.82}" stroke="{L}" stroke-width="5"/>'
    y=cy+r*.9; o+=f'<path d="M{cx-r*.5} {y} H{cx+r*.5} L{cx+r*.62} {y+110} H{cx-r*.62} Z" fill="#fff" stroke-width="3"/><path d="M{cx-r*.68} {y+110} H{cx+r*.68} V{y+140} H{cx-r*.68} Z" fill="{G}"/>'
    return o
def first_aid(x,y,w,h):
    return f'<path d="M{x+w*.34} {y} V{y-56} Q{x+w*.34} {y-90} {x+w*.4} {y-90} H{x+w*.6} Q{x+w*.66} {y-90} {x+w*.66} {y-56} V{y}" stroke-width="10"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#fff" stroke-width="4"/><rect x="{x+20}" y="{y+20}" width="{w-40}" height="{h-40}" rx="32" stroke="{L}"/><rect x="{x+90}" y="{y-14}" width="70" height="40" rx="6" fill="{G}"/><rect x="{x+w-160}" y="{y-14}" width="70" height="40" rx="6" fill="{G}"/>'
def catchment(cx,cy,r=330):
    # service pin in the middle of dashed rings with small homes around
    import math
    o=''
    for k,f in ((1,'#fff'),(.68,'#FDFAF3'),(.36,'#FBF5E6')): o+=f'<circle cx="{cx}" cy="{cy}" r="{r*k}" fill="{f}" stroke-dasharray="10 9"/>'
    for a,k in ((25,.84),(95,.84),(160,.82),(215,.84),(285,.84),(335,.85),(60,.52),(190,.52),(310,.52)):
        x=cx+r*k*math.cos(math.radians(a)); y=cy+r*k*math.sin(math.radians(a))
        o+=f'<path d="M{x-24:.0f} {y+18:.0f} V{y-8:.0f} L{x:.0f} {y-30:.0f} L{x+24:.0f} {y-8:.0f} V{y+18:.0f} Z" fill="#fff"/><path d="M{x-6:.0f} {y+18:.0f} v-16 h12 v16" stroke="{L}"/>'
    o+=f'<path d="M{cx} {cy+40} C{cx-70} {cy-30} {cx-62} {cy-110} {cx} {cy-110} C{cx+62} {cy-110} {cx+70} {cy-30} {cx} {cy+40} Z" fill="{G}"/>'+plus(cx,cy-52,26,9,'#fff',0,'none')
    return o

# ---- Added 22 Dec 2026 ----
def robot(x,y,s=1,face='#fff'):
    # friendly service robot; x,y = bottom centre (wheels on ground)
    w=150*s; h=170*s
    bx=x-w/2; by=y-26*s-h
    o=f'<circle cx="{x-w*0.3}" cy="{y-14*s}" r="{14*s}" fill="#fff"/><circle cx="{x+w*0.3}" cy="{y-14*s}" r="{14*s}" fill="#fff"/>'
    o+=f'<rect x="{bx}" y="{by}" width="{w}" height="{h}" rx="{30*s}" fill="#fff" stroke-width="2.6"/>'
    o+=f'<path d="M{bx+18*s} {by+h-40*s} H{bx+w-18*s}" stroke="{L}"/>'
    hw=120*s; hh=86*s; hx=x-hw/2; hy=by-hh-10*s
    o+=f'<path d="M{x} {by} V{by-10*s}" stroke-width="3"/>'
    o+=f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" rx="{24*s}" fill="#fff" stroke-width="2.6"/>'
    o+=f'<rect x="{hx+14*s}" y="{hy+14*s}" width="{hw-28*s}" height="{hh-28*s}" rx="{14*s}" fill="{face}" stroke="{L}"/>'
    o+=f'<circle cx="{x-22*s}" cy="{hy+hh*0.45}" r="{7*s}" fill="{G}" stroke="none"/><circle cx="{x+22*s}" cy="{hy+hh*0.45}" r="{7*s}" fill="{G}" stroke="none"/>'
    o+=f'<path d="M{x-14*s} {hy+hh*0.66} q{14*s} {10*s} {28*s} 0"/>'
    o+=f'<path d="M{x} {hy} V{hy-28*s}"/><circle cx="{x}" cy="{hy-36*s}" r="{8*s}" fill="{G}" stroke="none"/>'
    o+=f'<circle cx="{x}" cy="{by+h*0.38}" r="{22*s}" stroke="{L}"/><circle cx="{x}" cy="{by+h*0.38}" r="{8*s}" fill="#F3E7CC" stroke="none"/>'
    return o

def robot_arm(x,y,s=1,side=1,tool='brush'):
    # arm from robot side point (x,y); side=1 right, -1 left
    ex=x+side*60*s; ey=y+40*s; tx=ex+side*30*s; ty=ey+70*s
    o=f'<path d="M{x} {y} L{ex} {ey} L{tx} {ty}" stroke-width="{5*s}"/><circle cx="{ex}" cy="{ey}" r="{6*s}" fill="#fff"/>'
    if tool=='brush':
        o+=f'<rect x="{tx-28*s}" y="{ty}" width="{56*s}" height="{14*s}" rx="{4*s}" fill="#fff"/>'+''.join(f'<path d="M{tx-22*s+k*11*s} {ty+14*s} v{16*s}" stroke="{L}"/>' for k in range(5))
    else:
        o+=f'<rect x="{tx-34*s}" y="{ty-6*s}" width="{68*s}" height="{54*s}" fill="#FBF5E6"/><path d="M{tx-34*s} {ty+12*s} H{tx+34*s} M{tx} {ty-6*s} V{ty+48*s}" stroke="{L}"/>'
    return o

def birds(x,y,n=3,s=1):
    o=''
    for i in range(n):
        bx=x+i*46*s; by=y+(i%2)*18*s-(i//2)*8*s; k=s*(1-0.12*i)
        o+=f'<path d="M{bx-16*k} {by} q{8*k} {-10*k} {16*k} 0 q{8*k} {-10*k} {16*k} 0" stroke-width="2"/>'
    return o

def robot_scene(w=1080,h=520):
    # residential tower + mall arch, sweeping robot + delivery robot on a promenade
    g=h-70
    b=DEFS+sun(w*0.7,g-250,220)
    b+=midrise(w*0.06,g,230,330,4)+tower(w*0.32,g,96,380,1)+tower(w*0.42,g,70,260)
    b+=f'<path d="M{w*0.76} {g} V{g-150} A{w*0.11} {w*0.11} 0 0 1 {w*0.98} {g-150} V{g}" fill="#fff" stroke="{L}"/><path d="M{w*0.81} {g} V{g-140} A{w*0.06} {w*0.06} 0 0 1 {w*0.93} {g-140} V{g}" stroke="{L}"/>'
    b+=palm(w*0.55,g,150,1)+palm(w*0.73,g,120,-1)+birds(w*0.6,g-330,3,1)
    b+=f'<path d="M20 {g} H{w-20}"/><path d="M60 {g+24} H{w-60}" stroke="{L}" stroke-dasharray="26 18"/>'
    b+=robot(w*0.36,g,0.95)+robot_arm(w*0.36+70,g-120,0.95,1,'brush')
    b+=''.join(f'<path d="M{w*0.36+150+k*26} {g-8} q8 -10 16 0" stroke="{L}"/>' for k in range(3))
    b+=robot(w*0.66,g,0.7)+robot_arm(w*0.66-52,g-92,0.7,-1,'box')
    return b

def toolbox(x,y,w=520,h=260):
    # x,y = top-left of box body
    o=f'<path d="M{x+w*0.32} {y} V{y-60} H{x+w*0.68} V{y}" stroke-width="6"/><path d="M{x+w*0.32+14} {y} V{y-46} H{x+w*0.68-14} V{y}" stroke="{L}"/>'
    o+=f'<path d="M{x-10} {y} H{x+w+10} L{x+w} {y+70} H{x} Z" fill="#FBF5E6" stroke-width="2.6"/>'
    o+=f'<rect x="{x}" y="{y+70}" width="{w}" height="{h-70}" rx="8" fill="#fff" stroke-width="2.6"/>'
    o+=f'<rect x="{x+w/2-34}" y="{y+56}" width="68" height="30" rx="6" fill="{G}" stroke="none"/>'
    return o

def wrench(x,y,l=300,rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x} {y-14} H{x+l-60} M{x} {y+14} H{x+l-60}" stroke-width="2.6"/>'
            f'<path d="M{x+l-60} {y-14} q20 -40 60 -36 l-26 30 l8 22 l22 8 l30 -26 q4 40 -36 60 q-30 6 -58 -16" fill="#fff" stroke-width="2.6"/>'
            f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="9" stroke="{L}"/></g>')

def horizon_sunrise(w=1080,h=700):
    # sea horizon at dawn: half sun with rays, Corniche low skyline, dhow and gulls
    g=h*0.62
    b=DEFS+sun(w/2,g,h*0.55)
    b+=f'<path d="M{w/2-150} {g} A150 150 0 0 1 {w/2+150} {g}" fill="#FBF5E6" stroke-width="2.6"/>'
    for i in range(13):
        import math
        a=math.pi*(i/12); r1=185; r2=250 if i%2==0 else 220
        b+=f'<path d="M{w/2-r1*math.cos(a)} {g-r1*math.sin(a)} L{w/2-r2*math.cos(a)} {g-r2*math.sin(a)}" stroke="{L if i%2 else G}"/>'
    xs=[(40,60,90),(110,46,140),(165,70,110),(800,60,120),(870,80,170),(960,56,100)]
    for bx,bw,bh in xs:
        b+=f'<rect x="{bx}" y="{g-bh}" width="{bw}" height="{bh}" fill="#fff" stroke="{L}" stroke-width="1.6"/>'
    b+=f'<path d="M20 {g} H{w-20}" stroke-width="2.4"/>'+water(g+30,w,4,18)
    b+=dhow(w*0.66,g+70,0.9) if 'dhow' in globals() else ''
    b+=birds(w*0.2,g-300,3,1.2)+birds(w*0.72,g-380,2,0.9)
    return b

# ---- added 23 Dec 2026 ----
def shovel(x,y,l=520,rot=-20):
    # spade standing in a mound of soil (groundbreaking); x,y = blade tip
    s=f'<g transform="rotate({rot} {x} {y})">'
    s+=f'<path d="M{x-48} {y-150} L{x+48} {y-150} L{x+44} {y-40} Q{x} {y+10} {x-44} {y-40} Z" fill="#fff" stroke-width="2.6"/>'
    s+=f'<path d="M{x-30} {y-120} L{x-28} {y-50}" stroke="{L}" stroke-width="1.4"/>'
    s+=f'<path d="M{x-8} {y-150} L{x-8} {y-l} M{x+8} {y-150} L{x+8} {y-l}" stroke-width="2.4"/>'
    s+=f'<path d="M{x-40} {y-l} L{x+40} {y-l} Q{x+44} {y-l-46} {x} {y-l-50} Q{x-44} {y-l-46} {x-40} {y-l}" fill="#fff" stroke-width="2.4"/>'
    s+=f'<path d="M{x-10} {y-l-28} L{x+10} {y-l-28}" stroke="{L}"/>'
    s+='</g>'
    return s

def soil_mound(cx,y,w=420,h=70):
    out=f'<path d="M{cx-w/2} {y} Q{cx-w/4} {y-h} {cx} {y-h*0.9} Q{cx+w/4} {y-h} {cx+w/2} {y} Z" fill="#FBF5E6" stroke-width="2.2"/>'
    for dx,dy in [(-120,-18),(-60,-34),(10,-28),(80,-36),(140,-16),(-20,-48)]:
        out+=f'<circle cx="{cx+dx}" cy="{y+dy}" r="3" fill="{L}" stroke="none"/>'
    return out

def hard_hat(cx,y,w=360):
    # safety helmet, y = brim bottom
    h=w*0.5
    out=f'<path d="M{cx-w/2-30} {y} L{cx+w/2+30} {y} L{cx+w/2+30} {y-18} L{cx-w/2-30} {y-18} Z" fill="#fff" stroke-width="2.6"/>'
    out+=f'<path d="M{cx-w/2} {y-18} Q{cx-w/2} {y-18-h} {cx} {y-18-h} Q{cx+w/2} {y-18-h} {cx+w/2} {y-18}" fill="#fff" stroke-width="2.6"/>'
    out+=f'<path d="M{cx-w*0.12} {y-18-h+4} L{cx-w*0.12} {y-18} M{cx+w*0.12} {y-18-h+4} L{cx+w*0.12} {y-18}" stroke="{L}" stroke-width="2"/>'
    out+=f'<path d="M{cx-w*0.12} {y-18-h+4} Q{cx} {y-24-h} {cx+w*0.12} {y-18-h+4}" />'
    return out

def resort_tower(x,y,w,h,curve=1):
    # slim residential tower with curved balcony bands
    out=f'<path d="M{x} {y} L{x} {y-h+30} Q{x} {y-h} {x+w/2} {y-h} Q{x+w} {y-h} {x+w} {y-h+30} L{x+w} {y}" fill="#fff" stroke-width="2.2"/>'
    k=0; yy=y-26
    while yy>y-h+46:
        out+=f'<path d="M{x-6} {yy} Q{x+w/2} {yy+(6*curve)} {x+w+6} {yy}" stroke="{L if k%2 else G}" stroke-width="{1.2 if k%2 else 1.6}"/>'
        yy-=26; k+=1
    return out

def beach_resort_scene(w=1080,h=560,crane_on=True):
    # impression: three waterfront towers, beach club pavilion, infinity pool edge, palms, parasols, sea
    g=h-150
    b=DEFS+sun(w*0.78,g-300,150)
    b+=resort_tower(w*0.24,g,120,330,1)+resort_tower(w*0.40,g,130,400,-1)+resort_tower(w*0.57,g,120,300,1)
    if crane_on: b+=crane(w*0.73,g,380,190)
    # beach club pavilion with wavy roof
    px=w*0.06
    b+=f'<path d="M{px} {g} L{px} {g-70} M{px+170} {g} L{px+170} {g-70}"/><path d="M{px-20} {g-70} q50 -40 105 0 t105 0" fill="#fff" stroke-width="2.4"/>'
    # infinity pool edge
    b+=f'<path d="M{w*0.22} {g+8} H{w*0.70}" stroke-width="3"/><path d="M{w*0.24} {g+22} q14 -5 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0" stroke="{L}" stroke-width="1.4"/>'
    b+=palm(w*0.20,g,150,1)+palm(w*0.75,g,130,-1)+palm(w*0.90,g,170,1)
    b+=f'<path d="M20 {g} H{w-20}" stroke-width="2.2"/>'
    # sand + parasols + loungers
    b+=f'<path d="M20 {g+60} Q{w*0.3} {g+40} {w*0.55} {g+58} T{w-20} {g+52}" stroke="{L}" stroke-width="1.6"/>'
    b+=umbrella(w*0.12,g+56,100,52)+lounger(w*0.15,g+56,0.7)+umbrella(w*0.84,g+56,100,52)+lounger(w*0.62,g+56,0.7)
    b+=water(g+90,w,3,18)+dhow(w*0.40,g+128,0.7)
    return b

def sofa(x,y,w=520,h=200):
    # three-seat sofa line art, x,y = bottom-left of feet
    out=f'<path d="M{x+20} {y} L{x+20} {y-20} M{x+w-20} {y} L{x+w-20} {y-20}" stroke-width="2.4"/>'
    out+=f'<rect x="{x}" y="{y-h*0.55}" width="{w}" height="{h*0.35}" rx="16" fill="#fff" stroke-width="2.4"/>'
    out+=f'<path d="M{x+40} {y-h*0.55} L{x+40} {y-h} Q{x+40} {y-h-14} {x+56} {y-h-14} L{x+w-56} {y-h-14} Q{x+w-40} {y-h-14} {x+w-40} {y-h} L{x+w-40} {y-h*0.55}" fill="#fff" stroke-width="2.4"/>'
    for k in (1,2): out+=f'<path d="M{x+40+(w-80)*k/3} {y-h-10} L{x+40+(w-80)*k/3} {y-h*0.55}" stroke="{L}" stroke-width="1.4"/>'
    out+=f'<rect x="{x-14}" y="{y-h*0.85}" width="54" height="{h*0.65}" rx="22" fill="#fff" stroke-width="2.4"/><rect x="{x+w-40}" y="{y-h*0.85}" width="54" height="{h*0.65}" rx="22" fill="#fff" stroke-width="2.4"/>'
    out+=f'<rect x="{x+70}" y="{y-h*0.98}" width="80" height="62" rx="12" fill="#FBF5E6" stroke-width="1.8" transform="rotate(-8 {x+110} {y-h*0.7})"/>'
    return out

def floor_lamp(x,y,h=420):
    out=f'<path d="M{x} {y} L{x} {y-h} M{x-46} {y} L{x+46} {y}" stroke-width="2.4"/>'
    out+=f'<path d="M{x-70} {y-h+40} L{x-44} {y-h-70} L{x+44} {y-h-70} L{x+70} {y-h+40} Z" fill="#fff" stroke-width="2.4"/>'
    out+=f'<path d="M{x-56} {y-h+10} L{x+56} {y-h+10}" stroke="{L}" stroke-width="1.4"/>'
    return out

def side_table(x,y,w=150,h=150):
    out=f'<path d="M{x} {y-h} L{x+w} {y-h} M{x+16} {y-h} L{x+10} {y} M{x+w-16} {y-h} L{x+w-10} {y} M{x+14} {y-h*0.45} L{x+w-14} {y-h*0.45}" stroke-width="2.4"/>'
    out+=f'<path d="M{x+w/2-26} {y-h} L{x+w/2-20} {y-h-50} L{x+w/2+20} {y-h-50} L{x+w/2+26} {y-h} Z" fill="#fff"/><path d="M{x+w/2} {y-h-50} q-30 -40 -10 -80 M{x+w/2} {y-h-50} q24 -30 34 -64 M{x+w/2} {y-h-50} q2 -46 -2 -96" stroke="{L}" stroke-width="1.6"/>'
    return out

def furnished_scene(w=900,h=520):
    y=h-40
    b=f'<path d="M30 {y} H{w-30}"/>'
    b+=picture_frame(w*0.30,40,300,190,nail=True) if 'picture_frame' in globals() else ''
    b+=floor_lamp(w*0.12,y,330)+sofa(w*0.22,y,w*0.52,210)+side_table(w*0.80,y,130,140)
    b+=f'<path d="M{w*0.18} {y+16} H{w*0.82}" stroke="{L}" stroke-width="1.4"/>'
    return b

def porthole_sea(cx,cy,r=360):
    # round window frame with sun, sea, dhow and gulls inside
    import math
    b=DEFS+f'<clipPath id="ph{int(cx)}"><circle cx="{cx}" cy="{cy}" r="{r-28}"/></clipPath>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r-28}" stroke-width="2"/>'
    for i in range(12):
        a=2*math.pi*i/12
        b+=f'<circle cx="{cx+(r-14)*math.cos(a)}" cy="{cy+(r-14)*math.sin(a)}" r="5" fill="{L}" stroke="none"/>'
    g=cy+60
    inner=sun(cx,g,240)+f'<path d="M{cx-110} {g} A110 110 0 0 1 {cx+110} {g}" fill="#FBF5E6" stroke-width="2.6"/>'
    inner+=f'<path d="M{cx-r} {g} H{cx+r}" stroke-width="2.4"/>'
    for i in range(5):
        yy=g+30+i*34; inner+=f'<path d="M{cx-r+40+i*20} {yy} q14 -6 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0" stroke="{L}" stroke-width="1.5"/>'
    inner+=dhow(cx+90,g+120,0.8)+birds(cx-200,g-210,3,1.1)
    inner+=resort_tower(cx-300,g,60,150)+resort_tower(cx-230,g,64,190,-1)+resort_tower(cx-160,g,58,130)
    b+=f'<g clip-path="url(#ph{int(cx)})">{inner}</g>'
    return b

# ---- added 24 Dec 2026 ----
def loan_house(x,y,w,h,pct=0.8,roof=None,hid='lh'):
    """House outline (x,y = bottom-left). Body split vertically: left pct hatched (bank), rest solid gold (you)."""
    roof=roof or int(h*0.45)
    bx=x+w*pct
    s=(f'<defs><pattern id="{hid}" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
       f'<path d="M0 0 V16" stroke="{L}" stroke-width="5"/></pattern>'
       f'<clipPath id="{hid}c"><path d="M{x} {y} V{y-h} L{x+w/2} {y-h-roof} L{x+w} {y-h} V{y} Z"/></clipPath></defs>')
    s+=f'<g clip-path="url(#{hid}c)"><rect x="{x}" y="{y-h-roof}" width="{w*pct}" height="{h+roof}" fill="url(#{hid})" stroke="none"/>'
    s+=f'<rect x="{bx}" y="{y-h-roof}" width="{w*(1-pct)}" height="{h+roof}" fill="{G}" stroke="none"/></g>'
    s+=f'<path d="M{x} {y} V{y-h} L{x+w/2} {y-h-roof} L{x+w} {y-h} V{y} Z" stroke-width="3"/>'
    s+=f'<path d="M{bx} {y-h-roof*(1-abs(bx-x-w/2)/(w/2))+2} V{y}" stroke="#fff" stroke-width="5"/>'
    # chimney + door
    cx=x+w*0.74
    s+=f'<path d="M{cx} {y-h-roof*0.52} V{y-h-roof*0.85} H{cx+w*0.09} V{y-h-roof*0.34}" stroke-width="3"/>'
    s+=f'<path d="M{x-40} {y} H{x+w+40}" stroke-width="3"/>'
    return s

def hourglass(cx,top,h=520,w=300):
    s=f'<path d="M{cx-w/2-20} {top} H{cx+w/2+20} M{cx-w/2-20} {top+h} H{cx+w/2+20}" stroke-width="6"/>'
    s+=f'<path d="M{cx-w/2-20} {top-14} H{cx+w/2+20} M{cx-w/2-20} {top+h+14} H{cx+w/2+20}" stroke-width="2"/>'
    for sx in (-1,1):
        s+=f'<path d="M{cx+sx*(w/2+8)} {top} V{top+h}" stroke="{L}" stroke-width="5"/>'
    m=top+h/2
    s+=(f'<path d="M{cx-w/2} {top+10} C{cx-w/2} {m-90} {cx-18} {m-40} {cx-14} {m} C{cx-18} {m+40} {cx-w/2} {m+90} {cx-w/2} {top+h-10} '
        f'H{cx+w/2} C{cx+w/2} {m+90} {cx+18} {m+40} {cx+14} {m} C{cx+18} {m-40} {cx+w/2} {m-90} {cx+w/2} {top+10} Z" stroke-width="3"/>')
    # sand top (small) and bottom (pile) + stream
    s+=f'<path d="M{cx-w*0.30} {m-120} C{cx-w*0.2} {m-60} {cx-20} {m-30} {cx} {m-8} C{cx+20} {m-30} {cx+w*0.2} {m-60} {cx+w*0.30} {m-120} Z" fill="{G}" stroke="none"/>'
    s+=f'<path d="M{cx} {m} V{top+h-110}" stroke="{G}" stroke-width="3" stroke-dasharray="4 7"/>'
    s+=f'<path d="M{cx-w/2+6} {top+h-10} C{cx-w*0.35} {top+h-70} {cx-40} {top+h-110} {cx} {top+h-112} C{cx+40} {top+h-110} {cx+w*0.35} {top+h-70} {cx+w/2-6} {top+h-10} Z" fill="{G}" stroke="none"/>'
    return s

def newspaper(x,y,w,h,rot=0,cols=3):
    """Folded newspaper, x,y top-left. Headline bars + column lines."""
    s=f'<g transform="rotate({rot} {x+w/2} {y+h/2})">'
    s+=f'<rect x="{x+14}" y="{y+14}" width="{w}" height="{h}" fill="#F7F0E1" stroke="{L}"/>'
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke-width="2.4"/>'
    s+=f'<path d="M{x+24} {y+30} H{x+w-24}" stroke-width="2"/><rect x="{x+w*0.22}" y="{y+42}" width="{w*0.56}" height="{h*0.07}" fill="{G}" stroke="none"/>'
    s+=f'<path d="M{x+24} {y+56+h*0.07} H{x+w-24} M{x+24} {y+62+h*0.07} H{x+w-24}" stroke-width="1.2"/>'
    s+=f'<rect x="{x+24}" y="{y+80+h*0.07}" width="{w*0.9-24}" height="{h*0.055}" fill="#111" stroke="none" opacity=".85"/>'
    top=y+100+h*0.13; cw=(w-48-(cols-1)*16)/cols
    for c in range(cols):
        cx=x+24+c*(cw+16)
        if c==0:
            s+=f'<rect x="{cx}" y="{top}" width="{cw}" height="{h*0.22}" stroke="{G}" stroke-width="1.6"/>'
            s+=f'<path d="M{cx+10} {top+h*0.2} L{cx+cw*0.35} {top+h*0.1} L{cx+cw*0.55} {top+h*0.16} L{cx+cw*0.8} {top+h*0.06} L{cx+cw-10} {top+h*0.2}" stroke-width="1.6"/>'
            ly=top+h*0.26
        else: ly=top
        while ly<y+h-28:
            ww=cw if (int(ly)//17)%5 else cw*0.6
            s+=f'<path d="M{cx} {ly} H{cx+ww}" stroke="{L}" stroke-width="3"/>'; ly+=17
    s+=f'<path d="M{x+w/2} {y} V{y+h}" stroke="{L}" stroke-width="1" stroke-dasharray="3 6"/></g>'
    return s

def bank_card(x,y,w=720,h=450,r=34):
    s=f'<rect x="{x+18}" y="{y+22}" width="{w}" height="{h}" rx="{r}" fill="#F7F0E1" stroke="{L}"/>'
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#fff" stroke-width="3"/>'
    cx,cy,cw,ch=x+70,y+130,110,84
    s+=f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{G}" stroke="none"/>'
    s+=f'<path d="M{cx} {cy+28} H{cx+36} M{cx} {cy+56} H{cx+36} M{cx+cw} {cy+28} H{cx+cw-36} M{cx+cw} {cy+56} H{cx+cw-36} M{cx+36} {cy} V{cy+ch} M{cx+cw-36} {cy} V{cy+ch}" stroke="#fff" stroke-width="2.4"/>'
    # contactless waves
    for i in range(3):
        rr=22+i*18
        s+=f'<path d="M{x+w-110+i*14} {y+150-rr*0.8} A{rr} {rr} 0 0 1 {x+w-110+i*14} {y+150+rr*0.8}" stroke-width="2.6"/>'
    s+=f'<circle cx="{x+w-120}" cy="{y+h-80}" r="34" fill="{L}" stroke="none"/><circle cx="{x+w-80}" cy="{y+h-80}" r="34" stroke-width="2.6"/>'
    return s

def laptop(x,y,w=820,h=520):
    """Laptop, x,y = top-left of the screen. Screen inner area inset 26."""
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="#fff" stroke-width="3"/>'
    s+=f'<rect x="{x+26}" y="{y+26}" width="{w-52}" height="{h-52}" rx="8" stroke="{L}" stroke-width="2"/>'
    s+=f'<circle cx="{x+w/2}" cy="{y+13}" r="4" fill="{G}" stroke="none"/>'
    by=y+h
    s+=f'<path d="M{x-80} {by+10} H{x+w+80} L{x+w+40} {by+48} H{x-40} Z" fill="#fff" stroke-width="3"/>'
    s+=f'<path d="M{x+w/2-70} {by+10} V{by+20} H{x+w/2+70} V{by+10}" stroke-width="2.4"/>'
    return s

def falcon(cx,cy,s=1,flip=False):
    """Gliding falcon seen from below, line art. s=1 → wingspan ~420."""
    k=-1 if flip else 1
    def P(px,py): return f'{cx+k*px*s} {cy+py*s}'
    b=(f'<path d="M{P(0,-62)} C{P(14,-60)} {P(22,-40)} {P(20,-20)} L{P(70,-34)} C{P(130,-50)} {P(180,-44)} {P(212,-28)} '
       f'L{P(196,-18)} L{P(206,-8)} L{P(186,-2)} L{P(192,8)} L{P(166,10)} C{P(110,14)} {P(50,18)} {P(20,22)} '
       f'L{P(30,78)} L{P(12,70)} L{P(0,84)} L{P(-12,70)} L{P(-30,78)} L{P(-20,22)} '
       f'C{P(-50,18)} {P(-110,14)} {P(-166,10)} L{P(-192,8)} L{P(-186,-2)} L{P(-206,-8)} L{P(-196,-18)} L{P(-212,-28)} '
       f'C{P(-180,-44)} {P(-130,-50)} {P(-70,-34)} L{P(-20,-20)} C{P(-22,-40)} {P(-14,-60)} {P(0,-62)} Z" fill="#fff" stroke-width="{2.6}"/>')
    for i in range(4):
        b+=f'<path d="M{P(40+i*36,-26+i*1)} L{P(52+i*36,12-i*1)}" stroke="{L}" stroke-width="1.6"/>'
        b+=f'<path d="M{P(-40-i*36,-26+i*1)} L{P(-52-i*36,12-i*1)}" stroke="{L}" stroke-width="1.6"/>'
    b+=f'<path d="M{P(-6,-50)} Q{P(0,-46)} {P(6,-50)}" stroke-width="2"/>'
    b+=f'<path d="M{P(-12,24)} L{P(0,30)} L{P(12,24)} M{P(-8,40)} L{P(0,46)} L{P(8,40)} M{P(-6,56)} L{P(0,60)} L{P(6,56)}" stroke="{L}" stroke-width="1.6"/>'
    return b

# ---- added 25 Dec 2026 ----
def family_plots(x,y,w,h,areas=(900,720,720),street=True,trees=True):
    # TOP VIEW of three ADJACENT plots (father's plot bigger), each with its own villa roof (hipped), own gate and garden; shared street below.
    tot=sum(areas); out=''; xs=[]; cx=x
    for i,a in enumerate(areas):
        pw=w*a/tot; xs.append((cx,pw))
        out+=f'<rect x="{cx}" y="{y}" width="{pw}" height="{h}" fill="{"#F6EEDB" if i==0 else "#FBF7EE"}" stroke-width="3"/>'
        fw,fh=pw*0.58,h*0.46; fx,fy=cx+(pw-fw)/2,y+h*0.14
        out+=f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#fff" stroke-width="2.6"/>'
        r=min(fw,fh)*0.42
        out+=f'<path d="M{fx} {fy} L{fx+r} {fy+fh/2} L{fx+fw-r} {fy+fh/2} L{fx+fw} {fy} M{fx} {fy+fh} L{fx+r} {fy+fh/2} M{fx+fw-r} {fy+fh/2} L{fx+fw} {fy+fh}" stroke="{L}" stroke-width="1.8"/>'
        gx=cx+pw*0.42; gw=pw*0.16
        out+=f'<path d="M{gx} {y+h} L{gx+gw} {y+h}" stroke="#fff" stroke-width="7"/><path d="M{gx} {y+h-14} V{y+h+14} M{gx+gw} {y+h-14} V{y+h+14}" stroke-width="3"/>'
        out+=f'<path d="M{gx+gw/2} {y+h} V{fy+fh}" stroke="{L}" stroke-width="1.4" stroke-dasharray="5 6"/>'
        if trees:
            for tx in (cx+pw*0.16,cx+pw*0.84):
                out+=f'<circle cx="{tx}" cy="{y+h*0.8}" r="{min(pw*0.08,22)}" stroke="{L}" stroke-width="1.8"/><circle cx="{tx}" cy="{y+h*0.8}" r="4" fill="{L}" stroke="none"/>'
        cx+=pw
    if street:
        out+=f'<path d="M{x-50} {y+h+40} H{x+w+50} M{x-50} {y+h+110} H{x+w+50}" stroke-width="2"/>'
        k=x-30
        while k<x+w+30: out+=f'<path d="M{k} {y+h+75} h34" stroke="{L}" stroke-width="3"/>'; k+=70
    return out

def family_houses(x,y,s=1):
    # FRONT VIEW: one bigger house (father) flanked by two smaller houses (sons), touching plots; y = ground line
    def hs(hx,w,hh,roof):
        o=f'<rect x="{hx}" y="{y-hh}" width="{w}" height="{hh}" fill="#fff" stroke-width="2.6"/>'
        o+=f'<path d="M{hx-14*s} {y-hh} L{hx+w/2} {y-hh-roof} L{hx+w+14*s} {y-hh}" fill="#fff" stroke-width="2.6"/>'
        dw=w*0.22; o+=f'<path d="M{hx+w/2-dw/2} {y} V{y-hh*0.48} a{dw/2} {dw/2} 0 0 1 {dw} 0 V{y}" stroke-width="2.2"/>'
        for wx in (hx+w*0.12,hx+w*0.7): o+=f'<rect x="{wx}" y="{y-hh*0.78}" width="{w*0.18}" height="{w*0.18}" stroke="{L}" stroke-width="1.8"/>'
        return o
    out=hs(x,200*s,150*s,70*s)+hs(x+480*s,200*s,150*s,70*s)+hs(x+220*s,240*s,210*s,95*s)
    out+=f'<path d="M{x-60*s} {y} H{x+740*s}" stroke-width="2"/><path d="M{x-30*s} {y+18*s} H{x+710*s}" stroke="{L}" stroke-width="1.6"/>'
    out+=palm(x-40*s,y,130*s,s*0.8)+palm(x+720*s,y,120*s,s*0.75)
    return out

def mabkhara(cx,y,s=1):
    # Emirati incense burner (mabkhara) with rising smoke curls; y = base line
    o=f'<path d="M{cx-80*s} {y} L{cx+80*s} {y} L{cx+64*s} {y-40*s} L{cx-64*s} {y-40*s} Z" fill="#fff" stroke-width="2.6"/>'
    o+=f'<path d="M{cx-64*s} {y-40*s} L{cx-44*s} {y-170*s} L{cx+44*s} {y-170*s} L{cx+64*s} {y-40*s}" fill="#fff" stroke-width="2.6"/>'
    for k in range(4):
        yy=y-62*s-k*26*s; o+=f'<path d="M{cx-58*s+k*3*s} {yy} H{cx+58*s-k*3*s}" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<path d="M{cx-30*s} {y-90*s} l30 -28 l30 28 l-30 28 Z" stroke="{G}" stroke-width="1.8"/>'
    o+=f'<path d="M{cx-74*s} {y-170*s} H{cx+74*s} Q{cx+70*s} {y-220*s} {cx} {y-224*s} Q{cx-70*s} {y-220*s} {cx-74*s} {y-170*s} Z" fill="#F6EEDB" stroke-width="2.6"/>'
    for dx,h,ph in ((-26,300,0),(4,380,1),(32,260,0)):
        x0=cx+dx*s; y0=y-232*s; d=f'M{x0} {y0}'
        for i in range(5):
            sg=1 if (i+ph)%2 else -1; d+=f' q{sg*30*s} {-h*s/10} 0 {-h*s/5}'
        o+=f'<path d="{d}" stroke="{L}" stroke-width="2"/>'
    return o

def fruit_tree(cx,y,s=1):
    # tree with gold fruits standing inside a dashed plot outline (usufruct = use the fruit, not own the tree); y = ground
    o=f'<rect x="{cx-260*s}" y="{y-40*s}" width="{520*s}" height="{120*s}" stroke="{L}" stroke-width="2" stroke-dasharray="12 9"/>'
    o+=f'<path d="M{cx-14*s} {y} L{cx-10*s} {y-180*s} M{cx+14*s} {y} L{cx+10*s} {y-180*s} M{cx-4*s} {y-150*s} L{cx-70*s} {y-230*s} M{cx+4*s} {y-140*s} L{cx+80*s} {y-220*s}" stroke-width="3"/>'
    o+=f'<path d="M{cx-190*s} {y-250*s} q-30 -90 50 -120 q20 -90 120 -80 q60 -60 130 0 q100 0 100 90 q70 40 30 120 q-10 60 -90 50 q-60 40 -130 10 q-90 30 -140 -20 q-80 0 -70 -50 Z" fill="#fff" stroke-width="2.6"/>'
    import random; random.seed(7)
    for fx,fy in ((-120,-300),(-40,-380),(60,-330),(150,-270),(-150,-220),(20,-250),(110,-400),(-80,-440),(190,-340)):
        o+=f'<circle cx="{cx+fx*s}" cy="{y+fy*s}" r="{15*s}" fill="{G}" stroke="none"/><path d="M{cx+fx*s} {y+fy*s-15*s} l6 -10" stroke-width="1.5"/>'
    o+=f'<path d="M{cx-300*s} {y} H{cx+300*s}" stroke-width="2"/>'
    return o

def blueprint(x,y,w,h):
    # unrolled site-plan sheet with a roll at the top and bottom and a faint grid
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBF7EE" stroke-width="2.4"/>'
    k=x+40
    while k<x+w: o+=f'<path d="M{k} {y+6} V{y+h-6}" stroke="#EFE4CC" stroke-width="1"/>'; k+=40
    k=y+40
    while k<y+h: o+=f'<path d="M{x+6} {k} H{x+w-6}" stroke="#EFE4CC" stroke-width="1"/>'; k+=40
    for yy in (y,y+h):
        o+=f'<rect x="{x-24}" y="{yy-22}" width="{w+48}" height="44" rx="22" fill="#fff" stroke-width="2.6"/><ellipse cx="{x-24+22}" cy="{yy}" rx="10" ry="20" stroke="{L}" stroke-width="1.8"/>'
    return o

def dividers(cx,top,l=420,ang=22):
    # drafting compass (dividers): hinge knob on top, two legs spread, needle + pencil tip; also returns tip positions via drawing only
    import math
    a=math.radians(ang); lx,ly=cx-l*math.sin(a),top+l*math.cos(a); rx,ry=cx+l*math.sin(a),top+l*math.cos(a)
    o=f'<path d="M{cx} {top-50} V{top-10}" stroke-width="5"/><circle cx="{cx}" cy="{top}" r="22" fill="#fff" stroke-width="3"/><circle cx="{cx}" cy="{top}" r="7" fill="{G}" stroke="none"/>'
    o+=f'<path d="M{cx-8} {top+18} L{lx} {ly-30}" stroke-width="10"/><path d="M{cx-8} {top+18} L{lx} {ly-30}" stroke="#fff" stroke-width="5"/><path d="M{lx} {ly-30} L{lx} {ly}" stroke-width="2"/>'
    o+=f'<path d="M{cx+8} {top+18} L{rx} {ry-40}" stroke-width="10"/><path d="M{cx+8} {top+18} L{rx} {ry-40}" stroke="#fff" stroke-width="5"/><path d="M{rx-7} {ry-40} L{rx} {ry} L{rx+7} {ry-40} Z" fill="{G}"/>'
    r=rx-lx
    o+=f'<path d="M{rx} {ry} A{r} {r*0.35} 0 0 1 {lx-r*0.2} {ly+r*0.2}" stroke="{L}" stroke-width="2" stroke-dasharray="8 8"/>'
    return o

def street_grid(x,y,w,h,seed=3):
    # stylised top-view district: blocks, a curved main road, coastline at the bottom, a park circle
    import random; random.seed(seed); o=''
    cols,rows=6,4; bw,bh=w/cols,h/rows
    for i in range(cols):
        for j in range(rows):
            if (i,j) in ((2,1),(3,1)): continue
            px,py=x+i*bw+10,y+j*bh+10; o+=f'<rect x="{px}" y="{py}" width="{bw-20}" height="{bh-20}" rx="6" fill="{"#F6EEDB" if random.random()<0.3 else "#fff"}" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<circle cx="{x+3*bw}" cy="{y+1.5*bh}" r="{bh*0.42}" stroke-width="2"/><circle cx="{x+3*bw}" cy="{y+1.5*bh}" r="{bh*0.18}" fill="{L}" stroke="none"/>'
    o+=f'<path d="M{x-20} {y+h*0.9} C{x+w*0.3} {y+h*0.55} {x+w*0.6} {y+h*0.95} {x+w+20} {y+h*0.35}" stroke-width="5"/><path d="M{x-20} {y+h*0.9} C{x+w*0.3} {y+h*0.55} {x+w*0.6} {y+h*0.95} {x+w+20} {y+h*0.35}" stroke="#fff" stroke-width="2" stroke-dasharray="10 10"/>'
    o+=water(y+h+30,x+w+40,3,14).replace('M40 ',f'M{x} ')
    return o

# ---- added 26 Dec 2026 ----
def lamp_post(x,y,h=240,s=1):
    # Corniche promenade lamp: slim pole, curved arm, lantern head; y = ground
    o=f'<path d="M{x} {y} V{y-h}" stroke-width="2.4"/><path d="M{x-12*s} {y} h{24*s}" stroke-width="3"/>'
    o+=f'<path d="M{x} {y-h} q0 -26 {26*s} -26 q{20*s} 0 {22*s} 18" stroke-width="2.2"/>'
    o+=f'<path d="M{x+36*s} {y-h-8} l{-12*s} 0 l{-6*s} {22*s} l{24*s} 0 z" fill="#fff" stroke-width="2"/>'
    o+=f'<path d="M{x+28*s} {y-h+20} l-4 10 M{x+36*s} {y-h+20} l4 10" stroke="{L}" stroke-width="1.4"/>'
    return o

def corniche_scene(w=1080,h=560):
    # Abu Dhabi Corniche: sea + beach strip in front, promenade with lamps and palms, skyline of towers behind, flagpole, sun low on the left, birds
    b=h-150
    o=DEFS+sun(w*0.24,b-210,170)
    xs=[(150,60,250,0),(220,48,320,1),(280,64,210,0),(360,52,360,1),(430,70,280,0),(520,56,400,1),(590,62,300,0),(670,48,240,1),(730,70,340,0),(820,54,260,1),(890,60,200,0)]
    for x,tw,th,st in xs: o+=tower(x,b-40,tw,th,st)
    o+=f'<path d="M940 {b-40} V{b-330}" stroke-width="2"/><path d="M940 {b-330} q40 -12 80 0 t80 0 v56 q-40 -12 -80 0 t-80 0" stroke="{L}" stroke-width="1.8" fill="#fff"/>'
    o+=f'<path d="M20 {b-40} H{w-20}" stroke-width="2"/>'
    for lx in (110,330,550,770,990): o+=lamp_post(lx,b,150,0.8)
    o+=palm(220,b,120,1)+palm(440,b,130,-1)+palm(660,b,120,1)+palm(880,b,125,-1)
    o+=f'<path d="M20 {b} H{w-20}" stroke-width="2.4"/><path d="M20 {b+30} Q{w/2} {b+44} {w-20} {b+30}" stroke="{L}" stroke-width="1.6"/>'
    o+=water(b+64,w,4,16)
    o+=birds(560,b-380,3,1)
    return _svg(w,h,o)

def stamp_frame(x,y,w,h,r=12):
    # postage-stamp outline with perforated (scalloped) edge
    o=''
    nx=int(w/(2*r)); ny=int(h/(2*r)); dx=w/nx; dy=h/ny
    d=f'M{x} {y}'
    for i in range(nx): d+=f' a{dx/2} {dx/2} 0 0 0 {dx} 0'
    for i in range(ny): d+=f' a{dy/2} {dy/2} 0 0 0 0 {dy}'
    for i in range(nx): d+=f' a{dx/2} {dx/2} 0 0 0 {-dx} 0'
    for i in range(ny): d+=f' a{dy/2} {dy/2} 0 0 0 0 {-dy}'
    o+=f'<path d="{d}" fill="#fff" stroke-width="2.4"/>'
    o+=f'<rect x="{x+28}" y="{y+28}" width="{w-56}" height="{h-56}" stroke="{L}" stroke-width="1.6"/>'
    return o

def price_tag(x,y,w=620,h=300,rot=-8):
    # luggage/price tag with eyelet hole and string; text overlaid in HTML
    cx,cy=x+w/2,y+h/2
    o=f'<g transform="rotate({rot} {cx} {cy})">'
    o+=f'<path d="M{x+110} {y} H{x+w-20} q20 0 20 20 V{y+h-20} q0 20 -20 20 H{x+110} L{x} {y+h/2} Z" fill="#fff" stroke-width="3"/>'
    o+=f'<path d="M{x+122} {y+18} H{x+w-34} V{y+h-18} H{x+122} L{x+26} {y+h/2} Z" stroke="{L}" stroke-width="1.4" stroke-dasharray="6 7"/>'
    o+=f'<circle cx="{x+80}" cy="{y+h/2}" r="18" stroke-width="3"/><circle cx="{x+80}" cy="{y+h/2}" r="9" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<path d="M{x+80} {y+h/2} C{x+20} {y+h/2-80} {x-60} {y-20} {x-120} {y-120}" stroke-width="2"/>'
    o+='</g>'
    return o

def id_badge(x,y,w=420,h=600,rot=0,lanyard=True):
    # generic ID / licence badge on a lanyard: photo box, text lines, small seal; no logos (text added in HTML)
    cx=x+w/2
    o=f'<g transform="rotate({rot} {cx} {y})">'
    if lanyard: o+=f'<path d="M{cx-70} {y-260} L{cx-18} {y-10} M{cx+70} {y-260} L{cx+18} {y-10}" stroke-width="2.4"/><path d="M{cx-55} {y-260} L{cx-8} {y-10} M{cx+55} {y-260} L{cx+8} {y-10}" stroke="{L}" stroke-width="1.4"/>'
    o+=f'<rect x="{cx-30}" y="{y-26}" width="60" height="40" rx="8" fill="#fff" stroke-width="2.4"/>'
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#fff" stroke-width="3"/>'
    o+=f'<rect x="{cx-36}" y="{y+22}" width="72" height="12" rx="6" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<rect x="{x}" y="{y+60}" width="{w}" height="70" fill="#F6EEDB" stroke="none"/>'
    pw=w*0.42; px=cx-pw/2; py=y+160
    o+=f'<rect x="{px}" y="{py}" width="{pw}" height="{pw*1.15}" rx="10" stroke-width="2.4"/>'
    o+=f'<circle cx="{cx}" cy="{py+pw*0.45}" r="{pw*0.2}" stroke="{L}" stroke-width="2"/><path d="M{px+pw*0.14} {py+pw*1.15} q{pw*0.36} {-pw*0.5} {pw*0.72} 0" stroke="{L}" stroke-width="2"/>'
    ly=py+pw*1.15+50
    for i,lw in enumerate((0.7,0.5,0.6)):
        o+=f'<path d="M{cx-w*lw/2} {ly+i*34} H{cx+w*lw/2}" stroke="{L if i else G}" stroke-width="{3 if i==0 else 2}"/>'
    o+=f'<circle cx="{x+w-70}" cy="{y+h-70}" r="34" stroke-width="2"/><path d="M{x+w-86} {y+h-70} l12 12 l22 -24" stroke-width="2.6"/>'
    o+='</g>'
    return o

def shield(cx,top,w=600,h=720):
    # protective shield outline (double line) for checklists
    def sh(m):
        return (f'<path d="M{cx} {top+m} C{cx+w*0.22} {top+m+50} {cx+w/2-m} {top+m+40} {cx+w/2-m} {top+m+40} '
                f'V{top+h*0.5} C{cx+w/2-m} {top+h*0.78} {cx+w*0.2} {top+h-m*1.2} {cx} {top+h-m} '
                f'C{cx-w*0.2} {top+h-m*1.2} {cx-w/2+m} {top+h*0.78} {cx-w/2+m} {top+h*0.5} V{top+m+40} '
                f'C{cx-w/2+m} {top+m+40} {cx-w*0.22} {top+m+50} {cx} {top+m} Z"')
    return sh(0)+f' fill="#fff" stroke-width="3"/>'+sh(18)+f' stroke="{L}" stroke-width="1.6"/>'

def staircase(x,y,w,hs,gap=24):
    # ascending blocks (cumulative steps), left→right; y = base line; hs = heights; returns svg + list of (x,w,top)
    n=len(hs); bw=(w-gap*(n-1))/n; o=''; pos=[]
    for i,hh in enumerate(hs):
        bx=x+i*(bw+gap)
        o+=f'<rect x="{bx}" y="{y-hh}" width="{bw}" height="{hh}" fill="{"#F6EEDB" if i<n-1 else "#B99A5B"}" stroke-width="2.4"/>'
        if i<n-1:
            k=y-hh+30
            while k<y: o+=f'<path d="M{bx+16} {k} H{bx+bw-16}" stroke="{L}" stroke-width="1.2"/>'; k+=30
        pos.append((bx,bw,y-hh))
    o+=f'<path d="M{x-40} {y} H{x+w+40}" stroke-width="2.4"/>'
    return o,pos

# ---- added 27 Dec 2026 ----
def emirati_villa(x,y,w=300,h=150,s=1):
    # Emirati family villa: flat roof with stepped parapet, arched windows, arched entrance, boundary wall with gate
    o=f'<path d="M{x} {y} V{y-h} H{x+w} V{y}"/>'
    # stepped parapet
    o+=f'<path d="M{x-8} {y-h} H{x+w+8} M{x+w*0.35} {y-h} V{y-h-16} H{x+w*0.65} V{y-h}"/>'
    for i in range(int(w/30)):
        xx=x+8+i*30
        if x+w*0.33<xx<x+w*0.62: continue
        o+=f'<path d="M{xx} {y-h} v-8 h12 v8" stroke="{L}" stroke-width="1.4"/>'
    # upper arched windows
    for k in range(3):
        wx=x+w*0.14+k*w*0.3; ww=w*0.12
        o+=f'<path d="M{wx} {y-h*0.55} V{y-h*0.8} Q{wx+ww/2} {y-h*0.93} {wx+ww} {y-h*0.8} V{y-h*0.55} Z" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<path d="M{x} {y-h*0.47} H{x+w}" stroke="{L}" stroke-width="1.3"/>'
    # entrance arch
    ex=x+w/2-w*0.09
    o+=f'<path d="M{ex} {y} V{y-h*0.3} Q{ex+w*0.09} {y-h*0.42} {ex+w*0.18} {y-h*0.3} V{y}"/>'
    for wx in (x+w*0.12,x+w*0.74):
        o+=f'<rect x="{wx}" y="{y-h*0.36}" width="{w*0.14}" height="{h*0.2}" stroke="{L}" stroke-width="1.6"/>'
    return o

def boundary_wall(x0,x1,y,h=44,gate=None):
    o=f'<path d="M{x0} {y} V{y-h} H{x1} V{y}"/>'
    xx=x0+40
    while xx<x1-20:
        if not(gate and gate-40<xx<gate+60): o+=f'<path d="M{xx} {y-h} v-10 h14 v10" stroke="{L}" stroke-width="1.3"/>'
        xx+=60
    if gate: o+=f'<path d="M{gate} {y} V{y-h-14} Q{gate+28} {y-h-38} {gate+56} {y-h-14} V{y}" fill="#fff"/><path d="M{gate+28} {y} V{y-h-26}" stroke="{L}" stroke-width="1.3"/>'
    return o

def minaret(x,y,h=240,w=26):
    o=f'<path d="M{x-w/2} {y} V{y-h*0.8} H{x+w/2} V{y}"/>'
    o+=f'<path d="M{x-w/2-8} {y-h*0.55} H{x+w/2+8} M{x-w/2-8} {y-h*0.8} H{x+w/2+8}"/>'
    o+=f'<path d="M{x-w/2+4} {y-h*0.8} V{y-h*0.9} H{x+w/2-4} V{y-h*0.8} M{x-w/2+4} {y-h*0.9} Q{x} {y-h*1.02} {x+w/2-4} {y-h*0.9}"/><path d="M{x} {y-h*0.98} V{y-h*1.06}"/>'
    return o

def small_mosque(x,y,s=1):
    w=170*s;h=70*s
    o=f'<path d="M{x} {y} V{y-h} H{x+w} V{y}"/>'
    cx=x+w/2;r=44*s
    o+=f'<path d="M{cx-r} {y-h} Q{cx-r} {y-h-r*1.4} {cx} {y-h-r*1.7} Q{cx+r} {y-h-r*1.4} {cx+r} {y-h}"/><path d="M{cx} {y-h-r*1.7} V{y-h-r*2}"/>'
    for k in range(3):
        ax=x+22*s+k*48*s
        o+=f'<path d="M{ax} {y} V{y-34*s} Q{ax+13*s} {y-50*s} {ax+26*s} {y-34*s} V{y}" stroke="{L}" stroke-width="1.4"/>'
    o+=minaret(x+w+24*s,y,190*s,22*s)
    return o

def hafeet_ridge(w,b,amp=1):
    return (f'<path d="M0 {b-90*amp} L140 {b-140*amp} L250 {b-170*amp} L360 {b-240*amp} L460 {b-300*amp} L540 {b-320*amp} L640 {b-280*amp} L760 {b-230*amp} L900 {b-170*amp} L{w} {b-120*amp}"/>'
            f'<path d="M330 {b-220*amp} L410 {b-250*amp} M560 {b-300*amp} L640 {b-270*amp} M800 {b-205*amp} L870 {b-190*amp}" stroke="{L}" stroke-width="1.4"/>')

def aamerah_scene(w=1080,h=560):
    # Al Ain housing community impression: Jebel Hafeet ridge, row of Emirati villas behind boundary walls, neighbourhood mosque, palms
    b=h-90
    body=DEFS+sun(w*0.22,b-300,160)+hafeet_ridge(w,b-40,0.9)
    body+=small_mosque(w*0.42,b-4,0.9)
    body+=emirati_villa(70,b,240,130)+emirati_villa(w-330,b,260,140)
    body+=boundary_wall(40,350,b,40,170)+boundary_wall(w-350,w-40,b,40,w-210)
    for x,hh,sg in ((380,150,1),(410,110,-1),(700,160,1),(735,120,-1),(30,120,1)):
        body+=palm(x,b,hh,sg)
    body+=f'<path d="M10 {b} H{w-10}"/><path d="M60 {b+26} H{w-60}" stroke="{L}" stroke-width="1.4"/><path d="M140 {b+44} H{w-140}" stroke="{L}" stroke-width="1.2" stroke-dasharray="18 14"/>'
    return _svg(w,h,body)

def hafeet_road_scene(w=1080,h=700):
    # Jebel Hafeet with the winding mountain road, sunrise, oasis palms at the foot
    b=h-110
    body=DEFS+sun(w*0.5,b-430,200)+f'<circle cx="{w*0.5}" cy="{b-430}" r="58"/>'
    body+=f'<path d="M0 {b-60} L180 {b-150} L320 {b-260} L450 {b-370} L540 {b-400} L640 {b-360} L780 {b-260} L920 {b-150} L{w} {b-90}"/>'
    # switchback road
    body+=f'<path d="M300 {b} C420 {b-30} 560 {b-40} 620 {b-80} C660 {b-110} 480 {b-120} 450 {b-160} C430 {b-190} 600 {b-200} 640 {b-240} C670 {b-280} 520 {b-290} 510 {b-330} C505 {b-360} 560 {b-380} 545 {b-398}" stroke="{L}" stroke-width="3" stroke-dasharray="1 0"/>'
    body+=f'<path d="M300 {b} C420 {b-30} 560 {b-40} 620 {b-80} C660 {b-110} 480 {b-120} 450 {b-160} C430 {b-190} 600 {b-200} 640 {b-240} C670 {b-280} 520 {b-290} 510 {b-330} C505 {b-360} 560 {b-380} 545 {b-398}" stroke="#fff" stroke-width="1" stroke-dasharray="6 8"/>'
    for x,hh,sg in ((80,150,1),(150,120,-1),(220,170,1),(860,160,1),(930,130,-1),(1000,180,1)):
        body+=palm(x,b,hh,sg)
    body+=f'<path d="M20 {b} H{w-20}"/>'+falaj(160,w-160,b+34)
    return _svg(w,h,body)

def map_pin(cx,tip,r=60,fill='#fff',dot=True):
    return (f'<path d="M{cx} {tip} C{cx-r*0.4} {tip-r*0.9} {cx-r} {tip-r*1.3} {cx-r} {tip-r*1.9} A{r} {r} 0 1 1 {cx+r} {tip-r*1.9} C{cx+r} {tip-r*1.3} {cx+r*0.4} {tip-r*0.9} {cx} {tip} Z" fill="{fill}" stroke-width="2.6"/>'+
            (f'<circle cx="{cx}" cy="{tip-r*1.9}" r="{r*0.38}"/>' if dot else ''))

def villa_extension(x,y,w=520,h=200):
    # villa elevation + dashed planned extension wing on the right + dimension line
    o=emirati_villa(x,y,w*0.62,h)
    ex=x+w*0.62; ew=w*0.38; eh=h*0.62
    o+=f'<path d="M{ex} {y-eh} H{ex+ew} V{y}" stroke-dasharray="10 9" stroke-width="2.2"/>'
    o+=f'<rect x="{ex+ew*0.25}" y="{y-eh*0.7}" width="{ew*0.5}" height="{eh*0.4}" stroke="{L}" stroke-dasharray="6 6" stroke-width="1.6"/>'
    o+=f'<path d="M{x-30} {y} H{x+w+40}"/>'
    o+=f'<path d="M{ex} {y+34} H{ex+ew}" stroke="{L}" stroke-width="1.5"/><path d="M{ex} {y+22} V{y+46} M{ex+ew} {y+22} V{y+46}"/>'
    o+=f'<path d="M{ex+ew-20} {y-eh-50} l20 20 l40 -40" stroke-width="0"/>'
    return o

def plot_setback(x,y,w=560,h=420,m=70):
    # top view of a plot: outer boundary, dashed buildable zone, house footprint, setback dimension arrows
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke-width="2.6"/>'
    o+=f'<rect x="{x+m}" y="{y+m}" width="{w-2*m}" height="{h-2*m}" stroke="{L}" stroke-dasharray="12 10" stroke-width="2"/>'
    o+=f'<rect x="{x+m+30}" y="{y+m+30}" width="{w*0.42}" height="{h*0.4}" fill="#F6EEDB" stroke-width="2.2"/>'
    o+=f'<rect x="{x+m+30+w*0.42}" y="{y+m+30}" width="{w*0.16}" height="{h*0.24}" fill="#F6EEDB" stroke-width="2.2"/>'
    for (a,b_,c,d) in ((x,y+h/2+90,x+m,y+h/2+90),(x+w-m,y+h-60,x+w,y+h-60),(x+w/2+80,y,x+w/2+80,y+m),(x+w/2-120,y+h-m,x+w/2-120,y+h)):
        o+=f'<path d="M{a} {b_} L{c} {d}" stroke-width="2"/>'
        if b_==d: o+=f'<path d="M{a} {b_-10} V{b_+10} M{c} {d-10} V{d+10}"/>'
        else: o+=f'<path d="M{a-10} {b_} H{a+10} M{c-10} {d} H{c+10}"/>'
    # street
    o+=f'<path d="M{x-60} {y+h+50} H{x+w+60}" stroke="{L}" stroke-width="1.6"/><path d="M{x-60} {y+h+80} H{x+w+60}" stroke="{L}" stroke-width="1.2" stroke-dasharray="16 12"/>'
    return o

def masterplan(cx,cy,r=300,seed=3):
    # stylised top-view community masterplan in a circle: ring road, radial streets, plot blocks, a central green with a mosque dot
    import math
    o=f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="2.6"/><circle cx="{cx}" cy="{cy}" r="{r*0.62}" stroke="{L}" stroke-width="2"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r*0.2}" fill="#F6EEDB"/>'
    for k in range(8):
        a=k*math.pi/4+0.2
        o+=f'<path d="M{cx+r*0.2*math.cos(a)} {cy+r*0.2*math.sin(a)} L{cx+r*math.cos(a)} {cy+r*math.sin(a)}" stroke="{L}" stroke-width="1.6"/>'
    # plots: small squares along two rings
    for ring,n,sz in ((0.42,16,22),(0.82,28,22)):
        for i in range(n):
            a=(i+0.5)*2*math.pi/n+0.2
            if i%((n//8))==0: continue
            px=cx+r*ring*math.cos(a); py=cy+r*ring*math.sin(a)
            deg=math.degrees(a)
            o+=f'<rect x="{px-sz/2}" y="{py-sz/2}" width="{sz}" height="{sz}" transform="rotate({deg:.1f} {px:.1f} {py:.1f})" stroke-width="1.6"/>'
    return o

# ---------- added 28 Dec 2026 ----------
def mist_drops(cx,y,spread=60,n=9,seed=1):
    # little mist droplets falling under a canopy edge
    out=''
    for k in range(n):
        dx=((k*37+seed*13)%int(spread*2))-spread; dy=((k*53+seed*7)%70)
        r=2.2+((k+seed)%3)*0.8
        out+=f'<circle cx="{cx+dx}" cy="{y+dy}" r="{r}" fill="{L}" stroke="none"/>'
    return out

def mist_canopy(x,y,w=220,h=300,mist=True,seed=1):
    # single-column shade canopy: slim column + shallow inverted-umbrella top with reflective edge + mist nozzles
    top=y-h; out=f'<path d="M{x-6} {y} L{x-4} {top+40} M{x+6} {y} L{x+4} {top+40}"/>'
    out+=f'<path d="M{x-w/2} {top} L{x+w/2} {top} L{x+w*0.36} {top+26} L{x-w*0.36} {top+26} Z" fill="#fff" stroke-width="2.4"/>'
    out+=f'<path d="M{x-w*0.36} {top+26} L{x-4} {top+40} M{x+w*0.36} {top+26} L{x+4} {top+40}" stroke="{L}"/>'
    out+=f'<path d="M{x-w/2+10} {top-7} L{x+w/2-10} {top-7}" stroke="{L}" stroke-width="1.4"/>'
    for f in (-0.3,0,0.3):
        out+=f'<circle cx="{x+w*f}" cy="{top+30}" r="3.5" fill="{G}" stroke="none"/>'
    if mist:
        for i,f in enumerate((-0.3,0,0.3)): out+=mist_drops(x+w*f,top+44,w*0.12,7,seed+i)
    return out

def bench(x,y,w=200):
    return (f'<path d="M{x} {y-40} H{x+w} M{x} {y-52} H{x+w} M{x+4} {y-40} L{x+14} {y} M{x+w-4} {y-40} L{x+w-14} {y}"/>'
            f'<path d="M{x+8} {y-52} V{y-96} H{x+w-8} V{y-52} M{x+8} {y-74} H{x+w-8}" stroke="{L}"/>')

def footprints(x0,y0,x1,y1,n=8):
    # alternating shoe prints (sole + heel) along a line, last one filled
    out=''
    for k in range(n):
        t=k/(n-1); cx=x0+(x1-x0)*t+(18 if k%2 else -18); cy=y0+(y1-y0)*t
        f=G if k==n-1 else '#fff'
        out+=f'<ellipse cx="{cx}" cy="{cy-14}" rx="13" ry="22" fill="{f}"/><ellipse cx="{cx}" cy="{cy+22}" rx="10" ry="11" fill="{f}"/>'
    return out

def cooled_walk_scene(w=1080,h=600):
    # Saadiyat Cultural District impression: distant band of Guggenheim cones (left), teamLab box, Louvre dome (right) on a far horizon; row of misting shade canopies over a planted path in front
    b=h-70; hz=b-200; body=DEFS+sun(w*0.5,hz-150,190)
    # far museums sit on the horizon line hz
    body+=f'<rect x="90" y="{hz-70}" width="120" height="70" fill="#fff"/><rect x="205" y="{hz-95}" width="110" height="95" fill="#fff"/>'
    body+=_cone(150,hz-70,30,130,hz-230,84)+_cone(260,hz-95,26,285,hz-270,74)+_cone(330,hz-40,20,350,hz-160,58)
    body+=f'<rect x="{w*0.5-85}" y="{hz-150}" width="170" height="150" fill="#fff"/>'
    for i in range(6):
        for j in range(4): body+=f'<circle cx="{w*0.5-62+i*25}" cy="{hz-122+j*30}" r="3" fill="{L}" stroke="none"/>'
    body+=louvre(w-420,hz,360)
    body+=f'<path d="M20 {hz} H{w-20}" stroke="{L}" stroke-width="1.6"/>'+water(hz+16,w,2,12)
    for k,tx in enumerate((110,325,540,755,970)): body+=mist_canopy(tx,b,190,175,True,k)
    for tx in (218,432,648,862): body+=tree(tx,b,74,28)
    for p in ((70,.62),(290,.66),(360,.6),(585,.66),(800,.62),(1020,.6)): body+=person(p[0],b,p[1])
    for k in range(0,w,26): body+=f'<path d="M{k} {b+10} q6 -12 12 0" stroke="{L}" stroke-width="1.3"/>'
    body+=f'<path d="M10 {b} H{w-10}" stroke-width="2.6"/><path d="M40 {b+30} H{w-40}" stroke="{L}"/>'
    return _svg(w,h,body)

def route_map(w=900,h=520,nodes=((130,390),(430,200),(700,330)),tail=(880,140)):
    # illustrative walking route: solid planted path through 3 nodes (open phase), dashed continuation (later phases)
    (x0,y0),(x1,y1),(x2,y2)=nodes
    p=f'M{x0} {y0} C{x0+120} {y0-40} {x1-160} {y1+90} {x1} {y1} C{x1+130} {y1-70} {x2-80} {y2-120} {x2} {y2}'
    p3=f'M{x2} {y2} C{x2+90} {y2+60} {tail[0]-40} {tail[1]+120} {tail[0]} {tail[1]}'
    body=f'<path d="M20 {h-50} Q{w*0.4} {h-100} {w-20} {h-70}" stroke="{L}" stroke-width="1.4"/>'+water(h-36,w,2,12)
    body+=f'<path d="{p}" stroke-width="14" stroke="#EFE3C8"/><path d="{p}" stroke-width="3"/>'
    body+=f'<path d="{p3}" stroke-width="3" stroke-dasharray="10 12"/><path d="M{tail[0]} {tail[1]} l-20 2 M{tail[0]} {tail[1]} l-4 20"/>'
    for (x,y) in nodes: body+=f'<circle cx="{x}" cy="{y}" r="44" stroke="{L}"/><circle cx="{x}" cy="{y}" r="34" fill="#fff" stroke-width="2.4"/>'
    for (tx,ty) in ((250,330),(330,270),(530,190),(610,240)): body+=tree(tx,ty,46,16)
    return body

def reflect_canopy(cx,cy,w=640):
    # cross-section: sun rays hitting the reflective canopy top and bouncing back, mist below
    out=sun(cx-w*0.42,cy-230,90)+f'<circle cx="{cx-w*0.42}" cy="{cy-230}" r="34" fill="#fff"/>'
    for k in range(3):
        sx=cx-w*0.32+k*40; ex=cx-w*0.1+k*90
        out+=f'<path d="M{sx} {cy-180+k*6} L{ex} {cy-8}"/><path d="M{ex} {cy-8} L{ex+70} {cy-120}" stroke-dasharray="6 8"/><path d="M{ex+70} {cy-120} l-4 18 M{ex+70} {cy-120} l-16 8"/>'
    out+=mist_canopy(cx,cy+340,w,340,True,3)
    return out

def bracket_towers(x,y,s=1):
    # two slim residential towers with stepped duplex-penthouse crowns (generic impression)
    out=''
    for i,(dx,h) in enumerate(((0,420),(150,360))):
        bx=x+dx*s; tw=110*s; H=h*s
        out+=f'<path d="M{bx} {y} V{y-H+40*s} H{bx+tw*0.25} V{y-H} H{bx+tw} V{y}" fill="#fff"/>'
        for k in range(1,int((H-50*s)/22/s)):
            yy=y-k*22*s; out+=f'<path d="M{bx+6} {yy} H{bx+tw-6}" stroke="{L}" stroke-width="1"/>'
            if k%2==0: out+=f'<path d="M{bx+tw} {yy} h{10*s} v{-14*s} h{-10*s}" stroke="{L}" stroke-width="1"/>'
    return out

def reem_trio_scene(w=1080,h=600):
    # Al Reem waterfront impression: two towers (left), three towers + townhouses (right), cranes, water
    b=h-110; body=DEFS+sun(w*0.5,b-300,170)
    body+=bracket_towers(80,b,0.82)
    for i,(dx,hh) in enumerate(((560,300),(680,350),(800,260))):
        body+=f'<rect x="{dx}" y="{b-hh}" width="96" height="{hh}" fill="#fff"/>'
        for k in range(1,int(hh/24)): body+=f'<path d="M{dx+6} {b-k*24} H{dx+90}" stroke="{L}" stroke-width="1"/>'
        body+=f'<path d="M{dx+48} {b-hh} V{b}" stroke="{L}" stroke-width="1"/>'
    for i in range(4):
        tx=910+i*38; body+=f'<path d="M{tx} {b} V{b-60} L{tx+19} {b-78} L{tx+38} {b-60} V{b}" fill="#fff"/>'
    body+=crane(440,b,400,220)
    body+=f'<path d="M20 {b} H{w-20}" stroke-width="2.4"/>'+water(b+24,w,3,16)+dhow(420,b+60,0.6)
    return _svg(w,h,body)

# ---- Added 29 Dec 2026 ----
def firework(cx,cy,r=110,n=14,dots=True):
    # line-art firework burst: rays with small dots at the tips + inner ring of short dashes
    import math
    o=''
    for k in range(n):
        a=2*math.pi*k/n
        x0=cx+r*.28*math.cos(a); y0=cy+r*.28*math.sin(a); x1=cx+r*math.cos(a); y1=cy+r*math.sin(a)
        o+=f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}"/>'
        if dots: o+=f'<circle cx="{cx+(r+12)*math.cos(a):.1f}" cy="{cy+(r+12)*math.sin(a):.1f}" r="3.2" fill="{G}" stroke="none"/>'
        a2=a+math.pi/n
        o+=f'<path d="M{cx+r*.5*math.cos(a2):.1f} {cy+r*.5*math.sin(a2):.1f} L{cx+r*.66*math.cos(a2):.1f} {cy+r*.66*math.sin(a2):.1f}" stroke="{L}"/>'
    return o
def new_year_scene(w=1080,h=900):
    # Abu Dhabi skyline at night-ish (line art) with three firework bursts + trails, water reflections
    b=h-170
    o=DEFS+firework(300,250,120,16)+firework(760,190,150,18)+firework(560,400,80,12,False)
    o+=f'<path d="M300 {b-330} Q296 400 300 {250+130}" stroke="{L}" stroke-dasharray="3 9"/><path d="M760 {b-380} Q768 420 760 {190+160}" stroke="{L}" stroke-dasharray="3 9"/>'
    o+=etihad(70,b,1)+aldarhq(430,b,74)+tower(560,b,64,330)+tower(640,b,52,260,1)+tower(706,b,46,210)+louvre(760,b,250)
    o+=palm(40,b,110)+palm(1040,b,120,-1)+f'<path d="M20 {b} H{w-20}"/>'+water(b+26,w)
    return _svg(w,h,o)
def road_plan(w=1000,h=640,n=5,house=True):
    # winding road from bottom-left to a house top-right with n numbered milestone circles (numbers drawn)
    d=f'M60 {h-40} C 320 {h-60}, 420 {h-200}, 300 {h-280} S 180 {h-430}, 470 {h-450} S 820 {h-380}, 860 {h-520}'
    o=f'<path d="{d}" stroke-width="44" stroke="#F6EEDC"/><path d="{d}" stroke-width="2.4"/><path d="{d}" stroke="{G}" stroke-dasharray="14 14" stroke-width="2" transform="translate(0,0)"/>'
    pts=[(200,h-60),(380,h-215),(230,h-370),(540,h-445),(800,h-430)][:n]
    for i,(x,y) in enumerate(pts):
        f=G if i==n-1 else '#fff'; c='#fff' if i==n-1 else G
        o+=f'<circle cx="{x}" cy="{y}" r="30" fill="{f}" stroke-width="2.5"/><text x="{x}" y="{y+9}" text-anchor="middle" font-family="MS" font-weight="400" font-size="26" fill="{c}" stroke="none">{i+1}</text>'
    if house:
        x,y=860,h-528
        o+=f'<path d="M{x-80} {y} V{y-110} L{x} {y-180} L{x+80} {y-110} V{y} Z" fill="#fff" stroke-width="2.6"/><path d="M{x-96} {y-100} L{x} {y-196} L{x+96} {y-100}" stroke-width="2.6"/><rect x="{x-22}" y="{y-62}" width="44" height="62" stroke="{L}"/><rect x="{x-62}" y="{y-96}" width="30" height="30" stroke="{L}"/><rect x="{x+32}" y="{y-96}" width="30" height="30" stroke="{L}"/>'
        o+=palm(x+130,y,120,-1)+palm(x-140,y,96)
    return o
def smoke_detector(cx,cy,r=200,beam=True):
    # ceiling smoke detector seen from below at an angle: disc, vent rings, LED, test button
    o=f'<path d="M{cx-r*1.5} {cy-r*.45} H{cx+r*1.5}" stroke="{L}" stroke-width="2"/>'
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.42}" fill="#fff" stroke-width="3"/><path d="M{cx-r} {cy} V{cy+r*.2} A{r} {r*.42} 0 0 0 {cx+r} {cy+r*.2} V{cy}" fill="#fff" stroke-width="3"/>'
    for k in (.72,.48):
        o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*k}" ry="{r*.42*k}" stroke="{L}" stroke-dasharray="8 8"/>'
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*.2}" ry="{r*.09}" fill="{G}" stroke="none"/><circle cx="{cx+r*.62}" cy="{cy+r*.02}" r="6" fill="{G}" stroke="none"/>'
    if beam:
        for k in range(3):
            rr=r*(.5+k*.3)
            o+=f'<path d="M{cx-rr} {cy+r*.6+k*r*.22} Q{cx} {cy+r*.85+k*r*.3} {cx+rr} {cy+r*.6+k*r*.22}" stroke="{L}" stroke-width="2"/>'
    return o
def extinguisher(x,y,h=300):
    # fire extinguisher standing on floor; x = centre, y = floor
    w=h*.36
    o=f'<rect x="{x-w/2}" y="{y-h*.78}" width="{w}" height="{h*.78}" rx="{w/2}" fill="#fff" stroke-width="2.6"/>'
    o+=f'<rect x="{x-w/2+10}" y="{y-h*.55}" width="{w-20}" height="{h*.22}" rx="6" fill="#F6EEDC" stroke="{L}"/>'
    o+=f'<path d="M{x-10} {y-h*.78} V{y-h*.88} H{x+10} V{y-h*.78}" stroke-width="2.6"/><path d="M{x-28} {y-h*.9} H{x+34} L{x+46} {y-h*.97}" stroke-width="3"/>'
    o+=f'<path d="M{x+10} {y-h*.86} C{x+w*1.1} {y-h*.86} {x+w*1.1} {y-h*.45} {x+w*.58} {y-h*.35}" stroke-width="3"/><path d="M{x+w*.58} {y-h*.35} l-14 8" stroke-width="5"/>'
    o+=f'<circle cx="{x-14}" cy="{y-h*.86}" r="10" fill="#fff"/><path d="M{x-14} {y-h*.86} l5 -5" stroke-width="1.6"/>'
    return o
def safe_house(w=1000,h=640):
    # cut-away house: living room + kitchen; smoke detector on ceiling, extinguisher by kitchen, first-aid box, dashed exit arrow to door
    x0,x1,fl=90,w-90,h-60; top=200
    o=f'<path d="M{x0} {fl} V{top} L{w/2} {top-150} L{x1} {top} V{fl}" fill="#fff" stroke-width="3"/><path d="M{x0-30} {top+14} L{w/2} {top-170} L{x1+30} {top+14}" stroke-width="3"/>'
    o+=f'<path d="M{x0} {fl} H{x1}" stroke-width="3"/><path d="M{w/2+60} {top} V{fl}" stroke="{L}" stroke-width="2"/><path d="M{x0} {top} H{x1}" stroke="{L}"/>'
    # door on left wall
    o+=f'<rect x="{x0+30}" y="{fl-190}" width="96" height="190" fill="#FBF5E6"/><circle cx="{x0+112}" cy="{fl-95}" r="5" fill="{G}" stroke="none"/>'
    # sofa + window living room
    o+=f'<rect x="{x0+190}" y="{top+80}" width="150" height="110" stroke="{L}"/><path d="M{x0+265} {top+80} V{top+190} M{x0+190} {top+135} H{x0+340}" stroke="{L}"/>'
    o+=f'<path d="M{x0+170} {fl} V{fl-70} Q{x0+170} {fl-100} {x0+200} {fl-100} H{x0+330} Q{x0+360} {fl-100} {x0+360} {fl-70} V{fl}" fill="#fff"/><path d="M{x0+170} {fl-50} H{x0+360}" stroke="{L}"/>'
    # kitchen counter + hob + hood
    kx=w/2+100
    o+=f'<rect x="{kx}" y="{fl-120}" width="{x1-kx-30}" height="120" fill="#fff"/><path d="M{kx} {fl-120} H{x1-30}" stroke-width="3"/><circle cx="{kx+70}" cy="{fl-132}" r="10" stroke="{L}"/><circle cx="{kx+110}" cy="{fl-132}" r="10" stroke="{L}"/>'
    o+=f'<path d="M{kx+40} {top+40} H{kx+140} L{kx+160} {top+110} H{kx+20} Z" fill="#fff"/><rect x="{kx+180}" y="{fl-100}" width="60" height="80" stroke="{L}"/>'
    o+=extinguisher(w/2+30,fl,170)
    # smoke detectors on ceiling (small)
    for cx in (x0+120,kx+130):
        o+=f'<ellipse cx="{cx}" cy="{top+12}" rx="34" ry="12" fill="#fff" stroke-width="2.4"/><circle cx="{cx}" cy="{top+12}" r="4" fill="{G}" stroke="none"/><path d="M{cx-22} {top+34} q22 10 44 0 M{cx-34} {top+50} q34 14 68 0" stroke="{L}"/>'
    # first aid box on wall
    fx=x0+400; o+=f'<rect x="{fx}" y="{top+70}" width="70" height="52" rx="8" fill="#fff"/>'+plus(fx+35,top+96,14,6,G,0,'none')
    # dashed escape arrow toward door
    o+=f'<path d="M{kx+60} {fl-170} C{w/2} {fl-230} {x0+300} {fl-170} {x0+150} {fl-120}" stroke="{G}" stroke-dasharray="10 10" stroke-width="2.6"/><path d="M{x0+170} {fl-138} L{x0+148} {fl-119} L{x0+176} {fl-110}" stroke-width="2.6"/>'
    return o
def coin_jar(cx,bottom,w=360,h=440,fill=.55):
    # glass jar with lid, coins filling up to `fill`, a coin dropping in
    x0=cx-w/2; top=bottom-h
    o=f'<rect x="{cx-w*.38}" y="{top-46}" width="{w*.76}" height="46" rx="10" fill="#F6EEDC" stroke-width="2.6"/>'
    o+=f'<path d="M{x0+30} {top} H{x0+w-30} Q{x0+w} {top} {x0+w} {top+40} V{bottom-30} Q{x0+w} {bottom} {x0+w-30} {bottom} H{x0+30} Q{x0} {bottom} {x0} {bottom-30} V{top+40} Q{x0} {top} {x0+30} {top} Z" fill="#fff" stroke-width="3"/>'
    lvl=bottom-h*fill
    for r in range(int((bottom-lvl)//34)):
        y=bottom-24-r*34
        for c in range(4):
            xx=x0+50+c*(w-100)/3+(14 if r%2 else 0)
            if xx<x0+w-40: o+=f'<ellipse cx="{xx:.0f}" cy="{y}" rx="40" ry="13" fill="#fff"/>'
    o+=f'<path d="M{x0+24} {top+60} V{top+h*.42}" stroke="{L}" stroke-width="5"/>'
    o+=f'<ellipse cx="{cx+20}" cy="{top-140}" rx="44" ry="44" fill="#fff" stroke-width="2.6"/><ellipse cx="{cx+20}" cy="{top-140}" rx="30" ry="30" stroke="{L}"/><path d="M{cx+20} {top-80} V{top-62} M{cx+6} {top-76} l14 14 l14 -14" stroke="{L}"/>'
    return o

# ---- added 30 Dec 2026 ----
def balance_scale(cx,top,w=520,h=460,tilt=0,left='',right=''):
    # balance scale: pillar + base + beam (tilt deg) + two hanging pans; left/right = callables f(px,py) returning svg drawn standing on the pan
    import math
    by=top+60; a=math.radians(tilt); hw=w/2
    lx,ly=cx-hw*math.cos(a),by-hw*math.sin(a); rx,ry=cx+hw*math.cos(a),by+hw*math.sin(a)
    o=f'<path d="M{cx} {top+20} V{top+h}"/><path d="M{cx-110} {top+h} H{cx+110} M{cx-70} {top+h} Q{cx} {top+h-40} {cx+70} {top+h}" stroke-width="2.4"/>'
    o+=f'<circle cx="{cx}" cy="{top+14}" r="12" fill="#fff"/><path d="M{lx:.1f} {ly:.1f} L{rx:.1f} {ry:.1f}" stroke-width="3"/><circle cx="{cx}" cy="{by}" r="7" fill="{G}" stroke="none"/>'
    for (px,py,c) in ((lx,ly,left),(rx,ry,right)):
        pd=py+170
        o+=f'<path d="M{px:.1f} {py:.1f} L{px-90:.1f} {pd:.1f} M{px:.1f} {py:.1f} L{px+90:.1f} {pd:.1f}" stroke="{L}" stroke-width="1.5"/>'
        o+=f'<path d="M{px-110:.1f} {pd:.1f} Q{px:.1f} {pd+50:.1f} {px+110:.1f} {pd:.1f} Z" fill="#fff" stroke-width="2.4"/>'
        if c: o+=c(px,pd+12)
    return o
def mini_house(x,y,s=1):
    # small pitched-roof house, base centre (x,y)
    return f'<path d="M{x-50*s} {y} V{y-60*s} L{x} {y-100*s} L{x+50*s} {y-60*s} V{y}" fill="#fff"/><path d="M{x-60*s} {y-52*s} L{x} {y-108*s} L{x+60*s} {y-52*s}"/><rect x="{x-12*s}" y="{y-36*s}" width="{24*s}" height="{36*s}" stroke="{L}"/>'
def mini_key(x,y,s=1):
    # key lying flat, base centre (x,y)
    return f'<circle cx="{x-40*s}" cy="{y-22*s}" r="{20*s}" fill="#fff"/><circle cx="{x-40*s}" cy="{y-22*s}" r="{7*s}" stroke="{L}"/><path d="M{x-20*s} {y-22*s} H{x+55*s} M{x+40*s} {y-22*s} v{12*s} M{x+52*s} {y-22*s} v{16*s}"/>'
def rent_scale_scene(w=1080,h=640):
    # rental index: balanced scale (house vs key) in front of two mid-rise blocks + palms
    b=h-40
    o=DEFS+sun(w*0.5,b-360,230)+midrise(40,b,160,280,4)+midrise(w-200,b,160,240,4)+palm(320,b,130,1)+palm(w-330,b,120,-1)
    o+=f'<path d="M20 {b} H{w-20}"/>'
    o+=balance_scale(w/2,b-520,440,480,0,lambda x,y:mini_house(x,y,0.8),lambda x,y:mini_key(x,y,1.1))
    return _svg(w,h,o)
def drop(cx,cy,r=24,fill='#fff'):
    # water drop, centre of the round part at (cx,cy)
    return f'<path d="M{cx} {cy-r*2.1} C{cx+r*0.4} {cy-r*1.3} {cx+r} {cy-r*0.7} {cx+r} {cy} A{r} {r} 0 0 1 {cx-r} {cy} C{cx-r} {cy-r*0.7} {cx-r*0.4} {cy-r*1.3} {cx} {cy-r*2.1} Z" fill="{fill}"/>'
def rain_cloud(cx,cy,w=420,rain=True,n=9,lh=60,seed=2):
    # puffy line-art cloud with slanted rain dashes below
    import random; R=random.Random(seed); s=w/420
    o=f'<path d="M{cx-200*s} {cy+60*s} H{cx+200*s} A{60*s} {60*s} 0 0 0 {cx+170*s} {cy-40*s} A{90*s} {90*s} 0 0 0 {cx+20*s} {cy-90*s} A{110*s} {110*s} 0 0 0 {cx-150*s} {cy-30*s} A{60*s} {60*s} 0 0 0 {cx-200*s} {cy+60*s} Z" fill="#fff" stroke-width="2.6"/>'
    o+=f'<path d="M{cx-60*s} {cy-30*s} A{60*s} {60*s} 0 0 1 {cx+40*s} {cy-50*s}" stroke="{L}" stroke-width="1.5"/>'
    if rain:
        for i in range(n):
            x=cx-170*s+i*(340*s/(n-1))+R.uniform(-8,8); y=cy+90*s+R.uniform(0,40)
            for k in range(2):
                yy=y+k*(lh+30)
                o+=f'<path d="M{x:.1f} {yy:.1f} l{-12*s:.1f} {lh*s:.1f}" stroke="{G if (i+k)%2 else L}" stroke-width="2"/>'
    return o
def rain_house_scene(w=1080,h=700):
    # villa under a rain cloud, gutter downpipe, puddle rings, palm bending in wind
    b=h-110
    o=rain_cloud(w*0.56,150,460,True,10,50)
    o+=villa(300,b,1.2)
    o+=f'<path d="M{300+180*1.2+4} {b-90*1.2} V{b-6} q0 8 12 8" stroke-width="2.2"/>'
    o+=f'<path d="M150 {b} q40 -150 10 -230 M160 {b-230} q-60 -10 -90 30 M160 {b-230} q-40 -40 -100 -40 M160 {b-230} q20 -50 70 -60 M160 {b-230} q50 -10 80 20"/>'
    o+=f'<path d="M20 {b} H{w-20}"/>'
    for (x,r) in ((620,40),(800,26),(240,22)): o+=f'<ellipse cx="{x}" cy="{b+30}" rx="{r*2}" ry="{r*0.4}" stroke="{L}" stroke-width="1.5"/><ellipse cx="{x}" cy="{b+30}" rx="{r}" ry="{r*0.2}" stroke="{L}" stroke-width="1.2"/>'
    o+=f'<path d="M{w-220} {b-300} q60 -10 120 0 M{w-240} {b-260} q80 -12 150 0 M{w-200} {b-220} q50 -8 100 0" stroke="{L}" stroke-width="1.6"/>'
    return _svg(w,h,o)
def tape_measure(x,y,w=860,h=120,start=0,step=5,major=5):
    # unrolled tape measure strip with case on the left; tick numbers in %
    o=f'<rect x="{x-150}" y="{y-60}" width="190" height="190" rx="40" fill="#fff" stroke-width="2.6"/><circle cx="{x-55}" cy="{y+35}" r="40" stroke="{L}"/><circle cx="{x-55}" cy="{y+35}" r="10"/>'
    o+=f'<rect x="{x+40}" y="{y}" width="{w}" height="{h}" fill="#FBF5E6" stroke-width="2.2"/><path d="M{x+40+w} {y-10} V{y+h+10}" stroke-width="4"/>'
    n=int(w/18)
    for i in range(n+1):
        xx=x+40+i*18; L2=46 if i%major==0 else 22
        o+=f'<path d="M{xx} {y} v{L2}" stroke="{G if i%major==0 else L}" stroke-width="{1.8 if i%major==0 else 1.2}"/>'
        if i%major==0 and i>0: o+=f'<text x="{xx}" y="{y+86}" text-anchor="middle" font-family="MS" font-weight="400" font-size="24" fill="#B99A5B" stroke="none">{start+i//major*step}</text>'
    return o
def phone_frame(x,y,w=560,h=1040):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="60" fill="#fff" stroke-width="3"/><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" rx="44" stroke="{L}" stroke-width="1.4"/><rect x="{x+w/2-60}" y="{y+34}" width="120" height="26" rx="13" fill="{G}" stroke="none"/>'

# ---- 31 Dec 2026 ----
def build_tower(x,y,w=260,h=820,pct=0.5,floors=22,crane_on=True):
    """Tower under construction (x,y = bottom-left). Lower pct built (windows, gold-tinted), upper part dashed scaffold outline + crane on top."""
    fh=h/floors; nb=int(floors*pct); out=''
    top_b=y-nb*fh
    out+=f'<rect x="{x}" y="{top_b}" width="{w}" height="{nb*fh}" fill="#FBF6EC" stroke-width="2.4"/>'
    for k in range(nb):
        yy=y-(k+1)*fh
        out+=f'<path d="M{x} {yy} H{x+w}" stroke="{L}" stroke-width="1.2"/>'
        for c in range(4):
            wx=x+16+c*(w-32)/4
            out+=f'<rect x="{wx+4}" y="{yy+7}" width="{(w-32)/4-8}" height="{fh-14}" stroke="{L}" stroke-width="1.2"/>'
    # scaffold: columns + dashed floors above
    for c in range(5):
        cx=x+c*w/4
        out+=f'<path d="M{cx} {top_b} V{y-h}" stroke-dasharray="6 8" stroke-width="1.6"/>'
    for k in range(nb,floors+1,2):
        yy=y-k*fh
        out+=f'<path d="M{x} {yy} H{x+w}" stroke="{L}" stroke-dasharray="4 8" stroke-width="1.2"/>'
    out+=f'<path d="M{x} {top_b} H{x+w}" stroke-width="5"/>'
    if crane_on:
        mx=x+w*0.7; mt=y-h-170
        out+=f'<path d="M{mx} {top_b} V{mt} M{mx+18} {top_b} V{mt}" stroke-width="2"/>'
        for k in range(int((top_b-mt)/36)):
            yy=top_b-k*36; out+=f'<path d="M{mx} {yy} L{mx+18} {yy-36}" stroke="{L}" stroke-width="1.2"/>'
        out+=f'<path d="M{mx-200} {mt} H{mx+120} M{mx+9} {mt} L{mx+9} {mt-50} L{mx-200} {mt} M{mx+9} {mt-50} L{mx+120} {mt}" stroke-width="2"/>'
        out+=f'<rect x="{mx+80}" y="{mt+2}" width="34" height="24" fill="{L}" stroke="none"/>'
        out+=f'<path d="M{mx-150} {mt} V{mt+120}" stroke-width="1.4"/><rect x="{mx-170}" y="{mt+120}" width="40" height="30" fill="#fff"/>'
    out+=f'<path d="M{x-60} {y} H{x+w+60}" stroke-width="2.4"/>'
    return out

def ledger(x,y,w=640,h=420,rows=7,stamp=True):
    """Open register book (x,y top-left of the spread)."""
    m=x+w/2
    out=f'<path d="M{x} {y+20} Q{m-w*0.25} {y-10} {m} {y+20} Q{m+w*0.25} {y-10} {x+w} {y+20} V{y+h} Q{m+w*0.25} {y+h-30} {m} {y+h} Q{m-w*0.25} {y+h-30} {x} {y+h} Z" fill="#fff" stroke-width="2.6"/>'
    out+=f'<path d="M{m} {y+20} V{y+h}" stroke-width="2"/>'
    out+=f'<path d="M{x-14} {y+34} V{y+h+14} Q{m-w*0.25} {y+h-14} {m} {y+h+14} Q{m+w*0.25} {y+h-14} {x+w+14} {y+h+14} V{y+34}" stroke="{L}" stroke-width="1.6"/>'
    for i in range(rows):
        yy=y+70+i*(h-110)/rows
        out+=f'<path d="M{x+34} {yy} H{m-26}" stroke="{L}" stroke-width="1.3"/><path d="M{m+26} {yy} H{x+w-34}" stroke="{L}" stroke-width="1.3"/>'
        out+=f'<path d="M{x+34} {yy-12} h{40+(i*37)%90}" stroke-width="2"/>'
    if stamp:
        sx=x+w*0.76; sy=y+h*0.62
        out+=f'<circle cx="{sx}" cy="{sy}" r="58" fill="#fff" stroke-width="3"/><circle cx="{sx}" cy="{sy}" r="46" stroke="{L}" stroke-width="1.4"/><path d="M{sx-20} {sy} l14 15 l28 -30" stroke-width="5"/>'
    return out

def gift_key(cx,cy,s=1):
    """Big house key with a ribbon bow tied on the bow ring (cx,cy = centre of ring)."""
    r=110*s
    out=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r*0.42}" stroke-width="2.5"/>'
    # house cut-out inside ring
    out+=f'<path d="M{cx-r*0.22} {cy+r*0.16} V{cy-r*0.04} L{cx} {cy-r*0.24} L{cx+r*0.22} {cy-r*0.04} V{cy+r*0.16} Z" stroke-width="2.4"/>'
    sx=cx; sy=cy+r; L2=420*s
    out+=f'<path d="M{sx-20*s} {sy} V{sy+L2} M{sx+20*s} {sy} V{sy+L2-40*s}" stroke-width="4"/>'
    out+=f'<path d="M{sx+20*s} {sy+L2-170*s} h50 v30 h-24 v30 h34 v34 h-60 M{sx+20*s} {sy+L2-40*s} L{sx-20*s} {sy+L2}" stroke-width="4"/>'
    out+=f'<path d="M{sx-20*s} {sy+L2} h40" stroke-width="4"/>'
    # ribbon bow on top of ring
    by=cy-r
    out+=f'<path d="M{cx} {by} C{cx-60*s} {by-110*s} {cx-170*s} {by-40*s} {cx-110*s} {by+10*s} C{cx-70*s} {by+40*s} {cx-20*s} {by+10*s} {cx} {by} Z" fill="#F6EEDC" stroke-width="3"/>'
    out+=f'<path d="M{cx} {by} C{cx+60*s} {by-110*s} {cx+170*s} {by-40*s} {cx+110*s} {by+10*s} C{cx+70*s} {by+40*s} {cx+20*s} {by+10*s} {cx} {by} Z" fill="#F6EEDC" stroke-width="3"/>'
    out+=f'<path d="M{cx-6} {by+8} C{cx-50*s} {by+90*s} {cx-90*s} {by+150*s} {cx-130*s} {by+200*s} M{cx+6} {by+8} C{cx+60*s} {by+80*s} {cx+80*s} {by+150*s} {cx+140*s} {by+180*s}" stroke-width="3"/>'
    out+=f'<circle cx="{cx}" cy="{by}" r="{16*s}" fill="{G}" stroke="none"/>'
    return out

def confetti(w,h,n=40,seed=7):
    import random; R=random.Random(seed); out=''
    for i in range(n):
        x=R.uniform(30,w-30); y=R.uniform(20,h-20); k=R.random(); a=R.uniform(0,180)
        if k<0.4: out+=f'<rect x="{x}" y="{y}" width="14" height="6" fill="{G if i%2 else L}" stroke="none" transform="rotate({a} {x} {y})"/>'
        elif k<0.7: out+=f'<circle cx="{x}" cy="{y}" r="4" fill="{L}" stroke="none"/>'
        else: out+=f'<path d="M{x} {y} q8 -10 16 0 t16 0" stroke-width="2" transform="rotate({a} {x} {y})"/>'
    return out

def countdown_flip(x,y,digits='2027',cw=170,ch=230,gap=22):
    """Flip-clock cards showing digits (text added as HTML). Draws card frames + split line + hinges."""
    out=''
    for i,_ in enumerate(digits):
        cx=x+i*(cw+gap)
        out+=f'<rect x="{cx}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#fff" stroke-width="3"/><path d="M{cx} {y+ch/2} H{cx+cw}" stroke="{L}" stroke-width="2"/><rect x="{cx-5}" y="{y+ch/2-14}" width="10" height="28" rx="4" fill="{G}" stroke="none"/><rect x="{cx+cw-5}" y="{y+ch/2-14}" width="10" height="28" rx="4" fill="{G}" stroke="none"/>'
    return out

# ---------- added 1 Jan 2027 ----------
def prayer_mat(x,y,w=520,h=820):
    """Prayer rug seen flat (x,y = top-left): fringe top/bottom, double border with diamond pattern, mihrab arch + hanging lamp inside."""
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBF6EA" stroke-width="2.6"/>'
    o+=f'<rect x="{x+22}" y="{y+22}" width="{w-44}" height="{h-44}" stroke="{L}" stroke-width="1.6"/>'
    o+=f'<rect x="{x+46}" y="{y+46}" width="{w-92}" height="{h-92}" fill="#fff" stroke-width="1.8"/>'
    # diamond band between borders
    n=int((w-44)/34)
    for i in range(n):
        cx=x+22+17+i*((w-44)/n); 
        for cy in (y+34,y+h-34):
            o+=f'<path d="M{cx} {cy-7} L{cx+7} {cy} L{cx} {cy+7} L{cx-7} {cy} Z" stroke="{L}" stroke-width="1.2"/>'
    m=int((h-116)/34)
    for i in range(m):
        cy=y+58+17+i*((h-116)/m)
        for cx in (x+34,x+w-34):
            o+=f'<path d="M{cx} {cy-7} L{cx+7} {cy} L{cx} {cy+7} L{cx-7} {cy} Z" stroke="{L}" stroke-width="1.2"/>'
    # fringe
    for i in range(0,int(w/14)+1):
        fx=x+i*(w/int(w/14))
        o+=f'<path d="M{fx} {y} v-22 M{fx} {y+h} v22" stroke="{L}" stroke-width="1.3"/>'
    # mihrab arch
    ax,aw=x+100,w-200; ab=y+h-130; at=y+150
    mid=ax+aw/2
    o+=f'<path d="M{ax} {ab} V{at+aw*0.45} Q{ax} {at+aw*0.1} {mid} {at} Q{ax+aw} {at+aw*0.1} {ax+aw} {at+aw*0.45} V{ab} Z" stroke-width="2.2"/>'
    o+=f'<path d="M{ax+24} {ab} V{at+aw*0.48} Q{ax+24} {at+aw*0.16} {mid} {at+30} Q{ax+aw-24} {at+aw*0.16} {ax+aw-24} {at+aw*0.48} V{ab}" stroke="{L}" stroke-width="1.4"/>'
    # hanging lamp
    ly=at+aw*0.42
    o+=f'<path d="M{mid} {at+30} V{ly}" stroke="{L}" stroke-width="1.3"/><path d="M{mid-26} {ly} H{mid+26} L{mid+14} {ly+46} H{mid-14} Z" fill="#fff" stroke-width="2"/><path d="M{mid-10} {ly+46} Q{mid} {ly+62} {mid+10} {ly+46}"/>'
    # base steps
    o+=f'<path d="M{ax-20} {ab} H{ax+aw+20} M{ax-36} {ab+24} H{ax+aw+36}" stroke="{L}" stroke-width="1.6"/>'
    return o

def fork_road(cx,y,top,spread=300,w0=260,w1=70):
    """Road from the bottom centre (cx,y) forking into two branches that end at height 'top', left/right of centre by 'spread'. Dashed centre lines."""
    lx,rx=cx-spread,cx+spread; fy=y-(y-top)*0.42
    o=f'<path d="M{cx-w0} {y} Q{cx-w0} {fy} {lx-w1} {top}" stroke-width="2.4"/>'
    o+=f'<path d="M{cx+w0} {y} Q{cx+w0} {fy} {rx+w1} {top}" stroke-width="2.4"/>'
    o+=f'<path d="M{lx+w1} {top} Q{cx-20} {fy-40} {cx} {fy} Q{cx+20} {fy-40} {rx-w1} {top}" stroke-width="2.4"/>'
    o+=f'<path d="M{cx} {y} V{fy+40}" stroke="{L}" stroke-width="3" stroke-dasharray="26 22"/>'
    o+=f'<path d="M{cx-w0/2} {y-30} Q{cx-w0/2} {fy} {lx} {top+8}" stroke="{L}" stroke-width="2" stroke-dasharray="16 16"/>'
    o+=f'<path d="M{cx+w0/2} {y-30} Q{cx+w0/2} {fy} {rx} {top+8}" stroke="{L}" stroke-width="2" stroke-dasharray="16 16"/>'
    return o

def rent_buy_scene(w=1080,h=620,rent_label=True):
    """Fork in the road: left branch leads to a mid-rise apartment block with a key (RENT), right branch to a villa with a house sign (BUY). Sun between."""
    cx=w/2; top=h*0.40
    o=sun(cx,top-40,70)
    o+=midrise(cx-330-110,top+4,220,240,4)
    o+=emirati_villa(cx+330-150,top+4,300,140)+palm(cx+330+190,top+4,110,-1)
    o+=f'<path d="M40 {top+4} H{w-40}" stroke="{L}"/>'
    o+=fork_road(cx,h,top+8,330,300,60)
    o+=tree(cx-60,top+4,80,30)+tree(cx+70,top+4,60,24)
    return o

def dot_grid(x,y,n_fill=69,cols=10,rows=10,gap=44,r=13):
    """10x10 dot grid; first n_fill dots (reading right-to-left, top-down) filled gold, the rest thin rings."""
    o=''
    for i in range(cols*rows):
        rr,cc=divmod(i,cols)
        px=x+(cols-1-cc)*gap; py=y+rr*gap
        if i<n_fill: o+=f'<circle cx="{px}" cy="{py}" r="{r}" fill="#B99A5B" stroke="none"/>'
        else: o+=f'<circle cx="{px}" cy="{py}" r="{r}" stroke="{L}" stroke-width="1.6"/>'
    return o

def yield_art(cx,cy,s=1):
    """House sitting on a stack of coins with a circular arrow looping around it (rental yield)."""
    o=coins(cx,cy,6,110*s)
    o+=mini_house(cx,cy-96*s,1.5*s)
    r=260*s
    o+=f'<path d="M{cx+r*0.94} {cy-130*s-r*0.34} A{r} {r} 0 1 1 {cx+r*0.34} {cy-130*s-r*0.94}" stroke-width="2.2" stroke-dasharray="2 10"/>'
    o+=f'<path d="M{cx+r*0.34} {cy-130*s-r*0.94} l-4 -26 M{cx+r*0.34} {cy-130*s-r*0.94} l-26 6" stroke-width="2.6"/>'
    return o

def stepping_stones(x0,y0,x1,y1,n=5,r=40):
    """Curvy dashed path with n stepping-stone ellipses (returns svg); last stone filled."""
    o=f'<path d="M{x0} {y0} C{x0+180} {y0+(y1-y0)*0.3} {x1-180} {y0+(y1-y0)*0.7} {x1} {y1}" stroke="{L}" stroke-width="1.6" stroke-dasharray="4 12"/>'
    pts=[]
    for k in range(n):
        t=k/(n-1); mt=1-t
        px=mt**3*x0+3*mt*mt*t*(x0+180)+3*mt*t*t*(x1-180)+t**3*x1
        py=mt**3*y0+3*mt*mt*t*(y0+(y1-y0)*0.3)+3*mt*t*t*(y0+(y1-y0)*0.7)+t**3*y1
        pts.append((px,py))
        o+=f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r}" ry="{r*0.55}" fill="{"#B99A5B" if k==n-1 else "#fff"}" stroke-width="2.2"/>'
    return o,pts

def apt_villa_split(w=1080,h=520):
    """Apartment tower (left) vs villa with garden (right), dashed divider with VS circle in the middle."""
    cx=w/2; gy=h-40
    o=balcony_tower(120,gy,200,7,56)+midrise(330,gy,140,220,3)
    o+=villa(cx+70,gy,1.15)+palm(cx+440,gy,130,-1)+tree(cx+30,gy,80,30)
    o+=f'<path d="M40 {gy} H{w-40}"/>'+grass(cx+150,gy,1)+grass(cx+300,gy,1)
    o+=f'<path d="M{cx} 30 V{gy-10}" stroke="{L}" stroke-dasharray="6 10"/>'
    return o

# ---- added 2 Jan 2027 ----
def telescope(x,y,s=1):
    # brass telescope on a tripod, x,y = tripod foot centre; tube points up-right
    return (f'<g transform="translate({x},{y}) scale({s})">'
      f'<path d="M0 -260 L-120 0 M0 -260 L120 0 M0 -260 L14 0" stroke-width="3"/><path d="M-70 -105 H80" stroke="{L}"/>'
      f'<circle cx="0" cy="-262" r="14" fill="#fff" stroke-width="3"/>'
      f'<g transform="translate(0,-262) rotate(-28)"><rect x="-150" y="-26" width="190" height="52" rx="6" fill="#fff" stroke-width="3"/>'
      f'<rect x="40" y="-34" width="170" height="68" rx="6" fill="#FDFBF6" stroke-width="3"/><rect x="210" y="-42" width="40" height="84" rx="8" fill="#fff" stroke-width="3"/>'
      f'<rect x="-190" y="-14" width="40" height="28" rx="4" fill="#fff" stroke-width="2.6"/><path d="M-100 -26 V26 M90 -34 V34 M150 -34 V34" stroke="{L}"/></g></g>')

def outlook_scene(w=1080,h=620):
    # telescope on a terrace looking at the skyline, sun upper right, sea below
    b=h-120
    o=DEFS+sun(w*0.74,b-330,210)
    o+=etihad(w*0.40,b,0.78)+aldarhq(w*0.72,b,62)+tower(w*0.80,b,60,260)+tower(w*0.87,b,46,200,1)+tower(w*0.93,b,40,150)
    o+=water(b+18,w,3,16)
    o+=f'<path d="M40 {b+4} H{w-40}" stroke-width="2.4"/>'
    o+=f'<path d="M60 {h-20} H{w*0.36}" stroke-width="2.4"/>'+''.join(f'<path d="M{70+k*34} {h-20} V{h-96}" stroke="{L}"/>' for k in range(11))+f'<path d="M60 {h-96} H{w*0.36}" stroke-width="3"/>'
    o+=telescope(w*0.18,h-100,0.95)
    for dx in (0.55,0.62): o+=f'<path d="M{w*dx} {b-420} q10 -10 20 0 q10 -10 20 0" stroke="{L}"/>'
    return o

def sqm_tile(cx,cy,a=300,label1='1 m',label2='1 m'):
    # isometric square floor tile with dimension lines on two edges (labels as svg text)
    import math
    c=math.cos(math.radians(30)); s=0.5
    p=[(cx,cy-a*s),(cx+a*c,cy),(cx,cy+a*s),(cx-a*c,cy)]
    d='M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in p)+' Z'
    o=f'<path d="{d}" fill="#FDFBF6" stroke-width="3"/>'
    # faint grid inside
    for k in range(1,4):
        t=k/4
        o+=f'<path d="M{p[0][0]+(p[3][0]-p[0][0])*t:.0f} {p[0][1]+(p[3][1]-p[0][1])*t:.0f} L{p[1][0]+(p[2][0]-p[1][0])*t:.0f} {p[1][1]+(p[2][1]-p[1][1])*t:.0f}" stroke="{L}" stroke-width="1.2"/>'
        o+=f'<path d="M{p[0][0]+(p[1][0]-p[0][0])*t:.0f} {p[0][1]+(p[1][1]-p[0][1])*t:.0f} L{p[3][0]+(p[2][0]-p[3][0])*t:.0f} {p[3][1]+(p[2][1]-p[3][1])*t:.0f}" stroke="{L}" stroke-width="1.2"/>'
    # thickness
    o+=f'<path d="M{p[3][0]:.0f} {p[3][1]:.0f} v16 L{p[2][0]:.0f} {p[2][1]+16:.0f} L{p[1][0]:.0f} {p[1][1]+16:.0f} V{p[1][1]:.0f}" stroke-width="2.4"/>'
    off=44
    # left-bottom edge dim
    o+=f'<path d="M{p[3][0]-off*0.5:.0f} {p[3][1]+off:.0f} L{p[2][0]-off*0.5:.0f} {p[2][1]+off:.0f}" stroke-width="1.6"/>'
    o+=f'<path d="M{p[3][0]-off*0.5-8:.0f} {p[3][1]+off-10:.0f} l16 20 M{p[2][0]-off*0.5-8:.0f} {p[2][1]+off-10:.0f} l16 20" stroke-width="1.6"/>'
    o+=f'<path d="M{p[1][0]+off*0.5:.0f} {p[1][1]+off:.0f} L{p[2][0]+off*0.5:.0f} {p[2][1]+off:.0f}" stroke-width="1.6"/>'
    o+=f'<path d="M{p[1][0]+off*0.5-8:.0f} {p[1][1]+off+10:.0f} l16 -20 M{p[2][0]+off*0.5-8:.0f} {p[2][1]+off+10:.0f} l16 -20" stroke-width="1.6"/>'
    fx=(p[3][0]+p[2][0])/2-off; fy=(p[3][1]+p[2][1])/2+off+34
    gx=(p[1][0]+p[2][0])/2+off; gy=(p[1][1]+p[2][1])/2+off+34
    o+=f'<text x="{fx:.0f}" y="{fy:.0f}" text-anchor="middle" font-family="MS" font-weight="400" font-size="{a*0.11:.0f}" fill="{G}" stroke="none">{label1}</text>'
    o+=f'<text x="{gx:.0f}" y="{gy:.0f}" text-anchor="middle" font-family="MS" font-weight="400" font-size="{a*0.11:.0f}" fill="{G}" stroke="none">{label2}</text>'
    return o

def diamond(cx,cy,r=200):
    # cut gem: crown + pavilion facets
    t=cy-r*0.55; g=cy-r*0.18; b=cy+r*0.9
    x=[cx-r,cx-r*0.5,cx,cx+r*0.5,cx+r]
    o=f'<path d="M{cx-r*0.62} {t} H{cx+r*0.62} L{cx+r} {g} L{cx} {b} L{cx-r} {g} Z" fill="#FDFBF6" stroke-width="3"/>'
    o+=f'<path d="M{cx-r} {g} H{cx+r}" stroke-width="2.4"/>'
    o+=f'<path d="M{cx-r*0.62} {t} L{cx-r*0.5} {g} L{cx-r*0.2} {t} L{cx} {g} L{cx+r*0.2} {t} L{cx+r*0.5} {g} L{cx+r*0.62} {t}" stroke="{L}" stroke-width="1.8"/>'
    o+=f'<path d="M{cx-r*0.5} {g} L{cx} {b} L{cx+r*0.5} {g} M{cx} {g} L{cx} {b}" stroke="{L}" stroke-width="1.8"/>'
    for dx,dy,rr in ((-r*1.2,-r*0.7,18),(r*1.15,-r*0.85,24),(r*1.25,r*0.3,12)):
        o+=star4(cx+dx,cy+dy,rr)
    return o

def hanging_sign(x,y,w=760,h=520,drop=150):
    # wall bracket with two chains holding a board; x,y = top-left of bracket
    o=f'<path d="M{x-40} {y} H{x+w+40}" stroke-width="5"/><path d="M{x+w+40} {y-30} V{y+30}" stroke-width="5"/><path d="M{x+w+40} {y+20} L{x+w-60} {y}" stroke="{L}" stroke-width="2"/>'
    for cx in (x+80,x+w-80):
        for k in range(int(drop/26)):
            o+=f'<ellipse cx="{cx}" cy="{y+14+k*26}" rx="{6 if k%2 else 9}" ry="13" stroke-width="2"/>'
    by=y+drop
    o+=f'<rect x="{x}" y="{by}" width="{w}" height="{h}" rx="14" fill="#fff" stroke-width="3"/><rect x="{x+20}" y="{by+20}" width="{w-40}" height="{h-40}" rx="8" stroke="{L}" stroke-width="1.4"/>'
    for cx in (x+80,x+w-80): o+=f'<circle cx="{cx}" cy="{by}" r="9" fill="#fff" stroke-width="2.4"/>'
    return o

def donut_split(cx,cy,r=230,pct=81,sw=54):
    # ring: solid gold arc for pct, hatched light remainder
    import math
    a0=-90; a1=-90+360*pct/100
    def pt(a): return cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))
    x0,y0=pt(a0); x1,y1=pt(a1)
    large=1 if pct>50 else 0
    o=f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="#EFE3C8" stroke-width="{sw}"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{L}" stroke-width="{sw-6}" stroke-dasharray="3 9"/>'
    o+=f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}" stroke="{G}" stroke-width="{sw}" stroke-linecap="butt"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r+sw/2+14}" stroke="{L}" stroke-width="1.2"/><circle cx="{cx}" cy="{cy}" r="{r-sw/2-14}" stroke="{L}" stroke-width="1.2"/>'
    return o

def coffee_table(cx,y,w=640):
    # low majlis tray table; y = top surface
    return (f'<ellipse cx="{cx}" cy="{y}" rx="{w/2}" ry="{w*0.07}" fill="#fff" stroke-width="3"/><ellipse cx="{cx}" cy="{y}" rx="{w/2-24}" ry="{w*0.07-8}" stroke="{L}"/>'
      f'<path d="M{cx-w*0.38} {y+w*0.05} L{cx-w*0.32} {y+w*0.22} M{cx+w*0.38} {y+w*0.05} L{cx+w*0.32} {y+w*0.22} M{cx} {y+w*0.07} V{y+w*0.24}" stroke-width="3"/>')
